# -*- coding: utf-8 -*-
"""Orquestador maestro de actualización periódica para el Observatorio Bioacústico Territorial de Chile.

Ejemplos de uso:
  1) Solo reconstruir HTML, README, CITATION.cff, .zenodo.json, Manifiesto y auditorías:
       python scripts/11_update_observatorio.py

  2) Actualizar completamente datos desde GBIF, iNaturalist, SIB-SBAP, taxonomía y STFT
     para una nueva versión (ej. v3.1.0), generar PDF ResearchGate y validar todo:
       python scripts/11_update_observatorio.py --refresh-data --version 3.1.0 --with-dossier

  3) Ejecutar prueba sintética aislada en scratch/ simulando un corte futuro (p. ej. 2027-06-01):
       python scripts/11_update_observatorio.py --simulate-future-test
"""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"
SCRATCH_DIR = ROOT / "scratch"
CONFIG_PATH = ROOT / "config" / "release_config.json"


def run_step(label: str, cmd: list[str]) -> None:
    print(f"\n=== [{label}] {' '.join(cmd)} ===", flush=True)
    res = subprocess.run(cmd, cwd=str(ROOT), check=False)
    if res.returncode != 0:
        raise RuntimeError(f"Fallo etapa '{label}' (exit {res.returncode})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Orquestador de actualizacion periodica de Biofonia Chile")
    parser.add_argument("--refresh-data", action="store_true", help="Ejecuta ingesta completa 01 -> 02 -> 06 -> 09 -> 10 antes de reconstruir")
    parser.add_argument("--cutoff-date", default=None, help="Fecha de corte YYYY-MM-DD para 01_fetch (por defecto hoy si --refresh-data)")
    parser.add_argument("--version", default=None, help="Actualiza config/release_config.json con esta version (ej. 3.1.0)")
    parser.add_argument("--release-date", default=None, help="Actualiza release_date en config/release_config.json (YYYY-MM-DD)")
    parser.add_argument("--version-doi", default=None, help="Actualiza version_doi en config/release_config.json")
    parser.add_argument("--with-dossier", action="store_true", help="Regenera figuras SVG y el PDF vectorial para ResearchGate")
    parser.add_argument("--skip-browser", action="store_true", help="Omite auditorias Playwright (solo auditorias de datos/metadatos)")
    parser.add_argument("--simulate-future-test", action="store_true", help="Ejecuta prueba aislada de invariancia ante corte futuro simulado en scratch/")
    args = parser.parse_args()

    py = sys.executable

    if args.simulate_future_test:
        run_step("SIMULACION FUTURA AISLADA", [py, "-u", str(SCRATCH_DIR / "test_periodic_update_simulation.py")])
        return

    if args.version or args.release_date or args.version_doi:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        if args.version:
            cfg["version"] = args.version
        if args.release_date:
            cfg["release_date"] = args.release_date
        elif args.refresh_data or args.version:
            cfg["release_date"] = datetime.now().strftime("%Y-%m-%d")
        if args.version_doi:
            cfg["version_doi"] = args.version_doi
        CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[CFG] release_config.json actualizado: version={cfg['version']} release_date={cfg['release_date']}")

    if args.refresh_data:
        cutoff = args.cutoff_date or datetime.now().strftime("%Y-%m-%d")
        run_step("01 ETL GBIF+iNat+COL", [py, "-u", str(SCRIPTS_DIR / "01_fetch_biofonia_catalog.py"), "--refresh", "--cutoff-date", cutoff])
        run_step("02 Enriquecimiento SBAP", [py, "-u", str(SCRIPTS_DIR / "02_enrich_sbap.py")])
        run_step("06 Media RMS + Wiki", [py, "-u", str(SCRIPTS_DIR / "06_enrich_rms_media_and_places.py")])
        run_step("09 Taxa ES + Geofonia CL", [py, "-u", str(SCRIPTS_DIR / "09_enrich_taxa_geophony.py"), "--refresh-geo"])
        run_step("10 Espectrogramas STFT", [py, "-u", str(SCRIPTS_DIR / "10_compute_spectral_profiles.py")])

    run_step("04 Construccion HTML dinamico", [py, "-u", str(SCRIPTS_DIR / "04_build_digital_book.py")])
    run_step("Bundle Reproducibilidad + Docs + Meta", [py, "-u", str(SCRATCH_DIR / "build_reproducibility_bundle.py")])

    if args.with_dossier:
        run_step("RG Assets SVG", [py, "-u", str(SCRATCH_DIR / "gen_biofonia_rg_assets.py")])
        run_step("RG PDF Dossier", [py, "-u", str(SCRATCH_DIR / "build_biofonia_rg_pdf.py")])

    run_step("05 Auditoria Bidireccional", [py, "-u", str(SCRIPTS_DIR / "05_audit_book_bidirectional.py")])
    run_step("07 Auditoria Ortogonal A", [py, "-u", str(SCRIPTS_DIR / "07_audit_orthogonal_data.py")])
    run_step("Ortho 1 Editorial + Datos", [py, "-u", str(SCRATCH_DIR / "final_editorial_ortho1.py")])
    run_step("Validacion DOI / CFF / Zenodo", [py, "-u", str(SCRATCH_DIR / "validate_doi_metadata.py")])
    run_step("Auditoria Estilo AI", [py, "-u", str(SCRATCH_DIR / "audit_ai_style_signals.py")])

    if not args.skip_browser:
        run_step("08 Auditoria Browser B", [py, "-u", str(SCRIPTS_DIR / "08_audit_orthogonal_browser.py")])
        run_step("Auditoria Nacional Etapa 1", [py, "-u", str(SCRATCH_DIR / "audit_etapa1_national.py")])
        run_step("Auditoria Piloto v2", [py, "-u", str(SCRATCH_DIR / "audit_v2_pilot_features.py")])
        run_step("Ortho 2 Visual Browser", [py, "-u", str(SCRATCH_DIR / "final_editorial_ortho2.py")])
        run_step("Verify Home 20 UX", [py, "-u", str(SCRATCH_DIR / "verify_home_20_ux.py")])

    print("\n[OK] ACTUALIZACION Y VERIFICACION INTEGRAL COMPLETADA SIN ERRORES.")


if __name__ == "__main__":
    main()
