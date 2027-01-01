# -*- coding: utf-8 -*-
"""ETL de Biofonia Chile & Region Metropolitana (RMS).

Construye un catalogo georreferenciado y temporal de registros sonoros desde:
- GBIF (country=CL, mediaType=Sound)
- iNaturalist (place_id=7182, sounds=true)
- Capas territoriales ESRI / ArcGIS REST (Comunas, SNASPE, Cerros Isla, Ruido AMS)

Mapea todas las especies al codigo oficial del Catalogue of Life (col_id)
conservando gbif_species_key para interoperabilidad directa con SBAP/SIMBIO.
No descarga archivos de audio masivos; almacena URLs y formatos disponibles.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import json
from pathlib import Path
import re
import sys
import time
from typing import Any

import geopandas as gpd
import pandas as pd
import requests
from shapely.geometry import Point

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "BiofoniaChileETL/1.0"}
INAT_ID_RE = re.compile(r"inaturalist\.org/observations/(\d+)", re.I)

ARCGIS_LAYERS = {
    "comunas_chile": {
        "url": "https://services3.arcgis.com/YLNLlpguFsVmgseb/arcgis/rest/services/Comunas_de_Chile/FeatureServer/0",
        "batch": 50,
        "offset_deg": 0.0003,
    },
    "areas_protegidas_snaspe": {
        "url": "https://services9.arcgis.com/pZylgd2zhNey2qXF/arcgis/rest/services/%C3%81reas_Protegidas_SNASPE_2022/FeatureServer/1",
        "batch": 25,
        "offset_deg": 0.0003,
    },
    "areas_protegidas_snaspe_fallback": {
        "url": "https://services7.arcgis.com/REyHDX7diNDrZlqv/arcgis/rest/services/Sitios_SNASPE/FeatureServer/0",
        "batch": 25,
        "offset_deg": 0.0003,
    },
    "rms_cerros_isla": {
        "url": "https://services9.arcgis.com/kKJR3Qt68ohAWuet/arcgis/rest/services/Localizaci%C3%B3n_Cerros_Isla_Santiago/FeatureServer/0",
        "batch": 200,
        "offset_deg": None,
    },
    "rms_ruido_ams_2011": {
        "url": "https://services9.arcgis.com/kKJR3Qt68ohAWuet/arcgis/rest/services/NIVELES_DE_RUIDO_PARA_EL_AMS_2011/FeatureServer/0",
        "batch": 500,
        "offset_deg": 0.0001,
    },
}


def get_json(
    session: requests.Session,
    url: str,
    params: dict[str, Any] | None = None,
    retries: int = 3,
    timeout: int = 25,
) -> dict[str, Any]:
    """Ejecuta un GET JSON con reintentos exponenciales."""
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            resp = session.get(url, params=params, headers=HEADERS, timeout=timeout)
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:
            last_err = exc
            time.sleep(0.8 * (2**attempt))
    raise RuntimeError(f"Error consultando {url}: {last_err}")


def normalize_audio_ext(mime: str | None, url: str | None) -> str:
    """Normaliza la extension del formato de audio a partir del MIME o URL."""
    m = (mime or "").lower()
    if "wav" in m or "wave" in m:
        return "wav"
    if "mp4" in m or "m4a" in m or "aac" in m:
        return "m4a"
    if "mpeg" in m or "mp3" in m:
        return "mp3"
    if "ogg" in m or "opus" in m:
        return "ogg"
    if "flac" in m:
        return "flac"
    u = (url or "").split("?")[0].lower()
    for ext in ("wav", "m4a", "mp3", "ogg", "flac", "mp4"):
        if u.endswith(f".{ext}"):
            return "m4a" if ext == "mp4" else ext
    return "unknown"


def extract_inat_id(text: str | None) -> str | None:
    """Extrae el ID numerico de iNaturalist desde occurrenceID o references."""
    if not text:
        return None
    match = INAT_ID_RE.search(text)
    return match.group(1) if match else None


def fetch_gbif_chile_sounds(session: requests.Session) -> list[dict[str, Any]]:
    """Descarga todos los metadatos de ocurrencias con sonido georreferenciado en Chile desde GBIF."""
    url = "https://api.gbif.org/v1/occurrence/search"
    limit = 300
    first = get_json(
        session,
        url,
        {"country": "CL", "mediaType": "Sound", "hasCoordinate": "true", "limit": limit, "offset": 0},
    )
    total = int(first.get("count", 0))
    print(f"[GBIF] Total registros CL con sonido y coordenadas: {total}")

    offsets = list(range(limit, total, limit))
    pages_by_off: dict[int, dict[str, Any]] = {0: first}

    def _fetch_page(off: int) -> tuple[int, dict[str, Any]]:
        s = requests.Session()
        return off, get_json(
            s,
            url,
            {"country": "CL", "mediaType": "Sound", "hasCoordinate": "true", "limit": limit, "offset": off},
        )

    with ThreadPoolExecutor(max_workers=6) as pool:
        for off, pg in pool.map(_fetch_page, offsets):
            pages_by_off[off] = pg

    dataset_cache: dict[str, str] = {}
    all_dks = {
        rec.get("datasetKey")
        for pg in pages_by_off.values()
        for rec in pg.get("results", [])
        if rec.get("datasetKey")
    }
    for dk in all_dks:
        try:
            ds = get_json(session, f"https://api.gbif.org/v1/dataset/{dk}")
            dataset_cache[dk] = ds.get("title") or dk
        except Exception:
            dataset_cache[dk] = dk

    rows: list[dict[str, Any]] = []
    for off in sorted(pages_by_off):
        for rec in pages_by_off[off].get("results", []):
            lat = rec.get("decimalLatitude")
            lon = rec.get("decimalLongitude")
            if lat is None or lon is None:
                continue

            sounds = [
                m
                for m in rec.get("media", [])
                if m.get("type") == "Sound" or "audio" in str(m.get("format", "")).lower()
            ]
            if not sounds:
                continue

            dk = rec.get("datasetKey")
            inat_id = extract_inat_id(rec.get("occurrenceID")) or extract_inat_id(rec.get("references"))
            ev_dt = rec.get("eventDate")
            hour_local = None
            if isinstance(ev_dt, str) and "T" in ev_dt:
                time_part = ev_dt.split("T", 1)[1]
                if len(time_part) >= 2 and time_part[:2].isdigit():
                    hour_local = int(time_part[:2])

            for idx, snd in enumerate(sounds):
                audio_url = snd.get("identifier")
                mime = snd.get("format")
                rows.append(
                    {
                        "event_uid": f"gbif:{rec.get('key')}:{idx}",
                        "source": "GBIF",
                        "source_record_id": str(rec.get("key")),
                        "inat_obs_id": inat_id,
                        "dataset_key": dk,
                        "dataset_name": dataset_cache.get(dk, dk),
                        "gbif_taxon_key": rec.get("taxonKey"),
                        "gbif_species_key": rec.get("speciesKey"),
                        "scientific_name": rec.get("scientificName"),
                        "species": rec.get("species"),
                        "genus": rec.get("genus"),
                        "family": rec.get("family"),
                        "order_name": rec.get("order"),
                        "class_name": rec.get("class"),
                        "phylum": rec.get("phylum"),
                        "kingdom": rec.get("kingdom"),
                        "taxon_rank": rec.get("taxonRank"),
                        "event_datetime": ev_dt,
                        "year": rec.get("year"),
                        "month": rec.get("month"),
                        "day": rec.get("day"),
                        "hour_local": hour_local,
                        "lat": float(lat),
                        "lon": float(lon),
                        "coord_uncertainty_m": rec.get("coordinateUncertaintyInMeters"),
                        "elevation_m": rec.get("elevation"),
                        "state_province_raw": rec.get("stateProvince"),
                        "locality_raw": rec.get("locality"),
                        "audio_url": audio_url,
                        "audio_mime": mime,
                        "audio_ext": normalize_audio_ext(mime, audio_url),
                        "license": snd.get("license") or rec.get("license"),
                        "recorded_by": rec.get("recordedBy"),
                        "rights_holder": snd.get("rightsHolder") or rec.get("rightsHolder"),
                        "source_page_url": f"https://www.gbif.org/occurrence/{rec.get('key')}",
                    }
                )
    print(f"[GBIF] Filas de audio extraidas: {len(rows)}")
    return rows


def fetch_inat_chile_sounds(session: requests.Session, known_inat_ids: set[str]) -> tuple[list[dict[str, Any]], int]:
    """Descarga observaciones con sonido de iNaturalist Chile no presentes en GBIF."""
    url = "https://api.inaturalist.org/v1/observations"
    per_page = 200
    id_below: int | None = None
    rows: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    skipped_dup = 0
    total_fetched = 0

    while True:
        params: dict[str, Any] = {
            "place_id": 7182,
            "sounds": "true",
            "geo": "true",
            "per_page": per_page,
            "order": "desc",
            "order_by": "id",
        }
        if id_below is not None:
            params["id_below"] = id_below

        data = get_json(session, url, params)
        results = data.get("results", [])
        if not results:
            break

        for obs in results:
            oid = int(obs["id"])
            if oid in seen_ids:
                continue
            seen_ids.add(oid)
            total_fetched += 1

            if str(oid) in known_inat_ids:
                skipped_dup += 1
                continue

            geo = (obs.get("geojson") or {}).get("coordinates")
            if not geo or len(geo) < 2:
                continue
            lon, lat = float(geo[0]), float(geo[1])

            taxon = obs.get("taxon") or {}
            ancestors = {a.get("rank"): a.get("name") for a in taxon.get("ancestors", []) if a.get("rank")}
            rank = (taxon.get("rank") or "").upper()
            sci_name = taxon.get("name")
            if rank == "SPECIES":
                ancestors["species"] = sci_name

            dt_str = obs.get("time_observed_at") or obs.get("observed_on")
            dt_parts = obs.get("observed_on_details") or {}
            hour_local = None
            if isinstance(dt_str, str) and "T" in dt_str:
                tp = dt_str.split("T", 1)[1]
                if len(tp) >= 2 and tp[:2].isdigit():
                    hour_local = int(tp[:2])

            for idx, snd in enumerate(obs.get("sounds", [])):
                audio_url = snd.get("file_url")
                mime = snd.get("file_content_type")
                rows.append(
                    {
                        "event_uid": f"inat:{oid}:{idx}",
                        "source": "iNaturalist",
                        "source_record_id": str(oid),
                        "inat_obs_id": str(oid),
                        "dataset_key": "inaturalist_api_cl",
                        "dataset_name": f"iNaturalist Chile ({obs.get('quality_grade', 'unknown')})",
                        "gbif_taxon_key": None,
                        "gbif_species_key": None,
                        "scientific_name": sci_name,
                        "species": ancestors.get("species"),
                        "genus": ancestors.get("genus"),
                        "family": ancestors.get("family"),
                        "order_name": ancestors.get("order"),
                        "class_name": ancestors.get("class"),
                        "phylum": ancestors.get("phylum"),
                        "kingdom": ancestors.get("kingdom"),
                        "taxon_rank": rank or None,
                        "event_datetime": dt_str,
                        "year": dt_parts.get("year"),
                        "month": dt_parts.get("month"),
                        "day": dt_parts.get("day"),
                        "hour_local": hour_local,
                        "lat": lat,
                        "lon": lon,
                        "coord_uncertainty_m": obs.get("positional_accuracy"),
                        "elevation_m": None,
                        "state_province_raw": None,
                        "locality_raw": obs.get("place_guess"),
                        "audio_url": audio_url,
                        "audio_mime": mime,
                        "audio_ext": normalize_audio_ext(mime, audio_url),
                        "license": snd.get("license_code") or obs.get("license_code"),
                        "recorded_by": (obs.get("user") or {}).get("login"),
                        "rights_holder": snd.get("attribution"),
                        "source_page_url": obs.get("uri") or f"https://www.inaturalist.org/observations/{oid}",
                    }
                )

        min_id = min(int(r["id"]) for r in results)
        if len(results) < per_page or min_id == id_below:
            break
        id_below = min_id
        time.sleep(0.15)

    print(f"[iNaturalist] Procesadas={total_fetched} | Duplicadas con GBIF omitidas={skipped_dup} | Audios nuevos={len(rows)}")
    return rows, skipped_dup


def match_single_col_taxon(key_tuple: tuple[int | None, str | None]) -> dict[str, Any]:
    """Resuelve el codigo Catalogue of Life (col_id) via GBIF v2 /species/match?checklistKey=xcol."""
    gbif_key, sci_name = key_tuple
    url = "https://api.gbif.org/v2/species/match"

    def _call(params: dict[str, str]) -> dict[str, Any] | None:
        for attempt in range(3):
            try:
                r = requests.get(url, params=params, headers=HEADERS, timeout=15)
                if r.status_code == 200:
                    return r.json()
            except Exception:
                pass
            time.sleep(0.4 * (2**attempt))
        return None

    data = None
    if gbif_key is not None and pd.notna(gbif_key):
        data = _call({"checklistKey": "xcol", "taxonID": f"gbif:{int(gbif_key)}"})
    if (not data or not (data.get("usage") or {}).get("key")) and sci_name:
        data = _call({"checklistKey": "xcol", "scientificName": sci_name})

    usage = (data or {}).get("usage") or {}
    diag = (data or {}).get("diagnostics") or {}

    resolved_gbif_key = int(gbif_key) if (gbif_key is not None and pd.notna(gbif_key)) else None
    if resolved_gbif_key is None and sci_name:
        try:
            r_g = requests.get(
                "https://api.gbif.org/v1/species/match",
                params={"name": sci_name},
                headers=HEADERS,
                timeout=12,
            )
            if r_g.status_code == 200:
                gd = r_g.json()
                resolved_gbif_key = gd.get("speciesKey") or gd.get("usageKey")
        except Exception:
            pass

    return {
        "lookup_key": (int(gbif_key) if (gbif_key is not None and pd.notna(gbif_key)) else None, sci_name),
        "col_id": usage.get("key"),
        "col_canonical_name": usage.get("canonicalName"),
        "col_scientific_name": usage.get("name"),
        "col_rank": usage.get("rank"),
        "col_status": usage.get("status"),
        "col_match_type": diag.get("matchType"),
        "resolved_gbif_key": resolved_gbif_key,
    }


def enrich_catalogue_of_life(df: pd.DataFrame) -> pd.DataFrame:
    """Mapea todos los taxones unicos al catalogo COL (Catalogue of Life)."""
    df = df.copy()
    df["lookup_gbif"] = df["gbif_species_key"].fillna(df["gbif_taxon_key"])
    df["lookup_name"] = df["species"].fillna(df["scientific_name"])

    unique_pairs = sorted(
        {
            (int(r.lookup_gbif) if pd.notna(r.lookup_gbif) else None, str(r.lookup_name) if pd.notna(r.lookup_name) else None)
            for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)
        },
        key=lambda x: (x[0] or -1, x[1] or ""),
    )
    print(f"[COL] Resolviendo {len(unique_pairs)} taxones unicos contra Catalogue of Life (xcol)...")

    mappings: dict[tuple[int | None, str | None], dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        futures = {pool.submit(match_single_col_taxon, pair): pair for pair in unique_pairs}
        for fut in as_completed(futures):
            res = fut.result()
            mappings[res["lookup_key"]] = res

    def _get(row: Any, field: str) -> Any:
        k = (int(row.lookup_gbif) if pd.notna(row.lookup_gbif) else None, str(row.lookup_name) if pd.notna(row.lookup_name) else None)
        return mappings.get(k, {}).get(field)

    df["col_id"] = [_get(r, "col_id") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["col_canonical_name"] = [_get(r, "col_canonical_name") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["col_scientific_name"] = [_get(r, "col_scientific_name") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["col_rank"] = [_get(r, "col_rank") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["col_status"] = [_get(r, "col_status") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["col_match_type"] = [_get(r, "col_match_type") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["gbif_taxon_resolved"] = [_get(r, "resolved_gbif_key") for r in df[["lookup_gbif", "lookup_name"]].itertuples(index=False)]
    df["gbif_species_key"] = df["gbif_species_key"].fillna(df["gbif_taxon_resolved"])
    df.drop(columns=["lookup_gbif", "lookup_name", "gbif_taxon_resolved"], inplace=True)

    matched_pct = 100.0 * df["col_id"].notna().mean() if len(df) else 0.0
    print(f"[COL] Cobertura col_id sobre registros: {matched_pct:.2f}% ({df['col_id'].notna().sum()}/{len(df)})")
    return df


def fetch_arcgis_layer_gdf(session: requests.Session, cfg: dict[str, Any], name: str, max_features: int = 5000) -> gpd.GeoDataFrame | None:
    """Descarga un FeatureServer paginado en EPSG:4326 con generalizacion opcional."""
    layer_url = cfg["url"]
    batch_size = int(cfg["batch"])
    offset_deg = cfg.get("offset_deg")

    try:
        cnt_data = get_json(session, f"{layer_url}/query", {"where": "1=1", "returnCountOnly": "true", "f": "json"}, timeout=20)
        total_feats = int(cnt_data.get("count") or 0)
        print(f"[ESRI] {name}: total features reportados = {total_feats}")
        if total_feats == 0 or total_feats > max_features:
            print(f"[ESRI] {name}: omitido por conteo ({total_feats})")
            return None

        features: list[dict[str, Any]] = []
        offset = 0
        while offset < total_feats:
            params: dict[str, Any] = {
                "where": "1=1",
                "outFields": "*",
                "outSR": "4326",
                "resultOffset": offset,
                "resultRecordCount": batch_size,
                "f": "geojson",
            }
            if offset_deg is not None:
                params["maxAllowableOffset"] = offset_deg
                params["geometryPrecision"] = 5

            data = get_json(session, f"{layer_url}/query", params, timeout=30)
            batch = data.get("features", [])
            if not batch:
                break
            features.extend(batch)
            offset += len(batch)
            print(f"  -> {name}: {len(features)}/{total_feats}")

        if not features:
            return None
        gdf = gpd.GeoDataFrame.from_features(features, crs="EPSG:4326")
        return gdf
    except Exception as exc:
        print(f"[ESRI] Error descargando {name}: {exc}")
        return None


def main() -> None:
    parser = argparse.ArgumentParser(description="ETL Biofonia Chile & RMS (GBIF + iNaturalist + COL)")
    parser.add_argument("--refresh", action="store_true", help="Ignora cache_chile_sounds_col.csv y descarga un corte fresco desde GBIF e iNaturalist")
    parser.add_argument("--cutoff-date", default=None, help="Fecha de corte YYYY-MM-DD (por defecto hoy en --refresh, o fecha previa en cache)")
    args = parser.parse_args()

    session = requests.Session()
    cache_path = DATA_DIR / "cache_chile_sounds_col.csv"
    cache_meta_path = DATA_DIR / "cache_chile_sounds_meta.json"
    prev_etl_path = DATA_DIR / "resumen_etl.json"
    prev_etl = json.loads(prev_etl_path.read_text(encoding="utf-8")) if prev_etl_path.exists() else {}
    cache_meta = json.loads(cache_meta_path.read_text(encoding="utf-8")) if cache_meta_path.exists() else {}

    if cache_path.exists() and not args.refresh:
        print(f"[CACHE] Cargando {cache_path}")
        df_all = pd.read_csv(cache_path, low_memory=False)
        cutoff_date = args.cutoff_date or cache_meta.get("fecha_corte") or prev_etl.get("fecha_corte") or "2026-12-12"
        skipped_dup = cache_meta.get("duplicates_removed_inat_gbif", prev_etl.get("duplicates_removed_inat_gbif"))
    else:
        cutoff_date = args.cutoff_date or datetime.now().strftime("%Y-%m-%d")
        gbif_rows = fetch_gbif_chile_sounds(session)
        known_inat = {r["inat_obs_id"] for r in gbif_rows if r.get("inat_obs_id")}
        inat_rows, skipped_dup = fetch_inat_chile_sounds(session, known_inat)
        df_all = pd.DataFrame(gbif_rows + inat_rows)
        print(f"[UNIFICADO] Total audios en catalogo Chile (deduplicados): {len(df_all)}")
        df_all = enrich_catalogue_of_life(df_all)
        df_all.to_csv(cache_path, index=False, encoding="utf-8-sig")
        cache_meta_path.write_text(
            json.dumps(
                {
                    "fecha_corte": cutoff_date,
                    "generated_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
                    "duplicates_removed_inat_gbif": int(skipped_dup),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    gdf_pts = gpd.GeoDataFrame(
        df_all,
        geometry=[Point(xy) for xy in zip(df_all["lon"], df_all["lat"])],
        crs="EPSG:4326",
    )

    gdf_comunas = fetch_arcgis_layer_gdf(session, ARCGIS_LAYERS["comunas_chile"], "comunas_chile")
    gdf_snaspe = fetch_arcgis_layer_gdf(session, ARCGIS_LAYERS["areas_protegidas_snaspe"], "areas_protegidas_snaspe")
    if gdf_snaspe is None:
        gdf_snaspe = fetch_arcgis_layer_gdf(session, ARCGIS_LAYERS["areas_protegidas_snaspe_fallback"], "areas_protegidas_snaspe_fallback")
    gdf_cerros = fetch_arcgis_layer_gdf(session, ARCGIS_LAYERS["rms_cerros_isla"], "rms_cerros_isla")
    gdf_ruido = fetch_arcgis_layer_gdf(session, ARCGIS_LAYERS["rms_ruido_ams_2011"], "rms_ruido_ams_2011")

    gdf_rms_limite = None
    if gdf_comunas is not None:
        cols_keep = [c for c in ["REGION", "PROVINCIA", "COMUNA", "CUT_COM", "CUT_REG", "geometry"] if c in gdf_comunas.columns]
        gdf_com_sub = gdf_comunas[cols_keep].copy()
        joined = gpd.sjoin(gdf_pts, gdf_com_sub, how="left", predicate="within")
        joined = joined[~joined.index.duplicated(keep="first")].drop(columns=["index_right"], errors="ignore")
        gdf_pts = joined

        if "REGION" in gdf_pts.columns:
            gdf_pts["es_rms"] = gdf_pts["REGION"].astype(str).str.contains("Metropolitana", case=False, na=False)
        elif "CUT_REG" in gdf_pts.columns:
            gdf_pts["es_rms"] = gdf_pts["CUT_REG"].astype(str).str.strip().isin(["13", "13.0"])
        else:
            gdf_pts["es_rms"] = False

        if "REGION" in gdf_comunas.columns:
            rms_com = gdf_comunas[gdf_comunas["REGION"].astype(str).str.contains("Metropolitana", case=False, na=False)]
            if not rms_com.empty:
                gdf_rms_limite = rms_com.dissolve(by="REGION").reset_index()
    else:
        gdf_pts["es_rms"] = False

    if gdf_snaspe is not None:
        name_col = next((c for c in ["Nombre", "NOMBRE", "nombre"] if c in gdf_snaspe.columns), None)
        cat_col = next((c for c in ["Categoría", "Categoria", "CATEGORIA"] if c in gdf_snaspe.columns), None)
        rename_map = {}
        if name_col:
            rename_map[name_col] = "snaspe_nombre"
        if cat_col:
            rename_map[cat_col] = "snaspe_categoria"
        keep_sn = [c for c in [name_col, cat_col, "geometry"] if c]
        sn_sub = gdf_snaspe[keep_sn].rename(columns=rename_map)
        joined_sn = gpd.sjoin(gdf_pts, sn_sub, how="left", predicate="within")
        joined_sn = joined_sn[~joined_sn.index.duplicated(keep="first")].drop(columns=["index_right"], errors="ignore")
        gdf_pts = joined_sn
        gdf_pts["en_area_snaspe"] = gdf_pts.get("snaspe_nombre", pd.Series(dtype=object)).notna()
    else:
        gdf_pts["en_area_snaspe"] = False

    gdf_rms = gdf_pts[gdf_pts["es_rms"] == True].copy()  # noqa: E712
    if gdf_ruido is not None and not gdf_rms.empty:
        r_cols = [c for c in ["db_lo", "db_hi", "geometry"] if c in gdf_ruido.columns]
        joined_r = gpd.sjoin(gdf_rms, gdf_ruido[r_cols], how="left", predicate="within")
        joined_r = joined_r[~joined_r.index.duplicated(keep="first")].drop(columns=["index_right"], errors="ignore")
        gdf_rms = joined_r

    df_species = (
        gdf_pts.groupby(["col_id", "col_canonical_name", "col_rank", "col_status"], dropna=False)
        .agg(
            gbif_species_key=("gbif_species_key", "first"),
            class_name=("class_name", "first"),
            order_name=("order_name", "first"),
            family=("family", "first"),
            total_cl=("event_uid", "count"),
            wav_cl=("audio_ext", lambda s: int((s == "wav").sum())),
            m4a_cl=("audio_ext", lambda s: int((s == "m4a").sum())),
            mp3_cl=("audio_ext", lambda s: int((s == "mp3").sum())),
            year_min=("year", "min"),
            year_max=("year", "max"),
        )
        .reset_index()
        .sort_values("total_cl", ascending=False)
    )
    if not gdf_rms.empty:
        rms_counts = (
            gdf_rms.groupby("col_id", dropna=False)
            .agg(
                total_rms=("event_uid", "count"),
                wav_rms=("audio_ext", lambda s: int((s == "wav").sum())),
            )
            .reset_index()
        )
        df_species = df_species.merge(rms_counts, on="col_id", how="left")
        df_species["total_rms"] = df_species["total_rms"].fillna(0).astype(int)
        df_species["wav_rms"] = df_species["wav_rms"].fillna(0).astype(int)
    else:
        df_species["total_rms"] = 0
        df_species["wav_rms"] = 0

    gpkg_path = DATA_DIR / "biofonia_chile_catalogo.gpkg"
    if gpkg_path.exists():
        gpkg_path.unlink()

    gdf_pts.to_file(gpkg_path, layer="eventos_sonoros_chile", driver="GPKG")
    if not gdf_rms.empty:
        gdf_rms.to_file(gpkg_path, layer="eventos_sonoros_rms", driver="GPKG")
    if gdf_comunas is not None:
        gdf_comunas.to_file(gpkg_path, layer="comunas_chile", driver="GPKG")
    if gdf_rms_limite is not None:
        gdf_rms_limite.to_file(gpkg_path, layer="rms_limite", driver="GPKG")
    if gdf_snaspe is not None:
        gdf_snaspe.to_file(gpkg_path, layer="areas_protegidas_snaspe", driver="GPKG")
    if gdf_cerros is not None:
        gdf_cerros.to_file(gpkg_path, layer="rms_cerros_isla", driver="GPKG")
    if gdf_ruido is not None:
        gdf_ruido.to_file(gpkg_path, layer="rms_ruido_ams_2011", driver="GPKG")

    gdf_pts.drop(columns="geometry").to_csv(DATA_DIR / "biofonia_chile_eventos.csv", index=False, encoding="utf-8-sig")
    gdf_rms.drop(columns="geometry").to_csv(DATA_DIR / "biofonia_rms_eventos.csv", index=False, encoding="utf-8-sig")
    df_species.to_csv(DATA_DIR / "especies_col_gbif.csv", index=False, encoding="utf-8-sig")

    summary = {
        "fecha_corte": cutoff_date,
        "generated_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "duplicates_removed_inat_gbif": int(skipped_dup) if skipped_dup is not None else None,
        "total_chile": int(len(gdf_pts)),
        "by_source_chile": gdf_pts["source"].value_counts().to_dict(),
        "by_format_chile": gdf_pts["audio_ext"].value_counts().to_dict(),
        "year_min_chile": int(gdf_pts["year"].dropna().min()) if gdf_pts["year"].notna().any() else None,
        "year_max_chile": int(gdf_pts["year"].dropna().max()) if gdf_pts["year"].notna().any() else None,
        "col_id_coverage_pct": round(100.0 * float(gdf_pts["col_id"].notna().mean()), 2),
        "unique_col_ids_chile": int(gdf_pts["col_id"].nunique(dropna=True)),
        "en_area_snaspe_chile": int(gdf_pts["en_area_snaspe"].sum()),
        "top_regiones_chile": gdf_pts["REGION"].value_counts().head(16).to_dict() if "REGION" in gdf_pts.columns else {},
        "total_rms": int(len(gdf_rms)),
        "by_source_rms": gdf_rms["source"].value_counts().to_dict(),
        "by_format_rms": gdf_rms["audio_ext"].value_counts().to_dict(),
        "year_min_rms": int(gdf_rms["year"].dropna().min()) if not gdf_rms.empty and gdf_rms["year"].notna().any() else None,
        "year_max_rms": int(gdf_rms["year"].dropna().max()) if not gdf_rms.empty and gdf_rms["year"].notna().any() else None,
        "unique_col_ids_rms": int(gdf_rms["col_id"].nunique(dropna=True)) if not gdf_rms.empty else 0,
        "en_area_snaspe_rms": int(gdf_rms["en_area_snaspe"].sum()) if not gdf_rms.empty else 0,
        "snaspe_rms_breakdown": gdf_rms[gdf_rms["en_area_snaspe"] == True]["snaspe_nombre"].value_counts().to_dict() if not gdf_rms.empty else {},  # noqa: E712
        "top_comunas_rms": gdf_rms["COMUNA"].value_counts().head(12).to_dict() if "COMUNA" in gdf_rms.columns else {},
        "rms_ruido_ams_breakdown": gdf_rms["db_hi"].value_counts().sort_index().to_dict() if "db_hi" in gdf_rms.columns else {},
        "top_species_rms": df_species[df_species["total_rms"] > 0][["col_id", "col_canonical_name", "gbif_species_key", "total_rms", "wav_rms"]].head(12).to_dict(orient="records"),
    }
    with open(DATA_DIR / "resumen_etl.json", "w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=2)

    print("\n=== RESUMEN FINAL ETL ===")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
