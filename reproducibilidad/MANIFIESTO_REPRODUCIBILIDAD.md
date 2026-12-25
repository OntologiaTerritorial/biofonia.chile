# Manifiesto de Reproducibilidad Técnica · Biofonía Chile (1987–2026)

Este directorio expone los **datos maestros verificados, los resúmenes ETL/SBAP, los `236` espectrogramas STFT precalculados y el pipeline Python completo** necesarios para auditar de manera independiente y ortogonal cada cifra publicada en [`index.html`](../index.html).

## 1. Trazabilidad de fuentes y regla determinista de deduplicación (`9.478` registros)

1. **Extracción GBIF (`country=CL`, `mediaType=Sound`, `hasCoordinate=true`):** `6,486` registros de audio georreferenciados en la descarga de corte (`2026-12-12`).
2. **Extracción directa iNaturalist (`place_id=7182`, `sounds=true`, `geo=true`):** durante la ingesta (`reproducibilidad/scripts/01_fetch_biofonia_catalog.py`), se extrae previamente el identificador numérico de iNaturalist desde `occurrenceID` y `references` en los registros de GBIF y se omite exactamente cualquier observación ya importada (`2.122` duplicados eliminados), conservando **`2,992`** registros exclusivos de iNaturalist.
3. **Suma verificada nacional:** `6,486 + 2,992 = 9,478` eventos en [`biofonia_sbap_chile_eventos.csv`](data/biofonia_sbap_chile_eventos.csv).
4. **Subconjunto piloto Región Metropolitana (`RMS`):** `2,641` eventos (`1,801` GBIF + `840` iNaturalist) en [`biofonia_sbap_rms_eventos.csv`](data/biofonia_sbap_rms_eventos.csv).
5. **Módulo de Geofonía y Paisajes Sonoros (`180` eventos):** integra `157` registros `Animalia / Soundscapes` *ya presentes* dentro del catálogo nacional de `9,478` eventos (`45` en RMS) con `23` grabaciones ambientales curadas directamente desde iNaturalist Chile (`3` en RMS) en [`inat_geofonia_chile.json`](data/inat_geofonia_chile.json).

## 2. Homologación taxonómica e indicadores territoriales (`SBAP × COL`)

* **Catalogue of Life (`COL`):** `97.42 %` de cobertura (`544` códigos únicos en Chile) mapeados en [`especies_col_gbif.csv`](data/especies_col_gbif.csv).
* **SIB-SBAP (`IDEspecie` oficial):** `85.16 %` de cobertura nacional (`349` especies en [`especies_sbap_col_gbif.csv`](data/especies_sbap_col_gbif.csv)).
* **Cobertura SINAP:** `91` de `246` áreas protegidas oficiales con audio (`37,0 %`), auditadas unidad por unidad en [`sinap_brechas_bioacusticas.csv`](data/sinap_brechas_bioacusticas.csv). Las geometrías vectoriales completas (`.gpkg`, ~115 MB combinados) se reconstruyen desde los servicios REST públicos del Geoportal SIB-SBAP ejecutando `02_enrich_sbap.py`.

## 3. Especificación STFT exacta (`spectral_profiles.json`)

Los `236` espectrogramas embebidos en el visor se precalculan en Python (`reproducibilidad/scripts/10_compute_spectral_profiles.py`) con los siguientes parámetros reproducibles:
* **Remuestreo mono:** `f_s = 24.000 Hz` (`f_max = 12.000 Hz` por Nyquist), ventana temporal máxima `20,0 s`.
* **STFT (`scipy.signal.stft`):** ventana de `Hann`, `nperseg = 1024`, `noverlap = 512` (`50 %`), entregando resolución $\Delta f = 23,44\text{ Hz}$ y $\Delta t = 21,33\text{ ms}$.
* **Partición descriptiva visual (`bands`):** Geofonía basal (`50–1.200 Hz`), Anfibios/aves graves (`1.200–2.500 Hz`), Paseriformes (`2.500–7.500 Hz`) y Ortópteros/lluvia fina (`7.500–12.000 Hz`).
* **Diferenciación respecto de índices cuantitativos y FFT en vivo:** las 4 bandas visuales son descriptivas del visor; `NDSI` (`1–2` vs `2–11 kHz`), `BIO` (`2–8 kHz`) y `ADI` (`0–10 kHz`) operan según Kasten et al. (2012), Boelman et al. (2007) y Villanueva-Rivera et al. (2011). La FFT en tiempo real dentro del navegador corre únicamente en la Sección 6.2 sobre archivos locales seleccionados por el usuario.

## 4. Verificación e inventarios SHA-256

| Archivo del paquete reproducible | Tamaño | SHA-256 |
| :--- | ---: | :--- |
| `CITATION.cff` | `1.0 KB` | `868aec20adf9c0e5a67707e22093d18bf7f39895bc08345494d212aa8ca270ff` |
| `index.html` | `10,164.3 KB` | `9b85cfe8b44249690862448d486a7f3fc337b9a566dd8009b070c3202ed344e9` |
| `README.md` | `22.2 KB` | `fcaa223024ba331cdb2e63ed4c1e0e5698cdc0ea62a6859896522ef7828d93c8` |
| `reproducibilidad/data/biofonia_sbap_chile_eventos.csv` | `8,299.8 KB` | `24f806b2ff90c1a9e4a26d7e3a2cac8c21a7e49683efc5688f3307107bd3c16b` |
| `reproducibilidad/data/biofonia_sbap_rms_eventos.csv` | `2,280.6 KB` | `db43601ad5c2c4ac011634c3d3d3eea35ae3d08167ef06a3660163e74b160e39` |
| `reproducibilidad/data/especies_col_gbif.csv` | `53.7 KB` | `0bbd20d08e3092091215ee1867cb9f477ed369fa5df550426c16497838531f71` |
| `reproducibilidad/data/especies_sbap_col_gbif.csv` | `65.2 KB` | `7c6127b12eaac333317f7f6f1742935b1127432d725611c34874944e458f7b0a` |
| `reproducibilidad/data/inat_geofonia_chile.json` | `529.6 KB` | `6a64ed3e6231ca60205aaa1b0b66538a597b3bac5d9693c45aef688cb09ddc4e` |
| `reproducibilidad/data/resumen_etl.json` | `3.5 KB` | `b4a5992a81c071f503548a132a771250efeb0e48d9a2c8f38881cda3b2e7749f` |
| `reproducibilidad/data/resumen_sbap.json` | `8.0 KB` | `9acbbf0c7cd0f15570b994aa544bdb173f49cf96abcc88d8a945534fadb5b684` |
| `reproducibilidad/data/sinap_brechas_bioacusticas.csv` | `28.0 KB` | `de1001fef90d7c61fdc32e5986316dcee8d7f8e511114f4baa6e2445851b5337` |
| `reproducibilidad/data/spectral_profiles.json` | `1,151.0 KB` | `87a019a2b34463adc1060654cb985fd4a35cb02311befe59e2043a095dc30698` |
| `reproducibilidad/scripts/01_fetch_biofonia_catalog.py` | `28.5 KB` | `930692ecca9e108ff6453fb304f1650aa835be89c174708a662dfc7fdd7e78d7` |
| `reproducibilidad/scripts/02_enrich_sbap.py` | `17.7 KB` | `80d0cc86d795593acd1a0d1cc6b69494e5dc5c8f6cb5fb5eedee0615adbe6e81` |
| `reproducibilidad/scripts/03_build_arcgis_project.py` | `9.6 KB` | `2947ac50caa362e1528370d6f51a4a820e8b5f1f50701e286ece342d9022b96e` |
| `reproducibilidad/scripts/04_build_digital_book.py` | `35.5 KB` | `cf44d1d394d07a322c13d877f2342df6ac47837e7bf9ea44f8ee4e6ffe08f656` |
| `reproducibilidad/scripts/05_audit_book_bidirectional.py` | `5.4 KB` | `803cc172d47e15760e5e365e34b17e848a8cab4855c840907c027beb6493c09c` |
| `reproducibilidad/scripts/06_enrich_rms_media_and_places.py` | `7.4 KB` | `270fd282730e4b6f28fe0eb31d9e7a0678183e5de673b925ff9bb0325955a424` |
| `reproducibilidad/scripts/07_audit_orthogonal_data.py` | `9.3 KB` | `1b82f7c373b2bbdb8196b18db53d2c51b1bac6303f9b5eb84f301810e2ff94b7` |
| `reproducibilidad/scripts/08_audit_orthogonal_browser.py` | `15.8 KB` | `b06964698a7f1ccad9b61d148521bad625f42ae67450202a11dd83aa9bd6ec9b` |
| `reproducibilidad/scripts/09_enrich_taxa_geophony.py` | `20.3 KB` | `b790e22190c77843bcc23da13f0e5fa2b4b0f14c29e2ecb473bb4c3f23e8f324` |
| `reproducibilidad/scripts/10_compute_spectral_profiles.py` | `26.8 KB` | `3c026f409c0fdd89855d923d0fb8595a8e060b2562440aa68a1076c5e7090d5c` |
| `reproducibilidad/scripts/book_templates.py` | `237.8 KB` | `85ed7fab68f8b368e144eff42e2c8e96f714b71baa4d98017828b2fbfd114c16` |
