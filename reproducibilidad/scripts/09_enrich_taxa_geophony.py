# -*- coding: utf-8 -*-
"""Enriquecimiento taxonómico (nombres comunes ES, origen, conservación, fotos referenciales)
y extracción/clasificación de geofonía y paisajes sonoros en Chile y la RMS.

Genera archivos auxiliares limpios en data/ sin alterar los CSV base auditados:
  - data/taxa_es_enrichment.json
  - data/inat_geofonia_chile.json
"""

from __future__ import annotations

import argparse
import json
import re
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

import geopandas as gpd
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "ObservatorioBioacusticoChile/1.0 (https://github.com/OntologiaTerritorial)"}


def fetch_json(url: str, retries: int = 3) -> dict[str, Any]:
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25, context=CTX) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as err:
            last_err = err
            time.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"Error consultando {url}: {last_err}")


def classify_geophony_subtype(text: str) -> str | None:
    """Clasifica un texto descriptivo o nombre de archivo en subtipos geofónicos."""
    t = (text or "").lower()
    if re.search(r"\b(graniz\w*|hail\w*|lluvi\w*|lloviz\w*|aguacero|precipitaci[oó]n|rain\w*|chubasco|tormenta|trueno\w*|thunder\w*|storm)\b", t):
        return "Precipitación, lluvia y granizo"
    if re.search(r"\b(viento\w*|ventarr[oó]n|brisa|vendaval|wind\w*|breeze|gust|ramas con el viento)\b", t):
        return "Régimen eólico (viento y follaje)"
    if re.search(r"\b(r[ií]o\w*|riachuelo|estero\w*|arroyo\w*|quebrada|cascada|salto de agua|caudal|corriente de agua|stream\w*|river\w*|creek\w*|waterfall|water\s+flow)\b", t):
        return "Hidrología (ríos, esteros y quebradas)"
    if re.search(r"\b(oleaje|olas|rompiente|marea|mar\b|oc[eé]ano|costa|waves|surf|ocean|sea)\b", t):
        return "Litoral y oleaje costero"
    if re.search(r"\b(soundscape|paisaje sonoro|ambient\w*)\b", t):
        return "Paisaje sonoro ambiental (mixto)"
    return None


def norm_origin(val: str | None) -> str | None:
    if not val:
        return None
    v = str(val).lower().strip()
    mapping = {
        "endemic": "Endémica",
        "native": "Nativa",
        "introduced": "Introducida",
        "invasive": "Introducida / Invasora",
    }
    return mapping.get(v, v.capitalize())


def norm_cs(cs: dict[str, Any] | None) -> str | None:
    if not cs:
        return None
    code = str(cs.get("status") or "").strip().upper()
    if not code or code in {"NA", "NE"}:
        return None
    return code


def extract_taxon_entry(tx: dict[str, Any]) -> dict[str, Any]:
    ph = tx.get("default_photo") or {}
    em = tx.get("establishment_means")
    em_val = em.get("establishment_means") if isinstance(em, dict) else None
    cs = tx.get("conservation_status")
    return {
        "inat_taxon_id": tx.get("id"),
        "name": tx.get("name"),
        "name_es": tx.get("preferred_common_name"),
        "rank": tx.get("rank"),
        "origin_cl": norm_origin(em_val),
        "iucn_status": norm_cs(cs),
        "ref_photo_url": ph.get("medium_url") or ph.get("url"),
        "ref_photo_attr": ph.get("attribution"),
        "ref_photo_lic": ph.get("license_code"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Enriquecimiento taxonómico nacional y geofonía Chile")
    parser.add_argument("--refresh-geo", action="store_true", help="Reconsultar iNaturalist para ampliar eventos de geofonía e incorporar descripciones nuevas")
    parser.add_argument("--full-rebuild", action="store_true", help="Ignora descripciones en cache y reconsulta todos los IDs de iNaturalist")
    args = parser.parse_args()

    df_cl = pd.read_csv(DATA_DIR / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    df_rms = pd.read_csv(DATA_DIR / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    df_sp = pd.read_csv(DATA_DIR / "especies_sbap_col_gbif.csv", low_memory=False)

    taxa_cache_path = DATA_DIR / "taxa_es_enrichment.json"
    taxa_by_name: dict[str, dict[str, Any]] = {}
    if taxa_cache_path.exists():
        taxa_by_name = json.loads(taxa_cache_path.read_text(encoding="utf-8")).get("taxa_by_name", {})

    geo_path = DATA_DIR / "inat_geofonia_chile.json"
    existing_geo = json.loads(geo_path.read_text(encoding="utf-8")) if geo_path.exists() else {}

    # 1. Batch lookup incremental de inat_obs_id faltantes en df_cl (o completo con --full-rebuild)
    inat_ids = sorted({str(int(float(x))) for x in df_cl["inat_obs_id"].dropna()})
    obs_descriptions: dict[str, dict[str, Any]] = {} if args.full_rebuild else dict(existing_geo.get("obs_descriptions") or {})
    missing_desc_ids = inat_ids if (args.full_rebuild or not obs_descriptions) else [oid for oid in inat_ids if oid not in obs_descriptions]
    if missing_desc_ids and (args.refresh_geo or args.full_rebuild or not existing_geo.get("obs_descriptions")):
        print(f"[1/4] Consultando {len(missing_desc_ids)} observaciones iNaturalist nuevas (de {len(inat_ids)} totales) en lotes de 200...", flush=True)
        batch_size = 200
        for i in range(0, len(missing_desc_ids), batch_size):
            chunk = missing_desc_ids[i : i + batch_size]
            u = f"https://api.inaturalist.org/v1/observations?id={','.join(chunk)}&per_page={batch_size}&locale=es&preferred_place_id=7182"
            res = fetch_json(u)
            for obs in res.get("results", []):
                oid = str(obs.get("id"))
                tx = obs.get("taxon") or {}
                tname = tx.get("name")
                if tname:
                    entry = extract_taxon_entry(tx)
                    prev = taxa_by_name.get(tname, {})
                    for k, v in entry.items():
                        if v is not None or k not in prev:
                            if prev.get(k) is None or (k == "name_es" and v):
                                prev[k] = v
                    taxa_by_name[tname] = prev
                desc = (obs.get("description") or "").strip()
                place_g = (obs.get("place_guess") or "").strip()
                tags = obs.get("tags") or []
                if desc or tags:
                    obs_descriptions[oid] = {
                        "desc": desc,
                        "place_guess": place_g,
                        "tags": tags,
                    }
            print(f"  Lote {i // batch_size + 1}/{(len(missing_desc_ids) + batch_size - 1) // batch_size} · taxones={len(taxa_by_name)}", flush=True)
            time.sleep(0.35)
    else:
        print(f"[1/4] Reutilizando {len(obs_descriptions)} descripciones en cache local.", flush=True)

    # 2. Enrich ALL canonical species nationwide (553 sp_canon + RMS + SBAP/COL) via /v1/taxa
    rms_names = {
        str(x).strip()
        for x in pd.concat([df_rms["col_canonical_name"], df_rms["species"], df_rms["scientific_name"]]).dropna()
        if str(x).strip() and str(x).strip() != "Animalia"
    }
    cl_canon_series = (
        df_cl["col_canonical_name"]
        .fillna(df_cl["species"])
        .fillna(df_cl["scientific_name"])
    )
    all_cl_names = {
        str(x).strip()
        for x in pd.concat([cl_canon_series, df_sp["col_canonical_name"], df_sp["sbap_scientific_name"]]).dropna()
        if str(x).strip() and str(x).strip() != "Animalia"
    }
    needed = sorted(all_cl_names - set(taxa_by_name.keys()))
    incomplete_cl = sorted(
        nm for nm in all_cl_names
        if nm in taxa_by_name and (not taxa_by_name[nm].get("name_es") or not taxa_by_name[nm].get("ref_photo_url"))
    )
    to_query = sorted(set(needed) | set(incomplete_cl))
    print(f"[2/4] Completando {len(to_query)} taxones nacionales faltantes/incompletos vía /v1/taxa...", flush=True)

    for idx, sp_name in enumerate(to_query, 1):
        try:
            u = "https://api.inaturalist.org/v1/taxa?" + urllib.parse.urlencode({
                "q": sp_name,
                "rank": "species,subspecies,genus",
                "locale": "es",
                "preferred_place_id": "7182",
                "per_page": "3",
            })
            res = fetch_json(u)
            best = None
            for cand in res.get("results", []):
                if str(cand.get("name", "")).lower() == sp_name.lower():
                    best = cand
                    break
            if best is None and res.get("results"):
                best = res["results"][0]
            if best:
                entry = extract_taxon_entry(best)
                taxa_by_name[sp_name] = {**taxa_by_name.get(sp_name, {}), **{k: v for k, v in entry.items() if v is not None}}
        except Exception as err:
            print(f"  [WARN] Taxon '{sp_name}': {err}", flush=True)
        if idx % 20 == 0:
            print(f"  {idx}/{len(to_query)} consultados...", flush=True)
            taxa_cache_path.write_text(json.dumps({"taxa_by_name": taxa_by_name}, ensure_ascii=False), encoding="utf-8")
        time.sleep(0.45)

    # Also fetch place establishment / conservation check for exact Troglodytes split + top RMS invasive species
    # Ensure both Troglodytes aedon and Troglodytes musculus have clear ES labels
    for sp_extra in ["Troglodytes aedon", "Troglodytes musculus", "Myiopsitta monachus", "Callipepla californica", "Passer domesticus", "Columba livia", "Sturnus vulgaris"]:
        if sp_extra not in taxa_by_name or not taxa_by_name[sp_extra].get("origin_cl"):
            try:
                u = "https://api.inaturalist.org/v1/taxa?" + urllib.parse.urlencode({
                    "q": sp_extra, "locale": "es", "preferred_place_id": "7182", "per_page": "1"
                })
                res = fetch_json(u)
                if res.get("results"):
                    entry = extract_taxon_entry(res["results"][0])
                    taxa_by_name[sp_extra] = {**taxa_by_name.get(sp_extra, {}), **{k: v for k, v in entry.items() if v is not None}}
                time.sleep(0.5)
            except Exception:
                pass

    taxa_payload = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "count": len(taxa_by_name),
        "rms_covered": sum(1 for nm in rms_names if nm in taxa_by_name and taxa_by_name[nm].get("ref_photo_url")),
        "rms_total": len(rms_names),
        "cl_covered": sum(1 for nm in all_cl_names if nm in taxa_by_name and taxa_by_name[nm].get("ref_photo_url")),
        "cl_total": len(all_cl_names),
        "taxa_by_name": taxa_by_name,
    }
    taxa_cache_path.write_text(json.dumps(taxa_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  -> Guardado {taxa_cache_path.name}: {len(taxa_by_name)} taxones ({taxa_payload['cl_covered']}/{len(all_cl_names)} nacionales con foto referencial).", flush=True)

    # 3. Geophony corpus: si ya existe el corte validado (180 registros) y no se pide --refresh-geo, solo enriquecer regiones/SINAP faltantes
    if existing_geo and existing_geo.get("records") and not args.refresh_geo:
        geophony_records = list(existing_geo["records"])
        missing_reg = [g for g in geophony_records if not g.get("region") and g.get("lat") is not None]
        if missing_reg:
            gpkg = DATA_DIR / "biofonia_sbap_chile.gpkg"
            comunas_cl = gpd.read_file(gpkg, layer="comunas_chile")[["REGION", "COMUNA", "geometry"]].to_crs(4326)
            sinap_cl = gpd.read_file(gpkg, layer="sinap_chile")[["Nombre", "geometry"]].to_crs(4326)
            gdf_m = gpd.GeoDataFrame(
                [{"idx": i} for i in range(len(missing_reg))],
                geometry=gpd.points_from_xy([g["lon"] for g in missing_reg], [g["lat"] for g in missing_reg]),
                crs="EPSG:4326",
            )
            jc = gpd.sjoin(gdf_m, comunas_cl, how="left", predicate="within")
            jc = jc[~jc.index.duplicated(keep="first")]
            js = gpd.sjoin(gdf_m, sinap_cl, how="left", predicate="within")
            js = js[~js.index.duplicated(keep="first")]
            for i, g in enumerate(missing_reg):
                if i in jc.index and pd.notna(jc.loc[i, "REGION"]):
                    g["region"] = str(jc.loc[i, "REGION"])
                if i in jc.index and not g.get("comuna") and pd.notna(jc.loc[i, "COMUNA"]):
                    g["comuna"] = str(jc.loc[i, "COMUNA"])
                if i in js.index and not g.get("sinap") and pd.notna(js.loc[i, "Nombre"]):
                    g["sinap"] = str(js.loc[i, "Nombre"])
        existing_geo["generated_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        existing_geo["records"] = geophony_records
        geo_path.write_text(json.dumps(existing_geo, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[3-4/4] Geofonía conservada ({len(geophony_records)} registros) y enriquecida con regiones nacionales.", flush=True)
        return

    # 3. Geophony mining:
    # A) Existing 157 Soundscapes / Animalia in local dataset
    # B) Existing observations in obs_descriptions whose description explicitly reports wind/rain/hail/water/waves
    # C) Fresh iNaturalist Chile search_on=description queries for geophony keywords (lluvia, viento, rio, agua, mar, olas, granizo, rain, wind, river, stream)
    print("[3/4] Minando y verificando registros de geofonía y paisajes sonoros...")
    existing_inat_ids = set(inat_ids)
    geophony_records: list[dict[str, Any]] = []
    seen_geo_ids: set[str] = set()

    # A) Reclassify local Animalia / Xeno-canto Soundscapes
    sc_mask = (df_cl["dataset_name"].fillna("").str.contains("Soundscape", case=False)) | (df_cl["scientific_name"] == "Animalia")
    for r in df_cl[sc_mask].itertuples(index=False):
        uid = str(r.event_uid)
        if uid in seen_geo_ids:
            continue
        seen_geo_ids.add(uid)
        oid = str(int(float(r.inat_obs_id))) if pd.notna(r.inat_obs_id) else ""
        dinfo = obs_descriptions.get(oid, {})
        desc = dinfo.get("desc") or ""
        loc = str(r.locality_raw) if pd.notna(r.locality_raw) else ""
        subtipo = classify_geophony_subtype(f"{desc} {loc}") or "Paisaje sonoro ambiental (mixto)"
        geophony_records.append({
            "id": uid,
            "origin": "catalogo_base_soundscape",
            "source": str(r.source),
            "dataset": str(r.dataset_name),
            "inat_obs_id": oid or None,
            "taxon_context": str(r.scientific_name) if pd.notna(r.scientific_name) else "Paisaje sonoro",
            "subtype": subtipo,
            "lat": round(float(r.lat), 5),
            "lon": round(float(r.lon), 5),
            "region": str(r.REGION) if pd.notna(r.REGION) else None,
            "comuna": str(r.COMUNA) if pd.notna(r.COMUNA) else None,
            "sinap": str(r.sinap_nombre) if pd.notna(r.sinap_nombre) else None,
            "eco_piso": str(r.eco_piso) if pd.notna(r.eco_piso) else None,
            "es_rms": bool(r.es_rms),
            "year": int(r.year) if pd.notna(r.year) else None,
            "dt": str(r.fecha_iso) if pd.notna(r.fecha_iso) else None,
            "loc": loc or dinfo.get("place_guess") or (str(r.COMUNA) if pd.notna(r.COMUNA) else "Chile"),
            "desc": desc or "Paisaje sonoro completo registrado sin identificación de especie única.",
            "audio_url": str(r.audio_url) if pd.notna(r.audio_url) else None,
            "audio_ext": str(r.audio_ext) if pd.notna(r.audio_ext) else None,
            "page": str(r.source_page_url) if pd.notna(r.source_page_url) else None,
            "license": str(r.license) if pd.notna(r.license) else None,
            "rec": str(r.recorded_by) if pd.notna(r.recorded_by) else None,
        })

    # B) Local iNat observations already in dataset whose description explicitly documents rain/wind/water/waves
    inat_uid_by_oid = {}
    for r in df_cl[df_cl["inat_obs_id"].notna()].itertuples(index=False):
        try:
            inat_uid_by_oid[str(int(float(r.inat_obs_id)))] = r
        except Exception:
            pass

    for oid, dinfo in obs_descriptions.items():
        desc = dinfo.get("desc") or ""
        if not desc:
            continue
        subtipo = classify_geophony_subtype(desc)
        if not subtipo or subtipo == "Paisaje sonoro ambiental (mixto)":
            continue
        r = inat_uid_by_oid.get(oid)
        if r is None:
            continue
        uid = str(r.event_uid)
        if uid in seen_geo_ids:
            continue
        seen_geo_ids.add(uid)
        geophony_records.append({
            "id": uid,
            "origin": "catalogo_base_desc_geofonia",
            "source": str(r.source),
            "dataset": str(r.dataset_name),
            "inat_obs_id": oid,
            "taxon_context": str(r.col_canonical_name) if pd.notna(r.col_canonical_name) else str(r.scientific_name),
            "subtype": subtipo,
            "lat": round(float(r.lat), 5),
            "lon": round(float(r.lon), 5),
            "region": str(r.REGION) if pd.notna(r.REGION) else None,
            "comuna": str(r.COMUNA) if pd.notna(r.COMUNA) else None,
            "sinap": str(r.sinap_nombre) if pd.notna(r.sinap_nombre) else None,
            "eco_piso": str(r.eco_piso) if pd.notna(r.eco_piso) else None,
            "es_rms": bool(r.es_rms),
            "year": int(r.year) if pd.notna(r.year) else None,
            "dt": str(r.fecha_iso) if pd.notna(r.fecha_iso) else None,
            "loc": str(r.locality_raw) if pd.notna(r.locality_raw) else dinfo.get("place_guess"),
            "desc": desc,
            "audio_url": str(r.audio_url) if pd.notna(r.audio_url) else None,
            "audio_ext": str(r.audio_ext) if pd.notna(r.audio_ext) else None,
            "page": str(r.source_page_url) if pd.notna(r.source_page_url) else None,
            "license": str(r.license) if pd.notna(r.license) else None,
            "rec": str(r.recorded_by) if pd.notna(r.recorded_by) else None,
        })

    # C) Fresh iNaturalist Chile search_on=description for records NOT yet in biofonia_sbap_chile_eventos.csv
    geo_queries = ["lluvia", "viento", "granizo", "rio", "río", "agua", "cascada", "olas", "rain", "wind", "river", "stream", "storm"]
    new_raw_obs: dict[str, dict[str, Any]] = {}
    for kw in geo_queries:
        try:
            u = "https://api.inaturalist.org/v1/observations?" + urllib.parse.urlencode({
                "place_id": "7182",
                "sounds": "true",
                "q": kw,
                "search_on": "description",
                "per_page": "50",
            })
            res = fetch_json(u)
            for obs in res.get("results", []):
                oid = str(obs.get("id"))
                if oid in existing_inat_ids or oid in new_raw_obs:
                    continue
                desc = (obs.get("description") or "").strip()
                if not classify_geophony_subtype(desc):
                    continue
                if not (obs.get("sounds") and (obs.get("geojson") or {}).get("coordinates")):
                    continue
                new_raw_obs[oid] = obs
            time.sleep(0.5)
        except Exception as err:
            print(f"  [WARN] geo query '{kw}': {err}")

    print(f"[4/4] Nuevas observaciones iNaturalist Chile de geofonía encontradas fuera del catálogo base: {len(new_raw_obs)}")
    if new_raw_obs:
        gpkg = DATA_DIR / "biofonia_sbap_chile.gpkg"
        comunas_cl = gpd.read_file(gpkg, layer="comunas_chile")[["REGION", "COMUNA", "geometry"]].to_crs(4326)
        sinap_cl = gpd.read_file(gpkg, layer="sinap_chile")[["Nombre", "geometry"]].to_crs(4326)
        eco_cl = gpd.read_file(gpkg, layer="ecosistemas_terrestres_chile")[["piso", "geometry"]].to_crs(4326)
        rows_new = []
        for oid, obs in new_raw_obs.items():
            lon, lat = obs["geojson"]["coordinates"]
            rows_new.append({"oid": oid, "lat": float(lat), "lon": float(lon), "obs": obs})
        gdf_new = gpd.GeoDataFrame(rows_new, geometry=gpd.points_from_xy([x["lon"] for x in rows_new], [x["lat"] for x in rows_new]), crs="EPSG:4326")
        j_com = gpd.sjoin(gdf_new, comunas_cl, how="left", predicate="within")
        j_com = j_com[~j_com.index.duplicated(keep="first")]
        j_sin = gpd.sjoin(gdf_new, sinap_cl, how="left", predicate="within")
        j_sin = j_sin[~j_sin.index.duplicated(keep="first")]
        j_eco = gpd.sjoin(gdf_new, eco_cl, how="left", predicate="within")
        j_eco = j_eco[~j_eco.index.duplicated(keep="first")]

        for idx, row in gdf_new.iterrows():
            obs = row["obs"]
            oid = row["oid"]
            snd = obs["sounds"][0]
            file_url = snd.get("file_url")
            if not file_url:
                continue
            ext = "wav" if ".wav" in file_url.lower() else ("m4a" if ".m4a" in file_url.lower() else "mp3")
            reg_val = j_com.loc[idx, "REGION"] if idx in j_com.index and pd.notna(j_com.loc[idx, "REGION"]) else None
            com_val = j_com.loc[idx, "COMUNA"] if idx in j_com.index and pd.notna(j_com.loc[idx, "COMUNA"]) else None
            sin_val = j_sin.loc[idx, "Nombre"] if idx in j_sin.index and pd.notna(j_sin.loc[idx, "Nombre"]) else None
            eco_val = j_eco.loc[idx, "piso"] if idx in j_eco.index and pd.notna(j_eco.loc[idx, "piso"]) else None
            es_rms = bool(reg_val and "Metropolitana" in str(reg_val))
            tx = obs.get("taxon") or {}
            photos = obs.get("photos") or []
            photo_url = photos[0]["url"].replace("square.", "medium.") if photos and photos[0].get("url") else None
            desc = (obs.get("description") or "").strip()
            dt = obs.get("observed_on") or ""
            yr = int(dt[:4]) if len(dt) >= 4 and dt[:4].isdigit() else None
            geophony_records.append({
                "id": f"INAT-GEO-{oid}",
                "origin": "inat_nuevo_geofonia",
                "source": "iNaturalist Chile (Geofonía)",
                "dataset": "iNaturalist Observations (descripción geofónica)",
                "inat_obs_id": oid,
                "taxon_context": tx.get("name") or "Paisaje sonoro / Geofonía",
                "subtype": classify_geophony_subtype(desc) or "Paisaje sonoro ambiental (mixto)",
                "lat": round(row["lat"], 5),
                "lon": round(row["lon"], 5),
                "region": str(reg_val) if reg_val else None,
                "comuna": str(com_val) if com_val else None,
                "sinap": str(sin_val) if sin_val else None,
                "eco_piso": str(eco_val) if eco_val else None,
                "es_rms": es_rms,
                "year": yr,
                "dt": dt or None,
                "loc": obs.get("place_guess") or "Chile",
                "desc": desc,
                "audio_url": file_url,
                "audio_ext": ext,
                "page": obs.get("uri") or f"https://www.inaturalist.org/observations/{oid}",
                "license": snd.get("license_code") or obs.get("license_code"),
                "rec": (obs.get("user") or {}).get("login"),
                "photo_url": photo_url,
            })

    # Compute clean summary counts
    sub_counts: dict[str, int] = {}
    origin_counts: dict[str, int] = {}
    for g in geophony_records:
        sub_counts[g["subtype"]] = sub_counts.get(g["subtype"], 0) + 1
        origin_counts[g["origin"]] = origin_counts.get(g["origin"], 0) + 1

    geo_payload = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "total_geophony_cl": len(geophony_records),
        "total_geophony_rms": sum(1 for g in geophony_records if g["es_rms"]),
        "by_subtype": sub_counts,
        "by_origin": origin_counts,
        "obs_descriptions_count": len(obs_descriptions),
        "obs_descriptions": obs_descriptions,
        "records": geophony_records,
    }
    geo_path = DATA_DIR / "inat_geofonia_chile.json"
    geo_path.write_text(json.dumps(geo_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  -> Guardado {geo_path.name}: {len(geophony_records)} registros ({geo_payload['total_geophony_rms']} en RMS).")
    print("  Subtipos:", sub_counts)
    print("  Orígenes:", origin_counts)


if __name__ == "__main__":
    main()
