# Manifiesto de Reproducibilidad Técnica · Biofonía Chile (1987–2026)

Este directorio expone los **datos maestros verificados, los resúmenes ETL/SBAP, los `577` espectrogramas STFT precalculados, las fichas taxonómicas (`taxa_es_enrichment.json`) y el pipeline Python completo** necesarios para auditar de manera independiente y ortogonal cada cifra publicada en [`index.html`](../index.html).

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

Los `577` espectrogramas embebidos en el visor se precalculan en Python (`reproducibilidad/scripts/10_compute_spectral_profiles.py`) con los siguientes parámetros reproducibles:
* **Remuestreo mono:** `f_s = 24.000 Hz` (`f_max = 12.000 Hz` por Nyquist), ventana temporal máxima `20,0 s`.
* **STFT (`scipy.signal.stft`):** ventana de `Hann`, `nperseg = 1024`, `noverlap = 512` (`50 %`), entregando resolución $\Delta f = 23,44\text{ Hz}$ y $\Delta t = 21,33\text{ ms}$.
* **Partición descriptiva visual (`bands`):** Geofonía basal (`50–1.200 Hz`), Anfibios/aves graves (`1.200–2.500 Hz`), Paseriformes (`2.500–7.500 Hz`) y Ortópteros/lluvia fina (`7.500–12.000 Hz`).
* **Diferenciación respecto de índices cuantitativos y FFT en vivo:** las 4 bandas visuales son descriptivas del visor; `NDSI` (`1–2` vs `2–11 kHz`), `BIO` (`2–8 kHz`) y `ADI` (`0–10 kHz`) operan según Kasten et al. (2012), Boelman et al. (2007) y Villanueva-Rivera et al. (2011). La FFT en tiempo real dentro del navegador corre únicamente en la Sección 6.2 sobre archivos locales seleccionados por el usuario.

## 4. Verificación e inventarios SHA-256

| Archivo del paquete reproducible | Tamaño | SHA-256 |
| :--- | ---: | :--- |
| `CITATION.cff` | `1.5 KB` | `df2736ef1c8ef419f36c6f2f9d9900c9bb89c6ce289760d90a9428be8b2050ea` |
| `index.html` | `15,584.2 KB` | `7b1f481c749b62e894e97bce00130c9a7a1c5f33505aef2e68772f58e2235220` |
| `LICENSE` | `16.6 KB` | `d557539df68e771cc1eedcc91d13f70fca930e508d11eedcafa4b15db49e3744` |
| `README.md` | `27.2 KB` | `a49b917f8695e2ce617686dae0acb29e0ecc29120f720de2387951e95a9a74b8` |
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
| `reproducibilidad/scripts/01_fetch_biofonia_catalog.py` | `28.5 KB` | `930692ecca9e108ff6453fb304f1650aa835be89c174708a662dfc7fdd7e78d7` |
| `reproducibilidad/scripts/02_enrich_sbap.py` | `17.7 KB` | `80d0cc86d795593acd1a0d1cc6b69494e5dc5c8f6cb5fb5eedee0615adbe6e81` |
| `reproducibilidad/scripts/03_build_arcgis_project.py` | `9.6 KB` | `2947ac50caa362e1528370d6f51a4a820e8b5f1f50701e286ece342d9022b96e` |
| `reproducibilidad/scripts/04_build_digital_book.py` | `41.6 KB` | `6be1816236f52b8f6d4736adb4f529c655a95c36ab8a209a9c3bd6daa039beb8` |
| `reproducibilidad/scripts/05_audit_book_bidirectional.py` | `5.4 KB` | `803cc172d47e15760e5e365e34b17e848a8cab4855c840907c027beb6493c09c` |
| `reproducibilidad/scripts/06_enrich_rms_media_and_places.py` | `7.4 KB` | `270fd282730e4b6f28fe0eb31d9e7a0678183e5de673b925ff9bb0325955a424` |
| `reproducibilidad/scripts/07_audit_orthogonal_data.py` | `9.3 KB` | `1b82f7c373b2bbdb8196b18db53d2c51b1bac6303f9b5eb84f301810e2ff94b7` |
| `reproducibilidad/scripts/08_audit_orthogonal_browser.py` | `16.3 KB` | `0559a65cf4f5a771ca3515765e359fa92a98616fee029e940dc5881a8b44531c` |
| `reproducibilidad/scripts/09_enrich_taxa_geophony.py` | `23.5 KB` | `d3a287b734f2104519382c30df5fa936110157c326b542b53e19c22e14aab5b8` |
| `reproducibilidad/scripts/10_compute_spectral_profiles.py` | `37.3 KB` | `2799313b201d07c3a3b80fb01d8df885dae818ed263d9487a9fc3272e857ae78` |
| `reproducibilidad/scripts/book_templates.py` | `333.1 KB` | `cd81489b739a86ab5b6bdb143404f48a64fcd10f53d4ccfce154f4446e268ac0` |
