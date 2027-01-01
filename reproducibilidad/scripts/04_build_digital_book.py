# -*- coding: utf-8 -*-
"""Genera el Libro Digital Interactivo de Biofonia Chile & RMS (estilo IDE CIT).

Version auditada bidireccionalmente (v2.0):
- Prosa cientifica descriptiva y explicativa en 7 capitulos
- Citas en texto APA 7 vinculadas bidireccionalmente a la Bibliografia (Cap. 7)
- Tablas diagnosticas completas calculadas directamente desde los CSV/GPKG reales
- Mapa interactivo Leaflet + MarkerCluster + Estacion de escucha audio en vivo
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import geopandas as gpd
import pandas as pd

import shapely
from shapely.geometry import MultiPolygon, Polygon

from book_templates import INDEX_HTML, STYLES_CSS
from observatorio_metrics import (
    apply_template_context,
    compute_observatory_context,
    load_release_config,
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BOOK_DIR = BASE_DIR / "libro"
BOOK_DIR.mkdir(parents=True, exist_ok=True)

BORDER_REGION_LBL = "Borde costero / Fuera de polígono"

MACROZONA_BY_REGION = {
    "Arica y Parinacota": "Norte Grande",
    "Tarapacá": "Norte Grande",
    "Antofagasta": "Norte Grande",
    "Atacama": "Norte Chico",
    "Coquimbo": "Norte Chico",
    "Valparaíso": "Zona Central",
    "Metropolitana de Santiago": "Zona Central",
    "Libertador General Bernardo O'Higgins": "Zona Central",
    "O'Higgins": "Zona Central",
    "Maule": "Zona Central",
    "Ñuble": "Zona Sur",
    "Biobío": "Zona Sur",
    "La Araucanía": "Zona Sur",
    "Los Ríos": "Zona Sur",
    "Los Lagos": "Zona Sur",
    "Aysén del General Carlos Ibáñez del Campo": "Zona Austral",
    "Magallanes y de la Antártica Chilena": "Zona Austral",
}

REGION_ORDER_NS = [
    "Arica y Parinacota",
    "Tarapacá",
    "Antofagasta",
    "Atacama",
    "Coquimbo",
    "Valparaíso",
    "Metropolitana de Santiago",
    "Libertador General Bernardo O'Higgins",
    "Maule",
    "Ñuble",
    "Biobío",
    "La Araucanía",
    "Los Ríos",
    "Los Lagos",
    "Aysén del General Carlos Ibáñez del Campo",
    "Magallanes y de la Antártica Chilena",
]

MACROZONA_DESC = {
    "Norte Grande": "Arica y Parinacota, Tarapacá, Antofagasta",
    "Norte Chico": "Atacama, Coquimbo",
    "Zona Central": "Valparaíso, Metropolitana, O'Higgins, Maule",
    "Zona Sur": "Ñuble, Biobío, La Araucanía, Los Ríos, Los Lagos",
    "Zona Austral": "Aysén, Magallanes y Antártica Chilena",
    BORDER_REGION_LBL: "Litoral costero, islas oceánicas y franja fuera de polígono comunal",
}


def clean_val(v: Any) -> Any:
    """Convierte NaN/numpy a tipos nativos JSON seguros."""
    if pd.isna(v):
        return None
    if hasattr(v, "item"):
        return v.item()
    return v


def _only_polys(geom: Any) -> Any:
    """Extrae solo poligonos/multipoligonos validos descartando lineas o puntos sueltos (dangles)."""
    if geom is None or geom.is_empty:
        return None
    if geom.geom_type in ("Polygon", "MultiPolygon"):
        return geom
    if geom.geom_type == "GeometryCollection":
        polys: list[Polygon] = []
        for g in geom.geoms:
            if g.geom_type == "Polygon":
                polys.append(g)
            elif g.geom_type == "MultiPolygon":
                polys.extend(g.geoms)
        return MultiPolygon(polys) if len(polys) > 1 else (polys[0] if polys else None)
    return None


def _drop_tiny_parts_and_holes(geom: Any, min_hole: float = 1e-4, min_island: float = 1e-3) -> Any:
    """Elimina slivers internos y micro-islotes residuales sin alterar los bordes principales."""
    if geom is None or geom.is_empty:
        return geom

    def _clean_p(p: Polygon) -> Polygon:
        holes = [r for r in p.interiors if Polygon(r).area >= min_hole]
        return Polygon(p.exterior, holes)

    if geom.geom_type == "Polygon":
        return _clean_p(geom)
    if geom.geom_type == "MultiPolygon":
        parts = [_clean_p(p) for p in geom.geoms if p.area >= min_island]
        if not parts:
            parts = [_clean_p(max(geom.geoms, key=lambda p: p.area))]
        return MultiPolygon(parts) if len(parts) > 1 else parts[0]
    return geom


def _round_coords(obj: Any, dec: int = 4) -> Any:
    if isinstance(obj, list):
        return [_round_coords(x, dec) for x in obj]
    if isinstance(obj, float):
        return round(obj, dec)
    return obj


def gdf_to_compact_geojson(
    gdf: gpd.GeoDataFrame,
    cols: list[str],
    simplify_tol: float | None = 0.0008,
    min_hole: float | None = None,
    min_island: float | None = None,
    coord_dec: int | None = None,
) -> dict[str, Any]:
    """Convierte un GeoDataFrame a GeoJSON ligero preservando validez topologica."""
    sub = gdf[[c for c in cols if c in gdf.columns] + ["geometry"]].copy()
    if not sub.empty:
        if min_hole is not None and min_island is not None:
            sub["geometry"] = (
                sub["geometry"]
                .make_valid()
                .apply(_only_polys)
                .apply(lambda g: _drop_tiny_parts_and_holes(g, min_hole=min_hole, min_island=min_island))
            )
        if simplify_tol is not None:
            sub["geometry"] = sub["geometry"].simplify(simplify_tol, preserve_topology=True).make_valid().apply(_only_polys)
    gj = json.loads(sub.to_json(drop_id=True))
    if coord_dec is not None:
        for feat in gj.get("features", []):
            geom = feat.get("geometry")
            if geom and "coordinates" in geom:
                geom["coordinates"] = _round_coords(geom["coordinates"], coord_dec)
    return gj


def _https_url(val: Any) -> Any:
    if isinstance(val, str) and val.startswith("http://"):
        return "https://" + val[7:]
    return val


def build_event_dict(
    r: Any,
    *,
    inat_media: dict[str, Any],
    wiki_places: dict[str, Any],
    taxa_by_name: dict[str, Any],
    geo_by_uid: dict[str, Any],
    profiles_by_id: dict[str, Any],
    profiles_by_species: dict[str, str],
    profiles_by_geophony_subtype: dict[str, str],
    default_bio_id: str | None,
    nearest_cerro_by_uid: dict[str, str],
    border_info_by_uid: dict[str, dict[str, Any]],
    compact: bool = False,
) -> dict[str, Any]:
    """Construye un registro de evento bioacustico (detallado para RMS o compacto nacional)."""
    uid = str(clean_val(r.event_uid))
    inat_id = None
    if pd.notna(r.inat_obs_id):
        try:
            inat_id = str(int(float(r.inat_obs_id)))
        except Exception:
            inat_id = str(r.inat_obs_id)
    m_info = inat_media.get(inat_id or "", {})
    loc_txt = m_info.get("place_guess") or clean_val(r.locality_raw)
    sinap_nm = clean_val(r.sinap_nombre)
    cerro_nm = nearest_cerro_by_uid.get(uid)
    place_ref_key = sinap_nm if (sinap_nm and sinap_nm in wiki_places) else (cerro_nm if (cerro_nm and cerro_nm in wiki_places) else None)
    sp_canonical = clean_val(r.col_canonical_name) or clean_val(r.species) or clean_val(r.scientific_name) or "Sin determinar"
    tx_info = {}
    for cand_sp in (clean_val(r.col_canonical_name), clean_val(r.species), clean_val(r.scientific_name)):
        if cand_sp and cand_sp in taxa_by_name:
            tx_info = taxa_by_name[cand_sp]
            break
    g_info = geo_by_uid.get(uid)
    is_soundscape = bool("Soundscape" in str(r.dataset_name or "") or str(r.scientific_name or "") == "Animalia")
    geo_sub = g_info.get("subtype") if g_info else None
    spec_id = (
        uid if uid in profiles_by_id
        else (
            profiles_by_species.get(sp_canonical)
            or (profiles_by_geophony_subtype.get(geo_sub) if geo_sub else None)
            or (profiles_by_geophony_subtype.get("Paisaje sonoro ambiental (mixto)") if is_soundscape else None)
            or default_bio_id
        )
    )
    spec_exact = bool(uid in profiles_by_id)
    reg_raw = clean_val(r.REGION)
    b_info = border_info_by_uid.get(uid, {})
    reg_lbl = str(reg_raw) if reg_raw else BORDER_REGION_LBL
    reg_adj = b_info.get("reg_adj")
    mz = MACROZONA_BY_REGION.get(reg_lbl) or (MACROZONA_BY_REGION.get(reg_adj) if reg_adj else None)
    qa_flag = b_info.get("qa")

    ev: dict[str, Any] = {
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
        "reg": reg_lbl,
        "reg_adj": reg_adj,
        "mz": mz,
        "com": clean_val(r.COMUNA),
        "sinap": sinap_nm,
        "scat": clean_val(r.sinap_categoria),
        "eco": clean_val(r.eco_piso),
        "loc": loc_txt,
        "cerro": cerro_nm,
        "pref": place_ref_key,
        "img": _https_url(m_info.get("photo_url")),
        "img_attr": m_info.get("photo_attr"),
        "ref_img": _https_url(tx_info.get("ref_photo_url")),
        "ref_attr": tx_info.get("ref_photo_attr"),
        "desc": m_info.get("obs_desc") or (g_info.get("desc") if g_info else None),
        "is_sc": is_soundscape,
        "geo_sub": geo_sub,
        "spec_id": spec_id,
        "spec_exact": spec_exact,
        "qa": qa_flag,
        "url": clean_val(r.audio_url),
        "direct": bool("static.inaturalist.org" in str(clean_val(r.audio_url) or "")),
        "ext": clean_val(r.audio_ext),
        "lic": clean_val(r.license),
        "rec": clean_val(r.recorded_by),
        "page": clean_val(r.source_page_url),
    }
    if compact:
        for drop_k in ("ds", "ord", "mo", "hr", "cerro", "pref", "img_attr", "ref_attr", "lic"):
            ev.pop(drop_k, None)
        return {k: v for k, v in ev.items() if v is not None and v is not False}
    return ev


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


def build_book_data(data_dir: Path | None = None, release_cfg: dict[str, Any] | None = None) -> dict[str, Any]:
    """Construye el objeto JSON maestro auditado desde los datos reales."""
    data_dir = data_dir or DATA_DIR
    base_dir = data_dir.parent
    release_cfg = release_cfg or load_release_config(base_dir)
    gpkg = data_dir / "biofonia_sbap_chile.gpkg"
    df_cl = pd.read_csv(data_dir / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    df_rms = pd.read_csv(data_dir / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    df_sp = pd.read_csv(data_dir / "especies_sbap_col_gbif.csv", low_memory=False)
    df_brechas = pd.read_csv(data_dir / "sinap_brechas_bioacusticas.csv", low_memory=False)
    with open(data_dir / "resumen_sbap.json", "r", encoding="utf-8") as fh:
        resumen_sbap = json.load(fh)
    with open(data_dir / "resumen_etl.json", "r", encoding="utf-8") as fh:
        resumen_etl = json.load(fh)
    media_path = data_dir / "rms_media_enrichment.json"
    media_enrich = json.loads(media_path.read_text(encoding="utf-8")) if media_path.exists() else {"inat_media": {}, "wiki_places": {}}
    inat_media = media_enrich.get("inat_media", {})
    wiki_places = media_enrich.get("wiki_places", {})

    taxa_path = data_dir / "taxa_es_enrichment.json"
    taxa_by_name = json.loads(taxa_path.read_text(encoding="utf-8")).get("taxa_by_name", {}) if taxa_path.exists() else {}

    geo_path = data_dir / "inat_geofonia_chile.json"
    geo_data = json.loads(geo_path.read_text(encoding="utf-8")) if geo_path.exists() else {"records": [], "by_subtype": {}, "total_geophony_cl": 0, "total_geophony_rms": 0}
    geo_by_uid = {str(g["id"]): g for g in geo_data.get("records", [])}

    spec_path = data_dir / "spectral_profiles.json"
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

    # 10. Capas vectoriales nacionales y RMS para Leaflet (simplificacion topologica de cobertura)
    sinap_rms_gdf = gpd.read_file(gpkg, layer="sinap_rms")
    sinap_chile_gdf = gpd.read_file(gpkg, layer="sinap_chile")
    comunas_chile_gdf = gpd.read_file(gpkg, layer="comunas_chile")
    cerros_rms_gdf = gpd.read_file(gpkg, layer="rms_cerros_isla")
    rms_lim_gdf = gpd.read_file(gpkg, layer="rms_limite")

    brecha_cols = df_brechas[["Nombre", "audios_total", "audios_wav", "especies_sbap_unicas", "especies_col_unicas"]]
    sinap_rms_gdf = sinap_rms_gdf.merge(brecha_cols, on="Nombre", how="left")
    sinap_chile_gdf = sinap_chile_gdf.merge(brecha_cols, on="Nombre", how="left")
    sinap_chile_gdf["audios_total"] = sinap_chile_gdf["audios_total"].fillna(0).astype(int)
    sinap_chile_gdf["audios_wav"] = sinap_chile_gdf["audios_wav"].fillna(0).astype(int)
    sinap_chile_gdf["especies_sbap_unicas"] = sinap_chile_gdf["especies_sbap_unicas"].fillna(0).astype(int)
    sinap_chile_gdf["tiene_datos"] = sinap_chile_gdf["audios_total"] > 0

    # Comunas de Chile (345) limpias y simplificadas conjuntamente manteniendo fronteras compartidas exactas
    com_clean = comunas_chile_gdf[["REGION", "CUT_REG", "PROVINCIA", "COMUNA", "geometry"]].copy()
    com_clean["geometry"] = (
        com_clean["geometry"]
        .make_valid()
        .apply(_only_polys)
        .apply(lambda g: _drop_tiny_parts_and_holes(g, min_hole=1e-4, min_island=1e-3))
        .make_valid()
        .apply(_only_polys)
    )
    com_cov_simp = shapely.coverage_simplify(com_clean["geometry"].values, tolerance=0.004, simplify_boundary=True)
    com_clean["geometry"] = com_cov_simp
    com_clean["geometry"] = com_clean["geometry"].make_valid().apply(_only_polys)

    # Disolver regiones desde comunas completas, sellando micro-hendiduras internas en CRS metrico UTM 19S (130 m)
    reg_pre = comunas_chile_gdf[["REGION", "CUT_REG", "geometry"]].copy()
    reg_pre["geometry"] = (
        reg_pre["geometry"]
        .make_valid()
        .apply(_only_polys)
        .apply(lambda g: _drop_tiny_parts_and_holes(g, min_hole=1e-4, min_island=1e-3))
        .make_valid()
        .apply(_only_polys)
    )
    reg_chile_gdf = reg_pre.dissolve(by="REGION", as_index=False)[["REGION", "CUT_REG", "geometry"]].copy()
    reg_utm = reg_chile_gdf.to_crs(32719)
    reg_utm["geometry"] = reg_utm["geometry"].buffer(130).buffer(-130)
    reg_chile_gdf = reg_utm.to_crs(4326)
    reg_chile_gdf["geometry"] = (
        reg_chile_gdf["geometry"]
        .make_valid()
        .apply(_only_polys)
        .apply(lambda g: _drop_tiny_parts_and_holes(g, min_hole=5e-4, min_island=1e-3))
        .make_valid()
        .apply(_only_polys)
    )
    reg_cov_simp = shapely.coverage_simplify(reg_chile_gdf["geometry"].values, tolerance=0.004, simplify_boundary=True)
    reg_chile_gdf["geometry"] = reg_cov_simp
    reg_chile_gdf["geometry"] = reg_chile_gdf["geometry"].make_valid().apply(_only_polys)

    reg_stats_map = {r["region"]: r for r in regional_cl_full}
    reg_chile_gdf["macrozona"] = reg_chile_gdf["REGION"].map(MACROZONA_BY_REGION)
    for col_k in ("total", "wav", "m4a", "mp3", "sinap", "col_unicos", "sbap_unicos"):
        reg_chile_gdf[col_k] = reg_chile_gdf["REGION"].map(lambda nm, ck=col_k: int(reg_stats_map.get(nm, {}).get(ck, 0)))

    regiones_chile_geo = gdf_to_compact_geojson(
        reg_chile_gdf,
        ["REGION", "macrozona", "total", "wav", "m4a", "mp3", "sinap", "col_unicos", "sbap_unicos"],
        simplify_tol=None,
        coord_dec=4,
    )
    comunas_chile_geo = gdf_to_compact_geojson(
        com_clean,
        ["REGION", "PROVINCIA", "COMUNA"],
        simplify_tol=None,
        coord_dec=4,
    )
    sinap_chile_geo = gdf_to_compact_geojson(
        sinap_chile_gdf,
        ["Nombre", "Categoría", "Región", "Sup_Dec_ha", "audios_total", "audios_wav", "especies_sbap_unicas", "tiene_datos"],
        simplify_tol=0.002,
        min_hole=5e-5,
        min_island=2e-4,
        coord_dec=4,
    )
    sinap_rms_geo = gdf_to_compact_geojson(
        sinap_rms_gdf,
        ["Nombre", "Categoría", "Codrnap", "Sup_Dec_ha", "audios_total", "audios_wav", "especies_sbap_unicas"],
        simplify_tol=0.0008,
    )
    cerros_rms_geo = gdf_to_compact_geojson(cerros_rms_gdf, ["nombre", "comunas", "altitud", "cob_arbore"], simplify_tol=None)
    rms_lim_geo = gdf_to_compact_geojson(rms_lim_gdf, ["REGION"], simplify_tol=0.001)

    # Asociar cada punto sin poligono comunal con su region adyacente y bandera QA (>20 km en continente)
    border_info_by_uid: dict[str, dict[str, Any]] = {}
    df_border = df_cl[df_cl["REGION"].isna()].copy()
    if not df_border.empty:
        pts_border_utm = gpd.GeoDataFrame(
            df_border[["event_uid", "lon", "lat"]],
            geometry=gpd.points_from_xy(df_border["lon"], df_border["lat"]),
            crs="EPSG:4326",
        ).to_crs(32719)
        joined_b = gpd.sjoin_nearest(
            pts_border_utm,
            reg_chile_gdf[["REGION", "geometry"]].to_crs(32719),
            how="left",
            distance_col="dist_reg_m",
        )
        joined_b = joined_b[~joined_b.index.duplicated(keep="first")]
        for row_b in joined_b.itertuples(index=False):
            qa_msg = None
            if float(row_b.dist_reg_m) > 20000.0 and float(row_b.lon) > -75.0:
                qa_msg = f"Coordenada atípica fuera de límite continental ({round(float(row_b.dist_reg_m) / 1000.0, 1)} km)"
            border_info_by_uid[str(row_b.event_uid)] = {
                "reg_adj": clean_val(row_b.REGION),
                "qa": qa_msg,
            }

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

    event_ctx = {
        "inat_media": inat_media,
        "wiki_places": wiki_places,
        "taxa_by_name": taxa_by_name,
        "geo_by_uid": geo_by_uid,
        "profiles_by_id": profiles_by_id,
        "profiles_by_species": profiles_by_species,
        "profiles_by_geophony_subtype": profiles_by_geophony_subtype,
        "default_bio_id": default_bio_id,
        "nearest_cerro_by_uid": nearest_cerro_by_uid,
        "border_info_by_uid": border_info_by_uid,
    }
    rms_events = [build_event_dict(r, **event_ctx, compact=False) for r in df_rms.itertuples(index=False)]
    national_events = [
        build_event_dict(r, **event_ctx, compact=True)
        for r in df_cl[~df_cl["es_rms"].fillna(False).astype(bool)].itertuples(index=False)
    ]

    all_ev_combined = rms_events + national_events
    reg_bounds_map: dict[str, list[list[float]]] = {}
    for row_reg in reg_chile_gdf.itertuples(index=False):
        b = row_reg.geometry.bounds  # minx, miny, maxx, maxy
        reg_bounds_map[str(row_reg.REGION)] = [[round(b[1], 3), round(b[0], 3)], [round(b[3], 3), round(b[2], 3)]]

    regiones_meta = []
    for reg_name in REGION_ORDER_NS + [BORDER_REGION_LBL]:
        evs_r = [e for e in all_ev_combined if e.get("reg") == reg_name]
        st_key = "Sin polígono comunal (borde/marino)" if reg_name == BORDER_REGION_LBL else reg_name
        st = reg_stats_map.get(st_key, {})
        evs_ok = [e for e in evs_r if not e.get("qa")]
        if evs_ok:
            lats = [e["lat"] for e in evs_ok]
            lons = [e["lon"] for e in evs_ok]
            bbox = [[round(min(lats) - 0.25, 3), round(min(lons) - 0.25, 3)], [round(max(lats) + 0.25, 3), round(max(lons) + 0.25, 3)]]
        else:
            bbox = reg_bounds_map.get(reg_name)
        regiones_meta.append(
            {
                "region": reg_name,
                "macrozona": MACROZONA_BY_REGION.get(reg_name, "Borde costero / ZEE"),
                "total": int(st.get("total", len(evs_r))),
                "wav": int(st.get("wav", sum(1 for e in evs_r if e.get("ext") == "wav"))),
                "en_sinap": int(st.get("sinap", sum(1 for e in evs_r if e.get("sinap")))),
                "qa_outliers": sum(1 for e in evs_r if e.get("qa")),
                "bbox": bbox,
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
    ev_base_by_uid = {e["id"]: e for e in all_ev_combined}
    geophony_events = []
    for g in geo_data.get("records", []):
        uid = str(g["id"])
        base_match = ev_base_by_uid.get(uid)
        tx_info = taxa_by_name.get(str(g.get("taxon_context") or ""), {})
        ph_url = _https_url(g.get("photo_url") or (base_match.get("img") if base_match else None))
        ref_ph = _https_url(tx_info.get("ref_photo_url"))
        reg_val = g.get("region") or (base_match.get("reg") if base_match else None) or ("Metropolitana de Santiago" if g.get("es_rms") else BORDER_REGION_LBL)
        reg_adj_val = base_match.get("reg_adj") if base_match else None
        mz_val = (
            (base_match.get("mz") if base_match else None)
            or MACROZONA_BY_REGION.get(str(reg_val or ""))
            or (MACROZONA_BY_REGION.get(str(reg_adj_val or "")) if reg_adj_val else None)
            or "Zona Central"
        )
        geophony_events.append(
            {
                "id": uid,
                "src": g.get("source"),
                "ds": g.get("dataset"),
                "sbap": base_match.get("sbap") if base_match else None,
                "col": base_match.get("col") if base_match else None,
                "gbif": base_match.get("gbif") if base_match else None,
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
                "reg": reg_val,
                "reg_adj": reg_adj_val,
                "mz": mz_val,
                "com": g.get("comuna") or (base_match.get("com") if base_match else None) or reg_val or "Chile",
                "sinap": g.get("sinap") or (base_match.get("sinap") if base_match else None),
                "eco": g.get("eco_piso") or (base_match.get("eco") if base_match else None) or "Ambiente regional / cuenca",
                "loc": g.get("loc"),
                "cerro": base_match.get("cerro") if base_match else None,
                "pref": base_match.get("pref") if base_match else None,
                "img": ph_url,
                "img_attr": base_match.get("img_attr") if base_match else None,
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

    # Tabla nacional de las 246 unidades SINAP y sintesis por macrozona bioclimatica
    df_br_clean = df_brechas.copy()
    df_br_clean["macrozona"] = df_br_clean["Región"].map(MACROZONA_BY_REGION).fillna("Sin asignar")
    sinap_nac_tbl = [
        {
            "nombre": str(r.Nombre),
            "categoria": clean_val(r.Categoría) or "",
            "region": clean_val(r.Región) or "",
            "macrozona": str(r.macrozona),
            "sup_ha": round(float(r.Sup_Dec_ha), 1) if pd.notna(r.Sup_Dec_ha) else 0.0,
            "audios": int(r.audios_total) if pd.notna(r.audios_total) else 0,
            "wav": int(r.audios_wav) if pd.notna(r.audios_wav) else 0,
            "sbap": int(r.especies_sbap_unicas) if pd.notna(r.especies_sbap_unicas) else 0,
        }
        for r in df_br_clean.sort_values(["audios_total", "Sup_Dec_ha"], ascending=[False, False]).itertuples(index=False)
    ]

    df_cl_mz = df_cl.copy()
    df_cl_mz["mz_lbl"] = df_cl_mz["REGION"].map(MACROZONA_BY_REGION).fillna(BORDER_REGION_LBL)
    sinap_mz_stats = (
        df_br_clean.groupby("macrozona")
        .agg(
            sinap_total=("Nombre", "count"),
            sinap_con_audio=("audios_total", lambda s: int((s > 0).sum())),
        )
        .to_dict("index")
    )
    mz_order = ["Norte Grande", "Norte Chico", "Zona Central", "Zona Sur", "Zona Austral", BORDER_REGION_LBL]
    mz_grp = (
        df_cl_mz.groupby("mz_lbl")
        .agg(
            total=("event_uid", "count"),
            wav=("audio_ext", lambda s: int((s == "wav").sum())),
            en_sinap=("en_sinap", "sum"),
            col_unicos=("col_id", "nunique"),
            sbap_unicos=("sbap_id_especie", "nunique"),
            anfibios=("class_name", lambda s: int((s == "Amphibia").sum())),
        )
        .reindex(mz_order)
    )
    macrozonas_cl = []
    for mz_name, row in mz_grp.iterrows():
        s_st = sinap_mz_stats.get(str(mz_name), {"sinap_total": 0, "sinap_con_audio": 0})
        tot = int(row["total"])
        wav = int(row["wav"])
        macrozonas_cl.append(
            {
                "macrozona": str(mz_name),
                "regiones_txt": MACROZONA_DESC.get(str(mz_name), ""),
                "total": tot,
                "pct_pais": round(100.0 * tot / max(len(df_cl), 1), 1),
                "wav": wav,
                "pct_wav": round(100.0 * wav / max(tot, 1), 1),
                "en_sinap": int(row["en_sinap"]),
                "col_unicos": int(row["col_unicos"]),
                "sbap_unicos": int(row["sbap_unicos"]),
                "anfibios": int(row["anfibios"]),
                "sinap_con_audio": int(s_st["sinap_con_audio"]),
                "sinap_total": int(s_st["sinap_total"]),
            }
        )

    fecha_corte = str(
        resumen_etl.get("fecha_corte")
        or resumen_sbap.get("fecha_corte")
        or release_cfg.get("fecha_corte_default", "2026-12-12")
    )
    yr_min_cl = int(resumen_etl["year_min_chile"])
    yr_max_cl = int(resumen_etl["year_max_chile"])
    dup_removed = resumen_etl.get("duplicates_removed_inat_gbif")
    if dup_removed is None:
        dup_removed = release_cfg.get("legacy_duplicates_removed", 2122)

    return {
        "meta": {
            "titulo": f"Observatorio Bioacústico Territorial de Chile ({yr_min_cl}–{yr_max_cl}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral",
            "version": str(release_cfg["version"]),
            "release_date": str(release_cfg["release_date"]),
            "fecha_corte": fecha_corte,
            "doi": str(release_cfg["concept_doi"]),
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
            "by_source_chile": resumen_etl["by_source_chile"],
            "duplicates_removed_inat_gbif": int(dup_removed),
            "by_format_chile": resumen_etl["by_format_chile"],
            "year_min_chile": yr_min_cl,
            "year_max_chile": yr_max_cl,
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
            "by_source_rms": resumen_etl["by_source_rms"],
            "by_format_rms": resumen_etl["by_format_rms"],
            "year_min_rms": resumen_etl.get("year_min_rms"),
            "year_max_rms": resumen_etl.get("year_max_rms"),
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
            "macrozonas_cl": macrozonas_cl,
        },
        "sinap_rms_table": sinap_rms_tbl,
        "sinap_nacional": sinap_nac_tbl,
        "regiones_meta": regiones_meta,
        "species": species_rows,
        "rms_events": rms_events,
        "national_events": national_events,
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
            "comunas_chile": comunas_chile_geo,
            "sinap_rms": sinap_rms_geo,
            "sinap_chile": sinap_chile_geo,
            "regiones_chile": regiones_chile_geo,
            "cerros_rms": cerros_rms_geo,
        },
    }



def build_digital_book(
    data_dir: Path | None = None,
    book_dir: Path | None = None,
    release_cfg_path: Path | None = None,
) -> Path:
    data_dir = data_dir or DATA_DIR
    book_dir = book_dir or BOOK_DIR
    book_dir.mkdir(parents=True, exist_ok=True)
    release_cfg = (
        json.loads(release_cfg_path.read_text(encoding="utf-8"))
        if release_cfg_path
        else load_release_config(BASE_DIR)
    )

    data = build_book_data(data_dir=data_dir, release_cfg=release_cfg)
    ctx = compute_observatory_context(
        data_dir=data_dir,
        book_data=data,
        release_cfg=release_cfg,
        html_template=INDEX_HTML,
    )
    rendered_template = apply_template_context(INDEX_HTML, ctx, strict=True)

    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    inline_data_js = f"window.BIOFONIA_BOOK_DATA = {data_json};"

    html = rendered_template.replace("/* __BIOFONIA_INLINE_CSS__ */", STYLES_CSS, 1)
    assert html != rendered_template, "No se encontro marcador CSS inline"
    html_with_data = html.replace("/* __BIOFONIA_INLINE_DATA__ */", inline_data_js, 1)
    assert html_with_data != html, "No se encontro marcador de datos inline"

    # Eliminar archivos auxiliares previos para garantizar HTML unico autocontenido
    for aux_name in ("styles.css", "book_data.js", "biofonia_observatorio_datos.json"):
        aux_path = book_dir / aux_name
        if aux_path.exists():
            aux_path.unlink()

    out_html = book_dir / "index.html"
    with open(out_html, "w", encoding="utf-8") as fh:
        fh.write(html_with_data)

    print(f"[BOOK v4 SINGLE-FILE] Generado en: {out_html}")
    print(f"  - index.html: {out_html.stat().st_size} bytes | corte={data['meta']['fecha_corte']} | version={data['meta']['version']}")
    print(f"  - archivos en carpeta libro/: {[p.name for p in sorted(book_dir.iterdir())]}")
    return out_html


def main() -> None:
    parser = argparse.ArgumentParser(description="Construye el Observatorio HTML unico autocontenido")
    parser.add_argument("--data-dir", type=Path, default=None, help="Directorio data/ alternativo")
    parser.add_argument("--book-dir", type=Path, default=None, help="Directorio libro/ de salida alternativo")
    parser.add_argument("--release-config", type=Path, default=None, help="Archivo release_config.json alternativo")
    args = parser.parse_args()
    build_digital_book(
        data_dir=args.data_dir,
        book_dir=args.book_dir,
        release_cfg_path=args.release_config,
    )


if __name__ == "__main__":
    main()
