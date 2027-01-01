# -*- coding: utf-8 -*-
"""Plantillas editoriales e interfaz del Observatorio Bioacústico Territorial."""

STYLES_CSS = """/* Sistema editorial sobrio para publicacion cientifica y cartografica */
:root {
  --cit-navy: #003865;
  --cit-navy-dark: #002855;
  --cit-slate-accent: #6493B5;
  --cit-ink: #0f172a;
  --cit-body: #1e293b;
  --cit-secondary: #334155;
  --cit-muted: #475569;
  --cit-subtle: #64748b;
  --cit-bg: #f1f5f9;
  --cit-surface: #ffffff;
  --cit-surface-alt: #f8fafc;
  --cit-border: #e2e8f0;
  --cit-border-strong: #cbd5e1;
  --cit-wav: #0f766e;
  --cit-m4a: #003865;
  --cit-mp3: #b45309;
  --cit-font-sans: 'Roboto', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --cit-font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}

* { box-sizing: border-box; }
html { font-size: 16px; scroll-behavior: smooth; overflow-y: scroll; overflow-x: hidden; overflow-x: clip; max-width: 100%; }
@media (min-width: 1440px) {
  html { font-size: 17px; }
}
body {
  margin: 0;
  font-family: var(--cit-font-sans);
  color: var(--cit-body);
  background: var(--cit-bg);
  line-height: 1.7;
  max-width: 100%;
  overflow-x: hidden;
  overflow-x: clip;
  -webkit-font-smoothing: antialiased;
}
.btn, .toc-btn, .carousel-card, .spec-mode-btn, summary { touch-action: manipulation; }
code, pre, .mono { font-family: var(--cit-font-mono); overflow-wrap: anywhere; word-break: break-word; }
p { margin: 0.7rem 0; text-align: left; width: 100%; }
.prose p, .prose ul, .prose ol { max-width: 100%; }
ul, ol { margin: 0.55rem 0 0.9rem 0; padding-left: 1.35rem; width: 100%; }
li { margin: 0.35rem 0; }
a.cite-link { color: var(--cit-navy); text-decoration: none; border-bottom: 1px dotted var(--cit-slate-accent); font-weight: 500; }
a.cite-link:hover { text-decoration: underline; }
.katex-display { overflow-x: auto; overflow-y: hidden; max-width: 100%; padding: 0.25rem 0; position: relative; }
/* Contiene el MathML oculto de KaTeX (position:absolute) para que no ensanche la pagina en movil */
.katex { position: relative; max-width: 100%; }
.eq-box, .table-wrap, .callout, td, th { position: relative; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible, summary:focus-visible {
  outline: 2px solid var(--cit-slate-accent);
  outline-offset: 2px;
}

.sr-only {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0;
}

/* Encabezado institucional sobrio siempre fijo */
.ide-header {
  background: #000000;
  color: #ffffff;
  border-bottom: 2px solid var(--cit-slate-accent);
  position: sticky;
  top: 0;
  z-index: 2100;
}
.ide-header-inner {
  max-width: 1620px;
  width: 100%;
  margin: 0 auto;
  padding: 0 1.5rem;
  min-height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
}
.ide-brand { display: flex; align-items: center; gap: 0.9rem; min-width: 0; max-width: 100%; flex: 1 1 auto; }
.ide-wordmark {
  color: #ffffff;
  font-weight: 700;
  font-size: 0.88rem;
  letter-spacing: 0.06em;
  white-space: nowrap;
  flex-shrink: 0;
}
.ide-brand-divider { width: 1px; height: 22px; background: #334155; flex-shrink: 0; }
.ide-brand-title { font-size: 0.86rem; font-weight: 500; color: #cbd5e1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; display: block; }

.app-tabs { display: flex; align-items: stretch; gap: 0.35rem; flex-shrink: 0; }
.app-tab-btn {
  border: 1px solid transparent;
  background: transparent;
  color: #cbd5e1;
  font-family: var(--cit-font-sans);
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.5rem 0.92rem;
  border-radius: 0.45rem;
  cursor: pointer;
  transition: background 0.15s, color 0.15s, border-color 0.15s;
  white-space: nowrap;
  touch-action: manipulation;
}
.app-tab-btn:hover { background: rgba(255, 255, 255, 0.09); color: #ffffff; }
.app-tab-btn.active { background: var(--cit-navy); color: #ffffff; border-color: var(--cit-slate-accent); }

.app-view { display: none; }
.app-view.active { display: block; }

/* Pestaña 1: Portada Inicio visual y bioacústica */
.home-hero {
  position: relative;
  min-height: clamp(470px, 64vh, 620px);
  display: flex;
  align-items: stretch;
  background: #0f172a;
  color: #f8fafc;
  overflow: hidden;
  border-bottom: 2px solid var(--cit-slate-accent);
}
.home-bg-stack { position: absolute; inset: 0; z-index: 0; background: #0f172a; }
.home-bg-img,
.home-bg-slide {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  background-size: cover;
  background-position: center;
  opacity: 0;
  transition: opacity 1.1s ease;
  filter: saturate(1.06) contrast(1.04);
}
.home-bg-img.active,
.home-bg-slide.active { opacity: 1; }
.home-scrim {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(105deg, rgba(10, 22, 40, 0.84) 0%, rgba(0, 45, 82, 0.42) 55%, rgba(10, 22, 40, 0.62) 100%);
}
.home-hero-inner {
  position: relative;
  z-index: 2;
  max-width: 1620px;
  width: 100%;
  margin: 0 auto;
  padding: 2.2rem 1.5rem;
  display: grid;
  grid-template-columns: minmax(0, 7.2fr) minmax(320px, 4.8fr);
  gap: 1.75rem;
  align-items: center;
}
.home-kicker {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: #93c5fd;
  margin-bottom: 0.5rem;
}
.home-hero h1 {
  margin: 0;
  font-size: clamp(1.65rem, 3vw, 2.5rem);
  line-height: 1.16;
  font-weight: 700;
  color: #ffffff;
  max-width: 24ch;
}
.home-lead {
  margin: 0.85rem 0 0 0;
  font-size: 1rem;
  color: #e2e8f0;
  max-width: 62ch;
  line-height: 1.62;
}
.home-cta-row { display: flex; flex-wrap: wrap; gap: 0.65rem; margin-top: 1.35rem; align-items: center; }
.home-cta-primary {
  background: #ffffff;
  color: var(--cit-ink);
  border: 1px solid #ffffff;
  padding: 0.65rem 1.15rem;
  border-radius: 0.55rem;
  font-size: 0.86rem;
  font-weight: 700;
  cursor: pointer;
}
.home-cta-primary:hover { background: #e2e8f0; }
.home-cta-secondary {
  background: rgba(15, 23, 42, 0.55);
  color: #f8fafc;
  border: 1px solid rgba(203, 213, 225, 0.55);
  padding: 0.65rem 1.1rem;
  border-radius: 0.55rem;
  font-size: 0.86rem;
  font-weight: 600;
  cursor: pointer;
}
.home-cta-secondary:hover { background: rgba(30, 41, 59, 0.85); border-color: #ffffff; }

.home-sound-dock {
  background: rgba(15, 23, 42, 0.82);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(148, 163, 184, 0.35);
  border-radius: 0.85rem;
  padding: 1.1rem 1.2rem;
  box-shadow: 0 12px 32px rgba(2, 6, 23, 0.4);
}
.home-dock-head { display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; margin-bottom: 0.55rem; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.06em; color: #93c5fd; font-weight: 700; }
.home-dock-title { font-size: 1.02rem; font-weight: 700; color: #ffffff; line-height: 1.3; }
.home-dock-sub { font-size: 0.78rem; color: #cbd5e1; margin-top: 0.2rem; }
.home-mz-pills { display: flex; flex-wrap: wrap; gap: 0.42rem; margin: 0.78rem 0; }
.home-mz-pill {
  border: 1px solid rgba(148, 163, 184, 0.45);
  background: rgba(30, 41, 59, 0.74);
  color: #e2e8f0;
  border-radius: 999px;
  min-height: 32px;
  padding: 0.3rem 0.72rem;
  font-size: 0.74rem;
  font-weight: 600;
  cursor: pointer;
  touch-action: manipulation;
  transition: background 0.14s ease, border-color 0.14s ease, transform 0.08s ease;
}
.home-mz-pill:hover { background: rgba(51, 65, 85, 0.9); border-color: #93c5fd; color: #ffffff; }
.home-mz-pill:active { transform: scale(0.98); }
.home-mz-pill.active { background: var(--cit-navy); border-color: #93c5fd; color: #ffffff; box-shadow: 0 0 0 1px rgba(147, 197, 253, 0.35); }
.home-dock-bars { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.38rem 0.75rem; margin-top: 0.7rem; font-size: 0.7rem; }
.home-dock-actions { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; margin-top: 0.85rem; }

.home-body { max-width: 1620px; margin: 0 auto; padding: 1.5rem; }
.home-cards-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1.15rem;
  margin-top: 1.25rem;
}
.home-entry-card {
  background: #ffffff;
  border: 1px solid var(--cit-border);
  border-top: 3px solid var(--cit-navy);
  border-radius: 0.75rem;
  padding: 1.25rem 1.35rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.75rem;
}
.home-entry-card h3 { margin: 0; font-size: 1.05rem; color: var(--cit-ink); }
.home-entry-card p { margin: 0; font-size: 0.86rem; color: var(--cit-muted); line-height: 1.55; }
.home-mz-links { display: flex; flex-wrap: wrap; gap: 0.4rem; }

/* Pestaña 2: Visor 8:4 en escritorio + ampliacion independiente */
.visor-shell { max-width: 1620px; width: 100%; margin: 0 auto; padding: 1.15rem 1.5rem 2rem 1.5rem; }
.visor-card {
  background: #ffffff;
  border: 1px solid var(--cit-border);
  border-radius: 0.85rem;
  padding: 1.1rem 1.25rem 1.35rem 1.25rem;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
}
.visor-stage-grid {
  display: grid;
  grid-template-columns: minmax(0, 8fr) minmax(350px, 4fr);
  gap: 1rem;
  align-items: stretch;
  width: 100%;
}
.visor-map-col, .visor-spec-col { min-width: 0; max-width: 100%; display: flex; flex-direction: column; }
.visor-map-box { position: relative; flex: 1; display: flex; flex-direction: column; }
.visor-map-box #bioMap { flex: 1; height: 500px; min-height: 460px; }
.visor-spec-col .spec-station { height: 100%; display: flex; flex-direction: column; justify-content: space-between; margin-top: 0; }
.visor-spec-col .spec-grid-outer { flex: 1; min-height: 185px; }
.visor-spec-col .spec-canvas-col { display: flex; flex-direction: column; }
.visor-spec-col .spec-canvas-wrap { flex: 1; min-height: 175px; display: flex; }
.visor-spec-col #specCanvas { height: 100%; min-height: 175px; }

.visor-detail-band {
  margin-top: 1.15rem;
  padding: 1rem 1.05rem;
  background: #e3ecf7;
  border: 1px solid #c3d3e8;
  border-radius: 0.82rem;
  width: 100%;
}
.band-section-label {
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--cit-navy);
  margin: 0 0 0.65rem 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  flex-wrap: wrap;
}
.visor-secondary-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
  margin-top: 0;
  padding-top: 0;
  border-top: none;
  align-items: stretch;
  width: 100%;
}
.visor-secondary-grid > * { min-width: 0; max-width: 100%; }
.visor-detail-band .audio-card {
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-top: 4px solid #003865;
  border-radius: 0.68rem;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05);
}
.audio-player-well {
  margin-top: auto;
  padding: 0.65rem 0.72rem;
  background: #f1f5f9;
  border: 1px solid #dbe4f0;
  border-radius: 0.55rem;
}
.visor-list-panel {
  border: 1px solid #cbd5e1;
  border-top: 4px solid #334155;
  border-radius: 0.68rem;
  background: #f5f8fc;
  padding: 0.88rem 0.95rem;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  min-width: 0;
  max-width: 100%;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
}
.visor-list-panel .audio-list { max-height: 290px; }
.insight-card {
  background: #fdfaf2;
  border: 1px solid #e6dec8;
  border-top: 4px solid #0f766e;
  border-radius: 0.68rem;
  padding: 0.88rem 0.98rem;
  font-size: 0.8rem;
  line-height: 1.5;
  color: var(--cit-secondary);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
}
.insight-card h4 { margin: 0 0 0.45rem 0; font-size: 0.9rem; color: #0f766e; }
.insight-row { margin-bottom: 0.45rem; }
.insight-actions { display: flex; flex-wrap: wrap; gap: 0.42rem; margin-top: auto; padding-top: 0.6rem; }

.spec-station.spec-fullscreen {
  position: fixed;
  inset: 0;
  z-index: 2600;
  margin: 0;
  border-radius: 0;
  padding: 1rem 1.5rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow-y: auto;
}
.spec-station.spec-fullscreen .spec-grid-outer { flex: 1; min-height: 260px; }
.spec-station.spec-fullscreen .spec-canvas-col { display: flex; flex-direction: column; }
.spec-station.spec-fullscreen .spec-canvas-wrap { flex: 1; min-height: 240px; display: flex; }
.spec-station.spec-fullscreen #specCanvas { height: 100%; min-height: 260px; }

/* Cabecera editorial y presentacion del visor con fondo fotografico dinamico (100% ancho completo) */
.visor-hero,
.editorial-hero {
  position: relative;
  overflow: hidden;
  background: #0f172a;
  border-bottom: 2px solid var(--cit-slate-accent);
  color: #f8fafc;
  min-height: 272px;
  display: flex;
  align-items: center;
}
.visor-hero-inner,
.editorial-hero-inner {
  position: relative;
  z-index: 2;
  max-width: 1620px;
  margin: 0 auto;
  width: 100%;
  padding: 1.15rem 1.5rem;
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 0.7rem 1.2rem;
}
.editorial-hero-inner {
  padding: 0.85rem 1.5rem;
  gap: 0.52rem 1.2rem;
}
.visor-hero h2 {
  margin: 0.25rem 0 0 0;
  font-size: clamp(1.18rem, 2vw, 1.58rem);
  font-weight: 700;
  color: #ffffff;
  line-height: 1.22;
}
.visor-hero p {
  margin: 0.35rem 0 0 0;
  font-size: 0.87rem;
  color: #e2e8f0;
  max-width: 78ch;
  line-height: 1.48;
}
.hero-scene-pill {
  background: rgba(15, 23, 42, 0.72);
  backdrop-filter: blur(6px);
  border: 1px solid rgba(148, 163, 184, 0.38);
  color: #e2e8f0;
  border-radius: 999px;
  padding: 0.3rem 0.72rem;
  font-size: 0.72rem;
  font-family: var(--cit-font-mono);
  cursor: pointer;
  white-space: nowrap;
  flex-shrink: 0;
}
.hero-scene-pill:hover { background: rgba(30, 41, 59, 0.9); border-color: #93c5fd; color: #ffffff; }
.breadcrumb { display: flex; flex-wrap: wrap; gap: 0.4rem; font-size: 0.75rem; color: #cbd5e1; margin-bottom: 0.24rem; }
.breadcrumb strong { color: #ffffff; }
.editorial-hero h1 { margin: 0; font-size: clamp(1.18rem, 1.75vw, 1.54rem); font-weight: 700; color: #ffffff; line-height: 1.16; max-width: 1240px; }
.editorial-hero p { margin: 0.26rem 0 0 0; font-size: 0.88rem; color: #e2e8f0; max-width: 1220px; line-height: 1.45; }
.author-line {
  margin-top: 0.32rem;
  font-size: 0.79rem;
  color: #cbd5e1;
  line-height: 1.4;
}
.author-line strong { color: #ffffff; }
.author-line a { color: #bae6fd; text-decoration: none; border-bottom: 1px solid rgba(147, 197, 253, 0.45); font-weight: 500; }
.author-line a:hover { color: #ffffff; border-bottom-color: #ffffff; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
.editorial-hero .btn-dark { background: #ffffff; border-color: #ffffff; color: var(--cit-ink); }
.editorial-hero .btn-dark:hover { background: #e2e8f0; }
.editorial-hero .btn:not(.btn-dark) {
  background: rgba(15, 23, 42, 0.62);
  border-color: rgba(203, 213, 225, 0.5);
  color: #f8fafc;
}
.editorial-hero .btn:not(.btn-dark):hover { background: rgba(30, 41, 59, 0.9); border-color: #ffffff; }

.btn {
  display: inline-flex; align-items: center; gap: 0.4rem;
  padding: 0.52rem 0.88rem;
  border-radius: 0.5rem;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
  text-decoration: none;
  border: 1px solid var(--cit-border-strong);
  background: #ffffff;
  color: var(--cit-secondary);
  transition: background 0.15s;
}
.btn:hover { background: var(--cit-surface-alt); }
.btn-dark { background: var(--cit-ink); border-color: var(--cit-ink); color: #ffffff; }
.btn-dark:hover { background: #000000; }
.btn-navy { background: var(--cit-navy); border-color: var(--cit-navy); color: #ffffff; }
.btn-navy:hover { background: var(--cit-navy-dark); }

/* Selector segmentado: Por capitulos vs Libro completo */
.mode-switch {
  display: inline-flex;
  background: #f1f5f9;
  border: 1px solid var(--cit-border-strong);
  border-radius: 0.55rem;
  padding: 0.18rem;
  gap: 0.18rem;
}
.mode-switch.full-width { width: 100%; margin-bottom: 0.85rem; }
.mode-switch.full-width .mode-btn { flex: 1; text-align: center; justify-content: center; }
.mode-btn {
  display: inline-flex;
  align-items: center;
  border: none;
  background: transparent;
  color: var(--cit-muted);
  font-size: 0.76rem;
  font-weight: 600;
  padding: 0.38rem 0.72rem;
  border-radius: 0.4rem;
  cursor: pointer;
  transition: all 0.15s;
}
.mode-btn.active {
  background: var(--cit-navy);
  color: #ffffff;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.12);
}

/* Estructura 2 columnas */
.book-shell {
  max-width: 1620px;
  width: 100%;
  margin: 0 auto;
  padding: 1.5rem;
  display: grid;
  grid-template-columns: 286px minmax(0, 1fr);
  gap: 1.5rem;
  align-items: start;
}
main#bookMain { min-width: 0; width: 100%; max-width: 100%; }
.toc-aside {
  position: sticky;
  top: 94px;
  background: #ffffff;
  border: 1px solid var(--cit-border);
  border-radius: 0.85rem;
  padding: 1rem;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
}
.toc-aside h2 { margin: 0 0 0.55rem 0; font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--cit-subtle); }
.toc-btn {
  width: 100%;
  text-align: left;
  background: transparent;
  border: none;
  border-left: 3px solid transparent;
  padding: 0.5rem 0.65rem;
  margin-bottom: 0.18rem;
  border-radius: 0.35rem;
  font-size: 0.82rem;
  color: var(--cit-muted);
  cursor: pointer;
  transition: all 0.12s;
}
.toc-btn:hover { background: var(--cit-surface-alt); color: var(--cit-ink); }
.toc-btn.active { background: #eff6ff; border-left-color: var(--cit-navy); color: var(--cit-navy); font-weight: 700; }
.toc-meta { margin-top: 0.9rem; padding-top: 0.85rem; border-top: 1px solid var(--cit-border); font-size: 0.74rem; color: var(--cit-subtle); line-height: 1.5; }
.toc-meta a { color: var(--cit-navy); text-decoration: underline; text-underline-offset: 2px; }

.mobile-toc { display: none; margin-bottom: 1rem; }

/* Capitulos: modo tabs vs modo libro completo */
.chapter { display: none; }
.chapter.active { display: block; }
main.full-book-mode .chapter { display: block; margin-bottom: 2rem; scroll-margin-top: 94px; }
main.full-book-mode .chap-footer { display: none; }

.card {
  background: #ffffff;
  border: 1px solid var(--cit-border);
  border-radius: 0.85rem;
  padding: 1.6rem 1.75rem;
  margin-bottom: 1.25rem;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
  width: 100%;
  min-width: 0;
  overflow-x: clip;
}
.sec-kicker {
  font-size: 0.69rem;
  font-weight: 700;
  color: var(--cit-navy);
  text-transform: uppercase;
  letter-spacing: 0.09em;
  margin-bottom: 0.25rem;
}
.card h2 {
  margin: 0 0 0.85rem 0;
  font-size: 1.38rem;
  color: var(--cit-ink);
  padding-bottom: 0.75rem;
  border-bottom: 1px solid var(--cit-border);
  line-height: 1.25;
}
.card h3 {
  margin: 1.65rem 0 0.55rem 0;
  font-size: 1.04rem;
  color: var(--cit-navy);
  border-bottom: 1px solid #f1f5f9;
  padding-bottom: 0.3rem;
}

.kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr)); gap: 0.8rem; margin: 1.1rem 0; }
.kpi {
  background: var(--cit-surface-alt);
  border: 1px solid var(--cit-border);
  border-top: 2px solid var(--cit-navy);
  border-radius: 0.55rem;
  padding: 0.85rem 1rem;
}
.kpi-label { font-size: 0.71rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--cit-subtle); font-weight: 600; }
.kpi-val { font-size: 1.44rem; font-weight: 700; color: var(--cit-ink); margin: 0.15rem 0; font-family: var(--cit-font-mono); }
.kpi-sub { font-size: 0.75rem; color: var(--cit-muted); }

.callout {
  background: var(--cit-surface-alt);
  border-left: 3px solid var(--cit-navy);
  border-radius: 0.35rem;
  padding: 0.85rem 1.05rem;
  margin: 1rem 0;
  font-size: 0.89rem;
  width: 100%;
  max-width: 100%;
  min-width: 0;
  overflow-wrap: anywhere;
}

.eq-box {
  background: #f8fafc;
  border: 1px solid var(--cit-border);
  border-radius: 0.65rem;
  padding: 1rem 1.2rem;
  margin: 0.95rem 0;
  width: 100%;
  max-width: 100%;
  min-width: 0;
  overflow-x: auto;
}
.eq-title { font-size: 0.86rem; font-weight: 700; color: var(--cit-navy); margin-bottom: 0.35rem; }
.eq-plain { font-size: 0.85rem; color: var(--cit-secondary); margin-bottom: 0.45rem; width: 100%; }

/* Barra de control geoespacial y acustico: quiebre visual sobrio en pizarra oscura */
.map-toolbar {
  background: #1e293b;
  border: 1px solid #334155;
  border-top: 3px solid var(--cit-slate-accent);
  border-radius: 0.7rem;
  padding: 0.95rem 1.1rem;
  margin-bottom: 0.85rem;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.08);
}
.map-toolbar-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.65rem;
  margin-bottom: 0.75rem;
}
.quick-search {
  padding: 0.45rem 0.72rem; border: 1px solid #475569;
  border-radius: 0.45rem; font-size: 0.82rem; flex: 1 1 320px; width: 100%; min-width: 220px;
  background: #ffffff; color: var(--cit-ink);
}
.map-toolbar .link-quiet { color: #bae6fd; }
.map-toolbar .link-quiet:hover { color: #ffffff; }
.link-quiet {
  background: none;
  border: none;
  padding: 0;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--cit-navy);
  text-decoration: underline;
  text-underline-offset: 2px;
  cursor: pointer;
}
.link-quiet:hover { color: var(--cit-ink); }
.filter-bar {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.65rem 0.8rem;
  align-items: end;
}
.filter-bar label { display: flex; flex-direction: column; gap: 0.24rem; font-size: 0.72rem; font-weight: 600; color: #cbd5e1; min-width: 0; }
.filter-bar label.region-scope-lbl { color: #93c5fd; }
.filter-bar label.region-scope-lbl select { border-color: #60a5fa; background: #eff6ff; color: var(--cit-ink); font-weight: 700; }
.filter-bar select { width: 100%; min-width: 0; padding: 0.42rem 0.52rem; border: 1px solid #475569; border-radius: 0.4rem; font-size: 0.79rem; background: #ffffff; color: var(--cit-ink); }
@media (max-width: 980px) {
  .filter-bar { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 560px) {
  .filter-bar { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.45rem 0.55rem; }
  .filter-bar select { font-size: 0.74rem; padding: 0.36rem 0.4rem; }
}

.map-legend {
  display: flex; flex-wrap: wrap; gap: 0.85rem; align-items: center;
  font-size: 0.75rem; color: var(--cit-muted); margin-top: 0.55rem;
}
.dot { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 0.3rem; vertical-align: middle; }

.map-workspace > *, .chart-grid > *, .place-visual-grid > *, .guide-grid > *, .kpi-grid > *, .home-cards-grid > *, .visor-stage-grid > * { min-width: 0; max-width: 100%; }
#bioMap { width: 100%; max-width: 100%; height: 635px; min-height: 500px; border-radius: 0.75rem; border: 1px solid var(--cit-border-strong); background: #e2e8f0; }

.audio-panel {
  border: 1px solid var(--cit-border);
  border-radius: 0.65rem;
  background: var(--cit-surface-alt);
  padding: 0.75rem;
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
  min-width: 0;
  max-width: 100%;
  overflow: hidden;
}
.audio-card { background: #ffffff; border: 1px solid var(--cit-border); border-radius: 0.55rem; padding: 0.85rem 0.95rem; flex-shrink: 0; min-width: 0; max-width: 100%; overflow-wrap: anywhere; }
#audioPlayer { width: 100%; min-width: 0; max-width: 100%; display: block; }
.meta-codes { font-family: var(--cit-font-mono); font-size: 0.73rem; color: var(--cit-secondary); margin: 0.35rem 0; }
.fmt-tag { font-family: var(--cit-font-mono); font-size: 0.71rem; font-weight: 700; color: var(--cit-muted); flex-shrink: 0; }

.audio-list-wrap { display: flex; flex-direction: column; min-height: 0; min-width: 0; flex: 1; }
.audio-list { overflow-y: auto; flex: 1; min-height: 120px; max-height: 315px; min-width: 0; border: 1px solid var(--cit-border); border-radius: 0.5rem; background: #ffffff; }
.audio-list-item {
  width: 100%; min-width: 0; max-width: 100%; text-align: left; border: none; border-bottom: 1px solid var(--cit-border);
  background: #ffffff; padding: 0.48rem 0.65rem; cursor: pointer;
  display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; font-size: 0.77rem;
}
.audio-list-item > span:first-child { min-width: 0; overflow-wrap: anywhere; }
.audio-list-item:hover { background: #f1f5f9; }
.audio-list-item.selected { background: #eff6ff; border-left: 3px solid var(--cit-navy); }

.place-visual-section {
  margin-top: 1.1rem;
  padding: 1rem 1.05rem;
  background: #eae5db;
  border: 1px solid #d4cec3;
  border-radius: 0.82rem;
  width: 100%;
}
.place-visual-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr));
  gap: 1rem;
  margin-top: 0;
  width: 100%;
}
.visual-card {
  background: #ffffff;
  border: 1px solid #d4cec3;
  border-top: 4px solid #475569;
  border-radius: 0.68rem;
  padding: 0.92rem 1rem;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05);
}
.visual-card.visual-card-photo { border-top-color: #0284c7; }
.visual-card.visual-card-place { border-top-color: #15803d; }
.visual-card.visual-card-sat { border-top-color: #475569; }
.visual-card h4 { margin: 0 0 0.55rem 0; font-size: 0.82rem; color: var(--cit-navy); text-transform: uppercase; letter-spacing: 0.03em; }
.place-thumb { width: 100%; height: 205px; object-fit: cover; border-radius: 0.5rem; border: 1px solid var(--cit-border); display: block; }
#miniSatMap { width: 100%; height: 205px; border-radius: 0.5rem; border: 1px solid var(--cit-border-strong); background: #cbd5e1; }

.table-wrap {
  width: 100%;
  max-width: 100%;
  max-height: 400px;
  overflow: auto;
  -webkit-overflow-scrolling: touch;
  border: 1px solid var(--cit-border);
  border-radius: 0.65rem;
  margin: 0.65rem 0 1.1rem 0;
  scrollbar-width: thin;
  scrollbar-color: var(--cit-slate-accent) var(--cit-surface-alt);
}
table { width: 100%; border-collapse: collapse; font-size: 0.81rem; }
th { background: var(--cit-surface-alt); color: var(--cit-secondary); text-align: left; padding: 0.58rem 0.75rem; border-bottom: 1px solid var(--cit-border-strong); font-weight: 700; white-space: nowrap; }
.table-wrap thead th {
  position: sticky;
  top: 0;
  z-index: 2;
  background: var(--cit-surface-alt);
  box-shadow: inset 0 -1px 0 var(--cit-border-strong);
}
td { padding: 0.5rem 0.75rem; border-bottom: 1px solid var(--cit-border); vertical-align: top; }
tr:hover td { background: #f8fafc; }

.chart-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 1rem; margin: 0.85rem 0; width: 100%; }
.chart-box { min-height: 350px; width: 100%; max-width: 100%; overflow: hidden; }
.fig-caption { font-size: 0.77rem; color: var(--cit-subtle); margin-top: 0.25rem; }
.plate-wrap {
  width: 100%;
  max-width: 100%;
  margin: 1.2rem 0;
  padding: 0.95rem 1.05rem;
  background: var(--cit-surface-alt);
  border: 1px solid var(--cit-border);
  border-radius: 0.55rem;
}
.plate-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.65rem;
}
.plate-title { font-size: 0.84rem; font-weight: 700; color: var(--cit-navy); }
.plate-scroll {
  width: 100%;
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  background: #ffffff;
  border: 1px solid var(--cit-border);
  border-radius: 0.45rem;
  cursor: zoom-in;
}
.plate-scroll svg { width: 100%; min-width: 620px; height: auto; display: block; }
.plate-wrap figcaption { font-size: 0.8rem; color: var(--cit-muted); margin-top: 0.6rem; line-height: 1.5; }

.plate-modal {
  position: fixed;
  inset: 0;
  z-index: 2500;
  background: rgba(15, 23, 42, 0.86);
  display: none;
  flex-direction: column;
  padding: 1rem;
}
.plate-modal.open { display: flex; }
.plate-modal-bar {
  max-width: 1360px;
  width: 100%;
  margin: 0 auto 0.65rem auto;
  background: #ffffff;
  border-radius: 0.55rem;
  padding: 0.55rem 0.9rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
}
.plate-modal-controls { display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem; }
.plate-zoom-label { font-family: var(--cit-font-mono); font-size: 0.78rem; font-weight: 700; color: var(--cit-ink); min-width: 3.3rem; text-align: center; }
.plate-modal-stage {
  max-width: 1360px;
  width: 100%;
  flex: 1;
  min-height: 0;
  margin: 0 auto;
  background: #ffffff;
  border-radius: 0.6rem;
  overflow: auto;
  padding: 1rem;
  display: flex;
  align-items: flex-start;
  justify-content: center;
}
#plateModalCanvas svg { display: block; height: auto; }

.bib-list { list-style: none; padding-left: 0; margin: 0.65rem 0; max-width: none; width: 100%; }
.bib-item {
  padding: 0.6rem 0.75rem 0.6rem 2rem;
  text-indent: -1.4rem;
  border-bottom: 1px solid #f1f5f9;
  font-size: 0.87rem;
  line-height: 1.55;
  overflow-wrap: anywhere;
}
.bib-item:target { background: #eff6ff; border-radius: 0.4rem; }

.chap-footer { display: flex; justify-content: space-between; align-items: center; gap: 1rem; margin-top: 1rem; flex-wrap: wrap; }
.toast { position: fixed; bottom: 4.1rem; right: 1rem; background: var(--cit-ink); color: #ffffff; padding: 0.6rem 1rem; border-radius: 0.5rem; font-size: 0.8rem; z-index: 2100; display: none; }
.scroll-top-btn {
  position: fixed;
  right: 1rem;
  bottom: 1rem;
  z-index: 1600;
  background: var(--cit-navy);
  color: #ffffff;
  border: 1px solid #1e3a5f;
  border-radius: 999px;
  padding: 0.52rem 0.92rem;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(15, 23, 42, 0.2);
  opacity: 0;
  pointer-events: none;
  transform: translateY(8px);
  transition: opacity 0.18s ease, transform 0.18s ease, background 0.15s ease;
  touch-action: manipulation;
}
.scroll-top-btn.visible { opacity: 1; pointer-events: auto; transform: translateY(0); }
.scroll-top-btn:hover { background: var(--cit-navy-dark); }
.ide-footer { background: #0f172a; color: #cbd5e1; padding: 1.5rem; margin-top: 2rem; font-size: 0.78rem; }
.ide-footer a { color: #f8fafc; text-decoration: underline; text-underline-offset: 2px; }
.ide-footer-inner { max-width: 1620px; margin: 0 auto; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 1rem; }

@media (max-width: 1120px) {
  .visor-stage-grid { grid-template-columns: minmax(0, 1fr); }
  .visor-secondary-grid { grid-template-columns: minmax(0, 1fr); }
  .visor-map-box #bioMap { height: 420px; min-height: 340px; }
}
@media (max-width: 1024px) {
  .ide-header-inner { padding: 0.6rem 1rem; gap: 0.5rem 0.75rem; }
  .home-hero-inner { grid-template-columns: minmax(0, 1fr); padding: 1.5rem 1rem; }
  .home-cards-grid { grid-template-columns: minmax(0, 1fr); }
  .visor-shell { padding: 0.85rem 0.85rem 1.5rem 0.85rem; }
  .book-shell { grid-template-columns: minmax(0, 1fr); padding: 1rem; gap: 1rem; }
  .toc-aside { display: none; }
  .mobile-toc { display: block; background: #ffffff; border: 1px solid var(--cit-border); border-radius: 0.75rem; padding: 0.8rem 1rem; }
  .card { padding: 1.2rem 1.25rem; }
  .audio-panel { height: auto; max-height: none; }
  .audio-list { max-height: 220px; }
}
@media (max-width: 640px) {
  .ide-brand { flex-wrap: wrap; gap: 0.25rem 0.6rem; }
  .ide-brand-divider { display: none; }
  .ide-brand-title { white-space: normal; font-size: 0.84rem; line-height: 1.25; flex: 1 1 100%; }
  .app-tabs { width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.35rem; }
  .app-tab-btn { text-align: center; padding: 0.45rem 0.42rem; font-size: 0.76rem; min-height: 36px; }
  .editorial-hero { padding: 1.1rem 0.9rem; }
  .visor-hero-inner { padding: 1rem; }
  .home-body { padding: 0.9rem; }
  .visor-shell { padding: 0.65rem; }
  .visor-card { padding: 0.75rem; }
  .book-shell { padding: 0.7rem; }
  .card { padding: 0.95rem 0.85rem; border-radius: 0.65rem; }
  .kpi-grid { grid-template-columns: repeat(auto-fit, minmax(135px, 1fr)); }
  .place-visual-grid { grid-template-columns: minmax(0, 1fr); }
  .visor-map-box #bioMap, #bioMap { height: 340px; min-height: 280px; }
  .chart-box { min-height: 295px; }
  .table-wrap { max-height: 340px; }
  .hero-actions { width: 100%; }
}
@media print {
  .ide-header, .toc-aside, .mobile-toc, .no-print, .chap-footer, #tab-inicio, #tab-visor, #tab-galeria, .home-bg-stack, .home-scrim { display: none !important; }
  #tab-libro { display: block !important; }
  .editorial-hero { background: #ffffff !important; color: #0f172a !important; border-bottom: 1px solid #cbd5e1 !important; }
  .editorial-hero h1, .editorial-hero strong, .editorial-hero p, .author-line, .author-line a, .breadcrumb, .breadcrumb strong { color: #0f172a !important; }
  .chapter { display: block !important; page-break-after: always; }
  .table-wrap { max-height: none !important; overflow: visible !important; }
  body { background: #ffffff; }
}

/* Carrusel geografico, insignias taxonómicas, estacion espectral y piloto ciudadano */
.origin-pill {
  display: inline-flex;
  align-items: center;
  padding: 0.14rem 0.48rem;
  border-radius: 999px;
  font-size: 0.69rem;
  font-weight: 700;
  letter-spacing: 0.02em;
  border: 1px solid transparent;
  vertical-align: middle;
}
.origin-endemic { background: #ecfdf5; color: #065f46; border-color: #a7f3d0; }
.origin-native { background: #eff6ff; color: #1e40af; border-color: #bfdbfe; }
.origin-introduced { background: #fff7ed; color: #9a3412; border-color: #fed7aa; }
.origin-geofonia { background: #f1f5f9; color: #334155; border-color: #cbd5e1; }
.origin-iucn { background: #fefce8; color: #854d0e; border-color: #fde68a; font-family: var(--cit-font-mono); }

.carousel-section {
  margin: 1rem 0 1.25rem 0;
  padding: 0.85rem 0.95rem;
  background: var(--cit-surface-alt);
  border: 1px solid var(--cit-border);
  border-radius: 0.75rem;
  width: 100%;
  max-width: 100%;
}
.carousel-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.6rem;
  margin-bottom: 0.65rem;
}
.carousel-nav { display: flex; gap: 0.35rem; align-items: center; }
.carousel-nav button {
  border: 1px solid var(--cit-border-strong);
  background: #ffffff;
  color: var(--cit-ink);
  border-radius: 0.45rem;
  width: 30px;
  height: 30px;
  cursor: pointer;
  font-size: 1rem;
  line-height: 1;
}
.carousel-nav button:hover { background: #eff6ff; border-color: var(--cit-navy); }
.carousel-track {
  display: flex;
  gap: 0.75rem;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  scroll-snap-type: x mandatory;
  padding-bottom: 0.4rem;
  scrollbar-width: thin;
  scrollbar-color: var(--cit-slate-accent) #e2e8f0;
}
.carousel-card {
  flex: 0 0 258px;
  max-width: 82vw;
  scroll-snap-align: start;
  background: #ffffff;
  border: 1px solid var(--cit-border);
  border-top: 3px solid var(--eco-color, #003865);
  border-radius: 0.6rem;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.carousel-track.gallery-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.95rem;
  overflow-x: visible;
  padding-bottom: 0;
}
.carousel-track.gallery-grid .carousel-card {
  flex: none;
  width: 100%;
  max-width: 100%;
}
.gal-control-dock {
  background: #1e293b;
  color: #f8fafc;
  border: 1px solid #334155;
  border-radius: 0.82rem;
  padding: 0.95rem 1.05rem;
  margin-bottom: 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}
.gal-filter-rows {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.6rem 0.85rem;
}
.gal-pill-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.38rem;
  align-items: center;
}
.gal-pill {
  border: 1px solid #475569;
  background: rgba(15, 23, 42, 0.72);
  color: #e2e8f0;
  border-radius: 999px;
  min-height: 33px;
  padding: 0.32rem 0.76rem;
  font-size: 0.75rem;
  font-weight: 600;
  cursor: pointer;
  touch-action: manipulation;
  transition: background 0.14s ease, border-color 0.14s ease;
}
.gal-pill:hover { background: #334155; border-color: #93c5fd; color: #ffffff; }
.gal-pill.active { background: #0284c7; border-color: #7dd3fc; color: #ffffff; font-weight: 700; }
.gal-player-bar {
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 0.72rem;
  padding: 0.82rem 0.95rem;
  display: grid;
  grid-template-columns: auto minmax(0, 1.3fr) minmax(240px, 1fr) auto;
  gap: 0.75rem 1rem;
  align-items: center;
}
.gal-player-thumb {
  width: 68px;
  height: 54px;
  object-fit: cover;
  border-radius: 0.45rem;
  border: 1px solid #475569;
  background: #1e293b;
}
.gal-player-bands {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.28rem 0.65rem;
  margin-top: 0.42rem;
  font-size: 0.68rem;
}
.gal-player-controls { display: flex; flex-wrap: wrap; gap: 0.4rem; align-items: center; }
.gal-player-bar .btn { min-height: 34px; }
.btn:disabled { opacity: 0.48; cursor: not-allowed; pointer-events: none; }
@media (max-width: 640px) {
  #galBarTitle { white-space: normal !important; }
}
.gal-grid-band {
  background: #e3ecf7;
  border: 1px solid #c3d3e8;
  border-radius: 0.85rem;
  padding: 1rem 1.05rem;
}
.carousel-card.active-card {
  box-shadow: 0 0 0 2px #0284c7, 0 8px 20px rgba(0, 56, 101, 0.14);
  border-color: #0284c7;
}
.carousel-card .btn { min-height: 34px; }
@media (max-width: 1080px) {
  .carousel-track.gallery-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .gal-player-bar { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 640px) {
  .carousel-track.gallery-grid { grid-template-columns: minmax(0, 1fr); }
  .gal-player-thumb { display: none; }
}
.carousel-card[data-eco="cordillera"] { --eco-color: #1e3a5f; }
.carousel-card[data-eco="esclerofilo"] { --eco-color: #15803d; }
.carousel-card[data-eco="humedal"], .carousel-card[data-eco="hidrologia"] { --eco-color: #0f766e; }
.carousel-card[data-eco="lluvia"] { --eco-color: #1d4ed8; }
.carousel-card[data-eco="viento"] { --eco-color: #475569; }
.carousel-card[data-eco="litoral"] { --eco-color: #0369a1; }
.carousel-card[data-eco="urbano"] { --eco-color: #b45309; }
.carousel-card[data-eco="norte"] { --eco-color: #c2410c; }
.carousel-card[data-eco="bosque_sur"] { --eco-color: #047857; }
.carousel-card[data-eco="austral"] { --eco-color: #0284c7; }
.carousel-thumb {
  width: 100%;
  height: 118px;
  object-fit: cover;
  background: #e2e8f0;
  display: block;
}
.carousel-thumb-empty {
  width: 100%;
  height: 118px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
  color: #475569;
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
  padding: 0.6rem;
  text-align: center;
}
.carousel-body { padding: 0.65rem 0.72rem; display: flex; flex-direction: column; gap: 0.3rem; flex: 1; }
.carousel-eyebrow { font-size: 0.67rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--eco-color, #003865); }
.carousel-title { font-size: 0.84rem; font-weight: 700; color: var(--cit-ink); line-height: 1.28; }
.carousel-sub { font-size: 0.73rem; color: var(--cit-muted); line-height: 1.32; }
.carousel-metrics { font-family: var(--cit-font-mono); font-size: 0.69rem; color: var(--cit-secondary); margin-top: auto; padding-top: 0.25rem; }
.carousel-actions { display: flex; gap: 0.45rem; padding: 0 0.72rem 0.65rem 0.72rem; align-items: center; flex-wrap: wrap; }

.spec-station {
  margin-top: 0.72rem;
  padding: 0.68rem 0.72rem;
  background: #0f172a;
  color: #e2e8f0;
  border-radius: 0.55rem;
  border: 1px solid #334155;
}
.spec-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.4rem;
  margin-bottom: 0.45rem;
  font-size: 0.72rem;
}
.spec-mode-group { display: inline-flex; gap: 0.25rem; }
.spec-mode-btn {
  border: 1px solid #475569;
  background: transparent;
  color: #cbd5e1;
  font-size: 0.67rem;
  padding: 0.18rem 0.45rem;
  border-radius: 0.3rem;
  cursor: pointer;
}
.spec-mode-btn.active { background: #1e293b; color: #ffffff; border-color: #93c5fd; font-weight: 700; }
.spec-grid-outer {
  display: flex;
  align-items: stretch;
  gap: 0.38rem;
  width: 100%;
}
.spec-y-axis {
  position: relative;
  width: 44px;
  flex-shrink: 0;
  font-family: var(--cit-font-mono);
  font-size: 0.65rem;
  color: #94a3b8;
  user-select: none;
}
.spec-y-tick {
  position: absolute;
  right: 0;
  transform: translateY(-50%);
  white-space: nowrap;
  line-height: 1;
}
.spec-canvas-col { flex: 1; min-width: 0; }
.spec-canvas-wrap {
  position: relative;
  width: 100%;
  background: #020617;
  border: 1px solid #1e293b;
  border-radius: 0.35rem;
  overflow: hidden;
}
#specCanvas { width: 100%; height: 168px; display: block; cursor: crosshair; touch-action: pan-y; }
.spec-time-axis {
  display: flex;
  justify-content: space-between;
  font-family: var(--cit-font-mono);
  font-size: 0.64rem;
  color: #94a3b8;
  margin-top: 0.22rem;
}
.spec-hover-readout {
  font-family: var(--cit-font-mono);
  font-size: 0.68rem;
  color: #cbd5e1;
  margin-top: 0.32rem;
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.35rem;
}
.spec-bands {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 0.36rem;
  margin-top: 0.55rem;
  font-size: 0.71rem;
}
.spec-station.spec-fullscreen .spec-bands {
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.42rem 0.85rem;
}
.band-row-top { display: flex; justify-content: space-between; align-items: baseline; gap: 0.5rem; color: #cbd5e1; margin-bottom: 0.14rem; }
.band-row-top strong { white-space: nowrap; flex-shrink: 0; }
.band-bar-bg { width: 100%; height: 5px; background: #1e293b; border-radius: 99px; overflow: hidden; }
.band-bar-fill { height: 100%; border-radius: 99px; transition: width 0.25s ease; }

.pilot-submit-box {
  margin-top: 1.25rem;
  border: 1px solid var(--cit-border-strong);
  border-radius: 0.65rem;
  background: var(--cit-surface-alt);
  padding: 0.85rem 1rem;
}
.pilot-submit-box summary {
  cursor: pointer;
  font-weight: 700;
  color: var(--cit-navy);
  font-size: 0.94rem;
}
.pilot-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 290px), 1fr));
  gap: 1rem;
  margin-top: 0.85rem;
}
#citizenMap { width: 100%; height: 245px; border-radius: 0.5rem; border: 1px solid var(--cit-border-strong); }
#liveSpecCanvas { width: 100%; height: 120px; border-radius: 0.4rem; background: #020617; border: 1px solid #334155; display: block; margin-top: 0.45rem; }
.pilot-form-fields label { display: block; font-size: 0.77rem; font-weight: 600; color: var(--cit-secondary); margin-top: 0.5rem; }
.pilot-form-fields input, .pilot-form-fields select, .pilot-form-fields textarea {
  width: 100%;
  margin-top: 0.2rem;
  padding: 0.42rem 0.55rem;
  border: 1px solid var(--cit-border-strong);
  border-radius: 0.4rem;
  font-size: 0.82rem;
  background: #ffffff;
  font-family: inherit;
}
@media (max-width: 640px) {
  .spec-bands { grid-template-columns: minmax(0, 1fr); gap: 0.42rem; }
  #specCanvas { height: 190px; }
  .spec-y-axis { width: 38px; font-size: 0.62rem; }
  .spec-mode-btn { padding: 0.34rem 0.55rem; font-size: 0.72rem; }
}
.map-section-block {
  margin-top: 1.45rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--cit-border);
}
.map-section-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: baseline;
  gap: 0.45rem 1rem;
  margin-bottom: 0.75rem;
}
.map-section-head h3 { margin: 0; font-size: 1rem; color: var(--cit-navy); }

.table-export-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.6rem;
  flex-wrap: wrap;
  margin: 0.55rem 0 0.28rem 0;
}
.table-export-meta { font-size: 0.75rem; color: var(--cit-subtle); }
.btn-xls {
  border: 1px solid #cbd5e1;
  background: #ffffff;
  color: #065f46;
  padding: 0.3rem 0.65rem;
  border-radius: 0.4rem;
  font-size: 0.75rem;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.3rem;
  touch-action: manipulation;
  transition: background 0.15s ease, border-color 0.15s ease;
}
.btn-xls:hover { background: #ecfdf5; border-color: #059669; }

.map-quick-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.45rem 0.6rem;
  background: var(--cit-surface-alt);
  border: 1px solid var(--cit-border);
  border-radius: 0.6rem;
  padding: 0.45rem 0.65rem;
  margin-bottom: 0.7rem;
}
.map-quick-group { display: flex; flex-wrap: wrap; align-items: center; gap: 0.38rem 0.45rem; }
.map-quick-group:last-child { flex-shrink: 0; }
.map-quick-group label.base-sel-lbl {
  display: inline-flex;
  align-items: center;
  gap: 0.3rem;
  font-size: 0.74rem;
  font-weight: 700;
  color: var(--cit-navy);
}
.map-quick-group select {
  padding: 0.26rem 0.45rem;
  border: 1px solid var(--cit-border-strong);
  border-radius: 0.38rem;
  font-size: 0.75rem;
  background: #ffffff;
  color: var(--cit-ink);
}
.layer-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.28rem;
  min-height: 32px;
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--cit-secondary);
  background: #ffffff;
  border: 1px solid var(--cit-border-strong);
  border-radius: 999px;
  padding: 0.22rem 0.56rem;
  cursor: pointer;
  user-select: none;
  touch-action: manipulation;
  white-space: nowrap;
  transition: background 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}
.layer-chip:hover { background: #f1f5f9; border-color: #94a3b8; }
.layer-chip:has(input:checked) { background: #eff6ff; border-color: #0284c7; color: var(--cit-navy); }
.layer-chip input { margin: 0; accent-color: var(--cit-navy); }
.map-stage-shell.map-fullscreen {
  position: fixed;
  inset: 0;
  z-index: 2600;
  background: #f8fafc;
  padding: 0.7rem;
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
  overflow: hidden;
}
.map-stage-shell.map-fullscreen .visor-stage-grid {
  flex: 1;
  min-height: 0;
  grid-template-columns: minmax(0, 1fr);
}
.map-stage-shell.map-fullscreen .visor-spec-col,
.map-stage-shell.map-fullscreen .visor-secondary-grid { display: none; }
.map-stage-shell.map-fullscreen .visor-map-col,
.map-stage-shell.map-fullscreen .visor-map-box {
  height: 100%;
  min-height: 0;
  display: flex;
  flex-direction: column;
}
.map-stage-shell.map-fullscreen #bioMap { flex: 1; height: auto; min-height: 0; }
.fs-mini-bar { display: none; }
.map-stage-shell.map-fullscreen .fs-mini-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  background: #ffffff;
  border: 1px solid var(--cit-border-strong);
  border-radius: 0.55rem;
  padding: 0.45rem 0.75rem;
  font-size: 0.78rem;
}
.colocated-bar {
  display: none;
  margin-top: 0.55rem;
  padding: 0.5rem 0.6rem;
  background: #eff6ff;
  border: 1px solid #bfdbfe;
  border-radius: 0.45rem;
  font-size: 0.75rem;
  color: #1e3a8a;
}
.colocated-bar.active { display: block; }
.colocated-controls { display: flex; flex-wrap: wrap; align-items: center; gap: 0.35rem; margin-top: 0.32rem; }
.colocated-controls select {
  flex: 1 1 180px;
  min-width: 0;
  padding: 0.28rem 0.42rem;
  border: 1px solid #93c5fd;
  border-radius: 0.35rem;
  background: #ffffff;
  font-size: 0.75rem;
  color: var(--cit-ink);
}
.map-popup-multi { min-width: 225px; max-width: 280px; font-family: var(--cit-font-sans); }
.map-popup-head { font-size: 0.77rem; font-weight: 700; color: #003865; margin-bottom: 0.35rem; border-bottom: 1px solid #e2e8f0; padding-bottom: 0.25rem; }
.map-popup-list { max-height: 195px; overflow-y: auto; display: flex; flex-direction: column; gap: 0.32rem; -webkit-overflow-scrolling: touch; }
.map-popup-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.45rem;
  padding: 0.34rem 0.42rem;
  border: 1px solid #e2e8f0;
  border-radius: 0.38rem;
  background: #f8fafc;
}
.map-popup-row.is-active { background: #eff6ff; border-color: #003865; }
.map-popup-btn {
  border: 1px solid #003865;
  background: #003865;
  color: #ffffff;
  border-radius: 0.35rem;
  padding: 0.34rem 0.55rem;
  font-size: 0.72rem;
  font-weight: 700;
  cursor: pointer;
  flex-shrink: 0;
  touch-action: manipulation;
}
.map-legend.collapsed { display: none; }
.info-help-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.25rem;
  min-width: 22px;
  height: 22px;
  padding: 0 0.42rem;
  border-radius: 999px;
  border: 1px solid #cbd5e1;
  background: #f8fafc;
  color: #003865;
  font-size: 0.72rem;
  font-weight: 700;
  cursor: pointer;
  line-height: 1;
  vertical-align: middle;
  touch-action: manipulation;
  transition: background 0.15s ease, border-color 0.15s ease;
}
.info-help-btn:hover { background: #e0f2fe; border-color: #0284c7; }
.info-help-btn-dark {
  background: rgba(30, 41, 59, 0.85);
  border-color: #475569;
  color: #bae6fd;
}
.info-help-btn-dark:hover { background: #1e293b; border-color: #38bdf8; color: #ffffff; }
.info-modal {
  position: fixed;
  inset: 0;
  z-index: 3200;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  background: rgba(15, 23, 42, 0.68);
  backdrop-filter: blur(3px);
}
.info-modal.open { display: flex; }
.info-modal-card {
  width: min(540px, 100%);
  max-height: 85vh;
  overflow-y: auto;
  background: #ffffff;
  border: 1px solid var(--cit-border-strong);
  border-radius: 0.85rem;
  box-shadow: 0 24px 48px rgba(15, 23, 42, 0.28);
  padding: 1.15rem 1.25rem;
}
.info-modal-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.75rem;
  padding-bottom: 0.65rem;
  border-bottom: 1px solid var(--cit-border);
  margin-bottom: 0.75rem;
}
.info-modal-head h3 {
  margin: 0;
  font-size: 1rem;
  color: var(--cit-navy);
  font-family: var(--cit-font-serif);
}
.info-modal-body {
  font-size: 0.86rem;
  line-height: 1.6;
  color: #1e293b;
}
.info-modal-body p { margin: 0 0 0.65rem 0; }
.info-modal-body ul { margin: 0.35rem 0 0.65rem 1.15rem; padding: 0; }
.info-modal-body li { margin-bottom: 0.35rem; }
"""


INDEX_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="author" content="John Treimun Ríos" />
  <meta name="description" content="Monografía metodológica y observatorio bioacústico territorial georreferenciado de Chile ({{YEAR_SPAN_CL}}), por {{AUTHOR_NAME}}." />
  <meta property="og:type" content="article" />
  <meta property="og:locale" content="es_CL" />
  <meta property="og:title" content="Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral" />
  <meta property="og:description" content="Plataforma científica abierta y monografía digital sobre {{TOTAL_CHILE}} registros bioacústicos georreferenciados en Chile ({{YEAR_SPAN_CL}}), homologación Catalogue of Life y SIB-SBAP, brechas SINAP y {{N_SPEC}} espectrogramas STFT, por {{AUTHOR_NAME}}." />
  <meta name="citation_title" content="Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral" />
  <meta name="citation_author" content="Treimun Ríos, John" />
  <meta name="citation_author_orcid" content="{{ORCID}}" />
  <meta name="citation_publication_date" content="{{RELEASE_YEAR}}" />
  <meta name="citation_language" content="es" />
  <meta name="citation_doi" content="{{DOI_CONCEPT}}" />
  <title>Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}})</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Roboto:wght@400;500;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
  <link rel="stylesheet" href="https://unpkg.com/leaflet.markercluster@1.5.3/dist/MarkerCluster.css" />
  <link rel="stylesheet" href="https://unpkg.com/leaflet.markercluster@1.5.3/dist/MarkerCluster.Default.css" />
  <style>
/* __BIOFONIA_INLINE_CSS__ */
  </style>
</head>
<body>
  <a class="sr-only" href="#main-content">Ir al contenido principal</a>

  <!-- Encabezado institucional fijo con navegación de 4 pestañas -->
  <header class="ide-header" role="banner">
    <div class="ide-header-inner">
      <div class="ide-brand">
        <span class="ide-wordmark">OBSERVATORIO BIOACÚSTICO · CHILE</span>
        <span class="ide-brand-divider" aria-hidden="true"></span>
        <span class="ide-brand-title">Investigación Territorial Aplicada</span>
      </div>
      <nav class="app-tabs no-print" aria-label="Navegación principal del observatorio">
        <button class="app-tab-btn active" data-vista="inicio" onclick="irAVista('inicio')" type="button">Inicio</button>
        <button class="app-tab-btn" data-vista="visor" onclick="irAVista('visor')" type="button">Visor y Espectro</button>
        <button class="app-tab-btn" data-vista="galeria" onclick="irAVista('galeria')" type="button">Galería Sonora</button>
        <button class="app-tab-btn" data-vista="libro" onclick="irAVista('libro')" type="button">Libro Digital</button>
      </nav>
    </div>
  </header>

  <!-- PESTAÑA 1: INICIO VISUAL Y BIOACUSTICO -->
  <section class="app-view active" id="tab-inicio" aria-label="Portada del Observatorio Bioacústico">
    <div class="home-hero">
      <div class="home-bg-stack" id="homeBgStack" aria-hidden="true"></div>
      <div class="home-scrim" aria-hidden="true"></div>
      <div class="home-hero-inner">
        <div>
          <span class="home-kicker">Cartografía Sonora y Ecología Acústica · {{YEAR_SPAN_CL}}</span>
          <h1>Escuchar el territorio de Chile desde sus ecosistemas y áreas protegidas</h1>
          <p class="home-lead">
            Plataforma científica abierta que integra <strong>{{TOTAL_CHILE}} grabaciones georreferenciadas</strong> a lo largo de las <strong>{{N_REGIONES}} regiones</strong> y <strong>{{N_COMUNAS}} comunas</strong> del país, homologadas con catálogos taxonómicos oficiales y nacionales, junto a <strong>{{N_SPEC}} espectrogramas acústicos reales</strong> y la evaluación de las <strong>{{SINAP_TOTAL}} unidades del SINAP</strong>.
          </p>
          <div class="home-cta-row no-print">
            <button class="home-cta-primary" id="btnHomeOpenVisor" type="button" onclick="irAVista('visor')">Explorar Visor y Espectro →</button>
            <button class="home-cta-secondary" id="btnHomeOpenBook" type="button" onclick="irAVista('libro')">Leer Libro Digital (8 secciones)</button>
            <a class="home-cta-secondary" id="homeDoiLink" href="https://doi.org/{{DOI_CONCEPT}}" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">DOI · {{DOI_CONCEPT}} ↗</a>
          </div>
        </div>

        <aside class="home-sound-dock no-print" aria-label="Estación sonora destacada de portada">
          <div class="home-dock-head">
            <span id="homeDockLabel">Paisaje sonoro · {{N_HOME_SCENES}} estaciones (5 macrozonas)</span>
            <span id="homeSceneCoords" class="mono">—</span>
          </div>
          <div class="home-dock-title" id="homeSceneTitle">Cargando estación sonora...</div>
          <div class="home-dock-sub" id="homeSceneSub">—</div>
          <div class="home-mz-pills" id="homeScenePills"></div>
          <audio id="homeAudioPlayer" preload="auto"></audio>
          <div class="home-dock-bars" id="homeSceneBands"></div>
          <div id="homeAudioStatus" style="font-size:0.71rem; color:#93c5fd; margin-top:0.55rem; min-height:1.1em;">🔊 Paisaje sonoro activado por defecto · Conectando audio...</div>
          <div class="home-dock-actions">
            <button class="btn btn-navy" id="homePlayBtn" type="button" onclick="toggleHomeAudio()">⏸ Pausar paisaje</button>
            <button class="btn" id="homeNextBtn" type="button" onclick="stepHomeScene(true)" title="Pasar al siguiente paisaje sonoro ({{N_HOME_SCENES}} disponibles en 5 macrozonas)">⏭ Otro sonido</button>
            <button class="btn" type="button" onclick="openHomeSceneInVisor()">⌖ Ver en el Visor</button>
          </div>
        </aside>
      </div>
    </div>

    <div class="home-body">
      <div class="kpi-grid" id="homeKpiGrid"></div>

      <div class="home-cards-grid">
        <article class="home-entry-card">
          <div>
            <h3>1. Mapa Territorial y Analizador Espectral</h3>
            <p>
              Explore en paralelo el mapa interactivo nacional ({{N_REGIONES}} regiones, {{N_COMUNAS}} comunas y {{SINAP_TOTAL}} áreas protegidas con brechas de información) junto al analizador de frecuencias (0–12 kHz), su lectura ecológica por vegetación y la ampliación independiente de ambos paneles.
            </p>
          </div>
          <div>
            <button class="btn btn-dark" type="button" onclick="irAVista('visor')">Abrir Visor y Espectro →</button>
          </div>
        </article>

        <article class="home-entry-card">
          <div>
            <h3>2. Galería Sonora por Ecosistemas ({{N_CAROUSEL}} estaciones)</h3>
            <p>
              Recorra de forma ágil {{N_CAROUSEL}} grabaciones curadas con fotografía de terreno, bandas espectrales por nicho ecológico y reproducción instantánea ordenada por macrozona sin depender del mapa.
            </p>
          </div>
          <div>
            <button class="btn btn-dark" id="btnHomeOpenGaleria" type="button" onclick="irAVista('galeria')">Explorar Galería Sonora →</button>
          </div>
        </article>

        <article class="home-entry-card">
          <div>
            <h3>3. Acceso rápido por Macrozona Bioclimática</h3>
            <p>
              Salte directamente al visor filtrado sobre cualquiera de las cinco macrozonas del país para comparar firmas acústicas desde el Altiplano hasta la Patagonia.
            </p>
          </div>
          <div class="home-mz-links no-print" id="homeMacroLinks">
            <button class="btn" type="button" onclick="jumpToVisorMacro('mz:Norte Grande')">Norte Grande ({{MZ_NG}})</button>
            <button class="btn" type="button" onclick="jumpToVisorMacro('mz:Norte Chico')">Norte Chico ({{MZ_NC}})</button>
            <button class="btn" type="button" onclick="jumpToVisorMacro('mz:Zona Central')">Zona Central ({{MZ_ZC}})</button>
            <button class="btn" type="button" onclick="jumpToVisorMacro('mz:Zona Sur')">Zona Sur ({{MZ_ZS}})</button>
            <button class="btn" type="button" onclick="jumpToVisorMacro('mz:Zona Austral')">Zona Austral ({{MZ_ZA}})</button>
          </div>
        </article>

        <article class="home-entry-card">
          <div>
            <h3>4. Libro Digital y Metodología Aplicada</h3>
            <p>
              Consulte la monografía completa en 8 capítulos (modo por secciones o libro completo): diagnóstico nacional, auditoría de calidad, formulación matemática, protocolo de monitoreo acústico pasivo y {{N_EXPORT_TABLES}} cuadros descargables a Excel.
            </p>
          </div>
          <div>
            <button class="btn" type="button" onclick="irAVista('libro')">Abrir Libro Digital →</button>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- PESTAÑA 2: VISOR NACIONAL Y ESPECTRO -->
  <section class="app-view" id="tab-visor" aria-label="Visor cartográfico nacional y espectrograma">
    <section class="visor-hero" aria-label="Presentación del Visor Nacional y Espectro">
      <div class="home-bg-stack" id="visorBgStack" aria-hidden="true"></div>
      <div class="home-scrim" aria-hidden="true"></div>
      <div class="visor-hero-inner">
        <div>
          <span class="home-kicker" style="margin-bottom:0.2rem;">Cartografía Sonora Nacional · Mapa y Analizador de Frecuencias</span>
          <h2>Visor territorial interactivo y análisis espectral sincronizado</h2>
          <p>
            Explore las <strong>{{N_REGIONES}} regiones</strong>, <strong>{{N_COMUNAS}} comunas</strong> y <strong>{{SINAP_TOTAL}} unidades del SINAP</strong> junto al analizador de frecuencias sonoras (<code>0–12 kHz</code>), lectura ecológica por piso vegetacional y comparación de paisajes sonoros en Chile.
          </p>
        </div>
        <button class="hero-scene-pill no-print" id="visorBgCaption" type="button" onclick="stepGalleryBackdrop()" title="Cambiar vista fotográfica de paisaje chileno">Paisaje · Cargando...</button>
      </div>
    </section>
    <div class="visor-shell">
      <div class="visor-card">
        <section id="mapWorkspaceBlock" aria-label="Visor territorial georreferenciado y espectro acústico">
          <div class="map-toolbar">
            <div class="map-toolbar-top">
              <input class="quick-search" id="fltQuery" type="text" placeholder="Buscar especie (científico o común), geofonía, localidad, comuna o IDEspecie..." oninput="applyMapFilters()" aria-label="Buscar en mapa sonoro" />
              <button class="link-quiet no-print" type="button" onclick="resetMapFilters()">Restablecer filtros</button>
            </div>

            <div class="filter-bar">
              <label class="region-scope-lbl">Ámbito / Región
                <select id="fltRegion" onchange="onRegionScopeChange()">
                  <option value="Metropolitana de Santiago">Metropolitana de Santiago · Piloto ({{TOTAL_RMS}})</option>
                  <option value="ALL_CHILE">Todo Chile · Nacional ({{TOTAL_CHILE}})</option>
                </select>
              </label>
              <label>Capa / Componente
                <select id="fltComponent" onchange="applyMapFilters()">
                  <option value="ALL_RMS">Todos los registros del ámbito</option>
                  <option value="BIO_RMS">Solo biofonía faunística</option>
                  <option value="GEOPHONY_CL">Geofonía y paisajes sonoros ({{GEO_TOTAL_CL}})</option>
                  <option value="ENDEMIC_RMS">Especies endémicas de Chile</option>
                  <option value="INTRODUCED_RMS">Especies introducidas / invasoras</option>
                </select>
              </label>
              <label>Formato de audio
                <select id="fltFormat" onchange="applyMapFilters()">
                  <option value="ALL">Todos los formatos</option>
                  <option value="wav">WAV sin pérdida</option>
                  <option value="m4a">M4A / MP4</option>
                  <option value="mp3">MP3</option>
                </select>
              </label>
              <label>Área protegida SINAP
                <select id="fltSinap" onchange="applyMapFilters()">
                  <option value="ALL">Todas (dentro y fuera)</option>
                  <option value="ONLY_SINAP">Solo dentro de SINAP</option>
                  <option value="OUT_SINAP">Fuera de SINAP</option>
                </select>
              </label>
              <label>Comuna del ámbito
                <select id="fltComuna" onchange="applyMapFilters()">
                  <option value="ALL">Todas las comunas</option>
                </select>
              </label>
              <label>Cobertura fotográfica
                <select id="fltPhoto" onchange="applyMapFilters()">
                  <option value="ALL">Con y sin foto</option>
                  <option value="ONLY_PHOTO">Solo foto de campo</option>
                  <option value="HAS_ANY_IMG">Con foto de campo o referencial</option>
                </select>
              </label>
              <label>Año mínimo
                <select id="fltYearMin" onchange="applyMapFilters()">
                  <option value="{{YEAR_MIN_CL}}" selected>Desde {{YEAR_MIN_CL}} (Histórico)</option>
                  <option value="{{YEAR_MIN_RMS}}">Desde {{YEAR_MIN_RMS}}</option>
                  <option value="2018">Desde 2018</option>
                  <option value="2022">Desde 2022</option>
                  <option value="{{YEAR_RECENT_MIN}}">{{RECENT_SPAN}}</option>
                </select>
              </label>
              <label>Disponibilidad de audio
                <select id="fltAudioHost" onchange="applyMapFilters()">
                  <option value="ALL">Todas las fuentes</option>
                  <option value="DIRECT">Reproducción directa rápida (iNaturalist)</option>
                  <option value="XC_EXT">Solo Xeno-canto (enlace externo ↗)</option>
                </select>
              </label>
            </div>
          </div>

          <div class="map-stage-shell" id="mapStageShell">
            <div class="map-quick-bar no-print" id="mapQuickControls" aria-label="Controles de mapa base, coberturas y pantalla completa">
              <div class="map-quick-group">
                <label class="base-sel-lbl">Mapa base
                  <select id="mapBasemapSelect" onchange="setMapBasemap(this.value)" aria-label="Seleccionar mapa base">
                    <option value="gray">Esri Gris claro</option>
                    <option value="street">Esri Calles</option>
                    <option value="topo">Esri Topográfico</option>
                    <option value="sat">Esri Satélite</option>
                  </select>
                </label>
                <label class="layer-chip"><input type="checkbox" id="chkLyrEvents" checked onchange="toggleMapOverlay('events', this.checked)" /> Eventos</label>
                <label class="layer-chip"><input type="checkbox" id="chkLyrSinap" checked onchange="toggleMapOverlay('sinap', this.checked)" /> SINAP ({{SINAP_TOTAL}})</label>
                <label class="layer-chip"><input type="checkbox" id="chkLyrRegiones" onchange="toggleMapOverlay('regiones', this.checked)" /> Regiones ({{N_REGIONES}})</label>
                <label class="layer-chip"><input type="checkbox" id="chkLyrComunas" checked onchange="toggleMapOverlay('comunas', this.checked)" /> Comunas ({{N_COMUNAS}})</label>
                <label class="layer-chip"><input type="checkbox" id="chkLyrCerros" checked onchange="toggleMapOverlay('cerros', this.checked)" /> Cerros Isla</label>
              </div>
              <div class="map-quick-group">
                <button class="btn" id="btnToggleLegend" type="button" onclick="toggleMapLegend()">Ocultar simbología</button>
                <button class="btn btn-dark" id="btnMapFullscreen" type="button" onclick="toggleMapFullscreen()">⛶ Ampliar mapa</button>
              </div>
            </div>

            <div class="fs-mini-bar no-print" id="fsMiniAudioBar">
              <div>
                <strong id="fsMiniTitle">Seleccione un punto en el mapa</strong>
                <span id="fsMiniSub" style="color:#475569; margin-left:0.4rem;"></span>
              </div>
              <div style="display:flex; gap:0.4rem; flex-wrap:wrap; align-items:center;">
                <button class="btn" id="fsPlayBtn" type="button" onclick="toggleAudioFromSpec()">▶ Reproducir</button>
                <button class="btn" type="button" onclick="playNextFiltered()">Siguiente ▶</button>
                <button class="btn btn-dark" type="button" onclick="toggleMapFullscreen()">✕ Salir pantalla completa</button>
              </div>
            </div>

            <!-- Fila 1: Mapa y Espectro alineados en paralelo -->
            <div class="visor-stage-grid">
              <div class="visor-map-col">
                <div class="visor-map-box">
                  <div id="bioMap" aria-label="Mapa interactivo de eventos sonoros de Chile"></div>
                </div>
                <div class="map-legend" id="mapLegendBox" aria-label="Leyenda del mapa">
                  <span><span class="dot" style="background:#0f766e;"></span>WAV</span>
                  <span><span class="dot" style="background:#003865;"></span>M4A</span>
                  <span><span class="dot" style="background:#d97706;"></span>MP3</span>
                  <span><span class="dot" style="background:#1d4ed8;"></span>Geofonía / Lluvia / Viento</span>
                  <span><span class="dot" style="background:#14b8a6; border-radius:2px;"></span>SINAP con audio ({{SINAP_CON_AUDIO}})</span>
                  <span><span class="dot" style="background:#ef4444; border:1px dashed #b91c1c; border-radius:2px;"></span>SINAP en silencio ({{SINAP_SILENT}})</span>
                  <span><span class="dot" style="background:#ea580c;"></span>Cerros Isla (RMS)</span>
                  <span><span class="dot" style="background:#e0f2fe; border:2px solid #0284c7;"></span>Punto múltiple (toca para ver lista)</span>
                  <button class="info-help-btn no-print" id="btnInfoCapas" type="button" onclick="openInfoPopup('capas')" aria-label="Ayuda sobre capas y formatos del mapa" title="Explicación de formatos de audio y capas del mapa">ⓘ Ayuda</button>
                </div>
              </div>

              <aside class="visor-spec-col" aria-label="Estación de espectro acústico">
                <div class="spec-station" id="specStationWrap" aria-label="Estación de espectro acústico real">
                  <div class="spec-header">
                    <div>
                      <div style="display:flex; align-items:center; gap:0.35rem; flex-wrap:wrap;">
                        <strong style="color:#f8fafc;">Espectro sonoro (0–12 kHz)</strong>
                        <button class="info-help-btn info-help-btn-dark no-print" id="btnInfoEspectro" type="button" onclick="openInfoPopup('espectro')" aria-label="Cómo interpretar el espectro sonoro" title="Cómo leer esta gráfica de frecuencias">ⓘ</button>
                        <span id="specActiveRecordLbl" style="font-size:0.71rem; color:#e2e8f0; font-weight:600;">—</span>
                      </div>
                      <div id="specProvenanceBadge" style="font-size:0.67rem; color:#93c5fd; margin-top:0.12rem;">—</div>
                    </div>
                    <div class="spec-mode-group no-print" style="flex-wrap:wrap;">
                      <button class="spec-mode-btn" id="specQuickPlayBtn" type="button" onclick="toggleAudioFromSpec()">▶ Reproducir</button>
                      <button class="spec-mode-btn" type="button" onclick="playNextFiltered()">Sig. ▶</button>
                      <button class="spec-mode-btn active" type="button" data-specmode="bandas" onclick="setSpecMode('bandas')">Nicho</button>
                      <button class="spec-mode-btn" type="button" data-specmode="db" onclick="setSpecMode('db')">dB</button>
                      <button class="spec-mode-btn" id="btnJumpExactSpec" type="button" onclick="jumpToExactSpecEvent()" style="display:none;" title="Ir a una grabación de esta especie cuyo espectro fue medido directamente en ese audio">⌖ Audio exacto</button>
                      <button class="spec-mode-btn" id="btnExpandSpec" type="button" onclick="toggleSpecFullscreen()">⛶ Ampliar espectro</button>
                    </div>
                  </div>
                  <div class="spec-grid-outer">
                    <div class="spec-y-axis" aria-hidden="true">
                      <span class="spec-y-tick" style="top:4%;">12 kHz</span>
                      <span class="spec-y-tick" style="top:37.5%;">7,5 kHz</span>
                      <span class="spec-y-tick" style="top:79.2%;">2,5 kHz</span>
                      <span class="spec-y-tick" style="top:90%;">1,2 kHz</span>
                      <span class="spec-y-tick" style="top:97%;">0 kHz</span>
                    </div>
                    <div class="spec-canvas-col">
                      <div class="spec-canvas-wrap">
                        <canvas id="specCanvas" width="720" height="220"></canvas>
                      </div>
                      <div class="spec-time-axis" id="specTimeAxis">
                        <span>0 s</span>
                        <span>Mitad de ventana</span>
                        <span>20 s</span>
                      </div>
                    </div>
                  </div>
                  <div class="spec-hover-readout">
                    <span id="specHoverText">Toque o deslice sobre el espectro para leer tiempo y kHz.</span>
                    <span id="specMetricsText">Pico: — Hz · Centroide: — Hz</span>
                  </div>
                  <div class="spec-bands" id="specBandsContainer"></div>
                </div>
              </aside>
            </div>

            <!-- Fila 2: Escucha activa | Análisis espectro-territorio | Listado filtrado -->
            <div class="visor-detail-band" id="visorDetailBand">
              <div class="band-section-label">
                <span>Registro seleccionado, análisis ecológico y listado de eventos</span>
              </div>
              <div class="visor-secondary-grid" id="visorDetailRow">
                <div class="audio-card" id="audioDetailCard" style="display:flex; flex-direction:column;">
                  <div style="display:flex; flex-wrap:wrap; align-items:center; gap:0.4rem;">
                    <div id="selTitle" style="font-size:1rem; font-weight:700; color:#0f172a;">Seleccione un punto del mapa</div>
                    <span id="selOriginBadge"></span>
                  </div>
                  <div id="selSciSubtitle" style="font-size:0.76rem; color:#334155; font-style:italic; margin-top:0.1rem;"></div>
                  <div style="display:flex; align-items:center; gap:0.35rem; flex-wrap:wrap;">
                    <div id="selCodes" class="meta-codes"></div>
                    <button class="info-help-btn no-print" id="btnInfoCodigos" type="button" onclick="openInfoPopup('codigos')" aria-label="Significado de códigos y formatos" title="Qué significan SBAP, COL, GBIF y WAV">ⓘ</button>
                  </div>
                  <div id="selMeta" style="font-size:0.76rem; color:#475569; line-height:1.45;"></div>

                  <div class="colocated-bar" id="colocatedBar">
                    <div id="colocatedCountLabel" style="font-weight:700;"></div>
                    <div class="colocated-controls">
                      <button class="btn" type="button" onclick="cycleColocated(-1)" aria-label="Sonido anterior en este punto">‹</button>
                      <select id="colocatedSelect" onchange="selectEvent(parseInt(this.value, 10), false, true)" aria-label="Elegir grabación en este punto"></select>
                      <button class="btn" type="button" onclick="cycleColocated(1)" aria-label="Sonido siguiente en este punto">›</button>
                    </div>
                  </div>

                  <div class="audio-player-well">
                    <audio id="audioPlayer" controls preload="auto" style="width:100%; height:36px;"></audio>
                    <div id="audioStatus" style="font-size:0.72rem; color:#475569; margin-top:0.28rem; font-weight:500;">
                      Listo para reproducción.
                    </div>
                    <div style="margin-top:0.5rem; display:flex; gap:0.6rem; flex-wrap:wrap; align-items:center;">
                      <button class="btn btn-navy" type="button" onclick="playNextFiltered()">Siguiente registro ▶</button>
                      <a class="link-quiet" id="audioDirectLink" target="_blank" rel="noopener noreferrer" style="display:none;">Audio original ↗</a>
                      <a class="link-quiet" id="selSourceLink" target="_blank" rel="noopener noreferrer" style="display:none;">Ficha origen ↗</a>
                    </div>
                  </div>
                </div>

                <div class="insight-card" id="territorialInsightBox">
                  <h4>Lectura espectro–territorio</h4>
                  <div style="color:#475569;">Seleccione un punto del mapa o del listado para interpretar su firma espectral en relación con el piso vegetacional, SINAP y formato de captura.</div>
                </div>

                <div class="visor-list-panel" id="visorListPanel">
                  <div style="display:flex; justify-content:space-between; align-items:center; font-size:0.78rem; color:#0f172a;">
                    <strong>Registros filtrados (<span id="filteredCount">0</span>)</strong>
                    <span id="filteredSubsetNote" style="font-size:0.71rem; color:#475569;"></span>
                  </div>
                  <div class="audio-list" id="audioList"></div>
                </div>
              </div>
            </div>
          </div>

          <!-- Fila 3: Fotografía, referencia territorial y vista satelital -->
          <div class="place-visual-section" id="visorVisualRow">
            <div class="band-section-label">
              <span>Evidencia visual de la observación, contexto del lugar y entorno satelital</span>
            </div>
            <div class="place-visual-grid">
              <div class="visual-card visual-card-photo">
                <h4>A. Fotografía de la observación / hábitat</h4>
                <div id="obsPhotoWrap" style="font-size:0.8rem; color:#475569;">Selecciona un registro para ver su fotografía asociada.</div>
              </div>
              <div class="visual-card visual-card-place">
                <h4>B. Referencia del lugar (SINAP / Localidad)</h4>
                <div id="placeRefWrap" style="font-size:0.8rem; color:#475569;">Selecciona un registro para ver la referencia territorial.</div>
              </div>
              <div class="visual-card visual-card-sat">
                <h4>C. Vista satelital exacta (zoom 16)</h4>
                <div id="miniSatMap" aria-label="Vista satelital Esri en coordenadas exactas"></div>
                <div id="satActions" style="margin-top:0.5rem; display:flex; gap:0.45rem; flex-wrap:wrap;"></div>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  </section>

  <!-- PESTAÑA 3: GALERÍA SONORA DEDICADA POR MACROZONAS Y ECOSISTEMAS -->
  <section class="app-view" id="tab-galeria" aria-label="Galería sonora de ecosistemas de Chile">
    <section class="visor-hero" aria-label="Presentación de la Galería Sonora por ecosistemas">
      <div class="home-bg-stack" id="galeriaBgStack" aria-hidden="true"></div>
      <div class="home-scrim" aria-hidden="true"></div>
      <div class="visor-hero-inner">
        <div>
          <span class="home-kicker" style="margin-bottom:0.2rem;">Recorrido Geográfico · Colección Curada</span>
          <h2>Biofonía y geofonía por ecosistemas de Chile</h2>
          <p>
            Explore <strong>{{N_CAROUSEL}} estaciones curadas</strong> a lo largo de las <strong>5 macrozonas bioclimáticas</strong> con fotografía de campo, perfil espectral por nicho ecológico y reproducción directa en la misma vista.
          </p>
        </div>
        <button class="hero-scene-pill no-print" id="galeriaBgCaption" type="button" onclick="stepGalleryBackdrop()" title="Cambiar vista fotográfica de paisaje chileno">Paisaje · Cargando...</button>
      </div>
    </section>

    <div class="visor-shell">
      <div class="visor-card">
        <div class="gal-control-dock">
          <div class="gal-filter-rows">
            <div class="gal-pill-row" id="galMacroPills" role="group" aria-label="Filtrar estaciones por macrozona"></div>
            <div class="gal-pill-row" id="galKindPills" role="group" aria-label="Filtrar por biofonía o geofonía">
              <button class="gal-pill active" data-galkind="ALL" onclick="setGalleryKind('ALL')" type="button">Biofonía + Geofonía</button>
              <button class="gal-pill" data-galkind="biofonia" onclick="setGalleryKind('biofonia')" type="button">Solo Biofonía</button>
              <button class="gal-pill" data-galkind="geofonia" onclick="setGalleryKind('geofonia')" type="button">Solo Geofonía</button>
            </div>
          </div>
          <div id="carouselCountNote" style="font-size:0.75rem; color:#cbd5e1;">{{N_CAROUSEL}} estaciones curadas (5 macrozonas de Chile) con fotografía y reproducción directa.</div>

          <div class="gal-player-bar" id="galleryPlayerBar">
            <img class="gal-player-thumb" id="galBarThumb" src="" alt="Miniatura de estación sonora activa" style="visibility:hidden;" />
            <div style="min-width:0;">
              <div id="galBarEyebrow" style="font-size:0.68rem; text-transform:uppercase; letter-spacing:0.05em; color:#93c5fd; font-weight:700;">Reproductor de galería</div>
              <div id="galBarTitle" style="font-size:0.95rem; font-weight:700; color:#ffffff; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">Seleccione «▶ Escuchar» en cualquier tarjeta</div>
              <div id="galBarSub" style="font-size:0.73rem; color:#cbd5e1;">Reproducción directa en esta pestaña sin recargar el mapa.</div>
              <div class="gal-player-bands" id="galleryPlayerBands"></div>
            </div>
            <div>
              <audio id="galleryAudioPlayer" controls preload="auto" style="width:100%; height:36px;"></audio>
              <div id="galAudioStatus" style="font-size:0.7rem; color:#93c5fd; margin-top:0.22rem;">Listo para escuchar cualquier estación.</div>
            </div>
            <div class="gal-player-controls no-print">
              <button class="btn" type="button" onclick="stepGalleryTrack(-1)" aria-label="Estación anterior">‹ Ant.</button>
              <button class="btn" type="button" onclick="stepGalleryTrack(1)" aria-label="Estación siguiente">Sig. ›</button>
              <button class="btn btn-navy" id="galOpenInVisorBtn" type="button" onclick="openCurrentGalleryInVisor()" disabled>⌖ Ver en mapa</button>
            </div>
          </div>
        </div>

        <div class="gal-grid-band">
          <div class="band-section-label">
            <span>Estaciones curadas por ecosistema y macrozona</span>
          </div>
          <div class="carousel-track gallery-grid" id="geoCarouselTrack"></div>
        </div>
      </div>
    </div>
  </section>

  <!-- PESTAÑA 3: LIBRO DIGITAL METODOLOGICO -->
  <section class="app-view" id="tab-libro" aria-label="Monografía metodológica y datos">
    <!-- Cabecera editorial del libro con fondo dinamico -->
    <section class="editorial-hero">
      <div class="home-bg-stack" id="libroBgStack" aria-hidden="true"></div>
      <div class="home-scrim" aria-hidden="true"></div>
      <div class="editorial-hero-inner">
        <div>
          <nav class="breadcrumb" aria-label="Ruta de navegación">
            <span>Investigación Territorial Aplicada</span><span>/</span>
            <strong>Observatorio Bioacústico de Chile ({{YEAR_SPAN_CL}})</strong>
          </nav>
          <h1>Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral</h1>
          <p>
            Monografía metodológica y plataforma acústica sobre <strong>{{TOTAL_CHILE}} registros sonoros georreferenciados</strong> de Chile ({{YEAR_SPAN_CL}}), integrados desde GBIF e iNaturalist y homologados con Catalogue of Life y el catálogo de referencia SIB-SBAP (IDEspecie), con foco piloto en la Región Metropolitana de Santiago ({{TOTAL_RMS}} eventos).
          </p>
          <div class="author-line">
            <strong>{{AUTHOR_NAME}}</strong>, Geógrafo e Investigador Territorial Aplicado (<a href="mailto:{{AUTHOR_EMAIL}}">{{AUTHOR_EMAIL}}</a>) · <a href="https://orcid.org/{{ORCID}}" target="_blank" rel="noopener noreferrer">ORCID {{ORCID}}</a> · <a href="https://doi.org/{{DOI_CONCEPT}}" target="_blank" rel="noopener noreferrer">DOI {{DOI_CONCEPT}}</a> · <a href="{{REPO_URL}}" target="_blank" rel="noopener noreferrer">GitHub</a> · <a href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener noreferrer">CC BY 4.0</a> · Obra complementaria: <a href="https://zenodo.org/records/17444604" target="_blank" rel="noopener noreferrer">Ontología Territorial y Geotensores (Tomo I)</a>
          </div>
        </div>
        <div class="hero-actions no-print">
          <button class="btn btn-dark" id="btnOpenMapQuick" type="button" onclick="abrirMapaDesdeInicio()">Abrir Visor y Espectro</button>
          <button class="btn" id="btnCopyApa" type="button" onclick="copiarApa()">Copiar cita (APA 7)</button>
          <button class="btn" type="button" onclick="window.print()">Imprimir / PDF</button>
          <button class="btn" id="btnDownloadJson" type="button" onclick="descargarJson()" title="Descargar síntesis estadística y metadatos estructurados en archivo abierto">Descargar datos (.json)</button>
          <button class="hero-scene-pill" id="libroBgCaption" type="button" onclick="stepGalleryBackdrop()" title="Cambiar fotografía de ecosistema">Paisaje · Cargando...</button>
        </div>
      </div>
    </section>

    <!-- Cuerpo editorial en 2 columnas -->
    <div class="book-shell" id="main-content" tabindex="-1">
      <aside class="toc-aside" aria-label="Índice de capítulos">
        <h2>Contenido</h2>
        <button class="toc-btn active" data-cap="sec1" onclick="irACapitulo('sec1')" type="button">1. Diagnóstico nacional</button>
        <button class="toc-btn" data-cap="sec2" onclick="irACapitulo('sec2')" type="button">2. Arquitectura del Visor</button>
        <button class="toc-btn" data-cap="sec3" onclick="irACapitulo('sec3')" type="button">3. Calidad y catálogo</button>
        <button class="toc-btn" data-cap="sec4" onclick="irACapitulo('sec4')" type="button">4. Formulación matemática</button>
        <button class="toc-btn" data-cap="sec5" onclick="irACapitulo('sec5')" type="button">5. Piloto Región Metropolitana</button>
        <button class="toc-btn" data-cap="sec6" onclick="irACapitulo('sec6')" type="button">6. Protocolo y SIG</button>
        <button class="toc-btn" data-cap="sec7" onclick="irACapitulo('sec7')" type="button">7. Iniciativas en Chile</button>
        <button class="toc-btn" data-cap="sec8" onclick="irACapitulo('sec8')" type="button">8. Bibliografía (APA 7)</button>

        <div class="toc-meta">
          <div class="mode-switch full-width" role="group" aria-label="Modo de lectura">
            <button class="mode-btn active" data-mode="chapters" onclick="setViewMode('chapters')" type="button">Por capítulos</button>
            <button class="mode-btn" data-mode="full" onclick="setViewMode('full')" type="button">Libro completo</button>
          </div>
          <div>Corte empírico: {{CUTOFF_ES}}</div>
        </div>
      </aside>

      <main id="bookMain">
        <details class="mobile-toc" id="mobileToc">
          <summary style="font-weight:700; cursor:pointer;">Contenido (8 secciones)</summary>
          <div style="margin-top:0.6rem; display:flex; flex-direction:column; gap:0.35rem;">
            <div class="mode-switch full-width" role="group" aria-label="Modo de lectura móvil">
              <button class="mode-btn active" data-mode="chapters" onclick="setViewMode('chapters')" type="button">Por capítulos</button>
              <button class="mode-btn" data-mode="full" onclick="setViewMode('full')" type="button">Libro completo</button>
            </div>
            <button class="toc-btn active" data-cap="sec1" onclick="irACapitulo('sec1'); document.getElementById('mobileToc').open=false;" type="button">1. Diagnóstico nacional</button>
            <button class="toc-btn" data-cap="sec2" onclick="irACapitulo('sec2'); document.getElementById('mobileToc').open=false;" type="button">2. Arquitectura del Visor</button>
          <button class="toc-btn" data-cap="sec3" onclick="irACapitulo('sec3'); document.getElementById('mobileToc').open=false;" type="button">3. Calidad y catálogo</button>
          <button class="toc-btn" data-cap="sec4" onclick="irACapitulo('sec4'); document.getElementById('mobileToc').open=false;" type="button">4. Formulación matemática</button>
          <button class="toc-btn" data-cap="sec5" onclick="irACapitulo('sec5'); document.getElementById('mobileToc').open=false;" type="button">5. Piloto Región Metropolitana</button>
          <button class="toc-btn" data-cap="sec6" onclick="irACapitulo('sec6'); document.getElementById('mobileToc').open=false;" type="button">6. Protocolo y SIG</button>
          <button class="toc-btn" data-cap="sec7" onclick="irACapitulo('sec7'); document.getElementById('mobileToc').open=false;" type="button">7. Iniciativas en Chile</button>
          <button class="toc-btn" data-cap="sec8" onclick="irACapitulo('sec8'); document.getElementById('mobileToc').open=false;" type="button">8. Bibliografía (APA 7)</button>
        </div>
      </details>

      <!-- CAPITULO 1 -->
      <section class="chapter active" id="sec1">
        <article class="card prose">
          <div class="sec-kicker">Sección 1</div>
          <h2>Marco conceptual y diagnóstico nacional de biofonía ({{YEAR_SPAN_CL}})</h2>
          <p>
            La cartografía tradicional y la teledetección óptica describen la forma y la fenología de la cobertura vegetal, pero omiten la actividad biológica que ocurre bajo el dosel arbóreo, entre juncos o en horario nocturno. Aves, anfibios, insectos, viento y cursos de agua generan señales continuas que coexisten con el ruido de rutas y áreas urbanas. En esta investigación planteamos que sistematizar estas grabaciones convierte el sonido ambiental en un observable geográfico medible, útil para contrastar el estado y las perturbaciones de un hábitat más allá de lo que muestra una imagen satelital.
          </p>
          <p>
            Para quienes se aproximan por primera vez a esta disciplina, la presente monografía reúne de manera accesible la primera línea base nacional de <strong>biofonía georreferenciada</strong> de Chile. El inventario consolida <strong>{{TOTAL_CHILE}} grabaciones de campo</strong> capturadas entre {{YEAR_MIN_CL}} y {{YEAR_MAX_CL}} en repositorios científicos y de ciencia ciudadana (GBIF e iNaturalist), depuradas para eliminar duplicados y enlazadas especie por especie con el estándar taxonómico internacional Catalogue of Life y el identificador oficial IDEspecie del Servicio de Biodiversidad y Áreas Protegidas (SBAP). De ese total, <strong>{{TOTAL_RMS}} grabaciones</strong> se ubican en la Región Metropolitana de Santiago, ámbito escogido como piloto inicial porque reúne, en distancias acotadas, matriz urbana densa, humedales periurbanos, matorral esclerófilo, cordillera y áreas protegidas.
          </p>
          <p>
            No se requieren conocimientos previos de acústica ni de biología para recorrer esta obra. En esta sección inicial se introducen los conceptos base y las cifras del país; la <a class="cite-link" href="#sec2" onclick="irACapitulo('sec2')">Sección 2</a> explica el diseño técnico del <a href="#visor" onclick="event.preventDefault(); irAVista('visor')"><strong>Visor y Espectro</strong></a> (donde se exploran las {{N_REGIONES}} regiones, paisajes geofónicos, espectrogramas reales, fotografías y vista satelital) y de la <a href="#galeria" onclick="event.preventDefault(); irAVista('galeria')"><strong>Galería Sonora</strong></a> (recorrido curado de {{N_CAROUSEL}} estaciones por macrozonas); la Sección 3 audita la calidad de los datos e incluye un buscador completo de especies; las Secciones 4 a 6 traducen los indicadores matemáticos a criterios operativos y proponen un protocolo de terreno; y las Secciones 7 y 8 reúnen las iniciativas vigentes en Chile y las referencias bibliográficas.
          </p>
          <p class="no-print" style="margin-top:0.5rem; display:flex; flex-wrap:wrap; gap:0.5rem;">
            <button class="btn btn-dark" type="button" onclick="irAVista('visor')">Abrir Visor y Espectro →</button>
            <button class="btn" type="button" onclick="irAVista('galeria')">Abrir Galería Sonora ({{N_CAROUSEL}} estaciones) →</button>
          </p>

          <div class="callout">
            <strong>Contexto con <em>Ontología Territorial y Geotensores (Tomo I)</em>:</strong> En continuidad con <a href="https://zenodo.org/records/17444604" target="_blank" rel="noopener noreferrer"><em>El Territorio como devenir, tensión y posibilidad</em></a> (<a class="cite-link" href="#ref-treimun2025" onclick="irARef('ref-treimun2025')">Treimun Ríos, 2025</a>), este libro traduce esa tríada conceptual al plano bioacústico: la <strong>biofonía</strong> capta el devenir biológico en curso, la <strong>antropofonía</strong> expresa la tensión físico-urbana sobre los hábitats y el cruce entre métricas espectrales y cobertura ecológica delimita el campo de posibilidad territorial para la conservación.
          </div>

          <div class="callout">
            <strong>Licencia abierta y citación (Versión {{VERSION}} · <a href="https://doi.org/{{DOI_CONCEPT}}" target="_blank" rel="noopener noreferrer">DOI {{DOI_CONCEPT}}</a>):</strong> El código web del observatorio, el texto de esta monografía, el flujo de reproducibilidad en Python y las matrices espectrales derivadas se distribuyen bajo licencia <a href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener noreferrer">Creative Commons Atribución 4.0 Internacional (CC BY 4.0)</a>, mientras las grabaciones y fotografías enlazadas desde GBIF, iNaturalist y Xeno-canto conservan sus licencias de origen. Cita oficial (APA 7): <em>{{AUTHOR_CITE}} ({{RELEASE_YEAR}}). Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral (Versión {{VERSION}}) [Software y conjunto de datos]. Zenodo. <a href="https://doi.org/{{DOI_CONCEPT}}" target="_blank" rel="noopener noreferrer">https://doi.org/{{DOI_CONCEPT}}</a></em>
          </div>

          <h3>1.1. Qué es la biofonía y por qué importa medirla territorialmente</h3>
          <p>
            La ecología del paisaje sonoro (<em>soundscape ecology</em>) clasifica todo el sonido ambiental de un ecosistema en tres grandes componentes (<a class="cite-link" href="#ref-pijanowski2011" onclick="irARef('ref-pijanowski2011')">Pijanowski et al., 2011</a>): la <strong>biofonía</strong> (cantos de aves, vocalizaciones de anfibios, estridulación de insectos y llamados de mamíferos), la <strong>geofonía</strong> (sonidos físicos no biológicos como el viento, la lluvia o los cursos de agua) y la <strong>antropofonía</strong> (ruido generado por carreteras, industrias, aeronaves o urbes).
          </p>
          <p>
            Según la <strong>hipótesis del nicho acústico</strong>, en ecosistemas maduros las especies evitan competir por el mismo espacio sonoro repartiéndose en distintas alturas de frecuencia y horarios (<a class="cite-link" href="#ref-krause1993" onclick="irARef('ref-krause1993')">Krause, 1993</a>): la geofonía basal (viento, agua) domina por debajo de 1,2 kHz; anfibios y aves de canto grave ocupan entre 0,4 y 2,5 kHz; las aves paseriformes concentran su coro entre 2 y 8 kHz; y los insectos (ortópteros y cigarras, además del impacto fino de lluvia o granizo) alcanzan las bandas altas de 4 a 12 kHz o más. Cuando un hábitat se fragmenta o es invadido por ruido humano de baja frecuencia, las bandas se superponen y el espectro acústico se empobrece (Lámina 1.1).
          </p>

          <figure class="plate-wrap">
            <div class="plate-header">
              <span class="plate-title">Lámina 1.1 · Hipótesis del nicho acústico y estratificación espectral (0–12 kHz)</span>
              <button class="btn no-print" id="btnOpenPlateModal" type="button" onclick="openPlateModal()">Ampliar y hacer zoom</button>
            </div>
            <div class="plate-scroll" onclick="openPlateModal()" title="Haz clic para ampliar y hacer zoom">
              <svg id="nichePlateSvg" viewBox="0 0 920 398" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Esquema comparativo del nicho acústico entre ecosistema íntegro y ecosistema intervenido">
                <rect x="0" y="0" width="920" height="398" fill="#ffffff" />
                <defs>
                  <pattern id="noiseHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
                    <line x1="0" y1="0" x2="0" y2="8" stroke="#b45309" stroke-width="2" opacity="0.28" />
                  </pattern>
                </defs>

                <!-- PANEL A -->
                <text x="64" y="28" font-family="Roboto, sans-serif" font-size="14.5" font-weight="700" fill="#0f172a">A. Ecosistema íntegro — Partición de nichos</text>
                <rect x="64" y="42" width="382" height="236" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2" />

                <!-- Guias horizontales y verticales Panel A -->
                <line x1="64" y1="91" x2="446" y2="91" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="64" y1="131" x2="446" y2="131" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="64" y1="189" x2="446" y2="189" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="64" y1="229" x2="446" y2="229" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="64" y1="254" x2="446" y2="254" stroke="#cbd5e1" stroke-dasharray="3 3" />
                <line x1="160" y1="42" x2="160" y2="278" stroke="#f1f5f9" />
                <line x1="255" y1="42" x2="255" y2="278" stroke="#f1f5f9" />
                <line x1="350" y1="42" x2="350" y2="278" stroke="#f1f5f9" />

                <!-- Eje Y compartido (0-12 kHz exacto: y = 278 - f_khz * 19.66) -->
                <text x="56" y="47" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">12 kHz</text>
                <text x="56" y="95" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">9,5 kHz</text>
                <text x="56" y="135" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">7,5 kHz</text>
                <text x="56" y="193" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">4,5 kHz</text>
                <text x="56" y="233" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">2,5 kHz</text>
                <text x="56" y="258" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">1,2 kHz</text>
                <text x="56" y="279" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" text-anchor="end" fill="#334155">0 kHz</text>

                <!-- Geofonía base (0-1.2 kHz) -->
                <rect x="66" y="255" width="378" height="22" fill="#94a3b8" opacity="0.45" />
                <text x="74" y="270" font-family="Roboto, sans-serif" font-size="11" font-weight="700" fill="#0f172a">Geofonía basal (viento, caudal hídrico &lt;1,2 kHz)</text>

                <!-- Anfibios y aves de canto grave (1.2-2.5 kHz) -->
                <rect x="78" y="232" width="42" height="17" rx="3" fill="#0369a1" opacity="0.9" />
                <rect x="142" y="232" width="42" height="17" rx="3" fill="#0369a1" opacity="0.9" />
                <rect x="206" y="232" width="42" height="17" rx="3" fill="#0369a1" opacity="0.9" />
                <rect x="270" y="232" width="42" height="17" rx="3" fill="#0369a1" opacity="0.9" />
                <rect x="334" y="232" width="42" height="17" rx="3" fill="#0369a1" opacity="0.9" />
                <rect x="394" y="232" width="40" height="17" rx="3" fill="#0369a1" opacity="0.9" />
                <text x="74" y="224" font-family="Roboto, sans-serif" font-size="11.5" font-weight="700" fill="#0369a1" paint-order="stroke" stroke="#f8fafc" stroke-width="4">Anfibios y aves graves (p. ej. Turca, 1,2–2,5 kHz)</text>

                <!-- Aves paseriformes (2.5-7.5 kHz) -->
                <path d="M 76 184 Q 98 152 120 178 T 158 164" fill="none" stroke="#0f766e" stroke-width="3.5" stroke-linecap="round" />
                <path d="M 176 168 Q 200 138 222 162 T 254 150" fill="none" stroke="#0f766e" stroke-width="3.5" stroke-linecap="round" />
                <path d="M 268 186 Q 294 156 318 180 T 356 166" fill="none" stroke="#0f766e" stroke-width="3.5" stroke-linecap="round" />
                <path d="M 366 168 Q 392 140 416 164 T 438 154" fill="none" stroke="#0f766e" stroke-width="3.5" stroke-linecap="round" />
                <text x="74" y="138" font-family="Roboto, sans-serif" font-size="11.5" font-weight="700" fill="#0f766e" paint-order="stroke" stroke="#f8fafc" stroke-width="4">Aves paseriformes (Zorzal, Chincol, Chercán, 2,5–7,5 kHz)</text>

                <!-- Solape cigarras 4-10 kHz nota sutil -->
                <rect x="292" y="106" width="136" height="12" rx="2" fill="none" stroke="#7c3aed" stroke-dasharray="3 2" stroke-width="1.2" />
                <text x="360" y="115" font-family="Roboto, sans-serif" font-size="9.5" text-anchor="middle" fill="#6d28d9">Cigarras (4–10 kHz)</text>

                <!-- Insectos y alta freq lluvia/granizo (7.5-12 kHz) -->
                <rect x="74" y="66" width="166" height="13" rx="2" fill="#7c3aed" opacity="0.78" />
                <rect x="258" y="66" width="176" height="13" rx="2" fill="#7c3aed" opacity="0.78" />
                <text x="74" y="58" font-family="Roboto, sans-serif" font-size="11.5" font-weight="700" fill="#5b21b6" paint-order="stroke" stroke="#f8fafc" stroke-width="4">Ortópteros y lluvia fina/granizo (&gt;7,5 kHz)</text>

                <text x="255" y="297" font-family="Roboto, sans-serif" font-size="11.5" text-anchor="middle" fill="#475569">Tiempo de grabación →</text>
                <rect x="108" y="306" width="294" height="24" rx="4" fill="#f0fdfa" stroke="#0f766e" stroke-width="1" />
                <text x="255" y="322" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700" text-anchor="middle" fill="#0f766e">Partición espectral estable · NDSI &gt; 0</text>

                <!-- PANEL B -->
                <text x="506" y="28" font-family="Roboto, sans-serif" font-size="14.5" font-weight="700" fill="#0f172a">B. Hábitat intervenido — Enmascaramiento</text>
                <rect x="506" y="42" width="382" height="236" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2" />

                <line x1="506" y1="91" x2="888" y2="91" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="506" y1="131" x2="888" y2="131" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="506" y1="189" x2="888" y2="189" stroke="#e2e8f0" stroke-dasharray="4 3" />
                <line x1="506" y1="229" x2="888" y2="229" stroke="#e2e8f0" stroke-dasharray="4 3" />

                <!-- Banda densa de antropofonía (0-3.2 kHz) -->
                <rect x="508" y="196" width="378" height="80" fill="#b45309" opacity="0.2" />
                <rect x="508" y="196" width="378" height="80" fill="url(#noiseHatch)" />
                <rect x="508" y="226" width="378" height="50" fill="#b45309" opacity="0.3" />
                <text x="520" y="218" font-family="Roboto, sans-serif" font-size="12" font-weight="700" fill="#7c2d12" paint-order="stroke" stroke="#ffffff" stroke-width="4">Antropofonía continua (tránsito, motores)</text>
                <text x="520" y="246" font-family="Roboto, sans-serif" font-size="11" font-weight="600" fill="#7c2d12" paint-order="stroke" stroke="#ffffff" stroke-width="3.5">Satura 0–2,5 kHz y enmascara anfibios y aves graves</text>

                <!-- Vocalizaciones aisladas y vacíos -->
                <path d="M 552 152 Q 570 138 588 154" fill="none" stroke="#0f766e" stroke-width="3" opacity="0.78" stroke-linecap="round" />
                <path d="M 768 144 Q 786 130 804 146" fill="none" stroke="#0f766e" stroke-width="3" opacity="0.78" stroke-linecap="round" />
                <text x="697" y="176" font-family="Roboto, sans-serif" font-size="11.5" text-anchor="middle" fill="#475569" font-style="italic" paint-order="stroke" stroke="#f8fafc" stroke-width="4">Vacíos espectrales y desplazamiento de cantos</text>

                <!-- Insectos fragmentados -->
                <rect x="536" y="68" width="52" height="10" rx="2" fill="#7c3aed" opacity="0.45" />
                <rect x="752" y="68" width="60" height="10" rx="2" fill="#7c3aed" opacity="0.45" />
                <text x="536" y="58" font-family="Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#475569">Actividad en banda alta fragmentada</text>

                <text x="697" y="297" font-family="Roboto, sans-serif" font-size="11.5" text-anchor="middle" fill="#475569">Tiempo de grabación →</text>
                <rect x="546" y="306" width="302" height="24" rx="4" fill="#fffbeb" stroke="#b45309" stroke-width="1" />
                <text x="697" y="322" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700" text-anchor="middle" fill="#9a3412">Pérdida de nichos biológicos · NDSI &lt; 0</text>

                <!-- Leyenda inferior integrada -->
                <line x1="64" y1="346" x2="888" y2="346" stroke="#e2e8f0" />
                <rect x="64" y="362" width="13" height="12" rx="2" fill="#94a3b8" />
                <text x="82" y="372" font-family="Roboto, sans-serif" font-size="11" fill="#334155">Geofonía (&lt;1,2 kHz)</text>
                <rect x="202" y="362" width="13" height="12" rx="2" fill="#0369a1" />
                <text x="220" y="372" font-family="Roboto, sans-serif" font-size="11" fill="#334155">Anfibios/aves graves</text>
                <rect x="348" y="362" width="13" height="12" rx="2" fill="#0f766e" />
                <text x="366" y="372" font-family="Roboto, sans-serif" font-size="11" fill="#334155">Paseriformes (2,5–7,5)</text>
                <rect x="504" y="362" width="13" height="12" rx="2" fill="#7c3aed" opacity="0.82" />
                <text x="522" y="372" font-family="Roboto, sans-serif" font-size="11" fill="#334155">Insectos / lluvia fina</text>
                <rect x="664" y="362" width="13" height="12" rx="2" fill="#b45309" opacity="0.6" />
                <text x="682" y="372" font-family="Roboto, sans-serif" font-size="11" fill="#334155">Antropofonía urbana</text>
              </svg>
            </div>
            <figcaption>
              <strong>Lámina 1.1.</strong> Comparación tiempo–frecuencia (0–12 kHz) de la hipótesis del nicho acústico: estratificación biológica y geofónica ordenada en un ecosistema íntegro (A) frente a enmascaramiento por ruido antrópico de baja frecuencia (B). Esta misma escala de bandas y colores vertebra la Estación de Espectro Acústico Real de la Sección 2. Adaptado de Krause (1993) y Pijanowski et al. (2011).
            </figcaption>
          </figure>
          <p>
            Incluso más allá del monitoreo pasivo, experimentos marinos demostraron que devolver la voz a un ecosistema degradado acelera su recuperación: al reproducir sonidos de arrecifes sanos mediante altavoces sobre coral muerto, se logró duplicar la llegada de peces juveniles y aumentar en 50% la riqueza de especies (<a class="cite-link" href="#ref-gordon2019" onclick="irARef('ref-gordon2019')">Gordon et al., 2019</a>). En Chile ya existen referentes notables de investigación bioacústica en humedales de Valdivia (<a class="cite-link" href="#ref-otondo2021" onclick="irARef('ref-otondo2021')">Otondo et al., 2021</a>), parques nacionales (<a class="cite-link" href="#ref-conaf2024" onclick="irARef('ref-conaf2024')">CONAF &amp; UCM, 2024</a>), bosques andinos (<a class="cite-link" href="#ref-fma2024" onclick="irARef('ref-fma2024')">Fundación Mar Adentro, 2024</a>), estudios de ruido urbano (<a class="cite-link" href="#ref-chucaolab2024" onclick="irARef('ref-chucaolab2024')">ChucaoLab, 2024</a>) y archivos sonoros abiertos (<a class="cite-link" href="#ref-museo2024" onclick="irARef('ref-museo2024')">Museo Bioacústico, 2024</a>; <a class="cite-link" href="#ref-audiomapa2024" onclick="irARef('ref-audiomapa2024')">Audiomapa, 2024</a>).
          </p>
          <p>
            La creación del <strong>SBAP</strong> mediante la <a class="cite-link" href="#ref-ley21600" onclick="irARef('ref-ley21600')">Ley N° 21.600 (2023)</a> abre la oportunidad de incorporar métricas acústicas dentro del monitoreo oficial de biodiversidad. Este observatorio reúne toda la data pública georreferenciada de <a class="cite-link" href="#ref-gbif2026" onclick="irARef('ref-gbif2026')">GBIF ({{CUTOFF_YEAR}})</a> e <a class="cite-link" href="#ref-inat2026" onclick="irARef('ref-inat2026')">iNaturalist ({{CUTOFF_YEAR}})</a>, homologada con <a class="cite-link" href="#ref-col2026" onclick="irARef('ref-col2026')">Catalogue of Life ({{CUTOFF_YEAR}})</a> y el <a class="cite-link" href="#ref-sbap2026" onclick="irARef('ref-sbap2026')">Geoportal SIB-SBAP ({{CUTOFF_YEAR}})</a>.
          </p>

          <h3>1.2. Cifras maestras del inventario nacional</h3>
          <p>
            Los seis indicadores siguientes resumen la magnitud efectiva del inventario depurado tras la eliminación de registros duplicados. Separar los formatos resulta necesario antes de calcular índices ecoacústicos: los archivos WAV preservan la onda acústica sin pérdida, mientras los formatos MP3 y M4A aplican compresión perceptiva que atenúa bandas de frecuencia empleadas en el análisis espectral.
          </p>

          <div class="kpi-grid" id="kpiGridSec1"></div>

          <div class="callout">
            <strong>Diagnóstico nacional sintético:</strong> El crecimiento exponencial de registros desde 2018 responde a la masificación de grabaciones móviles en plataformas ciudadanas y a la exportación hacia GBIF (<a class="cite-link" href="#ref-xenocanto2026" onclick="irARef('ref-xenocanto2026')">Xeno-canto, {{CUTOFF_YEAR}}</a>; <a class="cite-link" href="#ref-inat2026" onclick="irARef('ref-inat2026')">iNaturalist, {{CUTOFF_YEAR}}</a>). Del total nacional, <strong>{{WAV_CL}} registros ({{PCT_WAV_CL}})</strong> conservan formato WAV sin pérdida apto para análisis espectral, y la Región Metropolitana concentra el <strong>{{PCT_RMS_CL}}</strong> del país ({{TOTAL_RMS}} audios). No obstante, el cruce territorial evidencia que solo <strong>{{SINAP_CON_AUDIO}} ({{PCT_SINAP_COV}})</strong> de las <strong>{{SINAP_TOTAL}} unidades</strong> del Sistema Nacional de Áreas Protegidas (SINAP) poseen al menos un registro bioacústico, mientras <strong>{{SINAP_SILENT}} áreas protegidas</strong> permanecen en silencio de datos y la cobertura está fuertemente sesgada hacia la clase Aves ({{PCT_AVES_CL}} del total).
          </div>

          <h3>1.3. Evolución temporal y distribución regional</h3>
          <p>
            Las figuras muestran la evolución temporal y distribución regional de los registros en Chile. En la serie temporal se aprecia que las grabaciones anteriores a 2015 correspondían casi exclusivamente a archivos MP3 aportados en Xeno-canto, mientras desde 2020 aumenta el registro móvil en WAV y M4A. Por regiones, la captura se concentra en la zona central y el sur lacustre.
          </p>

          <div class="chart-grid">
            <div>
              <div class="fig-caption"><strong>Figura 1.1.</strong> Serie temporal de registros sonoros en Chile por formato ({{YEAR_SPAN_CL}}).</div>
              <div class="chart-box" id="chartTemporalCl"></div>
            </div>
            <div>
              <div class="fig-caption"><strong>Figura 1.2.</strong> Distribución regional de audios georreferenciados en Chile (total vs. WAV).</div>
              <div class="chart-box" id="chartRegionalCl"></div>
            </div>
          </div>

          <h3>1.4. Caracterización taxonómica y separación de paisajes sonoros (Tabla 1.1)</h3>
          <p>
            Al revisar los grupos biológicos presentes, se comprueba un sesgo marcado hacia las aves: <strong>{{AVES_CL}} grabaciones</strong> pertenecen explícitamente a la clase <code>Aves</code> (y buena parte de las {{SIN_CLASE_CL}} observaciones aún sin clase asignada en iNaturalist corresponden también a aves pendientes de validación). En cambio, grupos sensibles a cambios hídricos y microclimáticos como <strong>anfibios</strong> ({{AMPH_CL}} registros), <strong>mamíferos</strong> ({{MAM_CL}}) e <strong>insectos</strong> ({{INS_CL}}) están fuertemente subrepresentados. Adicionalmente, la auditoría ornitológica identificó <strong>{{GEO_SC_CL}} registros ambientales</strong> ya contenidos en el catálogo nacional bajo la categoría genérica <code>Animalia</code> o <em>Xeno-canto Soundscapes</em> (<strong>{{GEO_SC_RMS}} en la RMS</strong>: {{GEO_XC_SC_RMS}} de <em>Xeno-canto Soundscapes</em> y {{GEO_INAT_SC_RMS}} registros sin taxón inferior, frente a {{XC_SC_N}} de <em>Xeno-canto Soundscapes</em> a nivel nacional), los cuales se integran analíticamente con {{GEO_DESC_CL}} grabaciones externas curadas de lluvia, viento, esteros y oleaje desde iNaturalist Chile ({{GEO_DESC_RMS}} en RMS) para conformar el módulo específico de <strong>{{GEO_TOTAL_CL}} eventos de geofonía y paisajes sonoros</strong> ({{GEO_RMS}} en la RMS).
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Clase biológica</th>
                  <th>Audios CL</th>
                  <th>% CL</th>
                  <th>WAV CL</th>
                  <th>M4A CL</th>
                  <th>MP3 CL</th>
                  <th>Códigos COL</th>
                  <th>IDEspecie SBAP</th>
                  <th>Audios RMS</th>
                </tr>
              </thead>
              <tbody id="tblTaxonomiaBody"></tbody>
            </table>
          </div>

          <h3>1.5. Desglose territorial por región y brecha SINAP (Tabla 1.2)</h3>
          <p>
            La Tabla 1.2 sintetiza la distribución regional del inventario nacional. Tres regiones ({{TOP3_REG_NAMES}}) concentran el <strong>{{PCT_TOP3_REG}}</strong> de los registros acústicos chilenos. Sin embargo, el volumen agregado regional oculta disparidades críticas de representatividad espacial: en diversas regiones la captura proviene predominantemente de entornos urbanos o vialidad exterior al <code>SINAP</code>. Destacan los casos de {{REG_GAP_CLAUSE_HTML}}, un déficit que lleva a priorizar campañas de monitoreo acústico pasivo al interior de las áreas protegidas del Estado.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Región</th>
                  <th>Total audios</th>
                  <th>WAV</th>
                  <th>% WAV</th>
                  <th>M4A</th>
                  <th>MP3</th>
                  <th>En SINAP</th>
                  <th>Códigos COL</th>
                  <th>IDEspecie SBAP</th>
                </tr>
              </thead>
              <tbody id="tblRegionesBody"></tbody>
            </table>
          </div>
          <p style="font-size:0.86rem; color:#475569;">
            <strong>Despliegue nacional por regiones:</strong> El selector territorial de la pestaña <a href="#visor" onclick="event.preventDefault(); irAVista('visor')"><strong>Visor y Espectro</strong></a> (cuyo diseño se detalla en la <a class="cite-link" href="#sec2" onclick="irACapitulo('sec2')">Sección 2</a>) permite conmutar directamente entre el piloto metropolitano, cualquiera de las {{N_REGIONES}} regiones, los {{BORDER_TOTAL}} registros de borde costero o la vista nacional completa (<strong>{{TOTAL_CHILE}} audios</strong>) sobre las <strong>{{SINAP_TOTAL}} unidades SINAP</strong>, diferenciando las {{SINAP_CON_AUDIO}} áreas con registros de las {{SINAP_SILENT}} áreas aún en silencio de datos. La auditoría espacial de los {{BORDER_TOTAL}} puntos sin polígono comunal identificó {{BORDER_QA_DETAIL_HTML}}, preservados con bandera explícita de control de calidad.
          </p>

          <h3>1.6. Síntesis por macrozonas bioclimáticas y brechas nacionales del SINAP (Tablas 1.3 y 1.4)</h3>
          <p>
            Agrupar el gradiente latitudinal de Chile en <strong>cinco macrozonas bioclimáticas</strong> (Norte Grande, Norte Chico, Zona Central, Zona Sur y Zona Austral, más la franja de borde costero e islas) muestra patrones ecológicos que no aparecen al analizar solo regiones administrativas. La <strong>{{MZ_TOP_NAME}}</strong> reúne el {{MZ_TOP_PCT}} de todo el país ({{MZ_TOP_TOTAL}} registros), mientras el <strong>{{MZ_WAV_TOP_NAME}}</strong> presenta la mayor proporción de audio sin pérdida (<strong>{{MZ_WAV_TOP_PCT}} WAV</strong>), aunque con solo {{MZ_WAV_TOP_SINAP}} registros ({{MZ_WAV_TOP_SINAP_PCT}}) dentro de unidades del SINAP. Por su parte, la <strong>Zona Sur</strong> concentra el <strong>{{PCT_AMPH_SUR}} de todos los registros de anfibios</strong> de Chile ({{AMPH_SUR}} de {{AMPH_CL}} eventos, propios del sotobosque templado lluvioso y humedales de Valdivia, Araucanía y Chiloé), frente a {{AMPH_NG}} registros de anfibios capturados hasta ahora en el <strong>Norte Grande</strong>.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Macrozona bioclimática</th>
                  <th>Cobertura territorial</th>
                  <th>Audios</th>
                  <th>% País</th>
                  <th>WAV</th>
                  <th>% WAV</th>
                  <th>En SINAP</th>
                  <th>Códigos COL</th>
                  <th>IDEspecie SBAP</th>
                  <th>Anfibios</th>
                  <th>Unidades SINAP (c/datos / tot.)</th>
                </tr>
              </thead>
              <tbody id="tblMacrozonasBody"></tbody>
            </table>
          </div>

          <p style="margin-top:0.9rem;">
            La <strong>Tabla 1.4</strong> abre por primera vez el diagnóstico completo de las <strong>{{SINAP_TOTAL}} unidades oficiales del SINAP</strong> a escala país (asignadas a su región administrativa de origen en SIB-SBAP; tres unidades bi-regionales que comparten límite con la RMS se contabilizan además en el desglose geométrico metropolitano de la Tabla 5.2). {{SINAP_GT70_CLAUSE_HTML}}. Al mismo tiempo, <strong>{{SINAP_SILENT}} áreas protegidas</strong> presentan cero grabaciones en repositorios abiertos, brecha que orienta las prioridades de muestreo nacional.
          </p>
          <div style="margin:0.75rem 0; display:flex; gap:0.6rem; flex-wrap:wrap; align-items:center;">
            <input id="sinapNacSearch" type="text" placeholder="Buscar unidad SINAP, región o categoría..." oninput="renderSinapNacionalTable()" style="padding:0.45rem 0.7rem; border:1px solid #cbd5e1; border-radius:0.45rem; width:100%; max-width:340px; min-width:0; font-size:0.84rem;" />
            <select id="sinapNacEstado" onchange="renderSinapNacionalTable()" style="padding:0.45rem 0.65rem; border:1px solid #cbd5e1; border-radius:0.45rem; font-size:0.82rem; background:#ffffff;">
              <option value="ALL">Todas las unidades SINAP ({{SINAP_TOTAL}})</option>
              <option value="WITH_DATA">Con registros bioacústicos ({{SINAP_CON_AUDIO}})</option>
              <option value="SILENT">En silencio de datos ({{SINAP_SILENT}})</option>
            </select>
            <select id="sinapNacMacro" onchange="renderSinapNacionalTable()" style="padding:0.45rem 0.65rem; border:1px solid #cbd5e1; border-radius:0.45rem; font-size:0.82rem; background:#ffffff;">
              <option value="ALL">Todas las macrozonas</option>
              <option value="Norte Grande">Norte Grande</option>
              <option value="Norte Chico">Norte Chico</option>
              <option value="Zona Central">Zona Central</option>
              <option value="Zona Sur">Zona Sur</option>
              <option value="Zona Austral">Zona Austral</option>
            </select>
            <span id="sinapNacCountLbl" style="font-size:0.8rem; color:#475569;"></span>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Unidad SINAP (SBAP)</th>
                  <th>Categoría</th>
                  <th>Región</th>
                  <th>Macrozona</th>
                  <th>Superficie (ha)</th>
                  <th>Audios</th>
                  <th>WAV</th>
                  <th>IDEspecie SBAP</th>
                  <th>Estado</th>
                </tr>
              </thead>
              <tbody id="sinapNacionalTbody"></tbody>
            </table>
          </div>
        </article>
        <div class="chap-footer">
          <span></span>
          <button class="btn" onclick="irACapitulo('sec2')" type="button">Siguiente: 2. Arquitectura del Visor</button>
        </div>
      </section>

      <!-- CAPITULO 2: ARQUITECTURA METODOLOGICA DEL VISOR (SIN DUPLICIDAD DE MAPA) -->
      <section class="chapter" id="sec2">
        <article class="card prose">
          <div class="sec-kicker">Sección 2</div>
          <h2>Arquitectura cartográfica, galería y analizador del Visor Nacional</h2>
          <p>
            Para facilitar una exploración simultánea sin comprimir el mapa ni interrumpir la lectura editorial, el mapa interactivo completo y su analizador espectral operan en la pestaña superior <strong>Visor y Espectro</strong>, mientras el recorrido visual de {{N_CAROUSEL}} estaciones curadas por ecosistema dispone de su propia vista dedicada en <strong>Galería Sonora</strong>. Desde el visor es posible conmutar entre el piloto metropolitano (<strong>{{TOTAL_RMS}} registros</strong> y {{N_CERROS_RMS}} <strong>Cerros Isla</strong>), las <strong>5 macrozonas bioclimáticas</strong>, cualquiera de las <strong>{{N_REGIONES}} regiones</strong>, las <strong>{{N_COMUNAS}} comunas</strong> o el inventario completo de Chile (<strong>{{TOTAL_CHILE}} grabaciones</strong>) sobre las <strong>{{SINAP_TOTAL}} áreas del SINAP</strong> (<a class="cite-link" href="#ref-sbap2026" onclick="irARef('ref-sbap2026')">SIB-SBAP, {{CUTOFF_YEAR}}</a>).
          </p>
          <p class="no-print" style="margin:0.85rem 0 1.1rem 0; display:flex; flex-wrap:wrap; gap:0.55rem;">
            <button class="btn btn-dark" type="button" onclick="irAVista('visor')">Abrir Visor y Espectro →</button>
            <button class="btn" type="button" onclick="irAVista('galeria')">Abrir Galería Sonora →</button>
          </p>

          <h3>2.1. Capas geoespaciales, continuidad de límites y diferenciación SINAP</h3>
          <p>
            Toda la cartografía nacional y metropolitana está compilada bajo sistema geodésico WGS 84 (<code>EPSG:4326</code>) y procesada métricamente en UTM Huso 19 Sur (<code>EPSG:32719</code>). Las geometrías oficiales de las <strong>{{N_REGIONES}} regiones</strong> y <strong>{{N_COMUNAS}} comunas</strong> fueron depuradas manteniendo la continuidad topológica de sus deslindes compartidos a escala web, evitando brechas o superposiciones entre límites administrativos. Las <strong>{{SINAP_TOTAL}} unidades del SINAP</strong> se diferencian en verde (<strong>{{SINAP_CON_AUDIO}} áreas</strong> con evidencia bioacústica) y rojo punteado (<strong>{{SINAP_SILENT}} áreas</strong> en silencio de datos).
          </p>

          <h3>2.2. Analizador espectral, lectura ecológica y reproducción de audio</h3>
          <p>
            La colección curada integra <strong>{{N_CAROUSEL}} estaciones</strong> distribuidas en las 5 macrozonas (explorables de forma directa en <strong>Galería Sonora</strong> y enlazadas al mapa) junto a <strong>{{N_SPEC}} espectrogramas STFT reales</strong> (0–12 kHz, remuestreo a 24 kHz, ventana Hann de 1.024 muestras con 50% de solapamiento, ventana ≤ 20 s) procesados previamente de forma reproducible para asegurar una visualización fluida en cualquier navegador sin depender de descargas masivas en tiempo real. Al seleccionar cualquier registro en el <strong>Visor y Espectro</strong>, el panel espectral se actualiza en paralelo con una lectura contextual que cruza su banda dominante con el piso vegetacional de <a class="cite-link" href="#ref-luebert2017" onclick="irARef('ref-luebert2017')">Luebert &amp; Pliscoff (2017)</a>, estatus SINAP y alcance físico del formato (<code>WAV</code>, <code>M4A</code>, <code>MP3</code>); los registros en <code>static.inaturalist.org</code> ({{RMS_INAT_STREAMS}} en RMS y {{N_CAROUSEL}}/{{N_CAROUSEL}} de la galería) se reproducen directamente, mientras los alojados en <a class="cite-link" href="#ref-xenocanto2026" onclick="irARef('ref-xenocanto2026')">Xeno-canto ({{CUTOFF_YEAR}})</a> o repositorios externos heredados disponen de enlace directo a su ficha oficial.
          </p>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec1')" type="button">Anterior: 1. Diagnóstico nacional</button>
          <button class="btn" onclick="irACapitulo('sec3')" type="button">Siguiente: 3. Calidad de datos y SBAP</button>
        </div>
      </section>

      <!-- CAPITULO 3 -->
      <section class="chapter" id="sec3">
        <article class="card prose">
          <div class="sec-kicker">Sección 3</div>
          <h2>Auditoría de calidad de datos, licencias y catálogo SBAP</h2>
          <p>
            Al integrar repositorios heterogéneos de biodiversidad, un mismo registro puede figurar duplicado entre plataformas cuando una observación ciudadana se exporta hacia agregadores globales. De no depurarse esa redundancia, los indicadores de riqueza y densidad territorial quedan sobreestimados. El procedimiento determinista de consolidación parsea el identificador numérico de <a class="cite-link" href="#ref-inat2026" onclick="irARef('ref-inat2026')">iNaturalist ({{CUTOFF_YEAR}})</a> desde los campos <code>occurrenceID</code> y <code>references</code> en las ocurrencias de <a class="cite-link" href="#ref-gbif2026" onclick="irARef('ref-gbif2026')">GBIF ({{CUTOFF_YEAR}})</a> antes de consultar la API directa de iNaturalist Chile, removiendo exactamente <strong>{{DUP_REMOVED}} registros duplicados</strong> y conservando <strong>{{GBIF_CL}}</strong> registros vía GBIF más <strong>{{INAT_CL}}</strong> exclusivos de iNaturalist (<strong>{{TOTAL_CHILE}} registros nacionales</strong>). El protocolo completo, sus reglas de cruce y los resúmenes de auditoría se publican en el repositorio para verificación independiente.
          </p>

          <h3>3.1. Composición por conjunto de datos origen (Tabla 3.1)</h3>
          <p>
            La Tabla 3.1 desagrega la contribución de cada fuente. <a class="cite-link" href="#ref-xenocanto2026" onclick="irARef('ref-xenocanto2026')">Xeno-canto ({{CUTOFF_YEAR}})</a> concentra {{XC_TOTAL}} registros en total: {{XC_BIRD_N}} audios en su colección ornitológica histórica (con {{XC_BIRD_MP3_PCT}} en formato MP3), {{XC_SC_N}} paisajes sonoros ambientales completos y {{XC_OTHER_N}} registros de anuros, ortópteros y quirópteros ({{XC_ALL_MP3_PCT}} en MP3 al considerar todas las colecciones). En contraste, iNaturalist aporta capturas contemporáneas con mayor proporción de archivos WAV sin pérdida ({{INAT_ALL_WAV}} registros WAV al sumar las ocurrencias indexadas en GBIF y las recuperadas directamente desde su interfaz de consulta).
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Fuente</th>
                  <th>Conjunto de datos (Dataset)</th>
                  <th>Total CL</th>
                  <th>WAV CL</th>
                  <th>M4A CL</th>
                  <th>MP3 CL</th>
                  <th>Total RMS</th>
                </tr>
              </thead>
              <tbody id="tblDatasetsBody"></tbody>
            </table>
          </div>

          <h3>3.2. Precisión temporal, incertidumbre espacial y licencias (Tabla 3.2)</h3>
          <p>
            La calibración rigurosa de modelos ecoacústicos requiere caracterizar la precisión temporal y posicional de cada observación. A escala nacional, el <strong>{{HORA_CL_PCT}}</strong> de los registros (y el <strong>{{HORA_RMS_PCT}}</strong> en la RMS) declara hora exacta de grabación; el porcentaje restante consigna únicamente fecha calendario, por lo que queda excluido de análisis de actividad circadiana. En la componente espacial, la mediana de incertidumbre declarada alcanza <strong>{{UNCERT_CL_M}} m</strong> para Chile y <strong>{{UNCERT_RMS_M}} m</strong> para la RMS. Asimismo, la auditoría geométrica detectó {{BORDER_QA}} registros históricos con anomalía de coordenada en origen fuera del polígono administrativo nacional (excluidos correctamente de la asignación regional) y {{SHARED_AUDIO_EXTRA}} grabaciones compartidas entre pares de observaciones multi-especie.
          </p>
          <p>
            Respecto de las condiciones de licenciamiento, la Tabla 3.2 indica que el {{PCT_NC_LICENSES}} de los archivos se distribuye bajo licencias Creative Commons no comerciales (<code>CC BY-NC</code>, <code>CC BY-NC-SA</code>, <code>CC BY-NC-ND</code>). Este marco habilita la investigación científica, la docencia y el entrenamiento de modelos académicos, restringiendo la redistribución o explotación comercial directa de grabaciones de terceros sin autorización de sus autores.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Licencia / Régimen de uso</th>
                  <th>Registros CL</th>
                  <th>% CL</th>
                  <th>WAV CL</th>
                  <th>Uso habilitado en investigación aplicada</th>
                </tr>
              </thead>
              <tbody id="tblLicenciasBody"></tbody>
            </table>
          </div>

          <div class="callout">
            <strong>Estándar de homologación taxonómica y alcance técnico de formatos WAV:</strong> Cada taxón fue enlazado por doble vía al código identificador de <a class="cite-link" href="#ref-col2026" onclick="irARef('ref-col2026')">Catalogue of Life ({{CUTOFF_YEAR}})</a> ({{PCT_COL}} de cobertura) y a la columna oficial <code>IDEspecie</code> del registro oficial de especies del <a class="cite-link" href="#ref-sbap2026" onclick="irARef('ref-sbap2026')">Geoportal SIB-SBAP ({{CUTOFF_YEAR}})</a> ({{PCT_SBAP}} de cobertura). La verificación técnica sobre la RMS confirmó <strong>0 URLs nulas</strong> ({{RMS_INAT_STREAMS}} alojadas en iNaturalist y {{RMS_XC_EXT}} en Xeno-canto), comprobando encabezados LPCM <code>RIFF/WAVE</code> (44,1 kHz / 16-bit en iNaturalist; 48–96 kHz / 24-bit en Xeno-canto), <code>MP3</code> y <code>M4A</code>, además de <strong>{{RMS_OBS_PHOTOS}} eventos sonoros con fotografía de campo</strong> asociada (correspondientes a {{RMS_UNIQUE_PHOTO_OBS}} observaciones únicas). No obstante, conservar formato <code>WAV</code> sin compresión garantiza fidelidad frente al recorte psicoacústico de <code>MP3/M4A</code>, <strong>pero no implica calibración acústica de micrófono</strong> ni nivel absoluto de presión sonora (dB SPL), dado que los dispositivos ciudadanos pueden aplicar ganancia automática (AGC) sin curva de respuesta conocida; las mediciones intersitio calibradas corresponden al protocolo autónomo de la Sección 6. Para los registros sin fotografía in situ (especialmente los {{RMS_XC_EXT}} de Xeno-canto), el enriquecimiento vía iNaturalist Taxa aporta fotografía referencial de la especie en el <strong>{{PCT_REF_IMG_RMS}}</strong> de la RMS, nombre común en español en el <strong>{{PCT_NAME_ES_RMS}}</strong> y estatus biogeográfico ({{RMS_ENDEMIC}} endémicos, {{RMS_NATIVE}} nativos y {{RMS_INTRODUCED}} introducidos). Asimismo, se documenta la sinonimia de transición taxonómica entre <em>Troglodytes aedon</em> ({{TROG_AEDON}} registros), <em>Troglodytes musculus</em> ({{TROG_MUSCULUS}}) y la subespecie <em>Troglodytes aedon musculus</em> ({{TROG_SUBSP}}) ({{TROG_SUM}} registros en conjunto para el chercán común en la RMS), evitando conteos artificialmente inflados al interpretar riqueza de especies.
          </div>

          <h3>3.3. Catálogo maestro homologado SBAP (IDEspecie) × Catalogue of Life × GBIF (Tabla 3.3)</h3>
          <p>
            El buscador siguiente permite consultar las especies registradas en Chile por nombre científico, nombre común en español, origen biogeográfico o llaves de interoperabilidad (por ejemplo, el zorzal común <em>Turdus falcklandii</em> corresponde a <code>IDEspecie 5006</code> en el SBAP, código <code>7CZ7W</code> en Catalogue of Life y <code>2490775</code> en GBIF).
          </p>
          <div style="margin:0.75rem 0; display:flex; gap:0.6rem; flex-wrap:wrap; align-items:center;">
            <input id="spSearch" type="text" placeholder="Filtrar por nombre científico o común, IDEspecie, código COL o familia..." oninput="renderSpeciesTable()" style="padding:0.45rem 0.7rem; border:1px solid #cbd5e1; border-radius:0.45rem; width:100%; max-width:360px; min-width:0; font-size:0.84rem;" />
            <select id="spOrigin" onchange="renderSpeciesTable()" style="padding:0.45rem 0.65rem; border:1px solid #cbd5e1; border-radius:0.45rem; font-size:0.82rem; background:#ffffff;">
              <option value="ALL">Todos los orígenes</option>
              <option value="Endémica">Solo endémicas</option>
              <option value="Nativa">Solo nativas</option>
              <option value="Introducida">Solo introducidas</option>
            </select>
            <span id="spCountLabel" style="font-size:0.8rem; color:#475569;"></span>
          </div>

          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>IDEspecie (SBAP)</th>
                  <th>Código COL</th>
                  <th>Código GBIF</th>
                  <th>Especie canónica</th>
                  <th>Nombre común</th>
                  <th>Origen</th>
                  <th>Familia</th>
                  <th>Audios CL</th>
                  <th>WAV CL</th>
                  <th>Audios RMS</th>
                  <th>WAV RMS</th>
                  <th>Periodo</th>
                </tr>
              </thead>
              <tbody id="speciesTbody"></tbody>
            </table>
          </div>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec2')" type="button">Anterior: 2. Arquitectura del Visor</button>
          <button class="btn" onclick="irACapitulo('sec4')" type="button">Siguiente: 4. Formulación matemática</button>
        </div>
      </section>

      <!-- CAPITULO 4 -->
      <section class="chapter" id="sec4">
        <article class="card prose">
          <div class="sec-kicker">Sección 4</div>
          <h2>Algoritmo de captura, formulación matemática e invariantes ecoacústicos</h2>
          <p>
            Para transformar grabaciones de campo en métricas comparables entre sitios y temporadas, la ecoacústica calcula descriptores matemáticos sobre el espectrograma. En este trabajo distinguimos tres planos metodológicos que no conviene mezclar: (i) la visualización exploratoria STFT en archivos ciudadanos ya grabados; (ii) el cálculo cuantitativo de índices físicos, restringido a <code>WAV</code> sin compresión capturados con micrófonos de respuesta conocida, ganancia fija y calibración de nivel ($\text{dB SPL}$); y (iii) los modelos estadísticos de presencia taxonómica, donde sí es válido incorporar registros comprimidos verificados. Asimismo, los índices clásicos presentados abajo constituyen la <strong>especificación operacional para análisis cuantitativo y monitoreo pasivo</strong>, no valores atribuidos de manera indiscriminada a grabaciones ciudadanas heterogéneas.
          </p>

          <div class="eq-box">
            <div class="eq-title">1. Criterio de Nyquist, transformada de Fourier de tiempo corto (STFT) y parámetros del visor</div>
            <p class="eq-plain">Para reconstruir fielmente una señal acústica de frecuencia máxima $f_{\max}$ sin solapamiento espectral (<em>aliasing</em>), la frecuencia de muestreo debe satisfacer $f_s \ge 2 f_{\max}$. En el analizador espectral de este observatorio se remuestrea cada audio a $f_s = 24\text{ kHz}$ ($f_{\max} = 12\text{ kHz}$), aplicando ventana de Hann de longitud $N_{\text{FFT}} = 1024$ muestras con salto $H = 512$ ($50\%$ de solapamiento, $\le 20\text{ s}$), lo que entrega resolución espectral $\Delta f = 23{,}44\text{ Hz}$ y temporal $\Delta t = 21{,}33\text{ ms}$:</p>
            $$f_s \ge 2\,f_{\max}, \qquad X(m, k) = \sum_{n=0}^{N_{\text{FFT}}-1} x[n + mH]\,w[n]\,e^{-j\frac{2\pi k n}{N_{\text{FFT}}}}, \qquad \Delta f = \frac{f_s}{N_{\text{FFT}}}, \quad \Delta t = \frac{H}{f_s}$$
            <p style="font-size:0.83rem; color:#475569; margin:0.35rem 0 0 0;">Para aves, anfibios e insectos audibles en Chile bastan $f_s \in [24, 48]\text{ kHz}$; el monitoreo de ecolocalización ultrasónica de quirópteros exige $f_s \ge 192\text{ kHz}$ (<a class="cite-link" href="#ref-villanueva2011" onclick="irARef('ref-villanueva2011')">Villanueva-Rivera et al., 2011</a>; <a class="cite-link" href="#ref-hill2018" onclick="irARef('ref-hill2018')">Hill et al., 2018</a>).</p>
          </div>

          <div class="eq-box">
            <div class="eq-title">2. Índice de Diferencia Sonora Normalizada (NDSI)</div>
            <p class="eq-plain">Cuantifica el balance relativo de densidad espectral de potencia lineal $S(f)$ (W/Hz o potencia $\lvert X \rvert^2$ promediada por Welch, nunca en $\text{dB}$ logarítmicos negativos) entre la banda biofónica canónica $[2, 11]\text{ kHz}$ y la banda antropofónica $[1, 2]\text{ kHz}$:</p>
            $$\text{NDSI} = \frac{B - A}{B + A} \in [-1, +1], \qquad A = \sum_{f_k \in [1, 2]\text{ kHz}} S(f_k)\,\Delta f, \quad B = \sum_{f_k \in [2, 11]\text{ kHz}} S(f_k)\,\Delta f$$
            <p style="font-size:0.83rem; color:#475569; margin:0.35rem 0 0 0;">Formulación canónica de <a class="cite-link" href="#ref-kasten2012" onclick="irARef('ref-kasten2012')">Kasten et al. (2012)</a>. En ecosistemas chilenos con viento fuerte o caudales torrenciales, parte de la geofonía ($&lt; 1{,}2\text{ kHz}$) invadirá $A$, y en vías urbanas chilenas el tráfico denso alcanza $2{,}5\text{ kHz}$; por ello la interpretación territorial del NDSI debe contrastarse siempre con la banda visual geofónica ($&lt; 1{,}2\text{ kHz}$) y la Tabla 4.1.</p>
          </div>

          <div class="eq-box">
            <div class="eq-title">3. Índice de Complejidad Acústica (ACI)</div>
            <p class="eq-plain">Evalúa la variabilidad temporal relativa de las intensidades espectrales lineales $I_{k,t} = \lvert X(t, k)\rvert^2 \ge 0$ (escala lineal, nunca $\text{dBFS}$) en ventanas temporales de agrupación $J$ (típicamente bloques de $5\text{ s}$ sobre intervalos $\Delta f \approx 23{,}4\text{ Hz}$ o $46{,}9\text{ Hz}$) para distinguir vocalizaciones biológicas moduladas frente a ruido estacionario:</p>
            $$\text{ACI}_{k,j} = \frac{\sum_{t=1}^{n_j-1} \lvert I_{k,t+1} - I_{k,t} \rvert}{\sum_{t=1}^{n_j} I_{k,t}}, \qquad \text{ACI}_{\text{total}} = \sum_{j=1}^{M} \sum_{k=1}^{K} \text{ACI}_{k,j}$$
            <p style="font-size:0.83rem; color:#475569; margin:0.35rem 0 0 0;">Introducido por <a class="cite-link" href="#ref-pieretti2011" onclick="irARef('ref-pieretti2011')">Pieretti et al. (2011)</a>. Para comparar campañas intersitio deben mantenerse idénticos duración de grabación, $N_{\text{FFT}}$, $n_j$ y paso temporal $J$.</p>
          </div>

          <div class="eq-box">
            <div class="eq-title">4. Índice Bioacústico (BIO) y Diversidad Acústica (ADI)</div>
            <p class="eq-plain">BIO calcula el área bajo la curva del espectro medio en decibelios ($\bar{S}_{\text{dB}}(f)$) por sobre su nivel base mínimo $S_{\min} = \min_{f \in [2,8]\text{ kHz}} \bar{S}_{\text{dB}}(f)$ en $\text{dB}\cdot\text{kHz}$ (banda aviar $2\text{–}8\text{ kHz}$), mientras ADI calcula la entropía de Shannon sobre $B = 10$ bandas discretas de $1\text{ kHz}$ ($0\text{–}10\text{ kHz}$), donde $p_b$ es la proporción de celdas STFT en la banda $b$ que supera un umbral de amplitud definido (usualmente $\theta = -50\text{ dBFS}$):</p>
            $$\text{BIO} = \sum_{f_k \in [2, 8]\text{ kHz}} \big(\bar{S}_{\text{dB}}(f_k) - S_{\min}\big)\,\Delta f_{\text{kHz}}, \qquad \text{ADI} = -\sum_{b=1}^{10} p_b \ln(p_b)$$
            <p style="font-size:0.83rem; color:#475569; margin:0.35rem 0 0 0;">Propuestos por <a class="cite-link" href="#ref-boelman2007" onclick="irARef('ref-boelman2007')">Boelman et al. (2007)</a> y <a class="cite-link" href="#ref-villanueva2011" onclick="irARef('ref-villanueva2011')">Villanueva-Rivera et al. (2011)</a>, respectivamente. En sensores heterogéneos sin calibración absoluta, $S_{\min}$ actúa como normalización relativa de piso de ruido dentro de cada audio.</p>
          </div>

          <div class="eq-box">
            <div class="eq-title">5. Formulación metodológica propuesta: modelo jerárquico de ocupación (fase de monitoreo pasivo)</div>
            <p class="eq-plain">Esta ecuación fija la <strong>especificación estadística propuesta para la etapa de monitoreo autónomo sistemático (Sección 6)</strong>, y no un modelo ya estimado sobre los registros ciudadanos oportunistas (que carecen de visitas repetidas estandarizadas y supuesto de cierre poblacional), para desacoplar la ocupación latente ($\psi_i$) de la probabilidad de detección acústica ($p_{ij}$):</p>
            $$\text{logit}(\psi_i) = \beta_0 + \mathbf{X}_i^\top \boldsymbol{\beta}_{\text{SBAP}}, \qquad \text{logit}(p_{ij}) = \alpha_0 + \alpha_1 \ln(E_{ij} + 1) + \alpha_2\,\text{antropofonía}_i$$
            <p style="font-size:0.83rem; color:#475569; margin:0.35rem 0 0 0;">Basado en <a class="cite-link" href="#ref-mackenzie2002" onclick="irARef('ref-mackenzie2002')">MacKenzie et al. (2002)</a>: $\mathbf{X}_i$ incorpora covariables del SBAP, pisos vegetacionales (<a class="cite-link" href="#ref-luebert2017" onclick="irARef('ref-luebert2017')">Luebert &amp; Pliscoff, 2017</a>) y campos geotensoriales de heterogeneidad territorial (<a class="cite-link" href="#ref-treimun2025" onclick="irARef('ref-treimun2025')">Treimun Ríos, 2025</a>), en tanto $E_{ij}$ controla el esfuerzo efectivo por visita y estación.</p>
          </div>

          <h3>4.1. Matriz maestra de bandas espectrales, convenciones e índices (Tabla 4.1)</h3>
          <p>
            Para eliminar toda ambigüedad entre la lectura visual de los espectrogramas del <a href="#visor" onclick="event.preventDefault(); irAVista('visor')"><strong>Visor y Espectro</strong></a> (Sección 2), la Lámina 1.1 y las fórmulas ecoacústicas anteriores, la Tabla 4.1 fija qué intervalos frecuenciales operan únicamente como partición descriptiva y cuáles intervienen en los índices matemáticos. <strong>Advertencia de no exclusividad ecológica:</strong> estas bandas constituyen referencias heurísticas; en terreno existen armónicos, variaciones por edad o distancia y superposiciones entre gremios, de modo que un pico espectral en una banda nunca acredita por sí solo la presencia de un taxón sin validación de la señal o del contexto biogeográfico.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Convención / Módulo</th>
                  <th>Intervalo frecuencial</th>
                  <th>Rol en el observatorio</th>
                  <th>Referente principal o criterio operacional</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Visual STFT · Banda 1</strong></td>
                  <td><code>0,05 – 1,2 kHz</code></td>
                  <td>Partición descriptiva (Geofonía basal)</td>
                  <td>Viento en follaje, caudales fluviales, oleaje, rapaces graves y ruido basal urbano</td>
                </tr>
                <tr>
                  <td><strong>Visual STFT · Banda 2</strong></td>
                  <td><code>1,2 – 2,5 kHz</code></td>
                  <td>Partición descriptiva (Anfibios y aves graves)</td>
                  <td>Sapos nativos, rinocríptidos de canto grave y zona superior de enmascaramiento vial</td>
                </tr>
                <tr>
                  <td><strong>Visual STFT · Banda 3</strong></td>
                  <td><code>2,5 – 7,5 kHz</code></td>
                  <td>Partición descriptiva (Paseriformes y cantos medios)</td>
                  <td>Coro de paseriformes chilenos, palustres y llamados sociales audibles de quirópteros</td>
                </tr>
                <tr>
                  <td><strong>Visual STFT · Banda 4</strong></td>
                  <td><code>7,5 – 12,0 kHz</code></td>
                  <td>Partición descriptiva (Insectos y lluvia fina)</td>
                  <td>Estridulación de cigarras y ortópteros, granizo e impacto fino de precipitación</td>
                </tr>
                <tr>
                  <td><strong>Índice NDSI</strong></td>
                  <td><code>1–2 kHz</code> vs <code>2–11 kHz</code></td>
                  <td>Cálculo cuantitativo ($S(f)$ lineal)</td>
                  <td>Escala canónica de Kasten et al. (2012); requiere control previo de geofonía $&lt;1{,}2\text{ kHz}$</td>
                </tr>
                <tr>
                  <td><strong>Índice BIO</strong></td>
                  <td><code>2 – 8 kHz</code></td>
                  <td>Cálculo cuantitativo ($\text{dB}\cdot\text{kHz}$)</td>
                  <td>Banda aviar de Boelman et al. (2007) sobre piso relativo $S_{\min}$ del archivo WAV</td>
                </tr>
                <tr>
                  <td><strong>Índice ADI</strong></td>
                  <td><code>0 – 10 kHz</code> ($10\times 1\text{ kHz}$)</td>
                  <td>Cálculo cuantitativo (entropía $H'$)</td>
                  <td>Equitatividad frecuencial de Villanueva-Rivera et al. (2011) bajo umbral $-50\text{ dBFS}$</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h3>4.2. Evaluación técnica sobre modulación, filtrado y limpieza acústica del espécimen</h3>
          <p>
            Una pregunta operativa recurrente en bioacústica aplicada es si la cadena algorítmica debe modular o filtrar el audio para suprimir el ruido ambiental y aislar la vocalización del individuo antes de reproducirlo. En el diseño actual de este observatorio <strong>no se aplica ninguna ecualización, sustracción espectral ni modulación digital previa</strong>: tanto los metadatos indexados como los flujos reproducidos en la Sección 2 conservan íntegramente la grabación original provista por iNaturalist y Xeno-canto.
          </p>
          <p>
            Preservar la onda acústica cruda responde a un criterio metodológico estricto: cualquier transformación no lineal aplicada de forma destructiva sobre el archivo fuente introduce distorsiones de fase o artefactos espectrales que invalidan la comparación intersitio de $\text{NDSI}$, $\text{ACI}$ y $\text{ADI}$. No obstante, cuando el objetivo es la <strong>escucha focalizada de un espécimen</strong> en ambientes ruidosos o señales ultrasónicas, el análisis de procesamiento digital distingue tres operaciones y su respectiva condición de validez:
          </p>

          <div class="eq-box">
            <div class="eq-title">A. Filtrado pasa-banda lineal no destructivo y sustracción espectral (Wiener)</div>
            <p class="eq-plain">Para atenuar antropofonía grave ($&lt; 1{,}2\text{ kHz}$) y aislar vocalizaciones biológicas ($[f_1, f_2]$) sin deformar la fase, se emplea un filtro pasa-banda lineal $H_{\text{BP}}(f)$. Cuando existe ruido estacionario dentro de la propia banda del canto, la ganancia espectral de Wiener $G(m,k)$ pondera cada celda tiempo–frecuencia según el perfil estimado de ruido $\hat{S}_{nn}(k)$:</p>
            $$Y_{\text{BP}}(m, k) = H_{\text{BP}}(k)\,X(m, k), \qquad G_{\text{Wiener}}(m, k) = \max\!\left(1 - \alpha\,\frac{\hat{S}_{nn}(k)}{\lvert X(m, k)\rvert^2},\;\beta\right)$$
            <p style="font-size:0.83rem; color:#475569; margin:0.35rem 0 0 0;">Mientras el filtro lineal $H_{\text{BP}}$ conserva intacta la estructura temporal en banda útil, la sustracción espectral con piso $\beta \in [0{,}05, 0{,}15]$ mejora la inteligibilidad auditiva humana pero atenúa fluctuaciones débiles del canto e introduce ruido residual artificial (<em>musical noise</em>), alterando directamente el cálculo de $\text{ACI}$ y $\text{BIO}$.</p>
          </div>

          <div class="callout">
            <strong>Regla de bifurcación señal–audición y señales ultrasónicas:</strong> Todo análisis cuantitativo o entrenamiento acústico (como BirdNET) debe ejecutarse sobre el archivo WAV original sin filtrar. Para audición humana focalizada, cualquier modulación (como un filtro pasa-banda en tiempo real o la expansión temporal $M\times$, $f'_s = f_s / M$, necesaria para llevar señales ultrasónicas de quirópteros sobre $20\text{ kHz}$ al rango audible) debe aplicarse únicamente sobre una copia efímera o capa de escucha reversible, nunca sobrescribiendo ni alterando la integridad de los archivos originales alojados en repositorios externos.
          </div>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec3')" type="button">Anterior: 3. Calidad y SBAP</button>
          <button class="btn" onclick="irACapitulo('sec5')" type="button">Siguiente: 5. Diagnóstico Piloto RMS</button>
        </div>
      </section>

      <!-- CAPITULO 5 -->
      <section class="chapter" id="sec5">
        <article class="card prose">
          <div class="sec-kicker">Sección 5</div>
          <h2>Diagnóstico territorial del Piloto Región Metropolitana (RMS)</h2>
          <p>
            La Región Metropolitana concentra <strong>{{TOTAL_RMS}} eventos sonoros</strong> ({{YEAR_SPAN_RMS}}), con <strong>{{WAV_RMS}} archivos <code>WAV</code></strong> sin pérdida y <strong>{{EN_SINAP_RMS}} registros</strong> dentro del <code>SINAP</code> oficial (<a class="cite-link" href="#ref-sbap2026" onclick="irARef('ref-sbap2026')">SIB-SBAP, {{CUTOFF_YEAR}}</a>). Optamos por iniciar el pilotaje en esta región porque concentra, en distancias cortas, gradientes marcados desde la trama urbana de Santiago hacia humedales periurbanos, bosque esclerófilo y alta montaña, condición apropiada para calibrar modelos antes de extenderlos al resto del país.
          </p>

          <h3>5.1. Estacionalidad anual y sesgo horario de la captura ciudadana</h3>
          <p>
            La Figura 5.1 describe la fenología acústica propia del clima mediterráneo: los registros vocales se intensifican entre septiembre y diciembre (período reproductivo primaveral, arribo de aves migratorias como el fío-fío y mayor actividad de anfibios) y descienden en otoño e invierno. En contraste, la Figura 5.2 evidencia un sesgo antrópico marcado: el esfuerzo de captura ciudadana se concentra en horas vespertinas de esparcimiento público y no en las franjas de máxima actividad vocal biológica.
          </p>

          <div class="chart-grid">
            <div>
              <div class="fig-caption"><strong>Figura 5.1.</strong> Fenología mensual de registros sonoros en RMS (ene–dic).</div>
              <div class="chart-box" id="chartMonthlyRms"></div>
            </div>
            <div>
              <div class="fig-caption"><strong>Figura 5.2.</strong> Distribución por franja horaria en RMS (n = {{HR_RMS_N}} con hora exacta).</div>
              <div class="chart-box" id="chartHorariosRms"></div>
            </div>
          </div>

          <div class="callout">
            <strong>Sesgo circadiano detectado:</strong> De los {{HR_RMS_N}} registros con hora exacta en la RMS, el <strong>{{PCT_HR_TARDE}} ({{HR_TARDE_N}})</strong> fue grabado en la tarde (13–17 h) y solo el <strong>{{PCT_HR_AMANE}} ({{HR_AMANE_N}})</strong> en el amanecer (06–09 h), mientras que noche y madrugada combinadas suman apenas <strong>{{HR_NOCHE_N}} registros ({{PCT_HR_NOCHE}})</strong>. Esto subestima sistemáticamente el coro matinal de paseriformes, la actividad crepuscular de aves rapaces nocturnas y los coros de anfibios y quirópteros, justificando la instalación de sensores autónomos programados en terreno (<a class="cite-link" href="#ref-hill2018" onclick="irARef('ref-hill2018')">Hill et al., 2018</a>).
          </div>

          <h3>5.2. Cobertura por piso vegetacional de Luebert &amp; Pliscoff (Tabla 5.1)</h3>
          <p>
            Al cruzar los puntos de la RMS con la cartografía oficial de ecosistemas terrestres (<a class="cite-link" href="#ref-luebert2017" onclick="irARef('ref-luebert2017')">Luebert &amp; Pliscoff, 2017</a>), se observa que <strong>{{URB_RMS_N}} eventos ({{PCT_URB_RMS}})</strong> ocurren dentro de la matriz urbana o agrícola sin piso vegetacional remanente. Entre los ecosistemas nativos destaca el <em>Bosque espinoso mediterráneo interior</em> (<code>P32</code>, {{P32_AUDIOS}} audios y {{P32_WAV}} <code>WAV</code>), impulsado por la alta visitación al Humedal de Batuco en Lampa; en el extremo opuesto, el emblemático <em>Bosque caducifolio mediterráneo costero de Nothofagus macrocarpa</em> (<code>P46</code>, roble de Santiago) suma apenas {{P46_AUDIOS}} audios ({{P46_WAV}} <code>WAV</code>).
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Código SBAP</th>
                  <th>Cód. L&amp;P</th>
                  <th>Piso vegetacional (Luebert &amp; Pliscoff)</th>
                  <th>Formación</th>
                  <th>Audios RMS</th>
                  <th>WAV RMS</th>
                  <th>IDEspecie únicas</th>
                </tr>
              </thead>
              <tbody id="tblEcosistemasRmsBody"></tbody>
            </table>
          </div>

          <h3>5.3. Brechas en áreas protegidas SINAP de la RMS (Tabla 5.2)</h3>
          <p>
            La Tabla 5.2 constituye un insumo operativo directo para planificar el levantamiento en terreno. {{SINAP_RMS_BASE_CLAUSE_HTML}}, {{SINAP_RMS_SILENT_CLAUSE_HTML}}.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Área Protegida (SINAP / SBAP)</th>
                  <th>Categoría</th>
                  <th>Superficie (ha)</th>
                  <th>Audios</th>
                  <th>WAV</th>
                  <th>Especies SBAP</th>
                  <th>Estado diagnóstico</th>
                </tr>
              </thead>
              <tbody id="sinapRmsTbody"></tbody>
            </table>
          </div>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec4')" type="button">Anterior: 4. Formulación</button>
          <button class="btn" onclick="irACapitulo('sec6')" type="button">Siguiente: 6. Protocolo e integración SIG</button>
        </div>
      </section>

      <!-- CAPITULO 6 -->
      <section class="chapter" id="sec6">
        <article class="card prose">
          <div class="sec-kicker">Sección 6</div>
          <h2>Protocolo de monitoreo pasivo nacional, diseño muestral e integración SIG</h2>
          <p>
            Para superar los sesgos de horario y accesibilidad de los registros ciudadanos a lo largo del país, el paso siguiente hacia la investigación aplicada consiste en desplegar campañas de <strong>Monitoreo Acústico Pasivo (MAP)</strong> en gradientes contrastantes desde el Piloto RMS hacia las cinco macrozonas de Chile. Esto se logra instalando grabadoras autónomas de bajo costo y bajo consumo (<a class="cite-link" href="#ref-hill2018" onclick="irARef('ref-hill2018')">Hill et al., 2018</a>; <a class="cite-link" href="#ref-hill2019" onclick="irARef('ref-hill2019')">Hill et al., 2019</a>) programadas para grabar de manera automática en ciclos intermitentes (por ejemplo, 1 minuto cada 10 minutos durante 24 horas), técnica conocida como <em>duty cycling</em> que permite autonomías de semanas sin saturar baterías ni tarjetas de memoria.
          </p>
          <p>
            Cada archivo debe registrarse obligatoriamente en formato <code>WAV</code> sin compresión e incrustar sus coordenadas, fecha exacta, temperatura y ganancia del micrófono dentro del propio encabezado mediante el estándar abierto <strong>GUANO</strong> (<a class="cite-link" href="#ref-guano2017" onclick="irARef('ref-guano2017')">Riggs, 2017</a>). Luego, los cientos de horas recolectadas pueden ser tamizados automáticamente con modelos de aprendizaje profundo como <strong>BirdNET</strong> (<a class="cite-link" href="#ref-kahl2021" onclick="irARef('ref-kahl2021')">Kahl et al., 2021</a>) y resumidos en cápsulas temporales mediante métodos de <em>time-lapse</em> sonoro probados en Chile (<a class="cite-link" href="#ref-otondo2021" onclick="irARef('ref-otondo2021')">Otondo et al., 2021</a>), validando manualmente una submuestra para medir precisión y exhaustividad.
          </p>

          <h3>6.1. Diseño estratificado en el piloto RMS y escalamiento nacional por macrozonas (Tablas 6.1 y 6.2)</h3>
          <p>
            La Tabla 6.1 ordena cuatro estratos territoriales reales en la RMS que permiten someter a prueba tanto hipótesis ecológicas (efecto del ruido urbano y cobertura vegetal) como el llenado de brechas del SBAP.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Estrato del gradiente RMS</th>
                  <th>Sitios sugeridos de contraste</th>
                  <th>Hipótesis ecoacústica</th>
                  <th>Protocolo operativo (ARU)</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>1. Matriz urbana / Cerros Isla</strong></td>
                  <td>Cerro San Cristóbal, Santa Lucía, Renca, Chena</td>
                  <td>$\text{NDSI} &lt; 0$ por banda $1\text{–}2\text{ kHz}$; desplazamiento espectral o temporal en aves urbanas (<code>7CZ7W</code>, <code>5D763</code>).</td>
                  <td>WAV 48 kHz / 16-bit, 1 min c/10 min, 24 h (3–7 días).</td>
                </tr>
                <tr>
                  <td><strong>2. Humedal periurbano</strong></td>
                  <td>S.N. Laguna de Batuco (Lampa), Tranque Carén</td>
                  <td>Máximo <code>ACI</code> y riqueza biofónica al amanecer; alta densidad de <code>WAV</code> previos para validar clasificadores.</td>
                  <td>Grilla de 3–4 nodos ($\ge 300\text{ m}$), enfoque coro amanecer/atardecer.</td>
                </tr>
                <tr>
                  <td><strong>3. Bosque esclerófilo con línea base</strong></td>
                  <td>P.N. Río Clarillo, S.N. Yerba Loca, Quebrada de Macul</td>
                  <td>Comparación directa entre riqueza observada en ciencia ciudadana vs. tasa de detección pasiva continua.</td>
                  <td>Transecto altitudinal con metadatos <strong>GUANO</strong> embebidos.</td>
                </tr>
                <tr>
                  <td><strong>4. Áreas SINAP en silencio de datos</strong></td>
                  <td>M.N. El Morado, R.N. Roblería del Cobre de Loncha, R.N. Las Torcazas de Pirque</td>
                  <td>Llenado de brecha oficial SBAP (0 audios actuales); levantamiento de línea base para pisos andinos y caducifolios.</td>
                  <td>Campaña estacional (primavera-verano), respaldo <code>WAV + GUANO</code>.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <p style="margin-top:0.85rem;">
            La <strong>Tabla 6.2</strong> proyecta ese protocolo piloto hacia las cinco macrozonas del país y los ecosistemas insulares, focalizando las unidades SINAP con brecha total y los gremios acústicos críticos.
          </p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Macrozona nacional</th>
                  <th>Unidades SINAP prioritarias (en silencio o baja densidad WAV)</th>
                  <th>Objetivo acústico y geofonía crítica</th>
                  <th>Ajuste técnico de muestreo</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Norte Grande</strong></td>
                  <td>P.N. Llullaillaco, P.N. Salar del Huasco, R.N. Los Flamencos, R.N. Las Vicuñas</td>
                  <td>Humedales altoandinos, oasis de niebla y régimen eólico de salares (&lt;1,2 kHz).</td>
                  <td>Protección antiviento reforzada (<em>windscreen</em> denso); foco crepuscular y salares.</td>
                </tr>
                <tr>
                  <td><strong>Norte Chico</strong></td>
                  <td>P.N. Pan de Azúcar, P.N. Llanos de Challe, R.N. Pingüino de Humboldt, P.N. Bosque Fray Jorge</td>
                  <td>Afloramientos costeros, anfibios de quebradas semiáridas y bosque relicto de neblina.</td>
                  <td>Muestreo estacional de invierno-primavera (desierto florido y quebradas húmedas).</td>
                </tr>
                <tr>
                  <td><strong>Zona Central e Insular</strong></td>
                  <td>R.N. Lago Peñuelas, P.N. Archipiélago de Juan Fernández, P.N. Rapa Nui, P.N. Radal Siete Tazas</td>
                  <td>Contraste urbe–bosque esclerófilo, avifauna insular endémica y humedales costeros.</td>
                  <td>Grillas replicadas urbano–protegido; control de marejada y ruido portuario/aéreo.</td>
                </tr>
                <tr>
                  <td><strong>Zona Sur</strong></td>
                  <td>P.N. Nahuelbuta, P.N. Tolhuaca, P.N. Villarrica, P.N. Hornopirén, R.N. Futaleufú</td>
                  <td>Anfibios endémicos de bosque templado, rinocríptidos de sotobosque y precipitación intensa.</td>
                  <td>Micrófonos hidrofóbicos e inspectores de lluvia intensa en banda &gt;7,5 kHz.</td>
                </tr>
                <tr>
                  <td><strong>Zona Austral</strong></td>
                  <td>P.N. Laguna San Rafael, P.N. Kawésqar, P.N. Alberto de Agostini, P.N. Yendegaia</td>
                  <td>Bosques subantárticos, turberas, geofonía glaciar e invasores patagónicos.</td>
                  <td>Baterías de litio para baja temperatura y ventanas extendidas en canales australes.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="callout">
            <strong>Integración en Sistemas de Información Geográfica (SIG):</strong> La base espacial y temporal de Chile ({{N_REGIONES}} regiones, {{SINAP_TOTAL}} áreas SINAP, {{N_PISOS_CL}} pisos vegetacionales y sitios Ramsar/Biósfera) junto al detalle metropolitano se encuentra compilada en un modelo cartográfico interoperable bajo proyección geográfica WGS 84 (<code>EPSG:4326</code>) y métrica UTM Huso 19 Sur (<code>EPSG:32719</code>) con atributo temporal estandarizado para análisis en series de tiempo.
          </div>

          <details class="pilot-submit-box no-print" id="pilotCitizenDetails" ontoggle="if(this.open) setTimeout(initCitizenPilotOnce, 80)">
            <summary>6.2. Estación piloto de registro ciudadano georreferenciado (Todo Chile e Islas · sin servidor)</summary>
            <p style="font-size:0.84rem; color:#334155; margin-top:0.6rem;">
              Este módulo experimental funciona en las <strong>16 regiones de Chile y territorios insulares</strong> (Rapa Nui, Juan Fernández y Territorio Antártico). Permite marcar coordenadas exactas en el mapa o usar el GPS del dispositivo para aportar grabaciones de terreno (lluvia, granizo, viento en quebradas, ríos o vocalizaciones) y visualizar sus frecuencias en tiempo real, generando una ficha geográfica interoperable lista para compartir sin depender de servidores propios.
            </p>
            <div class="pilot-grid">
              <div>
                <div style="margin-bottom:0.45rem; display:flex; gap:0.5rem; align-items:center; flex-wrap:wrap;">
                  <label style="font-size:0.75rem; font-weight:600; color:#334155;">Enfocar mapa en:
                    <select id="citScopeSelect" onchange="focusCitizenMapScope(this.value)" style="margin-left:0.35rem; padding:0.3rem 0.5rem; border:1px solid #cbd5e1; border-radius:0.35rem; font-size:0.78rem; background:#ffffff;">
                      <option value="Zona Central / RMS">Zona Central / RMS (Piloto)</option>
                      <option value="Todo Chile (Vista país)">Todo Chile (Vista país)</option>
                      <option value="Norte Grande">Norte Grande (Arica · Tarapacá · Antofagasta)</option>
                      <option value="Norte Chico">Norte Chico (Atacama · Coquimbo)</option>
                      <option value="Zona Sur">Zona Sur (Ñuble a Los Lagos)</option>
                      <option value="Zona Austral">Zona Austral (Aysén · Magallanes)</option>
                      <option value="Rapa Nui / Isla de Pascua">Chile Insular · Rapa Nui</option>
                      <option value="Archipiélago Juan Fernández">Chile Insular · Juan Fernández</option>
                      <option value="Territorio Antártico Chileno">Territorio Antártico Chileno</option>
                    </select>
                  </label>
                </div>
                <div id="citizenMap" aria-label="Mapa selector de coordenadas para registro ciudadano en todo Chile"></div>
                <div style="display:flex; gap:0.5rem; flex-wrap:wrap; align-items:center; margin-top:0.5rem;">
                  <button class="btn" type="button" onclick="useBrowserGeolocation()">Usar mi ubicación GPS</button>
                  <span class="mono" id="citCoordLabel" style="font-size:0.75rem; color:#334155;">Haga clic en el mapa: -33.4489, -70.6693</span>
                </div>
              </div>
              <div class="pilot-form-fields">
                <label>Tipo de fenómeno sonoro
                  <select id="citType">
                    <option value="Geofonía · Precipitación y granizo">Geofonía · Precipitación, lluvia o granizo</option>
                    <option value="Geofonía · Régimen eólico">Geofonía · Viento en cordillera, salar o follaje</option>
                    <option value="Geofonía · Hidrología fluvial">Geofonía · Río, estero, glaciar o quebrada</option>
                    <option value="Geofonía · Litoral y oleaje">Geofonía · Litoral, roquerío y oleaje</option>
                    <option value="Biofonía · Avifauna / anfibios / mamíferos">Biofonía · Vocalización de fauna</option>
                  </select>
                </label>
                <label>Localidad / Comuna / Región o Territorio Insular
                  <input id="citPlace" type="text" placeholder="Ej. P.N. Conguillío (La Araucanía) o Rapa Nui — bosque / borde costero" />
                </label>
                <label>Archivo de audio local de prueba (.wav, .mp3, .m4a)
                  <input id="citAudioFile" type="file" accept="audio/*" onchange="previewCitizenAudio(this)" />
                </label>
                <audio id="citAudioPlayer" controls style="width:100%; height:34px; margin-top:0.4rem; display:none;"></audio>
                <canvas id="liveSpecCanvas" width="460" height="120" style="display:none;"></canvas>
                <div id="citLiveStatus" style="font-size:0.72rem; color:#475569; margin-top:0.25rem;">Seleccione un audio local para visualizar su espectro FFT en tiempo real.</div>
                <label>Observación de terreno
                  <textarea id="citNotes" rows="2" placeholder="Condición climática, hora aproximada, especie o intensidad del fenómeno..."></textarea>
                </label>
                <div style="margin-top:0.65rem; display:flex; gap:0.55rem; flex-wrap:wrap;">
                  <button class="btn btn-dark" type="button" onclick="downloadCitizenGeoJSON()" title="Descarga la ubicación y metadatos del registro en formato geográfico abierto GeoJSON">Descargar punto geográfico</button>
                  <button class="btn" type="button" onclick="openCitizenGithubIssue()">Preparar aporte en GitHub ↗</button>
                </div>
              </div>
            </div>
          </details>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec5')" type="button">Anterior: 5. Piloto RMS</button>
          <button class="btn" onclick="irACapitulo('sec7')" type="button">Siguiente: 7. Iniciativas en Chile</button>
        </div>
      </section>

      <!-- CAPITULO 7: ECOSISTEMA NACIONAL -->
      <section class="chapter" id="sec7">
        <article class="card prose">
          <div class="sec-kicker">Sección 7</div>
          <h2>Ecosistema nacional de plataformas, mapas sonoros e iniciativas bioacústicas</h2>
          <p>
            El desarrollo de la bioacústica y de la cartografía sonora en Chile reúne iniciativas artísticas, laboratorios universitarios, redes de ciencia ciudadana, plataformas de evaluación ambiental y pilotos en áreas protegidas. Sin embargo, estas iniciativas operan por separado: las colecciones patrimoniales suelen carecer de codificación taxonómica estándar y los repositorios académicos permanecen acotados a sitios experimentales específicos. La Tabla 7.1 sistematiza los {{N_INICIATIVAS}} referentes nacionales activos verificados y provee acceso directo a cada sitio.
          </p>

          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Iniciativa o plataforma</th>
                  <th>Institución o nodo</th>
                  <th>Enfoque predominante</th>
                  <th>Cobertura territorial y temática</th>
                  <th>Vínculo</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Audiomapa</strong> (<a class="cite-link" href="#ref-audiomapa2024" onclick="irARef('ref-audiomapa2024')">2024</a>)</td>
                  <td>Tsonami Arte Sonoro (Valparaíso)</td>
                  <td>Cartografía sonora colaborativa</td>
                  <td>Chile y Latinoamérica; paisajes naturales, urbanos y culturales.</td>
                  <td><a href="https://audiomapa.org/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Museo Bioacústico</strong> (<a class="cite-link" href="#ref-museo2024" onclick="irARef('ref-museo2024')">2024</a>)</td>
                  <td>Concepción (Región del Biobío)</td>
                  <td>Mapa biofónico y espectrogramas</td>
                  <td>Registros geolocalizados de aves, anfibios, insectos y mamíferos.</td>
                  <td><a href="https://museobioacustico.org/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Proyecto SÓNEC</strong> (<a class="cite-link" href="#ref-sonec2024" onclick="irARef('ref-sonec2024')">2024</a>)</td>
                  <td>Sonoteca Arte Sonoro (Valparaíso)</td>
                  <td>Mapa sonoro local y archivo libre</td>
                  <td>Gran Valparaíso; grabaciones ambientales de una sola toma.</td>
                  <td><a href="https://proyectosonec.org/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>AOIR / Mapa Sonoro del Biobío</strong></td>
                  <td>Redes de Arte y Medios (Biobío)</td>
                  <td>Memoria acústica y territorio</td>
                  <td>Región del Biobío; ecosistemas amenazados y entorno industrial.</td>
                  <td><a href="https://arteymedios.org/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Soundlapse</strong> (<a class="cite-link" href="#ref-otondo2021" onclick="irARef('ref-otondo2021')">2021</a>)</td>
                  <td>Instituto de Acústica UACh</td>
                  <td>Monitoreo pasivo y time-lapse</td>
                  <td>Humedales urbanos de Valdivia y bosques templados del sur.</td>
                  <td><a href="https://soundlapse.net/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>LABACAM</strong> (<a class="cite-link" href="#ref-labacam2024" onclick="irARef('ref-labacam2024')">2024</a>)</td>
                  <td>Universidad Austral de Chile</td>
                  <td>Acústica ambiental e IA urbana</td>
                  <td>Valdivia y ciudades chilenas; mapas acústicos y redes neuronales.</td>
                  <td><a href="https://acusticauach.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>ChucaoLab</strong> (<a class="cite-link" href="#ref-chucaolab2024" onclick="irARef('ref-chucaolab2024')">2024</a>)</td>
                  <td>Universidad de Chile</td>
                  <td>Paisajes sonoros y antropofonía</td>
                  <td>Investigación en biodiversidad, bosque y acústica urbana.</td>
                  <td><a href="https://www.chucaolab.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Reserva Bosque Pehuén</strong> (<a class="cite-link" href="#ref-fma2024" onclick="irARef('ref-fma2024')">2024</a>)</td>
                  <td>Fundación Mar Adentro</td>
                  <td>Sensores autónomos de bosque</td>
                  <td>Bosques templados andinos de La Araucanía.</td>
                  <td><a href="https://fundacionmaradentro.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Parque Oncol</strong> (<a class="cite-link" href="#ref-parqueoncol2024" onclick="irARef('ref-parqueoncol2024')">2024</a>)</td>
                  <td>Área de conservación privada (Los Ríos)</td>
                  <td>Monitoreo multitaxonómico</td>
                  <td>Bosque templado lluvioso costero; clima y fauna nativa.</td>
                  <td><a href="https://www.parqueoncol.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Pilotos MAP en Parques</strong> (<a class="cite-link" href="#ref-conaf2024" onclick="irARef('ref-conaf2024')">2024</a>)</td>
                  <td>CONAF y U. Católica del Maule</td>
                  <td>AudioMoth en áreas protegidas</td>
                  <td>Parque Nacional Radal Siete Tazas; aves y anfibios en riesgo.</td>
                  <td><a href="https://www.conaf.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Club de Bioacústica ROC</strong> (<a class="cite-link" href="#ref-roc2026" onclick="irARef('ref-roc2026')">{{CUTOFF_YEAR}}</a>)</td>
                  <td>Red de Observadores de Aves</td>
                  <td>Ciencia ciudadana y formación</td>
                  <td>Alcance nacional; grabación y análisis de vocalizaciones de aves.</td>
                  <td><a href="https://www.redobservadores.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>eBird Chile / Macaulay</strong> (<a class="cite-link" href="#ref-ebird2026" onclick="irARef('ref-ebird2026')">{{CUTOFF_YEAR}}</a>)</td>
                  <td>Cornell Lab / ROC Chile</td>
                  <td>Repositorio ornitológico abierto</td>
                  <td>Cobertura nacional de listas y grabaciones de aves chilenas.</td>
                  <td><a href="https://ebird.org/region/CL" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Tetrapoda SpA</strong> (<a class="cite-link" href="#ref-tetrapoda2024" onclick="irARef('ref-tetrapoda2024')">2024</a>)</td>
                  <td>Ingeniería y monitoreo ambiental</td>
                  <td>Detección automatizada SEIA</td>
                  <td>Quirópteros, avifauna y anfibios para evaluación ambiental.</td>
                  <td><a href="https://tetrapoda.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
                <tr>
                  <td><strong>Mapas de Ruido Ambiental</strong> (<a class="cite-link" href="#ref-mma2026" onclick="irARef('ref-mma2026')">{{CUTOFF_YEAR}}</a>)</td>
                  <td>Ministerio del Medio Ambiente</td>
                  <td>Cartografía oficial de ruido</td>
                  <td>Áreas metropolitanas y ciudades principales; foco en antropofonía.</td>
                  <td><a href="https://ruido.mma.gob.cl/" target="_blank" rel="noopener noreferrer">Visitar ↗</a></td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="callout">
            <strong>Síntesis comparativa y aporte específico:</strong> A diferencia de los mapas sonoros temáticos o archivos de sitio único, este observatorio articula por primera vez a escala nacional un corpus deduplicado de {{TOTAL_CHILE}} audios con trazabilidad taxonómica triple (IDEspecie SBAP × Catalogue of Life × GBIF) y evaluación explícita de vacíos dentro de las {{SINAP_TOTAL}} unidades del Sistema Nacional de Áreas Protegidas (<a class="cite-link" href="#ref-sbap2026" onclick="irARef('ref-sbap2026')">SIB-SBAP, {{CUTOFF_YEAR}}</a>; <a class="cite-link" href="#ref-ley21600" onclick="irARef('ref-ley21600')">Ley N° 21.600, 2023</a>).
          </div>

          <h3>Transparencia en el uso de inteligencia artificial y responsabilidad investigativa</h3>
          <div class="callout">
            <strong>Colaboración humano–inteligencia artificial y rendición de cuentas:</strong> La elaboración de esta monografía e infraestructura digital integró sistemas de inteligencia artificial como apoyo analítico y computacional en la depuración de registros, la organización documental y la verificación técnica, operando en colaboración continua bajo dirección experta. Con todo, el diseño conceptual, la contrastación empírica de las fuentes y la responsabilidad científica, ética y editorial íntegra de la obra recaen exclusivamente en la persona investigadora, conforme a la <em>Política Nacional de Inteligencia Artificial</em> de Chile (MinCiencia, actualización 2024), la Ley N° 21.719 (2024) sobre protección y tratamiento de datos personales, la <em>Recomendación sobre la Ética de la Inteligencia Artificial</em> de la UNESCO (2021) y los criterios internacionales de integridad científica sobre autoría y rendición de cuentas (COPE e ICMJE).
          </div>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec6')" type="button">Anterior: 6. Protocolo y SIG</button>
          <button class="btn" onclick="irACapitulo('sec8')" type="button">Siguiente: 8. Bibliografía</button>
        </div>
      </section>

      <!-- CAPITULO 8: BIBLIOGRAFIA APA 7 -->
      <section class="chapter" id="sec8">
        <article class="card">
          <div class="sec-kicker">Sección 8</div>
          <h2>Referencias bibliográficas, normativa y fuentes institucionales (APA 7)</h2>
          <p class="prose">
            Este capítulo reúne las <strong>{{N_BIB_REFS}} referencias</strong> verificadas y citadas bidireccionalmente a lo largo del manuscrito ({{N_BIB_SCI}} publicaciones y obras científicas o teóricas con identificador directo, y {{N_BIB_INST}} fuentes normativas, estándares técnicos, plataformas nacionales e infraestructuras de datos abiertos).
          </p>

          <h3>8.1. Literatura científica en ecoacústica, ecología del paisaje y teoría territorial</h3>
          <ul class="bib-list">
            <li class="bib-item" id="ref-boelman2007">Boelman, N. T., Asner, G. P., Hart, P. J., &amp; Martin, R. E. (2007). Multi-trophic invasion resistance in Hawaii: Bioacoustics, field surveys, and airborne remote sensing. <em>Ecological Applications</em>, 17(8), 2137–2144. <a href="https://doi.org/10.1890/07-0004.1" target="_blank" rel="noopener noreferrer">https://doi.org/10.1890/07-0004.1</a></li>
            <li class="bib-item" id="ref-gordon2019">Gordon, T. A. C., Radford, A. N., Davidson, I. K., Barnes, K., McCloskey, K., Nedelec, S. L., Meekan, M. G., McCormick, M. I., &amp; Simpson, S. D. (2019). Acoustic enrichment can enhance fish community development on degraded coral reef habitat. <em>Nature Communications</em>, 10, Artículo 5414. <a href="https://doi.org/10.1038/s41467-019-13186-2" target="_blank" rel="noopener noreferrer">https://doi.org/10.1038/s41467-019-13186-2</a></li>
            <li class="bib-item" id="ref-hill2018">Hill, A. P., Prince, P., Piña Covarrubias, E., Doncaster, C. P., Snaddon, J. L., &amp; Rogers, A. (2018). AudioMoth: Evaluation of a smart open acoustic device for monitoring biodiversity and the environment. <em>Methods in Ecology and Evolution</em>, 9(5), 1199–1211. <a href="https://doi.org/10.1111/2041-210X.12955" target="_blank" rel="noopener noreferrer">https://doi.org/10.1111/2041-210X.12955</a></li>
            <li class="bib-item" id="ref-hill2019">Hill, A. P., Prince, P., Snaddon, J. L., Doncaster, C. P., &amp; Rogers, A. (2019). AudioMoth: A low-cost acoustic device for monitoring biodiversity and the environment. <em>HardwareX</em>, 6, e00073. <a href="https://doi.org/10.1016/j.ohx.2019.e00073" target="_blank" rel="noopener noreferrer">https://doi.org/10.1016/j.ohx.2019.e00073</a></li>
            <li class="bib-item" id="ref-kahl2021">Kahl, S., Wood, C. M., Eibl, M., &amp; Klinck, H. (2021). BirdNET: A deep learning solution for avian diversity monitoring. <em>Ecological Informatics</em>, 61, 101236. <a href="https://doi.org/10.1016/j.ecoinf.2021.101236" target="_blank" rel="noopener noreferrer">https://doi.org/10.1016/j.ecoinf.2021.101236</a></li>
            <li class="bib-item" id="ref-kasten2012">Kasten, E. P., Gage, S. H., Fox, J., &amp; Joo, W. (2012). The remote environmental assessment laboratory's acoustic library: An archive for studying soundscape ecology. <em>Ecological Informatics</em>, 12, 50–67. <a href="https://doi.org/10.1016/j.ecoinf.2012.08.001" target="_blank" rel="noopener noreferrer">https://doi.org/10.1016/j.ecoinf.2012.08.001</a></li>
            <li class="bib-item" id="ref-krause1993">Krause, B. L. (1993). The niche hypothesis: A virtual symphony of animal sounds, the origins of musical expression and the health of habitats. <em>The Soundscape Newsletter</em>, 6, 6–10.</li>
            <li class="bib-item" id="ref-luebert2017">Luebert, F., &amp; Pliscoff, P. (2017). <em>Sinopsis bioclimática y vegetacional de Chile</em> (2.ª ed.). Editorial Universitaria.</li>
            <li class="bib-item" id="ref-mackenzie2002">MacKenzie, D. I., Nichols, J. D., Lachman, G. B., Droege, S., Royle, J. A., &amp; Langtimm, C. A. (2002). Estimating site occupancy rates when detection probabilities are less than one. <em>Ecology</em>, 83(8), 2248–2255. <a href="https://doi.org/10.1890/0012-9658(2002)083[2248:ESORWD]2.0.CO;2" target="_blank" rel="noopener noreferrer">https://doi.org/10.1890/0012-9658(2002)083[2248:ESORWD]2.0.CO;2</a></li>
            <li class="bib-item" id="ref-otondo2021">Otondo, F., Morales, G., &amp; Proyecto Soundlapse. (2021). Monitoreo acústico pasivo, audio inmersivo y time-lapse sonoro en humedales urbanos de Valdivia. Instituto de Acústica, Universidad Austral de Chile (Proyectos FONDECYT / ANID). <a href="https://soundlapse.net/" target="_blank" rel="noopener noreferrer">https://soundlapse.net/</a></li>
            <li class="bib-item" id="ref-pieretti2011">Pieretti, N., Farina, A., &amp; Morri, D. (2011). A new methodology to infer the singing activity of an avian community: The Acoustic Complexity Index (ACI). <em>Ecological Indicators</em>, 11(3), 868–873. <a href="https://doi.org/10.1016/j.ecolind.2010.11.005" target="_blank" rel="noopener noreferrer">https://doi.org/10.1016/j.ecolind.2010.11.005</a></li>
            <li class="bib-item" id="ref-pijanowski2011">Pijanowski, B. C., Villanueva-Rivera, L. J., Dumyahn, S. L., Farina, A., Krause, B. L., Napoletano, B. M., Gage, S. H., &amp; Pieretti, N. (2011). Soundscape Ecology: The Science of Sound in the Landscape. <em>BioScience</em>, 61(3), 203–216. <a href="https://doi.org/10.1525/bio.2011.61.3.6" target="_blank" rel="noopener noreferrer">https://doi.org/10.1525/bio.2011.61.3.6</a></li>
            <li class="bib-item" id="ref-treimun2025">Treimun Ríos, J. P. (2025). <em>Ontología Territorial y Geotensores: El Territorio como devenir, tensión y posibilidad. Tomo I</em>. Zenodo. <a href="https://doi.org/10.5281/zenodo.17444604" target="_blank" rel="noopener noreferrer">https://doi.org/10.5281/zenodo.17444604</a></li>
            <li class="bib-item" id="ref-villanueva2011">Villanueva-Rivera, L. J., Pijanowski, B. C., Doucette, J. S., &amp; Pekin, B. K. (2011). A primer of acoustic analysis for landscape ecologists. <em>Landscape Ecology</em>, 26(9), 1233–1246. <a href="https://doi.org/10.1007/s10980-011-9636-9" target="_blank" rel="noopener noreferrer">https://doi.org/10.1007/s10980-011-9636-9</a></li>
          </ul>

          <h3>8.2. Normativa, iniciativas chilenas, estándares e infraestructuras de datos</h3>
          <ul class="bib-list">
            <li class="bib-item" id="ref-audiomapa2024">Audiomapa. (2024). Plataforma de cartografía sonora colaborativa de Latinoamérica y Chile. <a href="https://audiomapa.org/" target="_blank" rel="noopener noreferrer">https://audiomapa.org/</a></li>
            <li class="bib-item" id="ref-col2026">Catalogue of Life. ({{CUTOFF_YEAR}}). <em>Catalogue of Life Extended Release (ChecklistBank)</em> [Base taxonómica y servicio de correspondencia]. <a href="https://www.catalogueoflife.org/" target="_blank" rel="noopener noreferrer">https://www.catalogueoflife.org/</a></li>
            <li class="bib-item" id="ref-chucaolab2024">ChucaoLab. (2024). Laboratorio de investigación en paisajes sonoros, biodiversidad y antropofonía en Chile. Universidad de Chile. <a href="https://www.chucaolab.cl/" target="_blank" rel="noopener noreferrer">https://www.chucaolab.cl/</a></li>
            <li class="bib-item" id="ref-conaf2024">Corporación Nacional Forestal &amp; Universidad Católica del Maule. (2024). Piloto de monitoreo acústico pasivo en el Parque Nacional Radal Siete Tazas. CONAF. <a href="https://www.conaf.cl/" target="_blank" rel="noopener noreferrer">https://www.conaf.cl/</a></li>
            <li class="bib-item" id="ref-ebird2026">eBird Chile &amp; Macaulay Library. ({{CUTOFF_YEAR}}). <em>Archivo ciudadano de observaciones y grabaciones aviares de Chile</em>. Cornell Lab of Ornithology &amp; Red de Observadores de Aves. <a href="https://ebird.org/region/CL" target="_blank" rel="noopener noreferrer">https://ebird.org/region/CL</a></li>
            <li class="bib-item" id="ref-fma2024">Fundación Mar Adentro. (2024). Monitoreo bioacústico en bosques templados andinos de Reserva Bosque Pehuén. <a href="https://fundacionmaradentro.cl/" target="_blank" rel="noopener noreferrer">https://fundacionmaradentro.cl/</a></li>
            <li class="bib-item" id="ref-gbif2026">Global Biodiversity Information Facility. ({{CUTOFF_YEAR}}). <em>GBIF Occurrence Search: Registros sonoros georreferenciados en Chile</em> [Conjunto de datos]. <a href="https://www.gbif.org/" target="_blank" rel="noopener noreferrer">https://www.gbif.org/</a></li>
            <li class="bib-item" id="ref-inat2026">iNaturalist. ({{CUTOFF_YEAR}}). <em>Observaciones georreferenciadas con registro de audio en Chile</em> [Conjunto de datos]. <a href="https://www.inaturalist.org/" target="_blank" rel="noopener noreferrer">https://www.inaturalist.org/</a></li>
            <li class="bib-item" id="ref-labacam2024">Laboratorio de Acústica Ambiental. (2024). <em>Investigación en mapas de ruido urbano y análisis acústico automatizado</em>. Instituto de Acústica, Universidad Austral de Chile. <a href="https://acusticauach.cl/" target="_blank" rel="noopener noreferrer">https://acusticauach.cl/</a></li>
            <li class="bib-item" id="ref-ley21600">Ley N° 21.600. (2023). Crea el Servicio de Biodiversidad y Áreas Protegidas y el Sistema Nacional de Áreas Protegidas. Biblioteca del Congreso Nacional de Chile. <a href="https://sbap.gob.cl/" target="_blank" rel="noopener noreferrer">https://sbap.gob.cl/</a></li>
            <li class="bib-item" id="ref-mma2026">Ministerio del Medio Ambiente. ({{CUTOFF_YEAR}}). <em>Mapas de ruido ambiental en centros urbanos de Chile</em>. Gobierno de Chile. <a href="https://ruido.mma.gob.cl/" target="_blank" rel="noopener noreferrer">https://ruido.mma.gob.cl/</a></li>
            <li class="bib-item" id="ref-museo2024">Museo Bioacústico. (2024). Mapa biofónico y archivo del patrimonio acústico natural de Chile. Concepción, Región del Biobío. <a href="https://museobioacustico.org/" target="_blank" rel="noopener noreferrer">https://museobioacustico.org/</a></li>
            <li class="bib-item" id="ref-parqueoncol2024">Parque Oncol. (2024). <em>Iniciativa de conservación privada y monitoreo acústico en bosque templado lluvioso</em>. Región de Los Ríos. <a href="https://www.parqueoncol.cl/" target="_blank" rel="noopener noreferrer">https://www.parqueoncol.cl/</a></li>
            <li class="bib-item" id="ref-sonec2024">Proyecto SÓNEC. (2024). <em>Sonoteca de música experimental y mapa sonoro de Valparaíso</em>. <a href="https://proyectosonec.org/" target="_blank" rel="noopener noreferrer">https://proyectosonec.org/</a></li>
            <li class="bib-item" id="ref-roc2026">Red de Observadores de Aves y Vida Silvestre de Chile. ({{CUTOFF_YEAR}}). <em>Club de bioacústica y programas de monitoreo ciudadano</em>. <a href="https://www.redobservadores.cl/" target="_blank" rel="noopener noreferrer">https://www.redobservadores.cl/</a></li>
            <li class="bib-item" id="ref-guano2017">Riggs, D. A. (2017). <em>GUANO: Grand Unified Acoustic Notation Ontology — Metadata specification for bioacoustics WAV files</em>. <a href="https://github.com/riggsd/guano-spec" target="_blank" rel="noopener noreferrer">https://github.com/riggsd/guano-spec</a></li>
            <li class="bib-item" id="ref-sbap2026">Servicio de Biodiversidad y Áreas Protegidas. ({{CUTOFF_YEAR}}). <em>Sistema de Información de la Biodiversidad (Geoportal SIB-SBAP): Capas SINAP, Especímenes (IDEspecie) y Ecosistemas Terrestres</em> [Servicios cartográficos REST]. <a href="https://geoportal.sbap.gob.cl/" target="_blank" rel="noopener noreferrer">https://geoportal.sbap.gob.cl/</a></li>
            <li class="bib-item" id="ref-tetrapoda2024">Tetrapoda SpA. (2024). <em>Tecnologías de monitoreo acústico pasivo y detección bioacústica en Chile</em>. <a href="https://tetrapoda.cl/" target="_blank" rel="noopener noreferrer">https://tetrapoda.cl/</a></li>
            <li class="bib-item" id="ref-xenocanto2026">Xeno-canto Foundation. ({{CUTOFF_YEAR}}). <em>Sharing wildlife sounds from around the world (Chile recordings and soundscapes)</em>. <a href="https://xeno-canto.org/" target="_blank" rel="noopener noreferrer">https://xeno-canto.org/</a></li>
          </ul>
        </article>
        <div class="chap-footer">
          <button class="btn" onclick="irACapitulo('sec7')" type="button">Anterior: 7. Iniciativas en Chile</button>
          <button class="btn" onclick="irACapitulo('sec1')" type="button">Volver al inicio (Sección 1)</button>
        </div>
      </section>
    </main>
  </div>
  </section>

  <footer class="ide-footer">
    <div class="ide-footer-inner">
      <div>
        <strong>Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}})</strong>
      </div>
      <div>
        Fuentes: GBIF · iNaturalist · Catalogue of Life · SIB-SBAP · <a href="https://doi.org/{{DOI_CONCEPT}}" target="_blank" rel="noopener noreferrer">DOI {{DOI_CONCEPT}}</a> · <a href="https://orcid.org/{{ORCID}}" target="_blank" rel="noopener noreferrer">ORCID</a> · <a href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener noreferrer">CC BY 4.0</a> · Obra vinculada: <a href="https://zenodo.org/records/17444604" target="_blank" rel="noopener noreferrer">Ontología Territorial y Geotensores (Tomo I)</a>
      </div>
    </div>
  </footer>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <button class="scroll-top-btn no-print" id="btnScrollTop" type="button" onclick="scrollPageToTop()" aria-label="Subir al inicio">↑ Subir</button>

  <div class="plate-modal no-print" id="plateModal" role="dialog" aria-modal="true" aria-labelledby="plateModalTitle" onclick="if (event.target === this) closePlateModal()">
    <div class="plate-modal-bar">
      <strong id="plateModalTitle" style="font-size:0.86rem; color:#0f172a;">Lámina 1.1 · Hipótesis del nicho acústico</strong>
      <div class="plate-modal-controls">
        <button class="btn" type="button" onclick="adjustPlateZoom(-0.25)" aria-label="Alejar lámina">− Alejar</button>
        <span class="plate-zoom-label" id="plateZoomPct">100%</span>
        <button class="btn" type="button" onclick="adjustPlateZoom(0.25)" aria-label="Acercar lámina">+ Acercar</button>
        <button class="btn" type="button" onclick="setPlateZoom(1)">100%</button>
        <button class="btn btn-dark" type="button" onclick="closePlateModal()">Cerrar</button>
      </div>
    </div>
    <div class="plate-modal-stage" id="plateModalStage">
      <div id="plateModalCanvas"></div>
    </div>
  </div>

  <div class="info-modal no-print" id="helpInfoModal" role="dialog" aria-modal="true" aria-labelledby="helpInfoTitle" onclick="if (event.target === this) closeInfoPopup()">
    <div class="info-modal-card">
      <div class="info-modal-head">
        <h3 id="helpInfoTitle">Guía rápida de lectura</h3>
        <button class="btn btn-dark" type="button" onclick="closeInfoPopup()" aria-label="Cerrar ventana informativa">Cerrar</button>
      </div>
      <div class="info-modal-body" id="helpInfoBody"></div>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
  <script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
  <script src="https://unpkg.com/leaflet.markercluster@1.5.3/dist/leaflet.markercluster.js"></script>
  <script>
/* __BIOFONIA_INLINE_DATA__ */
  </script>
  <script>
    const D = window.BIOFONIA_BOOK_DATA;
    const CHAPTER_ORDER = ['sec1', 'sec2', 'sec3', 'sec4', 'sec5', 'sec6', 'sec7', 'sec8'];
    let activeVista = 'inicio'; // 'inicio' | 'visor' | 'libro'
    let viewMode = 'chapters'; // 'chapters' | 'full'
    let map = null;
    let miniMap = null;
    let miniMarker = null;
    let clusterGroup = null;
    let mapBasemaps = null;
    let mapOverlays = null;
    let colocatedIndices = [];
    let isMapFullscreen = false;
    let isSpecFullscreen = false;
    let currentSpecIsExact = false;
    let currentSpecExactId = null;
    let homeSoundEnabled = true;
    let homeAutoplayBlocked = false;
    let filteredEvents = [];
    let allNationalCache = null;
    let selectedEventIdx = -1;
    let homeScenes = [];
    let homeSceneIdx = 0;
    let galleryBgIdx = 2;
    let homeCarouselTimer = null;
    let galleryBgTimer = null;

    const HOME_MACROZONAS = ['Norte Grande', 'Norte Chico', 'Zona Central', 'Zona Sur', 'Zona Austral'];
    let homeMacroCursor = { 'Norte Grande': 0, 'Norte Chico': 0, 'Zona Central': 0, 'Zona Sur': 0, 'Zona Austral': 0 };

    const HOME_SCENE_SPECS = [
      // Norte Grande (4)
      {
        id: 'gbif:3994180391:0',
        mz: 'Norte Grande',
        title: 'Gaviota garuma (Leucophaeus modestus) · Norte Grande',
        sub: 'Iquique, Tarapacá · M4A (2021)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/4901146/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/315208.m4a?1633949455',
        scope: 'mz:Norte Grande',
        isGeo: false,
      },
      {
        id: 'gbif:2350441188:0',
        mz: 'Norte Grande',
        title: 'Queltehue de la Puna (Vanellus resplendens) · Norte Grande',
        sub: 'General Lagos, Arica y Parinacota · WAV (2019)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/177277152/large.jpeg',
        audio: 'https://static.inaturalist.org/sounds/45434.wav?1565850105',
        scope: 'mz:Norte Grande',
        isGeo: false,
      },
      {
        id: 'gbif:3456776271:0',
        mz: 'Norte Grande',
        title: 'Pilpilén negro (Haematopus ater) · Norte Grande',
        sub: 'Taltal, Antofagasta · M4A (2021)',
        bg: 'https://static.inaturalist.org/photos/213757641/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/336988.m4a?1639320881',
        scope: 'mz:Norte Grande',
        isGeo: false,
      },
      {
        id: 'inat:110131353:0',
        mz: 'Norte Grande',
        title: 'Grillo doméstico tropical (Gryllodes sigillatus) · Norte Grande',
        sub: 'Taltal, Antofagasta · WAV (2022)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/319071752/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/383053.wav?1648854414',
        scope: 'mz:Norte Grande',
        isGeo: false,
      },
      // Norte Chico (4)
      {
        id: 'inat:344048991:0',
        mz: 'Norte Chico',
        title: 'Tapaculo (Scelorchilus albicollis) · Norte Chico',
        sub: 'Ovalle, Coquimbo · WAV (2025)',
        bg: 'https://static.inaturalist.org/photos/462939818/large.jpeg',
        audio: 'https://static.inaturalist.org/sounds/1814827.wav?1774039162',
        scope: 'mz:Norte Chico',
        isGeo: false,
      },
      {
        id: 'inat:344040160:0',
        mz: 'Norte Chico',
        title: 'Aguilucho (Geranoaetus polyosoma) · Norte Chico',
        sub: 'Ovalle, Coquimbo · WAV (2025)',
        bg: 'https://static.inaturalist.org/photos/56255136/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/1814563.wav?1774027533',
        scope: 'mz:Norte Chico',
        isGeo: false,
      },
      {
        id: 'inat:343037291:0',
        mz: 'Norte Chico',
        title: 'Diucón (Pyrope pyrope) · Norte Chico',
        sub: 'Ovalle, Coquimbo · WAV (2025)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/14490022/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/1806437.wav?1773541641',
        scope: 'mz:Norte Chico',
        isGeo: false,
      },
      {
        id: 'inat:410260856:0',
        mz: 'Norte Chico',
        title: 'Murciélagos de Limarí (Chiroptera) · Norte Chico',
        sub: 'Ovalle, Coquimbo · WAV (2026)',
        bg: 'https://static.inaturalist.org/photos/6371753/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/2206280.wav?1792751716',
        scope: 'mz:Norte Chico',
        isGeo: false,
      },
      // Zona Central (4)
      {
        id: 'gbif:3302396144:0',
        mz: 'Zona Central',
        title: 'Pidén en humedal (Pardirallus sanguinolentus) · Zona Central',
        sub: 'Pudahuel, Región Metropolitana · MP3 (2021)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/134985815/large.jpeg',
        audio: 'https://static.inaturalist.org/sounds/248875.mp3?1623213471',
        scope: 'mz:Zona Central',
        isGeo: false,
      },
      {
        id: 'INAT-GEO-419866451',
        mz: 'Zona Central',
        title: 'Viento en palma chilena (Jubaea chilensis) · Zona Central',
        sub: 'PN La Campana, Valparaíso · M4A (2026)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/773940377/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/2259226.m4a?1797110884',
        scope: 'mz:Zona Central',
        isGeo: true,
      },
      {
        id: 'gbif:3499638306:0',
        mz: 'Zona Central',
        title: 'Cigarra chilena (Chilecicada partemporaria) · Zona Central',
        sub: 'Peñalolén, Región Metropolitana · WAV (2018)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/13262678/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/269680.wav?1625610630',
        scope: 'mz:Zona Central',
        isGeo: false,
      },
      {
        id: 'gbif:6163101595:0',
        mz: 'Zona Central',
        title: 'Rana chilena en estero (Calyptocephalella gayi) · Zona Central',
        sub: 'Cerro El Roble, Tiltil · M4A (2025)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/69691825/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/1667069.m4a?1760398929',
        scope: 'mz:Zona Central',
        isGeo: false,
      },
      // Zona Sur (4)
      {
        id: 'inat:333552080:0',
        mz: 'Zona Sur',
        title: 'Zorro chilote (Lycalopex fulvipes) · Zona Sur',
        sub: 'Chonchi, Chiloé, Los Lagos · MP3 (2025)',
        bg: 'https://static.inaturalist.org/photos/10121921/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/1733131.mp3?1767596893',
        scope: 'mz:Zona Sur',
        isGeo: false,
      },
      {
        id: 'inat:413780334:0',
        mz: 'Zona Sur',
        title: 'Chucao (Scelorchilus rubecula) · Zona Sur',
        sub: 'Coronel, Biobío · WAV (2026)',
        bg: 'https://static.inaturalist.org/photos/285165353/large.jpeg',
        audio: 'https://static.inaturalist.org/sounds/2224131.wav?1794228040',
        scope: 'mz:Zona Sur',
        isGeo: false,
      },
      {
        id: 'gbif:4528059902:0',
        mz: 'Zona Sur',
        title: 'Ranita moteada (Batrachyla leptopus) · Zona Sur',
        sub: 'PN Alerce Andino, Los Lagos · WAV (2024)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/35631524/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/907971.wav?1708899703',
        scope: 'mz:Zona Sur',
        isGeo: false,
      },
      {
        id: 'inat:351118059:0',
        mz: 'Zona Sur',
        title: 'Lobo marino de un pelo (Otaria flavescens) · Zona Sur',
        sub: 'Queilén, Chiloé, Los Lagos · M4A (2026)',
        bg: 'https://static.inaturalist.org/photos/165726258/large.jpeg',
        audio: 'https://static.inaturalist.org/sounds/1869229.m4a?1776603091',
        scope: 'mz:Zona Sur',
        isGeo: false,
      },
      // Zona Austral (4)
      {
        id: 'inat:202169416:0',
        mz: 'Zona Austral',
        title: 'Gaviotín sudamericano (Sterna hirundinacea) · Zona Austral',
        sub: 'Punta Arenas, Magallanes · MP3 (2024)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/473986084/large.jpeg',
        audio: 'https://static.inaturalist.org/sounds/926238.mp3?1710258783',
        scope: 'mz:Zona Austral',
        isGeo: false,
      },
      {
        id: 'gbif:6178305440:0',
        mz: 'Zona Austral',
        title: 'Carpintero negro (Campephilus magellanicus) · Zona Austral',
        sub: 'Chile Chico, Aysén · WAV (2026)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/48405/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/1798531.wav?1773069080',
        scope: 'mz:Zona Austral',
        isGeo: false,
      },
      {
        id: 'gbif:2576421182:0',
        mz: 'Zona Austral',
        title: 'Pingüino de Magallanes (Spheniscus magellanicus) · Zona Austral',
        sub: 'Litoral austral, Magallanes · WAV (2020)',
        bg: 'https://inaturalist-open-data.s3.amazonaws.com/photos/345378562/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/58992.wav?1582736181',
        scope: 'ALL_CHILE',
        isGeo: false,
      },
      {
        id: 'inat:336177573:0',
        mz: 'Zona Austral',
        title: 'Zorro culpeo patagónico (Lycalopex culpaeus) · Zona Austral',
        sub: 'Punta Arenas, Magallanes · M4A (2026)',
        bg: 'https://static.inaturalist.org/photos/734565496/large.jpg',
        audio: 'https://static.inaturalist.org/sounds/1750514.m4a?1769391344',
        scope: 'mz:Zona Austral',
        isGeo: false,
      },
    ];

    function getAllNationalEvents() {
      if (!allNationalCache) {
        allNationalCache = [...D.rms_events, ...(D.national_events || [])];
      }
      return allNationalCache;
    }

    function resolveEventById(evId) {
      if (!evId) return null;
      const hitNat = getAllNationalEvents().find(e => e.id === evId);
      if (hitNat) return hitNat;
      return (D.geophony && D.geophony.events) ? D.geophony.events.find(e => e.id === evId) || null : null;
    }

    function resolveSpecForEvent(ev) {
      if (!ev || !D.spectral) return { spec: null, provText: 'Sin espectrograma disponible', isExact: false, exactId: null };
      const profiles = D.spectral.profiles_by_id || {};
      const bySp = D.spectral.profiles_by_species || {};
      const byGeo = D.spectral.profiles_by_geophony_subtype || {};
      if (profiles[ev.id]) {
        const spec = profiles[ev.id];
        return { spec, provText: `Espectro medido directamente en este audio (${spec.dur} s analizados)`, isExact: true, exactId: ev.id };
      }
      if (ev.sp && bySp[ev.sp] && profiles[bySp[ev.sp]]) {
        const refId = bySp[ev.sp];
        const spec = profiles[refId];
        return { spec, provText: `Perfil espectral referencial de la especie (${ev.sp}, ${spec.dur} s · guía visual)`, isExact: false, exactId: refId };
      }
      if (ev.geo_sub && byGeo[ev.geo_sub] && profiles[byGeo[ev.geo_sub]]) {
        const refId = byGeo[ev.geo_sub];
        const spec = profiles[refId];
        return { spec, provText: `Perfil espectral referencial de ${ev.geo_sub} (${spec.dur} s · guía visual)`, isExact: false, exactId: refId };
      }
      if (ev.spec_id && profiles[ev.spec_id]) {
        const spec = profiles[ev.spec_id];
        return { spec, provText: `Perfil acústico referencial (${spec.dur} s)`, isExact: false, exactId: ev.spec_id };
      }
      if (D.spectral.default_bio_id && profiles[D.spectral.default_bio_id]) {
        const spec = profiles[D.spectral.default_bio_id];
        return { spec, provText: `Perfil espectral referencial (${spec.dur} s)`, isExact: false, exactId: D.spectral.default_bio_id };
      }
      return { spec: null, provText: 'Sin espectrograma disponible', isExact: false, exactId: null };
    }

    function buildSpecBandsHtml(spec) {
      if (!spec || !spec.bands) return '';
      const b = spec.bands;
      const rows = [
        { lbl: 'Geofonía / base (<1,2 kHz)', pct: b.geofonia, col: '#94a3b8' },
        { lbl: 'Anfibios / aves graves (1,2–2,5 kHz)', pct: b.graves, col: '#38bdf8' },
        { lbl: 'Aves paseriformes (2,5–7,5 kHz)', pct: b.paseriformes, col: '#34d399' },
        { lbl: 'Ortópteros / lluvia fina (>7,5 kHz)', pct: b.alta, col: '#c084fc' },
      ];
      return rows.map(r => `
        <div>
          <div class="band-row-top"><span>${r.lbl}</span><strong class="mono">${r.pct}%</strong></div>
          <div class="band-bar-bg"><div class="band-bar-fill" style="width:${Math.min(100, r.pct)}%; background:${r.col};"></div></div>
        </div>
      `).join('');
    }
    let markerById = {};
    let chartsInitialized = { sec1: false, sec5: false };
    let specMode = 'bandas'; // 'bandas' | 'db'
    let currentSpecProfile = null;
    let currentSpecBytes = null;
    let specOffscreen = null;
    let specRafId = null;
    let activeCarouselId = null;
    let galleryMacro = 'ALL';
    let galleryKind = 'ALL';
    let galleryVisibleItems = [];
    let citMap = null;
    let citMarker = null;
    let citLat = -33.4489;
    let citLon = -70.6693;
    let citAudioCtx = null;
    let citAnalyser = null;
    let citLiveRafId = null;

    function pauseOtherAudioPlayers(keepId) {
      ['homeAudioPlayer', 'audioPlayer', 'galleryAudioPlayer'].forEach(pid => {
        if (pid === keepId) return;
        const p = document.getElementById(pid);
        if (p && !p.paused) p.pause();
      });
    }

    function irAVista(vistaId, shouldScroll = true) {
      const valid = ['inicio', 'visor', 'galeria', 'libro'].includes(vistaId) ? vistaId : 'inicio';
      if (valid !== 'visor') {
        if (isMapFullscreen) toggleMapFullscreen();
        if (isSpecFullscreen) toggleSpecFullscreen();
      }
      if (valid !== 'inicio') {
        const hp = document.getElementById('homeAudioPlayer');
        if (hp && !hp.paused) hp.pause();
      }
      if (valid !== 'galeria') {
        const gp = document.getElementById('galleryAudioPlayer');
        if (gp && !gp.paused) gp.pause();
      }
      if (valid !== 'visor') {
        const vp = document.getElementById('audioPlayer');
        if (vp && !vp.paused) vp.pause();
      }
      activeVista = valid;
      document.querySelectorAll('.app-view').forEach(el => {
        el.classList.toggle('active', el.id === `tab-${valid}`);
      });
      document.querySelectorAll('.app-tab-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.vista === valid);
      });
      if (window.history && window.history.replaceState) {
        const targetHash = valid === 'inicio' ? '#inicio' : `#${valid}`;
        try { window.history.replaceState(null, '', targetHash); } catch (_e) {}
      }
      if (valid === 'visor') {
        initMapOnce();
        setTimeout(() => {
          if (map) map.invalidateSize();
          if (miniMap) miniMap.invalidateSize();
          syncSpecPlayhead();
        }, 70);
      } else if (valid === 'galeria') {
        renderGeoCarousel();
      } else if (valid === 'inicio' && homeSoundEnabled) {
        attemptHomeAudioPlay();
      } else if (valid === 'libro') {
        if (viewMode === 'full') {
          setTimeout(() => {
            renderSec1Charts();
            renderSec5Charts();
            if (citMap) citMap.invalidateSize();
          }, 90);
        } else {
          const curBtn = document.querySelector('.toc-aside .toc-btn.active');
          ensureSectionAssets(curBtn ? curBtn.dataset.cap : 'sec1');
        }
      }
      if (shouldScroll) window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function syncHomeAudioUi() {
      const btn = document.getElementById('homePlayBtn');
      const st = document.getElementById('homeAudioStatus');
      const player = document.getElementById('homeAudioPlayer');
      if (!btn || !st || !player) return;
      if (!homeSoundEnabled) {
        btn.textContent = '▶ Activar sonido';
        st.textContent = '🔇 Paisaje en pausa · Pulse «▶ Activar sonido» para reanudar.';
      } else if (!player.paused) {
        btn.textContent = '⏸ Pausar paisaje';
        const d = fmtDur(player.duration);
        st.textContent = d ? `🔊 Reproduciendo paisaje sonoro continuo (${d})` : '🔊 Reproduciendo paisaje sonoro...';
      } else if (homeAutoplayBlocked) {
        btn.textContent = '🔊 Iniciar paisaje sonoro';
        st.textContent = '🔊 Sonido activo por defecto · Toque en cualquier lugar o elija una macrozona para reproducir.';
      } else {
        btn.textContent = '⏸ Pausar paisaje';
        st.textContent = '🔊 Sonido activo · Preparando flujo de audio...';
      }
    }

    function attemptHomeAudioPlay() {
      const player = document.getElementById('homeAudioPlayer');
      if (!player || !homeSoundEnabled || activeVista !== 'inicio') return;
      pauseOtherAudioPlayers('homeAudioPlayer');
      const pr = player.play();
      if (pr && typeof pr.then === 'function') {
        pr.then(() => {
          homeAutoplayBlocked = false;
          syncHomeAudioUi();
        }).catch((err) => {
          if (err && err.name === 'AbortError') return;
          homeAutoplayBlocked = true;
          syncHomeAudioUi();
        });
      }
    }

    function renderBgStackInto(elId, scenes, activeIdx) {
      const el = document.getElementById(elId);
      if (!el) return;
      el.innerHTML = scenes.map((s, idx) =>
        `<div class="home-bg-slide ${idx === activeIdx ? 'active' : ''}" data-bg-idx="${idx}" style="background-image:url('${s.bg}');"></div>`
      ).join('');
    }

    function applyGalleryBackdrop(idx) {
      if (!homeScenes.length) return;
      galleryBgIdx = ((idx % homeScenes.length) + homeScenes.length) % homeScenes.length;
      ['visorBgStack', 'galeriaBgStack', 'libroBgStack'].forEach(id => {
        const el = document.getElementById(id);
        if (!el) return;
        el.querySelectorAll('.home-bg-slide').forEach((s, i) => s.classList.toggle('active', i === galleryBgIdx));
      });
      const sc = homeScenes[galleryBgIdx];
      const cap = sc ? `${sc.mz} · ${sc.title.split('·')[0].trim()}` : 'Paisaje chileno';
      ['visorBgCaption', 'galeriaBgCaption', 'libroBgCaption'].forEach(id => {
        const btn = document.getElementById(id);
        if (btn) btn.textContent = cap;
      });
    }

    function stepGalleryBackdrop() {
      applyGalleryBackdrop(galleryBgIdx + 1);
    }

    function selectMacrozoneHome(mzName) {
      const mzIdxs = [];
      homeScenes.forEach((s, i) => { if (s.mz === mzName) mzIdxs.push(i); });
      if (!mzIdxs.length) return;
      const cur = homeScenes[homeSceneIdx];
      if (cur && cur.mz === mzName) {
        homeMacroCursor[mzName] = ((homeMacroCursor[mzName] || 0) + 1) % mzIdxs.length;
      }
      const pick = mzIdxs[(homeMacroCursor[mzName] || 0) % mzIdxs.length];
      selectHomeScene(pick, true, true);
    }

    function stepHomeScene(explicitTap = true) {
      if (!homeScenes.length) return;
      const nextIdx = (homeSceneIdx + 1) % homeScenes.length;
      const nextSc = homeScenes[nextIdx];
      if (nextSc) {
        const mzIdxs = [];
        homeScenes.forEach((s, i) => { if (s.mz === nextSc.mz) mzIdxs.push(i); });
        const pos = mzIdxs.indexOf(nextIdx);
        if (pos >= 0) homeMacroCursor[nextSc.mz] = pos;
      }
      selectHomeScene(nextIdx, explicitTap || homeSoundEnabled, explicitTap);
    }

    function initHomeShowcase() {
      const stack = document.getElementById('homeBgStack');
      const pills = document.getElementById('homeScenePills');
      if (!stack || !pills) return;

      homeScenes = HOME_SCENE_SPECS.map(s => {
        const ev = resolveEventById(s.id);
        const { spec } = resolveSpecForEvent(ev);
        return {
          ...s,
          ev,
          spec,
          coords: ev ? `${Number(ev.lat).toFixed(2)}, ${Number(ev.lon).toFixed(2)}` : 'Chile',
          audio: (ev && ev.url) ? ev.url : s.audio,
        };
      });

      let startIdx = 0;
      try {
        const prev = parseInt(sessionStorage.getItem('biofonia_home_idx') || '-1', 10);
        const pool = homeScenes.map((_, i) => i).filter(i => i !== prev);
        startIdx = pool[Math.floor(Math.random() * pool.length)] || 0;
        sessionStorage.setItem('biofonia_home_idx', String(startIdx));
      } catch (_e) {
        startIdx = Math.floor(Math.random() * homeScenes.length);
      }

      const startSc = homeScenes[startIdx];
      if (startSc) {
        const mzIdxs = [];
        homeScenes.forEach((s, i) => { if (s.mz === startSc.mz) mzIdxs.push(i); });
        const pos = mzIdxs.indexOf(startIdx);
        if (pos >= 0) homeMacroCursor[startSc.mz] = pos;
      }

      renderBgStackInto('homeBgStack', homeScenes, startIdx);
      renderBgStackInto('visorBgStack', homeScenes, (startIdx + 9) % homeScenes.length);
      renderBgStackInto('galeriaBgStack', homeScenes, (startIdx + 13) % homeScenes.length);
      renderBgStackInto('libroBgStack', homeScenes, (startIdx + 5) % homeScenes.length);
      applyGalleryBackdrop((startIdx + 9) % homeScenes.length);

      pills.innerHTML = HOME_MACROZONAS.map(mz =>
        `<button class="home-mz-pill ${startSc && mz === startSc.mz ? 'active' : ''}" data-mz="${mz}" type="button" onclick="selectMacrozoneHome('${mz}')">${mz}</button>`
      ).join('');

      selectHomeScene(startIdx, false, false);

      const hpInit = document.getElementById('homeAudioPlayer');
      if (hpInit) {
        hpInit.addEventListener('ended', () => {
          if (activeVista === 'inicio' && homeSoundEnabled) {
            stepHomeScene(true);
          }
        });
      }

      // Precarga ligera: solo fotografias del fondo y la pista inmediatamente siguiente
      setTimeout(() => {
        homeScenes.forEach((sc, i) => {
          if (i === startIdx) return;
          const img = new Image();
          img.src = sc.bg;
        });
        const nextSc = homeScenes[(startIdx + 1) % homeScenes.length];
        if (nextSc && nextSc.audio) {
          fetch(nextSc.audio, { mode: 'no-cors' }).catch(() => {});
        }
      }, 900);

      // Desbloqueo en primer gesto sin interferir con botones de macrozona ni acciones directas
      const unlockOnFirstGesture = (ev) => {
        if (activeVista !== 'inicio' || !homeSoundEnabled) return;
        const hp = document.getElementById('homeAudioPlayer');
        if (ev.target && ev.target.closest && ev.target.closest('.home-mz-pill, #homePlayBtn, #homeNextBtn, .app-tabs, #btnHomeOpenVisor, #btnHomeOpenGaleria, #btnHomeOpenBook, .home-mz-links, .hero-scene-pill, button, a')) return;
        if (hp && hp.paused) attemptHomeAudioPlay();
      };
      document.addEventListener('pointerdown', unlockOnFirstGesture, { passive: true });
      document.addEventListener('keydown', unlockOnFirstGesture, { passive: true });

      if (homeCarouselTimer) clearInterval(homeCarouselTimer);
      homeCarouselTimer = setInterval(() => {
        const p = document.getElementById('homeAudioPlayer');
        if (activeVista === 'inicio' && (!p || p.paused) && !homeSoundEnabled) {
          stepHomeScene(false);
        }
      }, 9000);

      if (galleryBgTimer) clearInterval(galleryBgTimer);
      galleryBgTimer = setInterval(() => {
        if (activeVista === 'visor' || activeVista === 'galeria' || activeVista === 'libro') {
          stepGalleryBackdrop();
        }
      }, 8500);
    }

    function selectHomeScene(idx, shouldPlay = homeSoundEnabled, explicitTap = false) {
      if (!homeScenes.length) return;
      if (explicitTap) {
        homeSoundEnabled = true;
        shouldPlay = true;
      }
      homeSceneIdx = ((idx % homeScenes.length) + homeScenes.length) % homeScenes.length;
      const sc = homeScenes[homeSceneIdx];
      document.querySelectorAll('#homeBgStack .home-bg-slide').forEach((el, i) => el.classList.toggle('active', i === homeSceneIdx));
      document.querySelectorAll('.home-mz-pill').forEach(el => {
        el.classList.toggle('active', el.dataset.mz === sc.mz);
      });

      const mzGroup = homeScenes.filter(x => x.mz === sc.mz);
      const posInMz = Math.max(1, mzGroup.findIndex(x => x.id === sc.id) + 1);
      const dockLblEl = document.getElementById('homeDockLabel');
      const coordsEl = document.getElementById('homeSceneCoords');
      const titleEl = document.getElementById('homeSceneTitle');
      const subEl = document.getElementById('homeSceneSub');
      const bandsEl = document.getElementById('homeSceneBands');
      const player = document.getElementById('homeAudioPlayer');

      if (dockLblEl) dockLblEl.textContent = `Paisaje sonoro · ${posInMz}/${mzGroup.length} (${homeSceneIdx + 1}/${homeScenes.length})`;
      if (coordsEl) coordsEl.textContent = sc.coords;
      if (titleEl) titleEl.textContent = sc.title;
      if (subEl) subEl.textContent = sc.sub;
      if (bandsEl) bandsEl.innerHTML = buildSpecBandsHtml(sc.spec);
      if (player && sc.audio) {
        const needNewSrc = player.getAttribute('data-loaded-id') !== sc.id;
        if (needNewSrc) {
          player.pause();
          player.src = sc.audio;
          player.setAttribute('data-loaded-id', sc.id);
          player.load();
        }
      }
      if (shouldPlay && player) {
        attemptHomeAudioPlay();
      } else {
        syncHomeAudioUi();
      }
    }

    function toggleHomeAudio() {
      const player = document.getElementById('homeAudioPlayer');
      if (!player) return;
      if (player.paused) {
        homeSoundEnabled = true;
        attemptHomeAudioPlay();
      } else {
        homeSoundEnabled = false;
        player.pause();
        syncHomeAudioUi();
      }
    }

    function openHomeSceneInVisor() {
      const sc = homeScenes[homeSceneIdx];
      irAVista('visor');
      const regSel = document.getElementById('fltRegion');
      const compSel = document.getElementById('fltComponent');
      if (!sc) return;
      if (compSel) compSel.value = sc.isGeo ? 'GEOPHONY_CL' : 'ALL_RMS';
      if (regSel) regSel.value = sc.scope || 'ALL_CHILE';
      onRegionScopeChange();
      let idx = filteredEvents.findIndex(e => e.id === sc.id);
      if (idx < 0 && regSel) {
        regSel.value = 'ALL_CHILE';
        onRegionScopeChange();
        idx = filteredEvents.findIndex(e => e.id === sc.id);
      }
      if (idx >= 0) {
        setTimeout(() => selectEvent(idx, true, false), 140);
      }
    }

    function jumpToVisorMacro(macroVal) {
      irAVista('visor');
      const regSel = document.getElementById('fltRegion');
      const compSel = document.getElementById('fltComponent');
      if (compSel) compSel.value = 'ALL_RMS';
      if (regSel) {
        regSel.value = macroVal;
        onRegionScopeChange();
      }
      setTimeout(() => {
        if (filteredEvents.length > 0) {
          const bestIdx = filteredEvents.findIndex(e => e.direct && e.spec_exact);
          const pick = bestIdx >= 0 ? bestIdx : 0;
          selectEvent(pick, false, false);
        }
        if (map && filteredEvents.length > 0) {
          const b = L.latLngBounds(filteredEvents.slice(0, 600).map(e => [e.lat, e.lon]));
          map.fitBounds(b, { padding: [24, 24], maxZoom: 9 });
        }
      }, 150);
    }

    function toggleSpecFullscreen() {
      const el = document.getElementById('specStationWrap');
      const btn = document.getElementById('btnExpandSpec');
      if (!el) return;
      if (!isSpecFullscreen && isMapFullscreen) toggleMapFullscreen();
      isSpecFullscreen = !isSpecFullscreen;
      el.classList.toggle('spec-fullscreen', isSpecFullscreen);
      document.body.style.overflow = isSpecFullscreen ? 'hidden' : '';
      if (btn) btn.textContent = isSpecFullscreen ? '✕ Salir' : '⛶ Ampliar espectro';
      setTimeout(() => syncSpecPlayhead(), 70);
    }

    function jumpToExactSpecEvent() {
      if (!currentSpecExactId) return;
      const compSel = document.getElementById('fltComponent');
      const regSel = document.getElementById('fltRegion');
      const idx = filteredEvents.findIndex(e => e.id === currentSpecExactId);
      if (idx >= 0) {
        selectEvent(idx, true, true);
        return;
      }
      const ev = resolveEventById(currentSpecExactId);
      if (!ev) return;
      if (compSel) compSel.value = ev.is_sc ? 'GEOPHONY_CL' : 'ALL_RMS';
      if (regSel && regSel.value !== 'ALL_CHILE') {
        regSel.value = 'ALL_CHILE';
        populateComunasForRegion('ALL_CHILE');
      }
      applyMapFilters();
      const idxAll = filteredEvents.findIndex(e => e.id === currentSpecExactId);
      if (idxAll >= 0) {
        selectEvent(idxAll, true, true);
      } else {
        showToast('No fue posible ubicar la grabación exacta en los filtros actuales.');
      }
    }

    function filterByCurrentSpecies() {
      if (selectedEventIdx < 0 || !filteredEvents[selectedEventIdx]) return;
      const ev = filteredEvents[selectedEventIdx];
      const regSel = document.getElementById('fltRegion');
      const compSel = document.getElementById('fltComponent');
      const qEl = document.getElementById('fltQuery');
      if (compSel) compSel.value = ev.is_sc ? 'GEOPHONY_CL' : 'ALL_RMS';
      if (regSel && regSel.value !== 'ALL_CHILE') {
        regSel.value = 'ALL_CHILE';
        populateComunasForRegion('ALL_CHILE');
      }
      if (qEl) qEl.value = ev.sp || '';
      applyMapFilters();
      const listEl = document.getElementById('audioList');
      if (listEl) listEl.scrollTop = 0;
      if (map && filteredEvents.length > 0) {
        map.fitBounds(L.latLngBounds(filteredEvents.map(x => [x.lat, x.lon])), { padding: [26, 26], maxZoom: 10 });
      }
    }

    function filterSinapInScope() {
      const sinSel = document.getElementById('fltSinap');
      if (!sinSel) return;
      sinSel.value = sinSel.value === 'ONLY_SINAP' ? 'ALL' : 'ONLY_SINAP';
      applyMapFilters();
    }

    function renderTerritorialInsight(ev, spec) {
      const box = document.getElementById('territorialInsightBox');
      if (!box || !ev) return;
      let nicheSummary = 'Sin perfil de frecuencias disponible para este registro.';
      if (spec && spec.bands) {
        const b = spec.bands;
        const ranked = [
          { lbl: 'banda de base / geofonía (<1,2 kHz)', v: b.geofonia },
          { lbl: 'franja de anfibios y aves graves (1,2–2,5 kHz)', v: b.graves },
          { lbl: 'nicho de paseriformes y voces medias (2,5–7,5 kHz)', v: b.paseriformes },
          { lbl: 'alta frecuencia (>7,5 kHz, ortópteros o precipitación)', v: b.alta },
        ].sort((a, b) => b.v - a.v);
        nicheSummary = `La energía se concentra en la <strong>${ranked[0].lbl}</strong> (${ranked[0].v}%), con pico en <strong>${spec.peak_hz.toLocaleString('es-CL')} Hz</strong> y centroide espectral en <strong>${spec.centroid_hz.toLocaleString('es-CL')} Hz</strong>.`;
      }
      const sinapNote = ev.sinap
        ? `Dentro de unidad SINAP <strong>${escapeHtml(ev.sinap)}</strong>.`
        : 'Fuera de áreas protegidas SINAP (brecha o matriz periurbana/rural).';
      const fmtNote = ev.ext === 'wav'
        ? 'Formato <strong>WAV sin compresión</strong> (conserva armónicos agudos para análisis bioacústico; la amplitud absoluta depende de la ganancia del sensor).'
        : `Formato perceptualmente comprimido (<strong>${escapeHtml((ev.ext || '').toUpperCase())}</strong>); apto para identificación taxonómica y patrón temporal.`;
      const sinActive = document.getElementById('fltSinap') && document.getElementById('fltSinap').value === 'ONLY_SINAP';

      box.innerHTML = `
        <h4>Lectura espectro–territorio</h4>
        <div class="insight-row"><strong>Nicho acústico:</strong> ${nicheSummary}</div>
        <div class="insight-row"><strong>Territorio y cobertura:</strong> ${escapeHtml(ev.eco || 'Matriz urbana / sin piso vegetacional remanente')}. ${sinapNote}${ev.cerro ? ` Cerro Isla: <strong>${escapeHtml(ev.cerro)}</strong>.` : ''}</div>
        <div class="insight-row"><strong>Calidad de señal:</strong> ${fmtNote}</div>
        <div class="insight-actions no-print">
          <button class="btn" type="button" onclick="filterByCurrentSpecies()">Distribución nacional de «${escapeHtml(ev.sp_es || ev.sp)}»</button>
          <button class="btn" type="button" onclick="filterSinapInScope()">${sinActive ? 'Ver dentro y fuera de SINAP' : 'Filtrar solo en SINAP'}</button>
        </div>
      `;
    }

    function abrirMapaDesdeInicio() {
      irAVista('visor');
    }

    function showToast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.style.display = 'block';
      setTimeout(() => { el.style.display = 'none'; }, 2400);
    }

    function copiarApa() {
      const txt = '{{AUTHOR_CITE}} ({{RELEASE_YEAR}}). Observatorio Bioacústico Territorial de Chile ({{YEAR_SPAN_CL}}): diagnóstico nacional, homologación taxonómica y mapa sonoro espectral (Versión {{VERSION}}) [Software y conjunto de datos]. Zenodo. https://doi.org/{{DOI_CONCEPT}}';
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(txt)
          .then(() => showToast('Cita APA 7 copiada al portapapeles'))
          .catch(() => fallbackCopyText(txt));
      } else {
        fallbackCopyText(txt);
      }
    }

    function fallbackCopyText(txt) {
      try {
        const ta = document.createElement('textarea');
        ta.value = txt;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.left = '-9999px';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
        showToast('Cita APA 7 copiada al portapapeles');
      } catch (_e) {
        showToast('Cita APA 7 lista para copiar manualmente');
      }
    }

    function descargarJson() {
      try {
        const payload = JSON.stringify(D, null, 2);
        const blob = new Blob([payload], { type: 'application/json;charset=utf-8' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'ObservatorioBioacusticoChile.json';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        setTimeout(() => URL.revokeObjectURL(url), 1500);
        showToast('JSON del observatorio descargado');
      } catch (_e) {
        showToast('No fue posible generar la descarga JSON en este visor');
      }
    }

    function setActiveNavHighlight(capId) {
      document.querySelectorAll('.toc-btn').forEach(b => b.classList.toggle('active', b.dataset.cap === capId));
    }

    function ensureSectionAssets(capId) {
      if (capId === 'sec1' && !chartsInitialized.sec1) {
        setTimeout(renderSec1Charts, 80);
      } else if (capId === 'sec5' && !chartsInitialized.sec5) {
        setTimeout(renderSec5Charts, 80);
      } else if (capId === 'sec6') {
        setTimeout(() => {
          if (citMap) citMap.invalidateSize();
        }, 80);
      }
    }

    function setViewMode(mode) {
      viewMode = mode;
      const mainEl = document.getElementById('bookMain');
      document.querySelectorAll('.mode-btn').forEach(b => b.classList.toggle('active', b.dataset.mode === mode));
      if (mode === 'full') {
        mainEl.classList.add('full-book-mode');
        setTimeout(() => {
          renderSec1Charts();
          renderSec5Charts();
          if (citMap) citMap.invalidateSize();
        }, 120);
      } else {
        mainEl.classList.remove('full-book-mode');
        const currentBtn = document.querySelector('.toc-aside .toc-btn.active');
        const capId = currentBtn ? currentBtn.dataset.cap : 'sec1';
        cambiarCapitulo(capId, true);
      }
    }

    function irACapitulo(capId) {
      if (activeVista !== 'libro') irAVista('libro', false);
      if (viewMode === 'full') {
        setActiveNavHighlight(capId);
        const el = document.getElementById(capId);
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        ensureSectionAssets(capId);
      } else {
        cambiarCapitulo(capId, true);
      }
    }

    function irARef(refId) {
      irACapitulo('sec8');
      setTimeout(() => {
        const el = document.getElementById(refId);
        if (el) {
          el.scrollIntoView({ behavior: 'smooth', block: 'center' });
          el.style.background = '#eff6ff';
        }
      }, 150);
    }

    function cambiarCapitulo(capId, shouldScroll = true) {
      document.querySelectorAll('.chapter').forEach(el => el.classList.remove('active'));
      const target = document.getElementById(capId);
      if (target) target.classList.add('active');
      setActiveNavHighlight(capId);
      if (shouldScroll) {
        const shell = document.getElementById('main-content');
        if (shell) shell.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
      ensureSectionAssets(capId);
    }

    function renderKpiCardsHtml(cards) {
      return cards.map(c => `
        <div class="kpi">
          <div class="kpi-label">${c.label}</div>
          <div class="kpi-val">${c.val}</div>
          <div class="kpi-sub">${c.sub}</div>
        </div>
      `).join('');
    }

    function renderKpis() {
      const k = D.kpis;
      const nSpec = D.spectral && D.spectral.profiles_by_id ? Object.keys(D.spectral.profiles_by_id).length : 0;
      const cards = [
        { label: 'Audios Chile (dedup.)', val: k.total_chile.toLocaleString('es-CL'), sub: `${k.year_min_chile}–${k.year_max_chile} · GBIF + iNaturalist` },
        { label: 'WAV sin pérdida (CL)', val: (k.by_format_chile.wav || 0).toLocaleString('es-CL'), sub: `MP3: ${(k.by_format_chile.mp3 || 0).toLocaleString('es-CL')} · M4A: ${(k.by_format_chile.m4a || 0).toLocaleString('es-CL')}` },
        { label: 'Mapeo Catalogue of Life', val: k.col_pct + '%', sub: `${k.unique_col} códigos taxonómicos únicos` },
        { label: 'Mapeo IDEspecie SBAP', val: k.sbap_pct + '%', sub: `${k.unique_sbap} IDEspecie oficiales` },
        { label: 'Cobertura SINAP Chile', val: `${k.sinap_con_audio} / ${k.sinap_total}`, sub: `${k.en_sinap_chile.toLocaleString('es-CL')} audios dentro de SINAP` },
        { label: 'Piloto RMS', val: k.total_rms.toLocaleString('es-CL'), sub: `${k.by_format_rms.wav || 0} WAV · ${k.en_sinap_rms} en SINAP` },
      ];
      const homeCards = [
        { label: 'Registros sonoros Chile', val: k.total_chile.toLocaleString('es-CL'), sub: `16 regiones · 345 comunas · ${k.year_min_chile}–${k.year_max_chile}` },
        { label: 'Espectrogramas reales', val: nSpec.toLocaleString('es-CL'), sub: `0–12 kHz · ${(D.geophony ? D.geophony.total_cl : 0)} eventos de geofonía` },
        { label: 'Áreas SINAP con registro', val: `${k.sinap_con_audio} / ${k.sinap_total}`, sub: `${k.en_sinap_chile.toLocaleString('es-CL')} grabaciones dentro de áreas protegidas` },
        { label: 'WAV sin pérdida (CL)', val: (k.by_format_chile.wav || 0).toLocaleString('es-CL'), sub: `Cobertura taxonómica COL ${k.col_pct}% · SBAP ${k.sbap_pct}%` },
      ];
      const sec1El = document.getElementById('kpiGridSec1');
      const homeEl = document.getElementById('homeKpiGrid');
      if (sec1El) sec1El.innerHTML = renderKpiCardsHtml(cards);
      if (homeEl) homeEl.innerHTML = renderKpiCardsHtml(homeCards);
      const mzLinksEl = document.getElementById('homeMacroLinks');
      if (mzLinksEl && D.tables && Array.isArray(D.tables.macrozonas_cl)) {
        mzLinksEl.innerHTML = D.tables.macrozonas_cl
          .filter(m => m.macrozona !== 'Borde costero / Fuera de polígono')
          .map(m => `<button class="btn" type="button" onclick="jumpToVisorMacro('mz:${escapeHtml(m.macrozona)}')">${escapeHtml(m.macrozona)} (${Number(m.total || 0).toLocaleString('es-CL')})</button>`)
          .join('');
      }
    }

    function fmtDatasetLabel(name) {
      return String(name || '')
        .replace('(needs_id)', '(por validar)')
        .replace('(research)', '(grado investigación)')
        .replace('(casual)', '(registro casual)');
    }

    function fmtLicenciaLabel(name) {
      const s = String(name || '');
      if (s === 'http://creativecommons.org/licenses/by-sa/4.0/') return 'CC BY-SA 4.0 (Atribución, compartir igual)';
      if (s === 'cc-by-sa') return 'CC BY-SA (Atribución, compartir igual)';
      return s;
    }

    function populateDiagnosticTables() {
      const totCl = D.kpis.total_chile;

      document.getElementById('tblTaxonomiaBody').innerHTML = D.tables.taxonomia_cl.map(r => `
        <tr>
          <td><strong>${r.clase}</strong></td>
          <td class="mono"><strong>${r.total_cl.toLocaleString('es-CL')}</strong></td>
          <td class="mono">${(100 * r.total_cl / totCl).toFixed(1)}%</td>
          <td class="mono">${r.wav_cl.toLocaleString('es-CL')}</td>
          <td class="mono">${r.m4a_cl.toLocaleString('es-CL')}</td>
          <td class="mono">${r.mp3_cl.toLocaleString('es-CL')}</td>
          <td class="mono">${r.col_unicos}</td>
          <td class="mono">${r.sbap_unicos}</td>
          <td class="mono">${r.total_rms.toLocaleString('es-CL')}</td>
        </tr>
      `).join('');

      document.getElementById('tblRegionesBody').innerHTML = D.charts.regional_cl_full.map(r => `
        <tr>
          <td><strong>${r.region}</strong></td>
          <td class="mono"><strong>${r.total.toLocaleString('es-CL')}</strong></td>
          <td class="mono">${r.wav.toLocaleString('es-CL')}</td>
          <td class="mono">${(100 * r.wav / r.total).toFixed(1)}%</td>
          <td class="mono">${r.m4a.toLocaleString('es-CL')}</td>
          <td class="mono">${r.mp3.toLocaleString('es-CL')}</td>
          <td class="mono">${r.sinap.toLocaleString('es-CL')}</td>
          <td class="mono">${r.col_unicos}</td>
          <td class="mono">${r.sbap_unicos}</td>
        </tr>
      `).join('');

      document.getElementById('tblDatasetsBody').innerHTML = D.tables.datasets_cl.map(r => `
        <tr>
          <td>${r.source}</td>
          <td><strong>${fmtDatasetLabel(r.dataset)}</strong></td>
          <td class="mono"><strong>${r.total_cl.toLocaleString('es-CL')}</strong></td>
          <td class="mono">${r.wav_cl.toLocaleString('es-CL')}</td>
          <td class="mono">${r.m4a_cl.toLocaleString('es-CL')}</td>
          <td class="mono">${r.mp3_cl.toLocaleString('es-CL')}</td>
          <td class="mono">${r.total_rms.toLocaleString('es-CL')}</td>
        </tr>
      `).join('');

      document.getElementById('tblLicenciasBody').innerHTML = D.tables.licencias_cl.map(r => {
        const licLabel = fmtLicenciaLabel(r.licencia);
        const uso = licLabel.includes('CC0') || licLabel.includes('abierta') || licLabel.includes('BY-SA')
          ? 'Libre (académico y derivación con atribución)'
          : (licLabel.includes('No comercial') || licLabel.includes('Borror')
            ? 'Investigación científica y docencia (no comercial)'
            : 'Revisar ficha de origen antes de redistribuir');
        return `<tr>
          <td><strong>${licLabel}</strong></td>
          <td class="mono"><strong>${r.total_cl.toLocaleString('es-CL')}</strong></td>
          <td class="mono">${(100 * r.total_cl / totCl).toFixed(1)}%</td>
          <td class="mono">${r.wav_cl.toLocaleString('es-CL')}</td>
          <td>${uso}</td>
        </tr>`;
      }).join('');

      document.getElementById('tblEcosistemasRmsBody').innerHTML = D.tables.ecosistemas_rms.map(r => `
        <tr>
          <td class="mono">${r.cod_etr}</td>
          <td class="mono">${r.codigo_lp}</td>
          <td><strong>${r.piso}</strong></td>
          <td>${r.formacion}</td>
          <td class="mono"><strong>${r.total_rms.toLocaleString('es-CL')}</strong></td>
          <td class="mono">${r.wav_rms.toLocaleString('es-CL')}</td>
          <td class="mono">${r.sbap_unicos}</td>
        </tr>
      `).join('');

      if (document.getElementById('tblMacrozonasBody') && D.tables.macrozonas_cl) {
        document.getElementById('tblMacrozonasBody').innerHTML = D.tables.macrozonas_cl.map(r => `
          <tr>
            <td><strong>${escapeHtml(r.macrozona)}</strong></td>
            <td>${escapeHtml(r.regiones_txt)}</td>
            <td class="mono"><strong>${r.total.toLocaleString('es-CL')}</strong></td>
            <td class="mono">${r.pct_pais.toFixed(1).replace('.', ',')}%</td>
            <td class="mono">${r.wav.toLocaleString('es-CL')}</td>
            <td class="mono">${r.pct_wav.toFixed(1).replace('.', ',')}%</td>
            <td class="mono">${r.en_sinap.toLocaleString('es-CL')}</td>
            <td class="mono">${r.col_unicos}</td>
            <td class="mono">${r.sbap_unicos}</td>
            <td class="mono">${r.anfibios}</td>
            <td class="mono">${r.sinap_total ? `${r.sinap_con_audio} / ${r.sinap_total}` : '—'}</td>
          </tr>
        `).join('');
      }
      renderSinapNacionalTable();
    }

    function renderSinapNacionalTable() {
      const tb = document.getElementById('sinapNacionalTbody');
      if (!tb || !Array.isArray(D.sinap_nacional)) return;
      const q = (document.getElementById('sinapNacSearch') ? document.getElementById('sinapNacSearch').value : '').trim().toLowerCase();
      const est = document.getElementById('sinapNacEstado') ? document.getElementById('sinapNacEstado').value : 'ALL';
      const mz = document.getElementById('sinapNacMacro') ? document.getElementById('sinapNacMacro').value : 'ALL';
      const rows = D.sinap_nacional.filter(u => {
        if (est === 'WITH_DATA' && u.audios === 0) return false;
        if (est === 'SILENT' && u.audios > 0) return false;
        if (mz !== 'ALL' && u.macrozona !== mz) return false;
        if (q) {
          const hay = `${u.nombre} ${u.categoria} ${u.region} ${u.macrozona}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
      const lbl = document.getElementById('sinapNacCountLbl');
      if (lbl) lbl.textContent = `${rows.length} de ${D.sinap_nacional.length} unidades SINAP`;
      tb.innerHTML = rows.map(u => {
        const estado = u.audios === 0
          ? '<span style="color:#b91c1c; font-weight:600;">En silencio (0)</span>'
          : (u.wav >= 10
            ? '<span style="color:#0f766e; font-weight:600;">Línea base WAV</span>'
            : 'Cobertura inicial');
        return `<tr>
          <td><strong>${escapeHtml(u.nombre)}</strong></td>
          <td>${escapeHtml(u.categoria)}</td>
          <td>${escapeHtml(u.region)}</td>
          <td>${escapeHtml(u.macrozona)}</td>
          <td class="mono">${Number(u.sup_ha || 0).toLocaleString('es-CL', { maximumFractionDigits: 1 })}</td>
          <td class="mono"><strong>${u.audios}</strong></td>
          <td class="mono">${u.wav}</td>
          <td class="mono">${u.sbap}</td>
          <td>${estado}</td>
        </tr>`;
      }).join('');
    }

    function renderSec1Charts() {
      if (typeof Plotly === 'undefined') return;
      if (chartsInitialized.sec1) {
        Plotly.Plots.resize('chartTemporalCl');
        Plotly.Plots.resize('chartRegionalCl');
        return;
      }
      chartsInitialized.sec1 = true;
      const t = D.charts.temporal_cl;
      Plotly.newPlot('chartTemporalCl', [
        { x: t.years, y: t.wav, name: 'WAV (sin pérdida)', type: 'bar', marker: { color: '#0f766e' } },
        { x: t.years, y: t.m4a, name: 'M4A / MP4', type: 'bar', marker: { color: '#003865' } },
        { x: t.years, y: t.mp3, name: 'MP3', type: 'bar', marker: { color: '#d97706' } },
      ], {
        barmode: 'stack',
        margin: { t: 15, r: 15, b: 40, l: 48 },
        legend: { orientation: 'h', y: 1.12 },
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        font: { family: 'Roboto, sans-serif', size: 11 },
      }, { responsive: true, displayModeBar: false });

      const r = D.charts.regional_cl;
      const isNarrow = window.innerWidth <= 640;
      Plotly.newPlot('chartRegionalCl', [
        { y: r.map(x => x.region), x: r.map(x => x.total), name: 'Total audios', type: 'bar', orientation: 'h', marker: { color: '#6493B5' } },
        { y: r.map(x => x.region), x: r.map(x => x.wav), name: 'WAV', type: 'bar', orientation: 'h', marker: { color: '#0f766e' } },
      ], {
        barmode: 'overlay',
        margin: { t: 15, r: 18, b: 36, l: isNarrow ? 128 : 215 },
        legend: { orientation: 'h', y: 1.1 },
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        font: { family: 'Roboto, sans-serif', size: isNarrow ? 10 : 11 },
      }, { responsive: true, displayModeBar: false });
    }

    function renderSec5Charts() {
      if (typeof Plotly === 'undefined') return;
      if (chartsInitialized.sec5) {
        Plotly.Plots.resize('chartMonthlyRms');
        Plotly.Plots.resize('chartHorariosRms');
        return;
      }
      chartsInitialized.sec5 = true;
      const meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'];
      Plotly.newPlot('chartMonthlyRms', [{
        x: meses,
        y: D.charts.monthly_rms,
        type: 'scatter',
        mode: 'lines+markers',
        fill: 'tozeroy',
        line: { color: '#003865', width: 2.5 },
        marker: { color: '#0f766e', size: 7 },
      }], {
        margin: { t: 15, r: 15, b: 36, l: 45 },
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        font: { family: 'Roboto, sans-serif', size: 11 },
      }, { responsive: true, displayModeBar: false });

      const h = D.charts.horarios_rms;
      Plotly.newPlot('chartHorariosRms', [
        { x: h.map(x => x.franja), y: h.map(x => x.total), name: 'Total con hora', type: 'bar', marker: { color: '#6493B5' } },
        { x: h.map(x => x.franja), y: h.map(x => x.wav), name: 'WAV', type: 'bar', marker: { color: '#0f766e' } },
      ], {
        barmode: 'overlay',
        margin: { t: 15, r: 15, b: 68, l: 45 },
        legend: { orientation: 'h', y: 1.12 },
        paper_bgcolor: 'transparent',
        plot_bgcolor: 'transparent',
        font: { family: 'Roboto, sans-serif', size: 11 },
      }, { responsive: true, displayModeBar: false });
    }

    function populateSinapRmsTable() {
      const tb = document.getElementById('sinapRmsTbody');
      tb.innerHTML = D.sinap_rms_table.map(u => {
        const estado = u.audios_total === 0
          ? 'Sin registros'
          : (u.audios_wav >= 10
            ? 'Con línea base WAV'
            : 'Cobertura inicial');
        return `<tr>
          <td><strong>${u.Nombre}</strong></td>
          <td>${u['Categoría'] || ''}</td>
          <td class="mono">${Number(u.Sup_Dec_ha || 0).toLocaleString('es-CL', { maximumFractionDigits: 1 })}</td>
          <td class="mono"><strong>${u.audios_total}</strong></td>
          <td class="mono">${u.audios_wav}</td>
          <td class="mono">${u.especies_sbap_unicas}</td>
          <td>${estado}</td>
        </tr>`;
      }).join('');
    }

    function escapeHtml(s) {
      return String(s || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function originPillHtml(org, iucn) {
      let cls = 'origin-native';
      if (org === 'Endémica') cls = 'origin-endemic';
      else if (org && org.includes('Introducida')) cls = 'origin-introduced';
      else if (org === 'Geofonía') cls = 'origin-geofonia';
      const base = org ? `<span class="origin-pill ${cls}">${escapeHtml(org)}</span>` : '';
      const cs = iucn ? ` <span class="origin-pill origin-iucn" title="Categoría IUCN global">IUCN ${escapeHtml(iucn)}</span>` : '';
      return base + cs;
    }

    function renderSpeciesTable() {
      const q = (document.getElementById('spSearch').value || '').trim().toLowerCase();
      const orgFlt = document.getElementById('spOrigin') ? document.getElementById('spOrigin').value : 'ALL';
      const rows = D.species.filter(s => {
        if (orgFlt !== 'ALL') {
          const o = String(s.origin || '');
          if (!o.includes(orgFlt)) return false;
        }
        if (!q) return true;
        return (
          String(s.name || '').toLowerCase().includes(q) ||
          String(s.name_es || '').toLowerCase().includes(q) ||
          String(s.origin || '').toLowerCase().includes(q) ||
          String(s.sbap || '').toLowerCase().includes(q) ||
          String(s.col || '').toLowerCase().includes(q) ||
          String(s.gbif || '').includes(q) ||
          String(s.fam || '').toLowerCase().includes(q)
        );
      });
      document.getElementById('spCountLabel').textContent = rows.length > 100
        ? `${rows.length} taxones coinciden (mostrando primeros 100; Excel exporta ${rows.length})`
        : `${rows.length} taxones coinciden`;
      document.getElementById('speciesTbody').innerHTML = rows.slice(0, 100).map(s => `
        <tr>
          <td class="mono"><strong>${s.sbap || '—'}</strong></td>
          <td class="mono">${s.col || '—'}</td>
          <td class="mono">${s.gbif || '—'}</td>
          <td><em>${escapeHtml(s.name)}</em></td>
          <td>${escapeHtml(s.name_es || '—')}</td>
          <td>${originPillHtml(s.origin, s.iucn) || '—'}</td>
          <td>${escapeHtml(s.fam || '—')}</td>
          <td class="mono">${s.cl}</td>
          <td class="mono">${s.wav_cl}</td>
          <td class="mono"><strong>${s.rms}</strong></td>
          <td class="mono">${s.wav_rms}</td>
          <td class="mono">${s.ymin || '?'}–${s.ymax || '?'}</td>
        </tr>
      `).join('');
    }

    function renderGalleryMacroPills() {
      const box = document.getElementById('galMacroPills');
      if (!box || !D.spectral || !D.spectral.carousel) return;
      const allItems = D.spectral.carousel;
      const mzs = ['ALL', 'Norte Grande', 'Norte Chico', 'Zona Central', 'Zona Sur', 'Zona Austral'];
      box.innerHTML = mzs.map(mz => {
        const cnt = mz === 'ALL' ? allItems.length : allItems.filter(c => (c.macrozona || '') === mz).length;
        const lbl = mz === 'ALL' ? `Todas (${cnt})` : `${mz} (${cnt})`;
        return `<button class="gal-pill ${galleryMacro === mz ? 'active' : ''}" data-galmz="${escapeHtml(mz)}" type="button" onclick="setGalleryMacro('${escapeHtml(mz)}')">${lbl}</button>`;
      }).join('');
    }

    function setGalleryMacro(mz) {
      galleryMacro = mz || 'ALL';
      renderGeoCarousel();
    }

    function setGalleryKind(kind) {
      galleryKind = kind || 'ALL';
      document.querySelectorAll('#galKindPills .gal-pill').forEach(b => {
        b.classList.toggle('active', b.dataset.galkind === galleryKind);
      });
      renderGeoCarousel();
    }

    function updateGalleryPlayerBar(cardObj, isPlaying = false) {
      const thumbEl = document.getElementById('galBarThumb');
      const eyeEl = document.getElementById('galBarEyebrow');
      const titleEl = document.getElementById('galBarTitle');
      const subEl = document.getElementById('galBarSub');
      const bandsEl = document.getElementById('galleryPlayerBands');
      const visorBtn = document.getElementById('galOpenInVisorBtn');
      if (!cardObj) return;
      if (thumbEl) {
        if (cardObj.photo_url) {
          thumbEl.src = cardObj.photo_url;
          thumbEl.style.visibility = 'visible';
        } else {
          thumbEl.style.visibility = 'hidden';
        }
      }
      const kindLbl = cardObj.kind === 'geofonia' ? 'Geofonía' : 'Biofonía';
      if (eyeEl) eyeEl.textContent = `${kindLbl} · ${cardObj.macrozona || 'Chile'} · ${cardObj.com || 'Territorio'}`;
      if (titleEl) titleEl.textContent = cardObj.title || cardObj.sp || 'Estación sonora';
      if (subEl) subEl.textContent = `${cardObj.subtitle || cardObj.habitat || ''} · Pico ${cardObj.peak_hz} Hz`;
      if (bandsEl && cardObj.bands) bandsEl.innerHTML = buildSpecBandsHtml({ bands: cardObj.bands });
      if (visorBtn) visorBtn.disabled = false;
      document.querySelectorAll('#geoCarouselTrack .carousel-card').forEach(el => {
        const isAct = el.dataset.cid === cardObj.id;
        el.classList.toggle('active-card', isAct);
        const btn = el.querySelector('.gal-play-btn');
        if (btn) btn.textContent = (isAct && isPlaying) ? '⏸ Pausar' : '▶ Escuchar';
      });
    }

    function playGalleryStation(cardId, toggleIfActive = true) {
      const allItems = (D.spectral && D.spectral.carousel) || [];
      const cardObj = allItems.find(c => c.id === cardId);
      const gp = document.getElementById('galleryAudioPlayer');
      const gst = document.getElementById('galAudioStatus');
      if (!cardObj || !gp) return;

      const isSame = activeCarouselId === cardId && gp.getAttribute('data-loaded-id') === cardId;
      activeCarouselId = cardId;
      updateGalleryPlayerBar(cardObj, !isSame || gp.paused);

      if (isSame && toggleIfActive && !gp.paused) {
        gp.pause();
        updateGalleryPlayerBar(cardObj, false);
        return;
      }

      pauseOtherAudioPlayers('galleryAudioPlayer');
      if (!isSame || !gp.src) {
        gp.pause();
        gp.src = cardObj.url;
        gp.setAttribute('data-loaded-id', cardId);
        gp.load();
      }
      if (gst) gst.textContent = 'Conectando audio de la estación...';
      const pr = gp.play();
      if (pr && typeof pr.then === 'function') {
        pr.then(() => updateGalleryPlayerBar(cardObj, true)).catch((err) => {
          if (err && err.name === 'AbortError') return;
          if (gst) gst.textContent = 'Pulse ▶ en el reproductor superior para iniciar.';
          updateGalleryPlayerBar(cardObj, false);
        });
      }
    }

    function stepGalleryTrack(delta) {
      const pool = galleryVisibleItems.length ? galleryVisibleItems : ((D.spectral && D.spectral.carousel) || []);
      if (!pool.length) return;
      const curIdx = pool.findIndex(c => c.id === activeCarouselId);
      const nextIdx = curIdx < 0 ? 0 : (curIdx + delta + pool.length) % pool.length;
      playGalleryStation(pool[nextIdx].id, false);
    }

    function openCurrentGalleryInVisor() {
      if (activeCarouselId) focusCarouselItem(activeCarouselId, false);
    }

    function renderGeoCarousel() {
      renderGalleryMacroPills();
      const track = document.getElementById('geoCarouselTrack');
      if (!track || !D.spectral || !D.spectral.carousel) return;
      const allItems = D.spectral.carousel;
      const items = allItems.filter(c => {
        if (galleryMacro !== 'ALL' && (c.macrozona || '') !== galleryMacro) return false;
        if (galleryKind !== 'ALL' && (c.kind || '') !== galleryKind) return false;
        return true;
      });
      galleryVisibleItems = items;
      const cnote = document.getElementById('carouselCountNote');
      if (cnote) {
        const mzTxt = galleryMacro !== 'ALL' ? ` en ${galleryMacro}` : ' en las 5 macrozonas de Chile';
        const kindTxt = galleryKind === 'biofonia' ? ' · Biofonía' : (galleryKind === 'geofonia' ? ' · Geofonía' : '');
        cnote.textContent = `${items.length} estaciones curadas${mzTxt}${kindTxt} con fotografía y reproducción directa.`;
      }
      const gp = document.getElementById('galleryAudioPlayer');
      const isPlayingNow = Boolean(gp && !gp.paused);
      track.innerHTML = items.map(c => {
        const imgHtml = c.photo_url
          ? `<img class="carousel-thumb" src="${c.photo_url}" alt="${escapeHtml(c.title)}" loading="eager" onerror="this.style.display='none'" />`
          : `<div class="carousel-thumb-empty"><div><strong>${escapeHtml(c.habitat || 'Paisaje sonoro')}</strong><br/><span>Solo audio de terreno</span></div></div>`;
        const ecoKey = escapeHtml(c.category || (c.kind === 'geofonia' ? 'hidrologia' : 'esclerofilo'));
        const kindLbl = c.kind === 'geofonia' ? 'Geofonía' : 'Biofonía';
        const mzLbl = c.macrozona ? ` · ${escapeHtml(c.macrozona)}` : '';
        const isAct = c.id === activeCarouselId;
        return `<article class="carousel-card ${isAct ? 'active-card' : ''}" data-eco="${ecoKey}" data-cid="${escapeHtml(c.id)}">
          ${imgHtml}
          <div class="carousel-body">
            <div class="carousel-eyebrow">${kindLbl}${mzLbl} · ${escapeHtml(c.com || 'Chile')}</div>
            <div class="carousel-title">${escapeHtml(c.title)}</div>
            <div class="carousel-sub">${escapeHtml(c.subtitle || c.habitat || '')}</div>
            <div class="carousel-metrics">Pico ${c.peak_hz} Hz · Aves ${c.bands.paseriformes}% · Geof. ${c.bands.geofonia}%</div>
          </div>
          <div class="carousel-actions no-print">
            <button class="btn btn-navy gal-play-btn" type="button" onclick="playGalleryStation('${escapeHtml(c.id)}', true)">${(isAct && isPlayingNow) ? '⏸ Pausar' : '▶ Escuchar'}</button>
            <button class="btn" type="button" onclick="focusCarouselItem('${escapeHtml(c.id)}', false)">⌖ Ver en mapa</button>
          </div>
        </article>`;
      }).join('');
      if (!activeCarouselId && items.length) {
        activeCarouselId = items[0].id;
        updateGalleryPlayerBar(items[0], false);
        if (gp && items[0].url && gp.getAttribute('data-loaded-id') !== items[0].id) {
          gp.src = items[0].url;
          gp.setAttribute('data-loaded-id', items[0].id);
        }
      }
    }

    function scrollCarousel(dir) {
      const track = document.getElementById('geoCarouselTrack');
      if (track) track.scrollBy({ left: dir * 280, behavior: 'smooth' });
    }

    function focusCarouselItem(cardId, autoplay = false) {
      activeCarouselId = cardId;
      const cardObj = (D.spectral && D.spectral.carousel || []).find(c => c.id === cardId);
      const inGeo = (D.geophony && D.geophony.events || []).some(e => e.id === cardId);
      const inRms = D.rms_events.some(e => e.id === cardId);
      const targetReg = inRms
        ? 'Metropolitana de Santiago'
        : ((cardObj && cardObj.region) ? cardObj.region : ((cardObj && cardObj.macrozona) ? `mz:${cardObj.macrozona}` : 'ALL_CHILE'));
      irAVista('visor', false);
      initMapOnce();
      const fltReg = document.getElementById('fltRegion');
      if (fltReg) {
        fltReg.value = targetReg;
        populateComunasForRegion(fltReg.value);
      }
      if (mapOverlays) {
        const showCom = !targetReg.startsWith('mz:') && targetReg !== 'ALL_CHILE';
        setOverlayState('regiones', !inRms);
        setOverlayState('comunas', showCom);
        setOverlayState('cerros', inRms);
      }
      document.getElementById('fltComponent').value = (inGeo && !inRms) ? 'GEOPHONY_CL' : (inGeo ? 'GEOPHONY_CL' : 'ALL_RMS');
      document.getElementById('fltFormat').value = 'ALL';
      document.getElementById('fltSinap').value = 'ALL';
      document.getElementById('fltComuna').value = 'ALL';
      document.getElementById('fltPhoto').value = 'ALL';
      document.getElementById('fltYearMin').value = String((D.kpis && D.kpis.year_min_chile) || '{{YEAR_MIN_CL}}');
      const fltHost = document.getElementById('fltAudioHost');
      if (fltHost) fltHost.value = 'ALL';
      document.getElementById('fltQuery').value = '';
      selectedEventIdx = -1;
      applyMapFilters();
      let idx = filteredEvents.findIndex(e => e.id === cardId);
      if (idx < 0 && fltReg && fltReg.value !== 'ALL_CHILE') {
        fltReg.value = 'ALL_CHILE';
        populateComunasForRegion('ALL_CHILE');
        applyMapFilters();
        idx = filteredEvents.findIndex(e => e.id === cardId);
      }
      if (idx >= 0) {
        selectEvent(idx, true, autoplay);
      }
      const scrollEl = document.getElementById('mapStageShell');
      if (scrollEl) scrollEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function regionFillColor(total) {
      if (total >= 1500) return '#0f766e';
      if (total >= 600) return '#0284c7';
      if (total >= 200) return '#38bdf8';
      return '#94a3b8';
    }

    let listLimit = 80;

    function populateRegionSelector() {
      const selReg = document.getElementById('fltRegion');
      if (!selReg || !Array.isArray(D.regiones_meta)) return;
      const rmsMeta = D.regiones_meta.find(r => r.region === 'Metropolitana de Santiago');
      const totalCl = (D.kpis && D.kpis.total_chile) || getAllNationalEvents().length;
      const parts = [
        `<option value="Metropolitana de Santiago">Metropolitana de Santiago · Piloto (${(rmsMeta ? rmsMeta.total : D.rms_events.length).toLocaleString('es-CL')})</option>`,
        `<option value="ALL_CHILE">Todo Chile · Vista Nacional (${totalCl.toLocaleString('es-CL')})</option>`,
      ];
      if (D.tables && Array.isArray(D.tables.macrozonas_cl)) {
        const mzOpts = D.tables.macrozonas_cl
          .filter(m => m.macrozona !== 'Borde costero / Fuera de polígono')
          .map(m => `<option value="mz:${escapeHtml(m.macrozona)}">Macrozona ${escapeHtml(m.macrozona)} (${m.total.toLocaleString('es-CL')})</option>`)
          .join('');
        parts.push(`<optgroup label="Por Macrozona Bioclimática">${mzOpts}</optgroup>`);
      }
      const regOpts = D.regiones_meta
        .filter(m => m.region !== 'Metropolitana de Santiago')
        .map(m => `<option value="${escapeHtml(m.region)}">${escapeHtml(m.region)} (${m.total.toLocaleString('es-CL')})</option>`)
        .join('');
      parts.push(`<optgroup label="Por Región / Borde costero">${regOpts}</optgroup>`);
      selReg.innerHTML = parts.join('');
      selReg.value = 'Metropolitana de Santiago';
    }

    function matchRegionScope(e, regScope, isGeo) {
      if (regScope === 'ALL_CHILE') return true;
      if (regScope.startsWith('mz:')) {
        const mzTarget = regScope.slice(3);
        return (e.mz || '') === mzTarget && e.reg !== 'Borde costero / Fuera de polígono';
      }
      if (isGeo) {
        if (regScope === 'Metropolitana de Santiago') return Boolean(e.es_rms || e.reg === 'Metropolitana de Santiago');
        return (e.reg || e.reg_adj || e.com) === regScope;
      }
      return (e.reg || 'Metropolitana de Santiago') === regScope;
    }

    function populateComunasForRegion(regScope) {
      const selCom = document.getElementById('fltComuna');
      if (!selCom) return;
      const pool = regScope === 'ALL_CHILE'
        ? getAllNationalEvents()
        : getAllNationalEvents().filter(e => matchRegionScope(e, regScope, false));
      const comSet = Array.from(new Set(pool.map(e => e.com).filter(Boolean))).sort((a, b) => a.localeCompare(b, 'es'));
      selCom.innerHTML = '<option value="ALL">Todas las comunas</option>' + comSet.map(c => `<option value="${escapeHtml(c)}">${escapeHtml(c)}</option>`).join('');
    }

    function setOverlayState(key, visible) {
      const mapIds = { events: 'chkLyrEvents', sinap: 'chkLyrSinap', regiones: 'chkLyrRegiones', comunas: 'chkLyrComunas', cerros: 'chkLyrCerros' };
      const cb = document.getElementById(mapIds[key]);
      if (cb) cb.checked = visible;
      toggleMapOverlay(key, visible);
    }

    function onRegionScopeChange() {
      const selReg = document.getElementById('fltRegion');
      const regScope = selReg ? selReg.value : 'Metropolitana de Santiago';
      const isRms = regScope === 'Metropolitana de Santiago';
      const showComunas = !regScope.startsWith('mz:') && regScope !== 'ALL_CHILE' && regScope !== 'Borde costero / Fuera de polígono';
      if (mapOverlays) {
        setOverlayState('regiones', !isRms);
        setOverlayState('comunas', showComunas);
        setOverlayState('cerros', isRms);
      }
      populateComunasForRegion(regScope);
      document.getElementById('fltComuna').value = 'ALL';
      selectedEventIdx = -1;
      applyMapFilters();
      if (map) {
        if (regScope === 'ALL_CHILE') {
          map.setView([-36.5, -71.5], 4);
        } else if (isRms) {
          map.setView([-33.48, -70.66], 9);
        } else if (regScope.startsWith('mz:') && Array.isArray(D.regiones_meta)) {
          const mzTarget = regScope.slice(3);
          const mzs = D.regiones_meta.filter(m => m.macrozona === mzTarget && m.bbox);
          if (mzs.length) {
            const sLat = Math.min(...mzs.map(m => m.bbox[0][0]));
            const sLon = Math.min(...mzs.map(m => m.bbox[0][1]));
            const nLat = Math.max(...mzs.map(m => m.bbox[1][0]));
            const nLon = Math.max(...mzs.map(m => m.bbox[1][1]));
            map.fitBounds([[sLat, sLon], [nLat, nLon]], { padding: [20, 20], maxZoom: 9 });
          }
        } else if (Array.isArray(D.regiones_meta)) {
          const meta = D.regiones_meta.find(m => m.region === regScope);
          if (meta && meta.bbox) {
            map.fitBounds(meta.bbox, { padding: [20, 20], maxZoom: 10 });
          }
        }
      }
    }

    function initMapOnce() {
      if (map) return;
      if (typeof L === 'undefined') {
        const el = document.getElementById('bioMap');
        if (el) el.innerHTML = '<div style="padding:1.5rem; color:#334155; font-size:0.86rem;">Mapa cartográfico interactivo no disponible sin conexión a librerías externas; el listado lateral, espectrograma y reproductor siguen operando normalmente.</div>';
        populateRegionSelector();
        populateComunasForRegion('Metropolitana de Santiago');
        renderGeoCarousel();
        applyMapFilters();
        return;
      }
      map = L.map('bioMap', { preferCanvas: true, tap: true, tapTolerance: 22 }).setView([-33.48, -70.66], 9);

      // Basemaps libres sin API key (proveedores Esri de leaflet-providers)
      const esriGray = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ',
        maxZoom: 16,
      }).addTo(map);
      const esriStreet = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri',
        maxZoom: 19,
      });
      const esriTopo = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri',
        maxZoom: 19,
      });
      const esriSat = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri',
        maxZoom: 19,
      });

      const comunasSrc = D.layers.comunas_chile || D.layers.comunas_rms || { type: 'FeatureCollection', features: [] };
      const comunasLayer = L.geoJSON(comunasSrc, {
        style: { color: '#64748b', weight: 0.9, fillOpacity: 0 },
        onEachFeature: (f, l) => l.bindTooltip(`${f.properties.COMUNA || ''}${f.properties.REGION ? ' · ' + f.properties.REGION : ''}`, { sticky: true }),
      }).addTo(map);

      const regionesLayer = L.geoJSON(D.layers.regiones_chile || { type: 'FeatureCollection', features: [] }, {
        style: (f) => {
          const p = f.properties || {};
          return {
            color: '#1e293b',
            weight: 1.4,
            fillColor: regionFillColor(p.total || 0),
            fillOpacity: 0.14,
          };
        },
        onEachFeature: (f, l) => {
          const p = f.properties || {};
          l.bindPopup(`<strong>${escapeHtml(p.REGION || '')}</strong><br/>Macrozona: ${escapeHtml(p.macrozona || '')}<br/>Registros: <b>${Number(p.total || 0).toLocaleString('es-CL')}</b> (WAV: ${Number(p.wav || 0).toLocaleString('es-CL')})<br/>En SINAP: ${Number(p.sinap || 0).toLocaleString('es-CL')} · Especies SBAP: ${Number(p.sbap_unicos || 0)}`);
        },
      });

      const sinapSrc = D.layers.sinap_chile || D.layers.sinap_rms;
      const sinapLayer = L.geoJSON(sinapSrc, {
        style: (f) => {
          const p = f.properties || {};
          const hasAudio = Number(p.audios_total || 0) > 0;
          return hasAudio
            ? { color: '#0f766e', weight: 1.8, fillColor: '#14b8a6', fillOpacity: 0.22 }
            : { color: '#b91c1c', weight: 1.3, dashArray: '4 3', fillColor: '#ef4444', fillOpacity: 0.13 };
        },
        onEachFeature: (f, l) => {
          const p = f.properties || {};
          const hasAudio = Number(p.audios_total || 0) > 0;
          const brechaTxt = hasAudio
            ? `Audios: <b>${Number(p.audios_total).toLocaleString('es-CL')}</b> (WAV: ${Number(p.audios_wav || 0).toLocaleString('es-CL')}) · SBAP: ${Number(p.especies_sbap_unicas || 0)}`
            : `<span style="color:#b91c1c; font-weight:700;">Brecha prioritaria: 0 grabaciones en inventario</span>`;
          l.bindPopup(`<strong>${escapeHtml(p.Nombre || '')}</strong><br/>${escapeHtml(p['Categoría'] || '')}${p['Región'] ? ' · ' + escapeHtml(p['Región']) : ''}<br/>Sup: ${Number(p.Sup_Dec_ha || 0).toLocaleString('es-CL')} ha<br/>${brechaTxt}`);
        },
      }).addTo(map);

      const cerrosLayer = L.geoJSON(D.layers.cerros_rms, {
        pointToLayer: (f, latlng) => L.circleMarker(latlng, { radius: 5, color: '#7c2d12', fillColor: '#ea580c', fillOpacity: 0.85, weight: 1 }),
        onEachFeature: (f, l) => l.bindPopup(`<strong>Cerro Isla: ${f.properties.nombre || ''}</strong><br/>Comunas: ${f.properties.comunas || ''}<br/>Altitud: ${f.properties.altitud || '?'} m`),
      }).addTo(map);

      clusterGroup = L.markerClusterGroup({
        chunkedLoading: true,
        maxClusterRadius: 36,
        spiderfyOnMaxZoom: true,
        spiderfyDistanceMultiplier: 1.9,
        showCoverageOnHover: false,
        zoomToBoundsOnClick: true,
      });
      map.addLayer(clusterGroup);

      clusterGroup.on('clusterclick', (a) => {
        const b = a.layer.getBounds();
        const span = Math.max(Math.abs(b.getNorth() - b.getSouth()), Math.abs(b.getEast() - b.getWest()));
        if (span < 0.00055) {
          const center = b.getCenter();
          const nearIdx = findColocatedIndices(center.lat, center.lng);
          if (nearIdx.length > 0) {
            handleMarkerTap(nearIdx[0], false);
          }
        }
      });

      mapBasemaps = { gray: esriGray, street: esriStreet, topo: esriTopo, sat: esriSat };
      mapOverlays = { events: clusterGroup, sinap: sinapLayer, regiones: regionesLayer, comunas: comunasLayer, cerros: cerrosLayer };

      L.control.layers(
        { 'Esri Gris claro (Libre)': esriGray, 'Esri Calles': esriStreet, 'Esri Topográfico': esriTopo, 'Esri Satélite': esriSat },
        { 'Eventos Sonoros': clusterGroup, 'SINAP Chile ({{SINAP_TOTAL}})': sinapLayer, 'Regiones de Chile ({{N_REGIONES}})': regionesLayer, 'Comunas de Chile ({{N_COMUNAS}})': comunasLayer, 'Cerros Isla (RMS)': cerrosLayer },
        { collapsed: true }
      ).addTo(map);

      map.on('baselayerchange', (ev) => {
        const sel = document.getElementById('mapBasemapSelect');
        if (!sel) return;
        Object.keys(mapBasemaps).forEach(k => {
          if (mapBasemaps[k] === ev.layer) sel.value = k;
        });
      });
      const syncOverlayCheck = (ev, checked) => {
        const mapIds = { events: 'chkLyrEvents', sinap: 'chkLyrSinap', regiones: 'chkLyrRegiones', comunas: 'chkLyrComunas', cerros: 'chkLyrCerros' };
        Object.keys(mapOverlays).forEach(k => {
          if (mapOverlays[k] === ev.layer) {
            const cb = document.getElementById(mapIds[k]);
            if (cb) cb.checked = checked;
          }
        });
      };
      map.on('overlayadd', (ev) => syncOverlayCheck(ev, true));
      map.on('overlayremove', (ev) => syncOverlayCheck(ev, false));

      populateRegionSelector();
      populateComunasForRegion('Metropolitana de Santiago');
      renderGeoCarousel();
      applyMapFilters();
    }

    function initMiniMap(lat, lon) {
      if (typeof L === 'undefined') return;
      if (!miniMap) {
        miniMap = L.map('miniSatMap', { zoomControl: true, attributionControl: false }).setView([lat, lon], 16);
        L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
          maxZoom: 19,
        }).addTo(miniMap);
        miniMarker = L.circleMarker([lat, lon], {
          radius: 7, color: '#ffffff', weight: 2, fillColor: '#0f766e', fillOpacity: 0.95,
        }).addTo(miniMap);
      } else {
        miniMap.setView([lat, lon], 16);
        miniMarker.setLatLng([lat, lon]);
      }
      setTimeout(() => { if (miniMap) miniMap.invalidateSize(); }, 60);
    }

    function resetMapFilters() {
      const fltReg = document.getElementById('fltRegion');
      if (fltReg) fltReg.value = 'Metropolitana de Santiago';
      populateComunasForRegion('Metropolitana de Santiago');
      if (mapOverlays) {
        setOverlayState('regiones', false);
        setOverlayState('comunas', true);
        setOverlayState('cerros', true);
        setOverlayState('sinap', true);
        setOverlayState('events', true);
      }
      document.getElementById('fltComponent').value = 'ALL_RMS';
      document.getElementById('fltYearMin').value = String((D.kpis && D.kpis.year_min_chile) || '{{YEAR_MIN_CL}}');
      document.getElementById('fltComuna').value = 'ALL';
      document.getElementById('fltFormat').value = 'ALL';
      document.getElementById('fltSinap').value = 'ALL';
      document.getElementById('fltPhoto').value = 'ALL';
      const fltHost = document.getElementById('fltAudioHost');
      if (fltHost) fltHost.value = 'ALL';
      document.getElementById('fltQuery').value = '';
      selectedEventIdx = -1;
      applyMapFilters();
      if (map) map.setView([-33.48, -70.66], 9);
      if (filteredEvents.length > 0) selectEvent(0, true, false);
    }

    function extColor(ext, ev) {
      if (ev && (ev.is_sc || ev.cls === 'Geofonía')) return '#1d4ed8';
      if (ext === 'wav') return '#0f766e';
      if (ext === 'm4a') return '#003865';
      return '#d97706';
    }

    function renderAudioList() {
      const listEl = document.getElementById('audioList');
      const subsetNote = document.getElementById('filteredSubsetNote');
      if (!listEl) return;
      const shown = Math.min(filteredEvents.length, listLimit);
      if (subsetNote) {
        subsetNote.textContent = filteredEvents.length > shown ? `Mostrando ${shown.toLocaleString('es-CL')} de ${filteredEvents.length.toLocaleString('es-CL')}` : '';
      }
      const subset = filteredEvents.slice(0, shown);
      let htmlList = subset.map((ev, idx) => {
        const displayTitle = ev.sp_es && ev.cls !== 'Geofonía' ? `${ev.sp_es} (<em>${ev.sp}</em>)` : escapeHtml(ev.sp);
        const placeLbl = ev.com || ev.reg_adj || ev.reg || 'Chile';
        const isHttp = Boolean(ev.url && String(ev.url).startsWith('http://'));
        const badgeExt = `${(ev.ext || '?').toUpperCase()}${ev.direct && !isHttp ? '' : ' · ↗'}`;
        return `<button class="audio-list-item ${idx === selectedEventIdx ? 'selected' : ''}" type="button" onclick="selectEvent(${idx}, true)">
          <span style="min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">
            <strong>${displayTitle}</strong> · ${escapeHtml(placeLbl)} (${ev.yr || '?'})
          </span>
          <span class="fmt-tag" title="${ev.direct && !isHttp ? 'Reproducción directa en visor (iNaturalist)' : 'Fuente externa (apertura directa disponible)'}">${badgeExt}</span>
        </button>`;
      }).join('');
      if (filteredEvents.length > shown) {
        const rem = filteredEvents.length - shown;
        htmlList += `<button class="btn" type="button" onclick="loadMoreAudioList()" style="margin-top:0.35rem; width:100%; font-size:0.75rem;">Cargar más (+${Math.min(80, rem)} · quedan ${rem.toLocaleString('es-CL')})</button>`;
      }
      listEl.innerHTML = htmlList;
    }

    function loadMoreAudioList() {
      listLimit += 80;
      renderAudioList();
    }

    function applyMapFilters() {
      listLimit = 80;
      const regScope = document.getElementById('fltRegion') ? document.getElementById('fltRegion').value : 'Metropolitana de Santiago';
      const comp = document.getElementById('fltComponent') ? document.getElementById('fltComponent').value : 'ALL_RMS';
      const fmt = document.getElementById('fltFormat').value;
      const sinap = document.getElementById('fltSinap').value;
      const com = document.getElementById('fltComuna').value;
      const ph = document.getElementById('fltPhoto').value;
      const q = (document.getElementById('fltQuery').value || '').trim().toLowerCase();
      const ymin = parseInt(document.getElementById('fltYearMin').value, 10);
      const hostFlt = document.getElementById('fltAudioHost') ? document.getElementById('fltAudioHost').value : 'ALL';

      let baseList;
      if (comp === 'GEOPHONY_CL' && D.geophony && D.geophony.events) {
        baseList = D.geophony.events.filter(e => matchRegionScope(e, regScope, true));
      } else {
        baseList = getAllNationalEvents().filter(e => matchRegionScope(e, regScope, false));
      }

      filteredEvents = baseList.filter(e => {
        if (comp === 'BIO_RMS' && e.is_sc) return false;
        if (comp === 'ENDEMIC_RMS' && e.sp_org !== 'Endémica') return false;
        if (comp === 'INTRODUCED_RMS' && !String(e.sp_org || '').includes('Introducida')) return false;
        if (fmt !== 'ALL' && e.ext !== fmt) return false;
        if (hostFlt === 'DIRECT' && !e.direct) return false;
        if (hostFlt === 'XC_EXT' && e.direct) return false;
        if (sinap === 'ONLY_SINAP' && !e.sinap) return false;
        if (sinap === 'OUT_SINAP' && e.sinap) return false;
        if (com !== 'ALL' && e.com !== com) return false;
        if (ph === 'ONLY_PHOTO' && !e.img) return false;
        if (ph === 'HAS_ANY_IMG' && !e.img && !e.ref_img) return false;
        if (e.yr && e.yr < ymin) return false;
        if (q) {
          const hay = `${e.sp} ${e.sp_es || ''} ${e.sp_org || ''} ${e.geo_sub || ''} ${e.sbap || ''} ${e.col || ''} ${e.gbif || ''} ${e.sinap || ''} ${e.reg || ''} ${e.mz || ''} ${e.com || ''} ${e.loc || ''} ${e.cerro || ''}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
      // Priorizar registros con streaming directo rápido (iNaturalist) sobre fuentes externas con desafío web (Xeno-canto)
      filteredEvents.sort((a, b) => (b.direct ? 1 : 0) - (a.direct ? 1 : 0));

      document.getElementById('filteredCount').textContent = filteredEvents.length.toLocaleString('es-CL');

      if (clusterGroup) {
        clusterGroup.clearLayers();
        markerById = {};
        const isTouchOrNarrow = window.innerWidth <= 768 || ('ontouchstart' in window);
        const markers = filteredEvents.map((ev, idx) => {
          const m = L.circleMarker([ev.lat, ev.lon], {
            radius: isTouchOrNarrow ? 8 : 7,
            color: '#ffffff',
            weight: 1.8,
            fillColor: extColor(ev.ext, ev),
            fillOpacity: 0.92,
          });
          m.on('click', () => handleMarkerTap(idx, true));
          const lbl = ev.sp_es ? `${ev.sp_es} (${ev.sp})` : ev.sp;
          m.bindTooltip(`${lbl} [${(ev.ext || '').toUpperCase()}]`);
          markerById[ev.id] = m;
          return m;
        });
        clusterGroup.addLayers(markers);
        if (comp === 'GEOPHONY_CL' && filteredEvents.length > 1 && map) {
          map.fitBounds(L.latLngBounds(filteredEvents.map(x => [x.lat, x.lon])), { padding: [24, 24], maxZoom: 10 });
        }
      }

      renderAudioList();

      if (filteredEvents.length > 0 && (selectedEventIdx < 0 || selectedEventIdx >= filteredEvents.length)) {
        const firstDirectSpec = filteredEvents.findIndex(e => e.direct && e.spec_exact);
        const firstDirectRich = filteredEvents.findIndex(e => e.direct && e.img);
        const firstDirect = filteredEvents.findIndex(e => e.direct);
        const firstSpec = filteredEvents.findIndex(e => e.spec_exact);
        const pick = firstDirectSpec >= 0 ? firstDirectSpec : (firstDirectRich >= 0 ? firstDirectRich : (firstDirect >= 0 ? firstDirect : (firstSpec >= 0 ? firstSpec : 0)));
        selectEvent(pick, false, false);
      }
    }

    function fmtDur(sec) {
      if (!isFinite(sec) || sec <= 0) return '';
      const m = Math.floor(sec / 60);
      const s = Math.round(sec % 60);
      return `${m}:${String(s).padStart(2, '0')}`;
    }

    function decodeSpecBytes(b64) {
      const bin = atob(b64);
      const out = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
      return out;
    }

    function nicheRgbAtFreq(khz, valNorm) {
      if (valNorm < 0.08) return [2, 6, 23];
      const v = Math.pow(valNorm, 0.9);
      let base;
      if (khz < 1.2) base = [148, 163, 184];       // Geofonía (<1.2 kHz)
      else if (khz < 2.5) base = [56, 189, 248];   // Anfibios / aves graves (1.2-2.5)
      else if (khz < 7.5) base = [52, 211, 153];   // Aves paseriformes (2.5-7.5)
      else base = [192, 132, 252];                 // Ortópteros / lluvia fina (7.5-12)
      const boost = Math.min(1, 0.22 + v * 0.95);
      return [
        Math.round(base[0] * boost + 255 * Math.max(0, v - 0.85) * 0.6),
        Math.round(base[1] * boost + 255 * Math.max(0, v - 0.85) * 0.6),
        Math.round(base[2] * boost + 255 * Math.max(0, v - 0.85) * 0.6),
      ];
    }

    function dbRgb(valNorm) {
      const v = Math.max(0, Math.min(1, valNorm));
      if (v < 0.06) return [2, 6, 23];
      if (v < 0.45) {
        const t = v / 0.45;
        return [Math.round(15 + 15 * t), Math.round(35 + 110 * t), Math.round(70 + 75 * t)];
      }
      if (v < 0.8) {
        const t = (v - 0.45) / 0.35;
        return [Math.round(30 + 215 * t), Math.round(145 + 50 * t), Math.round(145 - 95 * t)];
      }
      const t = (v - 0.8) / 0.2;
      return [250, Math.round(195 + 55 * t), Math.round(50 + 170 * t)];
    }

    function buildSpecBitmap() {
      if (!currentSpecProfile || !currentSpecBytes) {
        specOffscreen = null;
        return;
      }
      const sw = currentSpecProfile.w;
      const sh = currentSpecProfile.h;
      const off = document.createElement('canvas');
      off.width = sw;
      off.height = sh;
      const octx = off.getContext('2d');
      const imgData = octx.createImageData(sw, sh);
      const buf = imgData.data;
      for (let r = 0; r < sh; r++) {
        const khz = 12.0 * (1 - (r + 0.5) / sh);
        for (let c = 0; c < sw; c++) {
          const val = currentSpecBytes[r * sw + c] / 255.0;
          const rgb = specMode === 'bandas' ? nicheRgbAtFreq(khz, val) : dbRgb(val);
          const p = (r * sw + c) * 4;
          buf[p] = rgb[0];
          buf[p + 1] = rgb[1];
          buf[p + 2] = rgb[2];
          buf[p + 3] = 255;
        }
      }
      octx.putImageData(imgData, 0, 0);
      specOffscreen = off;
    }

    function setSpecMode(mode) {
      specMode = mode;
      document.querySelectorAll('.spec-mode-btn').forEach(b => b.classList.toggle('active', b.dataset.specmode === mode));
      buildSpecBitmap();
      syncSpecPlayhead();
    }

    function getInstantSpecInfoAtProgress(prog) {
      if (!currentSpecProfile || !currentSpecBytes) return null;
      const sw = currentSpecProfile.w;
      const sh = currentSpecProfile.h;
      const col = Math.min(sw - 1, Math.max(0, Math.floor(prog * sw)));
      let bestRow = sh - 1;
      let bestVal = -1;
      for (let r = 0; r < sh; r++) {
        const val = currentSpecBytes[r * sw + col];
        if (val > bestVal) {
          bestVal = val;
          bestRow = r;
        }
      }
      const khz = 12.0 * (1 - (bestRow + 0.5) / sh);
      let band = 'Geofonía / base (<1,2 kHz)';
      if (khz >= 7.5) band = 'Ortópteros / lluvia fina (>7,5 kHz)';
      else if (khz >= 2.5) band = 'Aves paseriformes (2,5–7,5 kHz)';
      else if (khz >= 1.2) band = 'Anfibios / aves graves (1,2–2,5 kHz)';
      return { khz, band };
    }

    function renderSpecCanvas(playProgress, timeLabel = null, clamped = false, isRef = false) {
      const canvas = document.getElementById('specCanvas');
      if (!canvas) return;
      const rect = canvas.getBoundingClientRect();
      const cssW = rect.width > 30 ? rect.width : 720;
      const cssH = rect.height > 30 ? rect.height : (window.innerWidth <= 640 ? 188 : 168);
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const targetW = Math.round(cssW * dpr);
      const targetH = Math.round(cssH * dpr);
      if (canvas.width !== targetW || canvas.height !== targetH) {
        canvas.width = targetW;
        canvas.height = targetH;
      }
      const ctx = canvas.getContext('2d');
      const W = canvas.width;
      const H = canvas.height;
      ctx.fillStyle = '#020617';
      ctx.fillRect(0, 0, W, H);

      if (!currentSpecProfile || !currentSpecBytes || !specOffscreen) {
        ctx.fillStyle = '#94a3b8';
        ctx.font = `${Math.round(12 * dpr)}px Roboto, sans-serif`;
        ctx.textAlign = 'center';
        ctx.fillText('Seleccione un registro o especie con espectrograma', W / 2, H / 2);
        return;
      }

      ctx.save();
      ctx.imageSmoothingEnabled = true;
      ctx.drawImage(specOffscreen, 0, 0, W, H);
      ctx.restore();

      // Guías sutiles del nicho acustico (7.5 kHz, 2.5 kHz, 1.2 kHz) — etiquetas nítidas en eje HTML externo
      ctx.save();
      ctx.setLineDash([4 * dpr, 4 * dpr]);
      ctx.lineWidth = Math.max(1, dpr * 0.8);
      ctx.strokeStyle = 'rgba(248, 250, 252, 0.34)';
      [7.5, 2.5, 1.2].forEach(f => {
        const y = Math.round(H * (1 - f / 12.0)) + 0.5;
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(W, y);
        ctx.stroke();
      });
      ctx.restore();

      if (playProgress !== null && isFinite(playProgress) && playProgress >= 0 && playProgress <= 1) {
        const px = Math.min(W - Math.max(2, dpr), Math.max(Math.max(1, dpr), Math.round(playProgress * W)));
        const lineColor = isRef ? '#38bdf8' : (clamped ? 'rgba(254, 240, 138, 0.72)' : '#fef08a');
        ctx.save();
        if (isRef) ctx.setLineDash([6 * dpr, 3 * dpr]);
        ctx.strokeStyle = lineColor;
        ctx.lineWidth = Math.max(2, 2.2 * dpr);
        ctx.beginPath();
        ctx.moveTo(px, 0);
        ctx.lineTo(px, H);
        ctx.stroke();
        ctx.restore();
        if (timeLabel) {
          ctx.font = `700 ${Math.round(10 * dpr)}px "JetBrains Mono", monospace`;
          const tw = ctx.measureText(timeLabel).width + 10 * dpr;
          const bx = Math.min(W - tw - 2 * dpr, Math.max(2 * dpr, px - tw / 2));
          ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
          ctx.fillRect(bx, 3 * dpr, tw, 15 * dpr);
          ctx.fillStyle = lineColor;
          ctx.textAlign = 'left';
          ctx.textBaseline = 'middle';
          ctx.fillText(timeLabel, bx + 5 * dpr, 10.5 * dpr);
        }
      }
    }

    function syncSpecPlayhead() {
      const player = document.getElementById('audioPlayer');
      const hoverEl = document.getElementById('specHoverText');
      if (!currentSpecProfile || !player) {
        renderSpecCanvas(null);
        return;
      }
      const winDur = Math.max(0.1, Number(currentSpecProfile.dur) || 20);
      const ct = Number(player.currentTime) || 0;
      const hasStarted = ct > 0.02 || (!player.paused && !player.ended);

      if (!currentSpecIsExact) {
        if (!hasStarted) {
          renderSpecCanvas(null);
          return;
        }
        const audioDur = (isFinite(player.duration) && player.duration > 0) ? player.duration : winDur;
        const prog = Math.max(0, Math.min(1, ct / Math.max(0.1, audioDur)));
        const lbl = `${ct.toFixed(1).replace('.', ',')} s (ref.)`;
        renderSpecCanvas(prog, lbl, false, true);
        if (hoverEl) {
          const totalTxt = isFinite(player.duration) && player.duration > 0 ? ` / ${fmtDur(player.duration)}` : '';
          hoverEl.textContent = `▶ Audio: ${fmtDur(ct) || '0:00'}${totalTxt} · Avance temporal sobre perfil referencial (use «⌖ Audio exacto» para oír el audio medido).`;
        }
        return;
      }

      if (!hasStarted) {
        renderSpecCanvas(null);
        return;
      }

      if (ct <= winDur + 0.05) {
        const prog = Math.max(0, Math.min(1, ct / winDur));
        const info = getInstantSpecInfoAtProgress(prog);
        renderSpecCanvas(prog, `${ct.toFixed(1).replace('.', ',')} s`, false);
        if (hoverEl && info) {
          hoverEl.textContent = `▶ t = ${ct.toFixed(1).replace('.', ',')} / ${winDur.toFixed(1).replace('.', ',')} s · Pico instante: ${info.khz.toFixed(2).replace('.', ',')} kHz (${info.band})`;
        }
      } else {
        renderSpecCanvas(1.0, `>${winDur.toFixed(0)} s`, true);
        if (hoverEl) {
          hoverEl.textContent = `▶ t = ${ct.toFixed(1).replace('.', ',')} s (audio continúa fuera de ventana STFT 0–${winDur.toFixed(1).replace('.', ',')} s · clic en gráfica vuelve a 0–${winDur.toFixed(1).replace('.', ',')} s)`;
        }
      }
    }

    function updateSpectrogramForEvent(ev) {
      const prov = document.getElementById('specProvenanceBadge');
      const lbl = document.getElementById('specActiveRecordLbl');
      const met = document.getElementById('specMetricsText');
      const bars = document.getElementById('specBandsContainer');
      const tAxis = document.getElementById('specTimeAxis');
      const jumpBtn = document.getElementById('btnJumpExactSpec');
      const hoverEl = document.getElementById('specHoverText');
      if (lbl) {
        lbl.textContent = (ev.sp_es && ev.cls !== 'Geofonía') ? `${ev.sp_es} (${ev.sp})` : ev.sp;
      }
      const { spec, provText, isExact, exactId } = resolveSpecForEvent(ev);
      currentSpecIsExact = Boolean(isExact);
      currentSpecExactId = exactId || null;
      if (jumpBtn) {
        jumpBtn.style.display = (!isExact && exactId) ? 'inline-flex' : 'none';
      }

      if (!spec) {
        currentSpecProfile = null;
        currentSpecBytes = null;
        specOffscreen = null;
        prov.textContent = 'Sin espectrograma disponible';
        met.textContent = 'Pico: — Hz · Centroide: — Hz';
        if (tAxis) tAxis.innerHTML = '<span>0 s</span><span>—</span><span>—</span>';
        bars.innerHTML = '';
        renderSpecCanvas(null);
        renderTerritorialInsight(ev, null);
        return;
      }

      currentSpecProfile = spec;
      currentSpecBytes = decodeSpecBytes(spec.data_b64);
      buildSpecBitmap();
      prov.textContent = provText;
      met.textContent = `Pico: ${spec.peak_hz.toLocaleString('es-CL')} Hz · Centroide: ${spec.centroid_hz.toLocaleString('es-CL')} Hz`;
      if (tAxis) {
        const mid = (spec.dur / 2).toFixed(1).replace('.', ',');
        const end = Number(spec.dur).toFixed(1).replace('.', ',');
        tAxis.innerHTML = isExact
          ? `<span>0 s</span><span>${mid} s</span><span>${end} s (medición exacta)</span>`
          : `<span>0 s</span><span>${mid} s</span><span>${end} s (referencia)</span>`;
      }
      if (hoverEl) {
        hoverEl.textContent = isExact
          ? 'Sincronizado con este audio · Toque la gráfica o pulse ▶ para explorar cada segundo.'
          : 'Perfil espectral de referencia · Pulse ▶ para escuchar o «⌖ Audio exacto» para ir al audio analizado.';
      }

      bars.innerHTML = buildSpecBandsHtml(spec);
      renderSpecCanvas(null);
      renderTerritorialInsight(ev, spec);
    }

    function stopSpecPlayhead() {
      if (specRafId) {
        cancelAnimationFrame(specRafId);
        specRafId = null;
      }
    }

    function startSpecPlayhead() {
      stopSpecPlayhead();
      const player = document.getElementById('audioPlayer');
      const tick = () => {
        if (!player || player.paused || player.ended) {
          stopSpecPlayhead();
          syncSpecPlayhead();
          return;
        }
        syncSpecPlayhead();
        specRafId = requestAnimationFrame(tick);
      };
      specRafId = requestAnimationFrame(tick);
    }

    function selectEvent(idx, panTo, autoplay = true) {
      if (idx < 0 || idx >= filteredEvents.length) return;
      selectedEventIdx = idx;
      const ev = filteredEvents[idx];

      const hasCommon = Boolean(ev.sp_es && ev.cls !== 'Geofonía');
      document.getElementById('selTitle').textContent = hasCommon ? ev.sp_es : ev.sp;
      document.getElementById('selOriginBadge').innerHTML = originPillHtml(ev.sp_org, ev.sp_iucn);
      document.getElementById('selSciSubtitle').textContent = hasCommon ? ev.sp : (ev.sp_es ? `Contexto: ${ev.sp_es}` : '');
      document.getElementById('selCodes').textContent =
        `${(ev.ext || '?').toUpperCase()} · SBAP IDEspecie ${ev.sbap || '—'} · COL ${ev.col || '—'} · GBIF ${ev.gbif || '—'}`;
      const terrParts = [ev.com, ev.reg_adj ? `Borde cercano a ${ev.reg_adj}` : ev.reg].filter(Boolean);
      document.getElementById('selMeta').innerHTML = `
        <b>Fecha:</b> ${ev.dt || 'N/D'} · <b>Fuente:</b> ${ev.src}${ev.mz ? ' · <b>Macrozona:</b> ' + escapeHtml(ev.mz) : ''}<br/>
        <b>Lugar:</b> ${escapeHtml(ev.loc || ev.com || ev.reg || 'Chile')}${ev.cerro ? ' · <b>Cerro Isla:</b> ' + escapeHtml(ev.cerro) : ''}<br/>
        <b>Territorio:</b> ${escapeHtml(terrParts.join(' · ') || 'Chile')}${ev.sinap ? ' · <b>SINAP:</b> ' + escapeHtml(ev.sinap) : ''}<br/>
        <b>Ecosistema:</b> ${escapeHtml(ev.eco || 'Matriz urbana / sin piso remanente')}${ev.qa ? `<br/><span style="color:#b91c1c; font-weight:700;">Control QA: ${escapeHtml(ev.qa)}</span>` : ''}
      `;

      const isXeno = Boolean(ev.url && !ev.direct && String(ev.url).includes('xeno-canto.org'));
      const isMixedHttp = Boolean(ev.url && String(ev.url).startsWith('http://') && window.location.protocol === 'https:');
      const link = document.getElementById('selSourceLink');
      if (ev.page) {
        link.href = ev.page;
        link.textContent = isXeno ? 'Abrir en Xeno-canto ↗' : 'Ficha origen ↗';
        link.style.display = 'inline-flex';
      } else {
        link.removeAttribute('href');
        link.style.display = 'none';
      }

      const directLink = document.getElementById('audioDirectLink');
      if (ev.url) {
        directLink.href = ev.url;
        directLink.textContent = 'Audio original ↗';
        directLink.style.display = 'inline-flex';
      } else {
        directLink.removeAttribute('href');
        directLink.style.display = 'none';
      }

      const player = document.getElementById('audioPlayer');
      const status = document.getElementById('audioStatus');
      stopSpecPlayhead();
      player.dataset.isXeno = isXeno ? '1' : '0';
      player.dataset.isMixedHttp = isMixedHttp ? '1' : '0';
      player.preload = 'auto';
      if (ev.url) {
        player.pause();
        player.innerHTML = '';
        player.src = ev.url;
        player.load();
        status.textContent = isMixedHttp
          ? 'Archivo histórico en servidor HTTP externo (Borror Lab); si HTTPS lo bloquea, ábralo con «Audio original ↗».'
          : (isXeno
            ? 'Conectando archivo externo (Xeno-canto)...'
            : (autoplay ? 'Conectando flujo directo de audio...' : 'Precargando audio directo...'));
        if (autoplay) {
          const playPromise = player.play();
          if (playPromise && typeof playPromise.catch === 'function') {
            playPromise.catch(() => {
              if (player.dataset.isMixedHttp === '1') {
                status.textContent = 'Servidor histórico HTTP externo (Borror Lab): ábralo en pestaña directa con «Audio original ↗».';
              } else if (player.dataset.isXeno === '1') {
                status.textContent = 'Xeno-canto exige verificación anti-bot en audio incrustado; ábralo con «Abrir en Xeno-canto ↗» o filtre por «Reproducción directa rápida».';
              } else {
                status.textContent = 'Audio listo; pulse ▶ en el reproductor para iniciar.';
              }
            });
          }
        }
      } else {
        player.pause();
        player.innerHTML = '';
        player.removeAttribute('src');
        player.load();
        status.textContent = 'Este registro no posee URL directa de audio.';
      }

      updateSpectrogramForEvent(ev);

      const obsWrap = document.getElementById('obsPhotoWrap');
      if (ev.img) {
        obsWrap.innerHTML = `
          <img class="place-thumb" src="${ev.img}" alt="Fotografía de terreno de ${escapeHtml(ev.sp)}" loading="lazy" onerror="this.style.display='none'" />
          <div style="margin-top:0.45rem; font-size:0.75rem; color:#475569;">
            <strong>Fotografía de terreno (observación original):</strong> <em>${escapeHtml(ev.sp)}</em><br/>
            ${ev.img_attr ? `<span>Crédito: ${escapeHtml(ev.img_attr)}</span><br/>` : ''}
            ${ev.desc ? `<span>Nota: ${escapeHtml(ev.desc)}</span>` : ''}
          </div>
        `;
      } else if (ev.ref_img) {
        obsWrap.innerHTML = `
          <img class="place-thumb" src="${ev.ref_img}" alt="Fotografía referencial de ${escapeHtml(ev.sp)}" loading="lazy" onerror="this.style.display='none'" />
          <div style="margin-top:0.45rem; font-size:0.75rem; color:#475569;">
            <strong>Fotografía referencial de la especie (iNaturalist):</strong> <em>${escapeHtml(ev.sp)}</em><br/>
            <span style="color:#64748b;">Aviso metodológico: el audio (${escapeHtml(ev.src)}) no trajo fotografía de campo adjunta; esta imagen ilustra el taxón observado.</span>
            ${ev.ref_attr ? `<br/><span>Crédito ref.: ${escapeHtml(ev.ref_attr)}</span>` : ''}
            ${ev.desc ? `<br/><span>Nota de terreno: ${escapeHtml(ev.desc)}</span>` : ''}
          </div>
        `;
      } else {
        obsWrap.innerHTML = `
          <div style="padding:0.75rem; background:#ffffff; border:1px solid #e2e8f0; border-radius:0.45rem;">
            Registro solo-audio (${escapeHtml(ev.src)}${ev.rec ? ' · ' + escapeHtml(ev.rec) : ''}) sin fotografía asociada.${ev.desc ? '<br/><span>Nota: ' + escapeHtml(ev.desc) + '</span>' : ''}
          </div>
        `;
      }

      const placeWrap = document.getElementById('placeRefWrap');
      const pInfo = ev.pref && D.places ? D.places[ev.pref] : null;
      if (pInfo && pInfo.thumb) {
        placeWrap.innerHTML = `
          <img class="place-thumb" src="${pInfo.thumb}" alt="Vista de referencia de ${ev.pref}" loading="lazy" />
          <div style="margin-top:0.45rem; font-size:0.76rem; color:#334155;">
            <strong>${pInfo.title || ev.pref}</strong><br/>
            <span>${(pInfo.extract || '').slice(0, 210)}${(pInfo.extract || '').length > 210 ? '…' : ''}</span>
            ${pInfo.wiki_url ? `<br/><a href="${pInfo.wiki_url}" target="_blank" rel="noopener noreferrer">Referencia Wikimedia / Wikipedia ↗</a>` : ''}
          </div>
        `;
      } else {
        placeWrap.innerHTML = `
          <div style="padding:0.75rem; background:#ffffff; border:1px solid #e2e8f0; border-radius:0.45rem;">
            <strong>Localidad:</strong> ${escapeHtml(ev.loc || ev.com || ev.reg || 'Chile')}<br/>
            <strong>Piso vegetacional:</strong> ${escapeHtml(ev.eco || 'Matriz urbana / periurbana')}<br/>
            <span style="font-size:0.76rem; color:#64748b;">Coordenadas: ${ev.lat}, ${ev.lon}.</span>
          </div>
        `;
      }

      initMiniMap(ev.lat, ev.lon);
      document.getElementById('satActions').innerHTML = `
        <a class="link-quiet" href="https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=${ev.lat},${ev.lon}" target="_blank" rel="noopener noreferrer">Street View en el punto ↗</a>
        <a class="link-quiet" href="https://www.google.com/maps/search/?api=1&query=${ev.lat},${ev.lon}" target="_blank" rel="noopener noreferrer">Google Maps Satélite ↗</a>
      `;

      if (panTo && map) {
        map.setView([ev.lat, ev.lon], Math.max(map.getZoom(), 13));
        const m = markerById[ev.id];
        if (m) m.openTooltip();
      }

      document.querySelectorAll('.audio-list-item').forEach((el, i) => {
        el.classList.toggle('selected', i === idx);
      });

      const fsTitle = document.getElementById('fsMiniTitle');
      const fsSub = document.getElementById('fsMiniSub');
      if (fsTitle) fsTitle.textContent = hasCommon ? `${ev.sp_es} (${ev.sp})` : ev.sp;
      if (fsSub) fsSub.textContent = `${(ev.ext || '').toUpperCase()} · ${ev.com || 'Chile'}`;
      refreshColocatedBar(idx);
    }

    function setMapBasemap(key) {
      if (!map || !mapBasemaps || !mapBasemaps[key]) return;
      Object.keys(mapBasemaps).forEach(k => {
        if (k !== key && map.hasLayer(mapBasemaps[k])) map.removeLayer(mapBasemaps[k]);
      });
      if (!map.hasLayer(mapBasemaps[key])) map.addLayer(mapBasemaps[key]);
    }

    function toggleMapOverlay(key, visible) {
      if (!map || !mapOverlays || !mapOverlays[key]) return;
      if (visible && !map.hasLayer(mapOverlays[key])) map.addLayer(mapOverlays[key]);
      if (!visible && map.hasLayer(mapOverlays[key])) map.removeLayer(mapOverlays[key]);
    }

    function toggleMapLegend() {
      const box = document.getElementById('mapLegendBox');
      const btn = document.getElementById('btnToggleLegend');
      if (!box) return;
      const collapsed = box.classList.toggle('collapsed');
      if (btn) btn.textContent = collapsed ? 'Mostrar simbología' : 'Ocultar simbología';
    }

    function toggleMapFullscreen() {
      const shell = document.getElementById('mapStageShell');
      const btn = document.getElementById('btnMapFullscreen');
      if (!shell) return;
      if (!isMapFullscreen && isSpecFullscreen) toggleSpecFullscreen();
      isMapFullscreen = !isMapFullscreen;
      shell.classList.toggle('map-fullscreen', isMapFullscreen);
      document.body.style.overflow = isMapFullscreen ? 'hidden' : '';
      if (btn) btn.textContent = isMapFullscreen ? '✕ Salir pantalla completa' : '⛶ Ampliar mapa';
      setTimeout(() => { if (map) map.invalidateSize(); }, 90);
    }

    function findColocatedIndices(lat, lon) {
      const tol = 0.00045;
      const hits = [];
      for (let i = 0; i < filteredEvents.length; i++) {
        const e = filteredEvents[i];
        if (Math.abs(e.lat - lat) <= tol && Math.abs(e.lon - lon) <= tol) hits.push(i);
      }
      return hits;
    }

    function refreshColocatedBar(activeIdx) {
      const bar = document.getElementById('colocatedBar');
      const lbl = document.getElementById('colocatedCountLabel');
      const sel = document.getElementById('colocatedSelect');
      if (!bar || !sel || activeIdx < 0 || activeIdx >= filteredEvents.length) return;
      const ev = filteredEvents[activeIdx];
      colocatedIndices = findColocatedIndices(ev.lat, ev.lon);
      if (colocatedIndices.length <= 1) {
        bar.classList.remove('active');
        sel.innerHTML = '';
        return;
      }
      const pos = colocatedIndices.indexOf(activeIdx);
      lbl.textContent = `En este punto hay ${colocatedIndices.length} grabaciones (${pos + 1}/${colocatedIndices.length}):`;
      sel.innerHTML = colocatedIndices.map((gi, k) => {
        const item = filteredEvents[gi];
        const nm = item.sp_es && item.cls !== 'Geofonía' ? `${item.sp_es} (${item.sp})` : item.sp;
        return `<option value="${gi}" ${gi === activeIdx ? 'selected' : ''}>${k + 1}. ${escapeHtml(nm)} [${(item.ext || '').toUpperCase()}${item.direct ? '' : ' · ↗'} · ${item.yr || '?'}]</option>`;
      }).join('');
      bar.classList.add('active');
    }

    function cycleColocated(delta) {
      if (colocatedIndices.length <= 1) return;
      const curPos = colocatedIndices.indexOf(selectedEventIdx);
      const nextPos = (curPos + delta + colocatedIndices.length) % colocatedIndices.length;
      selectEvent(colocatedIndices[nextPos], false, true);
      const curEv = filteredEvents[colocatedIndices[nextPos]];
      if (map && map._popup && curEv) openColocatedPopup(curEv.lat, curEv.lon, colocatedIndices[nextPos]);
    }

    function openColocatedPopup(lat, lon, activeIdx) {
      if (!map || typeof L === 'undefined') return;
      const hits = findColocatedIndices(lat, lon);
      if (!hits.length) return;
      const ev0 = filteredEvents[activeIdx >= 0 ? activeIdx : hits[0]];
      const rowsHtml = hits.slice(0, 40).map((gi, k) => {
        const item = filteredEvents[gi];
        const nm = item.sp_es && item.cls !== 'Geofonía' ? `${item.sp_es} (<em>${escapeHtml(item.sp)}</em>)` : escapeHtml(item.sp);
        return `<div class="map-popup-row ${gi === activeIdx ? 'is-active' : ''}">
          <div style="min-width:0; font-size:0.74rem; line-height:1.25;">
            <div><strong>${k + 1}. ${nm}</strong></div>
            <div style="color:#475569; font-size:0.69rem;">${(item.ext || '').toUpperCase()}${item.direct ? '' : ' · ↗'} · ${item.dt || item.yr || ''}</div>
          </div>
          <button class="map-popup-btn" type="button" onclick="selectEvent(${gi}, false, true); openColocatedPopup(${lat}, ${lon}, ${gi});">▶ Oír</button>
        </div>`;
      }).join('');
      const header = hits.length > 1
        ? `${hits.length} grabaciones en este punto · ${escapeHtml(ev0.loc || ev0.com || 'Chile')}`
        : `${escapeHtml(ev0.sp_es || ev0.sp)}`;
      const html = `<div class="map-popup-multi"><div class="map-popup-head">${header}</div><div class="map-popup-list">${rowsHtml}</div></div>`;
      L.popup({ maxWidth: 300, autoPan: true }).setLatLng([lat, lon]).setContent(html).openOn(map);
    }

    function handleMarkerTap(idx, autoplay) {
      selectEvent(idx, false, autoplay);
      const ev = filteredEvents[idx];
      if (ev) {
        const hits = findColocatedIndices(ev.lat, ev.lon);
        if (hits.length > 1 || window.innerWidth <= 900) {
          openColocatedPopup(ev.lat, ev.lon, idx);
        }
      }
    }

    function focusCitizenMapScope(scope) {
      const views = {
        'Zona Central / RMS': [-33.4489, -70.6693, 9],
        'Todo Chile (Vista país)': [-36.5, -71.5, 4],
        'Norte Grande': [-20.5, -69.5, 6],
        'Norte Chico': [-29.0, -70.8, 6],
        'Zona Sur': [-40.0, -72.8, 6],
        'Zona Austral': [-49.5, -72.0, 5],
        'Rapa Nui / Isla de Pascua': [-27.1127, -109.3497, 11],
        'Archipiélago Juan Fernández': [-33.6414, -78.8414, 11],
        'Territorio Antártico Chileno': [-64.8, -62.8, 5],
      };
      const v = views[scope];
      if (!v) return;
      citLat = v[0];
      citLon = v[1];
      initCitizenPilotOnce();
      if (citMarker && citMap) {
        citMarker.setLatLng([citLat, citLon]);
        citMap.setView([citLat, citLon], v[2]);
      }
      const lbl = document.getElementById('citCoordLabel');
      if (lbl) lbl.textContent = `${scope}: ${citLat}, ${citLon}`;
    }

    function initCitizenPilotOnce() {
      if (citMap) return;
      if (typeof L === 'undefined') {
        const cm = document.getElementById('citizenMap');
        if (cm) cm.innerHTML = '<div style="padding:1rem; font-size:0.8rem; color:#334155;">Mapa selector sin conexión; use «Usar mi ubicación GPS» o ingrese localidad manualmente.</div>';
        return;
      }
      citMap = L.map('citizenMap', { zoomControl: true }).setView([citLat, citLon], 10);
      L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri',
        maxZoom: 18,
      }).addTo(citMap);
      citMarker = L.circleMarker([citLat, citLon], {
        radius: 8, color: '#ffffff', weight: 2, fillColor: '#003865', fillOpacity: 0.95,
      }).addTo(citMap);
      citMap.on('click', (e) => {
        citLat = Number(e.latlng.lat.toFixed(5));
        citLon = Number(e.latlng.lng.toFixed(5));
        citMarker.setLatLng([citLat, citLon]);
        document.getElementById('citCoordLabel').textContent = `Coordenadas: ${citLat}, ${citLon}`;
      });
      setTimeout(() => { if (citMap) citMap.invalidateSize(); }, 80);
    }

    function useBrowserGeolocation() {
      if (!navigator.geolocation) {
        showToast('Geolocalización no disponible en este navegador');
        return;
      }
      navigator.geolocation.getCurrentPosition((pos) => {
        citLat = Number(pos.coords.latitude.toFixed(5));
        citLon = Number(pos.coords.longitude.toFixed(5));
        initCitizenPilotOnce();
        if (citMarker && citMap) {
          citMarker.setLatLng([citLat, citLon]);
          citMap.setView([citLat, citLon], 14);
        }
        document.getElementById('citCoordLabel').textContent = `GPS: ${citLat}, ${citLon} (±${Math.round(pos.coords.accuracy)} m)`;
      }, () => showToast('No se pudo obtener ubicación GPS; marque el punto en el mapa.'));
    }

    function previewCitizenAudio(input) {
      const file = input.files && input.files[0];
      const player = document.getElementById('citAudioPlayer');
      const canvas = document.getElementById('liveSpecCanvas');
      const status = document.getElementById('citLiveStatus');
      if (!file) return;
      const objUrl = URL.createObjectURL(file);
      player.src = objUrl;
      player.style.display = 'block';
      canvas.style.display = 'block';
      status.textContent = `Archivo local cargado: ${file.name}. Reproduzca para ver su espectro FFT en vivo.`;
      if (!citAudioCtx && (window.AudioContext || window.webkitAudioContext)) {
        try {
          const AC = window.AudioContext || window.webkitAudioContext;
          citAudioCtx = new AC();
          const src = citAudioCtx.createMediaElementSource(player);
          citAnalyser = citAudioCtx.createAnalyser();
          citAnalyser.fftSize = 1024;
          src.connect(citAnalyser);
          citAnalyser.connect(citAudioCtx.destination);
          const drawLive = () => {
            citLiveRafId = requestAnimationFrame(drawLive);
            if (player.paused) return;
            const bins = citAnalyser.frequencyBinCount;
            const arr = new Uint8Array(bins);
            citAnalyser.getByteFrequencyData(arr);
            const ctx = canvas.getContext('2d');
            const img = ctx.getImageData(2, 0, canvas.width - 2, canvas.height);
            ctx.putImageData(img, 0, 0);
            const nyq = citAudioCtx.sampleRate / 2;
            for (let y = 0; y < canvas.height; y++) {
              const hz = 12000 * (1 - y / canvas.height);
              const idx = Math.min(bins - 1, Math.floor((hz / nyq) * bins));
              const val = arr[idx] / 255.0;
              const rgb = nicheRgbAtFreq(hz / 1000, val);
              ctx.fillStyle = `rgb(${rgb[0]},${rgb[1]},${rgb[2]})`;
              ctx.fillRect(canvas.width - 2, y, 2, 1);
            }
          };
          player.addEventListener('play', () => {
            if (citAudioCtx && citAudioCtx.state === 'suspended') citAudioCtx.resume();
          });
          drawLive();
        } catch (_err) {
          status.textContent = `Archivo local cargado: ${file.name}. Audio listo (espectro FFT no disponible en este navegador).`;
        }
      }
    }

    function buildCitizenFeature() {
      const scopeEl = document.getElementById('citScopeSelect');
      return {
        type: 'Feature',
        geometry: { type: 'Point', coordinates: [citLon, citLat] },
        properties: {
          macrozona_territorio: scopeEl ? scopeEl.value : 'Chile',
          phenomenon_type: document.getElementById('citType').value,
          locality: (document.getElementById('citPlace').value || '').trim() || 'Sin especificar',
          notes: (document.getElementById('citNotes').value || '').trim(),
          captured_at_iso: new Date().toISOString(),
          crs: 'EPSG:4326',
        },
      };
    }

    function downloadCitizenGeoJSON() {
      const feat = { type: 'FeatureCollection', features: [buildCitizenFeature()] };
      const blob = new Blob([JSON.stringify(feat, null, 2)], { type: 'application/geo+json;charset=utf-8' });
      const u = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = u;
      a.download = `aporte_biofonia_${citLat}_${citLon}.geojson`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(u), 1500);
      showToast('Ficha GeoJSON descargada');
    }

    function openCitizenGithubIssue() {
      const feat = buildCitizenFeature();
      const title = encodeURIComponent(`[Aporte Georreferenciado] ${feat.properties.macrozona_territorio} · ${feat.properties.phenomenon_type} · ${feat.properties.locality}`);
      const body = encodeURIComponent(
        `### Registro piloto para validación del Observatorio\n\n` +
        `- **Ámbito / Macrozona:** ${feat.properties.macrozona_territorio}\n` +
        `- **Latitud / Longitud (WGS84):** \`${citLat}, ${citLon}\`\n` +
        `- **Tipo:** ${feat.properties.phenomenon_type}\n` +
        `- **Localidad / Ambiente:** ${feat.properties.locality}\n` +
        `- **Observación:** ${feat.properties.notes || 'N/D'}\n\n` +
        `\`\`\`geojson\n${JSON.stringify(feat, null, 2)}\n\`\`\`\n` +
        `*(Adjuntar enlace o archivo de audio al crear este reporte)*`
      );
      window.open(`https://github.com/OntologiaTerritorial/biofonia.chile/issues/new?title=${title}&body=${body}`, '_blank', 'noopener,noreferrer');
    }

    function playNextFiltered() {
      if (!filteredEvents.length) return;
      const n = filteredEvents.length;
      let next = (selectedEventIdx + 1) % n;
      for (let step = 0; step < Math.min(n, 8); step++) {
        const cand = filteredEvents[(selectedEventIdx + 1 + step) % n];
        if (cand && cand.url && (!cand.direct || !String(cand.url).startsWith('http://'))) {
          next = (selectedEventIdx + 1 + step) % n;
          break;
        }
      }
      selectEvent(next, true, true);
    }

    function toggleAudioFromSpec() {
      const p = document.getElementById('audioPlayer');
      if (!p) return;
      if ((selectedEventIdx < 0 || !p.src) && filteredEvents.length > 0) {
        pauseOtherAudioPlayers('audioPlayer');
        selectEvent(0, false, true);
        return;
      }
      if (p.paused) {
        pauseOtherAudioPlayers('audioPlayer');
        const pr = p.play();
        if (pr && typeof pr.catch === 'function') pr.catch((err) => {
          if (err && err.name === 'AbortError') return;
          showToast('Use el reproductor inferior para iniciar el audio.');
        });
      } else {
        p.pause();
      }
    }

    function scrollPageToTop() {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    let plateZoom = 1;

    function openPlateModal() {
      const modal = document.getElementById('plateModal');
      const srcSvg = document.getElementById('nichePlateSvg');
      const canvas = document.getElementById('plateModalCanvas');
      if (!modal || !srcSvg || !canvas) return;
      canvas.innerHTML = '';
      const clone = srcSvg.cloneNode(true);
      clone.removeAttribute('id');
      canvas.appendChild(clone);
      modal.classList.add('open');
      setPlateZoom(window.innerWidth <= 640 ? 1.35 : 1.15);
    }

    function closePlateModal() {
      const modal = document.getElementById('plateModal');
      if (modal) modal.classList.remove('open');
    }

    function setPlateZoom(val) {
      plateZoom = Math.min(2.5, Math.max(0.75, val));
      const canvas = document.getElementById('plateModalCanvas');
      const lbl = document.getElementById('plateZoomPct');
      const svg = canvas ? canvas.querySelector('svg') : null;
      if (svg) svg.style.width = `${Math.round(920 * plateZoom)}px`;
      if (lbl) lbl.textContent = `${Math.round(plateZoom * 100)}%`;
    }

    function adjustPlateZoom(delta) {
      setPlateZoom(plateZoom + delta);
    }

    const HELP_INFO_TOPICS = {
      espectro: {
        title: 'Cómo leer el espectro sonoro (0–12 kHz)',
        html: `
          <p>El espectrograma muestra cómo se distribuye la energía de un sonido a lo largo del tiempo (eje horizontal, en segundos) y según su altura o tono (eje vertical, desde graves en <strong>0 kHz</strong> hasta agudos en <strong>12 kHz</strong>).</p>
          <ul>
            <li><strong>Colores por nicho ecológico:</strong> gris para sonidos de base y geofonía (&lt;1,2 kHz: viento, agua, tránsito), celeste para anfibios y aves graves (1,2–2,5 kHz), verde para la mayoría de aves paseriformes (2,5–7,5 kHz) y violeta para insectos y armónicos agudos (&gt;7,5 kHz).</li>
            <li><strong>Línea vertical amarilla sólida:</strong> indica que la gráfica fue calculada directamente sobre la grabación que está escuchando en ese segundo exacto.</li>
            <li><strong>Línea vertical celeste discontinua:</strong> acompaña el avance del audio sobre un espectrograma referencial de la misma especie cuando esa toma específica no tiene cálculo individual; puede usar el botón <strong>⌖ Audio exacto</strong> para ir al registro medido directamente.</li>
          </ul>
          <p style="margin-bottom:0; color:#475569;">También puede tocar o arrastrar sobre la gráfica para consultar la frecuencia en cualquier punto o adelantar el audio.</p>
        `,
      },
      capas: {
        title: 'Qué significan las capas del mapa y los formatos',
        html: `
          <p>El mapa cruza grabaciones ciudadanas y colecciones científicas con los polígonos oficiales de conservación de Chile:</p>
          <ul>
            <li><strong>SINAP con registro ({{SINAP_CON_AUDIO}}) vs. en silencio de datos ({{SINAP_SILENT}}):</strong> distingue las áreas protegidas del Estado que ya cuentan con al menos una grabación verificada frente a aquellas donde todavía no hay audio abierto documentado.</li>
            <li><strong>WAV sin pérdida vs. M4A / MP3:</strong> los archivos <code>WAV</code> conservan intacta toda la información acústica para análisis cuantitativo; los formatos comprimidos sirven como evidencia de presencia o referencia auditiva.</li>
            <li><strong>Puntos múltiples:</strong> cuando varias grabaciones coinciden en el mismo lugar, toque el marcador para abrir la lista desplegable y elegir cuál escuchar.</li>
          </ul>
        `,
      },
      codigos: {
        title: 'Trazabilidad taxonómica y códigos de registro',
        html: `
          <p>Cada grabación está enlazada con tres referentes para evitar confusiones por cambios de nombre común o sinonimia científica:</p>
          <ul>
            <li><strong>SBAP IDEspecie:</strong> identificador oficial de especies en el Sistema de Información de la Biodiversidad del Servicio de Biodiversidad y Áreas Protegidas de Chile.</li>
            <li><strong>COL (Catalogue of Life):</strong> código del catálogo taxonómico global unificado.</li>
            <li><strong>GBIF:</strong> clave de ocurrencia biológica en la Infraestructura Mundial de Información sobre Biodiversidad.</li>
          </ul>
        `,
      },
    };

    function openInfoPopup(topicKey) {
      const modal = document.getElementById('helpInfoModal');
      const titleEl = document.getElementById('helpInfoTitle');
      const bodyEl = document.getElementById('helpInfoBody');
      const info = HELP_INFO_TOPICS[topicKey];
      if (!modal || !titleEl || !bodyEl || !info) return;
      titleEl.textContent = info.title;
      bodyEl.innerHTML = info.html;
      modal.classList.add('open');
    }

    function closeInfoPopup() {
      const modal = document.getElementById('helpInfoModal');
      if (modal) modal.classList.remove('open');
    }

    document.addEventListener('DOMContentLoaded', () => {
      const player = document.getElementById('audioPlayer');
      const status = document.getElementById('audioStatus');
      player.addEventListener('loadedmetadata', () => {
        const d = fmtDur(player.duration);
        status.textContent = d ? `Audio listo (${d}) · Pulse ▶ para reproducir.` : 'Audio listo para reproducir.';
      });
      player.addEventListener('canplay', () => {
        if (player.paused) {
          const d = fmtDur(player.duration);
          status.textContent = d ? `Audio preparado (${d}) · Listo para reproducir.` : 'Audio preparado · Listo para reproducir.';
        }
      });
      player.addEventListener('waiting', () => {
        status.textContent = 'Cargando flujo de audio...';
      });
      player.addEventListener('stalled', () => {
        if (player.dataset.isXeno === '1') {
          status.textContent = 'Xeno-canto requiere verificación externa; utilice «Abrir en Xeno-canto ↗».';
        } else {
          status.textContent = 'Esperando respuesta del servidor de audio...';
        }
      });
      player.addEventListener('play', () => {
        startSpecPlayhead();
      });
      player.addEventListener('playing', () => {
        pauseOtherAudioPlayers('audioPlayer');
        const d = fmtDur(player.duration);
        status.textContent = d ? `Reproduciendo grabación (${d})...` : 'Reproduciendo grabación de campo...';
        const qbtn = document.getElementById('specQuickPlayBtn');
        const fsbtn = document.getElementById('fsPlayBtn');
        if (qbtn) qbtn.textContent = '⏸ Pausar';
        if (fsbtn) fsbtn.textContent = '⏸ Pausar';
        startSpecPlayhead();
      });
      player.addEventListener('pause', () => {
        stopSpecPlayhead();
        syncSpecPlayhead();
        const qbtn = document.getElementById('specQuickPlayBtn');
        const fsbtn = document.getElementById('fsPlayBtn');
        if (qbtn) qbtn.textContent = '▶ Reproducir';
        if (fsbtn) fsbtn.textContent = '▶ Reproducir';
        if (!player.ended && player.currentTime > 0) status.textContent = 'Reproducción en pausa.';
      });
      player.addEventListener('timeupdate', () => {
        syncSpecPlayhead();
      });
      player.addEventListener('seeked', () => {
        syncSpecPlayhead();
      });
      player.addEventListener('ended', () => {
        stopSpecPlayhead();
        const qbtn = document.getElementById('specQuickPlayBtn');
        const fsbtn = document.getElementById('fsPlayBtn');
        if (qbtn) qbtn.textContent = '▶ Reproducir';
        if (fsbtn) fsbtn.textContent = '▶ Reproducir';
        renderSpecCanvas(null);
        status.textContent = 'Reproducción finalizada.';
      });
      player.addEventListener('error', () => {
        stopSpecPlayhead();
        if (player.dataset.isXeno === '1') {
          status.textContent = 'Xeno-canto exige verificación anti-bot en audio incrustado; ábralo con «Abrir en Xeno-canto ↗» o filtre por «Reproducción directa rápida (iNaturalist)».';
        } else {
          status.textContent = 'El navegador no pudo decodificar el flujo en línea; utilice el enlace «Audio original ↗» para abrirlo directamente.';
        }
      });

      const specCanvas = document.getElementById('specCanvas');
      if (specCanvas) {
        let isSpecScrubbing = false;
        const readSpecPointer = (clientX, clientY, seekAudio) => {
          const rect = specCanvas.getBoundingClientRect();
          const xr = Math.max(0, Math.min(1, (clientX - rect.left) / Math.max(rect.width, 1)));
          const yr = Math.max(0, Math.min(1, (clientY - rect.top) / Math.max(rect.height, 1)));
          const khz = 12.0 * (1 - yr);
          const winDur = currentSpecProfile ? currentSpecProfile.dur : 20.0;
          const sec = winDur * xr;
          let band = 'Geofonía / base (<1,2 kHz)';
          if (khz >= 7.5) band = 'Ortópteros / lluvia fina (>7,5 kHz)';
          else if (khz >= 2.5) band = 'Aves paseriformes (2,5–7,5 kHz)';
          else if (khz >= 1.2) band = 'Anfibios / aves graves (1,2–2,5 kHz)';
          const hoverEl = document.getElementById('specHoverText');
          if (seekAudio && player) {
            if (!currentSpecIsExact) {
              if (isFinite(player.duration) && player.duration > 0) {
                const targetRefSec = Math.min(Math.max(0, player.duration - 0.05), Math.max(0, player.duration * xr));
                player.currentTime = targetRefSec;
                syncSpecPlayhead();
              }
              return;
            }
            if (isFinite(player.duration) && player.duration > 0) {
              const targetSec = Math.min(Math.max(0, player.duration - 0.05), Math.max(0, sec));
              player.currentTime = targetSec;
              syncSpecPlayhead();
            } else {
              renderSpecCanvas(xr, `${sec.toFixed(1).replace('.', ',')} s`, false, false);
            }
          }
          if (hoverEl && (player.paused || !currentSpecIsExact)) {
            hoverEl.textContent = `t = ${sec.toFixed(1).replace('.', ',')} s · f = ${khz.toFixed(2).replace('.', ',')} kHz · ${band}`;
          }
        };
        specCanvas.addEventListener('pointerdown', (ev) => {
          isSpecScrubbing = true;
          readSpecPointer(ev.clientX, ev.clientY, true);
        });
        specCanvas.addEventListener('pointermove', (ev) => {
          readSpecPointer(ev.clientX, ev.clientY, isSpecScrubbing && ev.buttons === 1);
        });
        window.addEventListener('pointerup', () => { isSpecScrubbing = false; });
        specCanvas.addEventListener('touchstart', (ev) => {
          if (ev.touches && ev.touches[0]) readSpecPointer(ev.touches[0].clientX, ev.touches[0].clientY, false);
        }, { passive: true });
        specCanvas.addEventListener('touchmove', (ev) => {
          if (ev.touches && ev.touches[0]) readSpecPointer(ev.touches[0].clientX, ev.touches[0].clientY, false);
        }, { passive: true });
        specCanvas.addEventListener('mouseleave', () => {
          isSpecScrubbing = false;
          syncSpecPlayhead();
        });
      }

      const homePlayer = document.getElementById('homeAudioPlayer');
      if (homePlayer) {
        homePlayer.addEventListener('playing', syncHomeAudioUi);
        homePlayer.addEventListener('canplay', syncHomeAudioUi);
        homePlayer.addEventListener('pause', syncHomeAudioUi);
        homePlayer.addEventListener('ended', () => {
          if (homeSoundEnabled && activeVista === 'inicio') {
            setTimeout(() => selectHomeScene((homeSceneIdx + 1) % homeScenes.length, true, false), 450);
          } else {
            syncHomeAudioUi();
          }
        });
      }

      const galPlayer = document.getElementById('galleryAudioPlayer');
      const galStatus = document.getElementById('galAudioStatus');
      if (galPlayer) {
        const syncGalCard = (playing) => {
          const cur = (D.spectral && D.spectral.carousel || []).find(c => c.id === activeCarouselId);
          if (cur) updateGalleryPlayerBar(cur, playing);
        };
        galPlayer.addEventListener('playing', () => {
          pauseOtherAudioPlayers('galleryAudioPlayer');
          const d = fmtDur(galPlayer.duration);
          if (galStatus) galStatus.textContent = d ? `🔊 Reproduciendo estación (${d})` : '🔊 Reproduciendo estación...';
          syncGalCard(true);
        });
        galPlayer.addEventListener('pause', () => {
          if (galStatus && !galPlayer.ended && galPlayer.currentTime > 0) galStatus.textContent = 'En pausa.';
          syncGalCard(false);
        });
        galPlayer.addEventListener('ended', () => {
          if (galStatus) galStatus.textContent = 'Reproducción finalizada.';
          syncGalCard(false);
        });
        galPlayer.addEventListener('error', () => {
          if (galStatus) galStatus.textContent = 'No se pudo cargar este flujo en línea; pruebe la siguiente estación.';
          syncGalCard(false);
        });
      }

      renderKpis();
      initHomeShowcase();
      populateDiagnosticTables();
      populateSinapRmsTable();
      renderSpeciesTable();
      renderGeoCarousel();
      if (window.renderMathInElement) {
        ['sec1', 'sec3', 'sec4', 'sec5', 'sec6', 'sec7'].forEach(secId => {
          const el = document.getElementById(secId);
          if (el) {
            renderMathInElement(el, {
              delimiters: [
                { left: '$$', right: '$$', display: true },
                { left: '$', right: '$', display: false },
              ],
              ignoredClasses: ['leaflet-container', 'leaflet-control-attribution'],
            });
          }
        });
      }
      cambiarCapitulo('sec1', false);
      const initHash = (window.location.hash || '').replace('#', '').toLowerCase();
      if (initHash === 'visor') {
        irAVista('visor', false);
      } else if (initHash === 'galeria') {
        irAVista('galeria', false);
      } else if (initHash === 'libro') {
        irAVista('libro', false);
      } else if (/^sec[1-8]$/.test(initHash)) {
        irACapitulo(initHash);
      } else {
        irAVista('inicio', false);
      }

      if ('IntersectionObserver' in window) {
        const obs = new IntersectionObserver((entries) => {
          if (viewMode !== 'full') return;
          for (const entry of entries) {
            if (entry.isIntersecting) {
              setActiveNavHighlight(entry.target.id);
              break;
            }
          }
        }, { rootMargin: '-20% 0px -65% 0px' });
        document.querySelectorAll('section.chapter').forEach(s => obs.observe(s));
      }

      let resizeTimer = null;
      window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
          if (typeof Plotly !== 'undefined') {
            if (chartsInitialized.sec1) {
              const isNarrow = window.innerWidth <= 640;
              Plotly.relayout('chartRegionalCl', { 'margin.l': isNarrow ? 128 : 215, 'font.size': isNarrow ? 10 : 11 });
              Plotly.Plots.resize('chartTemporalCl');
              Plotly.Plots.resize('chartRegionalCl');
            }
            if (chartsInitialized.sec5) {
              Plotly.Plots.resize('chartMonthlyRms');
              Plotly.Plots.resize('chartHorariosRms');
            }
          }
          if (map) map.invalidateSize();
          if (miniMap) miniMap.invalidateSize();
          if (citMap) citMap.invalidateSize();
          syncSpecPlayhead();
        }, 120);
      });
      document.addEventListener('keydown', (ev) => {
        if (ev.key === 'Escape') {
          closePlateModal();
          closeInfoPopup();
          if (isMapFullscreen) toggleMapFullscreen();
          if (isSpecFullscreen) toggleSpecFullscreen();
        }
      });

      const scrollTopBtn = document.getElementById('btnScrollTop');
      const syncScrollTopVisibility = () => {
        if (scrollTopBtn) {
          scrollTopBtn.classList.toggle('visible', window.scrollY > 260);
        }
      };
      window.addEventListener('scroll', syncScrollTopVisibility, { passive: true });
      syncScrollTopVisibility();

      const stage = document.getElementById('plateModalStage');
      if (stage) {
        stage.addEventListener('wheel', (ev) => {
          if (ev.ctrlKey || ev.metaKey) {
            ev.preventDefault();
            adjustPlateZoom(ev.deltaY < 0 ? 0.15 : -0.15);
          }
        }, { passive: false });
      }

      attachExcelExportBars();
    });

    function getFilteredSpeciesRows() {
      const q = (document.getElementById('spSearch').value || '').trim().toLowerCase();
      const orgFlt = document.getElementById('spOrigin') ? document.getElementById('spOrigin').value : 'ALL';
      return D.species.filter(s => {
        if (orgFlt !== 'ALL' && !String(s.origin || '').includes(orgFlt)) return false;
        if (!q) return true;
        return (
          String(s.name || '').toLowerCase().includes(q) ||
          String(s.name_es || '').toLowerCase().includes(q) ||
          String(s.origin || '').toLowerCase().includes(q) ||
          String(s.sbap || '').toLowerCase().includes(q) ||
          String(s.col || '').toLowerCase().includes(q) ||
          String(s.gbif || '').includes(q) ||
          String(s.fam || '').toLowerCase().includes(q)
        );
      });
    }

    function xmlEsc(v) {
      return String(v == null ? '' : v)
        .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g, '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function excelColLetter(idx) {
      let s = '';
      let n = idx + 1;
      while (n > 0) {
        const m = (n - 1) % 26;
        s = String.fromCharCode(65 + m) + s;
        n = Math.floor((n - 1) / 26);
      }
      return s;
    }

    function crc32Bytes(u8) {
      let crc = 0xFFFFFFFF;
      for (let i = 0; i < u8.length; i++) {
        crc ^= u8[i];
        for (let j = 0; j < 8; j++) {
          crc = (crc >>> 1) ^ (0xEDB88320 & -(crc & 1));
        }
      }
      return (crc ^ 0xFFFFFFFF) >>> 0;
    }

    function makeZipStore(files) {
      const enc = new TextEncoder();
      const entries = files.map(f => {
        const nameBytes = enc.encode(f.name);
        const dataBytes = typeof f.data === 'string' ? enc.encode(f.data) : f.data;
        return { nameBytes, dataBytes, crc: crc32Bytes(dataBytes) };
      });
      let localOffset = 0;
      const localChunks = [];
      const centralChunks = [];
      entries.forEach(e => {
        const nLen = e.nameBytes.length;
        const dLen = e.dataBytes.length;
        const lh = new ArrayBuffer(30 + nLen);
        const lv = new DataView(lh);
        lv.setUint32(0, 0x04034b50, true);
        lv.setUint16(4, 20, true);
        lv.setUint16(6, 0x0800, true); // UTF-8
        lv.setUint16(8, 0, true); // STORE
        lv.setUint32(14, e.crc, true);
        lv.setUint32(18, dLen, true);
        lv.setUint32(22, dLen, true);
        lv.setUint16(26, nLen, true);
        new Uint8Array(lh, 30).set(e.nameBytes);
        localChunks.push(new Uint8Array(lh), e.dataBytes);

        const ch = new ArrayBuffer(46 + nLen);
        const cv = new DataView(ch);
        cv.setUint32(0, 0x02014b50, true);
        cv.setUint16(4, 20, true);
        cv.setUint16(6, 20, true);
        cv.setUint16(8, 0x0800, true);
        cv.setUint16(10, 0, true);
        cv.setUint32(16, e.crc, true);
        cv.setUint32(20, dLen, true);
        cv.setUint32(24, dLen, true);
        cv.setUint16(28, nLen, true);
        cv.setUint32(42, localOffset, true);
        new Uint8Array(ch, 46).set(e.nameBytes);
        centralChunks.push(new Uint8Array(ch));
        localOffset += 30 + nLen + dLen;
      });
      const cdSize = centralChunks.reduce((a, b) => a + b.length, 0);
      const eocd = new ArrayBuffer(22);
      const ev = new DataView(eocd);
      ev.setUint32(0, 0x06054b50, true);
      ev.setUint16(8, entries.length, true);
      ev.setUint16(10, entries.length, true);
      ev.setUint32(12, cdSize, true);
      ev.setUint32(16, localOffset, true);
      return new Blob([...localChunks, ...centralChunks, new Uint8Array(eocd)], {
        type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
      });
    }

    function buildXlsxBlob(headers, rows, sheetName) {
      const safeSheet = String(sheetName || 'Datos').replace(/[\\\/\?\*\[\]:]/g, '').slice(0, 31) || 'Datos';
      const widths = headers.map((h, ci) => {
        let w = String(h || '').length + 3;
        rows.slice(0, 200).forEach(r => {
          const len = String(r[ci] == null ? '' : r[ci]).length + 2;
          if (len > w) w = len;
        });
        return Math.min(46, Math.max(10, w));
      });
      const colsXml = `<cols>${widths.map((w, i) => `<col min="${i + 1}" max="${i + 1}" width="${w}" customWidth="1"/>`).join('')}</cols>`;
      const renderCell = (val, rIdx, cIdx, isHeader, keepString) => {
        const ref = `${excelColLetter(cIdx)}${rIdx + 1}`;
        if (isHeader) {
          return `<c r="${ref}" s="1" t="inlineStr"><is><t>${xmlEsc(val)}</t></is></c>`;
        }
        if (typeof val === 'number' && isFinite(val) && !keepString) {
          return `<c r="${ref}" t="n"><v>${val}</v></c>`;
        }
        const s = String(val == null ? '' : val).trim();
        if (!keepString && s && /^\d{1,3}(\.\d{3})+$/.test(s)) {
          return `<c r="${ref}" t="n"><v>${Number(s.replace(/\./g, ''))}</v></c>`;
        }
        if (!keepString && s && /^\d+$/.test(s) && s.length <= 9) {
          return `<c r="${ref}" t="n"><v>${Number(s)}</v></c>`;
        }
        if (!keepString && s && /^\d{1,3}(\.\d{3})*,\d+$/.test(s)) {
          return `<c r="${ref}" t="n"><v>${Number(s.replace(/\./g, '').replace(',', '.'))}</v></c>`;
        }
        return `<c r="${ref}" t="inlineStr"><is><t>${xmlEsc(s)}</t></is></c>`;
      };
      const codeCols = headers.map(h => /c[oó]digo|idespecie|gbif|col\b|sbap|periodo/i.test(String(h || '')));
      const rowXmls = [];
      rowXmls.push(`<row r="1">${headers.map((h, ci) => renderCell(h, 0, ci, true, true)).join('')}</row>`);
      rows.forEach((r, ri) => {
        rowXmls.push(`<row r="${ri + 2}">${headers.map((_, ci) => renderCell(r[ci], ri + 1, ci, false, codeCols[ci])).join('')}</row>`);
      });

      const sheetXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
        `<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">` +
        `${colsXml}<sheetData>${rowXmls.join('')}</sheetData></worksheet>`;
      const contentTypes = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
        `<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">` +
        `<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>` +
        `<Default Extension="xml" ContentType="application/xml"/>` +
        `<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>` +
        `<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>` +
        `<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>` +
        `</Types>`;
      const rootRels = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
        `<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
        `<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>` +
        `</Relationships>`;
      const wbXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
        `<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">` +
        `<sheets><sheet name="${xmlEsc(safeSheet)}" sheetId="1" r:id="rId1"/></sheets></workbook>`;
      const wbRels = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
        `<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
        `<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>` +
        `<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>` +
        `</Relationships>`;
      const stylesXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
        `<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">` +
        `<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FF003865"/><name val="Calibri"/></font></fonts>` +
        `<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFF1F5F9"/></patternFill></fill></fills>` +
        `<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>` +
        `<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>` +
        `<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1"/></cellXfs>` +
        `</styleSheet>`;

      return makeZipStore([
        { name: '[Content_Types].xml', data: contentTypes },
        { name: '_rels/.rels', data: rootRels },
        { name: 'xl/workbook.xml', data: wbXml },
        { name: 'xl/_rels/workbook.xml.rels', data: wbRels },
        { name: 'xl/styles.xml', data: stylesXml },
        { name: 'xl/worksheets/sheet1.xml', data: sheetXml },
      ]);
    }

    function cleanCellText(el) {
      const clone = el.cloneNode(true);
      clone.querySelectorAll('.katex-mathml').forEach(n => n.remove());
      return (clone.textContent || '').replace(/\s+/g, ' ').trim();
    }

    function downloadTableAsExcel(tableEl, filename, sheetName) {
      const tbody = tableEl.querySelector('tbody');
      if (tbody && tbody.id === 'speciesTbody') {
        const headers = ['IDEspecie (SBAP)', 'Código COL', 'Código GBIF', 'Especie canónica', 'Nombre común', 'Origen', 'Categoría IUCN', 'Familia', 'Audios CL', 'WAV CL', 'Audios RMS', 'WAV RMS', 'Periodo'];
        const spRows = getFilteredSpeciesRows().map(s => [
          s.sbap || '',
          s.col || '',
          s.gbif || '',
          s.name || '',
          s.name_es || '',
          s.origin || '',
          s.iucn || '',
          s.fam || '',
          s.cl,
          s.wav_cl,
          s.rms,
          s.wav_rms,
          `${s.ymin || '?'}–${s.ymax || '?'}`,
        ]);
        const blob = buildXlsxBlob(headers, spRows, sheetName);
        triggerBlobDownload(blob, filename);
        showToast(`Excel descargado (${spRows.length} taxones)`);
        return;
      }
      const headers = Array.from(tableEl.querySelectorAll('thead th')).map(cleanCellText);
      const rows = Array.from(tableEl.querySelectorAll('tbody tr')).map(tr =>
        Array.from(tr.querySelectorAll('td')).map(td => {
          const a = td.querySelector('a[href]');
          const txt = cleanCellText(td);
          if (a && /visitar/i.test(txt)) return a.getAttribute('href') || txt;
          return txt;
        })
      );
      const blob = buildXlsxBlob(headers, rows, sheetName);
      triggerBlobDownload(blob, filename);
      showToast(`Excel descargado (${rows.length} filas)`);
    }

    function triggerBlobDownload(blob, filename) {
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(url), 1500);
    }

    function attachExcelExportBars() {
      const wraps = document.querySelectorAll('.table-wrap');
      wraps.forEach((wrap, idx) => {
        if (wrap.previousElementSibling && wrap.previousElementSibling.classList.contains('table-export-bar')) return;
        const tableEl = wrap.querySelector('table');
        if (!tableEl) return;
        let m = null;
        let prev = wrap.previousElementSibling;
        while (prev) {
          if (/^(H[234]|P)$/.test(prev.tagName)) {
            const hit = prev.textContent.match(/Tabla\s+\d+\.\d+/i);
            if (hit) { m = hit; break; }
          }
          prev = prev.previousElementSibling;
        }
        const tag = m ? m[0].replace(/\s+/g, '_').replace('.', '_') : `Cuadro_${idx + 1}`;
        const fname = `Observatorio_${tag}.xlsx`;
        const bar = document.createElement('div');
        bar.className = 'table-export-bar no-print';
        const tbody = tableEl.querySelector('tbody');
        const note = (tbody && tbody.id === 'speciesTbody')
          ? 'Exporta todos los taxones filtrados'
          : 'Exportar cuadro completo';
        bar.innerHTML = `<span class="table-export-meta">${escapeHtml(m ? m[0] : `Cuadro ${idx + 1}`)} · ${note}</span>`;
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'btn-xls';
        btn.textContent = 'Descargar Excel (.xlsx)';
        btn.addEventListener('click', () => downloadTableAsExcel(tableEl, fname, tag));
        bar.appendChild(btn);
        wrap.parentNode.insertBefore(bar, wrap);
      });
    }
  </script>
</body>
</html>
"""
