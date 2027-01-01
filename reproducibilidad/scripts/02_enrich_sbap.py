# -*- coding: utf-8 -*-
"""Enriquecimiento SBAP oficial (geoportal.sbap.gob.cl) para Biofonia Chile & RMS.

Conecta el catalogo sonoro (GBIF + iNaturalist + COL) con los servicios REST
oficiales de la organizacion SBAP (8NxRqxz24n3Tl3kM):
- Especiemenes -> obtiene IDEspecie oficial del SBAP por taxonKey
- SINAP -> Sistema Nacional de Areas Protegidas vigente (incl. Santuarios)
- Ecosistemas_Terrestres -> pisos vegetacionales Luebert & Pliscoff
- Sitios_Ramsar, Reservas_de_la_Biosfera, Bienes_Nacionales_Protegidos, PlanesRecoge_PR
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import json
from pathlib import Path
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
HEADERS = {"User-Agent": "BiofoniaSBAPEnricher/1.0"}

SBAP_BASE = "https://services.arcgis.com/8NxRqxz24n3Tl3kM/arcgis/rest/services"
SBAP_LAYERS = {
    "sinap": {"url": f"{SBAP_BASE}/SINAP/FeatureServer/0", "batch": 50, "offset_deg": 0.0003},
    "ecosistemas_terrestres": {"url": f"{SBAP_BASE}/Ecosistemas_Terrestres/FeatureServer/0", "batch": 20, "offset_deg": 0.0004},
    "sitios_ramsar": {"url": f"{SBAP_BASE}/Sitios_Ramsar/FeatureServer/0", "batch": 20, "offset_deg": 0.0003},
    "reservas_biosfera": {"url": f"{SBAP_BASE}/Reservas_de_la_Biosfera/FeatureServer/0", "batch": 10, "offset_deg": 0.0004},
    "bienes_nacionales_protegidos": {"url": f"{SBAP_BASE}/Bienes_Nacionales_Protegidos/FeatureServer/0", "batch": 25, "offset_deg": 0.0003},
    "planes_recoge": {"url": f"{SBAP_BASE}/PlanesRecoge_PR/FeatureServer/0", "batch": 10, "offset_deg": 0.0004},
}
ESPECIEMENES_QUERY_URL = f"{SBAP_BASE}/Especiemenes/FeatureServer/0/query"


def get_json(
    session: requests.Session,
    url: str,
    params: dict[str, Any] | None = None,
    retries: int = 3,
    timeout: int = 35,
) -> dict[str, Any]:
    """Ejecuta un GET JSON con reintentos."""
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            r = session.get(url, params=params, headers=HEADERS, timeout=timeout)
            r.raise_for_status()
            return r.json()
        except Exception as exc:
            last_err = exc
            time.sleep(0.8 * (2**attempt))
    raise RuntimeError(f"Error consultando {url}: {last_err}")


def fetch_arcgis_layer_gdf(session: requests.Session, cfg: dict[str, Any], name: str) -> gpd.GeoDataFrame:
    """Descarga una capa poligonal oficial del SBAP en EPSG:4326."""
    layer_url = cfg["url"]
    batch_size = int(cfg["batch"])
    offset_deg = cfg.get("offset_deg")

    cnt_data = get_json(session, f"{layer_url}/query", {"where": "1=1", "returnCountOnly": "true", "f": "json"})
    total = int(cnt_data.get("count") or 0)
    print(f"[SBAP] {name}: total features = {total}")

    features: list[dict[str, Any]] = []
    offset = 0
    while offset < total:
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

        data = get_json(session, f"{layer_url}/query", params, timeout=45)
        batch = data.get("features", [])
        if not batch:
            break
        features.extend(batch)
        offset += len(batch)
        print(f"  -> {name}: {len(features)}/{total}")

    gdf = gpd.GeoDataFrame.from_features(features, crs="EPSG:4326")
    # Normalizar geometrias invalidas si existieran
    gdf["geometry"] = gdf["geometry"].buffer(0)
    return gdf


def query_sbap_species_id(taxon_key: int) -> dict[str, Any]:
    """Consulta IDEspecie oficial del SBAP en Especiemenes/FeatureServer/0 por taxonKey."""
    params = {
        "where": f"taxonKey = {taxon_key}",
        "outFields": "taxonKey,IDEspecie,scientificName,acceptedNameUsageID",
        "returnGeometry": "false",
        "resultRecordCount": 1,
        "f": "json",
    }
    for attempt in range(3):
        try:
            r = requests.get(ESPECIEMENES_QUERY_URL, params=params, headers=HEADERS, timeout=20)
            if r.status_code == 200:
                feats = r.json().get("features", [])
                if feats:
                    att = feats[0].get("attributes", {})
                    return {
                        "gbif_species_key": taxon_key,
                        "sbap_id_especie": str(att.get("IDEspecie")) if att.get("IDEspecie") is not None else None,
                        "sbap_scientific_name": att.get("scientificName"),
                        "sbap_accepted_usage_id": str(att.get("acceptedNameUsageID")) if att.get("acceptedNameUsageID") is not None else None,
                    }
                return {
                    "gbif_species_key": taxon_key,
                    "sbap_id_especie": None,
                    "sbap_scientific_name": None,
                    "sbap_accepted_usage_id": None,
                }
        except Exception:
            time.sleep(0.5 * (2**attempt))
    return {
        "gbif_species_key": taxon_key,
        "sbap_id_especie": None,
        "sbap_scientific_name": None,
        "sbap_accepted_usage_id": None,
    }


def enrich_sbap_species_ids(df_events: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Obtiene IDEspecie del SBAP para todos los taxonKey / speciesKey unicos."""
    cache_path = DATA_DIR / "cache_sbap_especies_map.csv"
    df_events = df_events.copy()
    df_events["lookup_tk"] = df_events["gbif_species_key"].fillna(df_events["gbif_taxon_key"])
    unique_tks = sorted({int(x) for x in df_events["lookup_tk"].dropna().unique()})

    existing_map: dict[int, dict[str, Any]] = {}
    if cache_path.exists():
        dfc = pd.read_csv(cache_path, dtype={"sbap_id_especie": str, "sbap_accepted_usage_id": str})
        for row in dfc.to_dict(orient="records"):
            existing_map[int(row["gbif_species_key"])] = row

    pending = [tk for tk in unique_tks if tk not in existing_map]
    print(f"[SBAP-ID] TaxonKeys unicos={len(unique_tks)} | En cache={len(existing_map)} | Por consultar={len(pending)}")

    if pending:
        done_cnt = 0
        with ThreadPoolExecutor(max_workers=10) as pool:
            futs = {pool.submit(query_sbap_species_id, tk): tk for tk in pending}
            for fut in as_completed(futs):
                res = fut.result()
                existing_map[res["gbif_species_key"]] = res
                done_cnt += 1
                if done_cnt % 100 == 0 or done_cnt == len(pending):
                    print(f"  -> SBAP IDEspecie: {done_cnt}/{len(pending)}")

        df_map = pd.DataFrame(sorted(existing_map.values(), key=lambda x: x["gbif_species_key"]))
        df_map.to_csv(cache_path, index=False, encoding="utf-8-sig")
    else:
        df_map = pd.DataFrame(sorted(existing_map.values(), key=lambda x: x["gbif_species_key"]))

    df_events = df_events.merge(
        df_map,
        left_on="lookup_tk",
        right_on="gbif_species_key",
        how="left",
        suffixes=("", "_sbapmap"),
    )
    df_events.drop(columns=["lookup_tk", "gbif_species_key_sbapmap"], errors="ignore", inplace=True)
    matched = int(df_events["sbap_id_especie"].notna().sum())
    print(f"[SBAP-ID] Cobertura IDEspecie sobre registros sonoros: {100.0 * matched / len(df_events):.2f}% ({matched}/{len(df_events)})")
    return df_events, df_map


def spatial_join_first(pts: gpd.GeoDataFrame, polys: gpd.GeoDataFrame, rename_cols: dict[str, str], flag_col: str) -> gpd.GeoDataFrame:
    """Ejecuta un spatial join izquierdo sin duplicar puntos por solapamiento poligonal."""
    keep = [c for c in rename_cols if c in polys.columns] + ["geometry"]
    sub = polys[keep].rename(columns=rename_cols)
    joined = gpd.sjoin(pts, sub, how="left", predicate="within")
    joined = joined[~joined.index.duplicated(keep="first")].drop(columns=["index_right"], errors="ignore")
    first_attr = next(iter(rename_cols.values()))
    joined[flag_col] = joined[first_attr].notna()
    return joined


def main() -> None:
    session = requests.Session()
    src_gpkg = DATA_DIR / "biofonia_chile_catalogo.gpkg"
    if not src_gpkg.exists():
        raise FileNotFoundError(f"No existe {src_gpkg}; ejecute primero 01_fetch_biofonia_catalog.py")

    df_events = pd.read_csv(DATA_DIR / "biofonia_chile_eventos.csv", low_memory=False)
    gdf_comunas = gpd.read_file(src_gpkg, layer="comunas_chile")
    gdf_rms_limite = gpd.read_file(src_gpkg, layer="rms_limite")
    gdf_cerros = gpd.read_file(src_gpkg, layer="rms_cerros_isla")

    # 1. Enriquecer IDEspecie del SBAP
    df_events, _ = enrich_sbap_species_ids(df_events)

    # Parsear fecha limpia tipo ISO/Timestamp para Time Slider de ArcGIS Pro
    dt_parsed = pd.to_datetime(df_events["event_datetime"], errors="coerce", utc=True)
    df_events["fecha_iso"] = dt_parsed.dt.strftime("%Y-%m-%d %H:%M:%S").fillna(
        pd.to_datetime(
            df_events["year"].fillna(1900).astype(int).astype(str)
            + "-"
            + df_events["month"].fillna(1).astype(int).astype(str).str.zfill(2)
            + "-"
            + df_events["day"].fillna(1).astype(int).astype(str).str.zfill(2),
            errors="coerce",
        ).dt.strftime("%Y-%m-%d 00:00:00")
    )

    gdf_pts = gpd.GeoDataFrame(
        df_events,
        geometry=[Point(xy) for xy in zip(df_events["lon"], df_events["lat"])],
        crs="EPSG:4326",
    )

    # 2. Descargar capas oficiales SBAP
    sbap_gdfs: dict[str, gpd.GeoDataFrame] = {}
    for key, cfg in SBAP_LAYERS.items():
        sbap_gdfs[key] = fetch_arcgis_layer_gdf(session, cfg, key)

    # 3. Cruces espaciales contra capas oficiales SBAP
    gdf_pts = spatial_join_first(
        gdf_pts,
        sbap_gdfs["sinap"],
        {
            "Nombre": "sinap_nombre",
            "Categoría": "sinap_categoria",
            "Codrnap": "sinap_codrnap",
            "Norma_Crea": "sinap_norma",
            "vigente": "sinap_vigente",
        },
        "en_sinap",
    )
    gdf_pts = spatial_join_first(
        gdf_pts,
        sbap_gdfs["ecosistemas_terrestres"],
        {
            "cod_etr": "eco_cod_etr",
            "codigo": "eco_codigo_lp",
            "piso": "eco_piso",
            "formacion": "eco_formacion",
        },
        "en_ecosistema_terrestre",
    )
    gdf_pts = spatial_join_first(
        gdf_pts,
        sbap_gdfs["sitios_ramsar"],
        {"nom_orig": "ramsar_nombre", "Codrnap": "ramsar_codrnap"},
        "en_sitio_ramsar",
    )
    gdf_pts = spatial_join_first(
        gdf_pts,
        sbap_gdfs["reservas_biosfera"],
        {"nom_orig": "biosfera_nombre", "Codrnap": "biosfera_codrnap"},
        "en_reserva_biosfera",
    )
    gdf_pts = spatial_join_first(
        gdf_pts,
        sbap_gdfs["bienes_nacionales_protegidos"],
        {"nom_orig": "bnp_nombre", "cod_ap": "bnp_cod_ap"},
        "en_bnp",
    )
    gdf_pts = spatial_join_first(
        gdf_pts,
        sbap_gdfs["planes_recoge"],
        {"ID_Plan": "recoge_id_plan", "recoge": "recoge_nombre"},
        "en_plan_recoge",
    )

    gdf_rms = gdf_pts[gdf_pts["es_rms"] == True].copy()  # noqa: E712

    # 4. Filtrar capas SBAP que intersectan la RMS para el mapa piloto
    rms_geom = gdf_rms_limite.geometry.union_all()
    sinap_rms = sbap_gdfs["sinap"][sbap_gdfs["sinap"].intersects(rms_geom)].copy()
    eco_rms = gpd.clip(sbap_gdfs["ecosistemas_terrestres"], gdf_rms_limite)
    comunas_rms = gdf_comunas[gdf_comunas["REGION"].astype(str).str.contains("Metropolitana", case=False, na=False)].copy()

    # 5. Calcular brechas bioacusticas por unidad SINAP (Chile y RMS)
    sinap_stats = (
        gdf_pts[gdf_pts["en_sinap"] == True]  # noqa: E712
        .groupby("sinap_nombre", dropna=False)
        .agg(
            audios_total=("event_uid", "count"),
            audios_wav=("audio_ext", lambda s: int((s == "wav").sum())),
            especies_col_unicas=("col_id", "nunique"),
            especies_sbap_unicas=("sbap_id_especie", "nunique"),
            anio_min=("year", "min"),
            anio_max=("year", "max"),
        )
        .reset_index()
    )
    df_sinap_brechas = (
        sbap_gdfs["sinap"][["Nombre", "Categoría", "Codrnap", "Región", "Sup_Dec_ha", "vigente"]]
        .merge(sinap_stats, left_on="Nombre", right_on="sinap_nombre", how="left")
        .drop(columns=["sinap_nombre"])
    )
    for col in ["audios_total", "audios_wav", "especies_col_unicas", "especies_sbap_unicas"]:
        df_sinap_brechas[col] = df_sinap_brechas[col].fillna(0).astype(int)
    df_sinap_brechas = df_sinap_brechas.sort_values(["audios_total", "Sup_Dec_ha"], ascending=[False, False])

    # 6. Tabla maestra de especies con SBAP IDEspecie + COL + GBIF
    df_species = (
        gdf_pts.groupby(["sbap_id_especie", "col_id", "col_canonical_name", "col_rank", "col_status"], dropna=False)
        .agg(
            gbif_species_key=("gbif_species_key", "first"),
            sbap_scientific_name=("sbap_scientific_name", "first"),
            class_name=("class_name", "first"),
            order_name=("order_name", "first"),
            family=("family", "first"),
            total_cl=("event_uid", "count"),
            wav_cl=("audio_ext", lambda s: int((s == "wav").sum())),
            m4a_cl=("audio_ext", lambda s: int((s == "m4a").sum())),
            mp3_cl=("audio_ext", lambda s: int((s == "mp3").sum())),
            en_sinap_cl=("en_sinap", "sum"),
            total_rms=("es_rms", "sum"),
            wav_rms=("audio_ext", lambda s: int(((s == "wav") & gdf_pts.loc[s.index, "es_rms"]).sum())),
            year_min=("year", "min"),
            year_max=("year", "max"),
        )
        .reset_index()
        .sort_values("total_cl", ascending=False)
    )

    # 7. Exportar GeoPackage enriquecido + CSVs
    out_gpkg = DATA_DIR / "biofonia_sbap_chile.gpkg"
    if out_gpkg.exists():
        out_gpkg.unlink()

    gdf_pts.to_file(out_gpkg, layer="eventos_sonoros_chile", driver="GPKG")
    gdf_rms.to_file(out_gpkg, layer="eventos_sonoros_rms", driver="GPKG")
    sbap_gdfs["sinap"].to_file(out_gpkg, layer="sinap_chile", driver="GPKG")
    sinap_rms.to_file(out_gpkg, layer="sinap_rms", driver="GPKG")
    sbap_gdfs["ecosistemas_terrestres"].to_file(out_gpkg, layer="ecosistemas_terrestres_chile", driver="GPKG")
    eco_rms.to_file(out_gpkg, layer="ecosistemas_terrestres_rms", driver="GPKG")
    sbap_gdfs["sitios_ramsar"].to_file(out_gpkg, layer="sitios_ramsar_chile", driver="GPKG")
    sbap_gdfs["reservas_biosfera"].to_file(out_gpkg, layer="reservas_biosfera_chile", driver="GPKG")
    sbap_gdfs["bienes_nacionales_protegidos"].to_file(out_gpkg, layer="bienes_nacionales_chile", driver="GPKG")
    sbap_gdfs["planes_recoge"].to_file(out_gpkg, layer="planes_recoge_chile", driver="GPKG")
    gdf_comunas.to_file(out_gpkg, layer="comunas_chile", driver="GPKG")
    comunas_rms.to_file(out_gpkg, layer="comunas_rms", driver="GPKG")
    gdf_rms_limite.to_file(out_gpkg, layer="rms_limite", driver="GPKG")
    gdf_cerros.to_file(out_gpkg, layer="rms_cerros_isla", driver="GPKG")

    gdf_pts.drop(columns="geometry").to_csv(DATA_DIR / "biofonia_sbap_chile_eventos.csv", index=False, encoding="utf-8-sig")
    gdf_rms.drop(columns="geometry").to_csv(DATA_DIR / "biofonia_sbap_rms_eventos.csv", index=False, encoding="utf-8-sig")
    df_species.to_csv(DATA_DIR / "especies_sbap_col_gbif.csv", index=False, encoding="utf-8-sig")
    df_sinap_brechas.to_csv(DATA_DIR / "sinap_brechas_bioacusticas.csv", index=False, encoding="utf-8-sig")

    sinap_rms_names = set(sinap_rms["Nombre"].dropna())
    brechas_rms = df_sinap_brechas[df_sinap_brechas["Nombre"].isin(sinap_rms_names)]
    etl_meta = {}
    etl_path = DATA_DIR / "resumen_etl.json"
    if etl_path.exists():
        etl_meta = json.loads(etl_path.read_text(encoding="utf-8"))

    summary = {
        "fecha_corte": etl_meta.get("fecha_corte") or datetime.now().strftime("%Y-%m-%d"),
        "generated_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "year_min_chile": int(gdf_pts["year"].dropna().min()) if gdf_pts["year"].notna().any() else None,
        "year_max_chile": int(gdf_pts["year"].dropna().max()) if gdf_pts["year"].notna().any() else None,
        "col_id_coverage_pct": round(100.0 * float(gdf_pts["col_id"].notna().mean()), 2),
        "total_chile": int(len(gdf_pts)),
        "sbap_id_especie_coverage_pct": round(100.0 * float(gdf_pts["sbap_id_especie"].notna().mean()), 2),
        "unique_sbap_id_especie_chile": int(gdf_pts["sbap_id_especie"].nunique(dropna=True)),
        "unique_col_id_chile": int(gdf_pts["col_id"].nunique(dropna=True)),
        "en_sinap_chile": int(gdf_pts["en_sinap"].sum()),
        "sinap_unidades_con_audio_chile": int((df_sinap_brechas["audios_total"] > 0).sum()),
        "sinap_unidades_totales_chile": int(len(df_sinap_brechas)),
        "en_sitio_ramsar_chile": int(gdf_pts["en_sitio_ramsar"].sum()),
        "en_reserva_biosfera_chile": int(gdf_pts["en_reserva_biosfera"].sum()),
        "en_bnp_chile": int(gdf_pts["en_bnp"].sum()),
        "total_rms": int(len(gdf_rms)),
        "en_sinap_rms": int(gdf_rms["en_sinap"].sum()),
        "sinap_rms_unidades": brechas_rms[["Nombre", "Categoría", "Sup_Dec_ha", "audios_total", "audios_wav", "especies_sbap_unicas"]].to_dict(orient="records"),
        "top_ecosistemas_rms": gdf_rms["eco_piso"].value_counts().head(10).to_dict() if "eco_piso" in gdf_rms.columns else {},
        "top_species_sbap_rms": df_species[df_species["total_rms"] > 0][["sbap_id_especie", "col_id", "col_canonical_name", "gbif_species_key", "total_rms", "wav_rms"]].head(10).to_dict(orient="records"),
    }
    with open(DATA_DIR / "resumen_sbap.json", "w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=2)

    print("\n=== RESUMEN FINAL CRUCE SBAP ===")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
