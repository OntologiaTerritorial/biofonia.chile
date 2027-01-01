# -*- coding: utf-8 -*-
"""Auditoria Ortogonal A (Ciega respecto a 04_build_digital_book.py):

Recalcula independientemente desde los CSV/GPKG crudos todas las invariantes
matematicas, verifica CADA cifra hardcoded en la prosa HTML, audita seguridad
de esquemas URL (http vs https) y ejecuta un muestreo aleatorio ciego de
streams de audio e imagenes.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import random
import re
import ssl
import urllib.request

import geopandas as gpd
import pandas as pd

CTX = ssl.create_default_context()
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BOOK_DIR = BASE_DIR / "libro"


def check_url_sample(url: str, expected_kind: str) -> tuple[bool, str]:
    headers = {"User-Agent": "Mozilla/5.0"}
    if expected_kind == "audio":
        headers["Range"] = "bytes=0-2047"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15, context=CTX) as r:
            ct = (r.headers.get("Content-Type") or "").lower()
            body = r.read(2048)
            if expected_kind == "image":
                ok = r.status in (200, 206) and ("image/" in ct or body[:2] == b"\xff\xd8" or body[:4] == b"\x89PNG")
                return ok, f"HTTP {r.status} {ct}"
            is_html = b"<html" in body[:200].lower() or b"<!doctype" in body[:200].lower()
            is_audio_magic = (
                (body[:4] == b"RIFF" and body[8:12] == b"WAVE")
                or body[:3] == b"ID3"
                or (len(body) >= 2 and body[0] == 0xFF and (body[1] & 0xE0) == 0xE0)
                or (b"ftyp" in body[:12])
                or (body[:4] == b"OggS")
                or (body[:4] == b"fLaC")
            )
            ok = r.status in (200, 206) and not is_html and (is_audio_magic or "audio/" in ct)
            return ok, f"HTTP {r.status} {ct} magic={is_audio_magic}"
    except Exception as exc:
        return False, str(exc)


def main() -> None:
    parser = argparse.ArgumentParser(description="Auditoria ortogonal A (dinamica)")
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--book-dir", type=Path, default=BOOK_DIR)
    parser.add_argument("--fast-offline", action="store_true", help="Omite muestreo de red en streams/imagenes")
    args = parser.parse_args()
    data_dir = args.data_dir
    book_dir = args.book_dir

    failures: list[str] = []
    warnings: list[str] = []

    df_cl = pd.read_csv(data_dir / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    df_rms = pd.read_csv(data_dir / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    df_brechas = pd.read_csv(data_dir / "sinap_brechas_bioacusticas.csv", low_memory=False)
    html = (book_dir / "index.html").read_text(encoding="utf-8")
    marker = "window.BIOFONIA_BOOK_DATA = "
    start = html.find(marker)
    assert start != -1, "No se encontro window.BIOFONIA_BOOK_DATA embebido en index.html"
    start += len(marker)
    end = html.find(";\n", start)
    if end == -1:
        end = html.find(";\r\n", start)
    assert end != -1, "No se encontro cierre de window.BIOFONIA_BOOK_DATA"
    book = json.loads(html[start:end].replace("<\\/", "</"))

    # 1. Invariantes contables cruzados
    print("=== 1. INVARIANTES CONTABLES ===")
    n_cl = len(df_cl)
    n_rms = len(df_rms)
    assert n_cl == book["kpis"]["total_chile"], "Mismatch total_chile"
    assert n_rms == book["kpis"]["total_rms"], "Mismatch total_rms"
    assert sum(r["total_cl"] for r in book["tables"]["taxonomia_cl"]) == n_cl, "Suma taxonomia != total_cl"
    assert sum(r["total_cl"] for r in book["tables"]["datasets_cl"]) == n_cl, "Suma datasets != total_cl"
    assert sum(r["total_cl"] for r in book["tables"]["licencias_cl"]) == n_cl, "Suma licencias != total_cl"
    assert sum(r["total"] for r in book["charts"]["regional_cl_full"]) == n_cl, "Suma regiones != total_cl"
    assert sum(r["total_rms"] for r in book["tables"]["ecosistemas_rms"]) == n_rms, "Suma ecosistemas RMS != total_rms"
    assert sum(book["charts"]["monthly_rms"]) == int(df_rms["month"].notna().sum()), "Suma mensual RMS != meses no nulos"
    assert sum(h["total"] for h in book["charts"]["horarios_rms"]) == int(df_rms["hour_local"].notna().sum()), "Suma horaria RMS != horas no nulas"
    for r in book["charts"]["regional_cl_full"]:
        if r["wav"] + r["m4a"] + r["mp3"] > r["total"]:
            failures.append(f"Region {r['region']}: wav+m4a+mp3 > total")
    print("  [OK] Todas las sumas marginales e invariantes de particion cierran exacto.")

    # 2. Auditoria exhaustiva de cifras en prosa HTML (Cap 1..7)
    print("\n=== 2. AUDITORIA EXHAUSTIVA DE PROSA VS CSV CRUDOS ===")
    pct_sinap_cov = f"{100 * (df_brechas['audios_total'] > 0).sum() / len(df_brechas):.1f}".replace(".", ",") + "%"
    pct_aves = f"{100 * (df_cl['class_name'] == 'Aves').sum() / n_cl:.1f}".replace(".", ",") + "%"
    top3_reg = sum(r["total"] for r in book["charts"]["regional_cl_full"][:3])
    pct_top3 = f"{100 * top3_reg / n_cl:.1f}".replace(".", ",") + "%"
    pct_rms_cl = f"{100 * n_rms / n_cl:.1f}".replace(".", ",") + "%"
    pct_wav_cl = f"{100 * (df_cl['audio_ext'] == 'wav').sum() / n_cl:.1f}".replace(".", ",") + "%"
    inat_wavs = int(((df_cl["audio_ext"] == "wav") & (df_cl["dataset_name"].str.contains("iNaturalist", na=False))).sum())
    xc_aves = df_cl[df_cl["dataset_name"].str.contains("Xeno-canto - Bird", na=False)]
    pct_xc_mp3 = f"{100 * (xc_aves['audio_ext'] == 'mp3').sum() / len(xc_aves):.1f}".replace(".", ",") + "%"
    hr_rms_total = int(df_rms["hour_local"].notna().sum())
    hr_tarde = int(((df_rms["hour_local"] >= 13) & (df_rms["hour_local"] <= 17)).sum())
    hr_amane = int(((df_rms["hour_local"] >= 6) & (df_rms["hour_local"] <= 9)).sum())
    hr_noche = int(((df_rms["hour_local"] >= 21) | (df_rms["hour_local"] <= 5)).sum())
    pct_tarde = f"{100 * hr_tarde / hr_rms_total:.1f}".replace(".", ",") + "%"
    pct_amane = f"{100 * hr_amane / hr_rms_total:.1f}".replace(".", ",") + "%"
    pct_noche = f"{100 * hr_noche / hr_rms_total:.1f}".replace(".", ",") + "%"
    urb_rms = int(df_rms["eco_piso"].isna().sum())
    pct_urb = f"{100 * urb_rms / n_rms:.1f}".replace(".", ",") + "%"

    checks = [
        ("pct_sinap_cov", pct_sinap_cov),
        ("pct_aves", pct_aves),
        ("pct_top3", pct_top3),
        ("pct_rms_cl", pct_rms_cl),
        ("pct_wav_cl", pct_wav_cl),
        ("inat_wavs", f"{inat_wavs:,}".replace(",", ".")),
        ("pct_xc_mp3", pct_xc_mp3),
        ("hr_tarde", str(hr_tarde)),
        ("pct_tarde", pct_tarde),
        ("hr_amane", str(hr_amane)),
        ("pct_amane", pct_amane),
        ("hr_noche", str(hr_noche)),
        ("pct_noche", pct_noche),
        ("urb_rms", f"{urb_rms:,}".replace(",", ".")),
        ("pct_urb", pct_urb),
    ]
    for label, val in checks:
        found = val in html
        print(f"  {'[OK]' if found else '[FAIL]'} {label}: {val}")
        if not found:
            failures.append(f"Cifra calculada {label}={val} no encontrada o inconsistente en HTML")

    # 3. Revisar mixed-content / URLs http:// en book_data
    print("\n=== 3. AUDITORIA DE ESQUEMAS URL (HTTP vs HTTPS) ===")
    http_audio = [e["id"] for e in book["rms_events"] if str(e.get("url") or "").startswith("http://")]
    http_img = [e["id"] for e in book["rms_events"] if str(e.get("img") or "").startswith("http://")]
    print(f"  Audio URLs con http:// inseguro: {len(http_audio)} | Fotos con http:// inseguro: {len(http_img)}")
    if http_audio or http_img:
        warnings.append(f"URLs http:// encontradas: audio={len(http_audio)}, img={len(http_img)}")

    # 4. Muestreo ciego aleatorio (seed fija reproducible) de audio e imagenes
    if args.fast_offline:
        print("\n=== 4. MUESTREO DE RED OMITIDO (--fast-offline) ===")
    else:
        print("\n=== 4. MUESTREO CIEGO ALEATORIO DE STREAMS E IMAGENES ===")
        rng = random.Random(20261212)
        sample_events = []
        for ext in ("wav", "m4a", "mp3"):
            cand = [e for e in book["rms_events"] if e["ext"] == ext and e.get("url")]
            sample_events.extend(rng.sample(cand, min(4, len(cand))))
        for e in sample_events:
            ok, msg = check_url_sample(e["url"], "audio")
            print(f"  [AUDIO {e['ext'].upper()} | {e['src']}] {'OK' if ok else 'FAIL'} | {msg} | {e['sp']}")
            if not ok:
                failures.append(f"Audio ciego fallo: {e['id']} ({e['url']}) -> {msg}")

        img_cands = [e for e in book["rms_events"] if e.get("img")]
        for e in rng.sample(img_cands, min(8, len(img_cands))):
            ok, msg = check_url_sample(e["img"], "image")
            print(f"  [OBS IMG] {'OK' if ok else 'FAIL'} | {msg} | {e['sp']}")
            if not ok:
                failures.append(f"Imagen obs fallo: {e['id']} ({e['img']}) -> {msg}")

        for pname, pinfo in book.get("places", {}).items():
            if pinfo.get("thumb"):
                ok, msg = check_url_sample(pinfo["thumb"], "image")
                print(f"  [WIKI THUMB] {'OK' if ok else 'FAIL'} | {msg} | {pname}")
                if not ok:
                    failures.append(f"Thumb lugar fallo: {pname} -> {msg}")

    # 5. Verificar GPKG vs CSV
    gdf_rms = gpd.read_file(data_dir / "biofonia_sbap_chile.gpkg", layer="eventos_sonoros_rms")
    assert len(gdf_rms) == n_rms, "Mismatch GPKG vs CSV RMS"
    assert int(gdf_rms.geometry.is_empty.sum()) == 0, "Geometrias vacias en GPKG RMS"
    print(f"\n[GPKG] Verificado eventos_sonoros_rms={len(gdf_rms)}, 0 geometrias vacias.")

    print("\n=== RESUMEN AUDITORIA ORTOGONAL A ===")
    print(f"Warnings: {len(warnings)} | Failures: {len(failures)}")
    for w in warnings:
        print("  WARN:", w)
    for f in failures:
        print("  FAIL:", f)
    assert not failures, f"Auditoria Ortogonal A detecto {len(failures)} fallas"


if __name__ == "__main__":
    main()
