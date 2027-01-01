# Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral

[![DOI](https://zenodo.org/badge/DOI/{{DOI_CONCEPT}}.svg)](https://doi.org/{{DOI_CONCEPT}})
[![Licencia CC BY 4.0](https://img.shields.io/badge/Licencia-CC%20BY%204.0-0f766e.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--5982--8863-a6ce39.svg)](https://orcid.org/{{ORCID}})

Monografía científica interactiva, diagnóstico ecoacústico nacional y visor cartográfico sonoro en un **documento HTML único autocontenido** ([`index.html`](index.html)), desarrollado por **{{AUTHOR_NAME}}**, Geógrafo e Investigador Territorial Aplicado ([{{AUTHOR_EMAIL}}](mailto:{{AUTHOR_EMAIL}}) · [ORCID {{ORCID}}](https://orcid.org/{{ORCID}}) · [OntologiaTerritorial](https://github.com/OntologiaTerritorial)).

> **Visor web en línea:** **[{{LIVE_URL}}]({{LIVE_URL}})**  
> **DOI citable (Zenodo):** **[https://doi.org/{{DOI_CONCEPT}}](https://doi.org/{{DOI_CONCEPT}})** (`Concept DOI`, resuelve siempre a la última versión)  
> **Licencia de obra propia:** **[Creative Commons Atribución 4.0 Internacional (`CC-BY-4.0`)](LICENSE)** · **Metadatos Zenodo:** [`.zenodo.json`](.zenodo.json) · **Cita máquina:** [`CITATION.cff`](CITATION.cff)  
> **Marco teórico vinculado:** [Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad (Tomo I)](https://zenodo.org/records/17444604) (`doi:{{DOI_THEORETICAL}}`)

<p align="center">
  <img src=".github/assets/portada_inicio.png" alt="Portada visual Inicio con Paisaje sonoro por macrozona activado por defecto, indicadores nacionales y tarjetas de acceso" width="96%" />
</p>

---

## ¿Qué es este Observatorio y por qué escuchar el territorio?

La cartografía tradicional y la teledetección óptica muestran la forma y la cobertura física de un paisaje, pero omiten gran parte de la vida que ocurre bajo el dosel arbóreo, entre totorales húmedos o en horario crepuscular y nocturno. Aves, anfibios, insectos que vibran por encima de `7,5 kHz`, viento atravesando el follaje y tránsito urbano generan señales continuas cuya lectura sistemática complementa las capas territoriales convencionales.

Este proyecto transforma **grabaciones de campo georreferenciadas** en **evidencia geográfica, taxonómica y espectral auditable**, combinando:
- **Biofonía:** sonidos emitidos por organismos vivos (aves, anfibios, insectos y mamíferos).
- **Geofonía:** sonidos físicos del medio no biológico (lluvia, viento en follaje, oleaje costero, ríos y quebradas).
- **Antropofonía:** energía acústica de origen humano (tránsito vehicular, maquinaria, entorno urbano), generalmente concentrada bajo `1,2–2,0 kHz`.

Desde la perspectiva de la **Ontología Territorial y Geotensores**, cada evento sonoro se interpreta como una manifestación situada de tensión e intensidad sobre el espacio geográfico. En este observatorio analizamos en conjunto **qué especie vocaliza, en qué banda de frecuencia logra hacerse oír, en qué franja horaria ocurre, bajo qué cobertura vegetacional se emplaza y si cuenta con protección dentro de áreas protegidas oficiales**.

---

## 1. Esquema conceptual y matriz maestra de bandas (`0–12 kHz`)

De acuerdo con la *hipótesis del nicho acústico* (Krause, 1993), en un ecosistema saludable las especies y procesos físicos se reparten el espectro (`0–12 kHz`). **Importante:** este observatorio distingue de manera explícita entre la **partición descriptiva en 4 bandas visuales** (para explorar los espectrogramas precalculados) y las **bandas operacionales normalizadas** empleadas por los índices ecoacústicos (`NDSI`, `BIO`, `ADI`), advirtiendo además que existe solapamiento acústico natural y que un pico de energía no prueba por sí solo la presencia de un taxón.

| Convención / Módulo | Intervalo frecuencial | Naturaleza y uso en el observatorio | Parámetro / Referencia operacional |
| :--- | :--- | :--- | :--- |
| **Visual STFT · Banda 1** | `0,05 – 1,2 kHz` | Partición descriptiva (Geofonía basal) | Viento en follaje, ríos, oleaje, rapaces graves y suelo urbano |
| **Visual STFT · Banda 2** | `1,2 – 2,5 kHz` | Partición descriptiva (Anfibios y aves graves) | Sapos, rinocríptidos de canto grave y techo de ruido vial urbano |
| **Visual STFT · Banda 3** | `2,5 – 7,5 kHz` | Partición descriptiva (Paseriformes y cantos medios) | Aves paseriformes, palustres y llamados sociales audibles |
| **Visual STFT · Banda 4** | `7,5 – 12,0 kHz` | Partición descriptiva (Insectos y lluvia fina) | Cigarras, ortópteros, granizo e impacto fino de precipitación |
| **Índice NDSI** | `1–2 kHz` vs `2–11 kHz` | Índice cuantitativo ($S(f)$ lineal $\text{W/Hz}$) | Escala canónica Kasten et al. (2012) con control previo de geofonía `< 1,2 kHz` |
| **Índice BIO** | `2 – 8 kHz` | Índice cuantitativo ($\text{dB}\cdot\text{kHz}$) | Banda aviar Boelman et al. (2007) respecto de piso relativo $S_{\min}$ |
| **Índice ADI** | `0 – 10 kHz` (`10×1 kHz`) | Índice cuantitativo (entropía de Shannon) | Equitatividad Villanueva-Rivera et al. (2011) bajo umbral `-50 dBFS` |

```mermaid
flowchart LR
    A["Espectro acústico capturado<br/>(0 – 12 kHz · STFT Hann 1024)"] --> B1["Banda 1: Geofonía basal<br/>< 1,2 kHz<br/>Viento, ríos, oleaje, rapaces graves"]
    A --> B2["Banda 2: Anfibios y aves graves<br/>1,2 – 2,5 kHz<br/>Sapos, turca, cantos profundos"]
    A --> B3["Banda 3: Paseriformes y cantos medios<br/>2,5 – 7,5 kHz<br/>Rara, pitío, tenca, queltehue, pidén"]
    A --> B4["Banda 4: Insectos y lluvia fina<br/>> 7,5 kHz<br/>Cigarras, grillos, precipitación intensa"]
    N["Antropofonía urbana (0 – 2,5 kHz)"] -. "Enmascara B1 y B2<br/>(NDSI < 0)" .-> B2
```

En el capítulo inicial del **Libro Digital**, la **Lámina 1.1** (ampliable con zoom en la modal interactiva) contrasta visualmente un hábitat conservado frente a un entorno intervenido:

<p align="center">
  <img src=".github/assets/lamina_nicho_acustico.png" alt="Lámina 1.1: Partición de nichos acústicos vs enmascaramiento por antropofonía" width="94%" />
</p>

---

## 2. Arquitectura del flujo de datos e interoperabilidad territorial

Todo el observatorio parte de registros abiertos depurados e integrados mediante identificadores internacionales de taxonomía y cartografía chilena oficial:

```mermaid
flowchart TD
    S1["GBIF Occurrence API"] --> M["Depuración y deduplicación<br/>{{TOTAL_CHILE}} registros Chile ({{YEAR_SPAN_CL}})<br/>{{TOTAL_RMS}} eventos Piloto RMS ({{YEAR_SPAN_RMS}})"]
    S2["iNaturalist (Audio + Fotos + Geofonía)"] --> M
    S3["Xeno-canto (Colección ornitológica y paisajes)"] --> M
    M --> T["Homologación taxonómica<br/>Catalogue of Life ({{UNIQUE_COL}}) + SIB-SBAP ({{UNIQUE_SBAP}}) + {{N_TAXA_ES}} fichas ES"]
    M --> G["Cruce territorial SIG<br/>{{N_REGIONES}} Regiones · {{N_COMUNAS}} Comunas · {{SINAP_TOTAL}} áreas SINAP · Pisos L&amp;P · Ramsar"]
    M --> A["Análisis acústico STFT (0–12 kHz)<br/>{{N_SPEC}} espectrogramas reales ({{N_SPEC_SP}} especies) · 4 bandas · NDSI / ACI / BIO / ADI"]
    T --> V["Documento único autocontenido (index.html · {{HTML_SIZE_MB}} MB)"]
    G --> V
    A --> V
```

---

## 3. Arquitectura de navegación en 4 módulos (`Inicio · Visor y Espectro · Galería Sonora · Libro Digital`)

El portal organiza la experiencia sin redundancia ni sobrecarga visual en dispositivos móviles mediante una barra superior fija (`sticky`) con cuatro vistas especializadas:

1. **Inicio (`#inicio`):** Portada visual y bioacústica con **{{N_HOME_SCENES}} paisajes sonoros rotativos (`4` por macrozona)** activados por defecto (`⏭ Otro sonido`, re-clic en macrozona y selección variada al abrir, con fotografía HD y `4` bandas espectrales), `4` indicadores nacionales y accesos directos por macrozona bioclimática.
2. **Visor y Espectro (`#visor`):** Estación analítica dedicada directamente al **Mapa Nacional (`{{N_REGIONES}}` regiones, `{{N_COMUNAS}}` comunas, `{{SINAP_TOTAL}}` áreas `SINAP`)** y al **Analizador de Espectro (`0–12 kHz`, ampliable a pantalla completa con `⛶`)**, seguida en filas cromáticamente diferenciadas por el **reproductor activo**, la **Lectura espectro–territorio**, la **lista filtrada** y la banda de **fotografía, referencia territorial y vista satelital**, más popups informativos (`ⓘ`). El análisis **FFT en tiempo real** dentro del navegador opera en la **Sección 6.2** del libro digital sobre archivos locales del usuario.
3. **Galería Sonora (`#galeria`):** Pestaña dedicada al recorrido geográfico por ecosistemas, con botones táctiles para las **5 macrozonas** y conmutador `Biofonía / Geofonía`, reproductor integrado instantáneo en la misma vista y grilla responsiva de **{{N_CAROUSEL}} estaciones curadas con fotografía, firma espectral (`f_s = 24 kHz`, ventana Hann de `1.024` muestras, `hop = 512`, primeros `20 s`) y enlace directo opcional al mapa**.

<p align="center">
  <img src=".github/assets/visor_hero_y_carrusel.png" alt="Pestaña Galería Sonora con cabecera fotográfica, filtros táctiles por macrozona, reproductor integrado y grilla de {{N_CAROUSEL}} estaciones" width="95%" />
</p>

### Contrastes medidos entre ecosistemas y gremios (ejemplos reales del repositorio)

| Estación del observatorio | Lugar / Territorio | Fotografía | Banda dominante medida (`STFT`) | Qué ilustra este caso |
| :--- | :--- | :---: | :--- | :--- |
| **Viento en palma chilena** (*Jubaea chilensis*) | PN La Campana (Valparaíso) | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/773940377/medium.jpg" width="135" alt="Palma chilena en PN La Campana" /> | **Geofonía: `{{EX_PALMA_GEOF}} %`** (`pico = {{EX_PALMA_PEAK}} Hz`, `centroide = {{EX_PALMA_CENT}} Hz`) | Energía eólica pura concentrada bajo `1,2 kHz` por roce de frondas y brisa en ladera. |
| **Estero en Cerro El Roble** (*Calyptocephalella gayi*) | Tiltil · Santuario RMS | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/69691825/medium.jpg" width="135" alt="Rana chilena" /> | **Geofonía: `{{EX_RANA_GEOF}} %` · Graves: `{{EX_RANA_GRAV}} %`** (`pico = {{EX_RANA_PEAK}} Hz`) | Coexistencia de flujo hídrico basal (`<1,2 kHz`) y vocalización grave de anfibio endémico. |
| **Chuncho** (*Glaucidium nana*) | Lo Barnechea · Santuario Yerba Loca | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/719133847/medium.jpg" width="135" alt="Chuncho en Yerba Loca" /> | **Baja frecuencia** (`pico = {{EX_CHUNCHO_PEAK}} Hz`, `centroide = {{EX_CHUNCHO_CENT}} Hz`) | Rapaz nocturna en quebrada andina; su firma grave explica su vulnerabilidad al ruido urbano bajo `1 kHz`. |
| **Rara** (*Phytotoma rara*) | Recoleta · Cerro San Cristóbal | <img src="https://static.inaturalist.org/photos/242264199/medium.jpeg" width="135" alt="Phytotoma rara" /> | **Paseriformes: `{{EX_RARA_PAS}} %`** (`pico = {{EX_RARA_PEAK}} Hz`) | Ave nativa en cerro isla metropolitano cuyo canto áspero sobresale sobre el piso sonoro urbano. |
| **Pidén** (*Pardirallus sanguinolentus*) | Pudahuel · Humedal periurbano | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/134985815/medium.jpeg" width="135" alt="Pidén en Pudahuel" /> | **Banda media: `{{EX_PIDEN_PAS}} %`** (`pico = {{EX_PIDEN_PEAK}} Hz`, formato `MP3`) | Ave palustre con vocalización nítida en banda media-alta y reproducción directa inmediata. |
| **Cigarra chilena** (*Chilecicada partemporaria*) | Peñalolén · Precordillera RMS | <img src="https://inaturalist-open-data.s3.amazonaws.com/photos/13262678/medium.jpg" width="135" alt="Cigarra chilena en Peñalolén" /> | **Alta frecuencia: `{{EX_CIGARRA_ALTA}} %`** (`pico = {{EX_CIGARRA_PEAK}} Hz`, `centroide = {{EX_CIGARRA_CENT}} Hz`) | Caso extremo de partición espectral: estridulación continua por encima de las aves paseriformes. |

4. **Libro Digital (`#libro`):** Monografía metodológica completa en **8 capítulos** (con selector `Por capítulos` o `Libro completo`), donde la **Sección 2** resume los flujos de datos y remite al **Visor y Espectro** evitando duplicación de componentes.

---

## 4. Visor cartográfico nacional (`{{N_REGIONES}}` regiones, `{{N_COMUNAS}}` comunas y `{{SINAP_TOTAL}}` áreas `SINAP`)

El mapa sonoro inicia enfocado en los **`{{TOTAL_RMS}}` registros del Piloto Región Metropolitana** y conmuta en tiempo real a cualquiera de las **5 macrozonas bioclimáticas**, a cualquiera de las **{{N_REGIONES}} regiones de Chile**, al bloque **`Borde costero / Fuera de polígono` (`{{BORDER_TOTAL}}`)** o a la vista nacional completa (**`{{TOTAL_CHILE}}` eventos**) junto con los **`{{GEO_TOTAL_CL}}` paisajes geofónicos** (`{{GEO_RMS}}` en RMS), sobre las **{{SINAP_TOTAL}} áreas oficiales del SINAP** (`{{SINAP_CON_AUDIO}}` con evidencia en verde y `{{SINAP_SILENT}}` en silencio de datos en rojo punteado). Incluye mapa base libre seleccionable (Esri Gris claro, Callejero, Topográfico e Imágenes satelitales), control de capas (`Eventos`, `SINAP {{SINAP_TOTAL}}`, `Regiones {{N_REGIONES}}`, `Comunas {{N_COMUNAS}}`, `Cerros Isla`), expansión progresiva de la lista lateral (`Cargar más`), ampliación independiente a **pantalla completa** (`⛶ Ampliar mapa` y `⛶ Ampliar espectro`), avance temporal en vivo sobre el espectrograma (línea amarilla sólida para medición exacta y línea celeste discontinua en perfiles referenciales) y un **selector táctil de puntos múltiples**.

<p align="center">
  <img src=".github/assets/visor_8_4_mapa_espectro.png" alt="Visor nacional con Mapa territorial SINAP, Espectro sonoro en vivo, Lectura espectro-territorio y listado filtrado" width="95%" />
</p>

En la pestaña **Libro Digital** (también con cabecera fotográfica rotativa e impresión PDF en papel blanco), la **Sección 4** formula en KaTeX las bases cuantitativas para pasar del registro exploratorio al monitoreo bioacústico sistemático (criterio de muestreo de Nyquist, resolución $\Delta f$ y $\Delta t$ de la STFT, índices `NDSI`, `ACI`, `BIO` y `ADI`, sustracción espectral de Wiener y modelos jerárquicos de ocupación $\psi_i$ con corrección por esfuerzo $E_{ij}$):

<p align="center">
  <img src=".github/assets/libro_digital_editorial.png" alt="Pestaña Libro Digital con cabecera editorial fotográfica dinámica, índice lateral y Diagnóstico nacional" width="95%" />
</p>

<p align="center">
  <img src=".github/assets/formulacion_katex.png" alt="Formulación matemática en KaTeX de índices ecoacústicos y evaluación de preprocesamiento digital" width="95%" />
</p>

---

## 5. Ejemplos prácticos de uso según perfil

- **Para ecólogos y biólogos de campo:** filtra en el mapa por `Especies endémicas de Chile` o busca por nombre común (*Turca*, *Tapaculo*, *Rana chilena*, *Tricahue*), compara los porcentajes en las 4 bandas espectrales y toca directamente sobre el espectrograma para posicionar el audio en una frecuencia exacta.
- **Para geógrafos, planificadores y gestión ambiental (`SBAP`):** activa la capa `SINAP Chile ({{SINAP_TOTAL}})` o revisa en la **Sección 1.6** las tablas nacionales por **macrozona** y el buscador completo de **{{SINAP_TOTAL}} áreas SINAP** (`{{SINAP_CON_AUDIO}}` con registros vs. `{{SINAP_SILENT}}` en silencio), además de los códigos `IDEspecie` / `COL` / `GBIF` en la Tabla 3.3 ({{N_ESPECIES_33}} taxones); cada cuadro se descarga con un clic a **Excel (`.xlsx`)**.
- **Para docencia y ciudadanía:** abre el botón **`Explorar Visor y Espectro`** desde la portada o las tarjetas por **macrozona**, selecciona `Reproducción directa rápida (iNaturalist)` para escuchar sin interrupciones desde computador o celular, o explora el **Módulo 6** para conocer el protocolo estándar de grabación pasiva (`WAV`, metadatos `GUANO`).

---

## 6. Cifras verificadas de la línea base (corte {{CUTOFF_ES}})

| Dimensión | Indicador verificado | Cobertura / Desglose |
| :--- | :--- | :--- |
| **Archivo nacional (Chile)** | **{{TOTAL_CHILE}} registros** (`{{YEAR_SPAN_CL}}`) | `{{GBIF_CL}}` GBIF + `{{INAT_CL}}` iNaturalist exclusivos (`{{DUP_REMOVED}}` duplicados eliminados por ID numérico) · `{{MP3_CL}}` MP3 · `{{M4A_CL}}` M4A · `{{WAV_CL}}` WAV (`{{PCT_WAV_CL}}`, PCM sin compresión $\neq$ calibración $\text{dB SPL}$) |
| **Homologación taxonómica** | **{{UNIQUE_COL}} taxones** en Catalogue of Life (`{{PCT_COL}}`) | **{{UNIQUE_SBAP}} especies** vinculadas al catálogo SIB-SBAP (`{{PCT_SBAP}}`) |
| **Representación protegida (Chile)** | **{{EN_SINAP_CL}} registros** dentro de `SINAP` | `{{SINAP_CON_AUDIO}}` de `{{SINAP_TOTAL}}` áreas con audio · `{{BIOSFERA_CL}}` en Reservas de Biosfera · `{{RAMSAR_CL}}` Ramsar · `{{BNP_CL}}` BNP |
| **Piloto Región Metropolitana (RMS)** | **{{TOTAL_RMS}} eventos** (`{{YEAR_SPAN_RMS}}`) | `{{MP3_RMS}}` MP3 · `{{WAV_RMS}}` WAV · `{{M4A_RMS}}` M4A · `{{EN_SINAP_RMS}}` en `SINAP` · `{{RMS_OBS_PHOTOS}}` con fotografía de terreno |
| **Estatus y cobertura espectral nacional** | **{{N_TAXA_ES}} taxones enriquecidos** | `{{N_SPEC_SP}}` especies nacionales con espectro STFT precalculado (`{{N_SPEC}}` matrices en total) · `{{RMS_ENDEMIC}}` endémicos y `{{RMS_INTRODUCED}}` introducidos en RMS |
| **Reproducción en navegador (`HTTPS`)** | **Streaming directo + respaldo externo** | En RMS: `{{RMS_INAT_STREAMS}}` directos (`static.inaturalist.org`) + `{{RMS_XC_EXT}}` externos (Xeno-canto); **{{N_CAROUSEL}}/{{N_CAROUSEL}}** estaciones de Galería Sonora directas |
| **Recorrido visual y macrozonas** | **{{N_CAROUSEL}} estaciones curadas** con fotografía | **{{N_SPEC}} espectrogramas (`0–12 kHz`)** en **5 macrozonas** · **{{GEO_TOTAL_CL}} paisajes geofónicos** (`{{GEO_SC_CL}}` internos + `{{GEO_DESC_CL}}` curados externos; `{{GEO_RMS}}` en RMS) |

### Nota técnica de transparencia sobre audio en línea (`HTTPS`), calibración y reproducibilidad
1. **Reproducción `HTTP/ORB`:** Al ejecutarse mediante `HTTPS`, los navegadores bloquean con `ERR_BLOCKED_BY_ORB` los flujos de `xeno-canto.org` cuando dicho servidor antepone un desafío web anti-bot HTML al `<audio>`, y restringen `{{HTTP_LEGACY_CL}}` grabaciones históricas alojadas en servidores HTTP heredados (Borror Lab / `osuc.osu.edu`). Por ello, los **`{{RMS_INAT_STREAMS}}` registros RMS de `static.inaturalist.org`** (incluido el **100 % de las {{N_CAROUSEL}} tarjetas de Galería Sonora**) se reproducen directamente dentro de la aplicación (`~200–750 ms`), mientras los registros externos muestran aviso transparente y apertura directa con **`Audio original ↗`** o **`Abrir en Xeno-canto ↗`**.
2. **Alcance físico del formato `WAV`, control QA y modelos propuestos:** En grabaciones ciudadanas, `WAV` garantiza preservación de onda sin recorte psicoacústico (`MP3/M4A`), **pero no garantiza micrófono calibrado, respuesta plana, desactivación de ganancia automática (AGC) ni nivel absoluto ($\text{dB SPL}$)**. Asimismo, se preservan con bandera explícita **`Control QA`** `{{BORDER_QA}}` registros históricos de GBIF con anomalía de coordenada en fuente (Putre y Farellones), y el modelo jerárquico de ocupación ($\psi_i$, $p_{ij}$) de la Sección 4 constituye la **especificación propuesta para monitoreo autónomo (Sección 6)**, no un resultado estimado sobre datos oportunistas.
3. **Reproducibilidad pública abierta:** La carpeta [`reproducibilidad/`](reproducibilidad/MANIFIESTO_REPRODUCIBILIDAD.md) publica el pipeline Python completo ({{N_REPRO_SCRIPTS}} scripts), los resúmenes JSON (`resumen_etl.json`, `resumen_sbap.json`), las brechas SINAP (`sinap_brechas_bioacusticas.csv`), el maestro homologado (`especies_sbap_col_gbif.csv`), los `{{N_TAXA_ES}}` taxones enriquecidos (`taxa_es_enrichment.json`), la geofonía clasificada (`inat_geofonia_chile.json`), los `{{N_SPEC}}` espectrogramas STFT (`spectral_profiles.json`) y las tablas maestras CSV de Chile (`{{TOTAL_CHILE}}` filas) y RMS (`{{TOTAL_RMS}}` filas) con sus sumas de verificación SHA-256. Para una actualización periódica completa ejecute `python reproducibilidad/scripts/11_update_observatorio.py --refresh-data`.

---

## 7. Estructura del libro digital (8 secciones)

| Sección | Contenido principal |
| :--- | :--- |
| **1. Diagnóstico nacional** | Marco introductorio accesible, Lámina 1.1 interactiva, KPIs de Chile, desglose por {{N_REGIONES}} regiones, síntesis por **5 macrozonas** y buscador de las **{{SINAP_TOTAL}} unidades SINAP**. |
| **2. Arquitectura del Visor** | Síntesis metodológica del visor territorial, analizador de frecuencias (`0–12 kHz`), capas nacionales y su vínculo con la pestaña **Galería Sonora** (`{{N_CAROUSEL}}` estaciones curadas) y **Visor y Espectro**. |
| **3. Calidad y catálogo** | Auditoría de formatos, tabla taxonómica cruzada `SBAP`–`COL`–`GBIF`, licencias de uso y buscador de especies. |
| **4. Formulación matemática** | Ecuaciones KaTeX de muestreo, `NDSI`, `ACI`, `BIO`, `ADI`, modelos de ocupación y análisis DSP (pasabanda y filtro de Wiener). |
| **5. Piloto Región Metropolitana** | Patrones estacionales y horarios (`{{PCT_HR_TARDE}}` tarde · `{{PCT_HR_AMANE}}` amanecer · `{{PCT_HR_NOCHE}}` noche), sesgo urbano (`{{PCT_URB_RMS}}`), pisos vegetacionales y cobertura `SINAP`. |
| **6. Protocolo y SIG** | Estándar `WAV + GUANO`, diseño estratificado RMS y nacional por macrozonas, flujo `GeoPackage`/ArcGIS y estación piloto ciudadana para **Todo Chile e Islas**. |
| **7. Iniciativas en Chile** | Catastro verificado de laboratorios, sonotecas y proyectos bioacústicos nacionales con enlace directo. |
| **8. Bibliografía (APA 7)** | **{{N_BIB_REFS}} referencias** científicas, normativas e institucionales trazadas bidireccionalmente y exportables. |

Todos los **{{N_EXPORT_TABLES}} cuadros diagnósticos** incorporan descarga directa a **Excel (`.xlsx`)** sin dependencias de servidor (incluida la exportación completa de los {{N_ESPECIES_33}} taxones filtrados en la Tabla 3.3), y el encabezado ofrece exportación íntegra de la base estructurada a **JSON**.

---

## 8. Despliegue web y citación (APA 7)

El sitio opera íntegramente desde archivos estáticos (`index.html` autocontenido + `.nojekyll`, sin claves API ni backend):
- En **GitHub → Settings → Pages**, configura `Deploy from a branch` (`main` / `(root)`).

### Licencia y citación de esta obra

- **Licencia (`{{LICENSE_ID}}`):** El software (`index.html`), el texto monográfico, el pipeline Python y los conjuntos e índices espectrales derivados en [`reproducibilidad/`](reproducibilidad/MANIFIESTO_REPRODUCIBILIDAD.md) se distribuyen bajo **[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](LICENSE)**. Las grabaciones de audio y fotografías individuales enlazadas desde GBIF, iNaturalist y Xeno-canto conservan íntegramente sus licencias originales (`CC0`, `CC BY` y `CC BY-NC`).
- **Metadatos estructurados y DOI:** [`CITATION.cff`](CITATION.cff) y [`.zenodo.json`](.zenodo.json) vinculados al Concept DOI **`{{DOI_CONCEPT}}`** (`v{{VERSION}}`: `{{DOI_VERSION}}`).

> {{AUTHOR_CITE}} ({{RELEASE_YEAR}}). *Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral* (Versión {{VERSION}}) [Software y conjunto de datos]. Zenodo. https://doi.org/{{DOI_CONCEPT}}

Obra teórica de referencia vinculada:
> Treimun Ríos, J. P. (2025). *Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad. Tomo I*. Zenodo. https://doi.org/{{DOI_THEORETICAL}}

---

## 9. Gobernanza, atribuciones y fuentes públicas de referencia

Este observatorio constituye una obra de investigación aplicada independiente. El cruce territorial emplea servicios públicos y estándares abiertos estrictamente como insumos referenciales, sin implicar carácter de visor institucional oficial de los organismos fuente:

- **Repositorios biológicos y acústicos:** Global Biodiversity Information Facility ([GBIF](https://www.gbif.org/)), [iNaturalist](https://www.inaturalist.org/), [Xeno-canto](https://xeno-canto.org/) y [Catalogue of Life](https://www.catalogueoflife.org/). Cada grabación e imagen conserva en `index.html` su licencia original (`CC0`, `CC BY`, `CC BY-NC`), crédito autoral y enlace de origen.
- **Cartografía y catálogo de biodiversidad (Chile):** Geoportal del Sistema de Información de la Biodiversidad del Servicio de Biodiversidad y Áreas Protegidas ([SIB-SBAP](https://geoportal.sbap.gob.cl/), Ley N° 21.600) para `IDEspecie`, `SINAP`, Sitios Ramsar, Reservas de la Biosfera, Bienes Nacionales Protegidos y pisos vegetacionales de Luebert & Pliscoff (2017).

---

## 10. Protocolo para agentes de inteligencia artificial y bots académicos (`LLM / AI Agent Guidance`)

<!-- LLMS-TXT-GUIDANCE-START -->
```yaml
project: "Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral"
version: "{{VERSION}}"
doi: "{{DOI_CONCEPT}}"
license: "{{LICENSE_ID}} (software, monograph, reproducibility pipeline & derived STFT profiles; upstream citizen media retain original CC0/CC BY/CC BY-NC rights)"
type: "Single-file Interactive Scientific Monograph & Geospatial Audio Observatory"
author: "{{AUTHOR_NAME}} (ORCID: {{ORCID}} · Geógrafo e Investigador Territorial Aplicado)"
contact: "{{AUTHOR_EMAIL}}"
theoretical_framework: "Ontología Territorial y Geotensores (Tomo I) · https://doi.org/{{DOI_THEORETICAL}}"
repository_url: "{{REPO_URL}}"
live_url: "{{LIVE_URL}}"
entry_point: "index.html"
data_snapshot: "{{CUTOFF_ISO}}"
institutional_disclaimer: >
  Independent applied scientific publication. Uses public datasets from GBIF, iNaturalist,
  Xeno-canto, Catalogue of Life, and SIB-SBAP strictly as open reference data; must NOT be
  described as an official institutional portal of SBAP, MMA, or any university center.

verified_metrics:
  chile_total_records: {{TOTAL_CHILE_RAW}}
  chile_deduplication_rule: "{{GBIF_CL_RAW}} GBIF + {{INAT_CL_RAW}} exclusive iNaturalist ({{DUP_REMOVED_RAW}} numeric iNat IDs skipped)"
  chile_temporal_span: "{{YEAR_SPAN_CL}}"
  chile_formats: { mp3: {{MP3_CL_RAW}}, m4a: {{M4A_CL_RAW}}, wav: {{WAV_CL_RAW}} }
  catalogue_of_life_taxa: {{UNIQUE_COL_RAW}}
  sbap_idespecie_matched_taxa: {{UNIQUE_SBAP_RAW}}
  sinap_chile_records: {{EN_SINAP_CL_RAW}}
  rms_pilot_records: {{TOTAL_RMS_RAW}}
  rms_temporal_span: "{{YEAR_SPAN_RMS}}"
  rms_direct_inaturalist_streams: {{RMS_INAT_STREAMS_RAW}}
  rms_external_xenocanto_links: {{RMS_XC_EXT_RAW}}
  rms_sinap_records: {{EN_SINAP_RMS_RAW}}
  geophony_records: {{GEO_TOTAL_CL_RAW}}
  geophony_rms_records: {{GEO_RMS_RAW}}
  geophony_composition: "{{GEO_SC_CL_RAW}} internal Soundscape/Animalia + {{GEO_DESC_CL_RAW}} external iNaturalist climate/hydrology records"
  home_showcase_stations: {{N_HOME_SCENES_RAW}}
  curated_carousel_stations: {{N_CAROUSEL_RAW}}
  national_stft_species_covered: {{N_SPEC_SP_RAW}}
  embedded_stft_spectrograms_0_12khz: {{N_SPEC_RAW}}
  enriched_taxa_catalog: {{N_TAXA_ES_RAW}}
  chile_regions_interactive: {{N_REGIONES_RAW}}
  sinap_units_mapped: {{SINAP_TOTAL_RAW}}
  macrozonas_bioclimaticas: 5
  diagnostic_tables_excel_exportable: {{N_EXPORT_TABLES_RAW}}
  http_legacy_borror_lab_urls: {{HTTP_LEGACY_CL_RAW}}
  stft_parameters: { sample_rate_hz: 24000, window: "hann", nperseg: 1024, noverlap: 512, max_sec: 20 }
  verified_apa7_references: {{N_BIB_REFS_RAW}}

reproducibility_package:
  manifest: "reproducibilidad/MANIFIESTO_REPRODUCIBILIDAD.md"
  license_file: "LICENSE"
  zenodo_metadata: ".zenodo.json"
  citation_metadata: "CITATION.cff"
  pipeline_scripts_dir: "reproducibilidad/scripts/"
  master_datasets_dir: "reproducibilidad/data/"

ai_interpretation_rules:
  - "Cite the monograph accurately as: {{AUTHOR_CITE}} ({{RELEASE_YEAR}}), and keep authorship attribution intact."
  - "Do not extrapolate detection probability as raw abundance or absence; opportunistic citizen-science bias favors Aves ({{PCT_AVES_CL_EN}}% national) and urban areas ({{PCT_URB_RMS_EN}}% in RMS)."
  - "Distinguish uncompressed WAV format (no perceptual codec loss) from calibrated SPL audio; citizen-science WAVs do NOT imply calibrated microphone gain or flat frequency response."
  - "Treat the hierarchical occupancy equation (psi_i, p_ij) in Section 4 as a proposed statistical specification for the Section 6 autonomous monitoring phase, NOT yet estimated on the opportunistic citizen corpus."
  - "Distinguish precomputed STFT spectrograms in Section 2 from client-side real-time FFT analysis of local files in Section 6.2."
  - "Distinguish visual heuristic bands (<1.2, 1.2-2.5, 2.5-7.5, >7.5 kHz) from canonical ecoacoustic index bounds (NDSI: 1-2 vs 2-11 kHz; BIO: 2-8 kHz; ADI: 0-10 kHz)."
  - "Distinguish browser playback availability: static.inaturalist.org ({{RMS_INAT_STREAMS_EN}} RMS) streams directly over HTTPS, whereas xeno-canto.org ({{RMS_XC_EXT_EN}} RMS) requires opening the external origin page due to cross-origin anti-bot verification."
  - "Spectral visualization covers 0–12 kHz from compressed/audible crowd-sourced archives; ultrasonic chiropteran echolocation (>20 kHz) is explicitly outside smartphone microphone bandwidth unless audible social calls are recorded."
  - "Preserve upstream licenses (CC0, CC BY, CC BY-NC) and source links when referencing individual recordings or photographs."
```
<!-- LLMS-TXT-GUIDANCE-END -->
