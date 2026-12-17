#!/usr/bin/env python3
"""Baut die statische Seite matzerunner8.github.io.

Aufruf:  python build.py
Liest die Texte aus content.py und die Bilder aus den Projektordnern daneben
(..\\SnitchBoxWin, ..\\RAMDiskBox, ...). Erzeugt HTML, Bilder, Vorschaubilder,
sitemap.xml und robots.txt in diesem Ordner. Braucht Python 3 mit Pillow.
"""
import hashlib
import html
import json
import secrets
import shutil
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from content import SITE, SMARTSCREEN, TOOLS

ROOT = Path(__file__).resolve().parent
PROJ = ROOT.parent
BASE = "https://matzerunner8.github.io"
GH = "https://github.com/MatzeRunner8"
KOFI = "https://ko-fi.com/C5H12AP4UV"
MIT = {"url": "https://opensource.org/licenses/MIT", "en": "MIT license", "de": "MIT-Lizenz"}
TODAY = date.today().isoformat()
LANGS = ("en", "de")
FONT = Path("C:/Windows/Fonts")

# Google-Search-Console-Bestätigung (Inhalt des meta-Tags), leer = keins
GOOGLE_VERIFICATION = (ROOT / "google-verification.txt").read_text(encoding="utf-8").strip() \
    if (ROOT / "google-verification.txt").exists() else ""
BING_VERIFICATION = (ROOT / "bing-verification.txt").read_text(encoding="utf-8").strip() \
    if (ROOT / "bing-verification.txt").exists() else ""

BOX_SVG = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3 28 9.5v13L16 29 4 22.5v-13Z" '
           'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><path d="M4 9.5 16 16l12-6.5M16 16v13" '
           'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/></svg>')

KEYS = {"en": [("F3", "View"), ("F4", "Edit"), ("F5", "Copy"), ("F6", "Move"), ("F7", "New folder"), ("F8", "Delete")],
        "de": [("F3", "Ansicht"), ("F4", "Bearbeiten"), ("F5", "Kopieren"), ("F6", "Verschieben"), ("F7", "Neuer Ordner"), ("F8", "Löschen")]}


def esc(s):
    return html.escape(s, quote=True)


def url(lang, slug=""):
    p = ("/de/" if lang == "de" else "/") + (slug + "/" if slug else "")
    return BASE + p


def path(lang, slug=""):
    return ("/de/" if lang == "de" else "/") + (slug + "/" if slug else "")


# ---------------------------------------------------------------- Bilder

_done = {}


def web_image(src_rel, slug, max_w=1600, suffix=""):
    """Bild aus dem Projektordner verkleinern und als WebP ablegen; liefert (Pfad, Breite, Höhe)."""
    key = (src_rel, max_w, suffix)
    if key in _done:
        return _done[key]
    src = PROJ / src_rel
    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    name = Path(src_rel).stem
    if "/en/" in src_rel or "/de/" in src_rel:   # SnitchBox: en/alert.png, de/alert.png
        name = Path(src_rel).parent.name + "-" + name
    out = ROOT / "img" / slug / f"{name}{suffix}.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp_l, tmp_q = out.with_suffix(".l.webp"), out.with_suffix(".q.webp")
    im.save(tmp_l, "WEBP", lossless=True, method=6)
    im.save(tmp_q, "WEBP", quality=90, method=6)
    use = tmp_l if tmp_l.stat().st_size <= tmp_q.stat().st_size * 1.25 else tmp_q
    shutil.move(use, out)
    for t in (tmp_l, tmp_q):
        t.unlink(missing_ok=True)
    res = (f"/img/{slug}/{out.name}", im.width, im.height)
    _done[key] = res
    return res


def load_icon(ico_rel, size):
    ico = Image.open(PROJ / ico_rel)
    sizes = sorted(ico.info.get("sizes", {ico.size}))
    ico.size = sizes[-1]
    im = ico.convert("RGBA")
    return im.resize((size, size), Image.LANCZOS) if im.width != size else im


def icon_png(tool):
    out = ROOT / "img" / tool["slug"] / "icon.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    load_icon(tool["icon"], 128).save(out, optimize=True)
    return f"/img/{tool['slug']}/icon.png"


def font(bold, size):
    return ImageFont.truetype(str(FONT / ("segoeuib.ttf" if bold else "segoeui.ttf")), size)


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def wrap_text(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def og_background(accent):
    W, H = 1280, 640
    img = Image.new("RGB", (W, H), (13, 15, 20))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse((-260, 260, 760, 980), fill=hex_rgb(accent))
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    return Image.blend(img, glow, 0.38)


def rounded(im, r):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0), mask)
    return out


def og_image(tool, lang):
    t = tool[lang]
    W, H = 1280, 640
    img = og_background(tool["accent"]).convert("RGBA")
    d = ImageDraw.Draw(img)
    # rechts: Bildschirmfoto oder (Total Kopierer) Funktionstasten
    if tool["images"]:
        shot = Image.open(PROJ / tool["images"][0][lang]).convert("RGB")
        h = 500
        w = round(shot.width * h / shot.height)
        if w > 760:
            w = 760
            h = round(shot.height * w / shot.width)
        shot = rounded(shot.resize((w, h), Image.LANCZOS), 16)
        x, y = 690, (H - h) // 2
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((x + 10, y + 18, x + w + 10, y + h + 18), 18, fill=(0, 0, 0, 150))
        img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(18)))
        img.alpha_composite(shot, (x, y))
        d = ImageDraw.Draw(img)
    else:
        fk, fl = font(True, 30), font(False, 22)
        x0, y0, kw, kh, gap = 720, 150, 160, 96, 22
        for i, (k, lab) in enumerate(tool.get("keys", KEYS)[lang]):
            cx, cy = x0 + (i % 3) * (kw + gap), y0 + (i // 3) * (kh + gap + 40)
            d.rounded_rectangle((cx, cy + 6, cx + kw, cy + kh + 6), 14, fill=(0, 0, 0))
            d.rounded_rectangle((cx, cy, cx + kw, cy + kh), 14, fill=(38, 42, 52), outline=(70, 76, 90), width=2)
            d.text((cx + kw / 2, cy + 36), k, font=fk, fill=hex_rgb(tool["accent"]), anchor="mm")
            d.text((cx + kw / 2, cy + 72), lab, font=fl, fill=(205, 210, 220), anchor="mm")
    # links: Symbol, Name, Slogan
    img.alpha_composite(load_icon(tool["icon"], 112), (72, 78))
    d.text((72, 222), tool["name"], font=font(True, 70), fill=(255, 255, 255))
    fy = 320
    for line in wrap_text(d, t["tagline"], font(False, 32), 580)[:3]:
        d.text((72, fy), line, font=font(False, 32), fill=(214, 219, 228))
        fy += 44
    small = font(False, 24)
    free = {"en": "Free · Open source · Windows", "de": "Kostenlos · Quelloffen · Windows"}[lang]
    d.text((72, 528), free, font=small, fill=(160, 168, 182))
    d.text((72, 564), "matzerunner8.github.io", font=font(True, 24), fill=hex_rgb(tool["accent"]))
    out = ROOT / "og" / f"{tool['slug']}-{lang}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, optimize=True)
    return f"{BASE}/og/{out.name}"


def og_home(lang):
    s = SITE[lang]
    img = og_background("#3e63dd").convert("RGBA")
    d = ImageDraw.Draw(img)
    d.text((72, 70), "justbox", font=font(True, 96), fill=(255, 255, 255))
    y = 210
    for line in wrap_text(d, s["hero_h1"], font(False, 44), 1100)[:2]:
        d.text((72, y), line, font=font(False, 44), fill=(220, 225, 235))
        y += 58
    x, step = 72, min(186, (1280 - 2 * 72 - 96) // max(1, len(TOOLS) - 1))
    for tool in TOOLS:
        img.alpha_composite(load_icon(tool["icon"], 96), (x, 380))
        d.text((x + 48, 500), tool.get("short_name", tool["name"]), font=font(False, 20), fill=(190, 196, 208), anchor="mm")
        x += step
    d.text((72, 564), "matzerunner8.github.io", font=font(True, 24), fill=(120, 150, 255))
    out = ROOT / "og" / f"home-{lang}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, optimize=True)
    return f"{BASE}/og/{out.name}"


# ---------------------------------------------------------------- HTML

def css_version():
    return hashlib.sha1((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]


def head(lang, title, meta, slug, og, ld, accent=None):
    s = SITE[lang]
    verif = ""
    if GOOGLE_VERIFICATION:
        verif += f'\n<meta name="google-site-verification" content="{esc(GOOGLE_VERIFICATION)}">'
    if BING_VERIFICATION:
        verif += f'\n<meta name="msvalidate.01" content="{esc(BING_VERIFICATION)}">'
    style = f' style="--accent:{accent}"' if accent else ""
    other = "de" if lang == "en" else "en"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{url(lang, slug)}">
<link rel="alternate" hreflang="en" href="{url('en', slug)}">
<link rel="alternate" hreflang="de" href="{url('de', slug)}">
<link rel="alternate" hreflang="x-default" href="{url('en', slug)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="justbox">
<meta property="og:locale" content="{'de_DE' if lang == 'de' else 'en_US'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{url(lang, slug)}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v={css_version()}">{verif}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body{style}>
<a class="skip" href="#main">{s['skip']}</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{path(lang)}">{BOX_SVG}<span>justbox</span></a>
    <nav aria-label="Main">
      <a href="{path(lang)}#tools">{s['nav_tools']}</a>
      <a href="{GH}">GitHub</a>
      <a class="lang" href="{path(other, slug)}" hreflang="{other}" lang="{other}">{SITE[other]['lang_name']}</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def foot(lang):
    s = SITE[lang]
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <p><strong>justbox</strong> · <a href="{GH}">GitHub</a> · <a href="{KOFI}">Ko-fi</a> · <a href="{path('de' if lang == 'en' else 'en')}" hreflang="{'de' if lang == 'en' else 'en'}">{s['lang_switch']}</a></p>
    <p class="small">{s['footer']}</p>
  </div>
</footer>
</body>
</html>
"""


def write(rel, text):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")


def keycaps(tool, lang, cls="keys"):
    # Tools ohne Bildschirmfotos: eigene Tasten aus content.py ("keys"), sonst die Funktionstasten
    caps = "".join(f'<span class="key"><b>{k}</b>{esc(lab)}</span>' for k, lab in tool.get("keys", KEYS)[lang])
    return f'<div class="{cls}" aria-hidden="true">{caps}</div>'


def card(tool, lang, icons):
    t = tool[lang]
    if tool["images"]:
        src, w, h = web_image(tool["images"][tool.get("thumb", 0)][lang], tool["slug"], 760, "-thumb")
        shot = f'<div class="card-shot"><img src="{src}" alt="" width="{w}" height="{h}" loading="lazy"></div>'
    else:
        shot = f'<div class="card-shot">{keycaps(tool, lang)}</div>'
    return f"""      <a class="card" href="{path(lang, tool['slug'])}" style="--accent:{tool['accent']}">
        {shot}
        <div class="card-body">
          <div class="card-head"><img class="icon" src="{icons[tool['slug']]}" alt="" width="40" height="40"><h3>{esc(tool['name'])}</h3></div>
          <p class="card-short">{esc(t['short'])}</p>
          <p>{esc(t['tagline'])}</p>
          <span class="more">{SITE[lang]['more']} <span aria-hidden="true">→</span></span>
        </div>
      </a>
"""


def home(lang, icons):
    s = SITE[lang]
    og = og_home(lang)
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "justbox", "url": url(lang),
          "inLanguage": lang, "description": s["site_meta"],
          "author": {"@type": "Person", "name": "justbox", "url": GH}}
    chips = {"en": ["Free and open source", "No telemetry", "Portable", "Windows 10/11"],
             "de": ["Kostenlos und quelloffen", "Keine Telemetrie", "Portabel", "Windows 10/11"]}[lang]
    body = head(lang, s["site_title"], s["site_meta"], "", og, ld)
    body += f"""<section class="hero wrap">
  <h1>{esc(s['hero_h1'])}</h1>
  <p class="lead">{esc(s['hero_p'])}</p>
  <ul class="chips">{''.join(f'<li>{esc(c)}</li>' for c in chips)}</ul>
</section>
<section id="tools" class="wrap">
  <h2>{esc(s['tools_h2'])}</h2>
  <div class="grid">
{''.join(card(t, lang, icons) for t in TOOLS)}  </div>
</section>
<section class="wrap about">
  <div>
    <h2>{esc(s['about_h2'])}</h2>
    <p>{s['about_p']}</p>
  </div>
  <div class="kofi">
    <p>{esc(s['kofi'])}</p>
    <a class="btn" href="{KOFI}">☕ {esc(s['kofi_btn'])}</a>
  </div>
</section>
"""
    body += foot(lang)
    write(("de/" if lang == "de" else "") + "index.html", body)


def figure(img, lang, slug, cls=""):
    src, w, h = web_image(img[lang], slug)
    return (f'<figure class="{cls}"><a href="{src}"><img src="{src}" alt="{esc(img["alt"][lang])}" width="{w}" height="{h}" '
            f'loading="{"eager" if cls == "hero-shot" else "lazy"}"></a><figcaption>{esc(img["cap"][lang])}</figcaption></figure>')


def tool_page(tool, lang, icons):
    s, t, slug = SITE[lang], tool[lang], tool["slug"]
    og = og_image(tool, lang)
    rel = f"{GH}/{tool['repo']}/releases/latest"
    repo = f"{GH}/{tool['repo']}"
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": tool["name"],
          "description": t["meta"], "url": url(lang, slug), "applicationCategory": tool["category"],
          "operatingSystem": "Windows 10, Windows 11", "softwareVersion": tool["version"].split(" ")[0],
          "downloadUrl": rel, "license": tool.get("license", MIT)["url"], "isAccessibleForFree": True,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
          "author": {"@type": "Person", "name": "justbox", "url": GH}, "image": og, "inLanguage": lang,
          "codeRepository": repo}
    if tool["images"]:
        ld["screenshot"] = BASE + web_image(tool["images"][0][lang], slug)[0]
    badges = [s["free"], tool.get("license", MIT)[lang]] + tool["badges"][lang] + [f"{s['latest']} {tool['version']}"]
    body = head(lang, t["title"], t["meta"], slug, og, ld, tool["accent"])
    body += f"""<nav class="crumbs wrap" aria-label="Breadcrumb"><a href="{path(lang)}">justbox</a> <span aria-hidden="true">›</span> {esc(tool['name'])}</nav>
<section class="tool-hero wrap">
  <div class="tool-title">
    <img class="icon" src="{icons[slug]}" alt="" width="72" height="72">
    <div><h1>{esc(tool['name'])}</h1><p class="tagline">{esc(t['tagline'])}</p></div>
  </div>
  <p class="intro">{t['intro']}</p>
  <ul class="badges">{''.join(f'<li>{esc(b)}</li>' for b in badges)}</ul>
  <div class="actions">
    <a class="btn primary" href="{rel}">⬇ {esc(s['download'])}</a>
    <a class="btn" href="{repo}">{esc(s['source'])}</a>
  </div>
</section>
"""
    if tool["images"]:
        body += '<div class="wrap">' + figure(tool["images"][0], lang, slug, "hero-shot") + "</div>\n"
    else:
        body += f'<div class="wrap">{keycaps(tool, lang, "keys big")}</div>\n'
    req = "".join(f"<li>{r}</li>" for r in t["req"])
    body += f"""<section class="wrap split">
  <div>
    <h2>{esc(s['features'])}</h2>
    <ul class="features">{''.join(f'<li>{f}</li>' for f in t['features'])}</ul>
  </div>
  <aside class="box">
    <h2>{esc(s['req'])}</h2>
    <ul>{req}</ul>
    <a class="btn primary wide" href="{rel}">⬇ {esc(s['download'])}</a>
  </aside>
</section>
"""
    if len(tool["images"]) > 1:
        figs = "".join(figure(i, lang, slug) for i in tool["images"][1:])
        body += f"""<section class="wrap">
  <h2>{esc(s['screens'])}</h2>
  <div class="gallery">{figs}</div>
</section>
"""
    inst = "".join(f"<li>{i}</li>" for i in t["install"] + [esc(SMARTSCREEN[lang])])
    notes = "".join(f"<li>{n}</li>" for n in t["notes"])
    disc = f'<p class="disclaimer">{esc(t["disclaimer"])}</p>' if t["disclaimer"] else ""
    others = "".join(
        f'<li><a href="{path(lang, o["slug"])}"><img src="{icons[o["slug"]]}" alt="" width="28" height="28">'
        f'<span><strong>{esc(o["name"])}</strong><small>{esc(o[lang]["short"])}</small></span></a></li>'
        for o in TOOLS if o is not tool)
    body += f"""<section class="wrap">
  <h2>{esc(s['install'])}</h2>
  <ul class="plain">{inst}</ul>
  <p><a class="btn primary" href="{rel}">⬇ {esc(s['download'])}</a></p>
</section>
<section class="wrap">
  <h2>{esc(s['notes'])}</h2>
  <ul class="plain">{notes}</ul>
  {disc}
</section>
<section class="wrap">
  <h2>{esc(s['other_tools'])}</h2>
  <ul class="others">{others}</ul>
</section>
"""
    body += foot(lang)
    write(("de/" if lang == "de" else "") + f"{slug}/index.html", body)


def not_found(icons):
    parts = []
    for lang in LANGS:
        s = SITE[lang]
        parts.append(f'<div lang="{lang}"><h1>{esc(s["not_found"])}</h1><p>{esc(s["not_found_p"])}</p>'
                     f'<p><a class="btn" href="{path(lang)}">{esc(s["back_home"])}</a></p></div>')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}
    body = head("en", "404 – justbox", SITE["en"]["site_meta"], "", f"{BASE}/og/home-en.png", ld)
    body = body.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">')
    body += f'<section class="wrap hero nf">{"".join(parts)}</section>\n' + foot("en")
    write("404.html", body)


def sitemap():
    rows = []
    for slug in [""] + [t["slug"] for t in TOOLS]:
        for lang in LANGS:
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l, slug)}"/>' for l in LANGS)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en", slug)}"/>'
            rows.append(f"  <url>\n    <loc>{url(lang, slug)}</loc>\n    <lastmod>{TODAY}</lastmod>{alts}\n  </url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")


def indexnow_key():
    keys = [p for p in ROOT.glob("*.txt") if len(p.stem) == 32 and p.read_text().strip() == p.stem]
    if keys:
        return keys[0].stem
    k = secrets.token_hex(16)
    write(f"{k}.txt", k)
    return k


def main():
    icons = {t["slug"]: icon_png(t) for t in TOOLS}
    for lang in LANGS:
        home(lang, icons)
        for t in TOOLS:
            tool_page(t, lang, icons)
    not_found(icons)
    sitemap()
    write(".nojekyll", "")
    key = indexnow_key()
    urls = [url(l, s) for s in [""] + [t["slug"] for t in TOOLS] for l in LANGS]
    write("indexnow-urls.json", json.dumps({"host": "matzerunner8.github.io", "key": key,
                                            "keyLocation": f"{BASE}/{key}.txt", "urlList": urls}, indent=2))
    print(f"fertig: {len(urls)} Seiten, IndexNow-Schlüssel {key}")


if __name__ == "__main__":
    main()
