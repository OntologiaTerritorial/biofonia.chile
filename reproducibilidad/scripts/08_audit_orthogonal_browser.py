# -*- coding: utf-8 -*-
"""Auditoria Ortogonal B: Navegador Real Chromium (Playwright) sobre file://index.html.

Prueba como usuario final real:
- 0 errores de consola / JS uncaught exceptions
- Renderizado real de Leaflet (#bioMap, #miniSatMap), Plotly (4 graficos) y KaTeX (sec4)
- Carga real de imagenes (naturalWidth > 0)
- Decodificacion REAL en <audio> de iNaturalist WAV, Xeno-canto MP3 y Xeno-canto WAV
- Conteo de filas renderizadas en todas las tablas diagnosticas
"""

from __future__ import annotations

import json
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).resolve().parent.parent
INDEX_PATH = (BASE_DIR / "libro" / "index.html") if (BASE_DIR / "libro" / "index.html").exists() else (BASE_DIR.parent / "index.html")
INDEX_URI = INDEX_PATH.as_uri()


def check_audio_in_browser(page, timeout_ms: int = 10000) -> dict:
    """Espera a que #audioPlayer cargue metadatos o dispare error real en Chromium."""
    return page.evaluate(
        """(timeoutMs) => new Promise((resolve) => {
            const p = document.getElementById('audioPlayer');
            const srcEl = p.querySelector('source');
            const srcUrl = srcEl ? srcEl.src : p.src;
            const srcType = srcEl ? srcEl.type : '';
            if (p.error) {
                return resolve({ ok: false, reason: 'media_error_' + p.error.code, url: srcUrl, type: srcType });
            }
            if (p.readyState >= 1 && isFinite(p.duration) && p.duration > 0) {
                return resolve({ ok: true, duration: p.duration, readyState: p.readyState, url: srcUrl, type: srcType });
            }
            let done = false;
            const finish = (res) => { if (!done) { done = true; resolve(res); } };
            const onMeta = () => finish({ ok: true, duration: p.duration, readyState: p.readyState, url: srcUrl, type: srcType });
            const onErr = () => finish({ ok: false, reason: 'error_event_code_' + (p.error ? p.error.code : 'unknown'), url: srcUrl, type: srcType });
            p.addEventListener('loadedmetadata', onMeta, { once: true });
            p.addEventListener('error', onErr, { once: true });
            if (srcEl) srcEl.addEventListener('error', onErr, { once: true });
            setTimeout(() => finish({ ok: p.readyState >= 1, duration: p.duration || 0, readyState: p.readyState, reason: 'timeout', url: srcUrl, type: srcType }), timeoutMs);
        })""",
        timeout_ms,
    )


def main() -> None:
    console_errors: list[str] = []
    page_errors: list[str] = []
    failures: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = context.new_page()

        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda err: page_errors.append(str(err)))

        print(f"[BROWSER] Abriendo {INDEX_URI}")
        page.goto(INDEX_URI, wait_until="networkidle", timeout=45000)
        page.wait_for_timeout(1200)

        # 0. Verificar que inicia en Inicio visual y luego pasa a Libro Digital (sec1) y modo Libro completo
        inicio_active = page.locator("#tab-inicio.app-view.active").count() == 1
        print(f"[INIT] Inicia en tab-inicio={inicio_active}")
        if not inicio_active:
            failures.append("El portal no inicio en la portada visual (#tab-inicio)")

        page.locator("#btnHomeOpenBook").click()
        page.wait_for_timeout(500)
        sec1_active = page.locator("#sec1.chapter.active").count() == 1
        print(f"[INIT LIBRO] sec1 active={sec1_active}")
        if not sec1_active:
            failures.append("El libro no inicio ordenadamente en el Capitulo 1 (sec1)")

        # Probar modo Libro completo
        page.locator(".toc-aside button[data-mode='full']").click()
        page.wait_for_timeout(1400)
        visible_chapters = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('section.chapter')).filter(s => getComputedStyle(s).display !== 'none').length;
        }""")
        overflow_x = page.evaluate("() => document.documentElement.scrollWidth > window.innerWidth")
        print(f"[FULL BOOK MODE] capitulos visibles={visible_chapters} | overflow_x={overflow_x}")
        if visible_chapters != 8:
            failures.append(f"En modo Libro completo deberian verse 8 capitulos, se ven {visible_chapters}")
        if overflow_x:
            failures.append("Overflow horizontal detectado en desktop (1440px)")

        # 0b. Verificar alineacion exacta de anchos en sec1 (parrafos vs callout vs tablas vs graficos)
        align_check = page.evaluate("""() => {
            const c = document.querySelector('#sec1 .card');
            const p = c.querySelector('p');
            const call = c.querySelector('.callout');
            const tbl = c.querySelector('.table-wrap');
            const cg = c.querySelector('.chart-grid');
            const rects = [p, call, tbl, cg].map(el => {
                const r = el.getBoundingClientRect();
                return { tag: el.className || el.tagName, left: Math.round(r.left), right: Math.round(r.right), width: Math.round(r.width) };
            });
            const widths = rects.map(x => x.width);
            return { rects, maxDiff: Math.max(...widths) - Math.min(...widths) };
        }""")
        print(f"[WIDTH ALIGN SEC1] {align_check}")
        if align_check["maxDiff"] > 4:
            failures.append(f"Anchos desalineados en sec1: {align_check}")

        # 0c. Probar multiples resoluciones (Movil 375, Tablet 768, Laptop 1280, Desktop 1920)
        for vw, vh in [(375, 812), (768, 1024), (1280, 800), (1920, 1080)]:
            page.set_viewport_size({"width": vw, "height": vh})
            page.wait_for_timeout(450)
            ov = page.evaluate("() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })")
            print(f"[VIEWPORT {vw}x{vh}] scrollWidth={ov['sw']} innerWidth={ov['iw']}")
            if ov["sw"] > ov["iw"]:
                failures.append(f"Overflow horizontal en {vw}x{vh}: scrollWidth={ov['sw']} > {ov['iw']}")
        page.set_viewport_size({"width": 1440, "height": 900})
        page.wait_for_timeout(300)

        # Cambiar a Visor y Espectro para auditar Mapa 8:4 + Audio + MiniMapa
        page.locator('.app-tab-btn[data-vista="visor"]').click()
        page.wait_for_timeout(900)

        # 1. Verificar visor (Mapa + Audio + Lista + MiniMapa)
        map_ok = page.locator("#bioMap.leaflet-container").count() == 1
        page.locator("#btnVisorTabSitio").click()
        page.wait_for_timeout(250)
        mini_ok = page.locator("#miniSatMap.leaflet-container").count() == 1
        page.locator("#btnVisorTabLista").click()
        page.wait_for_timeout(200)
        list_cnt = page.locator("#audioList .audio-list-item").count()
        print(f"[VISOR] bioMap={map_ok} | miniSatMap={mini_ok} | audioList items={list_cnt}")
        if not (map_ok and mini_ok and list_cnt > 0):
            failures.append("Visor no inicializo correctamente mapa o lista de audio")

        # 2. Filtrar Batuco mediante los controles limpios (WAV + SINAP + Foto + texto)
        page.select_option("#fltFormat", "wav")
        page.select_option("#fltSinap", "ONLY_SINAP")
        page.select_option("#fltPhoto", "ONLY_PHOTO")
        page.fill("#fltQuery", "Batuco")
        page.evaluate("() => { if (filteredEvents.length > 0) selectEvent(0, true, false); }")
        page.locator("#btnVisorTabSitio").click()
        page.wait_for_timeout(1800)
        audio_inat_wav = check_audio_in_browser(page)
        print(f"[AUDIO INAT WAV] {audio_inat_wav}")
        if not audio_inat_wav.get("ok"):
            failures.append(f"Audio iNat WAV fallo en Chromium: {audio_inat_wav}")

        imgs_info = page.evaluate("""() => {
            const obsImg = document.querySelector('#obsPhotoWrap img');
            const plcImg = document.querySelector('#placeRefWrap img');
            return {
                obs: obsImg ? { src: obsImg.src, complete: obsImg.complete, w: obsImg.naturalWidth } : null,
                place: plcImg ? { src: plcImg.src, complete: plcImg.complete, w: plcImg.naturalWidth } : null,
            };
        }""")
        print(f"[IMAGES BATUCO] {imgs_info}")
        if not (imgs_info.get("obs") and imgs_info["obs"]["w"] > 0):
            failures.append(f"Foto de observacion no cargo: {imgs_info}")
        if not (imgs_info.get("place") and imgs_info["place"]["w"] > 0):
            failures.append(f"Foto del lugar (Batuco) no cargo: {imgs_info}")

        # 3. Probar Xeno-canto WAV y Xeno-canto MP3 directamente en Chromium <audio>
        xc_samples = page.evaluate("""() => {
            const evs = window.BIOFONIA_BOOK_DATA.rms_events;
            const xcWav = evs.findIndex(e => e.url && e.url.includes('xeno-canto.org') && e.ext === 'wav');
            const xcMp3 = evs.findIndex(e => e.url && e.url.includes('xeno-canto.org') && e.ext === 'mp3');
            return { xcWav: xcWav >= 0 ? evs[xcWav] : null, xcMp3: xcMp3 >= 0 ? evs[xcMp3] : null };
        }""")
        for label, ev_obj in [("XENO-CANTO WAV", xc_samples["xcWav"]), ("XENO-CANTO MP3", xc_samples["xcMp3"])]:
            if ev_obj:
                page.evaluate(
                    """(ev) => {
                        const p = document.getElementById('audioPlayer');
                        const mime = ev.ext === 'wav' ? 'audio/wav' : 'audio/mpeg';
                        p.innerHTML = `<source src="${ev.url}" type="${mime}" />`;
                        p.load();
                    }""",
                    ev_obj,
                )
                res = check_audio_in_browser(page, timeout_ms=12000)
                print(f"[{label}] {res}")
                if not res.get("ok"):
                    failures.append(f"{label} fallo en Chromium: {res}")

        # 4. Volver a Libro Digital, navegar por todos los capitulos y verificar tablas, Plotly y KaTeX
        page.locator('.app-tab-btn[data-vista="libro"]').click()
        page.locator(".toc-aside button[data-mode='chapters']").click()
        page.wait_for_timeout(300)
        for cap_id in ["sec1", "sec2", "sec3", "sec4", "sec5", "sec6", "sec7", "sec8"]:
            page.locator(f".toc-aside button[data-cap='{cap_id}']").click()
            page.wait_for_timeout(600)
            vis = page.locator(f"#{cap_id}.chapter.active").count() == 1
            if not vis:
                failures.append(f"Capitulo {cap_id} no quedo visible al hacer clic")

        # Verificar KaTeX en sec4 y ausencia TOTAL de LaTeX sin renderizar ($ o \text) en sec1..sec8
        page.locator(".toc-aside button[data-cap='sec4']").click()
        page.wait_for_timeout(400)
        katex_cnt = page.locator("#sec4 .katex").count()
        raw_dollars = page.evaluate("() => document.getElementById('sec4').innerText.includes('$$')")
        unrendered_all = page.evaluate("""() => {
            const hits = [];
            for (let i = 1; i <= 8; i++) {
                const sec = document.getElementById('sec' + i);
                if (!sec) continue;
                const clone = sec.cloneNode(true);
                clone.querySelectorAll('.katex, .katex-mathml, script, style').forEach(n => n.remove());
                const txt = clone.textContent || '';
                const m = txt.match(/(\\$[^$\\n]{1,60}\\$|\\\\text\\{|\\\\le\\b|\\\\ge\\b|\\\\psi_|\\\\beta_)/g);
                if (m) hits.push({ sec: 'sec' + i, tokens: m.slice(0, 5) });
            }
            return hits;
        }""")
        print(f"[SEC4 KATEX] .katex count={katex_cnt} | raw $$ left={raw_dollars} | unrendered sec1..8={unrendered_all}")
        if katex_cnt < 5 or raw_dollars or unrendered_all:
            failures.append(f"KaTeX incompleto o LaTeX crudo visible: count={katex_cnt}, raw_dollars={raw_dollars}, unrendered={unrendered_all}")

        # Verificar Plotly en sec1 y sec5
        page.locator(".toc-aside button[data-cap='sec1']").click()
        page.wait_for_timeout(700)
        p1 = page.locator("#chartTemporalCl svg.main-svg").count()
        p2 = page.locator("#chartRegionalCl svg.main-svg").count()
        page.locator(".toc-aside button[data-cap='sec5']").click()
        page.wait_for_timeout(700)
        p3 = page.locator("#chartMonthlyRms svg.main-svg").count()
        p4 = page.locator("#chartHorariosRms svg.main-svg").count()
        print(f"[PLOTLY SVGS] temporal={p1}, regional={p2}, monthly={p3}, horarios={p4}")
        if min(p1, p2, p3, p4) == 0:
            failures.append(f"Algun grafico Plotly no renderizo SVG: {(p1, p2, p3, p4)}")

        # Verificar filas de todas las tablas y scrollbar vertical en tablas largas
        tbl_counts = page.evaluate("""() => {
            const ids = ['tblTaxonomiaBody', 'tblRegionesBody', 'tblDatasetsBody', 'tblLicenciasBody', 'speciesTbody', 'tblEcosistemasRmsBody', 'sinapRmsTbody'];
            const out = {};
            for (const id of ids) out[id] = document.querySelectorAll('#' + id + ' tr').length;
            out['ecosistemaClRows'] = document.querySelectorAll('#sec7 tbody tr').length;
            out['bibItems'] = document.querySelectorAll('#sec8 .bib-item').length;
            return out;
        }""")
        print(f"[TABLES DOM] {tbl_counts}")
        for k, v in tbl_counts.items():
            if v == 0:
                failures.append(f"Tabla {k} vacia en DOM")

        page.locator(".toc-aside button[data-mode='full']").click()
        page.wait_for_timeout(400)
        tbl_scroll = page.evaluate("""() => {
            const longIds = ['tblRegionesBody', 'speciesTbody', 'sinapRmsTbody'];
            const res = {};
            for (const id of longIds) {
                const wrap = document.getElementById(id).closest('.table-wrap');
                res[id] = { ch: wrap.clientHeight, sh: wrap.scrollHeight, scrollable: wrap.scrollHeight > wrap.clientHeight };
            }
            return res;
        }""")
        print(f"[TABLES SCROLL] {tbl_scroll}")
        for tid, info in tbl_scroll.items():
            if not info["scrollable"] or info["ch"] > 410:
                failures.append(f"Tabla {tid} sin scrollbar vertical acotado: {info}")

        # 5b. Probar modal de zoom en Lamina 1.1
        page.locator(".toc-aside button[data-mode='chapters']").click()
        page.locator(".toc-aside button[data-cap='sec1']").click()
        page.wait_for_timeout(300)
        page.locator("#btnOpenPlateModal").click()
        page.wait_for_timeout(200)
        modal_open = page.locator("#plateModal.open").count() == 1
        page.get_by_role("button", name="Acercar lámina").click()
        zoom_txt = page.locator("#plateZoomPct").inner_text()
        print(f"[LAMINA 1.1 MODAL] open={modal_open} | zoom={zoom_txt}")
        if not modal_open or not zoom_txt.endswith("%"):
            failures.append(f"Modal zoom Lamina 1.1 fallo: open={modal_open}, zoom={zoom_txt}")
        page.keyboard.press("Escape")
        page.wait_for_timeout(150)

        # 5. Probar descarga JSON autocontenida via Blob
        with page.expect_download(timeout=10000) as dl_info:
            page.locator("#btnDownloadJson").click()
        dl = dl_info.value
        import tempfile
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf:
            dl_tmp = Path(tf.name)
        dl.save_as(str(dl_tmp))
        try:
            dl_obj = json.loads(dl_tmp.read_text(encoding="utf-8"))
            print(f"[BLOB JSON DOWNLOAD] filename={dl.suggested_filename} | total_chile={dl_obj['kpis']['total_chile']}")
            if dl_obj["kpis"]["total_chile"] != 9478:
                failures.append("El JSON descargado via Blob no coincide en total_chile")
        finally:
            if dl_tmp.exists():
                dl_tmp.unlink()

        browser.close()

    print(f"\n[CONSOLE ERRORS] ({len(console_errors)}): {console_errors}")
    print(f"[PAGE ERRORS] ({len(page_errors)}): {page_errors}")
    print(f"[FAILURES] ({len(failures)}): {failures}")
    assert not console_errors, f"Console errors: {console_errors}"
    assert not page_errors, f"Page errors: {page_errors}"
    assert not failures, f"Browser blind audit failures: {failures}"
    print("[BROWSER AUDIT] AUDITORIA ORTOGONAL B SUPERADA AL 100%.")


if __name__ == "__main__":
    main()
