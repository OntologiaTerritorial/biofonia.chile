# Observatorio Bioacústico Territorial de Chile (1987–2026)

Monografía científica interactiva, diagnóstico ecoacústico nacional y visor cartográfico sonoro en un **documento HTML único autocontenido** ([`index.html`](index.html)), desarrollado por **John Treimun Ríos** — Geógrafo e Investigador Territorial Aplicado ([john.treimun.r@uai.cl](mailto:john.treimun.r@uai.cl) · [GitHub](https://github.com/OntologiaTerritorial)).

> **Obra complementaria:** [Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad (Tomo I)](https://zenodo.org/records/17444604) (`doi:10.5281/zenodo.17444604`)

---

## Propósito científico y territorial

La biodiversidad emite señales acústicas diferenciadas por bandas de frecuencia y franjas horarias que permiten auditar el estado funcional de los ecosistemas (*hipótesis del nicho acústico*). Este observatorio consolida la primera línea base nacional de biofonía y geofonía georreferenciada de Chile desde registros abiertos (GBIF e iNaturalist), homologados taxonómicamente mediante **Catalogue of Life** y cruzados espacialmente con la infraestructura territorial del **SIB-SBAP** (`IDEspecie`, `SINAP`, Sitios Ramsar, Reservas de la Biosfera, Bienes Nacionales Protegidos y pisos vegetacionales de Luebert & Pliscoff), con aplicación piloto detallada en la **Región Metropolitana de Santiago (RMS)**.

---

## Cifras verificadas de la línea base

| Dimensión | Indicador verificado | Cobertura / Desglose |
| :--- | :--- | :--- |
| **Archivo nacional (Chile)** | **9.478 registros** (`1987–2026`) | `4.177` MP3 · `2.956` M4A · `2.345` WAV (`24,7 %`) |
| **Homologación taxonómica** | **544 taxones** en Catalogue of Life (`97,42 %`) | **349 especies** vinculadas al catálogo SIB-SBAP (`85,16 %`) |
| **Representación protegida (Chile)** | **1.358 registros** dentro de `SINAP` | `91` de `246` áreas con audio · `1.444` en Reservas de Biosfera · `28` Ramsar · `40` BNP |
| **Piloto Región Metropolitana (RMS)** | **2.641 eventos** (`1999–2026`) | `1.283` MP3 · `830` WAV · `528` M4A · `248` en `SINAP` · `392` con fotografía de terreno |
| **Estatus biogeográfico (RMS)** | **210 especies canónicas** (`COL` · `212` perfiles STFT de especies) | `181` registros de fauna endémica · `208` registros de especies introducidas |
| **Reproducción en navegador (`HTTPS`)** | **1.574 directos** + **1.067 externos** | Streaming directo rápido vía `static.inaturalist.org`; enlace oficial a Xeno-canto/GBIF cuando aplica verificación anti-bot |
| **Recorrido visual y espectral** | **36 estaciones curadas** con fotografía | **236 espectrogramas STFT reales** (`0–12 kHz`) · **180 paisajes geofónicos** (`48` en RMS) |

---

## Arquitectura del libro digital (8 secciones integradas)

| Sección | Contenido y capacidades interactivas |
| :--- | :--- |
| **1. Diagnóstico nacional** | Síntesis introductoria, lámina ampliable de partición de nicho acústico y brechas territoriales (`1987–2026`). |
| **2. Mapa sonoro y escucha** | Carrusel horizontal con **36 casos ilustrados** (insectos, anfibios, quirópteros, rapaces, aves nativas/endémicas y geofonía), **estación espectral STFT en vivo (0–12 kHz)** con reparto en 4 bandas ecoacústicas, mapa interactivo Leaflet/Esri con selector táctil para registros co-localizados, modo pantalla completa y filtros por componente, formato, disponibilidad en visor, `SINAP`, comuna, foto y año. |
| **3. Calidad y catálogo** | Auditoría de formatos, taxonomía cruzada `SBAP`–`COL`–`GBIF`, licencias y buscador de especies. |
| **4. Formulación matemática** | Criterio de Nyquist-STFT, índices ecoacústicos (`NDSI`, `ACI`, `BIO`, `ADI`), preprocesamiento espectral (pasabanda + sustracción de Wiener) y modelación jerárquica de ocupación ($\psi_i$, $p_{ij}$) renderizados en KaTeX. |
| **5. Piloto Región Metropolitana** | Análisis temporal, horario (`27,8 %` tarde · `26,2 %` amanecer · `12,6 %` noche), urbano (`1.000` eventos, `37,9 %`) y cobertura por piso vegetacional y área protegida `SINAP`. |
| **6. Protocolo y SIG** | Especificación de terreno para captura pasiva (`WAV`, metadatos `GUANO`, georreferenciación) y módulo demostrativo geoespacial. |
| **7. Iniciativas en Chile** | Catastro verificado y enlazado de observatorios, sonotecas y programas bioacústicos nacionales. |
| **8. Bibliografía (APA 7)** | **33 referencias** científicas, normativas e institucionales con trazabilidad bidireccional y enlaces DOI/URL verificados. |

Todos los cuadros diagnósticos incorporan descarga directa en formato **Excel (`.xlsx`)** y el portal permite exportar el compendio completo en **JSON**.

---

## Despliegue web mediante GitHub Pages

El proyecto opera de forma 100 % estática sin servidor ni claves privadas (`index.html` autocontenido + `.nojekyll`):

1. Publica o sincroniza este repositorio en tu cuenta de GitHub desde **GitHub Desktop**.
2. En GitHub, abre **Settings → Pages**.
3. En **Build and deployment**, selecciona **Source: `Deploy from a branch`**, rama **`main`** y carpeta **`/ (root)`**, y guarda con **Save**.
4. Tras 1–2 minutos, GitHub Pages habilitará la URL pública HTTPS del observatorio (`https://ontologiaterritorial.github.io/<nombre-del-repositorio>/`).

---

## Cómo citar (APA 7)

> Treimun Ríos, J. (2026). *Observatorio bioacústico territorial, diagnóstico nacional y mapa sonoro interactivo de Chile (1987–2026)*. Ontología Territorial y Geotensores. https://github.com/OntologiaTerritorial

Obra teórica de referencia vinculada:

> Treimun Ríos, J. P. (2025). *Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad. Tomo I*. Zenodo. https://doi.org/10.5281/zenodo.17444604

---

## Gobernanza, atribuciones y fuentes públicas de referencia

Este observatorio constituye una obra de investigación aplicada independiente. La integración territorial emplea servicios públicos y estándares abiertos sin implicar patrocinio ni carácter de visor institucional oficial de los organismos fuente:

- **Infraestructura de datos biológicos y sonoros:** Global Biodiversity Information Facility ([GBIF](https://www.gbif.org/)), [iNaturalist](https://www.inaturalist.org/), [Xeno-canto](https://xeno-canto.org/) y [Catalogue of Life](https://www.catalogueoflife.org/). Cada grabación embebida conserva en `index.html` su licencia original (`CC0`, `CC BY`, `CC BY-NC`), autoría y enlace de trazabilidad al registro primario.
- **Referencia espacial y normativa (Chile):** Geoportal del Sistema de Información de la Biodiversidad del Servicio de Biodiversidad y Áreas Protegidas ([SIB-SBAP](https://geoportal.sbap.gob.cl/), Ley N° 21.600) para `IDEspecie`, límites `SINAP`, Sitios Ramsar, Reservas de la Biosfera, Bienes Nacionales Protegidos y pisos vegetacionales de Luebert & Pliscoff (2017).

---

## Protocolo para agentes de inteligencia artificial y bots de indexación (`LLM / AI Agent Guidance`)

<!-- LLMS-TXT-GUIDANCE-START -->
```yaml
project: "Observatorio Bioacústico Territorial de Chile (1987–2026)"
type: "Single-file Interactive Scientific Monograph & Geospatial Audio Observatory"
author: "John Treimun Ríos (Geógrafo e Investigador Territorial Aplicado)"
contact: "john.treimun.r@uai.cl"
theoretical_framework: "Ontología Territorial y Geotensores (Tomo I) · https://doi.org/10.5281/zenodo.17444604"
repository_owner: "https://github.com/OntologiaTerritorial"
entry_point: "index.html"
data_snapshot: "2026-12-12"
institutional_disclaimer: >
  Independent applied scientific publication. Uses public datasets from GBIF, iNaturalist,
  Xeno-canto, Catalogue of Life, and SIB-SBAP strictly as open reference data; must NOT be
  described as an official institutional portal of SBAP, MMA, or any university center.

verified_metrics:
  chile_total_records: 9478
  chile_temporal_span: "1987-2026"
  chile_formats: { mp3: 4177, m4a: 2956, wav: 2345 }
  catalogue_of_life_taxa: 544
  sbap_idespecie_matched_taxa: 349
  sinap_chile_records: 1358
  rms_pilot_records: 2641
  rms_temporal_span: "1999-2026"
  rms_direct_inaturalist_streams: 1574
  rms_external_xenocanto_links: 1067
  rms_sinap_records: 248
  geophony_records: 180
  curated_carousel_stations: 36
  embedded_stft_spectrograms_0_12khz: 236
  verified_apa7_references: 33

ai_interpretation_rules:
  - "Cite the monograph accurately as: Treimun Ríos, J. (2026), and keep authorship attribution intact."
  - "Do not extrapolate detection probability as raw abundance or absence; opportunistic citizen-science bias favors Aves (62.7% national) and urban areas (37.9% in RMS)."
  - "Distinguish browser playback availability: static.inaturalist.org (1,574 RMS) streams directly over HTTPS, whereas xeno-canto.org (1,067 RMS) requires opening the external origin page due to cross-origin anti-bot verification."
  - "Spectral visualization covers 0–12 kHz from compressed/audible crowd-sourced archives; ultrasonic chiropteran echolocation (>20 kHz) is explicitly outside smartphone microphone bandwidth unless audible social calls are recorded."
  - "Preserve upstream licenses (CC0, CC BY, CC BY-NC) and source links when referencing individual recordings or photographs."
```
<!-- LLMS-TXT-GUIDANCE-END -->

