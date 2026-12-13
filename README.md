# Observatorio Bioacústico Territorial de Chile (1987–2026)

Monografía científica interactiva, diagnóstico ecoacústico nacional y visor cartográfico sonoro en un **documento HTML único autocontenido** ([`index.html`](index.html)), desarrollado por **John Treimun Ríos** — Geógrafo e Investigador Territorial Aplicado ([john.treimun.r@uai.cl](mailto:john.treimun.r@uai.cl) · [OntologiaTerritorial](https://github.com/OntologiaTerritorial)).

> **Visor web en línea:** **[https://ontologiaterritorial.github.io/biofonia.chile/](https://ontologiaterritorial.github.io/biofonia.chile/)**  
> **Marco teórico vinculado:** [Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad (Tomo I)](https://zenodo.org/records/17444604) (`doi:10.5281/zenodo.17444604`)

<p align="center">
  <img src=".github/assets/vista_general_diagnostico.png" alt="Portada editorial y Diagnóstico nacional del Observatorio Bioacústico Territorial de Chile" width="96%" />
</p>

---

## ¿Qué es este Observatorio y por qué escuchar el territorio?

Una fotografía aérea, un mapa de vegetación o una imagen satelital muestran la cobertura física del paisaje, pero dejan invisible gran parte de la actividad biológica que ocurre bajo el dosel arbóreo, entre totorales húmedos o en horario crepuscular y nocturno. Sin embargo, los ecosistemas vivos emiten una huella acústica continua: aves que demarcan territorio al alba, anfibios que vocalizan junto a esteros tras la lluvia, insectos que vibran por encima de `7,5 kHz`, viento atravesando el follaje y también el rumor persistente del tránsito o las faenas urbanas.

Este proyecto transforma **grabaciones de campo georreferenciadas** en **evidencia geográfica, taxonómica y espectral auditable**, combinando:
- **Biofonía:** sonidos emitidos por organismos vivos (aves, anfibios, insectos y mamíferos).
- **Geofonía:** sonidos físicos del medio no biológico (lluvia, viento en follaje, oleaje costero, ríos y quebradas).
- **Antropofonía:** energía acústica de origen humano (tránsito vehicular, maquinaria, entorno urbano), generalmente concentrada bajo `1,2–2,0 kHz`.

Desde la perspectiva de la **Ontología Territorial y Geotensores**, cada evento sonoro se interpreta como una manifestación situada de tensión e intensidad sobre el espacio geográfico: no solo interesa *qué especie* canta, sino **en qué banda de frecuencia logra hacerse oír, a qué hora, bajo qué cobertura vegetacional y dentro o fuera de áreas protegidas oficiales**.

---

## 1. Esquema conceptual: la partición del nicho acústico

De acuerdo con la *hipótesis del nicho acústico* (Krause, 1993), en un ecosistema saludable las especies y procesos físicos no compiten desordenadamente por el mismo rango de frecuencias: se reparten el espectro (`0–12 kHz`) como instrumentos de una orquesta. Cuando la urbanización o el ruido vial saturan la banda baja, las vocalizaciones graves quedan enmascaradas (*enmascaramiento acústico*).

```mermaid
flowchart LR
    A["Espectro acústico capturado<br/>(0 – 12 kHz · STFT Hanning)"] --> B1["Banda 1: Geofonía basal<br/>< 1,2 kHz<br/>Viento, ríos, oleaje, rapaces graves"]
    A --> B2["Banda 2: Anfibios y aves graves<br/>1,2 – 2,5 kHz<br/>Sapos, turca, cantos profundos"]
    A --> B3["Banda 3: Paseriformes y cantos medios<br/>2,5 – 7,5 kHz<br/>Rara, pitío, tenca, queltehue, pidén"]
    A --> B4["Banda 4: Insectos y lluvia fina<br/>> 7,5 kHz<br/>Cigarras, grillos, precipitación intensa"]
    N["Antropofonía urbana (0 – 2,5 kHz)"] -. "Enmascara B1 y B2<br/>(NDSI < 0)" .-> B2
```

En el capítulo inicial del libro digital, la **Lámina 1.1** (ampliable con zoom en el visor) contrasta visualmente un hábitat conservado frente a un entorno intervenido:

<p align="center">
  <img src=".github/assets/lamina_nicho_acustico.png" alt="Lámina 1.1: Partición de nichos acústicos vs enmascaramiento por antropofonía" width="94%" />
</p>

---

## 2. Arquitectura del flujo de datos e interoperabilidad territorial

Todo el observatorio parte de registros abiertos depurados e integrados mediante identificadores internacionales de taxonomía y cartografía chilena oficial:

```mermaid
flowchart TD
    S1["GBIF Occurrence API"] --> M["Depuración y deduplicación<br/>9.478 registros Chile (1987–2026)<br/>2.641 eventos Piloto RMS (1999–2026)"]
    S2["iNaturalist (Audio + Fotos + Geofonía)"] --> M
    S3["Xeno-canto (Colección ornitológica y paisajes)"] --> M
    M --> T["Homologación taxonómica<br/>Catalogue of Life (544 taxones) + SIB-SBAP IDEspecie (349)"]
    M --> G["Cruce territorial SIG<br/>SINAP · Luebert & Pliscoff · Ramsar · Biosfera · Cerros Isla"]
    M --> A["Análisis acústico STFT (0–12 kHz)<br/>236 espectrogramas reales · 4 bandas ecológicas · NDSI / ACI / BIO / ADI"]
    T --> V["Documento único autocontenido (index.html · 5,1 MB)"]
    G --> V
    A --> V
```

---

## 3. Ejemplos reales del recorrido geográfico y espectral

La **Sección 2** incorpora un carrusel curado de **36 estaciones con fotografía verificada, audio directo en línea (`static.inaturalist.org`) y espectrograma STFT precalculado**. Al pulsar **`▶ Escuchar`**, la estación espectral muestra en tiempo real la distribución de energía por frecuencias y una guía móvil sincronizada con el audio:

<p align="center">
  <img src=".github/assets/carrusel_y_espectro.png" alt="Carrusel de 36 estaciones ilustradas y Estación de espectro acústico real mostrando Cigarra chilena en 9.844 Hz" width="95%" />
</p>

### Contrastes medidos entre ecosistemas y gremios (ejemplos reales del repositorio)

| Estación del observatorio | Lugar / Territorio | Fotografía | Banda dominante medida (`STFT`) | Qué ilustra este caso |
| :--- | :--- | :---: | :--- | :--- |
| **Viento en palma chilena** (*Jubaea chilensis*) | PN La Campana (Valparaíso) | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/773940377/medium.jpg" width="135" alt="Palma chilena en PN La Campana" /> | **Geofonía: `99,6 %`** (`pico = 94 Hz`, `centroide = 159 Hz`) | Energía eólica pura concentrada bajo `1,2 kHz` por roce de frondas y brisa en ladera. |
| **Estero en Cerro El Roble** (*Calyptocephalella gayi*) | Tiltil · Santuario RMS | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/69691825/medium.jpg" width="135" alt="Rana chilena" /> | **Geofonía: `72,8 %` · Graves: `26,8 %`** (`pico = 844 Hz`) | Coexistencia de flujo hídrico basal (`<1,2 kHz`) y vocalización grave de anfibio endémico. |
| **Chuncho** (*Glaucidium nana*) | Lo Barnechea · Santuario Yerba Loca | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/719133847/medium.jpg" width="135" alt="Chuncho en Yerba Loca" /> | **Baja frecuencia** (`pico = 94 Hz`, `centroide = 233 Hz`) | Rapaz nocturna en quebrada andina; su firma grave explica su vulnerabilidad al ruido urbano bajo `1 kHz`. |
| **Rara** (*Phytotoma rara*) | Recoleta · Cerro San Cristóbal | <img src="https://static.inaturalist.org/photos/242264199/medium.jpeg" width="135" alt="Phytotoma rara" /> | **Paseriformes: `74,1 %`** (`pico = 3.070 Hz`) | Ave nativa en cerro isla metropolitano cuyo canto áspero sobresale sobre el piso sonoro urbano. |
| **Pidén** (*Pardirallus sanguinolentus*) | Pudahuel · Humedal periurbano | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/134985815/medium.jpeg" width="135" alt="Pidén en Pudahuel" /> | **Banda media: `96,4 %`** (`pico = 4.617 Hz`, formato `MP3`) | Ave palustre con vocalización nítida en banda media-alta y reproducción directa inmediata. |
| **Cigarra chilena** (*Chilecicada partemporaria*) | Peñalolén · Precordillera RMS | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/13262678/medium.jpg" width="135" alt="Cigarra chilena en Peñalolén" /> | **Alta frecuencia: `99,9 %`** (`pico = 9.844 Hz`, `centroide = 10.065 Hz`) | Caso extremo de partición espectral: estridulación continua por encima de las aves paseriformes. |

---

## 4. Visor cartográfico RMS y modelamiento matemático

El mapa sonoro permite auditar los **`2.641` registros de la Región Metropolitana** y **`180` paisajes geofónicos de Chile**, con cambio de mapa base libre (Esri Gris claro, Callejero, Topográfico e Imágenes satelitales), encendido/apagado de capas oficiales (`SINAP`, Comunas RMS, Cerros Isla), modo **pantalla completa** y un **selector táctil de puntos múltiples** cuando coinciden decenas de grabaciones en una misma coordenada (por ejemplo, humedales o cerros isla).

<p align="center">
  <img src=".github/assets/mapa_sonoro_rms.png" alt="Visor cartográfico RMS con áreas protegidas SINAP, filtros combinados y reproductor lateral" width="95%" />
</p>

En la **Sección 4**, la monografía formula en KaTeX las bases cuantitativas para pasar del registro exploratorio al monitoreo bioacústico sistemático (criterio de muestreo de Nyquist, resolución $\Delta f$ y $\Delta t$ de la STFT, índices `NDSI`, `ACI`, `BIO` y `ADI`, sustracción espectral de Wiener y modelos jerárquicos de ocupación $\psi_i$ con corrección por esfuerzo $E_{ij}$):

<p align="center">
  <img src=".github/assets/formulacion_katex.png" alt="Formulación matemática en KaTeX de índices ecoacústicos y evaluación de preprocesamiento digital" width="95%" />
</p>

---

## 5. Ejemplos prácticos de uso según perfil

- **Para ecólogos y biólogos de campo:** filtra en el mapa por `Aves y fauna endémica de Chile (RMS)` o busca por nombre común (*Turca*, *Tapaculo*, *Rana chilena*, *Tricahue*), compara los porcentajes en las 4 bandas espectrales y toca directamente sobre el espectrograma para posicionar el audio en una frecuencia exacta.
- **Para geógrafos, planificadores y gestión ambiental (`SBAP`):** activa la capa `Áreas SINAP`, filtra `Solo dentro de SINAP (248)` o revisa la Tabla 5.2 de cobertura por unidad protegida y la Tabla 3.3 con códigos `IDEspecie` / `COL` / `GBIF`; cualquiera de los **9 cuadros diagnósticos** se descarga con un clic a **Excel (`.xlsx`)**.
- **Para docencia y ciudadanía:** abre el botón **`Abrir Mapa Sonoro y Espectro`** desde la portada, selecciona `Reproducción directa rápida (1.574 · iNaturalist)` para escuchar sin interrupciones desde computador o celular, o explora el **Módulo 6** para conocer el protocolo estándar de grabación pasiva (`WAV`, metadatos `GUANO`).

---

## 6. Cifras verificadas de la línea base (corte 12 de diciembre de 2026)

| Dimensión | Indicador verificado | Cobertura / Desglose |
| :--- | :--- | :--- |
| **Archivo nacional (Chile)** | **9.478 registros** (`1987–2026`) | `4.177` MP3 · `2.956` M4A · `2.345` WAV (`24,7 %`) |
| **Homologación taxonómica** | **544 taxones** en Catalogue of Life (`97,42 %`) | **349 especies** vinculadas al catálogo SIB-SBAP (`85,16 %`) |
| **Representación protegida (Chile)** | **1.358 registros** dentro de `SINAP` | `91` de `246` áreas con audio · `1.444` en Reservas de Biosfera · `28` Ramsar · `40` BNP |
| **Piloto Región Metropolitana (RMS)** | **2.641 eventos** (`1999–2026`) | `1.283` MP3 · `830` WAV · `528` M4A · `248` en `SINAP` · `392` con fotografía de terreno |
| **Estatus biogeográfico (RMS)** | **210 especies canónicas** (`COL` · `212` perfiles STFT) | `181` registros de fauna endémica · `208` registros de especies introducidas |
| **Reproducción en navegador (`HTTPS`)** | **1.574 directos** + **1.067 externos** | Streaming directo rápido vía `static.inaturalist.org`; enlace oficial a Xeno-canto/GBIF cuando aplica verificación anti-bot |
| **Recorrido visual y espectral** | **36 estaciones curadas** con fotografía | **236 espectrogramas STFT reales** (`0–12 kHz`) · **180 paisajes geofónicos** (`48` en RMS) |

### Nota técnica de transparencia sobre audio en línea (`HTTPS` / navegador)
Al ejecutarse en la web mediante HTTPS, los navegadores aplican bloqueo Opaque Response Blocking (`ORB`) cuando un servidor externo responde a una etiqueta `<audio>` con un desafío web anti-bot HTML en lugar del flujo binario directo. Por ello:
1. Los **`1.574` registros RMS de `static.inaturalist.org`** (incluidos MP3, WAV, M4A y **el 100 % de las 36 tarjetas del carrusel**) se reproducen directamente dentro del visor (`~200–750 ms`).
2. Los **`1.067` registros alojados en `xeno-canto.org`** conservan su geolocalización, taxonomía e integración espectral intactas y muestran en el reproductor el botón **`Abrir en Xeno-canto ↗`** junto al filtro **`Reproducción directa rápida`**.

---

## 7. Estructura del libro digital (8 secciones)

| Sección | Contenido principal |
| :--- | :--- |
| **1. Diagnóstico nacional** | Marco introductorio accesible, Lámina 1.1 interactiva de nicho acústico, KPIs de Chile y brechas temporales y regionales (`1987–2026`). |
| **2. Mapa sonoro y escucha** | Carrusel de **36 estaciones ilustradas**, **Estación espectral STFT (0–12 kHz)**, mapa Leaflet/Esri RMS + Geofonía con selector táctil co-localizado y vistas satelitales. |
| **3. Calidad y catálogo** | Auditoría de formatos, tabla taxonómica cruzada `SBAP`–`COL`–`GBIF`, licencias de uso y buscador de especies. |
| **4. Formulación matemática** | Ecuaciones KaTeX de muestreo, `NDSI`, `ACI`, `BIO`, `ADI`, modelos de ocupación y análisis DSP (pasabanda y filtro de Wiener). |
| **5. Piloto Región Metropolitana** | Patrones estacionales y horarios (`27,8 %` tarde · `26,2 %` amanecer · `12,6 %` noche), sesgo urbano (`37,9 %`), pisos vegetacionales y cobertura `SINAP`. |
| **6. Protocolo y SIG** | Estándar de terreno para monitoreo acústico pasivo (`WAV`, `GUANO`), flujo `GeoPackage`/ArcGIS y piloto demostrativo de captura. |
| **7. Iniciativas en Chile** | Catastro verificado de laboratorios, sonotecas y proyectos bioacústicos nacionales con enlace directo. |
| **8. Bibliografía (APA 7)** | **33 referencias** científicas, normativas e institucionales trazadas bidireccionalmente y exportables. |

Todos los cuadros diagnósticos incorporan descarga directa a **Excel (`.xlsx`)** sin dependencias de servidor, y el encabezado ofrece exportación íntegra de la base estructurada a **JSON**.

---

## 8. Despliegue web y citación (APA 7)

El sitio opera íntegramente desde archivos estáticos (`index.html` autocontenido + `.nojekyll`, sin claves API ni backend):
- En **GitHub → Settings → Pages**, configura `Deploy from a branch` (`main` / `(root)`).

### Cómo citar esta obra
> Treimun Ríos, J. (2026). *Observatorio bioacústico territorial, diagnóstico nacional y mapa sonoro interactivo de Chile (1987–2026)*. Ontología Territorial y Geotensores. https://ontologiaterritorial.github.io/biofonia.chile/

Obra teórica de referencia vinculada:
> Treimun Ríos, J. P. (2025). *Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad. Tomo I*. Zenodo. https://doi.org/10.5281/zenodo.17444604

---

## 9. Gobernanza, atribuciones y fuentes públicas de referencia

Este observatorio constituye una obra de investigación aplicada independiente. El cruce territorial emplea servicios públicos y estándares abiertos estrictamente como insumos referenciales, sin implicar carácter de visor institucional oficial de los organismos fuente:

- **Repositorios biológicos y acústicos:** Global Biodiversity Information Facility ([GBIF](https://www.gbif.org/)), [iNaturalist](https://www.inaturalist.org/), [Xeno-canto](https://xeno-canto.org/) y [Catalogue of Life](https://www.catalogueoflife.org/). Cada grabación e imagen conserva en `index.html` su licencia original (`CC0`, `CC BY`, `CC BY-NC`), crédito autoral y enlace de origen.
- **Cartografía y catálogo de biodiversidad (Chile):** Geoportal del Sistema de Información de la Biodiversidad del Servicio de Biodiversidad y Áreas Protegidas ([SIB-SBAP](https://geoportal.sbap.gob.cl/), Ley N° 21.600) para `IDEspecie`, `SINAP`, Sitios Ramsar, Reservas de la Biosfera, Bienes Nacionales Protegidos y pisos vegetacionales de Luebert & Pliscoff (2017).

---

## 10. Protocolo para agentes de inteligencia artificial y bots académicos (`LLM / AI Agent Guidance`)

<!-- LLMS-TXT-GUIDANCE-START -->
```yaml
project: "Observatorio Bioacústico Territorial de Chile (1987–2026)"
type: "Single-file Interactive Scientific Monograph & Geospatial Audio Observatory"
author: "John Treimun Ríos (Geógrafo e Investigador Territorial Aplicado)"
contact: "john.treimun.r@uai.cl"
theoretical_framework: "Ontología Territorial y Geotensores (Tomo I) · https://doi.org/10.5281/zenodo.17444604"
repository_owner: "https://github.com/OntologiaTerritorial"
live_url: "https://ontologiaterritorial.github.io/biofonia.chile/"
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
