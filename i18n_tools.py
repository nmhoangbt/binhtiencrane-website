# -*- coding: utf-8 -*-
"""Translation layer: every {"vi":..,"en":..} entry in content.py / content2.py gets an ID (its path, e.g. EQUIP.0.desc).
i18n/<lang>.json maps ID -> translated value (same shape as the "en" value), plus __UI__ (labels), __REFS__ (reference
project names, keyed by English name) and __PLACES__ (place names, keyed by Vietnamese name).
apply(lang) injects the translations; anything missing falls back to English and is reported by the build."""
import json, os
SKIP_KEYS = {"slug"}
NOT_TEXT = ("UI", "UI2", "LANGS", "LOCALE", "LANG_NAME", "REF_PLACES_EN", "PAGE_IMG")
HERE = os.path.dirname(os.path.abspath(__file__))

def walk(obj, path, out):
    if isinstance(obj, dict):
        if "vi" in obj and "en" in obj:
            out.append((path, obj)); return
        for k, v in obj.items():
            if k not in SKIP_KEYS: walk(v, f"{path}.{k}", out)
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj): walk(v, f"{path}.{i}", out)

def collect(mods):
    out = []
    for m in mods:
        for n in sorted(dir(m)):
            if n.isupper() and n not in NOT_TEXT: walk(getattr(m, n), n, out)
    return out

def shape_ok(a, b):
    if isinstance(a, str): return isinstance(b, str)
    if isinstance(a, (list, tuple)):
        return isinstance(b, (list, tuple)) and len(a) == len(b) and all(shape_ok(x, y) for x, y in zip(a, b))
    return True

def conv(v, like):
    """give the JSON value the same list/tuple shape as the English value"""
    if isinstance(like, tuple): return tuple(conv(x, y) for x, y in zip(v, like))
    if isinstance(like, list): return [conv(x, y) for x, y in zip(v, like)]
    return v

def apply(lang, mods, UI, optional=("PAGES.news",)):
    f = os.path.join(HERE, "i18n", lang + ".json")
    tr = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
    missing = []
    for path, d in collect(mods):
        v = tr.get(path)
        if v is not None and shape_ok(d["en"], v):
            d[lang] = conv(v, d["en"])
        else:
            d[lang] = d["en"]
            if not path.startswith(optional): missing.append(path)
    ui = tr.get("__UI__", {})
    UI[lang] = dict(UI["en"])
    for k in UI["en"]:
        if k in ui: UI[lang][k] = ui[k]
        else: missing.append("UI." + k)
    return missing, tr

def fill_slugs(lang, mods):
    """New languages reuse the English URL slugs (e.g. /ko/crawler-crane-rental/)."""
    def w(o):
        if isinstance(o, dict):
            if isinstance(o.get("slug"), dict) and "en" in o["slug"]:
                o["slug"].setdefault(lang, o["slug"]["en"])
            for v in o.values(): w(v)
        elif isinstance(o, (list, tuple)):
            for v in o: w(v)
    for m in mods:
        for n in dir(m):
            if n.isupper(): w(getattr(m, n))
