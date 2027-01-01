# -*- coding: utf-8 -*-
"""Precomputa espectrogramas STFT reales (0-12 kHz) y métricas espectrales por banda
para:
  1) Las estaciones emblemáticas de Galería Sonora (biofonía + geofonía de Chile/RMS), y
  2) TODAS las especies únicas presentes en el catálogo nacional y todos los subtipos geofónicos,
     de modo que cualquier punto seleccionado en el mapa despliegue un espectro real.

Salida limpia: data/spectral_profiles.json
"""

from __future__ import annotations

import base64
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import shutil
import ssl
import subprocess
import urllib.request
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy.signal import stft

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CACHE_DIR = BASE_DIR / "scratch" / "audio_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
FFMPEG_EXE = os.environ.get("FFMPEG_EXE") or shutil.which("ffmpeg") or r"C:\ffmpeg\bin\ffmpeg.EXE"
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "ObservatorioBioacusticoChile/1.0"}

N_TIME = 72
N_FREQ = 48
MAX_HZ = 12000.0
SR = 24000


def download_audio(url: str, uid: str, ext: str) -> Path | None:
    safe_id = "".join(c if c.isalnum() or c in "-_" else "_" for c in uid)
    out = CACHE_DIR / f"{safe_id}.{ext or 'audio'}"
    if out.exists() and out.stat().st_size > 1000:
        return out
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20, context=CTX) as resp:
            data = resp.read(4 * 1024 * 1024)
        out.write_bytes(data)
        return out
    except Exception:
        return None


def decode_pcm_24k(path: Path, max_sec: float = 20.0) -> tuple[np.ndarray, float] | None:
    cmd = [
        FFMPEG_EXE, "-y", "-t", str(max_sec), "-i", str(path),
        "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "pipe:1",
    ]
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, timeout=22)
        if proc.returncode != 0 or len(proc.stdout) < 4000:
            return None
        y = np.frombuffer(proc.stdout, dtype=np.float32)
        return y, float(len(y)) / SR
    except Exception:
        return None


def compute_stft_profile(y: np.ndarray, dur: float) -> dict[str, Any] | None:
    if len(y) == 0 or float(np.max(np.abs(y))) < 1e-5:
        return None
    f, _t, Zxx = stft(y, fs=SR, nperseg=1024, noverlap=512, window="hann", padded=True)
    power = np.abs(Zxx) ** 2

    b_geo = float(power[(f >= 50) & (f < 1200)].sum())
    b_low = float(power[(f >= 1200) & (f < 2500)].sum())
    b_mid = float(power[(f >= 2500) & (f < 7500)].sum())
    b_hi = float(power[(f >= 7500) & (f <= 12000)].sum())
    raw_tot = b_geo + b_low + b_mid + b_hi
    if raw_tot <= 1e-9:
        return None
    tot = raw_tot

    avg_spec = power.mean(axis=1)
    valid_mask = f >= 80
    peak_idx = int(np.argmax(avg_spec[valid_mask]))
    peak_hz = int(round(float(f[valid_mask][peak_idx])))
    centroid_hz = int(round(float((f[valid_mask] * avg_spec[valid_mask]).sum() / max(avg_spec[valid_mask].sum(), 1e-12))))

    db = 10.0 * np.log10(power + 1e-10)
    f_idx_edges = np.linspace(2, len(f), N_FREQ + 1, dtype=int)
    f_binned = np.zeros((N_FREQ, db.shape[1]), dtype=np.float32)
    for bi in range(N_FREQ):
        s, e = f_idx_edges[bi], max(f_idx_edges[bi] + 1, f_idx_edges[bi + 1])
        f_binned[bi, :] = np.max(db[s:e, :], axis=0)

    t_idx_edges = np.linspace(0, f_binned.shape[1], N_TIME + 1, dtype=int)
    mat = np.zeros((N_FREQ, N_TIME), dtype=np.float32)
    for ti in range(N_TIME):
        s, e = t_idx_edges[ti], max(t_idx_edges[ti] + 1, t_idx_edges[ti + 1])
        mat[:, ti] = np.mean(f_binned[:, s:e], axis=1)

    lo = float(np.percentile(mat, 12))
    hi = float(np.percentile(mat, 99.6))
    if hi - lo < 6.0:
        hi = lo + 6.0
    norm = np.clip((mat - lo) / (hi - lo), 0.0, 1.0)
    q = np.round(norm[::-1, :] * 255.0).astype(np.uint8)
    b64 = base64.b64encode(q.tobytes()).decode("ascii")

    return {
        "w": N_TIME,
        "h": N_FREQ,
        "max_hz": int(MAX_HZ),
        "dur": round(dur, 2),
        "peak_hz": peak_hz,
        "centroid_hz": centroid_hz,
        "bands": {
            "geofonia": round(100.0 * b_geo / tot, 1),
            "graves": round(100.0 * b_low / tot, 1),
            "paseriformes": round(100.0 * b_mid / tot, 1),
            "alta": round(100.0 * b_hi / tot, 1),
        },
        "data_b64": b64,
    }


def process_one(task: tuple[str, str, str, str | None]) -> tuple[str, str | None, dict[str, Any] | None]:
    uid, url, ext, sp_name = task
    local = download_audio(url, uid, ext)
    if local is None:
        return uid, sp_name, None
    decoded = decode_pcm_24k(local, max_sec=20.0)
    if decoded is None:
        return uid, sp_name, None
    y, dur = decoded
    return uid, sp_name, compute_stft_profile(y, dur)


def main() -> None:
    out_path = DATA_DIR / "spectral_profiles.json"
    existing = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    profiles_by_id: dict[str, Any] = {
        k: v for k, v in dict(existing.get("profiles_by_id", {})).items()
        if isinstance(v, dict) and 99.4 <= sum(v.get("bands", {}).values()) <= 100.6
    }
    profiles_by_species: dict[str, str] = {
        sp: uid for sp, uid in dict(existing.get("profiles_by_species", {})).items()
        if uid in profiles_by_id
    }
    carousel_cards: list[dict[str, Any]] = list(existing.get("carousel", []))

    df_rms = pd.read_csv(DATA_DIR / "biofonia_sbap_rms_eventos.csv", low_memory=False)
    df_cl = pd.read_csv(DATA_DIR / "biofonia_sbap_chile_eventos.csv", low_memory=False)
    geo = json.loads((DATA_DIR / "inat_geofonia_chile.json").read_text(encoding="utf-8"))
    taxa_path = DATA_DIR / "taxa_es_enrichment.json"
    taxa_by_name: dict[str, Any] = (
        json.loads(taxa_path.read_text(encoding="utf-8")).get("taxa_by_name", {})
        if taxa_path.exists() else {}
    )

    MACROZONA_BY_REGION = {
        "Arica y Parinacota": "Norte Grande",
        "Tarapacá": "Norte Grande",
        "Antofagasta": "Norte Grande",
        "Atacama": "Norte Chico",
        "Coquimbo": "Norte Chico",
        "Valparaíso": "Zona Central",
        "Metropolitana de Santiago": "Zona Central",
        "Libertador General Bernardo O'Higgins": "Zona Central",
        "Maule": "Zona Central",
        "Ñuble": "Zona Sur",
        "Biobío": "Zona Sur",
        "La Araucanía": "Zona Sur",
        "Los Ríos": "Zona Sur",
        "Los Lagos": "Zona Sur",
        "Aysén del General Carlos Ibáñez del Campo": "Zona Austral",
        "Magallanes y de la Antártica Chilena": "Zona Austral",
    }

    for df_tmp in (df_rms, df_cl):
        df_tmp["sp_canon"] = (
            df_tmp["col_canonical_name"]
            .fillna(df_tmp["species"])
            .fillna(df_tmp["scientific_name"])
            .fillna("Sin determinar")
            .astype(str)
        )
    rms_by_id: dict[str, dict[str, Any]] = df_cl.set_index("event_uid", drop=False).to_dict("index")

    # Verified static.inaturalist.org replacements for legacy Xeno-canto carousel entries
    # (prevents cross-origin Anubis PoW / ORB failures in HTTP/HTTPS browsers)
    carousel_inat_replacements: dict[str, dict[str, Any]] = {
        "gbif:4906953317:0": {
            "new_id": "gbif:6163101595:0",
            "kind": "geofonia",
            "category": "hidrologia",
            "habitat": "Humedal / Ribera",
            "title": "Estero en Cerro El Roble · Rana chilena (Tiltil, RMS)",
            "subtitle": "Hidrología y anfibios · Santuario RMS",
            "loc": "Santuario de la Naturaleza Sector del Cerro El Roble · Tiltil",
            "desc": "Vocalización de rana chilena en curso de agua cordillerano (stream iNaturalist directo).",
        },
        "gbif:5995349337:0": {
            "new_id": "gbif:6907847743:0",
            "kind": "geofonia",
            "category": "humedal",
            "habitat": "Humedal y Ribera",
            "title": "Laguna de Batuco · Trabajador en totoral (Lampa, RMS)",
            "subtitle": "Hidrología y humedales · Santuario RMS",
            "loc": "Santuario de la Naturaleza Laguna de Batuco · Lampa",
            "desc": "Paisaje acústico palustre en totoral de Laguna de Batuco (stream iNaturalist directo).",
        },
        "gbif:4939276355:0": {
            "new_id": "gbif:5935460653:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "habitat": "Bosque y Matorral Esclerófilo",
            "title": "Cerro San Cristóbal · Rara (Recoleta, RMS)",
            "subtitle": "Nativa · Cerro isla urbano-esclerófilo",
            "loc": "Cerro San Cristóbal · Recoleta",
            "desc": "Registro directo en cerro isla metropolitano con transmisión fluida desde iNaturalist.",
        },
        "gbif:6546507421:0": {
            "new_id": "inat:357522300:0",
            "kind": "biofonia",
            "category": "cordillera",
            "habitat": "Bosque y Matorral Esclerófilo",
            "title": "Parque Nacional Río Clarillo · Pitío (Pirque, RMS)",
            "subtitle": "Nativa · Área protegida cordillerana RMS",
            "loc": "Parque Nacional Río Clarillo · Pirque",
            "desc": "Vocalización de Colaptes pitius en quebrada esclerófila andina (Río Clarillo).",
        },
        "gbif:4103732604:0": {
            "new_id": "gbif:6518667804:0",
            "subtitle": "Endémica · Maipú (iNaturalist)",
        },
        "gbif:4062433760:0": {
            "new_id": "gbif:6869937792:0",
            "subtitle": "Nativa · Providencia (urbano RMS)",
            "loc": "Providencia, Región Metropolitana",
        },
        "gbif:4605967611:0": {
            "new_id": "gbif:6133089262:0",
            "subtitle": "Nativa · Paine (MP3 iNaturalist)",
        },
        "gbif:4062432763:0": {
            "new_id": "gbif:4512034372:0",
            "subtitle": "Endémica · Recoleta (MP3 iNaturalist)",
        },
        "gbif:6548057493:0": {
            "new_id": "gbif:5837926815:0",
            "subtitle": "Biofonía · Paine (MP3 iNaturalist)",
        },
    }

    for idx_c, card in enumerate(carousel_cards):
        old_id = str(card.get("id", ""))
        repl = carousel_inat_replacements.get(old_id)
        if not repl:
            continue
        new_id = repl["new_id"]
        row = rms_by_id.get(new_id)
        if not row:
            raise KeyError(f"Replacement RMS UID {new_id} not found in CSV")
        sp_c = str(row.get("sp_canon") or card.get("sp") or "")
        t_info = taxa_by_name.get(sp_c, {})
        photo = t_info.get("ref_photo_url") or card.get("photo_url")
        if isinstance(photo, str) and photo.startswith("http://"):
            photo = "https://" + photo[len("http://"):]
        eco = row.get("eco_piso")
        eco_str = str(eco) if pd.notna(eco) and str(eco).strip() else card.get("eco_piso") or card.get("habitat")
        com = row.get("COMUNA")
        com_str = str(com) if pd.notna(com) and str(com).strip() else card.get("com")
        loc_raw = row.get("locality_raw")
        loc_default = (
            str(loc_raw) if pd.notna(loc_raw) and str(loc_raw).strip()
            else (f"{row.get('sinap_nombre')} · {com_str}" if pd.notna(row.get("sinap_nombre")) else str(com_str or ""))
        )
        updated = dict(card)
        updated.update({
            "id": new_id,
            "kind": repl.get("kind", card.get("kind")),
            "category": repl.get("category", card.get("category")),
            "habitat": repl.get("habitat", eco_str),
            "title": repl.get("title", card.get("title")),
            "subtitle": repl.get("subtitle", card.get("subtitle")),
            "sp": sp_c,
            "com": com_str,
            "loc": repl.get("loc", loc_default),
            "eco_piso": eco_str,
            "lat": round(float(row["lat"]), 4),
            "lon": round(float(row["lon"]), 4),
            "es_rms": bool(row.get("es_rms", True)),
            "ext": str(row.get("audio_ext") or "m4a"),
            "photo_url": photo,
            "photo_is_ref": bool(photo),
            "page": str(row.get("source_page_url") or ""),
            "desc": repl.get("desc", card.get("desc")),
            "url": str(row["audio_url"]),
        })
        carousel_cards[idx_c] = updated

    media_path = DATA_DIR / "rms_media_enrichment.json"
    media_data: dict[str, Any] = json.loads(media_path.read_text(encoding="utf-8")) if media_path.exists() else {}
    inat_media: dict[str, Any] = media_data.get("inat_media", {})
    wiki_places: dict[str, Any] = media_data.get("wiki_places", {})

    # Fill verified photographs for any existing carousel cards missing photo_url
    torres_wiki_thumb = "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/ce/Torres_del_Paine_y_cuernos_del_Paine%2C_montaje.jpg/330px-Torres_del_Paine_y_cuernos_del_Paine%2C_montaje.jpg?utm_source=es.wikipedia.org&utm_campaign=api&utm_content=thumbnail"
    for card in carousel_cards:
        if card.get("photo_url"):
            continue
        cuid = str(card.get("id", ""))
        sp_c = str(card.get("sp") or "")
        ph = torres_wiki_thumb if cuid == "inat:333523416:0" else taxa_by_name.get(sp_c, {}).get("ref_photo_url")
        if isinstance(ph, str) and ph.startswith("http://"):
            ph = "https://" + ph[7:]
        if ph:
            card["photo_url"] = ph
            card["photo_is_ref"] = True

    # Add curated illustrated RMS cases across insects, bats, raptors, wetlands, and SINAP sanctuaries
    curated_additions: list[dict[str, Any]] = [
        {
            "id": "gbif:3499638306:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Cigarra chilena (Peñalolén, RMS)",
            "subtitle": "Insecto · Banda alta (>7,5 kHz) · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Estridulación sostenida de cigarra nativa en precordillera de Peñalolén; domina la banda de alta frecuencia (>7,5 kHz).",
        },
        {
            "id": "inat:201968982:0",
            "kind": "biofonia",
            "category": "cordillera",
            "title": "Murciélago de cola libre · Cascada de las Ánimas",
            "subtitle": "Quiróptero nativo · Santuario RMS · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Registro en Santuario de la Naturaleza Predio Cascada de las Ánimas (San José de Maipo).",
        },
        {
            "id": "gbif:6519017516:0",
            "kind": "biofonia",
            "category": "cordillera",
            "title": "Murciélago oreja de ratón del sur (Cajón del Maipo)",
            "subtitle": "Quiróptero nativo · San José de Maipo · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Llamado social audible (~2,5–3,6 kHz) de Myotis chiloensis en ambiente cordillerano de San José de Maipo.",
        },
        {
            "id": "gbif:6499757569:0",
            "kind": "biofonia",
            "category": "cordillera",
            "title": "Chuncho en Santuario Yerba Loca",
            "subtitle": "Rapaz nocturna nativa · Lo Barnechea · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Vocalización territorial de Glaucidium nana en quebrada andina de Santuario Yerba Loca.",
        },
        {
            "id": "gbif:6234245828:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Concón en bosque esclerófilo (Pirque, RMS)",
            "subtitle": "Rapaz nocturna especialista · Frecuencias graves",
            "photo_src": "REF",
            "desc": "Vocalización grave de Strix rufipes en sector de Pirque, asociada a quebradas densas y bosque nativo.",
        },
        {
            "id": "inat:373284272:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Tucúquere en borde de valle (Maipú, RMS)",
            "subtitle": "Rapaz nocturna · Canto grave (<1,5 kHz)",
            "photo_src": "REF",
            "desc": "Ulular grave de Bubo magellanicus registrado en la cuenca occidental de la RMS.",
        },
        {
            "id": "inat:358405665:0",
            "kind": "biofonia",
            "category": "cordillera",
            "title": "Loro tricahue (San José de Maipo, RMS)",
            "subtitle": "Psitácido nativo cordillerano · Vocalización social",
            "photo_src": "REF",
            "desc": "Registro cordillerano de Cyanoliseus patagonus bloxami en el valle alto del Maipo.",
        },
        {
            "id": "gbif:3355327667:0",
            "kind": "biofonia",
            "category": "hidrologia",
            "title": "Quebrada de La Plata · Rana chilena (Maipú, RMS)",
            "subtitle": "Monumento Natural SINAP · Anfibio endémico",
            "photo_src": "WIKI",
            "desc": "Canto de Calyptocephalella gayi en curso hídrico del Monumento Natural Quebrada de La Plata.",
        },
        {
            "id": "gbif:3079481063:0",
            "kind": "biofonia",
            "category": "cordillera",
            "title": "Cometocino de Gay · Santuario Yerba Loca",
            "subtitle": "Nativa cordillerana · Lo Barnechea (SINAP)",
            "photo_src": "WIKI",
            "desc": "Paseriforme andino en el Santuario de la Naturaleza Yerba Loca, con vista de hábitat protegido.",
        },
        {
            "id": "gbif:3302396144:0",
            "kind": "biofonia",
            "category": "humedal",
            "title": "Pidén en vega y totoral (Pudahuel, RMS)",
            "subtitle": "Ave palustre nativa · MP3 · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Llamado resonante de Pardirallus sanguinolentus en humedal periurbano de Pudahuel.",
        },
        {
            "id": "gbif:6273468463:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Picaflor chico (Padre Hurtado, RMS)",
            "subtitle": "Polinizador nativo · Alta frecuencia · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Vocalización aguda y zumbido alar de Sephanoides sephaniodes en matriz esclerófila.",
        },
        {
            "id": "gbif:6399749424:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Cachudito en espinal (Padre Hurtado, RMS)",
            "subtitle": "Tiránido nativo · Trinos en espinal · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Vocalizaciones de Anairetes parulus en matorral espinoso de la cuenca suroeste.",
        },
        {
            "id": "inat:192974077:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Tapaculo en bosque costero (Alhué, RMS)",
            "subtitle": "Endémica de Chile · Sotobosque esclerófilo",
            "photo_src": "REF",
            "desc": "Canto territorial de Scelorchilus albicollis en ladera de bosque esclerófilo costero de Alhué.",
        },
        {
            "id": "inat:185885522:0",
            "kind": "biofonia",
            "category": "urbano",
            "title": "Cernícalo en piedemonte (Huechuraba, RMS)",
            "subtitle": "Rapaz diurna nativa · Foto de terreno",
            "photo_src": "OBS",
            "desc": "Vocalización de Falco sparverius en ladera de cerro isla y borde urbano norte de Santiago.",
        },
        {
            "id": "gbif:6906735943:0",
            "kind": "biofonia",
            "category": "humedal",
            "title": "Garza cuca en humedal de Lampa (RMS)",
            "subtitle": "Ardeida nativa · Cuerpo de agua Lampa",
            "photo_src": "REF",
            "desc": "Vocalización grave de Ardea cocoi en humedal de la zona norte de la Región Metropolitana.",
        },
        # --- Estaciones emblemáticas por Macrozonas Nacionales (Etapa 2) ---
        {
            "id": "gbif:4507690272:0",
            "kind": "biofonia",
            "category": "norte",
            "title": "Parque Nacional Lauca · Zorro culpeo (Putre, Arica y Parinacota)",
            "subtitle": "Norte Grande · Altiplano SINAP · Mamífero nativo",
            "photo_src": "OBS",
            "desc": "Vocalización de Lycalopex culpaeus en estepa altoandina del Parque Nacional Lauca.",
        },
        {
            "id": "inat:321386244:0",
            "kind": "biofonia",
            "category": "norte",
            "title": "Pampa del Tamarugal · Comesebo de los tamarugales (Tarapacá)",
            "subtitle": "Norte Grande · Reserva Nacional SINAP · Especialista del desierto",
            "photo_src": "OBS",
            "desc": "Registro de Conirostrum tamarugense en bosque relicto de tamarugos de la Reserva Nacional Pampa del Tamarugal.",
        },
        {
            "id": "gbif:4525087960:0",
            "kind": "biofonia",
            "category": "norte",
            "title": "Pampa desértica · Murciélago de Atacama (María Elena, Antofagasta)",
            "subtitle": "Norte Grande · Quiróptero nativo árido",
            "photo_src": "OBS",
            "desc": "Registro de Myotis atacamensis en ambiente hiperárido del norte de Chile.",
        },
        {
            "id": "gbif:6273612696:0",
            "kind": "biofonia",
            "category": "norte",
            "title": "Matorral semiárido · Cururo (Ovalle, Coquimbo)",
            "subtitle": "Norte Chico · Roedor fosorial endémico de Chile",
            "photo_src": "OBS",
            "desc": "Vocalización de alarma de colonia de Spalacopus cyanus en suelo semiárido de la Región de Coquimbo.",
        },
        {
            "id": "gbif:6869295049:0",
            "kind": "biofonia",
            "category": "norte",
            "title": "Quebrada semiárida · Sapo de Atacama (Ovalle, Coquimbo)",
            "subtitle": "Norte Chico · Anfibio endémico de Chile",
            "photo_src": "OBS",
            "desc": "Coro reproductivo nocturno de Rhinella atacamensis asociado a afloramiento hídrico semiárido.",
        },
        {
            "id": "gbif:6320978052:0",
            "kind": "biofonia",
            "category": "norte",
            "title": "Barranca semiárida · Loro tricahue (Coquimbo)",
            "subtitle": "Norte Chico · Psitácido nativo",
            "photo_src": "OBS",
            "desc": "Llamados de bandada de Cyanoliseus patagonus en la Región de Coquimbo.",
        },
        {
            "id": "gbif:6886133437:0",
            "kind": "biofonia",
            "category": "esclerofilo",
            "title": "Costa central · Hued-hued castaño (Navidad, O'Higgins)",
            "subtitle": "Zona Central · Rinocríptido endémico de Chile",
            "photo_src": "OBS",
            "desc": "Vocalización territorial de Pteroptochos castaneus en quebrada costera de la Región de O'Higgins.",
        },
        {
            "id": "inat:413780334:0",
            "kind": "biofonia",
            "category": "bosque_sur",
            "title": "Bosque costero · Chucao (Coronel, Biobío)",
            "subtitle": "Zona Sur · Sotobosque templado nativo",
            "photo_src": "OBS",
            "desc": "Vocalización característica de Scelorchilus rubecula en sotobosque denso de la Región del Biobío.",
        },
        {
            "id": "gbif:5140077913:0",
            "kind": "biofonia",
            "category": "bosque_sur",
            "title": "Bosque valdiviano · Huet-huet (Panguipulli, Los Ríos)",
            "subtitle": "Zona Sur · Ave indicadora de bosque maduro",
            "photo_src": "OBS",
            "desc": "Canto grave resonante de Pteroptochos tarnii en la banda de bajas frecuencias del bosque templado.",
        },
        {
            "id": "gbif:5932212425:0",
            "kind": "biofonia",
            "category": "bosque_sur",
            "title": "Sotobosque chilote · Churrín de la Mocha (Chonchi, Los Lagos)",
            "subtitle": "Zona Sur · Endémica de bosques templados",
            "photo_src": "OBS",
            "desc": "Serie rítmica de Eugralla paradoxa en quilantales húmedos de Chiloé.",
        },
        {
            "id": "gbif:5932386902:0",
            "kind": "biofonia",
            "category": "bosque_sur",
            "title": "Parque Nacional Chiloé · Colilarga (Los Lagos)",
            "subtitle": "Zona Sur · SINAP bosque siempreverde",
            "photo_src": "OBS",
            "desc": "Vocalización de Sylviorthorhynchus desmursii en el interior del Parque Nacional Chiloé.",
        },
        {
            "id": "inat:146423700:0",
            "kind": "biofonia",
            "category": "bosque_sur",
            "title": "Reserva Llanquihue · Rana esmeralda (Puerto Montt, Los Lagos)",
            "subtitle": "Zona Sur · Anfibio endémico de bosque lluvioso",
            "photo_src": "OBS",
            "desc": "Llamado aflautado nocturno de Hylorina sylvatica en humedal boscoso de la Reserva Nacional Llanquihue.",
        },
        {
            "id": "gbif:4528059902:0",
            "kind": "biofonia",
            "category": "bosque_sur",
            "title": "PN Alerce Andino · Ranita moteada (Los Lagos)",
            "subtitle": "Zona Sur · SINAP anfibio de bosque templado",
            "photo_src": "OBS",
            "desc": "Canto territorial de Batrachyla leptopus en sotobosque húmedo del Parque Nacional Alerce Andino.",
        },
        {
            "id": "gbif:6178305440:0",
            "kind": "biofonia",
            "category": "austral",
            "title": "Parque Nacional Patagonia · Carpintero negro (Aysén)",
            "subtitle": "Zona Austral · SINAP bosque de Nothofagus",
            "photo_src": "OBS",
            "desc": "Tamborileo y llamado nasal de Campephilus magellanicus en Chile Chico, Parque Nacional Patagonia.",
        },
        {
            "id": "inat:230018164:0",
            "kind": "biofonia",
            "category": "austral",
            "title": "PN Torres del Paine · Zorro chilla (Magallanes)",
            "subtitle": "Zona Austral · Estepa y matorral patagónico SINAP",
            "photo_src": "OBS",
            "desc": "Registro acústico de Lycalopex griseus en estepa subantártica del Parque Nacional Torres del Paine.",
        },
    ]

    # Pre-fetch observation photos for curated cards missing in inat_media cache
    missing_media_ids = []
    for spec_item in curated_additions:
        row_c = rms_by_id.get(spec_item["id"])
        if row_c and pd.notna(row_c.get("inat_obs_id")):
            oid_s = str(int(float(row_c["inat_obs_id"])))
            if oid_s not in inat_media:
                missing_media_ids.append(oid_s)
    if missing_media_ids:
        try:
            u_obs = f"https://api.inaturalist.org/v1/observations?id={','.join(missing_media_ids)}&per_page=50"
            req_obs = urllib.request.Request(u_obs, headers=HEADERS)
            with urllib.request.urlopen(req_obs, timeout=20, context=CTX) as resp:
                obs_res = json.loads(resp.read().decode("utf-8"))
            for obs in obs_res.get("results", []):
                oid_s = str(obs.get("id"))
                photos = obs.get("photos") or []
                ph_u = photos[0]["url"].replace("square.", "medium.") if photos and photos[0].get("url") else None
                inat_media[oid_s] = {
                    "photo_url": ph_u,
                    "photo_attr": photos[0].get("attribution") if photos else None,
                    "place_guess": obs.get("place_guess"),
                    "obs_desc": (obs.get("description") or "").strip() or None,
                }
            media_data["inat_media"] = inat_media
            media_path.write_text(json.dumps(media_data, ensure_ascii=False), encoding="utf-8")
            print(f"Actualizado inat_media con {len(missing_media_ids)} fichas curadas nacionales.", flush=True)
        except Exception as exc:
            print(f"[WARN] No se pudieron consultar fotos iNat curadas: {exc}", flush=True)

    existing_card_ids = {str(c.get("id", "")) for c in carousel_cards}
    for spec_item in curated_additions:
        uid = spec_item["id"]
        if uid in existing_card_ids:
            continue
        row = rms_by_id.get(uid)
        if not row:
            raise KeyError(f"Curated RMS UID {uid} not found in CSV")
        sp_c = str(row.get("sp_canon") or "")
        obs_id = str(int(row["inat_obs_id"])) if pd.notna(row.get("inat_obs_id")) else ""
        m_info = inat_media.get(obs_id, {})
        t_info = taxa_by_name.get(sp_c, {}) or taxa_by_name.get(str(row.get("species") or ""), {})
        sinap_nm = str(row.get("sinap_nombre")) if pd.notna(row.get("sinap_nombre")) else ""
        wiki_img = wiki_places.get(sinap_nm, {}).get("thumb") if sinap_nm else None
        obs_img = m_info.get("photo_url")
        ref_img = t_info.get("ref_photo_url")
        mode = spec_item.get("photo_src", "OBS")
        if mode == "WIKI":
            ph = wiki_img or obs_img or ref_img
        elif mode == "REF":
            ph = ref_img or obs_img
        else:
            ph = obs_img or ref_img
        if isinstance(ph, str) and ph.startswith("http://"):
            ph = "https://" + ph[7:]
        eco = row.get("eco_piso")
        eco_str = str(eco) if pd.notna(eco) and str(eco).strip() else "Matriz urbana / sin piso remanente"
        com = row.get("COMUNA")
        com_str = str(com) if pd.notna(com) and str(com).strip() else "Chile"
        loc_raw = row.get("locality_raw")
        loc_str = (
            m_info.get("place_guess")
            or (str(loc_raw) if pd.notna(loc_raw) and str(loc_raw).strip() else None)
            or (f"{sinap_nm} · {com_str}" if sinap_nm else com_str)
        )
        reg_val = str(row.get("REGION")) if pd.notna(row.get("REGION")) else None
        mz_val = MACROZONA_BY_REGION.get(reg_val or "", "Nacional")
        carousel_cards.append({
            "id": uid,
            "kind": spec_item["kind"],
            "category": spec_item["category"],
            "macrozona": mz_val,
            "region": reg_val,
            "habitat": sinap_nm if sinap_nm else eco_str,
            "title": spec_item["title"],
            "subtitle": spec_item["subtitle"],
            "sp": sp_c,
            "com": com_str,
            "loc": loc_str,
            "eco_piso": eco_str,
            "lat": round(float(row["lat"]), 4),
            "lon": round(float(row["lon"]), 4),
            "es_rms": bool(row.get("es_rms", False)),
            "ext": str(row.get("audio_ext") or "m4a"),
            "photo_url": ph,
            "photo_is_ref": not bool(obs_img and ph == obs_img),
            "page": str(row.get("source_page_url") or ""),
            "desc": spec_item.get("desc"),
            "url": str(row["audio_url"]),
            "dur": None,
            "peak_hz": None,
            "centroid_hz": None,
            "bands": {"geofonia": 0.0, "graves": 0.0, "paseriformes": 0.0, "alta": 0.0},
        })
        existing_card_ids.add(uid)

    # Stamp macrozona on all cards (existing and newly curated)
    for card in carousel_cards:
        if str(card.get("id", "")) == "INAT-GEO-419866451":
            card["region"] = "Valparaíso"
            card["macrozona"] = "Zona Central"
        elif not card.get("macrozona") or card.get("macrozona") == "Chile":
            r_row = rms_by_id.get(str(card.get("id", "")), {})
            r_reg = str(r_row.get("REGION")) if pd.notna(r_row.get("REGION")) else card.get("region")
            if r_reg:
                card["region"] = r_reg
            card["macrozona"] = MACROZONA_BY_REGION.get(r_reg or "", "Zona Central" if card.get("es_rms") else "Chile")

    # Collect one best candidate recording per unique sp_canon ACROSS ALL CHILE not yet in profiles_by_species
    missing_species = [
        sp for sp in sorted(df_cl["sp_canon"].unique())
        if sp not in profiles_by_species and sp not in ("Animalia", "Sin determinar")
    ]
    tasks: list[tuple[str, str, str, str | None]] = []
    queued_uids: set[str] = set()
    for sp in missing_species:
        sub = df_cl[df_cl["sp_canon"] == sp].copy()
        sub["score"] = (
            sub["audio_url"].fillna("").str.contains("static.inaturalist.org").astype(int) * 10
            + (sub["audio_ext"] == "wav").astype(int) * 4
            + sub["en_sinap"].fillna(0).astype(int) * 2
        )
        best = sub.sort_values("score", ascending=False).iloc[0]
        uid = str(best["event_uid"])
        url = str(best["audio_url"]) if pd.notna(best["audio_url"]) else ""
        ext = str(best["audio_ext"]) if pd.notna(best["audio_ext"]) else "mp3"
        if url and uid not in queued_uids:
            tasks.append((uid, url, ext, sp))
            queued_uids.add(uid)

    # Ensure every carousel card has a computed spectrogram in profiles_by_id
    for card in carousel_cards:
        cuid = str(card.get("id", ""))
        curl = str(card.get("url", ""))
        cext = str(card.get("ext") or "mp3")
        if cuid and curl and cuid not in profiles_by_id and cuid not in queued_uids:
            tasks.append((cuid, curl, cext, None))
            queued_uids.add(cuid)

    # Also ensure every RMS geophony subtype / family fallback has at least 2 real computed clips
    geo_by_subtype: dict[str, str] = {}
    for g in geo["records"]:
        sub = g.get("subtype")
        uid = str(g["id"])
        if uid in profiles_by_id and sub and sub not in geo_by_subtype:
            geo_by_subtype[sub] = uid
    for g in geo["records"]:
        sub = g.get("subtype")
        uid = str(g["id"])
        if sub and sub not in geo_by_subtype and g.get("audio_url"):
            tasks.append((uid, g["audio_url"], g.get("audio_ext") or "mp3", f"__GEO__:{sub}"))

    print(f"Espectrogramas previos={len(profiles_by_id)} | Nuevas especies/geofonías a procesar={len(tasks)}...", flush=True)

    done_ok = 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(process_one, t) for t in tasks]
        for idx, fut in enumerate(as_completed(futures), 1):
            uid, sp_name, prof = fut.result()
            if prof is not None:
                profiles_by_id[uid] = prof
                if sp_name and sp_name.startswith("__GEO__:"):
                    sub = sp_name.split("__GEO__:", 1)[1]
                    geo_by_subtype.setdefault(sub, uid)
                elif sp_name:
                    profiles_by_species[sp_name] = uid
                done_ok += 1
            if idx % 25 == 0 or idx == len(tasks):
                print(f"  {idx}/{len(tasks)} procesados ({done_ok} nuevos espectrogramas STFT)...", flush=True)

    # Also compute subtype fallback for any subtype mapped in profiles_by_id via carousel
    for g in geo["records"]:
        sub = g.get("subtype")
        uid = str(g["id"])
        if uid in profiles_by_id and sub and sub not in geo_by_subtype:
            geo_by_subtype[sub] = uid

    # Propagate academic description updates to curated and normalized cards
    curated_by_id = {c["id"]: c for c in curated_additions}
    for card in carousel_cards:
        cid = str(card.get("id", ""))
        if cid == "gbif:5932668372:0":
            card["desc"] = "Registro urbano con viento dominante en Puente Alto, contrastado sobre vocalizaciones de paseriforme."
        elif cid in curated_by_id:
            card["title"] = curated_by_id[cid]["title"]
            card["subtitle"] = curated_by_id[cid]["subtitle"]
            card["desc"] = curated_by_id[cid].get("desc")

    # Sync carousel spectral metrics from profiles_by_id and verify 100% direct iNaturalist streams
    for card in carousel_cards:
        cuid = str(card.get("id", ""))
        prof = profiles_by_id.get(cuid)
        if prof:
            card["dur"] = prof.get("dur")
            card["peak_hz"] = prof.get("peak_hz")
            card["centroid_hz"] = prof.get("centroid_hz")
            card["bands"] = prof.get("bands")
        if "static.inaturalist.org" not in str(card.get("url", "")):
            raise RuntimeError(f"Carousel card {cuid} uses non-iNaturalist URL: {card.get('url')}")

    # Fallback global por defecto para "Sin determinar" o especies excepcionales
    default_bio_id = next(iter(profiles_by_species.values()), next(iter(profiles_by_id.keys()), None))

    out_payload = {
        "generated_at": pd.Timestamp.now().isoformat(),
        "total_profiles": len(profiles_by_id),
        "total_carousel": len(carousel_cards),
        "profiles_by_id": profiles_by_id,
        "profiles_by_species": profiles_by_species,
        "profiles_by_geophony_subtype": geo_by_subtype,
        "default_bio_id": default_bio_id,
        "carousel": carousel_cards,
    }
    out_path.write_text(json.dumps(out_payload, ensure_ascii=False), encoding="utf-8")
    print(
        f"\n-> Guardado {out_path.name}: {len(profiles_by_id)} espectrogramas | "
        f"{len(profiles_by_species)} especies nacionales | {len(geo_by_subtype)} subtipos geofónicos ({out_path.stat().st_size} bytes).",
        flush=True,
    )


if __name__ == "__main__":
    main()
