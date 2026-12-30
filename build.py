#!/usr/bin/env python3
"""Baut die statische Seite matzerunner8.github.io.

Aufruf:  python build.py
Liest die Texte aus content.py und die Bilder aus den Projektordnern daneben
(..\\SnitchBoxWin, ..\\RAMDiskBox, ...) und aus shots\\. Erzeugt HTML, Bilder, Vorschaubilder,
sitemap.xml und robots.txt in diesem Ordner. Braucht Python 3 mit Pillow.
"""
import hashlib
import html
import json
import secrets
import shutil
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from content import SITE, SMARTSCREEN, TOOLS

ROOT = Path(__file__).resolve().parent
PROJ = ROOT.parent
BASE = "https://matzerunner8.github.io"
GH = "https://github.com/MatzeRunner8"
KOFI = "https://ko-fi.com/C5H12AP4UV"
MIT = "https://opensource.org/licenses/MIT"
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


def esc(s):
    return html.escape(s, quote=True)


def url(lang, slug=""):
    p = ("/de/" if lang == "de" else "/") + (slug + "/" if slug else "")
    return BASE + p


def path(lang, slug=""):
    return ("/de/" if lang == "de" else "/") + (slug + "/" if slug else "")


# ---------------------------------------------------------------- Bilder

_done = {}


def web_image(src_rel, slug, max_w=1600):
    """Bild aus dem Projektordner verkleinern und als WebP ablegen; liefert (Pfad, Breite, Höhe)."""
    key = (src_rel, max_w)
    if key in _done:
        return _done[key]
    src = PROJ / src_rel
    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    name = Path(src_rel).stem
    if "/en/" in src_rel or "/de/" in src_rel:   # SnitchBox: en/alert.png, de/alert.png
        name = Path(src_rel).parent.name + "-" + name
    out = ROOT / "img" / slug / f"{name}.webp"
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


KRAFT, INK, BG = (216, 172, 114), (29, 23, 16), (21, 23, 26)


def label_font(size, weight="Bold"):
    f = ImageFont.truetype(str(FONT / "bahnschrift.ttf"), size)
    f.set_variation_by_name(weight)
    return f


def rounded(im, r):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0), mask)
    return out


def og_label(d, lang, y=520):
    """Kraftpapier-Etikett unten links, wie auf der Seite."""
    f1, f2 = font(True, 24), label_font(26, "SemiBold")
    a, b = SITE[lang]["og_line"], "matzerunner8.github.io"
    w = int(max(d.textlength(a, font=f1), d.textlength(b, font=f2))) + 44
    d.rounded_rectangle((72, y, 72 + w, y + 84), 6, fill=KRAFT)
    d.text((94, y + 25), b, font=f2, fill=INK, anchor="lm")
    d.text((94, y + 59), a, font=f1, fill=INK, anchor="lm")


def og_image(tool, lang):
    t = tool[lang]
    W, H = 1280, 640
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    # rechts: Bildschirmfoto (läuft rechts aus dem Bild) oder Tasten
    if tool["images"]:
        shot = Image.open(PROJ / tool["images"][0][lang]).convert("RGB")
        if shot.width / shot.height > 1.55:
            h = 520
            w = round(shot.width * h / shot.height)
        else:
            w = 520 if shot.width > shot.height else 500
            h = round(shot.height * w / shot.width)
        shot = rounded(shot.resize((w, h), Image.LANCZOS), 14)
        x, y = 700, (H - h) // 2
        d.rounded_rectangle((x - 2, y - 2, x + w + 1, y + h + 1), 15, fill=(62, 67, 75))
        img.alpha_composite(shot.crop((0, 0, min(w, W - x), h)), (x, y))
    else:
        keys = tool["keys"][lang]
        fk, fl = label_font(46), font(False, 21)
        x0, y0, kw, kh, gap = 712, 172, 152, 128, 20
        for i, (k, lab) in enumerate(keys):
            cx, cy = x0 + (i % 3) * (kw + gap), y0 + (i // 3) * (kh + gap + 10)
            d.rounded_rectangle((cx, cy, cx + kw, cy + kh + 7), 12, fill=(12, 13, 15))
            d.rounded_rectangle((cx, cy, cx + kw, cy + kh), 12, fill=(38, 41, 46), outline=(66, 71, 79), width=2)
            d.text((cx + kw / 2, cy + 50), k, font=fk, fill=KRAFT, anchor="mm")
            d.text((cx + kw / 2, cy + 97), lab, font=fl, fill=(205, 207, 210), anchor="mm")
    # links: Symbol, Name, Slogan
    img.alpha_composite(load_icon(tool["icon"], 104), (72, 72))
    d.text((72, 200), tool["name"], font=label_font(72), fill=(240, 238, 234))
    fy = 304
    for line in wrap_text(d, t["tagline"], font(False, 34), 580)[:4]:
        d.text((72, fy), line, font=font(False, 34), fill=(190, 193, 198))
        fy += 46
    og_label(d, lang)
    out = ROOT / "og" / f"{tool['slug']}-{lang}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, optimize=True)
    return f"{BASE}/og/{out.name}"


def og_home(lang):
    s = SITE[lang]
    img = Image.new("RGBA", (1280, 640), BG + (255,))
    d = ImageDraw.Draw(img)
    d.text((72, 62), "justbox", font=label_font(56), fill=KRAFT)
    y = 150
    for line in wrap_text(d, s["hero_h1"], label_font(62, "SemiBold"), 1130)[:3]:
        d.text((72, y), line, font=label_font(62, "SemiBold"), fill=(240, 238, 234))
        y += 74
    x, step = 72, (1280 - 2 * 72 - 96) // max(1, len(TOOLS) - 1)
    for tool in TOOLS:
        img.alpha_composite(load_icon(tool["icon"], 96), (x, 386))
        x += step
    og_label(d, lang)
    out = ROOT / "og" / f"home-{lang}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, optimize=True)
    return f"{BASE}/og/{out.name}"


# ---------------------------------------------------------------- HTML

def css_version():
    return hashlib.sha1((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]


def head(lang, title, meta, slug, og, ld):
    s = SITE[lang]
    verif = ""
    if GOOGLE_VERIFICATION:
        verif += f'\n<meta name="google-site-verification" content="{esc(GOOGLE_VERIFICATION)}">'
    if BING_VERIFICATION:
        verif += f'\n<meta name="msvalidate.01" content="{esc(BING_VERIFICATION)}">'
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
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#15171a">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v={css_version()}">{verif}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{s['skip']}</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{path(lang)}">{BOX_SVG}<span>justbox</span></a>
    <nav aria-label="{'Hauptmenü' if lang == 'de' else 'Main'}">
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
    <p class="foot-links"><a href="{path(lang)}">justbox</a> <a href="{GH}">GitHub</a> <a href="{KOFI}">Ko-fi</a> <a href="{path('de' if lang == 'en' else 'en')}" hreflang="{'de' if lang == 'en' else 'en'}" lang="{'de' if lang == 'en' else 'en'}">{s['lang_switch']}</a></p>
    <p>{s['footer']}</p>
  </div>
</footer>
</body>
</html>
"""


def write(rel, text):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")


def size_text(n, lang):
    if n < 1024 * 1024:
        return f"{round(n / 1024)} KB"
    mb = n / 1024 / 1024
    t = f"{mb:.0f}" if mb >= 10 else f"{mb:.1f}"
    return (t.replace(".", ",") if lang == "de" else t) + " MB"


def file_url(tool, f):
    return f"{GH}/{tool['repo']}/releases/download/{tool['tag']}/{f['file']}"


def keycaps(tool, lang, caption=False):
    # Tools ohne Bildschirmfotos zeigen Tasten bzw. Telegrammbytes aus content.py ("keys")
    keys = tool["keys"]
    caps = "".join(f'<span class="key"><b>{esc(k)}</b><span>{esc(lab)}</span></span>' for k, lab in keys[lang])
    box = f'<div class="stage"><div class="keys n{len(keys[lang])}" aria-hidden="true">{caps}</div></div>'
    return f'<figure>{box}<figcaption>{esc(keys["cap"][lang])}</figcaption></figure>' if caption else box


def index_list(tools, lang, icons):
    rows = "".join(
        f'<li><a href="{path(lang, t["slug"])}"><img src="{icons[t["slug"]]}" alt="" width="36" height="36">'
        f'<span><strong>{esc(t["name"])}</strong><small>{esc(t[lang]["short"])}</small></span></a></li>' for t in tools)
    return f'<ul class="index">{rows}</ul>'


def tool_row(tool, lang, icons, first):
    s, t, slug, main = SITE[lang], tool[lang], tool["slug"], tool["files"][0]
    link = path(lang, slug)
    if tool["images"]:
        src, w, h = web_image(tool["images"][0][lang], slug)
        pic = (f'<div class="stage"><img src="{src}" alt="{esc(tool["images"][0]["alt"][lang])}" width="{w}" height="{h}"'
               f'{"" if first else " loading=" + chr(34) + "lazy" + chr(34)}></div>')
    else:
        pic = keycaps(tool, lang)
    return f"""  <article class="row">
    <div class="row-text">
      <h3><img src="{icons[slug]}" alt="" width="44" height="44"><a href="{link}">{esc(tool['name'])}</a></h3>
      <p class="row-tag">{esc(t['tagline'])}</p>
      <ul class="points">{''.join(f'<li>{esc(p)}</li>' for p in t['points'])}</ul>
      <p class="actions"><a class="btn primary" href="{file_url(tool, main)}">{esc(s['download'])}<small>{size_text(main['size'], lang)}</small></a>
      <a class="btn" href="{link}" aria-label="{esc(s['more_about'].format(tool['name']))}">{esc(s['more'])}</a></p>
    </div>
    <a class="row-pic" href="{link}" tabindex="-1" aria-hidden="true">{pic}</a>
  </article>
"""


def home(lang, icons):
    s = SITE[lang]
    og = og_home(lang)
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "justbox", "url": url(lang),
          "inLanguage": lang, "description": s["site_meta"],
          "author": {"@type": "Person", "name": "justbox", "url": GH}}
    body = head(lang, s["site_title"], s["site_meta"], "", og, ld)
    shared = "".join(f"<div><h3>{esc(a)}</h3><p>{b}</p></div>" for a, b in s["shared"])
    body += f"""<section class="wrap hero">
  <div>
    <h1>{esc(s['hero_h1']).replace('. ', '. <span>', 1)}</span></h1>
    <p class="lead">{esc(s['hero_p'])}</p>
  </div>
  {index_list(TOOLS, lang, icons)}
</section>
<section id="tools" class="wrap rows">
  <h2>{esc(s['tools_h2'])}</h2>
{''.join(tool_row(t, lang, icons, i == 0) for i, t in enumerate(TOOLS))}</section>
<section class="wrap">
  <h2>{esc(s['shared_h2'])}</h2>
  <div class="facts">{shared}</div>
</section>
<section class="wrap about">
  <div><h2>{esc(s['about_h2'])}</h2>
  <p>{s['about_p']} {esc(s['kofi'])}</p></div>
  <a class="btn" href="{KOFI}">{esc(s['kofi_btn'])}</a>
</section>
"""
    body += foot(lang)
    write(("de/" if lang == "de" else "") + "index.html", body)


def figure(img, lang, slug, eager=False):
    src, w, h = web_image(img[lang], slug)
    return (f'<figure><a class="stage" href="{src}" title="{esc(SITE[lang]["zoom"])}"><img src="{src}" alt="{esc(img["alt"][lang])}" '
            f'width="{w}" height="{h}"{"" if eager else LAZY}></a><figcaption>{esc(img["cap"][lang])}</figcaption></figure>')


LAZY = ' loading="lazy"'


def tool_page(tool, lang, icons):
    s, t, slug, main = SITE[lang], tool[lang], tool["slug"], tool["files"][0]
    og = og_image(tool, lang)
    rel = f"{GH}/{tool['repo']}/releases"
    repo = f"{GH}/{tool['repo']}"
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": tool["name"],
          "description": t["meta"], "url": url(lang, slug), "applicationCategory": tool["category"],
          "operatingSystem": "Windows 7, Windows 8.1, Windows 10, Windows 11" if "7" in tool["system"]["en"].split(",")[0] else "Windows 10, Windows 11",
          "softwareVersion": tool["version"].split(" ")[0], "fileSize": size_text(main["size"], "en"),
          "downloadUrl": file_url(tool, main), "license": MIT, "isAccessibleForFree": True,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
          "author": {"@type": "Person", "name": "justbox", "url": GH}, "image": og, "inLanguage": lang,
          "codeRepository": repo}
    if tool["images"]:
        ld["screenshot"] = BASE + web_image(tool["images"][0][lang], slug)[0]
    label = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in (
        (s["l_version"], tool["version"]), (s["l_system"], tool["system"][lang]),
        (s["l_langs"], tool["langs"][lang]), (s["l_license"], s["license"])))
    body = head(lang, t["title"], t["meta"], slug, og, ld)
    body += f"""<nav class="crumbs wrap" aria-label="{'Brotkrumen' if lang == 'de' else 'Breadcrumb'}"><a href="{path(lang)}">justbox</a> <span aria-hidden="true">›</span> <span>{esc(tool['name'])}</span></nav>
<section class="wrap tool-hero">
  <div>
    <h1><img src="{icons[slug]}" alt="" width="64" height="64">{esc(tool['name'])}</h1>
    <p class="tagline">{esc(t['tagline'])}</p>
    <p class="intro">{t['intro']}</p>
  </div>
  <aside class="label">
    <a class="label-btn" href="{file_url(tool, main)}">{esc(s['download'])}<small>{esc(main['file'])}, {size_text(main['size'], lang)}</small></a>
    <dl>{label}</dl>
    <p><a href="#files">{esc(s['install'])}</a> <a href="{repo}">{esc(s['source'])}</a></p>
  </aside>
</section>
<section class="wrap shot">{figure(tool['images'][0], lang, slug, True) if tool['images'] else keycaps(tool, lang, True)}</section>
<section class="wrap">
  <h2>{esc(s['features'])}</h2>
  <div class="facts two">{''.join(f'<div><h3>{esc(a)}</h3><p>{b}</p></div>' for a, b in t['features'])}</div>
</section>
"""
    if len(tool["images"]) > 1:
        figs = "".join(figure(i, lang, slug) for i in tool["images"][1:])
        body += f"""<section class="wrap">
  <h2>{esc(s['screens' if len(tool['images']) > 2 else 'screens1'])}</h2>
  <div class="gallery n{len(tool['images']) - 1}">{figs}</div>
</section>
"""
    rows = "".join(f'<tr><th scope="row"><a href="{file_url(tool, f)}">{esc(f["file"])}</a></th><td>{size_text(f["size"], lang)}</td><td>{f[lang]}</td></tr>'
                   for f in tool["files"])
    disc = f'\n  <p class="disclaimer">{esc(t["disclaimer"])}</p>' if t["disclaimer"] else ""
    body += f"""<section class="wrap" id="files">
  <h2>{esc(s['install'])}</h2>
  <table class="files">
    <thead><tr><th scope="col">{esc(s['col_file'])}</th><th scope="col">{esc(s['col_size'])}</th><th scope="col">{esc(s['col_what'])}</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  <p>{esc(SMARTSCREEN[lang])} <a href="{rel}">{esc(s['all_files'])}</a></p>
</section>
<section class="wrap twocol">
  <div><h2>{esc(s['req'])}</h2><ul>{''.join(f'<li>{r}</li>' for r in t['req'])}</ul></div>
  <div><h2>{esc(s['notes'])}</h2><ul>{''.join(f'<li>{n}</li>' for n in t['notes'])}</ul></div>{disc}
</section>
<section class="wrap">
  <h2>{esc(s['other_tools'])}</h2>
  {index_list([o for o in TOOLS if o is not tool], lang, icons)}
</section>
"""
    body += foot(lang)
    write(("de/" if lang == "de" else "") + f"{slug}/index.html", body)


def not_found():
    parts = []
    for lang in LANGS:
        s = SITE[lang]
        parts.append(f'<div lang="{lang}"><h1>{esc(s["not_found"])}</h1><p>{esc(s["not_found_p"])}</p>'
                     f'<p><a class="btn" href="{path(lang)}">{esc(s["back_home"])}</a></p></div>')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}
    body = head("en", "404 – justbox", SITE["en"]["site_meta"], "", f"{BASE}/og/home-en.png", ld)
    body = body.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">')
    body += f'<section class="wrap nf">{"".join(parts)}</section>\n' + foot("en")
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


def clean_images():
    """Bilder löschen, die keine Seite mehr verwendet (z. B. frühere helle Fassungen)."""
    used = {ROOT / v[0].lstrip("/") for v in _done.values()}
    for p in (ROOT / "img").glob("*/*.webp"):
        if p not in used:
            p.unlink()


def main():
    icons = {t["slug"]: icon_png(t) for t in TOOLS}
    for lang in LANGS:
        home(lang, icons)
        for t in TOOLS:
            tool_page(t, lang, icons)
    not_found()
    clean_images()
    sitemap()
    write(".nojekyll", "")
    key = indexnow_key()
    urls = [url(l, s) for s in [""] + [t["slug"] for t in TOOLS] for l in LANGS]
    write("indexnow-urls.json", json.dumps({"host": "matzerunner8.github.io", "key": key,
                                            "keyLocation": f"{BASE}/{key}.txt", "urlList": urls}, indent=2))
    print(f"fertig: {len(urls)} Seiten, IndexNow-Schlüssel {key}")


if __name__ == "__main__":
    main()
