"""Genera site/: página de venta EN (/) y ES (/es/) con el escáner gratuito por marcador, alta (/alta/, /es/alta/),
documentos del negocio (/negocio/), resumen PDF y enlace al informe de muestra de PP01. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://n02-accesibilidad-ecommerce.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n02-accesibilidad-ecommerce"
CASO = "https://pp01-wcag-auditor.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
CREEM: dict[str, str] = {}
E = html.escape
MARCADOR = "javascript:(function(){var s=document.createElement('script');s.src='" + URL + "/escaner.js?'+Date.now();document.body.appendChild(s);})();"

T = {
    "en": {"path": "/", "other": "/es/", "ol": "Español", "title": "Accessibility audits and fixes for online stores (WCAG 2.2 AA)",
           "desc": "Manual and automated WCAG 2.2 AA audits for Shopify, WooCommerce and WordPress stores in the US and Spain, with code fixes and monitoring. No overlays, no certificates.",
           "skip": "Skip to content", "tag": "Jeiperd Solutions", "reg": "WCAG 2.2 AA · keyboard · screen reader", "foco": "online stores",
           "h1": "WCAG accessibility audit and fixes for online stores", "hero": "Can a blind shopper finish a purchase on your store? Small online stores get sued over web accessibility in the US, and in Spain Ley 11/2023 applies to B2C stores. I test your store the way people with disabilities shop, and fix the code. No overlays and no certificates.",
           "cta": "Try the free check", "cta2": "Book 15 minutes",
           "why_h": "Why now", "why": ["UsableNet counted 5,114 digital accessibility lawsuits in the US in 2025; 1,427 against companies already sued before, and about 64% against companies under US$25M in revenue.",
                                       "The European Accessibility Act applies since June 28, 2025 (in Spain, Ley 11/2023) to B2C e-commerce; micro-enterprises that provide services are exempt.",
                                       "The FTC fined accessiBe US$1M in 2025 for claiming its overlay made sites compliant. An overlay is not a fix."],
           "scan_h": "Free check of one page of YOUR store", "scan_p": "Drag this button to your bookmarks bar, open a page of your own store and click it. It asks you to confirm you own the site or are authorized, then runs axe-core in your browser. Nothing is sent to us.",
           "boton": "Accessibility check", "copiar": "Or copy this into a new bookmark:", "csp": "If your store blocks external scripts, write to us and we'll check it with your written authorization.",
           "case_h": "Before and after, on a demo store", "antes": "Audit report: 40 seeded failures, each with its WCAG criterion and fix.", "despues": "The same store after the fixes: 0 axe violations and fully usable by keyboard.", "case_l": "Full case study and sample reports",
           "how_h": "How I work", "steps": ["Automated testing of every template and interactive state (menus, modals, form errors).", "Manual testing: buying a product with only the keyboard, NVDA and VoiceOver, zoom 200% and 400%, 320 px reflow.", "Bilingual report: every issue with its WCAG criterion, screenshot and code fix, and a prioritized plan.", "Remediation sprint, re-test and optional monthly monitoring."],
           "no_h": "What I don't do", "no": ["Overlays or “accessibility widgets”", "Compliance certificates or legal guarantees", "Testing sites without the owner's written authorization", "Replacing your lawyer if you've been sued: I work with them on the technical side"],
           "price_h": "Prices", "prices": [("US$1,500", "Audit · up to 10 templates"), ("US$3,000", "Audit · up to 25 templates"), ("US$6,000", "Large or bilingual store"), ("US$150/mo", "Monitoring: weekly automated, monthly manual sample, report")],
           "launch": "Launch prices while I collect my first reviews: audit US$400–900, fixes US$800–2,500, monitoring US$149/month.",
           "faq_h": "Questions", "faq": [("Will this make my store “ADA compliant”?", "No one can honestly promise that. You get a dated audit, fixes and a record of the work, which is what reduces risk."), ("Do you work on Shopify themes?", "Yes: Shopify, WooCommerce and WordPress. I work on a copy or staging when possible."),
                                         ("We already got a demand letter.", "Talk to your lawyer first. I can provide the technical audit and fix log, coordinated with them."), ("Do you do Spanish content?", "Yes: alt text, captions and plain language in Spanish, useful for bilingual stores.")],
           "contact_h": "Contact", "onb": "Already a client? Onboarding form", "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/", "other": "/", "ol": "English", "title": "Auditoría y corrección de accesibilidad para tiendas online (WCAG 2.2 AA)",
           "desc": "Auditorías WCAG 2.2 AA manuales y automáticas para tiendas Shopify, WooCommerce y WordPress de EE. UU. y España, con corrección de código y monitoreo. Sin overlays ni certificados.",
           "skip": "Saltar al contenido", "tag": "Jeiperd Solutions", "reg": "WCAG 2.2 AA · teclado · lector de pantalla", "foco": "tiendas online",
           "h1": "Auditoría y corrección de accesibilidad WCAG para tiendas online", "hero": "¿Puede una persona ciega terminar una compra en su tienda? En EE. UU. se demanda a tiendas pequeñas por accesibilidad web, y en España la Ley 11/2023 aplica a las tiendas B2C. Pruebo su tienda como compran las personas con discapacidad y corrijo el código. Sin overlays ni certificados.",
           "cta": "Pruebe la revisión gratuita", "cta2": "Agenda 15 minutos",
           "why_h": "Por qué ahora", "why": ["UsableNet contó 5.114 demandas por accesibilidad digital en EE. UU. en 2025; 1.427 contra empresas ya demandadas y alrededor del 64 % contra empresas de menos de 25 millones de dólares de facturación.",
                                         "La Ley Europea de Accesibilidad aplica desde el 28 de junio de 2025 (en España, Ley 11/2023) al comercio electrónico B2C; las microempresas que prestan servicios están exentas.",
                                         "La FTC multó a accesiBe con 1 millón de dólares en 2025 por afirmar que su overlay hacía cumplir la norma. Un overlay no es un arreglo."],
           "scan_h": "Revisión gratuita de una página de SU tienda", "scan_p": "Arrastre este botón a la barra de marcadores, abra una página de su propia tienda y púlselo. Le pide confirmar que es el dueño o tiene autorización y ejecuta axe-core en su navegador. No nos llega nada.",
           "boton": "Revisión de accesibilidad", "copiar": "O copie esto en un marcador nuevo:", "csp": "Si su tienda bloquea los scripts externos, escríbanos y la revisamos con su autorización por escrito.",
           "case_h": "Antes y después, en una tienda demo", "antes": "Informe de auditoría: 40 fallos sembrados, cada uno con su criterio WCAG y su arreglo.", "despues": "La misma tienda corregida: 0 violaciones de axe y usable entera con teclado.", "case_l": "Caso completo e informes de muestra",
           "how_h": "Cómo trabajo", "steps": ["Pruebas automáticas de cada plantilla y estado interactivo (menús, ventanas, errores de formulario).", "Pruebas manuales: comprar un producto solo con teclado, NVDA y VoiceOver, zoom 200 % y 400 %, reflujo a 320 px.", "Informe bilingüe: cada problema con su criterio WCAG, captura y código del arreglo, y un plan priorizado.", "Sprint de corrección, nueva prueba y monitoreo mensual opcional."],
           "no_h": "Lo que no hago", "no": ["Overlays o «widgets de accesibilidad»", "Certificados de cumplimiento o garantías legales", "Revisar sitios sin la autorización escrita del dueño", "Sustituir a su abogado si ya le demandaron: trabajo con él en la parte técnica"],
           "price_h": "Precios", "prices": [("US$1.500", "Auditoría · hasta 10 plantillas"), ("US$3.000", "Auditoría · hasta 25 plantillas"), ("US$6.000", "Tienda grande o bilingüe"), ("US$150/mes", "Monitoreo: automático semanal, muestreo manual mensual, informe")],
           "launch": "Precios de lanzamiento mientras consigo las primeras reseñas: auditoría US$400–900, corrección US$800–2.500, monitoreo US$149 al mes.",
           "faq_h": "Preguntas", "faq": [("¿Mi tienda quedará «cumpliendo la ADA»?", "Nadie puede prometerlo con honestidad. Recibe una auditoría fechada, los arreglos y el registro del trabajo, que es lo que reduce el riesgo."), ("¿Trabaja con temas de Shopify?", "Sí: Shopify, WooCommerce y WordPress. Trabajo sobre una copia o en staging cuando se puede."),
                                           ("Ya recibimos una carta de demanda.", "Hable primero con su abogado. Puedo aportar la auditoría técnica y el registro de arreglos, coordinado con él."), ("¿Revisa contenido en español?", "Sí: textos alternativos, subtítulos y lenguaje claro en español, útil para tiendas bilingües.")],
           "contact_h": "Contacto", "onb": "¿Ya es cliente? Formulario de alta", "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}
ALTA = {"en": [("url", "Store URL"), ("plataforma", "Platform (Shopify, WooCommerce, WordPress…)"), ("plantillas", "Key templates (home, product, cart, checkout…)"), ("staging", "Staging access (how we'll get it)"), ("fecha", "Deadline"), ("demanda", "Have you received a demand letter or lawsuit? (yes/no, and your lawyer's contact)")],
        "es": [("url", "URL de la tienda"), ("plataforma", "Plataforma (Shopify, WooCommerce, WordPress…)"), ("plantillas", "Plantillas clave (inicio, producto, carrito, pago…)"), ("staging", "Acceso a staging (cómo lo recibimos)"), ("fecha", "Fecha límite"), ("demanda", "¿Ha recibido una carta o demanda? (sí/no y contacto de su abogado)")]}


# Página propia del monitoreo mensual (producto aparte en negocio/creem-links.json). Solo hechos de negocio/CREEM-PRODUCTOS.md,
# negocio/RUNBOOK.md (paso 8), negocio/SOW.md y negocio/DECLARACION-ACCESIBILIDAD.md.
MON = {
    "en": {"path": "/accessibility-monitoring/", "other": "/es/monitoreo-accesibilidad/", "ol": "Español", "enlace": "Accessibility monitoring after the audit: US$150 a month",
           "h1": "Accessibility monitoring for online stores, US$150 a month",
           "hero": "An audit and its fixes describe your store on one date. Then a new theme version, an app, a pop-up or a batch of products arrives, and barriers come back. Monitoring re-tests your store every week with automated tools, checks a sample by hand every month and sends you a report.",
           "cta": "Subscribe for US$150 a month", "cta2": "Book 15 minutes",
           "inc_h": "What's included", "inc": ["A weekly automated re-audit with axe-core", "A monthly manual sample: keyboard only, a screen reader (NVDA or VoiceOver) and zoom", "A report with what changed and what to fix", "A proposed accessibility statement for your store, to adapt and review with your lawyer"],
           "para_h": "Who it is for", "para": ["Stores that already had the audit and fixes and want to keep them from slipping", "Shopify, WooCommerce and WordPress stores that change often: new products, apps, campaigns and theme updates"],
           "reglas_h": "Rules that don't change", "reglas": ["Only URLs you authorize in writing are tested; staging when possible.", "No overlays or accessibility widgets are installed or recommended.", "The report documents findings at a point in time. It is not a legal certification or a promise of compliance.", "If you received a demand letter, your lawyer leads and I provide the technical findings."],
           "precio_h": "Price", "precio": "US$150 a month, paid by card through Creem (merchant of record: it handles tax and invoices).", "pagar": "Subscribe with Creem",
           "audit": "No audit yet? Start with the WCAG audit and fixes", "check": "Free check of one page of your own store",
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/monitoreo-accesibilidad/", "other": "/accessibility-monitoring/", "ol": "English", "enlace": "Monitoreo de accesibilidad después de la auditoría: US$150 al mes",
           "h1": "Monitoreo de accesibilidad para tiendas online, US$150 al mes",
           "hero": "Una auditoría y sus arreglos describen su tienda en una fecha. Después llega una versión nueva del tema, una app, una ventana emergente o un lote de productos, y las barreras vuelven. El monitoreo vuelve a probar su tienda cada semana con herramientas automáticas, revisa a mano una muestra cada mes y le envía un informe.",
           "cta": "Suscríbase por US$150 al mes", "cta2": "Agenda 15 minutos",
           "inc_h": "Qué incluye", "inc": ["Una re-auditoría automática semanal con axe-core", "Un muestreo manual mensual: solo teclado, lector de pantalla (NVDA o VoiceOver) y zoom", "Un informe con lo que cambió y lo que hay que corregir", "Una propuesta de declaración de accesibilidad para su tienda, para adaptarla y revisarla con su abogado"],
           "para_h": "Para quién es", "para": ["Tiendas que ya hicieron la auditoría y los arreglos y no quieren perderlos", "Tiendas Shopify, WooCommerce y WordPress que cambian a menudo: productos nuevos, apps, campañas y actualizaciones del tema"],
           "reglas_h": "Reglas que no cambian", "reglas": ["Solo se prueban las URL que usted autoriza por escrito; en staging cuando se puede.", "No se instalan ni se recomiendan overlays ni widgets de accesibilidad.", "El informe documenta hallazgos en una fecha. No es una certificación legal ni una promesa de cumplimiento.", "Si recibió una carta de demanda, su abogado dirige y yo aporto los hallazgos técnicos."],
           "precio_h": "Precio", "precio": "US$150 al mes, con tarjeta a través de Creem (comercio registrado: se ocupa de impuestos y facturas).", "pagar": "Suscribirse con Creem",
           "audit": "¿Todavía sin auditoría? Empiece por la auditoría WCAG y los arreglos", "check": "Revisión gratuita de una página de su propia tienda",
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


def creem_url(nombre: str) -> str:
    return next(l["url"] for l in json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8")) if l["nombre"] == nombre)


def head(lang, title, desc, path, alt=("/", "/es/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{URL}/tienda-despues.png"><meta name="theme-color" content="#0e0e10"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def page(lang: str) -> str:
    t = T[lang]
    pr = "".join(f'<div class="precio"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in t["prices"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    pago = "".join(f'<a class="cta" href="{E(u)}">{E(n)}</a> ' for n, u in CREEM.items())
    h1 = E(t["h1"]).replace(E(t["foco"]), f'<span class="foco">{E(t["foco"])}</span>')
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": ["US", "ES"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><h1>{h1}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="#escaner">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-why"><h2 id="h-why">{t["why_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["why"])}</ul></section>
<section id="escaner" aria-labelledby="h-scan"><h2 id="h-scan">{t["scan_h"]}</h2><p class="lead">{E(t["scan_p"])}</p>
<div class="marcador"><p><a class="arrastrar" href="{E(MARCADOR)}">{t["boton"]}</a></p><p>{t["copiar"]}<br><code>{E(MARCADOR)}</code></p><p>{E(t["csp"])}</p></div></section>
<section aria-labelledby="h-case"><h2 id="h-case">{t["case_h"]}</h2><div class="par">
<figure><img src="/informe-antes.png" alt="" width="1280" height="900" loading="lazy"><figcaption>{E(t["antes"])}</figcaption></figure>
<figure><img src="/tienda-despues.png" alt="" width="1280" height="900" loading="lazy"><figcaption>{E(t["despues"])}</figcaption></figure></div>
<p><a href="{CASO}{"/es/" if lang == "es" else "/"}">{t["case_l"]}</a></p></section>
<section aria-labelledby="h-how"><h2 id="h-how">{t["how_h"]}</h2><ol>{"".join(f"<li>{E(x)}</li>" for x in t["steps"])}</ol><h3>{t["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="precios">{pr}</div><p>{E(t["launch"])}</p><p><a href="{MON[lang]["path"]}">{E(MON[lang]["enlace"])}</a></p><p>{pago}<a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-contact"><h2 id="h-contact">{t["contact_h"]}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a> · <a href="{"/es/alta/" if lang == "es" else "/alta/"}">{t["onb"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a> · axe-core © Deque Systems (MPL 2.0)</p></footer></body></html>"""


def alta(lang: str) -> str:
    es = lang == "es"
    campos = "".join(f'<label>{E(et)}<input name="{n}" type="text" data-etiqueta="{E(et)}"></label>' for n, et in ALTA[lang])
    tit = "Formulario de alta · accesibilidad" if es else "Onboarding form · accessibility"
    return head(lang, tit, tit, "/es/alta/" if es else "/alta/") + f"""</head><body><main class="wrap"><h1>{tit}</h1>
<p class="lead">{"No se envía nada a ningún servidor: el botón abre un correo con sus respuestas para que lo revise y lo envíe." if es else "Nothing is sent to any server: the button opens an email with your answers for you to review and send."}</p>
<form id="form-alta" class="form-alta">{campos}<button class="cta" type="submit">{"Preparar el correo" if es else "Prepare the email"}</button></form>
<p><a href="{"/es/" if es else "/"}">{"Volver" if es else "Back"}</a></p></main><script src="/alta.js"></script></body></html>"""


def monitoreo(lang: str) -> str:
    t, es = MON[lang], lang == "es"
    pago = creem_url("Accessibility monitoring")
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "url": URL + t["path"], "serviceType": "Website accessibility monitoring",
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": {"@type": "Offer", "price": "150", "priceCurrency": "USD", "url": pago,
                     "priceSpecification": {"@type": "UnitPriceSpecification", "price": "150", "priceCurrency": "USD", "unitCode": "MON"}}}
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    inicio = "/es/" if es else "/"
    return head(lang, t["h1"], t["hero"], t["path"], (MON["en"]["path"], MON["es"]["path"])) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{"Saltar al contenido" if es else "Skip to content"}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{inicio}">Jeiperd Solutions</a><a href="{t["other"]}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="{E(pago)}" rel="noopener">{E(t["cta"])}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-inc"><h2 id="h-inc">{t["inc_h"]}</h2><ul class="note">{li(t["inc"])}</ul></section>
<section aria-labelledby="h-para"><h2 id="h-para">{t["para_h"]}</h2><ul class="note">{li(t["para"])}</ul>
<p><a href="{inicio}">{E(t["audit"])}</a></p><p><a href="{inicio}#escaner">{E(t["check"])}</a></p></section>
<section aria-labelledby="h-reglas"><h2 id="h-reglas">{t["reglas_h"]}</h2><ul class="note">{li(t["reglas"])}</ul></section>
<section id="comprar" aria-labelledby="h-comprar"><h2 id="h-comprar">{t["precio_h"]}</h2><div class="precios"><div class="precio"><b>US$150{"/mes" if es else "/mo"}</b><p>{E(t["precio"])}</p></div></div>
<p><a href="{E(pago)}" rel="noopener">{E(t["pagar"])}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def resumen(lang: str) -> str:
    t = T[lang]
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>@page{{size:A4;margin:14mm}}body{{font:10.5pt/1.5 Segoe UI,Arial,sans-serif;color:#121212}}
h1{{font:700 20pt Segoe UI,sans-serif;margin:0 0 6px}}h2{{font-size:12pt;margin:12px 0 4px;border-bottom:2px solid #121212}}table{{border-collapse:collapse;width:100%}}td{{border:1px solid #d6cfbe;padding:4px 6px}}</style></head><body>
<p>{t["reg"]}</p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p><h2>{t["why_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["why"])}</ul>
<h2>{t["how_h"]}</h2><ol>{"".join(f"<li>{E(x)}</li>" for x in t["steps"])}</ol><h2>{t["no_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul>
<h2>{t["price_h"]}</h2><table>{"".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>" for a, b in t["prices"])}</table><p>{E(t["launch"])}</p>
<p><b>Jeremy López · Jeiperd Solutions</b> · {MAIL} · {CAL} · {URL}</p></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/alta", "alta", "negocio", MON["en"]["path"].strip("/"), MON["es"]["path"].strip("/")):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "escaner.js", "axe.min.js", "axe-es.json", "AXE-LICENSE.txt", "alta.js", "favicon.svg", "vercel.json", "informe-antes.png", "tienda-despues.png"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f in (ROOT / "negocio").iterdir():
        shutil.copy(f, SITE / "negocio" / f.name)
    (SITE / "index.html").write_text(page("en"), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(page("es"), encoding="utf-8")
    (SITE / "alta" / "index.html").write_text(alta("en"), encoding="utf-8")
    (SITE / "es" / "alta" / "index.html").write_text(alta("es"), encoding="utf-8")
    for l in ("en", "es"):
        (SITE / MON[l]["path"].strip("/") / "index.html").write_text(monitoreo(l), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for l in ("en", "es"):
            pg.set_content(resumen(l))
            pg.pdf(path=str(SITE / f"resumen-{l}.pdf"), format="A4", print_background=True)
        b.close()
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /alta/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/", "/es/", MON["en"]["path"], MON["es"]["path"])) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
