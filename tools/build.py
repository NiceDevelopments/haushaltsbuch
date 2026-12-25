"""
Baut Startseite, Anleitungen, Sitemap und robots.txt der Website des Einfachen Haushaltsbuchs.

Kein Framework, keine Abhaengigkeiten: Python schreibt HTML. Die erzeugten Seiten nie direkt
aendern - Texte stehen in tools/content_<sprache>.py, Aufbau hier:

    python -I tools/build.py

Handgeschrieben und NICHT erzeugt (bleiben noindex, weil Name und Anschrift darin stehen):
datenschutz/, impressum/, privacy/, imprint/, 404.html.

Faktenregel: In den Texten steht nur, was die App wirklich kann (Quellen: CLAUDE.md, docs/,
Code, store/beschreibung-*.md). Keine persoenlichen Zahlen, nur erfundene Beispielbetraege.
"""

from __future__ import annotations

import hashlib
import html
import importlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

SITE = "https://nicedevelopments.github.io"
BASE = "/haushaltsbuch"
PLAY_ID = "com.nicedevelopments.simplebudget"
# Erst auf True stellen, wenn die App oeffentlich bei Google Play steht. Bis dahin zeigt jede
# Seite den neutralen Hinweis "bald bei Google Play" ohne Link.
PLAY_LIVE = True
PLAY_HL = {"de": "de", "en": "en", "es": "es", "pt": "pt-BR", "id": "id"}

# es/pt/id seit 24.11.2026 (Welle 1): nur Startseite; Anleitungen verlinken auf die englischen.
LOCALES = [c for c in ["de", "en", "es", "pt", "id"] if (ROOT / "tools" / f"content_{c}.py").exists()]
import facts as F  # noqa: E402  zentrale Fakten, Platzhalter {name}


def _fill(v):
    if isinstance(v, str):
        return F.fill(v)
    if isinstance(v, list):
        return [_fill(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_fill(x) for x in v)
    if isinstance(v, dict):
        return {k: _fill(x) for k, x in v.items()}
    return v


C = {code: _fill(importlib.import_module(f"content_{code}").C) for code in LOCALES}
# Zusatz-Anleitungen (ab 24.11.2026) stehen in tools/guides_<sprache>_2.py, Liste GUIDES.
for _code in LOCALES:
    if not C[_code]["guides"]:
        continue
    try:
        C[_code]["guides"] = C[_code]["guides"] + importlib.import_module(f"guides_{_code}_2").GUIDES
    except ModuleNotFoundError:
        pass
import bereiche as BR  # noqa: E402  Bereiche der Anleitungen (24.11.2026)
import sicherung  # noqa: E402  Sicherung (30.11.2026): erst eingebaut, wenn sicherung.LIVE = True
sicherung.anwenden(C, BR)
GUIDED = [c for c in LOCALES if C[c]["guides"]]  # Sprachen mit eigenen Anleitungen
for _code in GUIDED:
    _ohne = [g["id"] for g in C[_code]["guides"] if g["id"] not in BR.HUB_OF]
    if _ohne:
        raise SystemExit(f"Anleitung ohne Bereich in tools/bereiche.py: {_ohne}")
    _ids = [gid for hb in BR.ORDER for gid in BR.OF[hb]]
    _doppelt = sorted({gid for gid in _ids if _ids.count(gid) > 1})
    if _doppelt or set(BR.OF) != set(BR.ORDER):
        raise SystemExit(f"tools/bereiche.py: id in mehreren Bereichen {_doppelt} oder ORDER passt nicht zu OF")
    # Bereichs-Slugs liegen im selben Ordner wie die Anleitungen: keine doppelten Namen.
    _slugs = [g["slug"] for g in C[_code]["guides"]] + [BR.TEXT[_code][hb]["slug"] for hb in BR.ORDER]
    _kollision = sorted({x for x in _slugs if _slugs.count(x) > 1})
    if _kollision:
        raise SystemExit(f"Slug doppelt (Anleitung/Bereich, {_code}): {_kollision}")
HOME_GUIDES = 8  # so viele Kacheln auf der Startseite, der Rest steht in der Uebersicht
RELATED = 6      # so viele Links unter "Weitere Anleitungen"
# Rechtsseiten (handgeschrieben)
LEGAL = {
    "de": {"privacy": "/datenschutz/", "imprint": "/impressum/"},
    "en": {"privacy": "/privacy/", "imprint": "/imprint/"},
}
for _c in ("es", "pt", "id"):  # Rechtsseiten nur de/en; die neuen Sprachen zeigen die englischen
    LEGAL[_c] = LEGAL["en"]

e = html.escape


def home_path(code: str) -> str:
    return "/" if code == "de" else f"/{code}/"


def guides_path(code: str) -> str:
    if not C[code]["guides"]:  # noch keine Anleitungen in dieser Sprache -> englische
        code = "en"
    return "/anleitungen/" if code == "de" else f"/{code}/guides/"


def guide_path(code: str, g: dict) -> str:
    return guides_path(code) + g["slug"] + "/"


def abs_url(path: str) -> str:
    return SITE + BASE + path


def href(path: str) -> str:
    return BASE + path


def hub_path(code: str, hub: str) -> str:
    return guides_path(code) + BR.TEXT[code][hub]["slug"] + "/"


def hub_guides(code: str, hub: str) -> list[dict]:
    """Anleitungen eines Bereichs in der Reihenfolge aus bereiche.OF (nicht in Schreibreihenfolge)."""
    return [g for gid in BR.OF[hub] if (g := guide_by_id(code, gid))]


def guide_by_id(code: str, gid: str) -> dict | None:
    return next((g for g in C[code]["guides"] if g["id"] == gid), None)


# ---------------------------------------------------------------- Bausteine

def inline(s: str) -> str:
    """Text mit **fett**, *betont*, [Text](/pfad/) (intern, ohne /haushaltsbuch) und [Quelle](https://…)."""
    s = e(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)", lambda m: f'<a href="{m.group(2)}" rel="noopener">{m.group(1)}</a>', s)
    return re.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", lambda m: f'<a href="{BASE}{m.group(2)}">{m.group(1)}</a>', s)


def ld(data: dict) -> str:
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'


def head(code: str, path: str, title: str, desc: str, alts: dict[str, str], extra: str = "",
         og_type: str = "website") -> str:
    canon = abs_url(path)
    links = "".join(f'<link rel="alternate" hreflang="{c}" href="{abs_url(p)}">\n' for c, p in alts.items())
    if "en" in alts:
        links += f'<link rel="alternate" hreflang="x-default" href="{abs_url(alts["en"])}">\n'
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canon}">
{links}<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#EBEBE8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141413" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{e(C[code]['app_name'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{abs_url('/img/og-' + code + '.png')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:locale" content="{C[code]['og_locale']}">
<link rel="icon" href="{href('/img/icon-48.png')}" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="{href('/img/icon-180.png')}">
<link rel="preload" href="{href('/fonts/heros-regular.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{href('/css/site.css')}?v={STAMP}">
<script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("anim")</script>
<script src="{href('/js/site.js')}?v={STAMP}" defer onerror="document.documentElement.classList.remove('anim')"></script>
{extra}</head>
<body>
<a class="skip" href="#main">{e(C[code]['ui']['skip'])}</a>"""


def header(code: str, alts: dict[str, str], current: str = "") -> str:
    u = C[code]["ui"]
    other = [c for c in LOCALES if c != code]
    lang_links = "".join(
        f'<a href="{href(alts.get(c, home_path(c)))}" hreflang="{c}" lang="{c}">{e(C[c]["lang_name"])}</a>'
        for c in other)
    cur = ' aria-current="page"' if current == "guides" else ""
    return f"""
<header class="site">
  <div class="wrap wide">
    <a class="brand" href="{href(home_path(code))}"><img src="{href('/img/icon-48.png')}" width="28" height="28" alt="">{e(C[code]['app_name'])}</a>
    <nav class="site" aria-label="{e(u['nav'])}">
      <a href="{href(guides_path(code))}"{cur}>{e(u['guides'])}</a>
      {lang_links}
    </nav>
  </div>
</header>"""


def footer(code: str) -> str:
    u = C[code]["ui"]
    lg = LEGAL[code]
    return f"""
<footer class="site">
  <div class="wrap wide share" hidden><button type="button" class="share-btn" data-done="{e(u['share_done'])}">{e(u['share'])}</button> <span class="share-msg" aria-live="polite"></span></div>
  <div class="wrap wide foot">
    <p><strong>{e(C[code]['app_name'])}</strong> · {e(u['footer_tag'])}</p>
    <p><a href="{href(guides_path(code))}">{e(u['guides'])}</a> · <a href="{href(lg['privacy'])}">{e(u['privacy'])}</a> · <a href="{href(lg['imprint'])}" rel="nofollow">{e(u['imprint'])}</a></p>
    <p class="fine">Nice Developments · {e(u['trademark'])}</p>
  </div>
</footer>
</body>
</html>
"""


def play_badge(code: str) -> str:
    u = C[code]["ui"]
    if PLAY_LIVE:
        url = f"https://play.google.com/store/apps/details?id={PLAY_ID}&hl={PLAY_HL[code]}&referrer=utm_source%3Dwebsite%26utm_campaign%3D{code}"
        return f'<a class="btn" href="{e(url)}">{e(u["play_cta"])}</a>'
    return f'<p class="soon"><span class="dot" aria-hidden="true"></span>{e(u["play_soon"])}</p>'


MOCKUP_RATIO = (3, 5)  # Breite : Hoehe der Bilder aus store/web_mockups.py (Handy-Mockup, transparent)


TOAST = {"de": ("4,20 € gespeichert", "Rückgängig"), "en": ("€4.20 saved", "Undo"),
         "es": ("4,20 € guardado", "Deshacer"), "pt": ("R$ 4,20 salvo", "Desfazer"),
         "id": ("Rp15.000 tersimpan", "Urungkan")}  # wie AppSnackbarHost


def phone(src: str, alt: str, *, eager: bool = False, w: int = 420, toast_code: str = "") -> str:
    """Handy-Mockup (store/web_mockups.py); gibt es img/<name>-dark.webp, zeigt der Dunkelmodus das dunkle Bild."""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    img = (f'<img src="{href("/img/" + src)}" width="{w}" height="{w * MOCKUP_RATIO[1] // MOCKUP_RATIO[0]}" '
           f'alt="{e(alt)}" decoding="async" {load}>')
    toast = ""
    if toast_code:  # nur im Hero: die Bestaetigung nach dem Speichern, rein dekorativ (nur mit Animation sichtbar)
        a, b = TOAST[toast_code]
        toast = f'<span class="toast" aria-hidden="true">{e(a)}<b>{e(b)}</b></span>'
    dark = src.replace(".webp", "-dark.webp")
    if (ROOT / "img" / dark).exists():
        img = (f'<picture><source srcset="{href("/img/" + dark)}" media="(prefers-color-scheme: dark)">'
               f'{img}</picture>')
    return f'<figure class="phone">{img}{toast}</figure>'


def meter(code: str) -> str:
    h = C[code]["home"]
    return f"""<div class="meter" role="img" aria-label="{e(h['meter_aria'])}">
        <span class="meter__label">{e(h['meter_label'])}</span>
        <span class="meter__num">{h['meter_num']}<small>{h['meter_cents']}</small></span>
        <span class="meter__bar"><i style="width:38%"></i><b style="left:50%"></b></span>
        <span class="meter__note">{e(h['meter_note'])}</span>
      </div>"""


def faq_block(items) -> str:
    return '<div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><div class="answer">{"".join(f"<p>{inline(p)}</p>" for p in a)}</div></details>'
        for q, a in items) + "</div>"


def faq_ld(items) -> str:
    strip = lambda s: re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s).replace("**", "").replace("*", "")
    return ld({"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q,
                               "acceptedAnswer": {"@type": "Answer", "text": " ".join(strip(x) for x in a)}}
                              for q, a in items]})


def app_ld(code: str) -> dict:
    c = C[code]
    data = {
        "@type": "SoftwareApplication",
        "name": c["app_name"],
        "alternateName": c["home"]["alt_names"],
        "operatingSystem": "Android",
        "applicationCategory": "FinanceApplication",
        "description": c["home"]["desc"],
        "url": abs_url(home_path(code)),
        "image": abs_url("/img/icon-512.png"),
        "inLanguage": code,
        "screenshot": [abs_url("/img/" + s) for s, _ in c["home"]["shots"]],
        "publisher": {"@type": "Organization", "name": "Nice Developments"},
    }
    if PLAY_LIVE:
        data["installUrl"] = f"https://play.google.com/store/apps/details?id={PLAY_ID}"
        data["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}
    return data


# ---------------------------------------------------------------- Startseite

def home(code: str) -> str:
    c = C[code]
    h = c["home"]
    u = c["ui"]
    alts = {x: home_path(x) for x in LOCALES}
    shots = dict(h["shots"])
    feats = "".join(
        f"""<section class="feature{' flip' if i % 2 else ''}"><div class="wrap wide feature__grid">
      <div class="feature__text"><p class="kicker">{e(f['kicker'])}</p><h2>{e(f['h2'])}</h2>{''.join(f'<p>{inline(p)}</p>' for p in f['body'])}</div>
      <div class="feature__shot">{meter(code) if f['shot'] == 'meter' else phone(f['shot'], shots[f['shot']], w=340)}</div>
    </div></section>"""
        for i, f in enumerate(h["features"]))
    nots = "".join(f"<li>{inline(x)}</li>" for x in h["nots"])
    gsrc = code if c["guides"] else "en"
    cards = h.get("guide_cards") or [(g["h1"], g["teaser"]) for g in C[gsrc]["guides"]]
    guide_cards = "".join(
        f'<li><a href="{href(guide_path(gsrc, g))}"{"" if gsrc == code else " hreflang=\"en\""}>'
        f'{thumb(g)}<span><b>{e(title)}</b><em>{e(teaser)}</em></span></a></li>'
        for g, (title, teaser) in list(zip(C[gsrc]["guides"], cards))[:HOME_GUIDES])
    graph = {"@context": "https://schema.org", "@graph": [app_ld(code), {
        "@type": "WebSite", "name": c["app_name"], "alternateName": h["alt_names"],
        "url": abs_url(home_path(code)), "inLanguage": code}]}
    sm = h["simple"]
    simple = f"""<section class="simple"><div class="wrap wide">
    <p class="kicker">{e(sm['kicker'])}</p>
    <h2>{e(sm['h2'])}</h2>
    <p class="lead">{inline(sm['lead'])}</p>
    <ul class="ticks">{''.join(f"<li>{inline(x)}</li>" for x in sm['points'])}</ul>
    <p>{inline(sm['more'])}</p>
  </div></section>"""
    body = f"""{header(code, alts)}
<main id="main">
  <section class="hero"><div class="wrap wide hero__grid">
    <div class="hero__text">
      <p class="kicker">{e(h['kicker'])}</p>
      <h1>{e(h['h1'])}</h1>
      <p class="lead">{inline(h['lead'])}</p>
      {play_badge(code)}
    </div>
    <div class="hero__shot">{phone(h['hero_shot'], shots[h['hero_shot']], eager=True, w=400, toast_code=code)}</div>
  </div></section>

  {simple}

  {feats}

  <section class="band"><div class="wrap wide">
    <h2>{e(h['nots_h2'])}</h2>
    <p class="lead">{inline(h['nots_lead'])}</p>
    <ul class="ticks">{nots}</ul>
    <p><a href="{href(LEGAL[code]['privacy'])}">{e(h['privacy_link'])}</a></p>
  </div></section>

  <section><div class="wrap wide">
    <h2>{e(h['guides_h2'])}</h2>
    <p class="lead">{e(h['guides_lead'])}</p>
    <ul class="tiles cols">{guide_cards}</ul>
    <p><a href="{href(guides_path(code))}">{e(u['all_guides'])}</a></p>
  </div></section>

  <section><div class="wrap">
    <h2>{e(u['faq'])}</h2>
    {faq_block(h['faq'])}
  </div></section>

  <section class="final"><div class="wrap">
    <h2>{e(h['final_h2'])}</h2>
    <p class="lead">{e(h['final_body'])}</p>
    {play_badge(code)}
  </div></section>
</main>
{footer(code)}"""
    return head(code, home_path(code), h["title"], h["desc"], alts, extra=ld(graph) + faq_ld(h["faq"])) + body


# ---------------------------------------------------------------- Anleitungen

def block(code: str, b) -> str:
    if isinstance(b, str):
        return f"<p>{inline(b)}</p>"
    if "steps" in b:
        return '<ol class="steps">' + "".join(f"<li>{inline(x)}</li>" for x in b["steps"]) + "</ol>"
    if "list" in b:
        return "<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b["list"]) + "</ul>"
    if "note" in b:
        return f'<p class="note">{inline(b["note"])}</p>'
    if "table" in b:
        head_, *rows = b["table"]
        th = "".join(f'<th scope="col">{e(x)}</th>' for x in head_)
        trs = "".join("<tr>" + "".join(f"<td>{inline(x)}</td>" for x in r) + "</tr>" for r in rows)
        return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
    if "calc" in b:
        # Rechenweg: Zeilen (Bezeichnung, Betrag), letzte Zeile ist das Ergebnis.
        rows = b["calc"]
        trs = "".join(
            f'<tr{" class=\"sum\"" if i == len(rows) - 1 else ""}><th scope="row">{inline(a)}</th><td>{e(v)}</td></tr>'
            for i, (a, v) in enumerate(rows))
        cap = f"<caption>{e(b['caption'])}</caption>" if b.get("caption") else ""
        return f'<table class="calc">{cap}<tbody>{trs}</tbody></table>'
    if "formula" in b:
        return f'<p class="formula">{inline(b["formula"])}</p>'
    if "download" in b:  # Knopf zum Herunterladen (seit 25.11.2026, Druckvorlage)
        label, path, meta = b["download"]
        return (f'<p class="download"><a class="btn" href="{href(path)}" download>{e(label)}</a>'
                f' <span class="download__meta">{e(meta)}</span></p>')
    if "pages" in b:  # Vorschaubilder von Druckseiten nebeneinander
        imgs = "".join(f'<img src="{href("/img/" + src)}" width="909" height="1287" alt="{e(alt)}" loading="lazy" decoding="async">'
                       for src, alt in b["pages"])
        return f'<div class="print-pages">{imgs}</div>'
    if "shot" in b:
        return f'<div class="guide-shot">{phone(b["shot"], b["alt"])}</div>'
    raise ValueError(f"Unbekannter Block: {b}")


def rechner(code: str, t: dict) -> str:
    """Tagesbudget-Rechner (seit 25.11.2026): rechnet nur im Browser (js/rechner.js), speichert nichts.
    Ohne JavaScript bleibt er verborgen; die Rechenbeispiele der Anleitung stehen weiter als Text da."""
    play = f"https://play.google.com/store/apps/details?id={PLAY_ID}&hl={PLAY_HL[code]}&referrer=utm_source%3Dwebsite%26utm_campaign%3D{code}"
    cfg = json.dumps({k: t[k] for k in ("locale", "cur", "until", "over_days", "ok", "fast", "over", "fixed_over", "empty", "bar_hint")}, ensure_ascii=False)

    def field(fid: str, label: str, hint: str = "", kind: str = "money") -> str:
        attrs = ('inputmode="decimal" autocomplete="off" placeholder="0"' if kind == "money"
                 else 'inputmode="numeric" autocomplete="off" placeholder="1" maxlength="2"')
        h = f'<span class="calc-tool__hint">{e(hint)}</span>' if hint else ""
        suffix = f'<span class="calc-tool__cur" aria-hidden="true">{e(t["cur"])}</span>' if kind == "money" and t["cur"] else ""
        return (f'<label class="calc-tool__field" for="rt-{fid}"><span>{e(label)}</span>{h}'
                f'<span class="calc-tool__input"><input id="rt-{fid}" type="text" {attrs}>{suffix}</span></label>')

    def post(i: int, label: str, hint: str = "", yearly: bool = False) -> str:
        fid = f"post{i}"
        kind = 'data-yearly="1"' if yearly else 'data-fixed="1"'
        h = f'<small>{e(hint)}</small>' if hint else ""
        suffix = f'<span class="calc-tool__cur" aria-hidden="true">{e(t["cur"])}</span>' if t["cur"] else ""
        return (f'<label class="calc-tool__post" for="rt-{fid}"><span>{e(label)}{h}</span>'
                f'<span class="calc-tool__input"><input id="rt-{fid}" {kind} type="text" inputmode="decimal" '
                f'autocomplete="off" placeholder="0">{suffix}</span></label>')

    posts = t["posts"]
    main = "".join(post(i, *x) for i, x in enumerate(posts["main"]))
    more = "".join(post(i + 20, *x) for i, x in enumerate(posts["more"]))
    yearly = post(40, t["yearly"], t["yearly_hint"], yearly=True)
    return f"""<section class="calc-tool" id="rechner" aria-labelledby="rt-h" hidden>
        <h2 id="rt-h">{e(t['h'])}</h2>
        {field('income', t['income'], t['income_hint'])}
        <fieldset class="calc-tool__posts">
          <legend>{e(t['posts_h'])}<small>{e(t['posts_hint'])}</small></legend>
          {main}
          <details class="calc-tool__more"><summary>{e(t['posts_more'])}</summary>{more}{yearly}</details>
          <p class="calc-tool__fixedsum"><span>{e(t['fixed_sum'])}</span> <b id="rt-fixedsum">–</b></p>
        </fieldset>
        <div class="calc-tool__grid calc-tool__spent">
          {field('spent', t['spent'], t['spent_hint'])}
        </div>
        <details class="calc-tool__more"><summary>{e(t['more'])}</summary>
          <div class="calc-tool__grid">
            {field('start', t['start'], t['start_hint'], kind='day')}
          </div>
        </details>
        <div class="meter calc-tool__result in" role="status" aria-live="polite" aria-atomic="true">
          <span class="meter__label">{e(t['result'])}</span>
          <span class="meter__num" id="rt-avail">–</span>
          <span class="meter__bar"><i id="rt-fill" style="width:0"></i><b id="rt-mark" style="left:0"></b></span>
          <span class="calc-tool__perday" id="rt-perday"></span>
          <span class="meter__note" id="rt-note">{e(t['empty'])}</span>
        </div>
        <p class="calc-tool__app">{inline(t['app'])} <a href="{e(play)}">{e(t['app_link'])}</a></p>
        <p class="calc-tool__privacy">{e(t['privacy'])}</p>
        <script type="application/json" id="rt-cfg">{cfg}</script>
        <script src="{href('/js/rechner.js')}?v={STAMP}" defer></script>
      </section>"""


def thumb(g: dict) -> str:
    """Kachelbild links in Anleitungs-Kacheln (seit 29.11.2026, Gideon): img/kacheln/<id>.webp, rein dekorativ."""
    if (ROOT / "img" / "kacheln" / f"{g['id']}.webp").exists():
        return (f'<img class="tile-img" src="{href("/img/kacheln/" + g["id"] + ".webp")}" alt="" '
                f'width="96" height="96" loading="lazy" decoding="async">')
    return ""


def guide_alts(gid: str) -> dict[str, str]:
    return {c: guide_path(c, g) for c in LOCALES if (g := guide_by_id(c, gid))}


def related(code: str, g: dict) -> list[dict]:
    """Erst die in g["related"] genannten, dann die folgenden Anleitungen der Liste (ringsum)."""
    alle = C[code]["guides"]
    out = [x for rid in g.get("related", []) if (x := guide_by_id(code, rid))]
    i = alle.index(g)
    gleich = [x for x in alle[i + 1:] + alle[:i] if BR.HUB_OF[x["id"]] == BR.HUB_OF[g["id"]]]
    for x in gleich + alle[i + 1:] + alle[:i]:
        if len(out) >= RELATED:
            break
        if x not in out:
            out.append(x)
    return out[:RELATED]


def guide_page(code: str, g: dict) -> str:
    c = C[code]
    u = c["ui"]
    alts = guide_alts(g["id"])
    path = guide_path(code, g)
    toc = "".join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h, _ in g["sections"])
    secs = "".join(f'<h2 id="{sid}">{e(h)}</h2>' + "".join(block(code, b) for b in blocks)
                   for sid, h, blocks in g["sections"])
    app = g["app"]
    app_html = (f'<section class="app-box" aria-labelledby="app-h"><div class="app-box__text">'
                f'<p class="kicker">{e(u["with_app"])}</p><h2 id="app-h">{e(app["h2"])}</h2>'
                + "".join(block(code, b) for b in app["body"])
                + f'{play_badge(code)}'
                + f'<p class="app-box__more"><a href="{href(home_path(code))}">{e(u["app_more"])}</a></p></div>'
                + (f'<div class="app-box__shot">{phone(app["shot"], app["alt"])}</div>' if app.get("shot") else "")
                + "</section>")
    others = "".join(f'<li><a href="{href(guide_path(code, o))}">{e(o["h1"])}</a></li>'
                     for o in related(code, g)) + f'<li><a href="{href(guides_path(code))}">{e(u["all_guides"])}</a></li>'
    if g.get("tool"):  # Gideon 25.11.2026: oben nur ein Satz, dann sofort der Rechner; Erklärung darunter
        t = g["tool"]
        top_html = (f'<p class="lead tool-lead">{inline(t["lead"])}</p>' + rechner(code, t)
                    + f'<h2 id="so-rechnet">{e(t["explain_h"])}</h2><p class="answer">{inline(g["answer"])}</p>')
    else:
        top_html = f'<p class="lead answer">{inline(g["answer"])}</p>'
    hub = BR.HUB_OF[g["id"]]
    ht = BR.TEXT[code][hub]
    crumbs = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c["app_name"], "item": abs_url(home_path(code))},
        {"@type": "ListItem", "position": 2, "name": u["guides"], "item": abs_url(guides_path(code))},
        {"@type": "ListItem", "position": 3, "name": ht["name"], "item": abs_url(hub_path(code, hub))},
        {"@type": "ListItem", "position": 4, "name": g["h1"], "item": abs_url(path)}]})
    article = ld({"@context": "https://schema.org", "@type": "Article", "headline": g["h1"],
                  "description": g["desc"], "inLanguage": code, "dateModified": g["updated"],
                  "datePublished": g["updated"], "url": abs_url(path), "mainEntityOfPage": abs_url(path),
                  "image": abs_url("/img/icon-512.png"),
                  "author": {"@type": "Organization", "name": "Nice Developments"},
                  "publisher": {"@type": "Organization", "name": "Nice Developments",
                                "logo": {"@type": "ImageObject", "url": abs_url("/img/icon-512.png")}}})
    body = f"""{header(code, alts, 'guides')}
<main id="main">
  <article class="guide">
    <div class="wrap">
      <nav class="crumbs" aria-label="{e(u['crumbs'])}"><a href="{href(home_path(code))}">{e(c['app_name'])}</a> / <a href="{href(guides_path(code))}">{e(u['guides'])}</a> / <a href="{href(hub_path(code, hub))}">{e(ht['name'])}</a></nav>
      <h1>{e(g['h1'])}</h1>
      {top_html}
      <p class="stand">{e(u['updated'])} {e(g['updated_label'])}</p>
      <nav class="toc" aria-label="{e(u['toc'])}"><p>{e(u['toc'])}</p><ol>{toc}<li><a href="#faq">{e(u['faq'])}</a></li></ol></nav>
      {secs}
      {app_html}
      <h2 id="faq">{e(u['faq'])}</h2>
      {faq_block(g['faq'])}
      <h2>{e(u['more_guides'])}</h2>
      <ul class="related">{others}</ul>
    </div>
  </article>
</main>
{footer(code)}"""
    return head(code, path, g["title"], g["desc"], alts, extra=article + crumbs + faq_ld(g["faq"]),
                og_type="article") + body


def guides_index(code: str) -> str:
    c = C[code]
    u = c["ui"]
    gi = c["guides_index"]
    alts = {x: guides_path(x) for x in GUIDED}
    card = lambda g: f'<li><a href="{href(guide_path(code, g))}">{thumb(g)}<span><b>{e(g["h1"])}</b><em>{e(g["teaser"])}</em></span></a></li>'
    cards_html = "".join(
        f'<h2 class="hub-h"><a href="{href(hub_path(code, hb))}">{e(BR.TEXT[code][hb]["name"])}</a></h2>'
        f'<ul class="tiles cols">{"".join(card(g) for g in hub_guides(code, hb))}</ul>'
        for hb in BR.ORDER)
    items = ld({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": abs_url(guide_path(code, g)), "name": g["h1"]}
        for i, g in enumerate(g for hb in BR.ORDER for g in hub_guides(code, hb))]})
    body = f"""{header(code, alts, 'guides')}
<main id="main">
  <div class="wrap">
    <h1>{e(gi['h1'])}</h1>
    <p class="lead">{e(gi['lead'])}</p>
    {cards_html}
    <div class="app-box slim"><div class="app-box__text"><p class="kicker">{e(u['with_app'])}</p><p>{inline(gi['app'])}</p>{play_badge(code)}</div></div>
  </div>
</main>
{footer(code)}"""
    return head(code, guides_path(code), gi["title"], gi["desc"], alts, extra=items) + body


def hub_page(code: str, hub: str) -> str:
    c = C[code]
    u = c["ui"]
    t = BR.TEXT[code][hub]
    path = hub_path(code, hub)
    alts = {x: hub_path(x, hub) for x in GUIDED}
    gs = hub_guides(code, hub)
    cards = "".join(f'<li><a href="{href(guide_path(code, g))}">{thumb(g)}<span><b>{e(g["h1"])}</b><em>{e(g["teaser"])}</em></span></a></li>'
                    for g in gs)
    others = "".join(f'<li><a href="{href(hub_path(code, hb))}">{e(BR.TEXT[code][hb]["name"])}</a></li>'
                     for hb in BR.ORDER if hb != hub) + f'<li><a href="{href(guides_path(code))}">{e(u["all_guides"])}</a></li>'
    extra = ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": t["h1"], "description": t["desc"],
                "url": abs_url(path), "inLanguage": code,
                "hasPart": [{"@type": "Article", "headline": g["h1"], "url": abs_url(guide_path(code, g))} for g in gs]})
    extra += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c["app_name"], "item": abs_url(home_path(code))},
        {"@type": "ListItem", "position": 2, "name": u["guides"], "item": abs_url(guides_path(code))},
        {"@type": "ListItem", "position": 3, "name": t["name"], "item": abs_url(path)}]})
    intro = "".join(f'<p{" class=\"lead\"" if i == 0 else ""}>{inline(x)}</p>' for i, x in enumerate(t["intro"]))
    body = f"""{header(code, alts, 'guides')}
<main id="main">
  <div class="wrap">
    <nav class="crumbs" aria-label="{e(u['crumbs'])}"><a href="{href(home_path(code))}">{e(c['app_name'])}</a> / <a href="{href(guides_path(code))}">{e(u['guides'])}</a></nav>
    <h1>{e(t['h1'])}</h1>
    {intro}
    <ul class="tiles cols">{cards}</ul>
    <h2>{e(BR.TEXT[code]['others_h'])}</h2>
    <ul class="related">{others}</ul>
  </div>
</main>
{footer(code)}"""
    return head(code, path, t["title"], t["desc"], alts, extra=extra) + body


# ---------------------------------------------------------------- Schreiben

STAMP = "dev"

# Chrome unter Windows trennt Deutsch nicht selbst: weiche Trennstellen fuer lange Woerter,
# nur im sichtbaren Teil ausserhalb von h1 und script.
WEICH = {"de": [("Haushaltsbuch", "Haushalts&shy;buch"), ("Fixkosten", "Fix&shy;kosten"),
                ("Versicherung", "Ver&shy;sicherung"), ("Berufsunfähigkeit", "Berufs&shy;unfähigkeit"),
                ("Gehaltseingang", "Gehalts&shy;eingang")]}


def trennen(code: str, page: str) -> str:
    regeln = WEICH.get(code)
    if not regeln:
        return page
    kopf, rumpf = page.split("<body>", 1)
    teile = re.split(r"(<h1[^>]*>.*?</h1>|<script[^>]*>.*?</script>|<[^>]+>)", rumpf, flags=re.S)
    for i in range(0, len(teile), 2):
        for alt, neu in regeln:
            teile[i] = teile[i].replace(alt, neu)
    return kopf + "<body>" + "".join(teile)


def write(path: str, content: str) -> None:
    target = ROOT / path.lstrip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8", newline="\n")


def main() -> None:
    global STAMP
    STAMP = hashlib.sha1(b"".join((ROOT / f).read_bytes() for f in ("css/site.css", "js/site.js", "js/rechner.js"))).hexdigest()[:8]  # auch JS, sonst bleibt alte site.js im Cache
    pages: list[tuple[str, dict[str, str]]] = []
    for code in LOCALES:
        write(home_path(code), trennen(code, home(code)))
        pages.append((home_path(code), {x: home_path(x) for x in LOCALES}))
        if code not in GUIDED:
            continue
        write(guides_path(code), trennen(code, guides_index(code)))
        pages.append((guides_path(code), {x: guides_path(x) for x in GUIDED}))
        for g in C[code]["guides"]:
            write(guide_path(code, g), trennen(code, guide_page(code, g)))
            pages.append((guide_path(code, g), guide_alts(g["id"])))
        for hb in BR.ORDER:
            write(hub_path(code, hb), trennen(code, hub_page(code, hb)))
            pages.append((hub_path(code, hb), {x: hub_path(x, hb) for x in GUIDED}))

    urls = []
    for path, alts in pages:
        x = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{abs_url(p)}"/>' for c, p in alts.items())
        if "en" in alts:
            x += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(alts["en"])}"/>'
        urls.append(f"  <url>\n    <loc>{abs_url(path)}</loc>{x}\n  </url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(
        "# Startseite und Anleitungen sind indexierbar und stehen in der Sitemap.\n"
        "# Datenschutz, Impressum, Privacy und Imprint tragen weiter noindex (Name und Anschrift).\n"
        f"User-agent: *\nAllow: /\nDisallow: {BASE}/tools/\n\nSitemap: {abs_url('/sitemap.xml')}\n",
        encoding="utf-8", newline="\n")
    print(f"{len(urls)} Seiten gebaut, Stempel {STAMP}")


if __name__ == "__main__":
    main()
