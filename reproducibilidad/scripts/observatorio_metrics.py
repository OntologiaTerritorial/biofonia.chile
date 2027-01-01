# -*- coding: utf-8 -*-
"""Motor único de métricas, fechas y renderizado de textos dinámicos para Biofonía Chile.

Garantiza que HTML/JS (`libro/index.html`), `README.md`, `CITATION.cff`, `.zenodo.json`,
`reproducibilidad/MANIFIESTO_REPRODUCIBILIDAD.md` y el Dossier PDF de ResearchGate
se actualicen de forma 100% consistente ante cualquier nueva descarga o corte temporal.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import geopandas as gpd
import pandas as pd

MONTHS_ES = {
    1: "enero",
    2: "febrero",
    3: "marzo",
    4: "abril",
    5: "mayo",
    6: "junio",
    7: "julio",
    8: "agosto",
    9: "septiembre",
    10: "octubre",
    11: "noviembre",
    12: "diciembre",
}

MONTHS_SHORT_ES = {
    1: "ene.",
    2: "feb.",
    3: "mar.",
    4: "abr.",
    5: "may.",
    6: "jun.",
    7: "jul.",
    8: "ago.",
    9: "sep.",
    10: "oct.",
    11: "nov.",
    12: "dic.",
}

WORDS_ES = {
    0: "cero",
    1: "una",
    2: "dos",
    3: "tres",
    4: "cuatro",
    5: "cinco",
    6: "seis",
    7: "siete",
    8: "ocho",
    9: "nueve",
    10: "diez",
    11: "once",
    12: "doce",
}

SHORT_REGION_MAP = {
    "Metropolitana de Santiago": "Metropolitana",
    "Libertador General Bernardo O'Higgins": "O'Higgins",
    "Aysén del General Carlos Ibáñez del Campo": "Aysén",
    "Magallanes y de la Antártica Chilena": "Magallanes",
    "Sin polígono comunal (borde/marino)": "Borde costero e islas",
}

SHORT_SINAP_MAP = {
    "Santuario de la Naturaleza Yerba Loca": "Santuario Yerba Loca",
    "Parque Nacional La Campana": "P.N. La Campana",
    "Parque Nacional Lauca": "P.N. Lauca",
    "Santuario de la Naturaleza Humedal Río Maipo": "S.N. Humedal Río Maipo",
    "Santuario de la Naturaleza Humedal de Tunquén": "Santuario Humedal de Tunquén",
    "Santuario de la Naturaleza Laguna de Batuco": "Santuario Laguna de Batuco",
    "Parque Nacional Río Clarillo": "Parque Nacional Río Clarillo",
    "Santuario de la Naturaleza Cruz de Piedra": "Cruz de Piedra",
    "Santuario de la Naturaleza Los Nogales (SN)": "Los Nogales",
    "Reserva Nacional Roblería del Cobre de Loncha": "Roblería del Cobre de Loncha",
    "Monumento Natural El Morado": "El Morado",
    "Reserva Nacional El Ajial": "El Ajial",
    "Santuario de la Naturaleza Horcón de Piedra (Fundo Rinconada de Chocalán)": "Horcón de Piedra",
    "Reserva Nacional Las Torcazas de Pirque": "Las Torcazas de Pirque",
}


def fmt_int(n: int | float) -> str:
    return f"{int(round(float(n))):,}".replace(",", ".")


def fmt_dec(v: float, dec: int = 1) -> str:
    return f"{float(v):.{dec}f}".replace(".", ",")


def fmt_pct(v: float, dec: int = 1) -> str:
    return f"{float(v):.{dec}f}%".replace(".", ",")


def join_es(items: list[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} y {items[1]}"
    return f"{', '.join(items[:-1])} y {items[-1]}"


def _parse_iso_ymd(iso_str: str) -> tuple[int, int, int]:
    parts = [int(p) for p in str(iso_str).strip().split("-")[:3]]
    return parts[0], parts[1], parts[2]


def fmt_date_es(iso_str: str) -> str:
    y, m, d = _parse_iso_ymd(iso_str)
    return f"{d} de {MONTHS_ES[m]} de {y}"


def fmt_month_year_es(iso_str: str) -> str:
    y, m, _ = _parse_iso_ymd(iso_str)
    return f"{MONTHS_ES[m].capitalize()} {y}"


def fmt_short_month_year_es(iso_str: str) -> str:
    y, m, _ = _parse_iso_ymd(iso_str)
    return f"{MONTHS_SHORT_ES[m]} {y}"


def short_region(name: str) -> str:
    return SHORT_REGION_MAP.get(str(name), str(name))


def short_sinap(name: str) -> str:
    return SHORT_SINAP_MAP.get(str(name), str(name))


def load_release_config(base_dir: Path) -> dict[str, Any]:
    candidates = [
        base_dir / "config" / "release_config.json",
        base_dir / "reproducibilidad" / "config" / "release_config.json",
        base_dir.parent / "config" / "release_config.json",
    ]
    for cand in candidates:
        if cand.exists():
            return json.loads(cand.read_text(encoding="utf-8"))
    raise FileNotFoundError(f"No se encontro release_config.json en {[str(c) for c in candidates]}")


def _compute_qa_border_detail(border_evs: list[dict[str, Any]], qa_evs: list[dict[str, Any]]) -> str:
    if not qa_evs:
        return f"todos los {fmt_int(len(border_evs))} puntos corresponden a franja litoral o insular válida"
    n_putre = sum(1 for e in qa_evs if "putre" in str(e.get("loc") or "").lower())
    n_far = sum(1 for e in qa_evs if "farellones" in str(e.get("loc") or "").lower())
    n_ok = len(border_evs) - len(qa_evs)
    if n_putre + n_far == len(qa_evs) and n_putre > 0 and n_far > 0:
        return (
            f"{fmt_int(n_ok)} registros litorales o insulares y <strong>{fmt_int(len(qa_evs))} registros históricos con anomalía de coordenada en fuente</strong> "
            f"({fmt_int(n_putre)} entradas en Putre con longitud desplazada 4° hacia el este y {fmt_int(n_far)} en Farellones desplazada 2° al norte)"
        )
    return (
        f"{fmt_int(n_ok)} registros litorales o insulares y <strong>{fmt_int(len(qa_evs))} registros con anomalía de coordenada en fuente</strong> "
        f"(ubicados >20 km del borde continental en los datos de origen)"
    )


def _compute_reg_gap_clause(regional_plot: list[dict[str, Any]]) -> str:
    non_empty = [r for r in regional_plot if r["total"] >= 30] or regional_plot
    ranked = sorted(non_empty, key=lambda r: (0 if r["sinap"] == 0 else 1, r["sinap"] / max(r["total"], 1), -r["total"]))
    parts: list[str] = []
    for r in ranked[:2]:
        nm = short_region(r["region"])
        tot = fmt_int(r["total"])
        if r["sinap"] == 0:
            parts.append(f"<strong>{nm}</strong> ({tot} registros, <strong>0 dentro de SINAP</strong>)")
        else:
            parts.append(f"<strong>{nm}</strong> ({tot} registros, solo {fmt_int(r['sinap'])} en SINAP)")
    return join_es(parts)


def _compute_sinap_gt70_clause(sinap_nac_tbl: list[dict[str, Any]]) -> str:
    gt70 = [u for u in sinap_nac_tbl if int(u.get("audios") or 0) > 70]
    cnt_word = WORDS_ES.get(len(gt70), fmt_int(len(gt70)))
    top_items = [f"<em>{short_sinap(u['nombre'])}</em> con {fmt_int(u['audios'])}" for u in gt70[:4]]
    wav_cands = [u for u in sinap_nac_tbl if int(u.get("audios") or 0) >= 20]
    tunquen_note = ""
    if wav_cands:
        best_wav = max(wav_cands, key=lambda u: int(u.get("wav") or 0) / max(int(u.get("audios") or 1), 1))
        tunquen_note = f", destacándose el <em>{short_sinap(best_wav['nombre'])}</em> por su alta fidelidad ({fmt_int(best_wav['wav'])} de {fmt_int(best_wav['audios'])} audios en <code>WAV</code>)"
    if gt70:
        return f"Solo {cnt_word} unidades superan los 70 registros ({', '.join(top_items)}){tunquen_note}"
    top1 = sinap_nac_tbl[0] if sinap_nac_tbl else None
    if top1:
        return f"La unidad con mayor volumen corresponde a <em>{short_sinap(top1['nombre'])}</em> con {fmt_int(top1['audios'])} registros{tunquen_note}"
    return "Sin unidades SINAP con registros suficientes"


def _compute_sinap_rms_clauses(sinap_rms_tbl: list[dict[str, Any]]) -> tuple[str, str]:
    with_base = [
        u for u in sinap_rms_tbl
        if int(u.get("audios_total") or 0) > 0 and "La Campana" not in str(u.get("Nombre") or "")
    ]
    with_base.sort(key=lambda u: int(u.get("audios_total") or 0), reverse=True)
    top3 = with_base[:3]
    base_parts: list[str] = []
    for u in top3:
        nm = short_sinap(u["Nombre"])
        au = fmt_int(u["audios_total"])
        wv = fmt_int(u["audios_wav"])
        if wv != "0":
            base_parts.append(f"<em>{nm}</em> con {au} audios" + (f" y {wv} <code>WAV</code>" if int(u["audios_wav"]) >= 10 else ""))
        else:
            base_parts.append(f"<em>{nm}</em> con {au} audios")
    cnt_base_word = WORDS_ES.get(len(top3), fmt_int(len(top3)))

    silent = [u for u in sinap_rms_tbl if int(u.get("audios_total") or 0) == 0]
    cnt_silent_word = WORDS_ES.get(len(silent), fmt_int(len(silent)))
    silent_names = join_es([f"<em>{short_sinap(u['Nombre'])}</em>" for u in silent])

    base_txt = f"Identifica {cnt_base_word} unidades con línea base para calibración de modelos ({join_es(base_parts)})"
    if silent:
        silent_txt = f"frente a <strong>{cnt_silent_word} áreas protegidas oficiales con cero audios</strong> ({silent_names})"
    else:
        silent_txt = "sin áreas protegidas metropolitanas en cero audios"
    return base_txt, silent_txt


def _compute_spectral_examples_md(carousel_items: list[dict[str, Any]]) -> dict[str, str]:
    """Calcula métricas exactas para los 6 casos reales contrastados en README.md."""
    by_id = {str(c.get("id")): c for c in carousel_items}

    def _band_val(uid: str, key: str) -> str:
        b = (by_id.get(uid) or {}).get("bands") or {}
        return fmt_dec(b.get(key, 0.0), 1)

    def _hz_val(uid: str, key: str) -> str:
        return fmt_int((by_id.get(uid) or {}).get(key) or 0)

    return {
        "EX_PALMA_GEOF": _band_val("INAT-GEO-419866451", "geofonia"),
        "EX_PALMA_PEAK": _hz_val("INAT-GEO-419866451", "peak_hz"),
        "EX_PALMA_CENT": _hz_val("INAT-GEO-419866451", "centroid_hz"),
        "EX_RANA_GEOF": _band_val("gbif:6163101595:0", "geofonia"),
        "EX_RANA_GRAV": _band_val("gbif:6163101595:0", "graves"),
        "EX_RANA_PEAK": _hz_val("gbif:6163101595:0", "peak_hz"),
        "EX_CHUNCHO_PEAK": _hz_val("gbif:6499757569:0", "peak_hz"),
        "EX_CHUNCHO_CENT": _hz_val("gbif:6499757569:0", "centroid_hz"),
        "EX_RARA_PAS": _band_val("gbif:5935460653:0", "paseriformes"),
        "EX_RARA_PEAK": _hz_val("gbif:5935460653:0", "peak_hz"),
        "EX_PIDEN_PAS": _band_val("gbif:3302396144:0", "paseriformes"),
        "EX_PIDEN_PEAK": _hz_val("gbif:3302396144:0", "peak_hz"),
        "EX_CIGARRA_ALTA": _band_val("gbif:3499638306:0", "alta"),
        "EX_CIGARRA_PEAK": _hz_val("gbif:3499638306:0", "peak_hz"),
        "EX_CIGARRA_CENT": _hz_val("gbif:3499638306:0", "centroid_hz"),
    }


def compute_observatory_context(
    *,
    data_dir: Path,
    book_data: dict[str, Any],
    release_cfg: dict[str, Any],
    html_template: str | None = None,
    html_bytes: int | None = None,
    repro_scripts_count: int = 11,
) -> dict[str, str]:
    """Calcula el diccionario maestro de placeholders para HTML, Docs y Dossier PDF."""
    df_cl = pd.read_csv(data_dir / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    df_rms = pd.read_csv(data_dir / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    resumen_etl = json.loads((data_dir / "resumen_etl.json").read_text(encoding="utf-8"))
    resumen_sbap = json.loads((data_dir / "resumen_sbap.json").read_text(encoding="utf-8"))
    media_enrich = json.loads((data_dir / "rms_media_enrichment.json").read_text(encoding="utf-8"))
    inat_media = media_enrich.get("inat_media", {})
    taxa_data = json.loads((data_dir / "taxa_es_enrichment.json").read_text(encoding="utf-8"))
    taxa_by_name = taxa_data.get("taxa_by_name", {})
    geo_data = json.loads((data_dir / "inat_geofonia_chile.json").read_text(encoding="utf-8"))
    spec_data = json.loads((data_dir / "spectral_profiles.json").read_text(encoding="utf-8"))

    gpkg_path = data_dir / "biofonia_sbap_chile.gpkg"
    n_pisos_cl = 126
    n_cerros_rms = len((book_data.get("layers") or {}).get("cerros_rms", {}).get("features", [])) or 26
    if gpkg_path.exists():
        try:
            eco_gdf = gpd.read_file(gpkg_path, layer="ecosistemas_terrestres_chile")
            if len(eco_gdf):
                n_pisos_cl = int(len(eco_gdf))
        except Exception:
            pass

    cutoff_iso = str(
        resumen_etl.get("fecha_corte")
        or resumen_sbap.get("fecha_corte")
        or book_data.get("meta", {}).get("fecha_corte")
        or release_cfg.get("fecha_corte_default", "2026-12-12")
    )
    cutoff_yr, _, _ = _parse_iso_ymd(cutoff_iso)
    release_date = str(release_cfg.get("release_date", cutoff_iso))
    release_yr, _, _ = _parse_iso_ymd(release_date)

    k = book_data["kpis"]
    n_cl = int(k["total_chile"])
    n_rms = int(k["total_rms"])
    gbif_cl = int(resumen_etl["by_source_chile"].get("GBIF", 0))
    inat_cl = int(resumen_etl["by_source_chile"].get("iNaturalist", 0))
    dup_removed = int(resumen_etl.get("duplicates_removed_inat_gbif") or release_cfg.get("legacy_duplicates_removed", 2122))

    yr_min_cl = int(k["year_min_chile"])
    yr_max_cl = int(k["year_max_chile"])
    yr_min_rms = int(resumen_etl.get("year_min_rms") or yr_min_cl)
    yr_max_rms = int(resumen_etl.get("year_max_rms") or yr_max_cl)

    wav_cl = int(k["by_format_chile"].get("wav", 0))
    m4a_cl = int(k["by_format_chile"].get("m4a", 0))
    mp3_cl = int(k["by_format_chile"].get("mp3", 0))
    pct_wav_cl = 100.0 * wav_cl / max(n_cl, 1)

    en_sinap_cl = int(k["en_sinap_chile"])
    sinap_con = int(k["sinap_con_audio"])
    sinap_tot = int(k["sinap_total"])
    sinap_silent = sinap_tot - sinap_con
    pct_sinap_cov = 100.0 * sinap_con / max(sinap_tot, 1)
    pct_en_sinap_cl = 100.0 * en_sinap_cl / max(n_cl, 1)
    fuera_sinap_cl = n_cl - en_sinap_cl
    pct_rms_cl = 100.0 * n_rms / max(n_cl, 1)

    # Regiones y borde
    regional_full = book_data["charts"]["regional_cl_full"]
    regional_plot = [r for r in regional_full if "Sin polígono" not in r["region"]]
    reg_desc = sorted(regional_plot, key=lambda r: r["total"], reverse=True)
    top3_regs = reg_desc[:3]
    top3_names = join_es([short_region(r["region"]) for r in top3_regs])
    pct_top3 = 100.0 * sum(r["total"] for r in top3_regs) / max(n_cl, 1)
    n_regiones = len(regional_plot)
    n_comunas = len((book_data.get("layers") or {}).get("comunas_chile", {}).get("features", [])) or 345

    all_evs = book_data["rms_events"] + book_data["national_events"]
    border_evs = [e for e in all_evs if e.get("reg") == "Borde costero / Fuera de polígono"]
    qa_evs = [e for e in border_evs if e.get("qa")]

    # Macrozonas
    mz_rows = {m["macrozona"]: m for m in book_data["tables"]["macrozonas_cl"]}
    mz_std = [m for m in book_data["tables"]["macrozonas_cl"] if m["macrozona"] != "Borde costero / Fuera de polígono"]
    mz_top = max(mz_std, key=lambda m: m["total"])
    mz_wav_top = max(mz_std, key=lambda m: m["pct_wav"])
    mz_wav_sinap_pct = 100.0 * mz_wav_top["en_sinap"] / max(mz_wav_top["total"], 1)

    amph_cl = int((df_cl["class_name"] == "Amphibia").sum())
    aves_cl = int((df_cl["class_name"] == "Aves").sum())
    sin_clase_cl = int(df_cl["class_name"].isna().sum())
    mam_cl = int((df_cl["class_name"] == "Mammalia").sum())
    ins_cl = int((df_cl["class_name"] == "Insecta").sum())
    pct_aves_cl = 100.0 * aves_cl / max(n_cl, 1)
    amph_sur = int((mz_rows.get("Zona Sur") or {}).get("anfibios") or 0)
    pct_amph_sur = 100.0 * amph_sur / max(amph_cl, 1)
    amph_ng = int((mz_rows.get("Norte Grande") or {}).get("anfibios") or 0)

    # Fuentes y licencias (Sec 3)
    xc_mask = df_cl["dataset_name"].fillna("").str.contains("Xeno-canto", case=False)
    xc_bird = df_cl["dataset_name"].fillna("").str.contains("Xeno-canto - Bird", case=False)
    xc_sc = df_cl["dataset_name"].fillna("").str.contains("Xeno-canto - Soundscapes", case=False)
    xc_other = xc_mask & ~xc_bird & ~xc_sc
    xc_total = int(xc_mask.sum())
    xc_bird_n = int(xc_bird.sum())
    xc_bird_mp3_pct = 100.0 * float((df_cl.loc[xc_bird, "audio_ext"] == "mp3").mean()) if xc_bird_n else 0.0
    xc_sc_n = int(xc_sc.sum())
    xc_other_n = int(xc_other.sum())
    xc_all_mp3_pct = 100.0 * float((df_cl.loc[xc_mask, "audio_ext"] == "mp3").mean()) if xc_total else 0.0
    inat_wav_all = int(((df_cl["audio_ext"] == "wav") & df_cl["dataset_name"].fillna("").str.contains("iNaturalist", case=False)).sum())
    shared_audio_extra = int(df_cl.duplicated("audio_url").sum())
    lic_nc_pct = 100.0 * float(df_cl["license"].fillna("").str.contains("by-nc", case=False).mean())

    # RMS stats & media (Sec 3.2 y Sec 5)
    gbif_rms = int(resumen_etl["by_source_rms"].get("GBIF", 0))
    inat_rms = int(resumen_etl["by_source_rms"].get("iNaturalist", 0))
    wav_rms = int(k["by_format_rms"].get("wav", 0))
    m4a_rms = int(k["by_format_rms"].get("m4a", 0))
    mp3_rms = int(k["by_format_rms"].get("mp3", 0))
    en_sinap_rms = int(k["en_sinap_rms"])

    rms_evs = book_data["rms_events"]
    rms_inat_streams = sum(1 for e in rms_evs if e.get("direct"))
    rms_xc_ext = n_rms - rms_inat_streams
    http_legacy_cl = sum(1 for e in all_evs if str(e.get("url") or "").startswith("http://"))

    rms_obs_ph_rows = df_rms[df_rms["inat_obs_id"].notna()].copy()
    rms_obs_ph_rows["oid_s"] = rms_obs_ph_rows["inat_obs_id"].astype(float).astype(int).astype(str)
    has_obs_ph = rms_obs_ph_rows["oid_s"].map(lambda s: bool((inat_media.get(s) or {}).get("photo_url")))
    obs_photos_rms = int(has_obs_ph.sum())
    unique_photo_obs_rms = int(rms_obs_ph_rows.loc[has_obs_ph, "oid_s"].nunique())

    cov_ref_rms = sum(1 for e in rms_evs if e.get("ref_img"))
    cov_es_rms = sum(1 for e in rms_evs if e.get("sp_es"))
    pct_ref_rms = 100.0 * cov_ref_rms / max(n_rms, 1)
    pct_es_rms = 100.0 * cov_es_rms / max(n_rms, 1)
    org_end = sum(1 for e in rms_evs if e.get("sp_org") == "Endémica")
    org_nat = sum(1 for e in rms_evs if e.get("sp_org") == "Nativa")
    org_int = sum(1 for e in rms_evs if "Introducida" in str(e.get("sp_org") or ""))

    canon_rms = df_rms["col_canonical_name"].fillna(df_rms["species"]).fillna(df_rms["scientific_name"])
    t_aedon = int((canon_rms == "Troglodytes aedon").sum())
    t_musc = int((canon_rms == "Troglodytes musculus").sum())
    t_subsp = int((canon_rms == "Troglodytes aedon musculus").sum())
    t_sum = t_aedon + t_musc + t_subsp

    # Circadiano y pisos RMS
    hr_tot_rms = int(df_rms["hour_local"].notna().sum())
    hr_tarde = int(((df_rms["hour_local"] >= 13) & (df_rms["hour_local"] <= 17)).sum())
    hr_amane = int(((df_rms["hour_local"] >= 6) & (df_rms["hour_local"] <= 9)).sum())
    hr_noche = int(((df_rms["hour_local"] >= 21) | (df_rms["hour_local"] <= 5)).sum())
    pct_tarde = 100.0 * hr_tarde / max(hr_tot_rms, 1)
    pct_amane = 100.0 * hr_amane / max(hr_tot_rms, 1)
    pct_noche = 100.0 * hr_noche / max(hr_tot_rms, 1)

    urb_rms = int(df_rms["eco_piso"].isna().sum())
    pct_urb_rms = 100.0 * urb_rms / max(n_rms, 1)
    eco_tbl = {r["codigo_lp"]: r for r in book_data["tables"]["ecosistemas_rms"]}
    p32 = eco_tbl.get("P32") or {"total_rms": 0, "wav_rms": 0}
    p46 = eco_tbl.get("P46") or {"total_rms": 0, "wav_rms": 0}

    # Geofonia & espectros & carrusel
    geo_recs = geo_data.get("records", [])
    geo_tot_cl = int(geo_data.get("total_geophony_cl", len(geo_recs)))
    geo_tot_rms = int(geo_data.get("total_geophony_rms", sum(1 for r in geo_recs if r.get("es_rms"))))
    geo_sc_cl = sum(1 for r in geo_recs if r.get("origin") == "catalogo_base_soundscape")
    geo_desc_cl = geo_tot_cl - geo_sc_cl
    geo_sc_rms = sum(1 for r in geo_recs if r.get("es_rms") and r.get("origin") == "catalogo_base_soundscape")
    geo_desc_rms = geo_tot_rms - geo_sc_rms
    xc_sc_rms = int(df_rms["dataset_name"].fillna("").str.contains("Xeno-canto - Soundscapes", case=False).sum())
    inat_sc_rms = geo_sc_rms - xc_sc_rms

    n_spec = len(spec_data.get("profiles_by_id", {}))
    n_spec_sp = len(spec_data.get("profiles_by_species", {}))
    carousel_items = book_data["spectral"].get("carousel", [])
    n_carousel = len(carousel_items)

    # Inspeccion de estructura HTML si se provee plantilla
    n_home_scenes = 20
    n_bib_refs = 33
    n_bib_sci = 14
    n_bib_inst = 19
    n_export_tables = 13
    n_iniciativas = 14
    if html_template:
        m_hs = re.findall(r"^\s*id:\s*['\"]", html_template, flags=re.M)
        if m_hs:
            n_home_scenes = len(m_hs)
        sec8_m = html_template.split('id="sec8"', 1)[-1]
        bib_lists = re.findall(r'<ul class="bib-list">(.*?)</ul>', sec8_m, flags=re.S)
        if len(bib_lists) >= 2:
            n_bib_sci = len(re.findall(r'<li class="bib-item"', bib_lists[0]))
            n_bib_inst = len(re.findall(r'<li class="bib-item"', bib_lists[1]))
            n_bib_refs = n_bib_sci + n_bib_inst
        n_export_tables = len(re.findall(r'<div class="table-wrap">\s*<table', html_template))
        sec7_m = html_template.split('id="sec7"', 1)[-1].split('id="sec8"', 1)[0]
        n_iniciativas = len(re.findall(r"<tr>\s*<td><strong>", sec7_m))

    sinap_rms_base_cl, sinap_rms_silent_cl = _compute_sinap_rms_clauses(book_data["sinap_rms_table"])
    html_size_mb = fmt_dec((html_bytes or 16_000_000) / (1024.0 * 1024.0), 1)
    cal = book_data["calidad"]

    ctx: dict[str, Any] = {
        "VERSION": str(release_cfg["version"]),
        "RELEASE_DATE_ISO": release_date,
        "RELEASE_YEAR": str(release_yr),
        "RELEASE_MONTH_YEAR_ES": fmt_month_year_es(release_date),
        "CUTOFF_ISO": cutoff_iso,
        "CUTOFF_ES": fmt_date_es(cutoff_iso),
        "CUTOFF_SHORT": fmt_short_month_year_es(cutoff_iso),
        "CUTOFF_YEAR": str(cutoff_yr),
        "DOI_CONCEPT": str(release_cfg["concept_doi"]),
        "DOI_VERSION": str(release_cfg.get("version_doi", release_cfg["concept_doi"])),
        "DOI_THEORETICAL": str(release_cfg["theoretical_doi"]),
        "ORCID": str(release_cfg["author_orcid"]),
        "AUTHOR_NAME": str(release_cfg["author_name"]),
        "AUTHOR_CITE": str(release_cfg["author_cite"]),
        "AUTHOR_EMAIL": str(release_cfg["author_email"]),
        "REPO_URL": str(release_cfg["repo_url"]),
        "LIVE_URL": str(release_cfg["live_url"]),
        "LICENSE_ID": str(release_cfg["license_id"]),
        "YEAR_MIN_CL": str(yr_min_cl),
        "YEAR_MAX_CL": str(yr_max_cl),
        "YEAR_SPAN_CL": f"{yr_min_cl}–{yr_max_cl}",
        "YEAR_MIN_RMS": str(yr_min_rms),
        "YEAR_MAX_RMS": str(yr_max_rms),
        "YEAR_SPAN_RMS": f"{yr_min_rms}–{yr_max_rms}",
        "YEAR_RECENT_MIN": str(yr_max_cl - 1),
        "RECENT_SPAN": f"{yr_max_cl - 1}–{yr_max_cl}",
        "TOTAL_CHILE": fmt_int(n_cl),
        "TOTAL_CHILE_RAW": str(n_cl),
        "GBIF_CL": fmt_int(gbif_cl),
        "GBIF_CL_RAW": str(gbif_cl),
        "INAT_CL": fmt_int(inat_cl),
        "INAT_CL_RAW": str(inat_cl),
        "DUP_REMOVED": fmt_int(dup_removed),
        "DUP_REMOVED_RAW": str(dup_removed),
        "N_REGIONES": str(n_regiones),
        "N_COMUNAS": str(n_comunas),
        "N_PISOS_CL": str(n_pisos_cl),
        "WAV_CL": fmt_int(wav_cl),
        "WAV_CL_RAW": str(wav_cl),
        "PCT_WAV_CL": fmt_pct(pct_wav_cl, 1),
        "M4A_CL": fmt_int(m4a_cl),
        "M4A_CL_RAW": str(m4a_cl),
        "MP3_CL": fmt_int(mp3_cl),
        "MP3_CL_RAW": str(mp3_cl),
        "PCT_RMS_CL": fmt_pct(pct_rms_cl, 1),
        "TOP3_REG_NAMES": top3_names,
        "PCT_TOP3_REG": fmt_pct(pct_top3, 1),
        "REG_GAP_CLAUSE_HTML": _compute_reg_gap_clause(regional_plot),
        "BORDER_TOTAL": fmt_int(len(border_evs)),
        "BORDER_OK": fmt_int(len(border_evs) - len(qa_evs)),
        "BORDER_QA": fmt_int(len(qa_evs)),
        "BORDER_QA_DETAIL_HTML": _compute_qa_border_detail(border_evs, qa_evs),
        "SINAP_TOTAL": fmt_int(sinap_tot),
        "SINAP_CON_AUDIO": fmt_int(sinap_con),
        "PCT_SINAP_COV": fmt_pct(pct_sinap_cov, 1),
        "SINAP_SILENT": fmt_int(sinap_silent),
        "EN_SINAP_CL": fmt_int(en_sinap_cl),
        "EN_SINAP_CL_RAW": str(en_sinap_cl),
        "SINAP_TOTAL_RAW": str(sinap_tot),
        "N_REGIONES_RAW": str(n_regiones),
        "PCT_EN_SINAP_CL": fmt_pct(pct_en_sinap_cl, 1),
        "FUERA_SINAP_CL": fmt_int(fuera_sinap_cl),
        "RAMSAR_CL": fmt_int(k["en_sitio_ramsar_chile"]),
        "BIOSFERA_CL": fmt_int(k["en_reserva_biosfera_chile"]),
        "BNP_CL": fmt_int(k["en_bnp_chile"]),
        "SINAP_GT70_CLAUSE_HTML": _compute_sinap_gt70_clause(book_data["sinap_nacional"]),
        "MZ_NG": fmt_int((mz_rows.get("Norte Grande") or {}).get("total") or 0),
        "MZ_NC": fmt_int((mz_rows.get("Norte Chico") or {}).get("total") or 0),
        "MZ_ZC": fmt_int((mz_rows.get("Zona Central") or {}).get("total") or 0),
        "MZ_ZS": fmt_int((mz_rows.get("Zona Sur") or {}).get("total") or 0),
        "MZ_ZA": fmt_int((mz_rows.get("Zona Austral") or {}).get("total") or 0),
        "MZ_TOP_NAME": str(mz_top["macrozona"]),
        "MZ_TOP_PCT": fmt_pct(mz_top["pct_pais"], 1),
        "MZ_TOP_TOTAL": fmt_int(mz_top["total"]),
        "MZ_WAV_TOP_NAME": str(mz_wav_top["macrozona"]),
        "MZ_WAV_TOP_PCT": fmt_pct(mz_wav_top["pct_wav"], 1),
        "MZ_WAV_TOP_SINAP": fmt_int(mz_wav_top["en_sinap"]),
        "MZ_WAV_TOP_SINAP_PCT": fmt_pct(mz_wav_sinap_pct, 1),
        "AMPH_CL": fmt_int(amph_cl),
        "AMPH_SUR": fmt_int(amph_sur),
        "PCT_AMPH_SUR": fmt_pct(pct_amph_sur, 1),
        "AMPH_NG": fmt_int(amph_ng),
        "AVES_CL": fmt_int(aves_cl),
        "PCT_AVES_CL": fmt_pct(pct_aves_cl, 1),
        "PCT_AVES_CL_NUM": fmt_dec(pct_aves_cl, 1),
        "PCT_AVES_CL_EN": f"{pct_aves_cl:.1f}",
        "SIN_CLASE_CL": fmt_int(sin_clase_cl),
        "MAM_CL": fmt_int(mam_cl),
        "INS_CL": fmt_int(ins_cl),
        "PCT_COL": fmt_pct(k["col_pct"], 2),
        "PCT_COL_NUM": fmt_dec(k["col_pct"], 2),
        "UNIQUE_COL": fmt_int(k["unique_col"]),
        "UNIQUE_COL_RAW": str(int(k["unique_col"])),
        "PCT_SBAP": fmt_pct(k["sbap_pct"], 2),
        "PCT_SBAP_NUM": fmt_dec(k["sbap_pct"], 2),
        "UNIQUE_SBAP": fmt_int(k["unique_sbap"]),
        "UNIQUE_SBAP_RAW": str(int(k["unique_sbap"])),
        "N_TAXA_ES": fmt_int(len(taxa_by_name)),
        "N_TAXA_ES_RAW": str(len(taxa_by_name)),
        "N_ESPECIES_33": fmt_int(len(book_data["species"])),
        "XC_TOTAL": fmt_int(xc_total),
        "XC_BIRD_N": fmt_int(xc_bird_n),
        "XC_BIRD_MP3_PCT": fmt_pct(xc_bird_mp3_pct, 1),
        "XC_SC_N": fmt_int(xc_sc_n),
        "XC_OTHER_N": fmt_int(xc_other_n),
        "XC_ALL_MP3_PCT": fmt_pct(xc_all_mp3_pct, 1),
        "INAT_ALL_WAV": fmt_int(inat_wav_all),
        "HORA_CL_PCT": fmt_pct(cal["hora_exacta_cl_pct"], 1),
        "HORA_RMS_PCT": fmt_pct(cal["hora_exacta_rms_pct"], 1),
        "UNCERT_CL_M": fmt_dec(cal["incertidumbre_cl_mediana_m"], 1),
        "UNCERT_RMS_M": fmt_dec(cal["incertidumbre_rms_mediana_m"], 1),
        "SHARED_AUDIO_EXTRA": fmt_int(shared_audio_extra),
        "PCT_NC_LICENSES": fmt_pct(lic_nc_pct, 1),
        "PCT_NC_LICENSES_INT": str(int(lic_nc_pct)),
        "GEO_TOTAL_CL": fmt_int(geo_tot_cl),
        "GEO_TOTAL_CL_RAW": str(geo_tot_cl),
        "GEO_RMS": fmt_int(geo_tot_rms),
        "GEO_RMS_RAW": str(geo_tot_rms),
        "GEO_SC_CL": fmt_int(geo_sc_cl),
        "GEO_SC_CL_RAW": str(geo_sc_cl),
        "GEO_SC_RMS": fmt_int(geo_sc_rms),
        "GEO_XC_SC_RMS": fmt_int(xc_sc_rms),
        "GEO_INAT_SC_RMS": fmt_int(inat_sc_rms),
        "GEO_DESC_CL": fmt_int(geo_desc_cl),
        "GEO_DESC_CL_RAW": str(geo_desc_cl),
        "GEO_DESC_RMS": fmt_int(geo_desc_rms),
        "N_SPEC": fmt_int(n_spec),
        "N_SPEC_RAW": str(n_spec),
        "N_SPEC_SP": fmt_int(n_spec_sp),
        "N_SPEC_SP_RAW": str(n_spec_sp),
        "N_CAROUSEL": fmt_int(n_carousel),
        "N_CAROUSEL_RAW": str(n_carousel),
        "N_HOME_SCENES": fmt_int(n_home_scenes),
        "N_HOME_SCENES_RAW": str(n_home_scenes),
        "TOTAL_RMS": fmt_int(n_rms),
        "TOTAL_RMS_RAW": str(n_rms),
        "GBIF_RMS": fmt_int(gbif_rms),
        "INAT_RMS": fmt_int(inat_rms),
        "WAV_RMS": fmt_int(wav_rms),
        "M4A_RMS": fmt_int(m4a_rms),
        "MP3_RMS": fmt_int(mp3_rms),
        "EN_SINAP_RMS": fmt_int(en_sinap_rms),
        "EN_SINAP_RMS_RAW": str(en_sinap_rms),
        "N_CERROS_RMS": fmt_int(n_cerros_rms),
        "RMS_INAT_STREAMS": fmt_int(rms_inat_streams),
        "RMS_INAT_STREAMS_RAW": str(rms_inat_streams),
        "RMS_INAT_STREAMS_EN": f"{rms_inat_streams:,}",
        "RMS_XC_EXT": fmt_int(rms_xc_ext),
        "RMS_XC_EXT_RAW": str(rms_xc_ext),
        "RMS_XC_EXT_EN": f"{rms_xc_ext:,}",
        "HTTP_LEGACY_CL": fmt_int(http_legacy_cl),
        "HTTP_LEGACY_CL_RAW": str(http_legacy_cl),
        "RMS_OBS_PHOTOS": fmt_int(obs_photos_rms),
        "RMS_UNIQUE_PHOTO_OBS": fmt_int(unique_photo_obs_rms),
        "PCT_REF_IMG_RMS": fmt_pct(pct_ref_rms, 1),
        "PCT_NAME_ES_RMS": fmt_pct(pct_es_rms, 1),
        "RMS_ENDEMIC": fmt_int(org_end),
        "RMS_NATIVE": fmt_int(org_nat),
        "RMS_INTRODUCED": fmt_int(org_int),
        "TROG_AEDON": fmt_int(t_aedon),
        "TROG_MUSCULUS": fmt_int(t_musc),
        "TROG_SUBSP": fmt_int(t_subsp),
        "TROG_SUM": fmt_int(t_sum),
        "HR_RMS_N": fmt_int(hr_tot_rms),
        "HR_TARDE_N": fmt_int(hr_tarde),
        "PCT_HR_TARDE": fmt_pct(pct_tarde, 1),
        "HR_AMANE_N": fmt_int(hr_amane),
        "PCT_HR_AMANE": fmt_pct(pct_amane, 1),
        "HR_NOCHE_N": fmt_int(hr_noche),
        "PCT_HR_NOCHE": fmt_pct(pct_noche, 1),
        "URB_RMS_N": fmt_int(urb_rms),
        "PCT_URB_RMS": fmt_pct(pct_urb_rms, 1),
        "PCT_URB_RMS_NUM": fmt_dec(pct_urb_rms, 1),
        "PCT_URB_RMS_EN": f"{pct_urb_rms:.1f}",
        "P32_AUDIOS": fmt_int(p32["total_rms"]),
        "P32_WAV": fmt_int(p32["wav_rms"]),
        "P46_AUDIOS": fmt_int(p46["total_rms"]),
        "P46_WAV": fmt_int(p46["wav_rms"]),
        "SINAP_RMS_BASE_CLAUSE_HTML": sinap_rms_base_cl,
        "SINAP_RMS_SILENT_CLAUSE_HTML": sinap_rms_silent_cl,
        "N_BIB_REFS": fmt_int(n_bib_refs),
        "N_BIB_REFS_RAW": str(n_bib_refs),
        "N_BIB_SCI": fmt_int(n_bib_sci),
        "N_BIB_INST": fmt_int(n_bib_inst),
        "N_EXPORT_TABLES": fmt_int(n_export_tables),
        "N_EXPORT_TABLES_RAW": str(n_export_tables),
        "N_REPRO_SCRIPTS": fmt_int(repro_scripts_count),
        "N_INICIATIVAS": fmt_int(n_iniciativas),
        "HTML_SIZE_MB": html_size_mb,
        **_compute_spectral_examples_md(carousel_items),
    }
    return {k: str(v) for k, v in ctx.items()}


def apply_template_context(template_text: str, ctx: dict[str, Any], *, strict: bool = True) -> str:
    """Reemplaza todos los marcadores `{{KEY}}` validando que no queden claves huerfanas."""
    pattern = re.compile(r"\{\{([A-Z0-9_]+)\}\}")
    missing: list[str] = []

    def _sub(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in ctx:
            missing.append(key)
            return match.group(0)
        return str(ctx[key])

    rendered = pattern.sub(_sub, template_text)
    if strict and missing:
        raise KeyError(f"Marcadores sin definir en contexto: {sorted(set(missing))}")
    return rendered
