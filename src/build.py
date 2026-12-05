#!/usr/bin/env python3
"""Generate the English and pt-BR pages from src/templates and src/locales.

Edit the JSON files for copy. Edit the HTML templates for structure.
Then run: python3 src/build.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ROOT / "src" / "locales"
TEMPLATES = ROOT / "src" / "templates"
SITE = json.loads((ROOT / "src" / "site.json").read_text())
ORIGIN = SITE["origin"].rstrip("/")

FLAG_BR = (
    '<svg class="flag" viewBox="0 0 20 14" aria-hidden="true" focusable="false">'
    '<rect width="20" height="14" fill="#009C3B"/>'
    '<polygon points="10,1.2 18.6,7 10,12.8 1.4,7" fill="#FFDF00"/>'
    '<circle cx="10" cy="7" r="2.7" fill="#002776"/>'
    '<path d="M7.5 7.6c1.5-1.15 3.4-1.2 5-.35" fill="none" stroke="#fff" '
    'stroke-width=".55" stroke-linecap="round"/>'
    "</svg>"
)

FLAG_US = (
    '<svg class="flag" viewBox="0 0 19 10" aria-hidden="true" focusable="false">'
    '<rect width="19" height="10" fill="#BF0A30"/>'
    '<g fill="#fff">'
    '<rect y="0.769" width="19" height="0.769"/>'
    '<rect y="2.308" width="19" height="0.769"/>'
    '<rect y="3.846" width="19" height="0.769"/>'
    '<rect y="5.385" width="19" height="0.769"/>'
    '<rect y="6.923" width="19" height="0.769"/>'
    '<rect y="8.462" width="19" height="0.769"/>'
    "</g>"
    '<rect width="7.6" height="5.385" fill="#002868"/>'
    "</svg>"
)

BASE_SCRIPT = """<script>
/* GitHub Pages serves this file while the address bar stays on the missing
   path. A base URL keeps asset links working. /whyproof/ is this repo's
   project-site prefix; any other host uses the origin root. A missing
   address under /pt-br/ is sent to the Portuguese 404 page. */
(function () {
  if (location.protocol === "file:") return;
  var path = location.pathname;
  var marker = "/whyproof/";
  var at = path.indexOf(marker);
  var root = at === -1 ? "/" : path.slice(0, at + marker.length);
  var onPt = /\\/pt-br(\\/|$)/.test(path) && path.indexOf("/pt-br/404.html") === -1;
  if (onPt) {
    location.replace(root + "pt-br/404.html");
    return;
  }
  document.write('<base href="' + root + '">');
})();
</script>
"""

def sitemap(origin):
    en = origin + "/"
    pt = origin + "/pt-br/"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{en}</loc>
    <lastmod>2026-12-05</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
    <xhtml:link rel="alternate" hreflang="en" href="{en}"/>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="{pt}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{en}"/>
  </url>
  <url>
    <loc>{pt}</loc>
    <lastmod>2026-12-05</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
    <xhtml:link rel="alternate" hreflang="en" href="{en}"/>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="{pt}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{en}"/>
  </url>
</urlset>
"""


def hreflang(en_href, pt_href, default_href):
    return (
        f'<link rel="alternate" hreflang="en" href="{en_href}">\n'
        f'<link rel="alternate" hreflang="pt-BR" href="{pt_href}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{default_href}">\n'
    )


def load(name):
    return json.loads((LOCALES / name).read_text())


def render(template, values):
    def repl(match):
        key = match.group(1)
        if key not in values:
            raise SystemExit(f"missing placeholder value: {key}")
        return values[key]

    html = re.sub(r"\{\{([a-z0-9_]+)\}\}", repl, template)
    leftover = re.findall(r"\{\{[a-z0-9_]+\}\}", html)
    if leftover:
        raise SystemExit(f"unreplaced placeholders: {leftover}")
    return html


def page_values(locale, **extra):
    values = {
        "flag_br": FLAG_BR,
        "flag_us": FLAG_US,
        "base_script": "",
        "asset": "",
        "home": "./",
        "current_en": "",
        "current_pt": "",
        "href_en": "./",
        "href_pt": "pt-br/",
    }
    values.update(locale)
    values.update(extra)
    return values


def main():
    en = load("en.json")
    pt = load("pt-BR.json")
    if en.keys() != pt.keys():
        raise SystemExit("locale files do not have the same keys")

    home_tpl = (TEMPLATES / "home.html").read_text()
    missing_tpl = (TEMPLATES / "404.html").read_text()

    home_en = ORIGIN + "/"
    home_pt = ORIGIN + "/pt-br/"
    page_404_en = ORIGIN + "/404.html"
    page_404_pt = ORIGIN + "/pt-br/404.html"
    og_image = ORIGIN + "/assets/og.png"
    en_home = page_values(
        en,
        html_lang="en",
        og_locale="en_US",
        og_locale_alt="pt_BR",
        canonical=home_en,
        og_image=og_image,
        hreflang=hreflang(home_en, home_pt, home_en),
        current_en=' aria-current="page"',
        href_en="./",
        href_pt="pt-br/",
    )
    pt_home = page_values(
        pt,
        html_lang="pt-BR",
        og_locale="pt_BR",
        og_locale_alt="en_US",
        asset="../",
        canonical=home_pt,
        og_image=og_image,
        hreflang=hreflang(home_en, home_pt, home_en),
        current_pt=' aria-current="page"',
        href_en="../",
        href_pt="./",
    )
    en_404 = page_values(
        en,
        html_lang="en",
        og_locale="en_US",
        og_locale_alt="pt_BR",
        base_script=BASE_SCRIPT,
        canonical=page_404_en,
        og_image=og_image,
        hreflang=hreflang(page_404_en, page_404_pt, page_404_en),
        current_en=' aria-current="page"',
        href_en="404.html",
        href_pt="pt-br/404.html",
        home="./",
    )
    pt_404 = page_values(
        pt,
        html_lang="pt-BR",
        og_locale="pt_BR",
        og_locale_alt="en_US",
        asset="../",
        canonical=page_404_pt,
        og_image=og_image,
        hreflang=hreflang(page_404_en, page_404_pt, page_404_en),
        current_pt=' aria-current="page"',
        href_en="../404.html",
        href_pt="./",
        home="./",
    )

    (ROOT / "index.html").write_text(render(home_tpl, en_home))
    (ROOT / "404.html").write_text(render(missing_tpl, en_404))
    pt_dir = ROOT / "pt-br"
    pt_dir.mkdir(exist_ok=True)
    (pt_dir / "index.html").write_text(render(home_tpl, pt_home))
    (pt_dir / "404.html").write_text(render(missing_tpl, pt_404))
    (ROOT / "sitemap.xml").write_text(sitemap(ORIGIN))
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + ORIGIN + "/sitemap.xml\n"
    )
    print("wrote index.html, 404.html, pt-br/index.html, pt-br/404.html, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
