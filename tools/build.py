"""Generates every HTML page, sitemap.xml and manifest from tools/content.py.

Run from the project root:  python tools/build.py
"""
import hashlib, json, os, sys
from html import escape as E

sys.path.insert(0, os.path.dirname(__file__))
import content as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = json.load(open(os.path.join(ROOT, "tools", "images.json")))
TODAY = "2026-12-06"


def ver(path):
    return hashlib.md5(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]


CSS_V, JS_V = ver("assets/css/site.css"), ver("assets/js/site.js")

# ---------------------------------------------------------------- icons (Lucide, ISC)
_P = {
    "arrow": '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
    "right": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "phone": '<path d="M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"/>',
    "mail": '<path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"/><rect x="2" y="4" width="20" height="16" rx="2"/>',
    "pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "list": '<path d="M13 5h8"/><path d="M13 12h8"/><path d="M13 19h8"/><path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/>',
    "paint": '<rect width="16" height="6" x="2" y="2" rx="2"/><path d="M10 16v-2a2 2 0 0 1 2-2h8a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"/><rect width="4" height="6" x="8" y="16" rx="1"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.106-3.105c.32-.322.863-.22.983.218a6 6 0 0 1-8.259 7.057l-7.91 7.91a1 1 0 0 1-2.999-3l7.91-7.91a6 6 0 0 1 7.057-8.259c.438.12.54.662.219.984z"/>',
    "home": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "route": '<path d="M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H15"/><circle cx="18" cy="19" r="3"/><circle cx="6" cy="5" r="3"/>',
    "bolt": '<path d="M15.914 4a1.5 1.5 0 0 0-2.474-1.561l-9 9A1.5 1.5 0 0 0 5.5 14h4.002a.5.5 0 0 1 .471.666L8.086 20a1.5 1.5 0 0 0 2.475 1.56l9-9A1.5 1.5 0 0 0 18.5 10h-3.997a.5.5 0 0 1-.472-.667z"/>',
    "hammer": '<path d="m15 12-8.373 8.373a1 1 0 1 1-3-3L12 9"/><path d="m18 15 4-4"/><path d="m21.5 11.5-1.914-1.914A2 2 0 0 1 19 8.172V7l-2.26-2.26a6 6 0 0 0-4.202-1.756L9 2.96l.92.82A6.18 6.18 0 0 1 12 8.4V10l2 2h1.172a2 2 0 0 1 1.414.586L18.5 14.5"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><path d="M16 3.128a4 4 0 0 1 0 7.744"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><circle cx="9" cy="7" r="4"/>',
    "building": '<path d="M10 12h4"/><path d="M10 8h4"/><path d="M14 21v-3a2 2 0 0 0-4 0v3"/><path d="M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2"/><path d="M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "prev": '<path d="m15 18-6-6 6-6"/>',
    "next": '<path d="m9 18 6-6-6-6"/>',
    "send": '<path d="M14.536 21.686a.5.5 0 0 0 .937-.024l6.5-19a.496.496 0 0 0-.635-.635l-19 6.5a.5.5 0 0 0-.024.937l7.93 3.18a2 2 0 0 1 1.112 1.11z"/><path d="m21.854 2.147-10.94 10.939"/>',
}
WA_PATH = '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/>'
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 0l2.2 8.6L22.4 4l-4.6 8 8.2 2.2-8.6 2.2 4.6 8-8.2-4.6L12 24l-2.2-8.6L1.6 20l4.6-8L0 12l8.6-2.2L4 1.6l8 4.6z" transform="scale(.92) translate(1 1)"/></svg>'


def ic(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{_P[name]}</svg>'


def wa_icon(cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">{WA_PATH}</svg>'


def btn(href, text, kind="", icon="arrow", attrs="", magnetic=False):
    k = f" btn--{kind}" if kind else ""
    m = " data-magnetic" if magnetic else ""
    i = wa_icon() if icon == "wa" else ic(icon)
    return f'<a class="btn{k}" href="{href}"{attrs}{m}><span class="btn__t">{text}</span><span class="btn__i">{i}</span></a>'


def wa_btn(text="WhatsApp us", kind="wa"):
    return btn(C.WA, text, kind, "wa", ' target="_blank" rel="noopener"')


# ---------------------------------------------------------------- responsive images
def pic(slug, alt, sizes, cls="", loading="lazy", priority=False, extra=""):
    m = IMG[slug]
    ws = m["widths"]
    srcset = lambda ext: ", ".join(f"assets/img/{slug}-{w}.{ext} {w}w" for w in ws)
    attrs = 'fetchpriority="high" decoding="async"' if priority else f'loading="{loading}" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/avif" srcset="{srcset("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{sizes}">'
            f'<img{c} src="assets/img/{slug}.jpg" width="{m["w"]}" height="{m["h"]}" alt="{E(alt)}" {attrs}{extra}></picture>')


def largest(slug, ext="webp"):
    return f"assets/img/{slug}-{IMG[slug]['widths'][-1]}.{ext}"


def abs_img(slug):
    return f"{C.SITE}/assets/img/{slug}.jpg"


# ---------------------------------------------------------------- structured data
ORG_ID = f"{C.SITE}/#organization"
SITE_ID = f"{C.SITE}/#website"


def org_schema():
    return {
        "@type": "GeneralContractor",
        "@id": ORG_ID,
        "name": C.NAME,
        "alternateName": ["The Faiv Gran", "Faivgran Construction", "TFG Construction"],
        "url": C.SITE + "/",
        "logo": {"@type": "ImageObject", "url": f"{C.SITE}/assets/img/logo-dark.png", "width": IMG["logo"]["w"], "height": IMG["logo"]["h"]},
        "image": f"{C.SITE}/assets/img/og-image.jpg",
        "description": "Construction company in Nairobi, Kenya offering site analysis and planning, project management, interior and exterior design, plumbing, roofing, civil, electrical and steel fabrication works.",
        "slogan": C.TAGLINE,
        "telephone": C.PHONE,
        "address": {"@type": "PostalAddress", "addressLocality": "Nairobi", "addressRegion": "Nairobi County", "addressCountry": "KE"},
        "areaServed": [{"@type": "City", "name": "Nairobi"}, {"@type": "Country", "name": "Kenya"}],
        "contactPoint": {"@type": "ContactPoint", "telephone": C.PHONE, "contactType": "customer service", "areaServed": "KE", "availableLanguage": ["English"]},
        "knowsAbout": [s["title"] for s in C.SERVICES] + ["Gypsum ceilings", "Kitchen cabinets", "Fitted wardrobes", "Renovations", "Warehouse fit-outs"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Construction services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["title"], "description": s["short"], "url": f"{C.SITE}/services.html#{s['slug']}"}} for s in C.SERVICES]},
    }


def website_schema():
    return {"@type": "WebSite", "@id": SITE_ID, "url": C.SITE + "/", "name": C.NAME, "publisher": {"@id": ORG_ID}, "inLanguage": "en"}


def crumbs_schema(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": C.SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{C.SITE}/{path}"}]}


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def page_schema(kind, path, title, desc):
    return {"@type": kind, "@id": f"{C.SITE}/{path}#webpage", "url": f"{C.SITE}/{path}", "name": title, "description": desc,
            "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en"}


def ld(*items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(items)}, ensure_ascii=False, separators=(",", ":")) + "</script>"


# ---------------------------------------------------------------- page shell
NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"), ("gallery.html", "Projects"), ("blog.html", "Insights"), ("contact.html", "Contact")]


def head(path, title, desc, schema, preload_img=None, og_img="og-image.jpg", error_page=False):
    url = f"{C.SITE}/{'' if path == 'index.html' else path}"
    pre = ""
    if error_page:
        # Served for any missing URL (even /a/b/c), so resolve assets from the site root
        pre = '<base href="/">\n'
    if preload_img:
        slug, sizes = preload_img
        ws = IMG[slug]["widths"]
        pre += f'<link rel="preload" as="image" type="image/avif" imagesrcset="{", ".join(f"assets/img/{slug}-{w}.avif {w}w" for w in ws)}" imagesizes="{sizes}" fetchpriority="high">\n'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if error_page else f'<link rel="canonical" href="{url}">{chr(10)}<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'}
<meta name="theme-color" content="#0F2F3F">
<meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="KE-110">
<meta name="geo.placename" content="Nairobi">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_KE">
<meta property="og:site_name" content="{E(C.NAME)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITE}/assets/img/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(C.NAME)} — construction and interior design in Nairobi">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{C.SITE}/assets/img/{og_img}">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="assets/img/favicon-96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preload" href="assets/fonts/manrope-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/instrument-serif-italic.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="assets/css/site.css?v={CSS_V}">
<script src="assets/js/site.js?v={JS_V}" defer></script>
<script type="speculationrules">{{"prerender":[{{"source":"document","where":{{"and":[{{"href_matches":"/*.html"}},{{"not":{{"selector_matches":"[target=_blank]"}}}}]}},"eagerness":"moderate"}}]}}</script>
{ld(*schema) if schema else ""}
<script>try{{if(!sessionStorage.getItem("fg-intro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches){{document.documentElement.classList.add("intro-on");sessionStorage.setItem("fg-intro","1")}}}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{intro()}'''


def intro():
    """Branded curtain shown once per visit (see the inline script in <head>)."""
    lw = round(IMG["logo"]["w"] * 64 / IMG["logo"]["h"])
    return (f'<div class="intro" aria-hidden="true"><div class="intro__inner">'
            f'<div class="intro__logo"><img src="assets/img/logo-light.webp" width="{lw}" height="64" alt=""></div>'
            f'<span class="intro__bar"></span><p class="intro__txt">{C.TAGLINE}</p></div></div>\n')


def logo_imgs(cls_extra=""):
    lw = round(IMG["logo"]["w"] * 44 / IMG["logo"]["h"])
    return (f'<img class="logo-light" src="assets/img/logo-light.webp" width="{lw}" height="44" alt="{E(C.NAME)}">'
            f'<img class="logo-dark" src="assets/img/logo-dark.webp" width="{lw}" height="44" alt="" aria-hidden="true">')


def header(active):
    links = "".join(
        f'<li><a class="nav__link" href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<header class="header">
<div class="wrap header__bar">
<a class="brand" href="index.html" aria-label="{E(C.NAME)} — home">{logo_imgs()}</a>
<nav class="nav" id="site-nav" aria-label="Main">
<ul class="nav__list">{links}</ul>
<div class="nav__extra">{btn("contact.html", "Free site visit &amp; quote", "red")}{wa_btn()}</div>
</nav>
<div class="header__cta">
<a class="header__phone" href="tel:{C.PHONE}" aria-label="Call {C.PHONE_DISPLAY}">{ic("phone")}<span>{C.PHONE_DISPLAY}</span></a>
{btn("contact.html", "Free quote", "sm")}
</div>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="menu-btn__txt">Menu</span><span class="menu-btn__lines" aria-hidden="true"></span></button>
</div>
</header>
'''


def footer():
    lw = round(IMG["logo"]["w"] * 46 / IMG["logo"]["h"])
    svc = "".join(f'<li><a href="services.html#{s["slug"]}">{E(s["title"])}</a></li>' for s in C.SERVICES[2:8])
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''<footer class="footer">
<div class="wrap footer__grid">
<div class="footer__brand">
<img src="assets/img/logo-light.webp" width="{lw}" height="46" alt="{E(C.NAME)}" loading="lazy">
<p>We build more than structures — we create lasting value, safety and pride for Kenyan families, businesses and communities.</p>
<p class="clock" data-clock>Nairobi, Kenya</p>
</div>
<div><h3>Explore</h3><ul>{nav}</ul></div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div class="footer__contact"><h3>Get in touch</h3><ul>
<li><a href="{C.WA}" target="_blank" rel="noopener">{wa_icon()}WhatsApp {C.PHONE_DISPLAY}</a></li>
<li><a href="tel:{C.PHONE}">{ic("phone")}Call {C.PHONE_DISPLAY}</a></li>
<li><a href="contact.html">{ic("mail")}Send us a message</a></li>
<li><span style="display:inline-flex;gap:10px;align-items:center">{ic("pin")}Nairobi &amp; across Kenya</span></li>
</ul></div>
</div>
<div class="wrap footer__bottom">
<p>&copy; <span data-year>2026</span> {E(C.NAME)}</p>
<p>{C.TAGLINE}</p>
<p><a href="#main">Back to top &uarr;</a></p>
</div>
<div class="footer__word" aria-hidden="true" data-reveal><span>Faiv</span> <em>Gran</em></div>
</footer>
<a class="fab" href="{C.WA}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{wa_icon("")}<span>Chat on WhatsApp</span></a>
</body>
</html>
'''


def page_hero(crumb, h1, text, slug, alt=""):
    return f'''<section class="page-hero">
<div class="page-hero__media">{pic(slug, alt, "100vw", priority=True)}</div>
<div class="wrap page-hero__body">
<ol class="crumbs"><li><a href="index.html">Home</a></li><li aria-current="page">{crumb}</li></ol>
<div class="page-hero__row">
<h1 data-fade>{h1}</h1>
<p data-fade style="--d:200ms">{text}</p>
</div>
</div>
</section>
'''


# ---------------------------------------------------------------- shared sections
def blueprint(cls="bp"):
    """Line drawing of a building site (two blocks + tower crane) that draws itself on scroll."""
    paths = [
        "M0 470H600",                                   # ground
        "M110 470V150H300V470",                         # tower block
        "M110 190H300M110 230H300M110 270H300M110 310H300M110 350H300M110 390H300M110 430H300",
        "M148 150V470M186 150V470M224 150V470M262 150V470",
        "M300 470V270H420V470",                         # low block
        "M300 310H420M300 350H420M300 390H420M300 430H420",
        "M340 270V470M380 270V470",
        "M480 470V70M500 470V70",                       # crane mast
        "M480 470L500 440L480 410L500 380L480 350L500 320L480 290L500 260L480 230L500 200L480 170L500 140L480 110L500 80",
        "M490 40L480 70M490 40L500 70",                 # crane top
        "M360 78H590M360 90H590",                       # jib
        "M490 40L360 78M490 40L590 78",                 # ties
        "M400 90V210M392 210H408M400 210V222",          # cable + hook
        "M560 90H590V112H560Z",                         # counterweight
        "M110 495H300M110 488V502M300 488V502",         # dimension line
    ]
    body = "".join(f'<path d="{d}" pathLength="1" style="--i:{i}"/>' for i, d in enumerate(paths))
    return (f'<svg class="{cls}" viewBox="0 0 600 520" fill="none" aria-hidden="true" data-draw>{body}'
            f'<text x="205" y="515" text-anchor="middle">24.00 m</text></svg>')


def cta(label="(Next step)"):
    return f'''<section class="cta" aria-labelledby="cta-title">
{blueprint()}
<div class="wrap">
<p class="label on-dark" style="color:var(--slate-2)">{label}</p>
<h2 id="cta-title" data-split>Let&rsquo;s build something <em>exceptional</em> together.</h2>
<div class="cta__row">
<div>
<p>Professional consultation, accurate costing and a site assessment — free and with no obligation.</p>
<div class="cta__links">{wa_btn()}{btn("tel:" + C.PHONE, C.PHONE_DISPLAY, "ghost", "phone")}</div>
</div>
<a class="cta__circle" href="contact.html" data-magnetic><span>{ic("arrow")}Get a free<br>site visit</span></a>
</div>
</div>
</section>
'''


def commitments(n="03", cls=""):
    items = "".join(
        f'<article class="pillar" data-reveal data-spot style="--d:{i * 80}ms"><span class="mono">{i + 1:02d}</span><h3>{E(t)}</h3><p>{E(p)}</p></article>'
        for i, (t, p) in enumerate(C.COMMITMENTS))
    return f'''<section class="section {cls}" aria-labelledby="commit-title">
<div class="wrap">
<div class="head">
<div><p class="label"><span class="n">({n})</span> Our commitment</p>
<h2 class="h2" id="commit-title" data-split>Five promises on <em>every</em> project.</h2></div>
<p class="lead" data-reveal>Whatever the size of the job, these are the standards we hold ourselves to — from the first visit to the final handover.</p>
</div>
<div class="pillars">{items}</div>
</div>
</section>
'''


def why(n="04"):
    icons = ["building", "users", "clock", "shield"]
    items = "".join(
        f'<article class="why__item" data-reveal data-spot style="--d:{(i % 2) * 90}ms"><span class="ic">{ic(icons[i])}</span><div><h3>{E(t)}</h3><p>{E(p)}</p></div></article>'
        for i, (t, p) in enumerate(C.WHY))
    return f'''<section class="section section--ink" id="why-choose-us" aria-labelledby="why-title">
<div class="wrap">
<div class="head">
<div><p class="label"><span class="n">({n})</span> Why choose us</p>
<h2 class="h2" id="why-title" data-split>Built by people who <em>care</em> how it ends.</h2></div>
<p class="lead" data-reveal>Experienced engineers, architects and craftsmen — committed to the timeline, the budget and the details.</p>
</div>
<div class="why">{items}</div>
</div>
</section>
'''


def process(n="05", cls=""):
    steps = "".join(
        f'<li class="step" data-reveal><span class="step__n">{i + 1:02d}</span><div><h3>{E(t)}</h3><p>{E(p)}</p></div></li>'
        for i, (t, p) in enumerate(C.PROCESS))
    return f'''<section class="section {cls}" aria-labelledby="process-title">
<div class="wrap process">
<div class="process__aside">
<p class="label"><span class="n">({n})</span> How we work</p>
<h2 class="h2" id="process-title" data-split>From first call to <em>handover.</em></h2>
<p class="lead" data-reveal>A clear, five-step process — so you always know what happens next, what it costs and when it will be done.</p>
<div data-reveal>{btn("contact.html", "Book a free site visit", "red", magnetic=True)}</div>
</div>
<ol class="steps">{steps}</ol>
</div>
</section>
'''


def faq(n="06", faqs=None, cls="section--bone"):
    faqs = faqs or C.FAQS
    items = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{E(q)}<span class="pm" aria-hidden="true"></span></summary><p>{E(a)}</p></details>'
        for i, (q, a) in enumerate(faqs))
    return f'''<section class="section {cls}" aria-labelledby="faq-title">
<div class="wrap faq">
<div>
<p class="label"><span class="n">({n})</span> FAQ</p>
<h2 class="h2" id="faq-title" data-split>Questions, <em>answered.</em></h2>
<p class="lead" data-reveal style="margin-top:24px">Can&rsquo;t find what you&rsquo;re looking for? <a class="link" href="contact.html">Ask us directly {ic("arrow")}</a></p>
</div>
<div class="faq__list" data-reveal>{items}</div>
</div>
</section>
'''


def before_after(n="05"):
    """Drag-to-compare slider with one tab per before/after pair."""
    tabs, panels = "", ""
    for i, (title, sub, b, a) in enumerate(C.BEFORE_AFTER):
        m = IMG[C.g(a)]
        ratio = m["w"] / m["h"]
        sel = "true" if i == 0 else "false"
        tabs += (f'<button class="ba-tab" type="button" role="tab" id="ba-tab-{i}" aria-controls="ba-{i}" aria-selected="{sel}"{"" if i == 0 else " tabindex=\"-1\""}>'
                 f'<span class="mono">{i + 1:02d}</span><span><b>{E(title)}</b><small>{E(sub)}</small></span></button>')
        sizes = "(max-width:900px) 92vw, 56vw"
        panels += (f'<div class="ba" id="ba-{i}" role="tabpanel" aria-labelledby="ba-tab-{i}" '
                   f'style="--pos:50%;--ar:{m["w"]}/{m["h"]};max-width:calc(74svh * {ratio:.3f})"{"" if i == 0 else " hidden"}>'
                   f'<div class="ba__layer">{pic(C.g(a), "After: " + C.galt(a), sizes)}</div>'
                   f'<div class="ba__layer ba__before">{pic(C.g(b), "Before: " + C.galt(b), sizes)}</div>'
                   f'<input class="ba__range" type="range" min="0" max="100" value="50" step="0.5" aria-label="Compare before and after: {E(title)}">'
                   f'<span class="ba__tag">Before</span><span class="ba__tag ba__tag--after">After</span>'
                   f'<span class="ba__line" aria-hidden="true"><span class="ba__knob">{ic("prev")}{ic("next")}</span></span></div>')
    return f'''<section class="section section--ink ba-section" aria-labelledby="ba-title">
<div class="wrap ba-wrap">
<div class="ba-intro">
<p class="label"><span class="n">({n})</span> Before &amp; after</p>
<h2 class="h2" id="ba-title" data-split>From site to <em>finish.</em></h2>
<p class="lead" data-reveal style="margin-top:24px">Drag the slider to see the same space during construction and after we hand it over — real photos from our projects.</p>
<div class="ba-tabs" role="tablist" aria-label="Before and after projects" data-reveal>{tabs}</div>
</div>
<div class="ba-stage" data-ba data-reveal>{panels}</div>
</div>
</section>
'''


def brief(n="07"):
    """'Plan your project' builder: four quick answers become a WhatsApp brief."""
    def chips(key):
        q, opts = C.BRIEF[key]
        items = "".join(f'<label class="chip"><input type="radio" name="{key}" value="{E(o)}"><span>{E(o)}</span></label>' for o in opts)
        return q, items
    qs = ""
    num = 1
    for key in ("type", "where", "stage", "time"):
        if key == "where":
            qs += (f'<fieldset class="q" data-reveal><legend><span class="mono">{num:02d}</span>Where is the site?</legend>'
                   f'<input class="q__input" type="text" name="where" placeholder="e.g. Karen, Nairobi" autocomplete="address-level2" aria-label="Site location"></fieldset>')
        else:
            q, items = chips(key)
            qs += f'<fieldset class="q" data-reveal><legend><span class="mono">{num:02d}</span>{E(q)}</legend><div class="chips">{items}</div></fieldset>'
        num += 1
    return f'''<section class="section section--bone" id="plan" aria-labelledby="plan-title">
<div class="wrap brief" data-brief>
<div class="brief__aside">
<p class="label"><span class="n">({n})</span> Plan your project</p>
<h2 class="h2" id="plan-title" data-split>Your brief in <em>30 seconds.</em></h2>
<p class="lead" data-reveal style="margin:24px 0 32px">Answer four quick questions and send us a clear project brief on WhatsApp — we&rsquo;ll reply to arrange your free site visit.</p>
<div class="brief__card" data-reveal>
<div class="brief__top"><span class="mono">Your brief</span><span class="brief__count"><b data-brief-count>0</b>/4</span></div>
<div class="brief__bar"><span data-brief-bar></span></div>
<ul class="brief__lines">
<li><span>Project</span><b data-brief-field="type">—</b></li>
<li><span>Location</span><b data-brief-field="where">—</b></li>
<li><span>Stage</span><b data-brief-field="stage">—</b></li>
<li><span>Start</span><b data-brief-field="time">—</b></li>
</ul>
<div class="brief__actions">{btn(C.WA, "Send brief on WhatsApp", "wa", "wa", ' target="_blank" rel="noopener" data-brief-send')}
<a class="link" href="contact.html">Prefer email? Use the form {ic("arrow")}</a></div>
</div>
</div>
<form class="brief__form" onsubmit="return false" aria-label="Project brief">{qs}</form>
</div>
</section>
'''


def split_caption(cap):
    t, _, loc = cap.rpartition(" – ")
    return (t, loc) if t else (cap, "")


# ---------------------------------------------------------------- pages
def page_index():
    title = "Construction Company in Nairobi, Kenya | The Faiv Gran"
    desc = "Nairobi construction company for building, roofing, plumbing, electrical, civil works and interior & exterior design. Transparent pricing. Free site visit & quote."
    schema = [org_schema(), website_schema(), page_schema("WebPage", "", title, desc), faq_schema(C.FAQS)]
    hero_sizes = "100vw"
    out = head("index.html", title, desc, schema, preload_img=(C.HERO, hero_sizes)) + header("index.html")
    facts = [("Free site visit &amp; quote", "01"), ("Transparent pricing, no hidden costs", "02"), ("Structural integrity &amp; safety first", "03")]
    facts_html = "".join(f'<li><span class="mono">{n}</span>{t}</li>' for t, n in facts)
    marquee_items = [("St Francis of Assisi washrooms", "Ngara"), ("Structural steel fixing", "Uthiru"), ("Kitchens &amp; wardrobes", "Karen"),
                     ("Acoustic ceilings &amp; painting", "Umoja"), ("Hilal Residence gypsum ceiling", "Parklands"), ("Renovation works", "Ngong"), ("Roofing &amp; mild steel", "Loresho")]
    mq = "".join(f'<span class="marquee__item">{t}<small>{l}</small>{STAR}</span>' for t, l in marquee_items)
    svc_rows = ""
    floats = ""
    for i, s in enumerate(C.SERVICES):
        slug = C.g(s["img"])
        svc_rows += (f'<li class="svc-row"><a href="services.html#{s["slug"]}">'
                     f'<span class="mono">({i + 1:02d})</span>'
                     f'<span class="svc-row__thumb">{pic(slug, "", "72px")}</span>'
                     f'<h3>{E(s["title"])}</h3><p>{E(s["short"])}</p>'
                     f'<span class="svc-row__go">{ic("arrow")}</span></a></li>')
        fw = next((w for w in IMG[slug]["widths"] if w >= 600), IMG[slug]["widths"][-1])
        floats += f'<img data-src="assets/img/{slug}-{fw}.webp" alt="" decoding="async">'
    works = ""
    sizes = ["(max-width:860px) 100vw, 58vw", "(max-width:860px) 50vw, 33vw", "(max-width:860px) 50vw, 33vw", "(max-width:860px) 50vw, 33vw",
             "(max-width:860px) 50vw, 25vw", "(max-width:860px) 50vw, 33vw", "(max-width:860px) 100vw, 50vw"]
    for i, n in enumerate(C.FEATURED):
        cap = next(r[4] for r in C.GALLERY if r[0] == n)
        t, loc = split_caption(cap)
        works += (f'<a class="work" href="gallery.html" data-cursor="View">'
                  f'<div class="work__img reveal-img">{pic(C.g(n), C.galt(n), sizes[i])}</div>'
                  f'<figcaption><h3>{E(t)}</h3><span class="mono">{E(loc)}</span></figcaption></a>')
    out += f'''<main id="main">
<section class="hero">
<div class="hero__media">{pic(C.HERO, "", hero_sizes, priority=True)}</div>
<div class="wrap hero__body">
<p class="label" data-fade>General contractors &mdash; Nairobi, Kenya<span class="coords">1&deg;17&prime;S &nbsp;36&deg;49&prime;E</span></p>
<h1 class="display" data-fade style="--d:120ms">Construction &amp; interior design, <em>crafted to last.</em></h1>
<div class="hero__foot">
<div data-fade style="--d:320ms">
<p class="hero__text">From structural works and roofing to kitchens, ceilings and finishes — one accountable team that plans, builds and delivers on time, with transparent pricing.</p>
<div class="btns">{btn("contact.html", "Request free site visit", "red", magnetic=True)}{btn("gallery.html", "See our projects", "ghost")}</div>
</div>
<ul class="hero__facts" data-fade style="--d:480ms">{facts_html}</ul>
</div>
</div>
<a class="hero__scroll" href="#intro">Scroll</a>
</section>

<section class="section" id="intro" aria-labelledby="intro-title">
<div class="wrap">
<p class="label"><span class="n">(01)</span> Who we are</p>
<h2 class="sr-only" id="intro-title">About The Faiv Gran Construction Ltd</h2>
<p class="statement" data-fill>We build more than structures — we create <em>lasting value, safety and pride</em> for Kenyan families, businesses and communities.</p>
<div class="about-row">
<div class="work__img reveal-img" style="aspect-ratio:4/3">{pic(C.g(9), C.galt(9), "(max-width:860px) 100vw, 50vw")}</div>
<div class="about-row__text" data-reveal>
<p>At <strong>{E(C.NAME)}</strong>, construction is more than building structures. It is about crafting spaces that enhance lives through innovative solutions, sustainable practices and respect for the environment.</p>
<p>Our experienced professionals and craftsmen turn your vision into reality — with attention to detail and a collaborative approach from concept to completion.</p>
<div class="stat-row" style="margin:36px 0 36px">
<div class="stat"><b data-count="8">8</b><span>core construction &amp; design services</span></div>
<div class="stat"><b data-count="7" data-suffix="+">7+</b><span>Nairobi neighbourhoods built in</span></div>
<div class="stat"><b>Free</b><span>site visit &amp; itemised quote</span></div>
</div>
<a class="link" href="about.html">More about us {ic("arrow")}</a>
</div>
</div>
</div>
</section>

<div class="marquee" aria-label="Recent projects"><div class="marquee__track"><div class="marquee__group">{mq}</div><div class="marquee__group" aria-hidden="true">{mq}</div></div></div>

<section class="section section--ink" aria-labelledby="svc-title">
<div class="wrap">
<div class="head">
<div><p class="label"><span class="n">(02)</span> What we do</p>
<h2 class="h2" id="svc-title" data-split>Every trade, <em>one</em> accountable team.</h2></div>
<p class="lead" data-reveal>From the first site survey to the final finish, one team plans, builds and manages your project — so nothing falls between the cracks.</p>
</div>
<ul class="svc-list" data-svc-list>{svc_rows}</ul>
<div class="svc-float" aria-hidden="true">{floats}</div>
</div>
</section>

{commitments("03")}

<section class="section section--bone" aria-labelledby="proj-title">
<div class="wrap">
<div class="head">
<div><p class="label"><span class="n">(04)</span> Selected work</p>
<h2 class="h2" id="proj-title" data-split>Projects that <em>define</em> us.</h2></div>
<p class="lead" data-reveal>Churches, apartments, homes and warehouses across Nairobi. <a class="link" href="gallery.html">View all {len(C.GALLERY)} photos {ic("arrow")}</a></p>
</div>
<div class="works">{works}</div>
</div>
</section>

{before_after("05")}
{process("06")}
{brief("07")}
{faq("08", cls="")}
</main>
{cta()}
'''
    return out + footer()


def page_about():
    title = "About Us — Builders in Nairobi | The Faiv Gran Construction"
    desc = "Meet The Faiv Gran Construction Ltd: experienced engineers, architects and craftsmen in Nairobi building homes, churches, apartments and commercial spaces that last."
    schema = [org_schema(), website_schema(), page_schema("AboutPage", "about.html", title, desc), crumbs_schema("About", "about.html")]
    out = head("about.html", title, desc, schema, preload_img=(C.g(57), "100vw")) + header("about.html")
    out += '<main id="main">\n' + page_hero("About", "More than <em>structures.</em>",
                                           "We craft spaces that enhance lives — through innovative solutions, sustainable practices and respect for the environment.", C.g(57))
    out += f'''<section class="section" aria-labelledby="story-title">
<div class="wrap story">
<div class="story__text">
<p class="label"><span class="n">(01)</span> Our story</p>
<h2 class="sr-only" id="story-title">Welcome to our company</h2>
<p class="big" data-split>Construction is about <em>crafting spaces</em> that enhance lives.</p>
<div data-reveal>
<p>At <strong>{E(C.NAME)}</strong>, we believe that construction is more than just building structures. It is about crafting spaces that enhance lives through innovative solutions, sustainable practices, and respect for the environment.</p>
<p>Our team consists of experienced professionals and craftsmen who are dedicated to turning your vision into reality. We pride ourselves on our attention to detail and collaborative approach. Every project is a partnership, and we work closely with our clients to ensure their needs are met from concept to completion.</p>
<div class="btns" style="margin-top:36px">{btn("contact.html", "Request free site visit", "red", magnetic=True)}{btn("gallery.html", "See our projects", "ghost")}</div>
</div>
</div>
<div class="story__media" data-reveal style="--d:120ms">
{pic("faivgran-site-engineer", "The Faiv Gran Construction site engineer in a branded safety vest and helmet", "(max-width:860px) 90vw, 45vw")}
<span class="story__badge"><i>{ic("check")}</i>Free site visit &amp; quote</span>
</div>
</div>
</section>
{commitments("02", "section--bone")}
{why("03")}
{process("04")}
</main>
{cta()}
'''
    return out + footer()


def page_services():
    title = "Construction & Interior Services in Nairobi | The Faiv Gran"
    desc = "Site analysis, project management, interior & exterior design, plumbing, roofing, civil, electrical works and steel fabrication in Nairobi. Free site visit & quote."
    svc_schema = [{"@type": "Service", "@id": f"{C.SITE}/services.html#{s['slug']}", "name": s["title"], "description": s["long"],
                   "serviceType": s["title"], "provider": {"@id": ORG_ID}, "areaServed": {"@type": "City", "name": "Nairobi"},
                   "image": abs_img(C.g(s["img"]))} for s in C.SERVICES]
    svc_faqs = [C.FAQS[0], C.FAQS[2], C.FAQS[3], C.FAQS[4]]
    schema = [org_schema(), website_schema(), page_schema("CollectionPage", "services.html", title, desc), crumbs_schema("Services", "services.html"), *svc_schema, faq_schema(svc_faqs)]
    out = head("services.html", title, desc, schema, preload_img=(C.g(20), "100vw")) + header("services.html")
    out += '<main id="main">\n' + page_hero("Services", "Every trade, <em>one team.</em>",
                                           "Site analysis, project management, design, plumbing, roofing, civil, electrical and steel works — planned and delivered by one accountable team.", C.g(20))
    rows = ""
    for i, s in enumerate(C.SERVICES):
        ticks = "".join(f"<li>{E(t)}</li>" for t in s["items"])
        rows += f'''<article class="svc-detail" id="{s["slug"]}">
<div class="svc-detail__img reveal-img">{pic(C.g(s["img"]), C.galt(s["img"]), "(max-width:860px) 100vw, 50vw")}</div>
<div data-reveal>
<span class="svc-detail__n">{i + 1:02d}</span>
<h2>{E(s["title"])}</h2>
<p>{E(s["long"])}</p>
<ul class="ticks">{ticks}</ul>
<a class="link" href="contact.html?service={s["slug"]}">Get a quote for {E(s["title"].lower())} {ic("arrow")}</a>
</div>
</article>
'''
    out += f'''<section class="section" id="our-services" aria-label="Our services">
<div class="wrap">{rows}</div>
</section>
{why("02")}
{faq("03", svc_faqs)}
</main>
{cta()}
'''
    return out + footer()


def page_gallery():
    title = "Our Projects in Nairobi — Photo Gallery | The Faiv Gran"
    desc = f"{len(C.GALLERY)} photos of our work across Nairobi: structural and civil works, steel roofing, fitted kitchens and wardrobes, gypsum ceilings and warehouse fit-outs."
    imgs = [{"@type": "ImageObject", "contentUrl": abs_img(C.g(n)), "name": alt, "creator": {"@id": ORG_ID}} for n, _, alt, _, _ in C.GALLERY]
    schema = [org_schema(), website_schema(),
              {**page_schema("CollectionPage", "gallery.html", title, desc), "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": abs_img(C.g(3))}},
              crumbs_schema("Projects", "gallery.html"),
              {"@type": "ImageGallery", "name": "The Faiv Gran Construction project photos", "url": f"{C.SITE}/gallery.html", "associatedMedia": imgs}]
    out = head("gallery.html", title, desc, schema, preload_img=(C.g(41), "100vw")) + header("gallery.html")
    out += '<main id="main">\n' + page_hero("Projects", "Our <em>projects.</em>",
                                           f"{len(C.GALLERY)} photos from sites across Nairobi — structural and civil works, roofing and steel, interiors and commercial fit-outs.", C.g(41))
    counts = {k: sum(1 for r in C.GALLERY if r[3] == k) for k in C.CATS}
    filters = f'<button class="filter" type="button" data-filter="all" aria-pressed="true">All<sup>{len(C.GALLERY)}</sup></button>'
    filters += "".join(f'<button class="filter" type="button" data-filter="{k}" aria-pressed="false">{E(v)}<sup>{counts[k]}</sup></button>' for k, v in C.CATS.items())
    # Show finished, striking work first, then the rest in order
    order = [3, 61, 40, 9, 62, 14, 45, 55, 7, 27, 29, 41, 10, 53, 31, 52] + [r[0] for r in C.GALLERY]
    seen, tiles = set(), ""
    for n in order:
        if n in seen:
            continue
        seen.add(n)
        row = next(r for r in C.GALLERY if r[0] == n)
        slug = C.g(n)
        tiles += (f'<button type="button" class="tile" data-cat="{row[3]}" data-full="{largest(slug)}" aria-label="Enlarge: {E(row[2])}">'
                  f'{pic(slug, row[2], "(max-width:620px) 46vw, (max-width:1100px) 31vw, 300px")}'
                  f'<span class="tile__cap"><span class="mono">{E(C.CATS[row[3]])}</span>{E(row[4] or row[2])}</span></button>')
    out += f'''<section class="section section--tight">
<div class="wrap">
<div class="filters" role="group" aria-label="Filter projects">{filters}</div>
<div class="masonry" data-gallery>{tiles}</div>
</div>
</section>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true">
<div class="lb-top"><span class="lb-count">01 / {len(C.GALLERY)}</span><button class="lb-btn lb-close" type="button" aria-label="Close">{ic("x")}</button></div>
<div class="lb-stage"><img src="" alt=""></div>
<div class="lb-bottom"><p class="lb-cap"></p><div class="lb-nav"><button class="lb-btn lb-prev" type="button" aria-label="Previous photo">{ic("prev")}</button><button class="lb-btn lb-next" type="button" aria-label="Next photo">{ic("next")}</button></div></div>
</div>
</main>
{cta()}
'''
    return out + footer()


def page_blog():
    title = "Construction Tips & Advice | The Faiv Gran Construction"
    desc = "Practical construction advice from our Nairobi team: choosing a contractor, permits, budgeting, building materials, site safety, sustainability and maintenance."
    posts_schema = [{"@type": "BlogPosting", "@id": f"{C.SITE}/blog.html#{slug}", "headline": t, "description": ex, "articleBody": body,
                     "image": abs_img(slug), "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "articleSection": cat,
                     "mainEntityOfPage": f"{C.SITE}/blog.html"} for slug, t, cat, ex, body in C.BLOG]
    schema = [org_schema(), website_schema(), page_schema("WebPage", "blog.html", title, desc), crumbs_schema("Insights", "blog.html"),
              {"@type": "Blog", "@id": f"{C.SITE}/blog.html#blog", "name": "The Faiv Gran Construction Insights", "url": f"{C.SITE}/blog.html", "publisher": {"@id": ORG_ID}, "blogPost": posts_schema}]
    out = head("blog.html", title, desc, schema, preload_img=("column-formwork", "100vw")) + header("blog.html")
    out += '<main id="main">\n' + page_hero("Insights", "Insights &amp; <em>advice.</em>",
                                           "Practical guidance on planning, budgeting and building — from our team to you.", "column-formwork")

    def meta(cat, body):
        mins = max(1, round(len(body.split()) / 200))
        return f'<p class="post__meta"><b>{E(cat)}</b><span>{mins} min read</span></p>'

    slug, t, cat, ex, body = C.BLOG[0]
    feature = f'''<article class="post-feature" id="{slug}">
<div class="post__img reveal-img">{pic(slug, t, "(max-width:860px) 100vw, 58vw")}</div>
<div data-reveal>{meta(cat, body)}<h2>{E(t)}</h2><p class="sub">{E(ex)}</p><p>{E(body)}</p></div>
</article>'''
    grid = "".join(
        f'<article class="post" id="{s}" data-reveal style="--d:{(i % 3) * 90}ms"><div class="post__img">{pic(s, tt, "(max-width:600px) 92vw, (max-width:1000px) 46vw, 400px")}</div>'
        f'{meta(c, b)}<h2>{E(tt)}</h2><p class="sub">{E(x)}</p><p>{E(b)}</p></article>'
        for i, (s, tt, c, x, b) in enumerate(C.BLOG[1:]))
    out += f'''<section class="section">
<div class="wrap">{feature}<div class="posts">{grid}</div></div>
</section>
</main>
{cta()}
'''
    return out + footer()


def page_contact():
    title = "Contact Us — Free Site Visit & Quote | The Faiv Gran"
    desc = "Call or WhatsApp +254 713 955 456, or send a message, to book a free site visit and quote with The Faiv Gran Construction Ltd in Nairobi."
    schema = [org_schema(), website_schema(), page_schema("ContactPage", "contact.html", title, desc), crumbs_schema("Contact", "contact.html"), faq_schema(C.FAQS)]
    out = head("contact.html", title, desc, schema, preload_img=(C.g(58), "100vw")) + header("contact.html")
    out += '<main id="main">\n' + page_hero("Contact", "Let&rsquo;s talk about your <em>project.</em>",
                                           "We are here to help. Reach out with any enquiry or project idea — site visits and quotes are free.", C.g(58))
    opts = "".join(f'<option value="{E(s["title"])}" data-slug="{s["slug"]}">{E(s["title"])}</option>' for s in C.SERVICES)
    out += f'''<section class="section">
<div class="wrap contact">
<div>
<p class="label"><span class="n">(01)</span> Get in touch</p>
<h2 class="h2" data-split>Start with a <em>conversation.</em></h2>
<p class="lead" data-reveal style="margin-top:24px">Professional consultation, accurate costing and a site assessment — at no obligation.</p>
<ul class="c-list" data-reveal>
<li><a class="c-item c-item--wa" href="{C.WA}" target="_blank" rel="noopener"><span class="ic">{wa_icon()}</span><span><span class="mono">WhatsApp</span><strong>{C.PHONE_DISPLAY}</strong></span>{ic("arrow", "go")}</a></li>
<li><a class="c-item" href="tel:{C.PHONE}"><span class="ic">{ic("phone")}</span><span><span class="mono">Call us</span><strong>{C.PHONE_DISPLAY}</strong></span>{ic("arrow", "go")}</a></li>
<li><div class="c-item"><span class="ic">{ic("pin")}</span><span><span class="mono">Service area</span><strong>Nairobi &amp; across Kenya</strong></span></div></li>
<li><div class="c-item"><span class="ic">{ic("check")}</span><span><span class="mono">First step</span><strong>Free site visit &amp; quote</strong></span></div></li>
</ul>
</div>
<form class="form" action="contact.php" method="post" data-contact-form data-reveal style="--d:120ms">
<h2>Send us a message</h2>
<p>Tell us a little about your project and we&rsquo;ll get back to you shortly.</p>
<div class="form-row">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
</div>
<div class="form-row">
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-service">Project type</label><select id="f-service" name="service"><option value="">Choose a service</option>{opts}<option value="Other">Something else</option></select></div>
</div>
<div class="field"><label for="f-msg">Your message</label><textarea id="f-msg" name="message" rows="4" required></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<button type="submit" class="btn btn--red"><span class="btn__t">Send message</span><span class="btn__i">{ic("send")}</span></button>
<p class="form-status" role="status" aria-live="polite"></p>
</form>
</div>
</section>
{faq("02")}
</main>
'''
    return out + footer()


# ---------------------------------------------------------------- sitemap & manifest
def sitemap():
    def img(slug, cap):
        return f"<image:image><image:loc>{abs_img(slug)}</image:loc></image:image>"
    pages = {
        "": [C.HERO] + [C.g(n) for n in C.FEATURED],
        "about.html": ["faivgran-site-engineer", C.g(57)],
        "services.html": [C.g(s["img"]) for s in C.SERVICES],
        "gallery.html": [C.g(r[0]) for r in C.GALLERY],
        "blog.html": [b[0] for b in C.BLOG],
        "contact.html": [C.g(58)],
    }
    prio = {"": "1.0", "services.html": "0.9", "contact.html": "0.9", "gallery.html": "0.8", "about.html": "0.7", "blog.html": "0.6"}
    body = "".join(
        f"<url><loc>{C.SITE}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{prio[p]}</priority>" + "".join(img(s, "") for s in imgs) + "</url>\n"
        for p, imgs in pages.items())
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + body + "</urlset>\n")


def manifest():
    return json.dumps({
        "name": C.NAME, "short_name": "Faiv Gran", "description": "Construction & interior design in Nairobi, Kenya",
        "start_url": "/", "display": "standalone", "background_color": "#FAF8F4", "theme_color": "#0F2F3F",
        "icons": [{"src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "assets/img/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=1)


def page_404():
    title = "Page not found | The Faiv Gran Construction"
    desc = "This page doesn't exist. Head back to The Faiv Gran Construction home page or browse our projects."
    out = head("404.html", title, desc, None, error_page=True) + header("")
    out += f'''<main id="main" class="nf">
<div class="wrap nf__grid">
<div>
<p class="label" data-fade>Error 404 &mdash; page not found</p>
<h1 class="nf__code" data-fade>4<em>0</em>4</h1>
<p class="h2 nf__title" data-fade>This page is still <em>under construction.</em></p>
<p class="lead" data-fade style="margin:24px 0 36px">The link may be old or mistyped. Let&rsquo;s get you back on solid ground.</p>
<div class="btns" data-fade>{btn("index.html", "Back to home", "red", magnetic=True)}{btn("gallery.html", "See our projects", "ghost")}</div>
</div>
<div class="nf__art">{blueprint("bp bp--nf")}</div>
</div>
</main>
'''
    return out + footer()


def main():
    pages = {"index.html": page_index, "about.html": page_about, "services.html": page_services,
             "gallery.html": page_gallery, "blog.html": page_blog, "contact.html": page_contact,
             "404.html": page_404}
    for name, fn in pages.items():
        html = fn()
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"{name}: {len(html) / 1024:.1f} KB")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(sitemap())
    with open(os.path.join(ROOT, "manifest.webmanifest"), "w", encoding="utf-8", newline="\n") as f:
        f.write(manifest())
    print("sitemap.xml, manifest.webmanifest written")


if __name__ == "__main__":
    main()
