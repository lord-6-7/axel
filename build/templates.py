# -*- coding: utf-8 -*-
from content_site import SITE, NAV, FOOT_LINKS
from crestdata import CREST

def h(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def bi(en_s, ar_s, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<span{c}><span class="en">{en_s}</span><span class="ar">{ar_s}</span></span>'

def bi_inline(en_s, ar_s, cls=""):
    c = f' class="{cls} "' if cls else ""
    return f'<span{c}><span class="en">{en_s}</span><span class="ar">{ar_s}</span></span>'

from markdata import AX_PATH, AX_T
MARK = ('<svg viewBox="0 0 64 64" aria-hidden="true"><g transform="' + AX_T +
        '"><path d="' + AX_PATH + '" fill="currentColor"/></g></svg>')

def head(title, desc, extra_css=""):
    css = '<link rel="stylesheet" href="assets/css/pages.css">'
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr" data-lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title>
<meta name="description" content="{h(desc)}">
<meta name="theme-color" content="#f6f5f2">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/fonts.css">
<link rel="stylesheet" href="assets/css/style.css">
{css}
</head>'''

def nav(active=""):
    links = ""
    for href, en_s, ar_s in NAV:
        cls = ' class="on"' if href == active else ""
        links += f'<a href="{href}"{cls}><span class="en">{en_s}</span><span class="ar">{ar_s}</span></a>'
    menu = ""
    for i, (href, en_s, ar_s) in enumerate(NAV, 1):
        menu += f'<a href="{href}"><span class="en">{en_s}</span><span class="ar">{ar_s}</span><i>{i:02d}</i></a>'
    return f'''<div class="progress" id="progress"></div>
<header class="nav" id="nav">
  <div class="nav-inner">
    <a href="index.html" class="brand" aria-label="AXEL — home">
      {MARK}
      <span>
        <span class="brand-name">Axel</span>
        <span class="brand-sub en">Independent developer</span>
        <span class="brand-sub ar">مطوّر مستقل</span>
      </span>
    </a>
    <nav class="nav-links" aria-label="Primary">{links}</nav>
    <div class="nav-tools">
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-set-lang="en" aria-pressed="true">EN</button>
        <button type="button" data-set-lang="ar" aria-pressed="false">ع</button>
      </div>
      <button class="icon-btn" id="theme-btn" type="button" aria-label="Switch theme">
        <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M18.8 5.2l-1.4 1.4M6.6 17.4l-1.4 1.4"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.6 6.6 0 0 0 10.5 10.5Z"/></svg>
      </button>
      <button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="menu" id="menu">
  {menu}
  <div class="menu-foot"><span>FLASH Team</span><span>lord-6-7</span></div>
</div>'''

def foot():
    links = "".join(f'<a href="{a}"><span class="en">{b}</span><span class="ar">{c}</span></a>' for a, b, c in FOOT_LINKS)
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand">{MARK}<span>Axel</span></div>
      <div class="foot-links">{links}</div>
    </div>
    <div class="foot-row">
      <span>© 2026 FLASH Team. All Rights Reserved.</span>
      <span class="en">Built by hand — HTML, CSS, JS</span><span class="ar">مبني بالإيد — HTML وCSS وJS</span>
      <span>lord-6-7</span>
    </div>
  </div>
  <div class="foot-mark" aria-hidden="true">{CREST}</div>
</footer>'''

def page(title, desc, body, active="", cls=""):
    return f'''{head(title, desc)}
<body class="{cls}">
<a href="#main" class="sr-only">Skip to content</a>
{nav(active)}
<main id="main">
{body}
</main>
{foot()}
<script src="assets/js/main.js"></script>
</body>
</html>'''
