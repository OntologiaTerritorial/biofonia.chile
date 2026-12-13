# -*- coding: utf-8 -*-
"""Genera el Libro Digital Interactivo de Biofonia Chile & RMS (estilo IDE CIT).

Version auditada bidireccionalmente (v2.0):
- Prosa cientifica descriptiva y explicativa en 7 capitulos
- Citas en texto APA 7 vinculadas bidireccionalmente a la Bibliografia (Cap. 7)
- Tablas diagnosticas completas calculadas directamente desde los CSV/GPKG reales
- Mapa interactivo Leaflet + MarkerCluster + Estacion de escucha audio en vivo
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import geopandas as gpd
import pandas as pd

from book_templates import INDEX_HTML, STYLES_CSS

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BOOK_DIR = BASE_DIR / "libro"
BOOK_DIR.mkdir(parents=True, exist_ok=True)


def clean_val(v: Any) -> Any:
    """Convierte NaN/numpy a tipos nativos JSON seguros."""
    if pd.isna(v):
        return None
    if hasattr(v, "item"):
        return v.item()
    return v


def gdf_to_compact_geojson(gdf: gpd.GeoDataFrame, cols: list[str], simplify_tol: float | None = 0.0008) -> dict[str, Any]:
    """Convierte un GeoDataFrame a GeoJSON ligero."""
    sub = gdf[[c for c in cols if c in gdf.columns] + ["geometry"]].copy()
    if simplify_tol is not None and not sub.empty:
        sub["geometry"] = sub["geometry"].simplify(simplify_tol, preserve_topology=True)
    return json.loads(sub.to_json(drop_id=True))


def normalize_license_group(lic: str | None) -> str:
    """Agrupa variantes de URLs/codigos de licencia en categorias limpias."""
    s = str(lic or "").strip().lower()
    if not s or s == "nan":
        return "Sin especificar"
    if "zero" in s or s == "cc0":
        return "CC0 (Dominio público)"
    if "by-nc-sa" in s:
        return "CC BY-NC-SA (No comercial, compartir igual)"
    if "by-nc-nd" in s:
        return "CC BY-NC-ND (No comercial, sin derivadas)"
    if "by-nc" in s:
        return "CC BY-NC (Atribución no comercial)"
    if "/by/" in s or s == "cc-by":
        return "CC BY (Atribución abierta)"
    if "borror" in s:
        return "Copyright Borror Lab (uso académico)"
    return str(lic)


def build_book_data() -> dict[str, Any]:
    """Construye el objeto JSON maestro auditado desde los datos reales."""
    gpkg = DATA_DIR / "biofonia_sbap_chile.gpkg"
    df_cl = pd.read_csv(DATA_DIR / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    df_rms = pd.read_csv(DATA_DIR / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    df_sp = pd.read_csv(DATA_DIR / "especies_sbap_col_gbif.csv", low_memory=False)
    df_brechas = pd.read_csv(DATA_DIR / "sinap_brechas_bioacusticas.csv", low_memory=False)
    with open(DATA_DIR / "resumen_sbap.json", "r", encoding="utf-8") as fh:
        resumen_sbap = json.load(fh)
    with open(DATA_DIR / "resumen_etl.json", "r", encoding="utf-8") as fh:
        resumen_etl = json.load(fh)
    media_path = DATA_DIR / "rms_media_enrichment.json"
    media_enrich = json.loads(media_path.read_text(encoding="utf-8")) if media_path.exists() else {"inat_media": {}, "wiki_places": {}}
    inat_media = media_enrich.get("inat_media", {})
    wiki_places = media_enrich.get("wiki_places", {})

    taxa_path = DATA_DIR / "taxa_es_enrichment.json"
    taxa_by_name = json.loads(taxa_path.read_text(encoding="utf-8")).get("taxa_by_name", {}) if taxa_path.exists() else {}

    geo_path = DATA_DIR / "inat_geofonia_chile.json"
    geo_data = json.loads(geo_path.read_text(encoding="utf-8")) if geo_path.exists() else {"records": [], "by_subtype": {}, "total_geophony_cl": 0, "total_geophony_rms": 0}
    geo_by_uid = {str(g["id"]): g for g in geo_data.get("records", [])}

    spec_path = DATA_DIR / "spectral_profiles.json"
    spec_data = json.loads(spec_path.read_text(encoding="utf-8")) if spec_path.exists() else {"profiles_by_id": {}, "profiles_by_species": {}, "profiles_by_geophony_subtype": {}, "carousel": []}
    profiles_by_id = spec_data.get("profiles_by_id", {})
    profiles_by_species = spec_data.get("profiles_by_species", {})
    profiles_by_geophony_subtype = spec_data.get("profiles_by_geophony_subtype", {})
    default_bio_id = spec_data.get("default_bio_id")
    carousel_items = []
    for item in spec_data.get("carousel", []):
        it = dict(item)
        if isinstance(it.get("photo_url"), str) and it["photo_url"].startswith("http://"):
            it["photo_url"] = "https://" + it["photo_url"][7:]
        carousel_items.append(it)

    # 1. Serie temporal nacional por año y formato
    df_cl_yr = df_cl[df_cl["year"].notna()].copy()
    df_cl_yr["year"] = df_cl_yr["year"].astype(int)
    yr_piv = (
        df_cl_yr.pivot_table(index="year", columns="audio_ext", values="event_uid", aggfunc="count", fill_value=0)
        .reset_index()
        .sort_values("year")
    )
    temporal_cl = {
        "years": [int(x) for x in yr_piv["year"]],
        "wav": [int(x) for x in yr_piv.get("wav", pd.Series([0] * len(yr_piv)))],
        "m4a": [int(x) for x in yr_piv.get("m4a", pd.Series([0] * len(yr_piv)))],
        "mp3": [int(x) for x in yr_piv.get("mp3", pd.Series([0] * len(yr_piv)))],
    }

    # 2. Serie mensual RMS
    df_rms_mo = df_rms[df_rms["month"].notna()].copy()
    df_rms_mo["month"] = df_rms_mo["month"].astype(int)
    mo_counts = df_rms_mo.groupby("month")["event_uid"].count().reindex(range(1, 13), fill_value=0)
    monthly_rms = [int(x) for x in mo_counts.values]

    # 3. Franjas horarias RMS
    hr_order = [
        "Madrugada (00-05 h)",
        "Amanecer (06-09 h)",
        "Mañana (10-12 h)",
        "Tarde (13-17 h)",
        "Atardecer (18-20 h)",
        "Noche (21-23 h)",
    ]
    hr_bins = pd.cut(
        df_rms["hour_local"],
        bins=[-1, 5, 9, 12, 17, 20, 24],
        labels=hr_order,
    )
    hr_df = (
        pd.DataFrame({"franja": hr_bins, "ext": df_rms["audio_ext"]})
        .dropna(subset=["franja"])
        .groupby("franja", observed=False)
        .agg(total=("ext", "count"), wav=("ext", lambda s: int((s == "wav").sum())))
        .reindex(hr_order)
        .reset_index()
    )
    horarios_rms = [
        {"franja": str(r.franja), "total": int(r.total), "wav": int(r.wav)}
        for r in hr_df.itertuples(index=False)
    ]

    # 4. Distribucion regional completa (incluyendo sin poligono comunal / offshore)
    df_cl_reg = df_cl.copy()
    df_cl_reg["region_lbl"] = df_cl_reg["REGION"].fillna("Sin polígono comunal (borde/marino)")
    reg_df = (
        df_cl_reg.groupby("region_lbl")
        .agg(
            total=("event_uid", "count"),
            wav=("audio_ext", lambda s: int((s == "wav").sum())),
            m4a=("audio_ext", lambda s: int((s == "m4a").sum())),
            mp3=("audio_ext", lambda s: int((s == "mp3").sum())),
            sinap=("en_sinap", "sum"),
            col_unicos=("col_id", "nunique"),
            sbap_unicos=("sbap_id_especie", "nunique"),
        )
        .reset_index()
        .sort_values("total", ascending=False)
    )
    regional_cl_full = [
        {
            "region": str(r.region_lbl),
            "total": int(r.total),
            "wav": int(r.wav),
            "m4a": int(r.m4a),
            "mp3": int(r.mp3),
            "sinap": int(r.sinap),
            "col_unicos": int(r.col_unicos),
            "sbap_unicos": int(r.sbap_unicos),
        }
        for r in reg_df.itertuples(index=False)
    ]
    regional_cl_plot = sorted(
        [x for x in regional_cl_full if "Sin polígono" not in x["region"]],
        key=lambda x: x["total"],
    )

    # 5. Taxonomia por Clase (Chile + RMS)
    df_cl_cls = df_cl.copy()
    df_cl_cls["cls_lbl"] = df_cl_cls["class_name"].fillna("Sin clase asignada (iNat/identificación parcial)")
    cls_df = (
        df_cl_cls.groupby("cls_lbl")
        .agg(
            total_cl=("event_uid", "count"),
            wav_cl=("audio_ext", lambda s: int((s == "wav").sum())),
            m4a_cl=("audio_ext", lambda s: int((s == "m4a").sum())),
            mp3_cl=("audio_ext", lambda s: int((s == "mp3").sum())),
            col_unicos=("col_id", "nunique"),
            sbap_unicos=("sbap_id_especie", "nunique"),
            total_rms=("es_rms", "sum"),
        )
        .reset_index()
        .sort_values("total_cl", ascending=False)
    )
    taxonomia_cl = [
        {
            "clase": str(r.cls_lbl),
            "total_cl": int(r.total_cl),
            "wav_cl": int(r.wav_cl),
            "m4a_cl": int(r.m4a_cl),
            "mp3_cl": int(r.mp3_cl),
            "col_unicos": int(r.col_unicos),
            "sbap_unicos": int(r.sbap_unicos),
            "total_rms": int(r.total_rms),
        }
        for r in cls_df.itertuples(index=False)
    ]

    # 6. Datasets / Fuentes origen
    ds_df = (
        df_cl.groupby(["source", "dataset_name"], dropna=False)
        .agg(
            total_cl=("event_uid", "count"),
            wav_cl=("audio_ext", lambda s: int((s == "wav").sum())),
            m4a_cl=("audio_ext", lambda s: int((s == "m4a").sum())),
            mp3_cl=("audio_ext", lambda s: int((s == "mp3").sum())),
            total_rms=("es_rms", "sum"),
        )
        .reset_index()
        .sort_values("total_cl", ascending=False)
    )
    datasets_cl = [
        {
            "source": str(r.source),
            "dataset": str(r.dataset_name),
            "total_cl": int(r.total_cl),
            "wav_cl": int(r.wav_cl),
            "m4a_cl": int(r.m4a_cl),
            "mp3_cl": int(r.mp3_cl),
            "total_rms": int(r.total_rms),
        }
        for r in ds_df.itertuples(index=False)
    ]

    # 7. Licencias agrupadas
    df_cl["lic_group"] = df_cl["license"].map(normalize_license_group)
    lic_df = (
        df_cl.groupby("lic_group")
        .agg(
            total_cl=("event_uid", "count"),
            wav_cl=("audio_ext", lambda s: int((s == "wav").sum())),
        )
        .reset_index()
        .sort_values("total_cl", ascending=False)
    )
    licencias_cl = [
        {"licencia": str(r.lic_group), "total_cl": int(r.total_cl), "wav_cl": int(r.wav_cl)}
        for r in lic_df.itertuples(index=False)
    ]

    # 8. Ecosistemas terrestres RMS (Luebert & Pliscoff)
    df_rms_eco = df_rms.copy()
    df_rms_eco["eco_cod_etr"] = df_rms_eco["eco_cod_etr"].fillna("URBANO / SIN_PISO")
    df_rms_eco["eco_codigo_lp"] = df_rms_eco["eco_codigo_lp"].fillna("—")
    df_rms_eco["eco_piso"] = df_rms_eco["eco_piso"].fillna("Área urbana / matriz intervenida sin piso remanente")
    df_rms_eco["eco_formacion"] = df_rms_eco["eco_formacion"].fillna("Antropogénico / No clasificado")
    eco_df = (
        df_rms_eco.groupby(["eco_cod_etr", "eco_codigo_lp", "eco_piso", "eco_formacion"])
        .agg(
            total_rms=("event_uid", "count"),
            wav_rms=("audio_ext", lambda s: int((s == "wav").sum())),
            sbap_unicos=("sbap_id_especie", "nunique"),
        )
        .reset_index()
        .sort_values("total_rms", ascending=False)
    )
    ecosistemas_rms_tbl = [
        {
            "cod_etr": str(r.eco_cod_etr),
            "codigo_lp": str(r.eco_codigo_lp),
            "piso": str(r.eco_piso),
            "formacion": str(r.eco_formacion),
            "total_rms": int(r.total_rms),
            "wav_rms": int(r.wav_rms),
            "sbap_unicos": int(r.sbap_unicos),
        }
        for r in eco_df.itertuples(index=False)
    ]

    # 9. Metricas de calidad de datos
    calidad = {
        "hora_exacta_cl": int(df_cl["hour_local"].notna().sum()),
        "hora_exacta_cl_pct": round(100.0 * float(df_cl["hour_local"].notna().mean()), 1),
        "hora_exacta_rms": int(df_rms["hour_local"].notna().sum()),
        "hora_exacta_rms_pct": round(100.0 * float(df_rms["hour_local"].notna().mean()), 1),
        "incertidumbre_cl_n": int(df_cl["coord_uncertainty_m"].notna().sum()),
        "incertidumbre_cl_mediana_m": float(df_cl["coord_uncertainty_m"].dropna().median()),
        "incertidumbre_rms_mediana_m": float(df_rms["coord_uncertainty_m"].dropna().median()),
    }

    # 10. Capas vectoriales RMS para Leaflet
    sinap_rms_gdf = gpd.read_file(gpkg, layer="sinap_rms")
    comunas_rms_gdf = gpd.read_file(gpkg, layer="comunas_rms")
    cerros_rms_gdf = gpd.read_file(gpkg, layer="rms_cerros_isla")
    rms_lim_gdf = gpd.read_file(gpkg, layer="rms_limite")

    brecha_cols = df_brechas[["Nombre", "audios_total", "audios_wav", "especies_sbap_unicas", "especies_col_unicas"]]
    sinap_rms_gdf = sinap_rms_gdf.merge(brecha_cols, on="Nombre", how="left")

    sinap_rms_geo = gdf_to_compact_geojson(
        sinap_rms_gdf,
        ["Nombre", "Categoría", "Codrnap", "Sup_Dec_ha", "audios_total", "audios_wav", "especies_sbap_unicas"],
        simplify_tol=0.0008,
    )
    comunas_rms_geo = gdf_to_compact_geojson(comunas_rms_gdf, ["COMUNA", "PROVINCIA"], simplify_tol=0.0008)
    cerros_rms_geo = gdf_to_compact_geojson(cerros_rms_gdf, ["nombre", "comunas", "altitud", "cob_arbore"], simplify_tol=None)
    rms_lim_geo = gdf_to_compact_geojson(rms_lim_gdf, ["REGION"], simplify_tol=0.001)

    # Asociar cada punto RMS con el Cerro Isla mas cercano (<= 1.8 km) si aplica
    cerros_utm = cerros_rms_gdf.to_crs(32719)
    rms_pts_gdf = gpd.GeoDataFrame(
        df_rms[["event_uid", "lon", "lat"]],
        geometry=gpd.points_from_xy(df_rms["lon"], df_rms["lat"]),
        crs="EPSG:4326",
    ).to_crs(32719)
    nearest_cerro_by_uid: dict[str, str] = {}
    if not cerros_utm.empty and not rms_pts_gdf.empty:
        joined_c = gpd.sjoin_nearest(
            rms_pts_gdf,
            cerros_utm[["nombre", "geometry"]],
            how="left",
            max_distance=1800,
            distance_col="dist_cerro_m",
        )
        joined_c = joined_c[~joined_c.index.duplicated(keep="first")]
        for row_c in joined_c.itertuples(index=False):
            if pd.notna(row_c.nombre):
                nearest_cerro_by_uid[str(row_c.event_uid)] = str(row_c.nombre)

    rms_events = []
    for r in df_rms.itertuples(index=False):
        uid = clean_val(r.event_uid)
        inat_id = None
        if pd.notna(r.inat_obs_id):
            try:
                inat_id = str(int(float(r.inat_obs_id)))
            except Exception:
                inat_id = str(r.inat_obs_id)
        m_info = inat_media.get(inat_id or "", {})
        loc_txt = m_info.get("place_guess") or clean_val(r.locality_raw)
        sinap_nm = clean_val(r.sinap_nombre)
        cerro_nm = nearest_cerro_by_uid.get(str(uid))
        place_ref_key = sinap_nm if (sinap_nm and sinap_nm in wiki_places) else (cerro_nm if (cerro_nm and cerro_nm in wiki_places) else None)
        sp_canonical = clean_val(r.col_canonical_name) or clean_val(r.species) or clean_val(r.scientific_name) or "Sin determinar"
        tx_info = {}
        for cand_sp in (clean_val(r.col_canonical_name), clean_val(r.species), clean_val(r.scientific_name)):
            if cand_sp and cand_sp in taxa_by_name:
                tx_info = taxa_by_name[cand_sp]
                break
        g_info = geo_by_uid.get(str(uid))
        is_soundscape = bool("Soundscape" in str(r.dataset_name or "") or str(r.scientific_name or "") == "Animalia")
        geo_sub = g_info.get("subtype") if g_info else None
        spec_id = (
            str(uid) if str(uid) in profiles_by_id
            else (
                profiles_by_species.get(sp_canonical)
                or (profiles_by_geophony_subtype.get(geo_sub) if geo_sub else None)
                or (profiles_by_geophony_subtype.get("Paisaje sonoro ambiental (mixto)") if is_soundscape else None)
                or default_bio_id
            )
        )
        spec_exact = bool(str(uid) in profiles_by_id)
        ref_url = tx_info.get("ref_photo_url")
        if isinstance(ref_url, str) and ref_url.startswith("http://"):
            ref_url = "https://" + ref_url[7:]
        obs_img = m_info.get("photo_url")
        if isinstance(obs_img, str) and obs_img.startswith("http://"):
            obs_img = "https://" + obs_img[7:]
        rms_events.append(
            {
                "id": uid,
                "src": clean_val(r.source),
                "ds": clean_val(r.dataset_name),
                "sbap": clean_val(r.sbap_id_especie),
                "col": clean_val(r.col_id),
                "gbif": int(r.gbif_species_key) if pd.notna(r.gbif_species_key) else None,
                "sp": sp_canonical,
                "sp_es": tx_info.get("name_es"),
                "sp_org": tx_info.get("origin_cl"),
                "sp_iucn": tx_info.get("iucn_status"),
                "cls": clean_val(r.class_name),
                "ord": clean_val(r.order_name),
                "fam": clean_val(r.family),
                "dt": clean_val(r.fecha_iso),
                "yr": int(r.year) if pd.notna(r.year) else None,
                "mo": int(r.month) if pd.notna(r.month) else None,
                "hr": int(r.hour_local) if pd.notna(r.hour_local) else None,
                "lat": round(float(r.lat), 5),
                "lon": round(float(r.lon), 5),
                "com": clean_val(r.COMUNA),
                "sinap": sinap_nm,
                "scat": clean_val(r.sinap_categoria),
                "eco": clean_val(r.eco_piso),
                "loc": loc_txt,
                "cerro": cerro_nm,
                "pref": place_ref_key,
                "img": obs_img,
                "img_attr": m_info.get("photo_attr"),
                "ref_img": ref_url,
                "ref_attr": tx_info.get("ref_photo_attr"),
                "desc": m_info.get("obs_desc") or (g_info.get("desc") if g_info else None),
                "is_sc": is_soundscape,
                "geo_sub": g_info.get("subtype") if g_info else None,
                "spec_id": spec_id,
                "spec_exact": spec_exact,
                "url": clean_val(r.audio_url),
                "direct": bool("static.inaturalist.org" in str(clean_val(r.audio_url) or "")),
                "ext": clean_val(r.audio_ext),
                "lic": clean_val(r.license),
                "rec": clean_val(r.recorded_by),
                "page": clean_val(r.source_page_url),
            }
        )

    species_rows = []
    for r in df_sp.itertuples(index=False):
        nm = clean_val(r.col_canonical_name) or clean_val(r.sbap_scientific_name) or "Sin nombre"
        tx_info = taxa_by_name.get(nm) or taxa_by_name.get(clean_val(r.sbap_scientific_name) or "", {})
        species_rows.append(
            {
                "sbap": clean_val(r.sbap_id_especie),
                "col": clean_val(r.col_id),
                "gbif": int(r.gbif_species_key) if pd.notna(r.gbif_species_key) else None,
                "name": nm,
                "name_es": tx_info.get("name_es"),
                "origin": tx_info.get("origin_cl"),
                "iucn": tx_info.get("iucn_status"),
                "cls": clean_val(r.class_name),
                "fam": clean_val(r.family),
                "cl": int(r.total_cl),
                "wav_cl": int(r.wav_cl),
                "rms": int(r.total_rms),
                "wav_rms": int(r.wav_rms),
                "sinap_cl": int(r.en_sinap_cl),
                "ymin": int(r.year_min) if pd.notna(r.year_min) else None,
                "ymax": int(r.year_max) if pd.notna(r.year_max) else None,
            }
        )

    # Eventos de geofonía y paisajes sonoros (Chile + RMS)
    rms_by_uid = {e["id"]: e for e in rms_events}
    geophony_events = []
    for g in geo_data.get("records", []):
        uid = str(g["id"])
        rms_match = rms_by_uid.get(uid)
        tx_info = taxa_by_name.get(str(g.get("taxon_context") or ""), {})
        ph_url = g.get("photo_url") or (rms_match.get("img") if rms_match else None)
        ref_ph = tx_info.get("ref_photo_url")
        if isinstance(ph_url, str) and ph_url.startswith("http://"):
            ph_url = "https://" + ph_url[7:]
        if isinstance(ref_ph, str) and ref_ph.startswith("http://"):
            ref_ph = "https://" + ref_ph[7:]
        geophony_events.append(
            {
                "id": uid,
                "src": g.get("source"),
                "ds": g.get("dataset"),
                "sbap": rms_match.get("sbap") if rms_match else None,
                "col": rms_match.get("col") if rms_match else None,
                "gbif": rms_match.get("gbif") if rms_match else None,
                "sp": g.get("subtype") or "Geofonía / Paisaje sonoro",
                "sp_es": g.get("taxon_context") or "Ambiente natural",
                "sp_org": "Geofonía",
                "sp_iucn": None,
                "cls": "Geofonía",
                "fam": g.get("origin"),
                "dt": g.get("dt"),
                "yr": g.get("year"),
                "lat": g.get("lat"),
                "lon": g.get("lon"),
                "com": g.get("comuna") or g.get("region") or "Chile",
                "sinap": g.get("sinap"),
                "eco": g.get("eco_piso") or "Ambiente regional / cuenca",
                "loc": g.get("loc"),
                "cerro": rms_match.get("cerro") if rms_match else None,
                "pref": rms_match.get("pref") if rms_match else None,
                "img": ph_url,
                "img_attr": rms_match.get("img_attr") if rms_match else None,
                "ref_img": ref_ph,
                "ref_attr": tx_info.get("ref_photo_attr"),
                "desc": g.get("desc"),
                "is_sc": True,
                "geo_sub": g.get("subtype"),
                "es_rms": bool(g.get("es_rms")),
                "spec_id": uid if uid in profiles_by_id else (profiles_by_geophony_subtype.get(g.get("subtype")) or profiles_by_species.get(str(g.get("taxon_context") or "")) or default_bio_id),
                "spec_exact": bool(uid in profiles_by_id),
                "url": g.get("audio_url"),
                "direct": bool("static.inaturalist.org" in str(g.get("audio_url") or "")),
                "ext": g.get("audio_ext"),
                "lic": g.get("license"),
                "rec": g.get("rec"),
                "page": g.get("page"),
            }
        )

    sinap_rms_tbl = [
        {k: clean_val(v) for k, v in row.items()}
        for row in resumen_sbap.get("sinap_rms_unidades", [])
    ]

    return {
        "meta": {
            "titulo": "Observatorio Bioacústico Territorial de Chile y Piloto Región Metropolitana",
            "version": "2.0-auditada",
            "fecha_corte": "2026-12-12",
            "fuentes": [
                "GBIF Occurrence API",
                "iNaturalist API",
                "Catalogue of Life (xcol)",
                "Geoportal SIB-SBAP (8NxRqxz24n3Tl3kM)",
                "IDE / ESRI Chile",
            ],
        },
        "kpis": {
            "total_chile": resumen_sbap["total_chile"],
            "by_format_chile": resumen_etl["by_format_chile"],
            "year_min_chile": resumen_etl["year_min_chile"],
            "year_max_chile": resumen_etl["year_max_chile"],
            "col_pct": resumen_etl["col_id_coverage_pct"],
            "unique_col": resumen_etl["unique_col_ids_chile"],
            "sbap_pct": resumen_sbap["sbap_id_especie_coverage_pct"],
            "unique_sbap": resumen_sbap["unique_sbap_id_especie_chile"],
            "en_sinap_chile": resumen_sbap["en_sinap_chile"],
            "sinap_con_audio": resumen_sbap["sinap_unidades_con_audio_chile"],
            "sinap_total": resumen_sbap["sinap_unidades_totales_chile"],
            "en_sitio_ramsar_chile": resumen_sbap["en_sitio_ramsar_chile"],
            "en_reserva_biosfera_chile": resumen_sbap["en_reserva_biosfera_chile"],
            "en_bnp_chile": resumen_sbap["en_bnp_chile"],
            "total_rms": resumen_sbap["total_rms"],
            "by_format_rms": resumen_etl["by_format_rms"],
            "unique_col_rms": resumen_etl["unique_col_ids_rms"],
            "en_sinap_rms": resumen_sbap["en_sinap_rms"],
        },
        "calidad": calidad,
        "charts": {
            "temporal_cl": temporal_cl,
            "monthly_rms": monthly_rms,
            "horarios_rms": horarios_rms,
            "regional_cl": regional_cl_plot,
            "regional_cl_full": regional_cl_full,
            "top_comunas_rms": resumen_etl["top_comunas_rms"],
            "top_ecosistemas_rms": resumen_sbap["top_ecosistemas_rms"],
        },
        "tables": {
            "taxonomia_cl": taxonomia_cl,
            "datasets_cl": datasets_cl,
            "licencias_cl": licencias_cl,
            "ecosistemas_rms": ecosistemas_rms_tbl,
        },
        "sinap_rms_table": sinap_rms_tbl,
        "species": species_rows,
        "rms_events": rms_events,
        "geophony": {
            "total_cl": geo_data.get("total_geophony_cl", len(geophony_events)),
            "total_rms": geo_data.get("total_geophony_rms", sum(1 for x in geophony_events if x["es_rms"])),
            "by_subtype": geo_data.get("by_subtype", {}),
            "events": geophony_events,
        },
        "spectral": {
            "profiles_by_id": profiles_by_id,
            "profiles_by_species": profiles_by_species,
            "profiles_by_geophony_subtype": profiles_by_geophony_subtype,
            "default_bio_id": default_bio_id,
            "carousel": carousel_items,
        },
        "places": wiki_places,
        "layers": {
            "rms_limite": rms_lim_geo,
            "comunas_rms": comunas_rms_geo,
            "sinap_rms": sinap_rms_geo,
            "cerros_rms": cerros_rms_geo,
        },
    }



def main() -> None:
    data = build_book_data()
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    inline_data_js = f"window.BIOFONIA_BOOK_DATA = {data_json};"

    html = INDEX_HTML.replace("/* __BIOFONIA_INLINE_CSS__ */", STYLES_CSS, 1)
    assert html != INDEX_HTML, "No se encontro marcador CSS inline"
    html_with_data = html.replace("/* __BIOFONIA_INLINE_DATA__ */", inline_data_js, 1)
    assert html_with_data != html, "No se encontro marcador de datos inline"

    # Eliminar archivos auxiliares previos para garantizar HTML unico autocontenido
    for aux_name in ("styles.css", "book_data.js", "biofonia_observatorio_datos.json"):
        aux_path = BOOK_DIR / aux_name
        if aux_path.exists():
            aux_path.unlink()

    out_html = BOOK_DIR / "index.html"
    with open(out_html, "w", encoding="utf-8") as fh:
        fh.write(html_with_data)

    print(f"[BOOK v4 SINGLE-FILE] Generado en: {out_html}")
    print(f"  - index.html: {out_html.stat().st_size} bytes")
    print(f"  - archivos en carpeta libro/: {[p.name for p in sorted(BOOK_DIR.iterdir())]}")


if __name__ == "__main__":
    main()
