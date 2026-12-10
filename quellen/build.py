#!/usr/bin/env python3
"""Erzeugt die abgeleiteten Dateien der Website aus ihren Quellen.

  assets/qualequity-selbstcheck.pdf      <- quellen/selbstcheck.html
  og-image.png (1200 x 630)              <- quellen/og-image.html
  favicon-96.png                         <- favicon.svg
  apple-touch-icon.png (180 x 180)       <- quellen/apple-touch-icon.svg
  assets/img/qualequity-zeichen-512.png  <- quellen/zeichen.svg
  assets/img/qualequity-logo.png         <- quellen/logo.svg (Logo-Master, Zeichen + Schriftzug)

Voraussetzung:  pip install playwright  &&  python3 -m playwright install chromium
Aufruf (im Projektordner):  python3 quellen/build.py
Optional: CHROMIUM_PATH=/pfad/zu/chromium, falls ein vorhandenes Chromium genutzt werden soll.
"""
import functools
import http.server
import os
import pathlib
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent

ICONS = [  # (Breite, Höhe, Quelle, Ziel)
    (96, 96, "favicon.svg", "favicon-96.png"),
    (180, 180, "quellen/apple-touch-icon.svg", "apple-touch-icon.png"),
    (512, 512, "quellen/zeichen.svg", "assets/img/qualequity-zeichen-512.png"),
    (640, 615, "quellen/logo.svg", "assets/img/qualequity-logo.png"),
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def start_server():
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def wait_for_fonts(page):
    page.evaluate("document.fonts.ready.then(() => true)")


def main():
    httpd = start_server()
    base = f"http://127.0.0.1:{httpd.server_port}"
    exe = os.environ.get("CHROMIUM_PATH")
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"executable_path": exe} if exe else {}))

        # 1) Selbstcheck als PDF (Text bleibt durchsuchbar, Links sind klickbar)
        page = browser.new_page()
        page.goto(f"{base}/quellen/selbstcheck.html", wait_until="networkidle")
        wait_for_fonts(page)
        pdf_path = ROOT / "assets" / "qualequity-selbstcheck.pdf"
        page.pdf(path=str(pdf_path), format="A4", print_background=True,
                 prefer_css_page_size=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        page.close()
        try:  # Metadaten ergänzen, falls PyMuPDF installiert ist (pip install pymupdf)
            import pymupdf as fitz
            doc = fitz.open(str(pdf_path))
            doc.set_metadata({
                "title": "5-Punkte-Selbstcheck – Ist Ihr Managementsystem auditfähig?",
                "author": "Qualequity – Christian Getz",
                "subject": "Selbstcheck für Qualitäts-, Umwelt- und Energiemanagementsysteme",
                "keywords": "ISO 9001, ISO 14001, ISO 50001, Auditvorbereitung, Selbstcheck",
                "creator": "Qualequity",
                "producer": "Qualequity",
            })
            doc.save(str(pdf_path) + ".tmp", garbage=3, deflate=True)
            doc.close()
            os.replace(str(pdf_path) + ".tmp", pdf_path)
        except ImportError:
            pass

        # 2) Vorschaubild für soziale Netzwerke / Messenger
        page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        page.goto(f"{base}/quellen/og-image.html", wait_until="networkidle")
        wait_for_fonts(page)
        page.screenshot(path=str(ROOT / "og-image.png"))
        page.close()

        # 3) Icons
        (ROOT / "assets" / "img").mkdir(parents=True, exist_ok=True)
        for w, h, src, out in ICONS:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.set_content(f'<html><body style="margin:0;background:transparent">'
                             f'<img src="{base}/{src}" width="{w}" height="{h}" style="display:block"></body></html>')
            page.wait_for_load_state("networkidle")
            page.screenshot(path=str(ROOT / out), omit_background=True)
            page.close()

        browser.close()
    httpd.shutdown()
    print("Fertig:", pdf_path.relative_to(ROOT), "og-image.png", ", ".join(o for *_, o in ICONS))


if __name__ == "__main__":
    main()
