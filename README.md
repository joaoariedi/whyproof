# WhyProof

Marketing site for WhyProof, a decision-documentation platform. Plain HTML, CSS, and a few lines of JavaScript. No framework, no backend, no analytics.

The only offer on the site is the pilot program. Sample decisions, hashes, and the org graph are illustrative.

The site is bilingual. English is served at the root. Brazilian Portuguese is a real set of pages at `pt-br/`, not a translation applied in the browser.

## Structure

```
index.html                 English landing page
404.html                   English missing-page screen
pt-br/index.html           Brazilian Portuguese landing page
pt-br/404.html             Brazilian Portuguese missing-page screen
site.webmanifest           Name, colors, icons
robots.txt                 Allows crawling and points at the sitemap
sitemap.xml                English and pt-BR, with site-relative URLs
favicon.ico                Browsers request this from the site root
favicon/                   SVG, ICO, PNG sizes, apple-touch-icon
logo/                      Horizontal, stacked, mark, and app icon (SVG and PNG)
assets/css/                fonts.css, base.css, site.css
assets/fonts/              Subset Sora and Geist Mono (SIL OFL, see OFL.txt)
assets/js/config.js        The contact address. One line.
assets/js/site.js          Applies that address and runs the small-screen menu
assets/og.png              Open Graph / Twitter card image
src/locales/en.json        English copy
src/locales/pt-BR.json     Brazilian Portuguese copy
src/templates/             Shared HTML for the landing page and the 404
src/site.json              Public origin used for canonical, Open Graph, hreflang, sitemap and robots.txt
src/build.py               Writes the four pages, sitemap.xml and robots.txt
.github/workflows/pages.yml
```

Stylesheet, script and image paths stay relative, so a local preview works without the public host. Canonical URLs, Open Graph, `hreflang`, the sitemap and `robots.txt` use the origin in `src/site.json` (`https://whyproof.com`). Change that one value if the public host changes. There is no CNAME file: GitHub ignores it when Pages deploys from Actions.

## Languages

Copy lives in `src/locales/en.json` and `src/locales/pt-BR.json`. Both files use the same keys. The HTML structure lives once, in `src/templates/`. The two documents are the Decision Paper and the Results Paper. In Portuguese those names are Documento de Decisão and Documento de Resultados. The decision score is the nota de decisão.

After editing copy or structure, regenerate the pages:

```bash
python3 src/build.py
```

The generated HTML is what gets published. The Pages workflow runs the same command and fails if the committed pages drift from the locales.

Each page sets `lang` (`en` or `pt-BR`) and `og:locale` (`en_US` or `pt_BR`). The navbar has a language switch with inline SVG flags, not emoji. The current language is marked with `aria-current="page"`. The other flag links to the equivalent page: the landing pages link to each other, and the 404 pages link to each other.

GitHub Pages uses the root `404.html` for every unknown URL. That file sends an address under `/pt-br/` to `pt-br/404.html`.

## Local preview

From this directory:

```bash
python3 -m http.server 4173
```

Open `http://127.0.0.1:4173/`, `http://127.0.0.1:4173/pt-br/`, and both 404 pages.

`404.html` sets a `<base>` URL because GitHub Pages serves that file while the browser stays on the missing address. On this repository's project site the base is `/whyproof/`. On a custom domain, or in the local server above, it is `/`.

## Contact

Every pilot and contact link reads `WHYPROOF_CONTACT_EMAIL` in `assets/js/config.js`. The address is `joaoariedi@gmail.com`. The subject line comes from `mail_subject` in the locale file: `WhyProof pilot` in English and `Piloto WhyProof` in Portuguese. There is no contact form, phone number, or WhatsApp link.

## GitHub Pages

Settings, then Pages, has Source set to GitHub Actions. The workflow `.github/workflows/pages.yml` publishes the site on every push to `main`. It uses `actions/upload-pages-artifact` and `actions/deploy-pages`. The workflow does not change repository settings.

The custom domain is `whyproof.com`, set in the repository's Pages settings and verified in the account's Pages settings. `https://whyproof.com/` serves English and `https://whyproof.com/pt-br/` serves Portuguese. `www.whyproof.com` and `joaoariedi.github.io/whyproof/` redirect there.

DNS is on Cloudflare, DNS only (not proxied), so GitHub issues the HTTPS certificate:

- `whyproof.com`: the four GitHub Pages A records (`185.199.108.153` to `185.199.111.153`) and four AAAA records (`2606:50c0:8000::153` to `2606:50c0:8003::153`).
- `www`: CNAME to `joaoariedi.github.io`.
- `_github-pages-challenge-joaoariedi`: TXT, GitHub domain verification. Keep it.
- The domain sends and receives no email: null MX, SPF `v=spf1 -all`, an empty DKIM key for `*._domainkey`, and DMARC `p=reject`. Replace these before setting up email on the domain.

## Before launch

- Run trademark searches on the name WhyProof (it is a working name).
