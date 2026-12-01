# -*- coding: utf-8 -*-
"""Static site generator for binhtiencrane.com (vi, en, ko, zh, ja).

  python3 build.py            -> dist/     (production: clean URLs, Leaflet map, Google Maps embeds)
  python3 build.py --preview  -> preview/  (explicit index.html links, no external map tiles)

Content: content.py, content2.py, articles.py (vi/en) + i18n/<lang>.json (ko/zh/ja).
Assets: static/ (copied to dist/assets/), root/ (copied to the site root, e.g. the Google verification file).
"""
import json, os, re, shutil, sys, html
from datetime import date
from PIL import Image
from content import *
from content2 import *
from articles import ARTICLES
import content as _content, content2 as _content2
from i18n_tools import apply as _apply_i18n, fill_slugs as _fill_slugs

PREVIEW = "--preview" in sys.argv
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "preview" if PREVIEW else "dist")
TODAY = date.today().isoformat()
e = html.escape

# ------------------------------------------------------------------ languages
NEW_LANGS = ["ko", "zh", "ja"]
LANGS = ["vi", "en"] + NEW_LANGS
NEWS_LANGS = ["vi", "en"]                     # articles exist only in Vietnamese and English
HREF = {"vi": "vi", "en": "en", "ko": "ko", "zh": "zh-Hans", "ja": "ja"}      # hreflang / html lang
GMAP_HL = {"vi": "vi", "en": "en", "ko": "ko", "zh": "zh-CN", "ja": "ja"}
LOCALE = {"vi": "vi_VN", "en": "en_US", "ko": "ko_KR", "zh": "zh_CN", "ja": "ja_JP"}
LANG_NAME = {"vi": "Tiếng Việt", "en": "English", "ko": "한국어", "zh": "中文", "ja": "日本語"}
CJK = ("zh", "ja")

I18N_MISSING, REFS_TR, PLACES_TR = {}, {}, {}
for _l in NEW_LANGS:
    I18N_MISSING[_l], _tr = _apply_i18n(_l, [_content, _content2], UI)
    REFS_TR[_l], PLACES_TR[_l] = _tr.get("__REFS__", {}), _tr.get("__PLACES__", {})
    _fill_slugs(_l, [_content, _content2])
    ARTICLES[_l] = []
CATNAME = {i["cat"]: i["name"] for i in INDUSTRIES}

# ------------------------------------------------------------------ helpers
DIMS = {}
for f in os.listdir(os.path.join(ROOT, "static/img")):
    if f.endswith(".webp"):
        DIMS[f[:-5]] = Image.open(os.path.join(ROOT, "static/img", f)).size

def path_of(lang, slug):
    return f"{lang}/" + (f"{slug}/" if slug else "")

class Ctx:
    def __init__(self, lang, path):
        self.lang, self.path = lang, path
        self.pre = "../" * path.count("/")
    def u(self, p):                       # internal link to a site path like "vi/lien-he/"
        if PREVIEW and (p.endswith("/") or p == ""):
            p = p + "index.html"
        return self.pre + p
    def a(self, p):                       # asset
        return self.pre + "assets/" + p
    def t(self, k):
        return UI[self.lang][k]

def absu(p): return f"{SITE_URL}/{p}"
def BR(L): return CO["brand"] if L == "vi" else CO["brand_en"]

def trunc(s, n, L):
    """Shorten s to about n Latin characters; CJK text is denser, so it is cut shorter and not at spaces."""
    if L in CJK:
        n = n // 2
        return s if len(s) <= n else s[:n].rstrip("，。、,. ") + "…"
    if L == "ko": n = int(n * 0.6)
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"

def REFN(vi, en, L):
    return vi if L == "vi" else (en if L == "en" else REFS_TR.get(L, {}).get(en, en))

def PL(pl, L):
    if L == "vi": return pl
    if L == "en": return REF_PLACES_EN.get(pl, pl)
    return PLACES_TR.get(L, {}).get(pl, REF_PLACES_EN.get(pl, pl))

def img(c, name, alt, sizes="100vw", cls="", eager=False):
    w, h = DIMS.get(name, (1600, 1200))
    sm = name + "-sm"
    sw = DIMS.get(sm, (720, 540))[0]
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy" decoding="async"'
    c_ = f' class="{cls}"' if cls else ""
    return (f'<img{c_} src="{c.a("img/" + name + ".webp")}" srcset="{c.a("img/" + sm + ".webp")} {sw}w, {c.a("img/" + name + ".webp")} {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {load}>')

def zoom(c, name, alt, sizes="(max-width:900px) 100vw, 40vw"):
    return f'<button type="button" data-full="{c.a("img/" + name + ".webp")}" data-alt="{e(alt)}" aria-label="{e(alt)}">{img(c, name, alt, sizes)}</button>'

def galcls(n, wide=False):
    return "gal" + (" wide" if wide else "") + f" g{min(n, 5)}"

ICON = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "x": '<path d="M6 6l12 12M18 6 6 18"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "truck": '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/><path d="M19 20a3 3 0 0 1-3 2h-3"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
 "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>',
 "yt": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z"/>',
 "pin2": '<circle cx="12" cy="12" r="9"/><path d="M11 8c3-1 6 1 5 4s-4 3-5 1M11 8l-2 11"/>',
 "in": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
}
def ico(n, cls=""):
    return f'<svg{(" class=%s" % cls) if cls else ""} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

def eq_path(lang, q): return path_of(lang, q["slug"][lang])
def page_path(lang, k): return path_of(lang, PAGES[k]["slug"][lang])
def svc_path(lang, s): return path_of(lang, s["slug"][lang])
def proj_path(lang, p): return path_of(lang, p["slug"][lang]) if p.get("detail") else None
def art_path(lang, a): return path_of(lang, a["slug"])
def news_path(lang): return page_path(lang, "news")
def safety_path(lang): return path_of(lang, SAFETY["slug"][lang])
def careers_path(lang): return path_of(lang, CAREERS["slug"][lang])
def area_path(lang, a): return path_of(lang, a["slug"][lang])

ORG_ID = SITE_URL + "/#org"
OG = SITE_URL + "/assets/img/og/"

def org_schema(lang):
    o = {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": ORG_ID,
         "name": CO["legal"][lang], "alternateName": [CO["brand"], CO["brand_en"]], "url": SITE_URL + "/",
         "logo": SITE_URL + "/assets/img/logo-512.png", "image": OG + "binh-tien-xe-cau-van-chuyen-dien-gio.jpg",
         "description": PAGES["home"]["desc"][lang], "telephone": CO["hotline_tel"], "email": CO["email"],
         "taxID": CO["tax"], "priceRange": "$$",
         "address": {"@type": "PostalAddress", "streetAddress": "Số 43 Lê Lai, Phường Ngô Quyền", "addressLocality": "Thành phố Hải Phòng", "addressRegion": "Hải Phòng", "addressCountry": "VN"},
         "geo": {"@type": "GeoCoordinates", "latitude": CO["office_geo"][0], "longitude": CO["office_geo"][1]},
         "hasMap": CO["map_office"],
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "08:00", "closes": "18:00"}],
         "areaServed": {"@type": "Country", "name": "Vietnam"},
         "contactPoint": [{"@type": "ContactPoint", "telephone": CO["hotline_tel"], "contactType": "sales", "availableLanguage": ["Vietnamese", "English"]},
                          {"@type": "ContactPoint", "telephone": CO["hotline_tel"], "contactType": "customer service", "availableLanguage": ["Vietnamese", "English"]}],
         "department": [{"@type": "LocalBusiness", "@id": SITE_URL + "/#workshop", "name": CO["legal"][lang] + " – " + TEXT["workshop_dept"][lang],
                         "image": OG + "binh-tien-xe-cau-van-chuyen-dien-gio.jpg", "url": SITE_URL + "/",
                         "address": {"@type": "PostalAddress", "streetAddress": "Số 156 Đường Chùa Vẽ (Đường Đình Vũ), Phường Đông Hải", "addressLocality": "Hải Phòng", "addressRegion": "Hải Phòng", "addressCountry": "VN"},
                         "geo": {"@type": "GeoCoordinates", "latitude": CO["workshop_geo"][0], "longitude": CO["workshop_geo"][1]},
                         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "07:00", "closes": "18:00"}],
                         "hasMap": CO["map_workshop"], "telephone": CO["hotline_tel"], "parentOrganization": {"@id": ORG_ID}}]}
    o["sameAs"] = [v for k, v in SOCIAL.items() if v and k != "zalo"] + [CO["map_office"]]
    return o

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": absu(p)} for i, (n, p) in enumerate(items)]}

# ------------------------------------------------------------------ layout
def nav_html(c, active):
    L = c.lang
    ab_items = "".join(f'<li><a href="{c.u(p)}">{e(n)}</a></li>' for n, p in [(c.t("about"), page_path(L, "about")), (c.t("safety"), safety_path(L)), (c.t("careers"), careers_path(L))])
    eq_items = "".join(f'<li><a href="{c.u(eq_path(L, q))}">{e(q["name"][L])}</a></li>' for q in EQUIP)
    sv_items = "".join(f'<li><a href="{c.u(svc_path(L, s))}">{e(s["name"][L])}</a></li>' for s in SERVICES)
    def li(k, p, label, sub=""):
        on = ' class="on"' if active == k else ""
        cur = ' aria-current="page"' if active == k and not sub else ""
        chev = ico("chev", "chev") if sub else ""
        return f'<li{on}><a href="{c.u(p)}"{cur}>{e(label)}{chev}</a>{sub}</li>'
    return (f'<nav class="nav" id="nav" aria-label="Main"><button type="button" class="burger nav-close" aria-label="{c.t("close")}">{ico("x")}</button><ul>'
            + li("home", path_of(L, ""), c.t("home"))
            + li("about", page_path(L, "about"), c.t("about"), f'<ul class="sub">{ab_items}</ul>')
            + li("equipment", page_path(L, "equipment"), c.t("equipment"), f'<ul class="sub">{eq_items}</ul>')
            + li("services", page_path(L, "services"), c.t("services"), f'<ul class="sub">{sv_items}</ul>')
            + li("projects", page_path(L, "projects"), c.t("projects"))
            + (li("news", news_path(L), c.t("news")) if L in NEWS_LANGS else "")
            + li("contact", page_path(L, "contact"), c.t("contact"))
            + f'<li class="nav-extra"><a href="tel:{CO["hotline_tel"]}">{ico("phone", "chev")} {CO["hotline"]}</a></li>'
            + '</ul></nav>')

def social_links(c):
    m = {"facebook": ("fb", "Facebook"), "youtube": ("yt", "YouTube"), "pinterest": ("pin2", "Pinterest"), "linkedin": ("in", "LinkedIn")}
    out = "".join(f'<a href="{e(v)}" target="_blank" rel="noopener" aria-label="{m[k][1]}">{ico(m[k][0])}</a>' for k, v in SOCIAL.items() if v and k in m)
    return f'<div class="socials">{out}</div>' if out else ""

def quote_form(c, fid):
    L = c.lang
    opts = "".join(f"<option>{e(q['name'][L])}</option>" for q in EQUIP) + "".join(f"<option>{e(s['name'][L])}</option>" for s in SERVICES[1:])
    return f'''<form class="quote" id="{fid}-form" novalidate data-endpoint="{e(FORM_ENDPOINT)}" data-to="{CO["email"]}" data-subject="{e(TEXT["quote_subj"][L])}" data-ok="{e(c.t("form_ok"))}" data-mail="{e(c.t("form_mail"))}">
<label for="{fid}-name">{c.t("form_name")}<input id="{fid}-name" name="name" required autocomplete="name"></label>
<label for="{fid}-phone">{c.t("form_phone")}<input id="{fid}-phone" name="phone" type="tel" required autocomplete="tel"></label>
<label for="{fid}-company">{c.t("form_company")}<input id="{fid}-company" name="company" autocomplete="organization"></label>
<label for="{fid}-email">{c.t("form_email")}<input id="{fid}-email" name="email" type="email" autocomplete="email"></label>
<label for="{fid}-equip">{c.t("form_equip")}<select id="{fid}-equip" name="equipment">{opts}</select></label>
<label for="{fid}-place">{c.t("form_place")}<input id="{fid}-place" name="location"></label>
<label for="{fid}-msg" class="full">{c.t("form_msg")}<textarea id="{fid}-msg" name="message"></textarea></label>
<div class="full"><button class="btn btn-red" type="submit">{c.t("form_send")}</button></div>
<p class="msg" hidden role="status"></p></form>'''

def layout(c, *, title, desc, body, alts, active="", schema=(), og_img="binh-tien-xe-cau-van-chuyen-dien-gio", noindex=False, extra_head=""):
    L = c.lang
    brand = BR(L)
    full_title = title if ("Bình Tiến" in title or "Binh Tien" in title) else f"{title} | {brand}"
    if len(full_title) > 66: full_title = title          # keep titles short for search results
    hreflang = "".join(f'<link rel="alternate" hreflang="{HREF[l]}" href="{absu(p)}">' for l, p in alts.items())
    if "vi" in alts: hreflang += f'<link rel="alternate" hreflang="x-default" href="{absu(alts["vi"])}">'
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>' for s in schema)
    ga = ""
    if GA4_ID and not PREVIEW:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>'
              f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>")
    gsc = f'<meta name="google-site-verification" content="{GSC_VERIFY}">' if GSC_VERIFY else ""
    def lang_href(l): return c.u(alts.get(l, path_of(l, "")))
    lang_items = "".join(f'<li><a href="{lang_href(l)}" hreflang="{HREF[l]}" lang="{HREF[l]}"{" aria-current=true" if l == L else ""}><b>{l.upper()}</b>{LANG_NAME[l]}</a></li>' for l in LANGS)
    lang_sw = (f'<details class="lang"><summary aria-label="{TEXT["language"][L]}: {LANG_NAME[L]}">{ico("globe")}<b>{L.upper()}</b>{ico("chev", "chev")}</summary>'
               f'<ul>{lang_items}</ul></details>')
    lang_foot = " · ".join(f'<a href="{lang_href(l)}" hreflang="{HREF[l]}" lang="{HREF[l]}">{LANG_NAME[l]}</a>' if l != L else f'<span>{LANG_NAME[l]}</span>' for l in LANGS)
    year = TODAY[:4]
    eq_f = "".join(f'<li><a href="{c.u(eq_path(L, q))}">{e(q["name"][L])}</a></li>' for q in EQUIP[:6])
    sv_f = "".join(f'<li><a href="{c.u(svc_path(L, s))}">{e(s["name"][L])}</a></li>' for s in SERVICES[1:])
    ar_f = "".join(f'<li><a href="{c.u(area_path(L, a))}">{e(a["name"][L])}</a></li>' for a in AREAS)
    locales = "".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in alts if l != L)
    return f'''<!doctype html>
<html lang="{HREF[L]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(full_title)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex or PREVIEW else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<link rel="canonical" href="{absu(c.path)}">
{hreflang}
<meta property="og:type" content="website"><meta property="og:site_name" content="{brand}">
<meta property="og:title" content="{e(full_title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{absu(c.path)}"><meta property="og:locale" content="{LOCALE[L]}">{locales}
<meta property="og:image" content="{OG}{og_img}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#E30016">{gsc}
<link rel="icon" href="{c.a('img/favicon.png')}" type="image/png"><link rel="apple-touch-icon" href="{c.a('img/logo-512.png')}">
<link rel="preload" href="{c.a('fonts/be-vietnam-pro-vietnamese-400-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{c.a('fonts/barlow-condensed-vietnamese-700-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{c.a('css/fonts.css')}"><link rel="stylesheet" href="{c.a('css/site.css')}">
{extra_head}{ga}{sch}
</head>
<body>
<a class="skip" href="#main">{c.t("skip")}</a>
<div class="topbar"><div class="wrap">
<span class="ti hide-m">{ico("pin")}{e(CO["office"][L])}</span>
<a class="ti" href="tel:{CO["hotline_tel"]}">{ico("phone")}{CO["hotline"]}</a>
<a class="ti mail" href="mailto:{CO["email"]}">{ico("mail")}{CO["email"]}</a>
<span class="ti hide-l">{ico("clock")}{e(CO["hours"][L])}</span>
<span class="sp"></span>{lang_sw}
</div></div>
<header class="hdr"><div class="wrap">
<a class="logo" href="{c.u(path_of(L, ""))}" aria-label="{e(CO["legal"][L])}"><img src="{c.a("img/bt-logo.svg")}" alt="Logo {e(brand)}" width="98" height="59"><span class="lt"><b>{e(CO["legal"][L])}</b><small>{e(CO["tagline"][L])}</small></span></a>
{nav_html(c, active)}
<a class="btn btn-red q" href="{c.u(page_path(L, "contact"))}#bao-gia" data-quote="">{c.t("quote")}</a>
<button type="button" class="burger" aria-label="{c.t("menu")}" aria-controls="nav" aria-expanded="false">{ico("menu")}</button>
</div></header>
<main id="main">
{body}
</main>
<footer class="ftr">
<div class="wrap">
<div class="fl"><span class="logo-plate"><img src="{c.a("img/bt-logo.svg")}" alt="{e(brand)}" width="106" height="64" loading="lazy"></span>
<p class="motto">{e(CO["motto"][L])}</p>
<p><b style="color:#fff">{e(CO["legal"][L])}</b></p>
<p class="fi">{ico("pin")}<span>{c.t("office")}: <a href="{CO["map_office"]}" target="_blank" rel="noopener">{e(CO["office"][L])}</a></span></p>
<p class="fi">{ico("pin")}<span>{c.t("workshop")}: <a href="{CO["map_workshop"]}" target="_blank" rel="noopener">{e(CO["workshop"][L])}</a></span></p>
<p class="fi">{ico("phone")}<span><a href="tel:{CO["hotline_tel"]}">{CO["hotline"]}</a></span></p>
<p class="fi">{ico("mail")}<a href="mailto:{CO["email"]}">{CO["email"]}</a></p>
{social_links(c)}
</div>
<div><h3>{c.t("equipment")}</h3><ul>{eq_f}</ul></div>
<div><h3>{c.t("services")}</h3><ul>{sv_f}</ul></div>
<div><h3>{c.t("areas")}</h3><ul>{ar_f}</ul></div>
<div><h3>{c.t("links")}</h3><ul>
<li><a href="{c.u(page_path(L, "about"))}">{c.t("about")}</a></li><li><a href="{c.u(safety_path(L))}">{c.t("safety")}</a></li><li><a href="{c.u(careers_path(L))}">{c.t("careers")}</a></li><li><a href="{c.u(page_path(L, "projects"))}">{c.t("projects")}</a></li>
{f'<li><a href="{c.u(news_path(L))}">{c.t("news")}</a></li>' if L in NEWS_LANGS else ""}<li><a href="{c.u(page_path(L, "contact"))}">{c.t("contact")}</a></li></ul></div>
</div>
<div class="bottom"><div class="wrap"><span>© {year} {e(CO["legal"][L])} · {c.t("tax")}: {CO["tax"]}</span><span class="langs">{lang_foot}</span></div></div>
</footer>
<dialog class="qm" id="qm" aria-labelledby="qm-t"><div class="qm-h"><h2 id="qm-t">{c.t("quick_quote")}</h2><button type="button" class="qm-x" aria-label="{c.t("close")}">{ico("x")}</button></div>
<p>{c.t("cta_d")}</p>{quote_form(c, "m")}</dialog>
<div class="float"><a class="ph" href="tel:{CO["hotline_tel"]}" aria-label="{c.t("call")} {CO["hotline"]}"><i>{ico("phone")}</i><span>{CO["hotline"].replace(" ", ".")}</span></a>
<a class="zl" href="{SOCIAL["zalo"]}" target="_blank" rel="noopener" aria-label="{c.t("zalo")}"><i>{ico("chat")}</i><span>Zalo</span></a></div>
<script src="{c.a("js/site.js")}" defer></script>
</body>
</html>'''

def phead(c, title, sub, crumbs, image=None):
    pic = f"<picture>{img(c, image, title, eager=True)}</picture>" if image else ""
    cr = "".join(f'<li><a href="{c.u(p)}">{e(n)}</a></li>' for n, p in crumbs[:-1]) + f'<li aria-current="page">{e(crumbs[-1][0])}</li>'
    return f'''<section class="phead">{pic}<div class="wrap"><nav class="crumbs" aria-label="{c.t("breadcrumb")}"><ol>{cr}</ol></nav>
<h1>{e(title)}</h1>{f"<p>{e(sub)}</p>" if sub else ""}</div></section>'''

def cta(c):
    L = c.lang
    return f'''<section class="cta"><div class="wrap"><div><h2>{c.t("cta_t")}</h2><p>{c.t("cta_d")}</p></div>
<div class="acts"><a class="btn btn-light" href="tel:{CO["hotline_tel"]}">{ico("phone")}{CO["hotline"]}</a><a class="btn btn-line" href="{c.u(page_path(L, "contact"))}#bao-gia" data-quote="">{c.t("quote")}</a></div></div></section>'''

def quote_box(c, q=None):
    """red side box; on equipment pages it also offers the load-chart request"""
    L = c.lang
    if q is None:
        acts = f'<a class="btn btn-red" href="{c.u(page_path(L, "contact"))}#bao-gia" data-quote="">{c.t("quote")}</a>'
    else:
        n = e(q["name"][L])
        acts = (f'<div class="bx-acts"><a class="btn btn-red" href="{c.u(page_path(L, "contact"))}#bao-gia" data-quote="{n}">{c.t("quote")}</a>\n'
                f'<a class="btn btn-line" href="{c.u(page_path(L, "contact"))}#bao-gia" data-quote="{n}" data-msg="{e(c.t("load_msg"))}{n}">{c.t("load_chart")}</a></div>')
    return f'''<div class="box red"><h3>{c.t("quote")}</h3><p>{c.t("cta_d")}</p><a class="big" href="tel:{CO["hotline_tel"]}">{CO["hotline"]}</a>
{acts}</div>'''

def sec_head(eyebrow, h2, p="", more=""):
    eb = f'<span class="eyebrow"><span class="stripes"></span>{e(eyebrow)}</span>' if eyebrow else '<span class="eyebrow e-only"><span class="stripes"></span></span>'
    return f'<div class="shead"><div>{eb}<h2>{e(h2)}</h2></div>{f"<p>{e(p)}</p>" if p else ""}{more}</div>'

def eq_cards(c, items):
    L = c.lang
    out = []
    for q in items:
        out.append(f'<a class="eq" href="{c.u(eq_path(L, q))}"><div class="ph">{img(c, q["img"][0], q["title"][L], "(max-width:520px) 100vw, (max-width:1080px) 50vw, 25vw")}</div>'
                   f'<div class="bd"><h3>{e(q["name"][L])}</h3><p>{e(trunc(q["desc"][L], 118, L))}</p></div></a>')
    return f'<div class="eq-grid">{"".join(out)}</div>'

def svc_cards(c, items):
    L = c.lang
    out = []
    for s in items:
        d = s.get("desc", PAGES["equipment"]["desc"])[L]
        out.append(f'<a class="svc" href="{c.u(svc_path(L, s))}">{img(c, s["img"], s["name"][L], "(max-width:560px) 100vw, 33vw")}'
                   f'<div class="bd"><h3>{e(s["name"][L])}</h3><p>{e(trunc(d, 110, L))}</p></div></a>')
    return f'<div class="svc-grid">{"".join(out)}</div>'

def pj_cards(c, items):
    L = c.lang
    out = []
    for p in items:
        pl = p["place"][L] if p.get("place") else ""
        loc = f'<span class="loc">{ico("pin")}{e(pl)}</span>' if pl else ""
        tag = f'<span class="tag">{e(CATNAME[p["cat"]][L])}</span>' if p["cat"] in CATNAME else ""
        inner = f'<div class="ph">{img(c, p["img"][0], p["name"][L], "(max-width:560px) 100vw, 33vw")}{tag}</div><div class="bd"><h3>{e(p["name"][L])}</h3>{loc}</div>'
        pp = proj_path(L, p)
        out.append(f'<a class="pj" data-cat="{p["cat"]}" href="{c.u(pp)}">{inner}</a>' if pp else f'<div class="pj" data-cat="{p["cat"]}">{inner}</div>')
    return f'<div class="pj-grid">{"".join(out)}</div>'

def ind_cards(c):
    L = c.lang
    return '<div class="ind-grid">' + "".join(
        f'<a class="ind" href="{c.u(page_path(L, "projects"))}#{i["cat"]}">{img(c, i["img"], i["name"][L], "(max-width:560px) 100vw, 33vw")}'
        f'<div class="bd"><span class="stripes"></span><h3>{e(i["name"][L])}</h3><p>{e(i["d"][L])}</p></div></a>' for i in INDUSTRIES) + '</div>'

def map_block(c):
    L = c.lang
    pts = []
    for p in PROJECTS:
        if p.get("geo"):
            pp = proj_path(L, p)
            pts.append({"n": p["name"][L], "p": p["place"][L] if p.get("place") else "", "lat": p["geo"][0], "lng": p["geo"][1],
                        "u": c.u(pp) if pp else "", "l": c.t("details")})
    for vi, en, pl, g in REFS:
        pts.append({"n": REFN(vi, en, L), "p": PL(pl, L), "lat": g[0], "lng": g[1], "u": "", "l": ""})
    refs = "".join(f'<li><span>{e(REFN(vi, en, L))}</span><span>{e(PL(pl, L))}</span></li>' for vi, en, pl, g in REFS)
    if PREVIEW:
        left = '<div>' + pj_cards(c, [p for p in PROJECTS if p.get("detail")][:6]).replace('pj-grid', 'pj-grid" style="grid-template-columns:repeat(2,minmax(0,1fr))') + '</div>'
    else:
        left = f'<div id="pmap" role="region" aria-label="{c.t("proj_map")}"></div><script type="application/json" id="pmap-data">{json.dumps(pts, ensure_ascii=False)}</script>'
    return f'<div class="map-wrap">{left}<div><h3 style="font-size:24px;text-transform:uppercase;margin-bottom:10px">{c.t("other_refs")}</h3><ul class="reflist">{refs}</ul></div></div>'

def certs_html(c, numbered_alt=True):
    return "".join(f'<button type="button" data-full="{c.a("img/" + n + ".webp")}" data-alt="{c.t("certs")}{(" " + str(i + 1)) if numbered_alt else ""}">{img(c, n, c.t("certs") + " " + str(i + 1), "180px")}</button>' for i, n in enumerate(CERTS))

LEAFLET_HEAD = lambda c: "" if PREVIEW else f'<link rel="stylesheet" href="{c.a("vendor/leaflet/leaflet.css")}"><script src="{c.a("vendor/leaflet/leaflet.js")}" defer></script>'

PAGES_OUT = []   # (path, alts)

def write(c, html_text, alts):
    p = os.path.join(OUT, c.path, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html_text)
    PAGES_OUT.append((c.path, alts))

def alts_for(fn, langs=None):
    return {l: fn(l) for l in (langs or LANGS)}

def fix_body_links(c, body):
    return re.sub(r'href="/((?:vi|en)/[^"]*)"', lambda m: f'href="{c.u(m.group(1))}"', body)

def process_html(c):
    return "<ol class=steps>" + "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in PROCESS[c.lang]) + "</ol>"

def service_schema(L, name, desc, path, image):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "serviceType": name,
            "url": absu(path), "image": f"{SITE_URL}/assets/img/{image}.webp", "provider": {"@id": ORG_ID},
            "areaServed": {"@type": "Country", "name": "Vietnam"}, "inLanguage": HREF[L]}

def prose_paras(items):
    return "".join(f"<p class={'lead-p' if i == 0 else ''}>{e(p)}</p>" for i, p in enumerate(items))

# ------------------------------------------------------------------ pages
def build_home(L):
    alts = alts_for(lambda l: path_of(l, ""))
    c = Ctx(L, alts[L])
    stats = "".join(f'<div class="stat"><b>{s["num"]}<small></small></b><span>{e(s["label"][L])}</span></div>' for s in STATS)
    why = "".join(f'<div>{ico(w["icon"])}<h3>{e(w["t"][L])}</h3><p>{e(w["d"][L])}</p></div>' for w in WHY)
    logos = "".join(f'<div><img src="{c.a("clients/" + k + ".webp")}" alt="{e(n)}" loading="lazy" width="160" height="70"></div>' for k, n in CLIENTS)
    testi = "".join(f'<blockquote><p>{e(t)}</p><cite>{e(HOME["cite"][L])}</cite></blockquote>' for t in TESTI[L])
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ[L])
    featured = [p for p in PROJECTS if p.get("detail")][:6]
    more = lambda p: f'<a class="more" href="{c.u(p)}">{c.t("see_all")} {ico("arrow", "chev")}</a>'
    body = f'''
<section class="hero"><picture>{img(c, "binh-tien-xe-cau-van-chuyen-dien-gio", BR(L), eager=True)}</picture>
<div class="wrap"><span class="eyebrow"><span class="stripes"></span>{e(BR(L))} · {e(CO["tagline"][L])}</span>
<h1>{HOME["h1"][L]}</h1><p class="lead">{e(HOME["lead"][L])}</p>
<div class="acts"><a class="btn btn-red" href="tel:{CO["hotline_tel"]}">{ico("phone")}{c.t("call")}: {CO["hotline"]}</a><a class="btn btn-line" href="{c.u(page_path(L, "contact"))}#bao-gia" data-quote="">{c.t("quote")}</a></div></div></section>
<div class="statbar"><div class="wrap">{stats}</div></div>
<section class="trust" aria-label="{c.t("clients")}"><div class="wrap"><p>{c.t("trusted")}</p><div class="logos">{logos}</div></div></section>
<section class="sec"><div class="wrap">{sec_head(c.t("fleet"), c.t("equipment"), HOME["about_p"][L], more(page_path(L, "equipment")))}{eq_cards(c, EQUIP)}</div></section>
<section class="sec dark"><div class="wrap">{sec_head(BR(L), c.t("why"))}<div class="why">{why}</div></div></section>
<section class="sec"><div class="wrap">{sec_head("", c.t("services"), "", more(page_path(L, "services")))}{svc_cards(c, SERVICES)}</div></section>
<section class="sec dark"><div class="wrap">{sec_head(c.t("industries"), c.t("industries_t"))}{ind_cards(c)}</div></section>
<section class="sec tint"><div class="wrap">{sec_head(c.t("projects"), c.t("proj_map"), "", more(page_path(L, "projects")))}{pj_cards(c, featured)}<div style="margin-top:40px">{map_block(c)}</div></div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("testi"))}<div class="testi">{testi}</div></div></section>
<section class="sec"><div class="wrap">{sec_head("", c.t("certs"))}<div class="certs">{certs_html(c)}</div></div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("faq"))}<div class="faq">{faq}</div></div></section>
{cta(c)}'''
    schema = [org_schema(L),
              {"@context": "https://schema.org", "@type": "WebSite", "name": CO["brand"], "url": SITE_URL + "/", "inLanguage": HREF[L], "publisher": {"@id": ORG_ID}},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[L]]}]
    write(c, layout(c, title=PAGES["home"]["title"][L], desc=PAGES["home"]["desc"][L], body=body, alts=alts, active="home", schema=schema, extra_head=LEAFLET_HEAD(c)), alts)

def build_about(L):
    alts = alts_for(lambda l: page_path(l, "about"))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("about"), alts[L])]
    info = [(TEXT["lbl_company"][L], CO["legal"][L]), (TEXT["lbl_trade"][L], ABOUT["trade_name"][L]), (TEXT["lbl_office"][L], CO["office"][L]),
            (c.t("workshop"), CO["workshop"][L]), ("Hotline", CO["hotline"] if L == "vi" else "+84 984 789 899"), (TEXT["lbl_rep"][L], ABOUT["rep"][L]), (c.t("tax"), CO["tax"])]
    inforows = "".join(f'<tr><td style="color:var(--steel-500);padding-right:16px">{e(k)}</td><td style="text-align:left;font-weight:500">{e(v)}</td></tr>' for k, v in info)
    figs = "".join(f'<div><b>{s["num"]}</b><span>{e(s["label"][L])}</span></div>' for s in STATS)
    intro = "".join(f"<p>{'<span class=lead-p>' if i == 0 else ''}{e(p)}{'</span>' if i == 0 else ''}</p>" for i, p in enumerate(ABOUT["intro"][L]))
    body = phead(c, PAGES["about"]["title"][L], CO["motto"][L], cr, PAGE_IMG["about"]) + f'''
<section class="sec"><div class="wrap split"><div class="prose">{intro}
<h2>{TEXT["motto_h"][L]}</h2><p>{e(CO["motto"][L])}{"。" if L in CJK else ". "}{e(ABOUT["motto_p"][L])}</p>
<h2>{TEXT["biz_h"][L]}</h2><ul class="ticks">{"".join(f"<li>{e(b)}</li>" for b in ABOUT["biz"][L])}</ul></div>
<aside class="side"><div class="about-figs">{figs}</div>
<div class="box"><h3>{TEXT["info_h"][L]}</h3><table class="org">{inforows}</table></div></aside></div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("certs"))}<div class="certs">{certs_html(c, numbered_alt=False)}</div></div></section>
{cta(c)}'''
    write(c, layout(c, title=PAGES["about"]["title"][L], desc=PAGES["about"]["desc"][L], body=body, alts=alts, active="about",
                    schema=[org_schema(L), crumbs_schema(cr)]), alts)

def build_safety(L):
    alts = alts_for(safety_path)
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("about"), page_path(L, "about")), (c.t("safety"), alts[L])]
    items = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in SAFETY["items"][L])
    body = phead(c, SAFETY["title"][L], SAFETY["lead"][L], cr, SAFETY["img"]) + f'''
<section class="sec"><div class="wrap">{sec_head(c.t("safety"), c.t("practices"))}<ol class="hse">{items}</ol></div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("certs"))}<div class="certs">{certs_html(c)}</div></div></section>{cta(c)}'''
    write(c, layout(c, title=SAFETY["title"][L], desc=SAFETY["desc"][L], body=body, alts=alts, active="about", schema=[crumbs_schema(cr)]), alts)

def build_careers(L):
    alts = alts_for(careers_path)
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("about"), page_path(L, "about")), (c.t("careers"), alts[L])]
    roles = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in CAREERS["roles"][L])
    body = phead(c, CAREERS["title"][L], CAREERS["lead"][L], cr, CAREERS["img"]) + f'''
<section class="sec"><div class="wrap split"><div>{sec_head(c.t("careers"), c.t("roles"))}<ul class="roles">{roles}</ul></div>
<aside class="side"><div class="box red"><h3>{c.t("apply")}</h3><p>{e(CAREERS["how"][L])}</p><a class="big" href="mailto:{CO["email"]}" style="font-size:24px">{CO["email"]}</a></div></aside></div></section>'''
    write(c, layout(c, title=CAREERS["title"][L], desc=CAREERS["desc"][L], body=body, alts=alts, active="about", og_img=CAREERS["img"], schema=[crumbs_schema(cr)]), alts)

def build_equipment_hub(L):
    alts = alts_for(lambda l: page_path(l, "equipment"))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("equipment"), alts[L])]
    rows = "".join(f'<tr><td class="nm"><a href="{c.u(eq_path(L, q))}">{e(q["name"][L])}</a></td><td>{e(", ".join(q["brands"])) or "–"}</td><td>{e("; ".join(q["uses"][L][:2]))}</td></tr>' for q in EQUIP)
    overview = (f'<div class="finder"><div class="fhead"><h2>{c.t("overview")}</h2><p>{c.t("overview_d")}</p></div><div class="tbl-wrap" style="margin-top:20px"><table class="spec ftable">'
                f'<thead><tr><th>{c.t("eq_short")}</th><th>{c.t("maker")}</th><th>{c.t("apps")}</th></tr></thead><tbody>{rows}</tbody></table></div></div>')
    body = phead(c, PAGES["equipment"]["title"][L], PAGES["equipment"]["desc"][L], cr, PAGE_IMG["equipment"]) + f'''
<section class="sec"><div class="wrap">{eq_cards(c, EQUIP)}{overview}</div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("process"))}{process_html(c)}</div></section>{cta(c)}'''
    write(c, layout(c, title=PAGES["equipment"]["title"][L], desc=PAGES["equipment"]["desc"][L], body=body, alts=alts, active="equipment",
                    schema=[crumbs_schema(cr), {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "url": absu(eq_path(L, q)), "name": q["title"][L]} for i, q in enumerate(EQUIP)]}]), alts)

def build_equipment(L, q):
    alts = alts_for(lambda l: eq_path(l, q))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("equipment"), page_path(L, "equipment")), (q["name"][L], alts[L])]
    gal = "".join(zoom(c, n, f'{q["title"][L]} – {i+1}') for i, n in enumerate(q["img"]))
    brands = f'<h2>{c.t("brands")}</h2><ul class="brands">{"".join(f"<li>{e(b)}</li>" for b in q["brands"])}</ul>' if q["brands"] else ""
    others = [x for x in EQUIP if x is not q][:4]
    body = phead(c, q["title"][L], "", cr, q["img"][0]) + f'''
<section class="sec"><div class="wrap split"><div class="prose">{prose_paras(q["intro"][L])}
<h2>{c.t("apps")}</h2><ul class="ticks">{"".join(f"<li>{e(u)}</li>" for u in q["uses"][L])}</ul>
{brands}</div>
<aside class="side"><div class="{galcls(len(q["img"]))}">{gal}</div>
{quote_box(c, q)}</aside></div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("process"))}{process_html(c)}</div></section>
<section class="sec"><div class="wrap">{sec_head("", c.t("related"))}{eq_cards(c, others)}</div></section>{cta(c)}'''
    write(c, layout(c, title=q["title"][L], desc=q["desc"][L], body=body, alts=alts, active="equipment", og_img=q["img"][0],
                    schema=[crumbs_schema(cr), service_schema(L, q["title"][L], q["desc"][L], alts[L], q["img"][0])]), alts)

def build_services_hub(L):
    alts = alts_for(lambda l: page_path(l, "services"))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("services"), alts[L])]
    body = phead(c, PAGES["services"]["title"][L], PAGES["services"]["desc"][L], cr, PAGE_IMG["services"]) + f'''
<section class="sec"><div class="wrap">{svc_cards(c, SERVICES)}</div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("process"))}{process_html(c)}</div></section>{cta(c)}'''
    write(c, layout(c, title=PAGES["services"]["title"][L], desc=PAGES["services"]["desc"][L], body=body, alts=alts, active="services", schema=[crumbs_schema(cr)]), alts)

def build_service(L, s):
    alts = alts_for(lambda l: svc_path(l, s))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("services"), page_path(L, "services")), (s["name"][L], alts[L])]
    imgs = [s["img"]] + s.get("gallery", [])
    gal = "".join(zoom(c, n, f'{s["title"][L]} – {i+1}') for i, n in enumerate(imgs))
    others = [x for x in SERVICES if x is not s and not x.get("hub")][:3]
    links = ("、" if L in CJK else ", ").join(f'<a href="{c.u(eq_path(L, q))}">{e(q["name"][L].lower() if L == "vi" else q["name"][L])}</a>' for q in EQUIP[:7])
    body = phead(c, s["title"][L], "", cr, s["img"]) + f'''
<section class="sec"><div class="wrap split"><div class="prose">{prose_paras(s["intro"][L])}
<h2>{TEXT["scope"][L]}</h2><ul class="ticks">{"".join(f"<li>{e(b)}</li>" for b in s["bullets"][L])}</ul>
<h2>{c.t("fleet")}</h2><p>{TEXT["eq_for_svc"][L]} {links}{"。" if L in CJK else "."}</p></div>
<aside class="side"><div class="{galcls(len(imgs))}">{gal}</div>
{quote_box(c)}</aside></div></section>
<section class="sec tint"><div class="wrap">{sec_head("", c.t("other_services"))}{svc_cards(c, others)}</div></section>{cta(c)}'''
    write(c, layout(c, title=s["title"][L], desc=s["desc"][L], body=body, alts=alts, active="services", og_img=s["img"],
                    schema=[crumbs_schema(cr), service_schema(L, s["title"][L], s["desc"][L], alts[L], s["img"])]), alts)

def build_projects_hub(L):
    alts = alts_for(lambda l: page_path(l, "projects"))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("projects"), alts[L])]
    chips = (f'<div class="chips" role="group" aria-label="{c.t("industries")}"><button type="button" data-f="all" aria-pressed="true">{c.t("all")}</button>'
             + "".join(f'<button type="button" data-f="{i["cat"]}" aria-pressed="false">{e(i["name"][L])}</button>' for i in INDUSTRIES) + '</div>')
    body = phead(c, PAGES["projects"]["title"][L], PAGES["projects"]["desc"][L], cr, PAGE_IMG["projects"]) + f'''
<section class="sec"><div class="wrap">{chips}
<div class="filterable">{pj_cards(c, PROJECTS)}</div></div></section>
<section class="sec tint"><div class="wrap">{sec_head(c.t("projects"), c.t("proj_map"))}{map_block(c)}</div></section>{cta(c)}'''
    write(c, layout(c, title=PAGES["projects"]["title"][L], desc=PAGES["projects"]["desc"][L], body=body, alts=alts, active="projects",
                    schema=[crumbs_schema(cr)], extra_head=LEAFLET_HEAD(c)), alts)

def build_project(L, p):
    alts = alts_for(lambda l: proj_path(l, p))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("projects"), page_path(L, "projects")), (p["name"][L], alts[L])]
    txt = PROJ_TEXT[L].format(name=p["name"][L], place=p["place"][L])
    if p["place"][L] in p["name"][L]: txt = txt.replace(f' ({p["place"][L]})', "")     # "… Hải Phòng (Hải Phòng)" reads badly
    extra = PROJ_EXTRA.get(p["key"], {}).get(L, "")
    gal = "".join(zoom(c, n, f'{p["name"][L]} – {i+1}', "(max-width:900px) 100vw, 60vw") for i, n in enumerate(p["img"]))
    others = [x for x in PROJECTS if x.get("detail") and x is not p][:3]
    title = TEXT["proj_title"][L].format(name=p["name"][L])
    desc = trunc(txt + " " + extra, 155, L)
    body = phead(c, p["name"][L], f'{c.t("location")}: {p["place"][L]}', cr, p["img"][0]) + f'''
<section class="sec"><div class="wrap"><div class="prose" style="margin-bottom:32px"><p class="lead-p">{e(txt)}</p>{f"<p>{e(extra)}</p>" if extra else ""}</div>
<div class="{galcls(len(p["img"]), wide=True)}">{gal}</div></div></section>
<section class="sec tint"><div class="wrap">{sec_head(c.t("projects"), c.t("all_projects"), "", f'<a class="more" href="{c.u(page_path(L, "projects"))}">{c.t("see_all")} {ico("arrow", "chev")}</a>')}{pj_cards(c, others)}</div></section>{cta(c)}'''
    write(c, layout(c, title=title, desc=desc, body=body, alts=alts, active="projects", og_img=p["img"][0], schema=[crumbs_schema(cr)]), alts)

def build_area(L, a):
    alts = alts_for(lambda l: area_path(l, a))
    c = Ctx(L, alts[L])
    nm = a["name"][L]
    cr = [(c.t("home"), path_of(L, "")), (c.t("areas"), page_path(L, "equipment")), (nm, alts[L])]
    projs = [p for k in a["projects"] for p in PROJECTS if p["key"] == k]
    refs = [r for r in REFS if r[0] in a["refs"]]
    sep = "、" if L in CJK else ", "
    title = TEXT["area_title"][L].format(rent=c.t("rent_in"), name=nm)
    desc = trunc(TEXT["area_desc"][L].format(name=nm, projects=sep.join(p["name"][L] for p in projs[:3])), 160, L)
    eqs = "".join(f'<li><a href="{c.u(eq_path(L, q))}">{e(q["title"][L])}</a></li>' for q in EQUIP)
    others = "".join(f'<li><a href="{c.u(area_path(L, x))}">{e(TEXT["area_link"][L].format(name=x["name"][L]))}</a></li>' for x in AREAS if x is not a)
    reflist = f'<ul class="reflist" style="margin-top:24px">{"".join(f"<li><span>{e(REFN(vi, en, L))}</span><span>{e(PL(pl, L))}</span></li>" for vi, en, pl, g in refs)}</ul>' if refs else ""
    body = phead(c, title, "", cr, a["img"]) + f'''
<section class="sec"><div class="wrap split"><div class="prose"><p class="lead-p">{e(a["intro"][L])}</p>
<h2>{c.t("equipment")}</h2><ul class="ticks">{eqs}</ul></div>
<aside class="side">{quote_box(c)}
<div class="box"><h3>{c.t("areas")}</h3><ul class="ticks">{others}</ul></div></aside></div></section>
<section class="sec tint"><div class="wrap">{sec_head(c.t("projects"), TEXT["projects_in_name"][L].format(name=nm))}{pj_cards(c, projs)}{reflist}</div></section>{cta(c)}'''
    sch = service_schema(L, title, desc, alts[L], a["img"])
    sch["areaServed"] = {"@type": "AdministrativeArea", "name": a["name"]["vi"] + ", Việt Nam"}
    write(c, layout(c, title=title, desc=desc, body=body, alts=alts, active="equipment", og_img=a["img"], schema=[crumbs_schema(cr), sch]), alts)

def fdate(d, L):
    y, m, dd = d.split("-")
    if L == "vi": return f"{dd}/{m}/{y}"
    if L == "ko": return f"{y}. {int(m)}. {int(dd)}."
    if L in CJK: return f"{y}年{int(m)}月{int(dd)}日"
    return f"{int(dd)} {['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(m)-1]} {y}"

def build_news(L):
    alts = alts_for(news_path, NEWS_LANGS)
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("news"), alts[L])]
    posts = "".join(f'<a class="post" href="{c.u(art_path(L, a))}"><div class="ph">{img(c, a["img"], a["title"], "(max-width:600px) 100vw, 33vw")}</div>'
                    f'<div class="bd"><time datetime="{a["date"]}">{fdate(a["date"], L)}</time><h3>{e(a["title"])}</h3><p>{e(a["desc"])}</p></div></a>' for a in ARTICLES[L])
    body = phead(c, PAGES["news"]["title"][L], PAGES["news"]["desc"][L], cr, PAGE_IMG["news"]) + f'<section class="sec"><div class="wrap"><div class="posts">{posts}</div></div></section>{cta(c)}'
    write(c, layout(c, title=PAGES["news"]["title"][L], desc=PAGES["news"]["desc"][L], body=body, alts=alts, active="news", schema=[crumbs_schema(cr)]), alts)

def build_article(L, i):
    a = ARTICLES[L][i]
    alts = {l: art_path(l, ARTICLES[l][i]) for l in NEWS_LANGS if i < len(ARTICLES[l])}
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("news"), news_path(L)), (a["title"], alts[L])]
    body = phead(c, a["title"], a["desc"], cr) + f'''
<section class="sec"><div class="wrap split"><article class="prose"><div class="article-hero">{img(c, a["img"], a["title"], "(max-width:900px) 100vw, 60vw", eager=True)}</div>
<p style="color:var(--steel-500);font-size:14px">{c.t("updated")}: <time datetime="{a["date"]}">{fdate(a["date"], L)}</time> · {e(BR(L))}</p>{fix_body_links(c, a["body"])}</article>
<aside class="side">{quote_box(c)}
<div class="box"><h3>{c.t("equipment")}</h3><ul class="ticks">{"".join(f'<li><a href="{c.u(eq_path(L, q))}">{e(q["title"][L])}</a></li>' for q in EQUIP[:5])}</ul></div></aside></div></section>{cta(c)}'''
    schema = [crumbs_schema(cr), {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"],
              "datePublished": a["date"], "dateModified": a["date"], "inLanguage": HREF[L], "image": f"{SITE_URL}/assets/img/{a['img']}.webp",
              "mainEntityOfPage": absu(alts[L]), "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}}]
    write(c, layout(c, title=a["title"], desc=a["desc"], body=body, alts=alts, active="news", og_img=a["img"], schema=schema), alts)

def build_contact(L):
    alts = alts_for(lambda l: page_path(l, "contact"))
    c = Ctx(L, alts[L])
    cr = [(c.t("home"), path_of(L, "")), (c.t("contact"), alts[L])]
    def loc_card(key, title, addr):
        lat, lng = CO[key + "_geo"]
        dirs = f"https://www.google.com/maps/dir/?api=1&destination={lat},{lng}"
        frame = "" if PREVIEW else (f'<iframe class="mapframe" title="{e(title)} – Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade" '
                                    f'src="https://maps.google.com/maps?q={lat},{lng}&amp;z=16&amp;hl={GMAP_HL[L]}&amp;output=embed"></iframe>')
        return (f'<div class="locmap"><h3>{ico("pin")}{e(title)}</h3><p>{e(addr)}<br>{ico("clock")} {e(CO["hours_" + key][L])}</p>{frame}'
                f'<div class="maplinks"><a class="btn btn-red" href="{dirs}" target="_blank" rel="noopener">{c.t("directions")}</a>'
                f'<a class="btn btn-dark" href="{CO["map_" + key]}" target="_blank" rel="noopener">{c.t("on_gmaps")}</a></div></div>')
    maps = loc_card("office", c.t("office"), CO["office"][L]) + loc_card("workshop", c.t("workshop"), CO["workshop"][L])
    body = phead(c, PAGES["contact"]["title"][L], PAGES["contact"]["desc"][L], cr, PAGE_IMG["contact"]) + f'''
<section class="sec"><div class="wrap cgrid"><div><h2 style="font-size:34px;text-transform:uppercase;margin-bottom:24px">{e(CO["legal"][L])}</h2>
<ul class="clist">
<li>{ico("phone")}<div><b>{c.t("hotline")}</b><a href="tel:{CO["hotline_tel"]}" style="font:700 26px/1.2 var(--display)">{CO["hotline"]}</a></div></li>
<li>{ico("mail")}<div><b>{c.t("email")}</b><a href="mailto:{CO["email"]}">{CO["email"]}</a></div></li>
<li>{ico("pin")}<div><b>{c.t("office")}</b>{e(CO["office"][L])}</div></li>
<li>{ico("pin")}<div><b>{c.t("workshop")}</b>{e(CO["workshop"][L])}</div></li>
<li>{ico("clock")}<div><b>{c.t("hours")}</b>{c.t("office")}: {e(CO["hours_office"][L])}<br>{c.t("workshop")}: {e(CO["hours_workshop"][L])}</div></li></ul>
{maps}</div>
<div id="bao-gia"><h2 style="font-size:34px;text-transform:uppercase;margin-bottom:8px">{c.t("quote")}</h2><p style="color:var(--steel-700);margin-bottom:20px">{c.t("cta_d")}</p>
{quote_form(c, "f")}</div></div></section>'''
    write(c, layout(c, title=PAGES["contact"]["title"][L], desc=PAGES["contact"]["desc"][L], body=body, alts=alts, active="contact",
                    schema=[org_schema(L), crumbs_schema(cr)]), alts)

def build_404():
    c = Ctx("vi", "")
    body = f'''<section class="wrap nf"><b>404</b><h1 style="font-size:44px;text-transform:uppercase;margin:10px 0">{UI["vi"]["nf_t"]} · {UI["en"]["nf_t"]}</h1>
<p style="color:var(--steel-700)">{UI["vi"]["nf_d"]}<br>{UI["en"]["nf_d"]}</p><p style="margin-top:24px;display:flex;gap:12px;flex-wrap:wrap">
<a class="btn btn-red" href="/vi/">Trang chủ</a><a class="btn btn-dark" href="/en/">Home (English)</a></p></section>'''
    out = layout(c, title="404", desc=UI["vi"]["nf_d"], body=body, alts={}, noindex=True)
    out = out.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
    for l in ("vi", "en"): out = out.replace(f'href="{l}/', f'href="/{l}/')
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(out)

def build_root():
    target = "vi/index.html" if PREVIEW else "vi/"
    suffix = "index.html" if PREVIEW else ""
    alt = "".join(f'<link rel="alternate" hreflang="{HREF[l]}" href="{SITE_URL}/{l}/">' for l in LANGS)
    links = " · ".join(f'<a href="{l}/{suffix}">{LANG_NAME[l]}</a>' for l in LANGS)
    html_text = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{CO["legal"]["vi"]} – {CO["brand"]}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="1; url={target}">
<link rel="canonical" href="{SITE_URL}/vi/">{alt}<link rel="alternate" hreflang="x-default" href="{SITE_URL}/vi/">
<script>(function(){{var l=((navigator.languages&&navigator.languages[0])||navigator.language||"vi").toLowerCase().slice(0,2);
var ok={{vi:1,en:1,ko:1,zh:1,ja:1}};location.replace((ok[l]?l:"vi")+"/{suffix}")}})()</script></head><body>{links}</body></html>'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html_text)

# 301 map from the 2023 site to the new URLs
R = [("/", "/vi/"),
     ("/vi/hai-phong-BRIDGE", "/vi/hai-phong-bridge/"), ("/en/Hai-Phong-BRIDGE", "/en/hai-phong-bridge/"),
     ("/vi/VNT19-PAPER-FACTORY", "/vi/nha-may-giay-vnt19/"), ("/en/VNT19-PAPER-FACTORY", "/en/vnt19-paper-factory/"),
     ("/en/Vinfast-factory", "/en/vinfast-factory/"), ("/en/Nghi-Son-Oil-Refinery", "/en/nghi-son-oil-refinery/"),
     ("/en/Mong-Duong-Thermal-Power-Plant", "/en/mong-duong-thermal-power-plant/"), ("/en/Dung-Quat-Oil-Refinery", "/en/dung-quat-oil-refinery/")]
OLD_VI_NEWS = ["bo-xay-dung-day-nhanh-giai-ngan-von-dau-tu-cong-nam-2023", "xay-dung-2-du-thuy-dien-tren-song-hong", "hieu-ap-dung-quy-chuan-toan-chay-cho-nha-va-cong-trinh",
               "campuchia-sap-khoi-cong-tuyen-cao-toc-tu-phnom-penh-toi-bavet", "bat-dong-san-ha-long-dan-soi-dong-tro-lai", "khai-mac-trien-lam-contech-vietnam-2023",
               "binh-dinh-lay-y-kien-ve-khu-do-thi-dich-vu-canh-vinh", "so-luong-quy-hoach-phai-hoan-thanh-trong-nam-2023", "ha-tinh-cong-bo-quy-hoach-thoi-ky-den-2030", "don-luc-dot-pha-ket-cau-ha-tang-giao-thong"]
OLD_EN_NEWS = ["binh-thuan-curb-property-speculation", "danang-land-speculation-spikes-after-factory-relocation", "hcm-city-tackles-property-speculation",
               "contractors-race-complete-three-north-south-expressway-projects-end-month", "least-million-social-houses-be-built-2030"]
R += [(f"/vi/{s}", "/vi/tin-tuc/") for s in OLD_VI_NEWS] + [(f"/en/{s}", "/en/news/") for s in OLD_EN_NEWS]

def build_seo_files():
    urls = []
    eq_slugs = {q["slug"][l] for q in EQUIP for l in ("vi", "en")}
    for path, alts in PAGES_OUT:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{HREF[l]}" href="{absu(p)}"/>' for l, p in alts.items())
        if "vi" in alts: links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{absu(alts["vi"])}"/>'
        pr = "1.0" if path in tuple(f"{l}/" for l in LANGS) else ("0.9" if any(path.endswith(s + "/") for s in eq_slugs) else "0.7")
        urls.append(f"<url><loc>{absu(path)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{links}</url>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, "_redirects"), "w").write("\n".join(f"{a}  {b}  301" for a, b in R) + "\n")
    # Apache (.htaccess; not used by GitHub Pages)
    ht = ["RewriteEngine On", "# force https + main domain", "RewriteCond %{HTTPS} off [OR]", "RewriteCond %{HTTP_HOST} !^binhtiencrane\\.com$ [NC]",
          "RewriteRule ^(.*)$ https://binhtiencrane.com/$1 [R=301,L]", "# old URLs -> new"]
    for a, b in R:
        ht.append(f"RewriteRule ^{re.escape(a.lstrip('/'))}/?$ {b} [R=301,L]" if a != "/" else f"RewriteRule ^$ {b} [R=301,L]")
    ht += ["# add trailing slash", "RewriteCond %{REQUEST_FILENAME} !-f", "RewriteRule ^(.*[^/])$ /$1/ [R=301,L]", "ErrorDocument 404 /404.html",
           "<IfModule mod_expires.c>", "ExpiresActive On", 'ExpiresByType image/webp "access plus 1 year"', 'ExpiresByType text/css "access plus 1 month"',
           'ExpiresByType application/javascript "access plus 1 month"', "</IfModule>"]
    open(os.path.join(OUT, ".htaccess"), "w").write("\n".join(ht) + "\n")
    # IIS (Tenten Windows hosting, kept as backup)
    rules = ['      <rule name="https-and-host" stopProcessing="true"><match url="(.*)" /><conditions logicalGrouping="MatchAny"><add input="{HTTPS}" pattern="off" /><add input="{HTTP_HOST}" pattern="^binhtiencrane\\.com$" negate="true" /></conditions><action type="Redirect" url="https://binhtiencrane.com/{R:1}" redirectType="Permanent" /></rule>']
    for i, (a, b) in enumerate(R):
        pat = "^$" if a == "/" else "^" + re.escape(a.lstrip("/")) + "$"
        rules.append(f'      <rule name="old-{i}" stopProcessing="true"><match url="{pat}" ignoreCase="false" /><action type="Redirect" url="{b}" redirectType="Permanent" /></rule>')
    wc = ['<?xml version="1.0" encoding="UTF-8"?>', "<configuration>", "  <system.webServer>",
          '    <defaultDocument enabled="true"><files><clear /><add value="index.html" /></files></defaultDocument>', "    <staticContent>",
          '      <remove fileExtension=".webp" /><mimeMap fileExtension=".webp" mimeType="image/webp" />',
          '      <remove fileExtension=".woff2" /><mimeMap fileExtension=".woff2" mimeType="font/woff2" />',
          '      <remove fileExtension=".svg" /><mimeMap fileExtension=".svg" mimeType="image/svg+xml" />',
          '      <remove fileExtension=".json" /><mimeMap fileExtension=".json" mimeType="application/json" />',
          '      <clientCache cacheControlMode="UseMaxAge" cacheControlMaxAge="30.00:00:00" />', "    </staticContent>", "    <rewrite><rules>"] + rules + [
          "    </rules></rewrite>",
          '    <httpErrors errorMode="Custom" existingResponse="Replace"><remove statusCode="404" subStatusCode="-1" /><error statusCode="404" path="/404.html" responseMode="ExecuteURL" /></httpErrors>',
          "  </system.webServer>", "</configuration>"]
    open(os.path.join(OUT, "web.config"), "w").write("\n".join(wc) + "\n")
    # static redirect stubs (GitHub Pages has no server-side redirects)
    for a, b in R[1:]:
        d = os.path.join(OUT, a.lstrip("/"))
        if os.path.exists(os.path.join(d, "index.html")): continue
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            f'<!doctype html><html><head><meta charset="utf-8"><title>Redirect</title><link rel="canonical" href="{SITE_URL}{b}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={b}"><script>location.replace("{b}")</script></head><body><a href="{b}">{SITE_URL}{b}</a></body></html>')
    open(os.path.join(OUT, "CNAME"), "w").write("binhtiencrane.com\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")

# ------------------------------------------------------------------ run
def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "static"), os.path.join(OUT, "assets"))
    if os.path.isdir(os.path.join(ROOT, "root")):
        for f in os.listdir(os.path.join(ROOT, "root")):
            shutil.copy(os.path.join(ROOT, "root", f), OUT)
    for L in LANGS:
        build_home(L); build_about(L); build_equipment_hub(L); build_services_hub(L); build_projects_hub(L); build_contact(L)
        if L in NEWS_LANGS: build_news(L)
        for q in EQUIP: build_equipment(L, q)
        for s in SERVICES:
            if not s.get("hub"): build_service(L, s)
        for p in PROJECTS:
            if p.get("detail"): build_project(L, p)
        for i in range(len(ARTICLES[L])): build_article(L, i)
        build_safety(L); build_careers(L)
        for a in AREAS: build_area(L, a)
    build_404(); build_root(); build_seo_files()
    print(f"{len(PAGES_OUT)} pages -> {OUT}")
    for l, m in I18N_MISSING.items():
        if m: print(f"  {l}: {len(m)} strings fall back to English, e.g. {m[:5]}")

if __name__ == "__main__":
    main()
