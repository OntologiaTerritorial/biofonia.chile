# -*- coding: utf-8 -*-
"""Construye un Proyecto ArcGIS Pro (.aprx + .gdb) para Biofonia Chile & RMS.

Debe ejecutarse con el Python oficial de ArcGIS Pro (arcgispro-py3\\python.exe).
Importa las capas enriquecidas desde Biofonia/data/biofonia_sbap_chile.gpkg,
convierte fechas para habilitar Time Slider, crea una File Geodatabase nativa,
arma mapas para el Piloto RMS y Nacional Chile, y aplica simbologia base.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys

import arcpy

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

arcpy.env.overwriteOutput = True

BIOFONIA_DATA = Path(__file__).resolve().parent.parent / "data"
GPKG_PATH = BIOFONIA_DATA / "biofonia_sbap_chile.gpkg"

PROJ_DIR = Path(os.environ.get("BIOFONIA_ARCGIS_DIR", str(Path.cwd() / "Biofonia_RMS_ArcGIS")))
APRX_PATH = PROJ_DIR / "Biofonia_SBAP_RMS.aprx"
GDB_NAME = "Biofonia_SBAP_RMS.gdb"
GDB_PATH = PROJ_DIR / GDB_NAME
BLANK_APRX = Path(
    r"C:\Users\john.treimun.r\AppData\Local\Programs\ArcGIS\Pro\Resources\ArcToolBox\Services\routingservices\data\Blank.aprx"
)

UTM19S = arcpy.SpatialReference(32719)  # WGS 1984 UTM Zone 19S (ideal RMS)


def resolve_gpkg_fc(gpkg: Path) -> dict[str, str]:
    """Lista las clases de entidades dentro del GeoPackage normalizando prefijos."""
    arcpy.env.workspace = str(gpkg)
    fcs = arcpy.ListFeatureClasses() or []
    mapping: dict[str, str] = {}
    for fc in fcs:
        clean = fc.split(".")[-1]
        mapping[clean] = str(gpkg / fc)
    return mapping


def import_fc(src_fc: str, out_name: str, project_utm19s: bool = False) -> str | None:
    """Importa un Feature Class a la File Geodatabase destino."""
    dst = str(GDB_PATH / out_name)
    try:
        if project_utm19s:
            tmp = str(GDB_PATH / f"_tmp_{out_name}")
            arcpy.conversion.ExportFeatures(src_fc, tmp)
            arcpy.management.Project(tmp, dst, UTM19S)
            arcpy.management.Delete(tmp)
        else:
            arcpy.conversion.ExportFeatures(src_fc, dst)
        cnt = int(arcpy.management.GetCount(dst)[0])
        print(f"  [GDB] {out_name}: {cnt} registros")
        return dst
    except Exception as exc:
        print(f"  [GDB-WARN] {out_name} fallo ExportFeatures ({exc}); intentando CopyFeatures...")
        try:
            if project_utm19s:
                tmp = str(GDB_PATH / f"_tmp_{out_name}")
                arcpy.management.CopyFeatures(src_fc, tmp)
                arcpy.management.Project(tmp, dst, UTM19S)
                arcpy.management.Delete(tmp)
            else:
                arcpy.management.CopyFeatures(src_fc, dst)
            cnt = int(arcpy.management.GetCount(dst)[0])
            print(f"  [GDB] {out_name} (CopyFeatures): {cnt} registros")
            return dst
        except Exception as exc2:
            print(f"  [GDB-SKIP] No se pudo importar {out_name}: {exc2}")
            return None


def add_time_field(fc_path: str) -> None:
    """Crea un campo DATE 'fecha_dt' desde 'fecha_iso' para Time Slider."""
    fields = {f.name for f in arcpy.ListFields(fc_path)}
    if "fecha_iso" not in fields:
        return
    if "fecha_dt" not in fields:
        arcpy.management.ConvertTimeField(
            in_table=fc_path,
            input_time_field="fecha_iso",
            input_time_format="yyyy-MM-dd HH:mm:ss",
            output_time_field="fecha_dt",
            output_time_type="DATE",
        )


def style_layer_safe(lyr: arcpy.mp.Layer, mode: str, field: str | None = None, transparency: int = 0) -> None:
    """Aplica simbologia y transparencia basica de forma segura."""
    try:
        if transparency > 0 and lyr.supports("TRANSPARENCY"):
            lyr.transparency = transparency
        if not lyr.supports("SYMBOLOGY"):
            return
        sym = lyr.symbology
        if mode == "unique" and field:
            sym.updateRenderer("UniqueValueRenderer")
            sym.renderer.fields = [field]
            lyr.symbology = sym
        elif mode == "hollow_outline":
            sym.updateRenderer("SimpleRenderer")
            s = sym.renderer.symbol
            s.color = {"RGB": [0, 0, 0, 0]}
            s.outlineColor = {"RGB": [70, 70, 70, 255]}
            s.outlineWidth = 1.0
            lyr.symbology = sym
    except Exception as exc:
        print(f"  [SYM-WARN] {lyr.name}: {exc}")


def main() -> None:
    if not GPKG_PATH.exists():
        raise FileNotFoundError(f"Falta {GPKG_PATH}; ejecute primero 02_enrich_sbap.py")
    if not BLANK_APRX.exists():
        raise FileNotFoundError(f"No se encontro plantilla Blank.aprx en {BLANK_APRX}")

    PROJ_DIR.mkdir(parents=True, exist_ok=True)
    if GDB_PATH.exists():
        arcpy.management.Delete(str(GDB_PATH))
    arcpy.management.CreateFileGDB(str(PROJ_DIR), GDB_NAME)
    print(f"[GDB] Creada: {GDB_PATH}")

    fc_map = resolve_gpkg_fc(GPKG_PATH)
    print(f"[GPKG] Capas detectadas: {sorted(fc_map.keys())}")

    # 1. Importar capas RMS en UTM 19S (EPSG:32719) para analisis metrico
    rms_specs = [
        ("eventos_sonoros_rms", "Eventos_Sonoros_RMS"),
        ("rms_cerros_isla", "Cerros_Isla_RMS"),
        ("sinap_rms", "SINAP_RMS"),
        ("ecosistemas_terrestres_rms", "Ecosistemas_Terrestres_RMS"),
        ("comunas_rms", "Comunas_RMS"),
        ("rms_limite", "RMS_Limite"),
    ]
    imported: dict[str, str] = {}
    for gpkg_key, gdb_name in rms_specs:
        if gpkg_key in fc_map:
            res = import_fc(fc_map[gpkg_key], gdb_name, project_utm19s=True)
            if res:
                imported[gdb_name] = res
                if gdb_name == "Eventos_Sonoros_RMS":
                    add_time_field(res)

    # 2. Importar capas nacionales en EPSG:4326
    cl_specs = [
        ("eventos_sonoros_chile", "Eventos_Sonoros_Chile"),
        ("sinap_chile", "SINAP_Chile"),
        ("sitios_ramsar_chile", "Sitios_Ramsar_Chile"),
        ("reservas_biosfera_chile", "Reservas_Biosfera_Chile"),
        ("bienes_nacionales_chile", "Bienes_Nacionales_Chile"),
        ("planes_recoge_chile", "Planes_RECOGE_Chile"),
        ("ecosistemas_terrestres_chile", "Ecosistemas_Terrestres_Chile"),
        ("comunas_chile", "Comunas_Chile"),
    ]
    for gpkg_key, gdb_name in cl_specs:
        if gpkg_key in fc_map:
            res = import_fc(fc_map[gpkg_key], gdb_name, project_utm19s=False)
            if res:
                imported[gdb_name] = res
                if gdb_name == "Eventos_Sonoros_Chile":
                    add_time_field(res)

    # 3. Importar tablas maestras (SBAP IDEspecie + COL + Brechas SINAP)
    for csv_name, tbl_name in [
        ("especies_sbap_col_gbif.csv", "Especies_SBAP_COL_GBIF"),
        ("sinap_brechas_bioacusticas.csv", "SINAP_Brechas_Bioacusticas"),
    ]:
        csv_path = BIOFONIA_DATA / csv_name
        if csv_path.exists():
            dst_tbl = str(GDB_PATH / tbl_name)
            arcpy.conversion.ExportTable(str(csv_path), dst_tbl)
            print(f"  [TBL] {tbl_name}: {int(arcpy.management.GetCount(dst_tbl)[0])} filas")

    # 4. Crear archivo .aprx desde Blank.aprx
    if APRX_PATH.exists():
        APRX_PATH.unlink()
    shutil.copyfile(BLANK_APRX, APRX_PATH)
    aprx = arcpy.mp.ArcGISProject(str(APRX_PATH))
    aprx.defaultGeodatabase = str(GDB_PATH)

    existing_maps = aprx.listMaps()
    if existing_maps:
        map_rms = existing_maps[0]
        map_rms.name = "Piloto_RMS_Biofonia_SBAP"
        for lyr in list(map_rms.listLayers()):
            map_rms.removeLayer(lyr)
    else:
        map_rms = aprx.createMap("Piloto_RMS_Biofonia_SBAP", "MAP")

    # Agregar capas al mapa piloto RMS (de abajo hacia arriba en orden visual)
    rms_order = [
        ("Comunas_RMS", "hollow_outline", None, 0, True),
        ("Ecosistemas_Terrestres_RMS", "unique", "piso", 55, False),
        ("SINAP_RMS", "unique", "Categoría", 40, True),
        ("Cerros_Isla_RMS", "simple", None, 0, True),
        ("Eventos_Sonoros_RMS", "unique", "audio_ext", 0, True),
    ]
    for name, mode, fld, transp, vis in rms_order:
        if name in imported:
            lyr = map_rms.addDataFromPath(imported[name])
            lyr.visible = vis
            style_layer_safe(lyr, mode, fld, transp)

    # Agregar mapa nacional Chile
    map_cl = aprx.createMap("Nacional_Chile_Biofonia_SBAP", "MAP")
    cl_order = [
        ("Comunas_Chile", "hollow_outline", None, 0, False),
        ("Ecosistemas_Terrestres_Chile", "unique", "formacion", 55, False),
        ("Planes_RECOGE_Chile", "unique", "recoge", 45, False),
        ("Reservas_Biosfera_Chile", "hollow_outline", None, 0, False),
        ("Sitios_Ramsar_Chile", "simple", None, 35, True),
        ("Bienes_Nacionales_Chile", "simple", None, 40, False),
        ("SINAP_Chile", "unique", "Categoría", 35, True),
        ("Eventos_Sonoros_Chile", "unique", "audio_ext", 0, True),
    ]
    for name, mode, fld, transp, vis in cl_order:
        if name in imported:
            lyr = map_cl.addDataFromPath(imported[name])
            lyr.visible = vis
            style_layer_safe(lyr, mode, fld, transp)

    aprx.save()

    # 5. Verificacion final de integridad
    aprx_check = arcpy.mp.ArcGISProject(str(APRX_PATH))
    print("\n=== VERIFICACION PROYECTO ARCGIS PRO ===")
    print(f"APRX: {APRX_PATH}")
    print(f"Default GDB: {aprx_check.defaultGeodatabase}")
    for m in aprx_check.listMaps():
        lyrs = m.listLayers()
        broken = [l.name for l in lyrs if l.isBroken]
        print(f"  Mapa '{m.name}': {len(lyrs)} capas | broken={broken}")


if __name__ == "__main__":
    main()
