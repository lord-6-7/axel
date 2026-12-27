# AXEL — personal site

A hand-written, bilingual portfolio for Axel (FLASH Team). Fifteen project pages,
four category shelves, EN/AR with real RTL, light and dark, black and white only.

No framework, no CDN, no build step needed to host it. The HTML in this folder is
what the browser gets.

## What is in here

```
index.html            home — hero, the index, selected work, services, process
work.html             every project, filterable by category
bots.html             the bots shelf (WhatsApp / Telegram / Node)
android.html          category pages
whatsapp.html
telegram.html
node.html
minecraft.html
web.html
<slug>.html           one page per project (15 of them)
about.html            the person
uses.html             the kit: languages, tools, fonts
contact.html          where to find him
colophon.html         how the site itself is made
404.html              not found
assets/css/           fonts.css, style.css (design system), pages.css (inner pages)
assets/js/            main.js (language, theme, reveal), work-filter.js
assets/img/           favicon, mark-ax, brand lockups
assets/fonts/         17 self-hosted woff2 files
build/                the Python generator that produced every HTML file
```

## Editing it

The pages are generated, so edit the content and rebuild:

```bash
cd build
python3 build.py        # rewrites every .html in the parent folder
```

Content lives in `build/`:

- `content_site.py` — site name, nav, categories
- `content_cats.py` — the WhatsApp / Telegram / Node category copy
- `content_pages.py` — home, about, the kit, contact, colophon
- `p_apps.py`, `p_apps2.py`, `p_bots.py`, `p_misc.py` — the 15 projects
- `templates.py` — head, nav, footer; `render_lib.py` — the blocks

Every string is a `(english, arabic)` pair. Add a project by adding a dict to one
of the `p_*.py` files; it gets a page, a row on the work index, and a place on its
category page automatically.

## Publishing

GitHub Pages, from the repo root:

1. Push this folder to `lord-6-7/axel` (or any repo name).
2. Settings → Pages → Source: Deploy from a branch → `main` / `/ (root)`.
3. The site is live at `https://lord-6-7.github.io/<repo>/`.

`sitemap.xml` and `robots.txt` assume `lord-6-7.github.io/axel/` — change the
domain in `build/build.py` if the repo name is different.

## Type and colour

Instrument Serif + IBM Plex Mono + Inter for English; Amiri + IBM Plex Sans
Arabic for Arabic. All self-hosted, no external requests. Two colours: `#0a0a0a`
and `#f6f5f2`, inverted in dark mode. No accent colour, by design.

© 2026 FLASH Team. All Rights Reserved.
