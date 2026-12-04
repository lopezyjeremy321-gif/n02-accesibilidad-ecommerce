"""Verificación de N2: axe (WCAG 2.2 AA) en EN, ES y el alta, claro y oscuro; móvil; y prueba REAL del escáner:
se inyecta escaner.js (como el marcador) en la tienda demo «antes» de PP01, un sitio propio, y se comprueba que pide
la confirmación de autorización, ejecuta axe-core y muestra los problemas. Salida: verificacion/sitio.json"""
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TIENDA = ROOT.parent / "pp01-wcag-auditor" / "site"
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)

    def end_headers(self):   # como en Vercel (web/vercel.json): el escáner y su traducción se cargan desde otras webs
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()


def servir(d, port):
    s = ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Q, directory=str(d)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main():
    a, t = servir(ROOT / "site", 4440), servir(TIENDA, 4441)
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in ("/", "/es/", "/es/alta/", "/accessibility-monitoring/", "/es/monitoreo-accesibilidad/"):
                pg.goto(f"http://127.0.0.1:4440{path}")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto("http://127.0.0.1:4440/")
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900}, locale="es-ES")
        pg = ctx.new_page()
        pg.goto("http://127.0.0.1:4441/antes/")
        pg.add_script_tag(url="http://127.0.0.1:4440/escaner.js")
        host = pg.locator("#n02-escaner")
        host.wait_for(state="attached")   # el contenedor no ocupa espacio: el panel está en su shadow DOM
        boton_desactivado = pg.evaluate("document.getElementById('n02-escaner').shadowRoot.getElementById('go').disabled")
        pg.evaluate("(() => { const r = document.getElementById('n02-escaner').shadowRoot; r.getElementById('ok').click(); r.getElementById('go').click(); })()")
        pg.wait_for_function("document.getElementById('n02-escaner').shadowRoot.querySelectorAll('#out li').length > 0", timeout=30000)
        res = pg.evaluate("(() => { const r = document.getElementById('n02-escaner').shadowRoot; return {titulo: r.querySelector('#out h2').textContent, problemas: [...r.querySelectorAll('#out li')].map(x => x.textContent)}; })()")
        pg.screenshot(path=str(shots / "escaner-en-tienda-demo.png"))
        out["escaner_en_tienda_demo"] = {"pide_confirmacion_antes": boton_desactivado, **res}
        m = b.new_context(viewport={"width": 390, "height": 844})
        pg = m.new_page()
        for path in ("/", "/es/", "/accessibility-monitoring/", "/es/monitoreo-accesibilidad/"):
            pg.goto(f"http://127.0.0.1:4440{path}")
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        b.close()
    a.shutdown()
    t.shutdown()
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
