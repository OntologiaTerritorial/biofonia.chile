# Manifiesto de Reproducibilidad Técnica · Biofonía Chile (1987–2026)

Este directorio expone los **datos maestros verificados, los resúmenes ETL/SBAP, los `577` espectrogramas STFT precalculados, las fichas taxonómicas (`taxa_es_enrichment.json`) y el pipeline Python completo** necesarios para auditar de manera independiente y ortogonal cada cifra publicada en [`index.html`](../index.html).

## 1. Trazabilidad de fuentes y regla determinista de deduplicación (`9.478` registros)

1. **Extracción GBIF (`country=CL`, `mediaType=Sound`, `hasCoordinate=true`):** `6.486` registros de audio georreferenciados en la descarga de corte (`2026-12-12`).
2. **Extracción directa iNaturalist (`place_id=7182`, `sounds=true`, `geo=true`):** durante la ingesta (`reproducibilidad/scripts/01_fetch_biofonia_catalog.py`), se extrae previamente el identificador numérico de iNaturalist desde `occurrenceID` y `references` en los registros de GBIF y se omite exactamente cualquier observación ya importada (`2.122` duplicados eliminados), conservando **`2.992`** registros exclusivos de iNaturalist.
3. **Suma verificada nacional:** `6.486 + 2.992 = 9.478` eventos en [`biofonia_sbap_chile_eventos.csv`](data/biofonia_sbap_chile_eventos.csv).
4. **Subconjunto piloto Región Metropolitana (`RMS`):** `2.641` eventos (`1.801` GBIF + `840` iNaturalist) en [`biofonia_sbap_rms_eventos.csv`](data/biofonia_sbap_rms_eventos.csv).
5. **Módulo de Geofonía y Paisajes Sonoros (`180` eventos):** integra `157` registros `Animalia / Soundscapes` *ya presentes* dentro del catálogo nacional de `9.478` eventos (`45` en RMS) con `23` grabaciones ambientales curadas directamente desde iNaturalist Chile (`3` en RMS) en [`inat_geofonia_chile.json`](data/inat_geofonia_chile.json).

## 2. Homologación taxonómica e indicadores territoriales (`SBAP × COL`)

* **Catalogue of Life (`COL`):** `97,42%` de cobertura (`544` códigos únicos en Chile) mapeados en [`especies_col_gbif.csv`](data/especies_col_gbif.csv).
* **SIB-SBAP (`IDEspecie` oficial):** `85,16%` de cobertura nacional (`349` especies en [`especies_sbap_col_gbif.csv`](data/especies_sbap_col_gbif.csv)).
* **Cobertura SINAP:** `91` de `246` áreas protegidas oficiales con audio (`37,0%`), auditadas unidad por unidad en [`sinap_brechas_bioacusticas.csv`](data/sinap_brechas_bioacusticas.csv). Las geometrías vectoriales completas (`.gpkg`, ~115 MB combinados) se reconstruyen desde los servicios REST públicos del Geoportal SIB-SBAP ejecutando `02_enrich_sbap.py`.

## 3. Especificación STFT exacta (`spectral_profiles.json`)

Los `577` espectrogramas embebidos en el visor se precalculan en Python (`reproducibilidad/scripts/10_compute_spectral_profiles.py`) con los siguientes parámetros reproducibles:
* **Remuestreo mono:** `f_s = 24.000 Hz` (`f_max = 12.000 Hz` por Nyquist), ventana temporal máxima `20,0 s`.
* **STFT (`scipy.signal.stft`):** ventana de `Hann`, `nperseg = 1024`, `noverlap = 512` (`50 %`), entregando resolución $\Delta f = 23,44\text{ Hz}$ y $\Delta t = 21,33\text{ ms}$.
* **Partición descriptiva visual (`bands`):** Geofonía basal (`50–1.200 Hz`), Anfibios/aves graves (`1.200–2.500 Hz`), Paseriformes (`2.500–7.500 Hz`) y Ortópteros/lluvia fina (`7.500–12.000 Hz`).
* **Diferenciación respecto de índices cuantitativos y FFT en vivo:** las 4 bandas visuales son descriptivas del visor; `NDSI` (`1–2` vs `2–11 kHz`), `BIO` (`2–8 kHz`) y `ADI` (`0–10 kHz`) operan según Kasten et al. (2012), Boelman et al. (2007) y Villanueva-Rivera et al. (2011). La FFT en tiempo real dentro del navegador corre únicamente en la Sección 6.2 sobre archivos locales seleccionados por el usuario.

## 4. Verificación e inventarios SHA-256

| Archivo del paquete reproducible | Tamaño | SHA-256 |
| :--- | ---: | :--- |
| `.zenodo.json` | `4.4 KB` | `7f3dbe7347bb2193e9bcf8cb2c031095a9e95894a8794c3b2cc0c0acff7bd837` |
| `CITATION.cff` | `1.5 KB` | `b79e6014c6f1ede8b261340571dbf1d36bc0e63e6fdf5488769332d49e648ec9` |
| `index.html` | `15,594.0 KB` | `f5c3332ae54fcc9b0bb7af7704c54137191d5be9f3301410ec56678d2cfa2d1f` |
| `LICENSE` | `16.6 KB` | `d557539df68e771cc1eedcc91d13f70fca930e508d11eedcafa4b15db49e3744` |
| `README.md` | `27.6 KB` | `56f4a9c03d296689510b5d061e8c57cdd9561185fa75f29c0d43bf2ba1a417bd` |
| `reproducibilidad/config/release_config.json` | `0.8 KB` | `371a047baff857171275ebcd4b0fe244d5180c0dc7e31289531fbc05128c4324` |
| `reproducibilidad/data/biofonia_sbap_chile_eventos.csv` | `8,299.8 KB` | `24f806b2ff90c1a9e4a26d7e3a2cac8c21a7e49683efc5688f3307107bd3c16b` |
| `reproducibilidad/data/biofonia_sbap_rms_eventos.csv` | `2,280.6 KB` | `db43601ad5c2c4ac011634c3d3d3eea35ae3d08167ef06a3660163e74b160e39` |
| `reproducibilidad/data/especies_col_gbif.csv` | `53.7 KB` | `0bbd20d08e3092091215ee1867cb9f477ed369fa5df550426c16497838531f71` |
| `reproducibilidad/data/especies_sbap_col_gbif.csv` | `65.2 KB` | `7c6127b12eaac333317f7f6f1742935b1127432d725611c34874944e458f7b0a` |
| `reproducibilidad/data/inat_geofonia_chile.json` | `529.6 KB` | `a017122083f244515837da745adad97a1a0a50ab4e434d1a474cec7da1b35c5c` |
| `reproducibilidad/data/resumen_etl.json` | `3.5 KB` | `b4a5992a81c071f503548a132a771250efeb0e48d9a2c8f38881cda3b2e7749f` |
| `reproducibilidad/data/resumen_sbap.json` | `8.0 KB` | `9acbbf0c7cd0f15570b994aa544bdb173f49cf96abcc88d8a945534fadb5b684` |
| `reproducibilidad/data/rms_media_enrichment.json` | `310.1 KB` | `40dbf261f750d78ca3ca486b1370623abe667bb8d5cd41c6033eb2df3370c79a` |
| `reproducibilidad/data/sinap_brechas_bioacusticas.csv` | `28.0 KB` | `de1001fef90d7c61fdc32e5986316dcee8d7f8e511114f4baa6e2445851b5337` |
| `reproducibilidad/data/spectral_profiles.json` | `2,765.8 KB` | `d13210ad2461c2ad709f18e638ee349432f930943d40b7b4a737a09c4ef5994b` |
| `reproducibilidad/data/taxa_es_enrichment.json` | `264.1 KB` | `f8f0a1b0ada51795653e3dc4ed8f4e2bf319e475ad3e9fd8e4ec7f8bb01b7f03` |
| `reproducibilidad/scripts/01_fetch_biofonia_catalog.py` | `30.3 KB` | `213c9e7a0f06c9a56585a10284f7bc7ec384113f547aa6df81907d3bfe9b7731` |
| `reproducibilidad/scripts/02_enrich_sbap.py` | `18.3 KB` | `b6622b6a1636c480f4eb4d315d54443a52cebcc9f6a0a9e740c82b91b0c4b06c` |
| `reproducibilidad/scripts/03_build_arcgis_project.py` | `9.5 KB` | `38a4f8e07d981096db39138e3cb616a4be51b3277b1c921530139e75359e3d53` |
| `reproducibilidad/scripts/04_build_digital_book.py` | `44.3 KB` | `7225eb47b515c7dadcea7b3a7f5795e5d41b78be58e00d78aae0fc36b22b02dc` |
| `reproducibilidad/scripts/05_audit_book_bidirectional.py` | `6.9 KB` | `499b2be221f500af853074400e10fd98f241fcd3d7c80cce5a3c61803dd56395` |
| `reproducibilidad/scripts/06_enrich_rms_media_and_places.py` | `8.4 KB` | `c5bdc40e2b48b95cfa5fe0e9e3bbdd9f8f1425bcc89479caaf88b425e054c63f` |
| `reproducibilidad/scripts/07_audit_orthogonal_data.py` | `9.9 KB` | `7363df607635892efd74d6310a9d15a740e65a0d24ba4436543038bd232870af` |
| `reproducibilidad/scripts/08_audit_orthogonal_browser.py` | `16.5 KB` | `b58b57f1efbbdb04a08f25120d48320c70d082ada1ca57927c445eea9f56c3dd` |
| `reproducibilidad/scripts/09_enrich_taxa_geophony.py` | `24.4 KB` | `53f3b54251ce12bc1903443611a26d43516859562e14e40a343e3f0ef96fd2a5` |
| `reproducibilidad/scripts/10_compute_spectral_profiles.py` | `37.4 KB` | `eaa57f30db9ea76f409ced767889bae2726b9a04836c803bc62990673fe8c8f1` |
| `reproducibilidad/scripts/11_update_observatorio.py` | `5.8 KB` | `6e1d9d7ac99fb399946358b1697e4c7fe855bec02c64b1625e0593ebe0a79651` |
| `reproducibilidad/scripts/book_templates.py` | `343.7 KB` | `231b3cc6ceeb72892ee6d1e7dc38b70a5b8b1a76a150374e1d7cfa5595d3a328` |
| `reproducibilidad/scripts/observatorio_metrics.py` | `30.6 KB` | `7d10c8367da185ad469994bc19b86d798aaf40c92b249c539b4ba14dc232eea9` |
| `reproducibilidad/scripts/templates/CITATION.template.cff` | `1.4 KB` | `d5cb1bae3fd9c6a99dabae8f4d8ff8ed933e4f3b431c7fe19ec8ad1df3ff2e5d` |
| `reproducibilidad/scripts/templates/README.template.md` | `28.9 KB` | `93a843d329dba08c5bfd2232be3d60468aa10fb4a7d341da15ace534d6e99e5e` |
| `reproducibilidad/scripts/templates/zenodo.template.json` | `4.6 KB` | `87c2450118402427fc5538cdb2f06f1774bc8b365389e23ff8f64f1ba511d423` |
