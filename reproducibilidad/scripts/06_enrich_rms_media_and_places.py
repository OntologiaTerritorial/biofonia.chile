# -*- coding: utf-8 -*-
"""Enriquece los 2.641 eventos de RMS con fotografias de observaciones y lugares.

1. Consulta por lotes (100 IDs/request) la API publica de iNaturalist para obtener
   fotos reales asociadas a cada observacion sonora (photo_url), place_guess y notas.
2. Consulta la API REST de Wikipedia/Wikimedia Commons para obtener fotografias
   verificadas y resumenes de areas protegidas SINAP y hitos de la RMS.
3. Audita el subformato WAV (PCM 16/24-bit) en muestras de Xeno-canto e iNaturalist.
"""

from __future__ import annotations

import json
from pathlib import Path
import struct
import sys
import time
from typing import Any
import urllib.parse

import pandas as pd
import requests

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
HEADERS = {"User-Agent": "BiofoniaMediaEnricher/1.0"}

WIKI_PLACES = {
    "Santuario de la Naturaleza Yerba Loca": "Santuario de la naturaleza Yerba Loca",
    "Santuario de la Naturaleza Laguna de Batuco": "Laguna de Batuco",
    "Parque Nacional Río Clarillo": "Parque nacional Río Clarillo",
    "Parque Nacional La Campana": "Parque nacional La Campana",
    "Monumento Natural El Morado": "Monumento natural El Morado",
    "Monumento Natural Quebrada de La Plata": "Quebrada de la Plata",
    "Reserva Nacional Roblería del Cobre de Loncha": "Reserva nacional Roblería del Cobre de Loncha",
    "Parque Nacional Glaciares de Santiago": "Cajón del Maipo",
    "Santuario de la Naturaleza Predio Cascada de las Ánimas": "Cajón del Maipo",
    "Cerro San Cristóbal": "Cerro San Cristóbal (Santiago)",
    "Cerro Santa Lucía": "Cerro Santa Lucía",
    "Cerro Manquehue": "Cerro Manquehue",
    "Cerro Chena": "Cerro Chena",
    "Cerro Renca": "Cerro Renca",
    "Quebrada de Macul": "Parque natural Quebrada de Macul",
}


def inspect_wav_header(url: str) -> str:
    """Lee los primeros 64 bytes de un WAV para verificar audioFormat y bitsPerSample."""
    try:
        r = requests.get(url, headers={**HEADERS, "Range": "bytes=0-63"}, timeout=12)
        b = r.content
        if len(b) >= 36 and b[:4] == b"RIFF" and b[8:12] == b"WAVE":
            fmt_idx = b.find(b"fmt ")
            if fmt_idx != -1 and len(b) >= fmt_idx + 24:
                audio_fmt, channels, sample_rate, _, _, bits = struct.unpack("<HHIIHH", b[fmt_idx + 8 : fmt_idx + 24])
                return f"fmt={audio_fmt} ch={channels} sr={sample_rate}Hz {bits}bit"
        return "header_non_standard"
    except Exception as exc:
        return f"err:{exc}"


def fetch_inat_photos(inat_ids: list[str]) -> dict[str, dict[str, Any]]:
    """Obtiene photo_url, place_guess y notas de campo desde iNaturalist por lotes."""
    out: dict[str, dict[str, Any]] = {}
    batch_size = 100
    for i in range(0, len(inat_ids), batch_size):
        chunk = inat_ids[i : i + batch_size]
        url = "https://api.inaturalist.org/v1/observations"
        params = {"id": ",".join(chunk), "per_page": batch_size}
        for attempt in range(3):
            try:
                r = requests.get(url, params=params, headers=HEADERS, timeout=20)
                if r.status_code == 200:
                    for obs in r.json().get("results", []):
                        oid = str(obs["id"])
                        photos = obs.get("photos") or []
                        photo_med = None
                        photo_attr = None
                        if photos:
                            p0 = photos[0]
                            raw_u = p0.get("url") or ""
                            photo_med = raw_u.replace("square.", "medium.") if "square." in raw_u else raw_u
                            photo_attr = p0.get("attribution")
                        out[oid] = {
                            "photo_url": photo_med,
                            "photo_attr": photo_attr,
                            "place_guess": obs.get("place_guess"),
                            "obs_desc": (obs.get("description") or "")[:240] or None,
                        }
                    break
            except Exception:
                time.sleep(0.8 * (2**attempt))
        print(f"  -> iNat lotes: {min(i + batch_size, len(inat_ids))}/{len(inat_ids)}")
        time.sleep(0.2)
    return out


def fetch_wiki_places() -> dict[str, dict[str, Any]]:
    """Obtiene miniaturas y resumenes verificados de Wikipedia ES para hitos/areas de la RMS."""
    places_info: dict[str, dict[str, Any]] = {}
    cache: dict[str, dict[str, Any]] = {}
    for label, title in WIKI_PLACES.items():
        if title in cache:
            places_info[label] = cache[title]
            continue
        slug = urllib.parse.quote(title.replace(" ", "_"))
        url = f"https://es.wikipedia.org/api/rest_v1/page/summary/{slug}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=12)
            if r.status_code == 200:
                d = r.json()
                info = {
                    "title": d.get("title"),
                    "extract": d.get("extract"),
                    "thumb": (d.get("thumbnail") or {}).get("source"),
                    "wiki_url": ((d.get("content_urls") or {}).get("desktop") or {}).get("page"),
                }
                cache[title] = info
                places_info[label] = info
                print(f"  [WIKI OK] {label} -> thumb={bool(info['thumb'])}")
            else:
                print(f"  [WIKI {r.status_code}] {label} ({title})")
        except Exception as exc:
            print(f"  [WIKI ERR] {label}: {exc}")
    return places_info


def main() -> None:
    df_rms = pd.read_csv(DATA_DIR / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    inat_ids = sorted({str(int(x)) if isinstance(x, float) else str(x) for x in df_rms["inat_obs_id"].dropna().unique()})
    print(f"[MEDIA] IDs iNaturalist unicos en RMS: {len(inat_ids)}")

    inat_media = fetch_inat_photos(inat_ids)
    with_photo = sum(1 for v in inat_media.values() if v.get("photo_url"))
    print(f"[MEDIA] Observaciones iNat con fotografia real: {with_photo}/{len(inat_media)}")

    print("\n[MEDIA] Consultando Wikipedia/Wikimedia para areas SINAP y hitos RMS...")
    wiki_places = fetch_wiki_places()

    print("\n[AUDIT WAV] Inspeccionando cabeceras PCM de WAVs en RMS...")
    wav_xc = df_rms[(df_rms["audio_ext"] == "wav") & (df_rms["audio_url"].str.contains("xeno-canto", na=False))].head(4)
    wav_in = df_rms[(df_rms["audio_ext"] == "wav") & (df_rms["audio_url"].str.contains("inaturalist", na=False))].head(4)
    for tag, sub in [("Xeno-canto WAV", wav_xc), ("iNaturalist WAV", wav_in)]:
        for r in sub.itertuples(index=False):
            print(f"  {tag} ({r.event_uid}): {inspect_wav_header(r.audio_url)}")

    out = {
        "inat_media": inat_media,
        "wiki_places": wiki_places,
        "stats": {
            "inat_unique_rms": len(inat_media),
            "inat_with_photo_rms": with_photo,
            "wiki_places_with_thumb": sum(1 for v in wiki_places.values() if v.get("thumb")),
        },
    }
    out_path = DATA_DIR / "rms_media_enrichment.json"
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
    print(f"\n[MEDIA] Guardado en {out_path}")


if __name__ == "__main__":
    main()
