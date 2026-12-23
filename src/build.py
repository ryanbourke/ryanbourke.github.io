#!/usr/bin/env python3
"""Static site generator for ryanbourke.github.io — no deps beyond Pillow (for covers).

    python3 src/build.py          # writes the site into the repo root

Album covers: drop originals into src/albums/. The filename carries the data:
    "Artist - Album - Role, Role.jpg"     (see parse_album below)
Optional leading "NN " / "NN_" sets the order.
"""
import html, json, os, re, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from content import SITE_URL, NAME, EMAIL, SERVICES, T

ROOT = Path(__file__).resolve().parent.parent
SRC_ALBUMS = ROOT / "src" / "albums"
OUT_ALBUMS = ROOT / "assets" / "albums"
VERSION = "3"  # bump to bust caches of css/js

esc = lambda s: html.escape(str(s), quote=True)

ROLE_FR = {
    "ENGINEER": "Prise de son", "ADDTL ENGINEER": "Prise de son additionnelle",
    "PRODUCER": "Réalisation", "PROD": "Réalisation",
    "ADDTL PRODUCER": "Réalisation additionnelle", "ADDTL PROD": "Réalisation additionnelle",
    "MIXER": "Mixage", "ADDTL MIXER": "Mixage additionnel",
    "MASTER": "Matriçage", "ADDTL MASTER": "Matriçage additionnel",
    "WRITER": "Écriture", "PERFORMER": "Interprète",
}
ROLE_SEP = " \u2022 "


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "album"


def parse_album(stem):
    """'ARTIST - TITLE [ROLE • ROLE : ROLE]' -> dict (roles as a list)."""
    stem = unicodedata.normalize("NFC", stem)
    m = re.match(r"^(.*?)\s*\[(.*)\]\s*$", stem)
    head, roles = (m.group(1), m.group(2)) if m else (stem, "")
    artist, _, album = head.partition(" - ")
    roles = [r.strip() for r in re.split(r"[\u2022:/|]", roles) if r.strip()]
    return {"artist": artist.strip(), "album": album.strip(), "roles": roles}


def role_text(a, lang):
    rs = a["roles"] if lang == "en" else [ROLE_FR.get(r.upper(), r) for r in a["roles"]]
    return ROLE_SEP.join(rs)


def _img(src, out, box):
    from PIL import Image, ImageOps
    if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail(box)
    im.save(out, "JPEG", quality=84, optimize=True, progressive=True)


def load_albums():
    files = sorted(p for p in SRC_ALBUMS.iterdir()
                   if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    albums = []
    for p in files:
        a = parse_album(p.stem)
        a["slug"] = slugify(f"{a['artist']}-{a['album']}")
        _img(p, OUT_ALBUMS / f"{a['slug']}.jpg", (900, 900))
        a["src"] = f"/assets/albums/{a['slug']}.jpg"
        albums.append(a)
    return albums


def load_films():
    d = ROOT / "src" / "films"
    films = []
    for p in sorted(d.iterdir()) if d.exists() else []:
        if p.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        title = re.sub(r"[_ ]poster$", "", p.stem, flags=re.I).strip()
        slug = slugify(title)
        _img(p, ROOT / "assets" / "films" / f"{slug}.jpg", (800, 1200))
        from PIL import Image
        w, h = Image.open(ROOT / "assets" / "films" / f"{slug}.jpg").size
        films.append({"title": title, "src": f"/assets/films/{slug}.jpg", "w": w, "h": h})
    return films


def build_photos():
    """Studio photo -> about page + og image; forest photo -> footer texture."""
    from PIL import Image, ImageOps
    ph = ROOT / "src" / "photos"
    out = ROOT / "assets" / "img"
    _img(ph / "studio.jpg", out / "about.jpg", (1400, 1400))
    _img(ph / "forest.jpg", out / "forest.jpg", (1600, 1600))
    og = out / "og.jpg"
    if not og.exists():
        im = ImageOps.exif_transpose(Image.open(ph / "studio.jpg")).convert("RGB")
        W, H = im.size; th = int(W * 630 / 1200)
        top = max(0, int(H * 0.30) - th // 2)
        im.crop((0, top, W, top + th)).resize((1200, 630)).save(og, "JPEG", quality=85)


# ---------- icons (Gentleface line-round 20) ----------
SUN = open(ROOT / "src" / "icons" / "sun.svg").read().strip()
MOON = open(ROOT / "src" / "icons" / "moon.svg").read().strip()
MAIL = open(ROOT / "src" / "icons" / "mail.svg").read().strip()


# ---------- paths ----------
PAGES = {  # key -> path per lang
    "home": {"en": "/", "fr": "/fr/"},
    "services": {"en": "/services/", "fr": "/fr/services/"},
    "about": {"en": "/about/", "fr": "/fr/a-propos/"},
}


def service_href(svc, lang):
    return f"{PAGES['services'][lang]}#{svc['slug'][lang]}"


# ---------- shared chunks ----------
def head(lang, page, title, desc, extra_ld=None):
    t = T[lang]
    url = SITE_URL + PAGES[page][lang]
    alt = {l: SITE_URL + PAGES[page][l] for l in ("en", "fr")}
    ld = [person_ld(lang)]
    if extra_ld:
        ld.append(extra_ld)
    ld.append({
        "@context": "https://schema.org", "@type": "WebPage", "name": title,
        "url": url, "inLanguage": t["locale"].replace("_", "-"), "description": desc,
        "isPartOf": {"@type": "WebSite", "name": NAME, "url": SITE_URL + "/"},
    })
    og_img = SITE_URL + "/assets/img/og.jpg"
    return f"""<!doctype html>
<html lang="{lang}-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{NAME}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{alt['en']}">
<link rel="alternate" hreflang="fr" href="{alt['fr']}">
<link rel="alternate" hreflang="x-default" href="{alt['en']}">
<meta property="og:type" content="{'profile' if page == 'about' else 'website'}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{T[t['other']]['locale']}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:alt" content="{esc(NAME)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="theme-color" content="#f4efe4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#14151d" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="help" type="text/plain" href="/llms.txt" title="llms.txt">
<link rel="preload" href="/assets/fonts/distro-bold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
<script>(function(){{try{{var t=localStorage.getItem('theme');}}catch(e){{}}if(t!=='light'&&t!=='dark')t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;}})();</script>
<script src="/assets/js/site.js?v={VERSION}" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>"""


def person_ld(lang):
    t = T[lang]
    return {
        "@context": "https://schema.org", "@type": "Person", "@id": SITE_URL + "/#ryan",
        "name": NAME, "url": SITE_URL + "/", "email": "mailto:" + EMAIL,
        "jobTitle": t["role"],
        "knowsAbout": [s["name"][lang] for s in SERVICES],
        "makesOffer": [{
            "@type": "Offer", "itemOffered": {
                "@type": "Service", "name": s["name"][lang],
                "url": SITE_URL + service_href(s, lang),
                "description": s["body"][lang][0]}} for s in SERVICES],
    }


def header(lang, page):
    t = T[lang]
    other = t["other"]
    cur = lambda p: ' aria-current="page"' if p == page else ""
    return f"""<body class="page-{page}">
<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header">
  <a class="brand" href="{PAGES['home'][lang]}"{cur('home')}>{NAME}</a>
  <nav class="site-nav" aria-label="Main">
    <a href="{PAGES['services'][lang]}"{cur('services')}>{t['nav_services']}</a>
    <a href="{PAGES['about'][lang]}"{cur('about')}>{t['nav_about']}</a>
    <a href="#contact">{t['nav_contact']}</a>
  </nav>
  <div class="site-tools">
    <a class="lang" href="{PAGES[page][other]}" hreflang="{other}" lang="{other}" title="{t['other_name']}"><span class="lang-cur" aria-hidden="true">{lang.upper()}</span><span aria-hidden="true">/</span>{t['other_label']}</a>
    <button class="theme" type="button" aria-label="{t['theme_label']}" title="{t['theme_label']}"><span class="i-sun">{SUN}</span><span class="i-moon">{MOON}</span></button>
  </div>
</header>
{banner(lang)}"""


def banner(lang):
    t = T[lang]
    items = "".join(
        f'<a href="{service_href(s, lang)}"><tspan>{esc(s["name"][lang])}</tspan></a>'
        f'<tspan class="sep"> ❍ </tspan>' for s in SERVICES)
    plain = " ".join(
        f'<a href="{service_href(s, lang)}">{esc(s["name"][lang])}</a>' for s in SERVICES)
    return f"""<nav class="wave" aria-label="{t['banner_label']}">
  <svg class="wave-svg" aria-hidden="false" focusable="false" preserveAspectRatio="none">
    <path class="wave-path" id="wave-path-{lang}" d="M0 0" fill="none"/>
    <text class="wave-text"><textPath href="#wave-path-{lang}" startOffset="0">{items}</textPath></text>
  </svg>
  <noscript><p class="wave-static">{plain}</p></noscript>
</nav>"""


def footer(lang):
    t = T[lang]
    return f"""<footer class="site-footer" id="contact">
  <h2 class="talk-h">{t['talk_h']}</h2>
  <p class="talk-body">{t['talk_body']}</p>
  <a class="mail" href="mailto:{EMAIL}" aria-label="{t['mail_label']} ({EMAIL})" title="{EMAIL}">{MAIL}</a>
  <p class="foot-meta"><span>© 2026 {NAME}</span></p>
</footer>
</body>
</html>
"""


# ---------- pages ----------
def page_home(lang, albums, films):
    t = T[lang]
    tiles = []
    for i, a in enumerate(albums):
        role = role_text(a, lang)
        alt = f"{a['artist']} — {a['album']}" if a["album"] else a["artist"]
        tiles.append(f"""<li class="tile">
  <figure tabindex="0">
    <img src="{a['src']}" alt="{esc(alt)}" width="900" height="900" {'loading="lazy" ' if i > 2 else 'fetchpriority="high" '}decoding="async">
    <figcaption>
      <span class="t-artist">{esc(a['artist'])}</span>
      <span class="t-album">{esc(a['album'])}</span>
      <span class="t-role"><span class="vh">{t['role_label']}: </span>{esc(role)}</span>
    </figcaption>
  </figure>
</li>""")
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t["home_h1"],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
              "@type": "MusicAlbum", "name": a["album"] or a["artist"],
              "byArtist": {"@type": "MusicGroup", "name": a["artist"]},
              "image": SITE_URL + a["src"],
              "contributor": {"@id": SITE_URL + "/#ryan"},
              "description": f"{t['role_label']}: {role_text(a, lang)}"}}
              for i, a in enumerate(albums)]}
    return (head(lang, "home", t["home_title"], t["home_desc"], ld) + header(lang, "home") + f"""
<main id="main">
  <h1 class="vh">{t['home_h1']}</h1>
  <ul class="grid" aria-label="{t['home_h1']}">
{chr(10).join(tiles)}
  </ul>
{film_section(lang, films)}
</main>
""" + footer(lang))


def film_section(lang, films):
    if not films:
        return ""
    t = T[lang]
    items = "".join(f"""<li class="tile tile-film">
  <figure tabindex="0">
    <img src="{f['src']}" alt="{esc(f['title'])} \u2014 {t['film_alt']}" width="{f['w']}" height="{f['h']}" loading="lazy" decoding="async">
    <figcaption><span class="t-artist">{esc(f['title'])}</span><span class="t-role">{t['film_label']}</span></figcaption>
  </figure>
</li>""" for f in films)
    return f"""  <h2 class="section-h">{t['film_h']}</h2>
  <ul class="grid grid-film" aria-label="{t['film_h']}">{items}</ul>"""


def page_services(lang):
    t = T[lang]
    blocks = []
    for s in SERVICES:
        body = "".join(f"<p>{esc(p)}</p>" for p in s["body"][lang])
        blocks.append(f"""<details class="svc" id="{s['slug'][lang]}">
  <summary><h2>{esc(s['name'][lang])}</h2><span class="svc-mark" aria-hidden="true"></span></summary>
  <div class="svc-body">{body}</div>
</details>""")
    return (head(lang, "services", t["services_title"], t["services_desc"]) + header(lang, "services") + f"""
<main id="main" class="prose">
  <h1>{t['services_h1']}</h1>
  <p class="lede">{esc(t['services_intro'])}</p>
  <div class="svc-list">
{chr(10).join(blocks)}
  </div>
</main>
""" + footer(lang))


def page_about(lang):
    t = T[lang]
    body = "".join(f"<p>{esc(p)}</p>" for p in t["about_body"])
    photo = ""
    if (ROOT / "assets" / "img" / "about.jpg").exists():
        photo = f'<img class="about-photo" src="/assets/img/about.jpg" alt="{NAME}" width="1200" height="1500">'
    return (head(lang, "about", t["about_title"], t["about_desc"]) + header(lang, "about") + f"""
<main id="main" class="prose about">
  <h1>{t['about_h1']}</h1>
  {photo}
  <div class="about-text">{body}</div>
</main>
""" + footer(lang))


def page_404():
    t = T["en"]
    f = T["fr"]
    h = head("en", "home", t["notfound_title"], t["notfound_body"]).replace(
        '<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    return h + header("en", "home") + f"""
<main id="main" class="prose">
  <h1>{t['notfound_h1']}</h1>
  <p>{t['notfound_body']} <a href="/">{t['notfound_link']}</a></p>
  <p lang="fr">{f['notfound_body']} <a href="/fr/">{f['notfound_link']}</a></p>
</main>
""" + footer("en")


def write(path, text):
    p = ROOT / path.lstrip("/")
    if path.endswith("/"):
        p = p / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def main():
    albums = load_albums()
    films = load_films()
    build_photos()
    for lang in ("en", "fr"):
        write(PAGES["home"][lang], page_home(lang, albums, films))
        write(PAGES["services"][lang], page_services(lang))
        write(PAGES["about"][lang], page_about(lang))
    write("/404.html", page_404())

    # sitemap with hreflang alternates
    urls = []
    for key, paths in PAGES.items():
        for lang in ("en", "fr"):
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE_URL}{paths[l]}"/>'
                           for l in ("en", "fr"))
            urls.append(f"<url><loc>{SITE_URL}{paths[lang]}</loc>{alts}</url>")
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")

    # llms.txt — plain summary for AI agents
    en = T["en"]
    lines = [f"# {NAME}", "", f"> {en['role']}. Based in Canada; works in English and French.", "",
             en["services_intro"], "", "## Services", ""]
    for s in SERVICES:
        lines.append(f"- [{s['name']['en']}]({SITE_URL}{service_href(s, 'en')}): {s['body']['en'][0]}")
    lines += ["", "## Selected records", ""]
    for a in albums:
        lines.append(f"- {a['artist']} — {a['album']} ({role_text(a, 'en')})")
    if films:
        lines += ["", "## Film", ""] + [f"- {f['title']} (film poster)" for f in films]
    lines += ["", "## Contact", "", f"- Email: {EMAIL}", "",
              "## Pages", "",
              f"- [Home]({SITE_URL}/)", f"- [Services]({SITE_URL}/services/)",
              f"- [About]({SITE_URL}/about/)", f"- [French version / Version française]({SITE_URL}/fr/)", ""]
    write("/llms.txt", "\n".join(lines))
    print(f"built: {len(albums)} albums")


if __name__ == "__main__":
    main()
