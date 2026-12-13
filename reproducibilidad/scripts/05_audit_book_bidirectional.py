# -*- coding: utf-8 -*-
"""Auditoria bidireccional del Libro Digital Biofonia (v2).

Verifica:
1. Direccion Citas -> Bibliografia (0 citas huerfanas sin entrada APA 7).
2. Direccion Bibliografia -> Citas (0 referencias sin citar en el cuerpo).
3. Direccion Datos reales (CSV) <-> JSON/JS del libro <-> cifras en prosa HTML.
4. Integridad estructural HTML/JS (IDs de tablas, graficos, mapas y navegacion).
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BOOK_DIR = BASE_DIR / "libro"


def extract_embedded_data(html: str) -> dict:
    marker = "window.BIOFONIA_BOOK_DATA = "
    start = html.find(marker)
    assert start != -1, "No se encontro window.BIOFONIA_BOOK_DATA embebido en index.html"
    start += len(marker)
    end = html.find(";\n", start)
    if end == -1:
        end = html.find(";\r\n", start)
    assert end != -1, "No se encontro cierre de window.BIOFONIA_BOOK_DATA"
    return json.loads(html[start:end].replace("<\\/", "</"))


def main() -> None:
    files_in_book = sorted(p.name for p in BOOK_DIR.iterdir())
    assert files_in_book == ["index.html"], f"La carpeta libro/ debe contener unicamente index.html, contiene: {files_in_book}"

    html = (BOOK_DIR / "index.html").read_text(encoding="utf-8")
    for rel_ref in ("./styles.css", "./book_data.js", "./biofonia_observatorio_datos.json"):
        assert rel_ref not in html, f"Referencia auxiliar prohibida encontrada en HTML: {rel_ref}"

    data = extract_embedded_data(html)

    # Dividir cuerpo (sec1..sec7) vs bibliografia (sec8)
    sec8_pos = html.find('id="sec8"')
    assert sec8_pos != -1, "No se encontro sec8 (Bibliografia)"
    body_html = html[:sec8_pos]
    bib_html = html[sec8_pos:]

    # 1. Citas <-> Bibliografia
    cited_refs = set(re.findall(r'href="#(ref-[a-z0-9]+)"', body_html))
    bib_defs = set(re.findall(r'id="(ref-[a-z0-9]+)"', bib_html))

    missing_in_bib = sorted(cited_refs - bib_defs)
    uncited_in_body = sorted(bib_defs - cited_refs)
    print(f"[AUDIT CITA<->BIB] Citadas en texto={len(cited_refs)} | En bibliografia={len(bib_defs)}")
    print(f"  - Citas sin entrada en bibliografia: {missing_in_bib}")
    print(f"  - Entradas en bibliografia sin citar: {uncited_in_body}")
    assert not missing_in_bib, f"Citas rotas: {missing_in_bib}"
    assert not uncited_in_body, f"Referencias sin citar: {uncited_in_body}"

    # 2. Auditoria Datos CSV <-> JSON libro <-> Prosa HTML
    df_cl = pd.read_csv(DATA_DIR / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    df_rms = pd.read_csv(DATA_DIR / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    df_brechas = pd.read_csv(DATA_DIR / "sinap_brechas_bioacusticas.csv", low_memory=False)

    assert len(df_cl) == data["kpis"]["total_chile"] == 9478
    assert len(df_rms) == data["kpis"]["total_rms"] == 2641 == len(data["rms_events"])
    assert int((df_cl["audio_ext"] == "wav").sum()) == data["kpis"]["by_format_chile"]["wav"] == 2345
    assert int((df_rms["audio_ext"] == "wav").sum()) == data["kpis"]["by_format_rms"]["wav"] == 830
    assert int(df_rms["en_sinap"].sum()) == data["kpis"]["en_sinap_rms"] == 248
    assert int((df_brechas["audios_total"] > 0).sum()) == data["kpis"]["sinap_con_audio"] == 91
    assert len(df_brechas) == data["kpis"]["sinap_total"] == 246

    expected_prose_tokens = [
        "9.478",
        "2.641",
        "830",
        "2.345",
        "97,42%",
        "85,16%",
        "155",
        "246",
        "248",
        "53,0%",
        "56,6%",
        "2.122",
    ]
    missing_prose = [tok for tok in expected_prose_tokens if tok not in body_html]
    print(f"[AUDIT PROSA<->DATOS] Tokens verificados={len(expected_prose_tokens)} | Faltantes={missing_prose}")
    assert not missing_prose, f"Cifras inconsistentes en prosa: {missing_prose}"

    # 3. Integridad estructural DOM <-> JS
    required_ids = [
        "kpiGridSec1",
        "tblTaxonomiaBody",
        "tblRegionesBody",
        "tblDatasetsBody",
        "tblLicenciasBody",
        "tblEcosistemasRmsBody",
        "sinapRmsTbody",
        "speciesTbody",
        "chartTemporalCl",
        "chartRegionalCl",
        "chartMonthlyRms",
        "chartHorariosRms",
        "bioMap",
        "audioPlayer",
        "audioList",
        "spSearch",
        "fltFormat",
        "fltSinap",
        "fltComuna",
        "fltPhoto",
        "fltQuery",
        "fltYearMin",
        "miniSatMap",
        "obsPhotoWrap",
        "placeRefWrap",
        "audioDirectLink",
    ]
    for rid in required_ids:
        cnt = len(re.findall(rf'id="{re.escape(rid)}"', html))
        assert cnt == 1, f"ID '{rid}' aparece {cnt} veces (se esperaba 1)"

    sec_ids = set(re.findall(r'<section class="chapter[^"]*" id="(sec\d+)"', html))
    cap_btns = set(re.findall(r'data-cap="(sec\d+)"', html))
    nav_btns = set(re.findall(r'data-nav="(sec\d+)"', html))
    assert cap_btns == sec_ids, f"Mismatch TOC vs sections: {cap_btns} vs {sec_ids}"
    assert nav_btns.issubset(sec_ids), f"Mismatch header nav vs sections: {nav_btns} vs {sec_ids}"

    print(f"[AUDIT DOM<->JS] Secciones={sorted(sec_ids)} | IDs verificados={len(required_ids)} OK")
    print("[AUDIT] AUDITORIA BIDIRECCIONAL SUPERADA AL 100%.")


if __name__ == "__main__":
    main()
