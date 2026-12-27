# -*- coding: utf-8 -*-
import os, io
from content_site import SITE, NAV, CATS, FOOT_LINKS
from content_cats import WHATSAPP, TELEGRAM, NODE
from content_pages import HOME, ABOUT, USES, CONTACT, COLOPHON
from p_apps import APPS
from p_apps2 import APPS2
from p_bots import BOTS
from p_misc import MISC
from templates import page, bi, h, CREST
from render_lib import work_rows, cat_cards, feat_grid, notes_list, facts_table, caps_grid, pager

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

THIS_SITE = dict(slug="this-site", cat="web", num="15", en="This site", ar="الموقع ده",
    sub_en="Hand-written, bilingual, black and white.", sub_ar="مكتوب بالإيد، بلغتين، أبيض وأسود.",
    year="2026", stack=["HTML", "CSS", "JS"], status_en="Live", status_ar="شغال", repo="",
    lede_en="The page you are reading: fifteen deep dives, two languages, RTL that actually flips, and a dark mode, in hand-written HTML and CSS with no build step.",
    lede_ar="الصفحة اللي بتقراها: خمسة عشر تفصيلة، لغتين، RTL بيتقلب فعلاً، ووضع ليلي، بـ HTML وCSS مكتوبين بالإيد وبدون خطوة بناء.",
    secs=[("No framework", "بدون فريموورك",
           "Every page here is generated from one set of templates into plain HTML. What is in the folder is what the browser gets — no bundler, no dependencies, nothing to update.",
           "كل صفحة هنا بتتولد من مجموعة قوالب لـ HTML عادي. اللي في الفولدر هو اللي المتصفح بياخده — بدون بандلر، بدون اعتماديات، ومفيش حاجة محتاجة تحديث."),
          ("Two languages, one page", "لغتين، صفحة واحدة",
           "English and Arabic live in the same file. The switch flips direction, swaps the typeface to Amiri and IBM Plex Sans Arabic, and remembers the choice.",
           "الإنجليزي والعربي في نفس الملف. الزر بيقلب الاتجاه، بيغير الخط لأميري وIBM Plex Sans Arabic، وبيفتكر اختيارك.")],
    feats=[("15 project pages", "١٥ صفحة مشروع"), ("EN / AR", "عربي / إنجليزي"),
           ("Light and dark", "فاتح وغامق"), ("No dependencies", "بدون اعتماديات")],
    notes=[("Generated from Python templates, shipped as static HTML.", "بيتولد من قوالب بايثون، وبيتنزل HTML ستاتيك."),
           ("The mark is a vector AX monogram.", "الشعار رمز AX فيكتور."),
           ("Hosted on GitHub Pages, free forever.", "مستضاف على GitHub Pages، مجاني للأبد.")])

PROJECTS = APPS + APPS2 + BOTS + MISC + [THIS_SITE]
CAT_NAME = {
 "android": ("Android app", "تطبيق أندرويد"),
 "whatsapp": ("WhatsApp bot", "بوت واتساب"),
 "telegram": ("Telegram bot", "بوت تيلجرام"),
 "node": ("Node service", "خدمة Node"),
 "minecraft": ("Minecraft add-on", "إضافة ماين كرافت"),
 "web": ("Website", "موقع"),
}
for p in PROJECTS:
    p["cat_en"], p["cat_ar"] = CAT_NAME[p["cat"]]
BY = {}
for p in PROJECTS:
    BY.setdefault(p["cat"], []).append(p)

CATS_ALL = [CATS[0], WHATSAPP, TELEGRAM, NODE, CATS[2], CATS[3]]
EXTRA_CAPS = {
 "android": [("Native, not wrapped", "نيتف مش مغلّف", "Kotlin or Java against the Android SDK. No WebView shell pretending to be an app.", "Kotlin أو Java على Android SDK. مفيش قالب WebView بيتظاهر إنه تطبيق."),
             ("Signed builds", "بناء موقّع", "One key per app, kept across versions, so an update installs over the old copy instead of asking for an uninstall.", "مفتاح واحد لكل تطبيق، محفوظ عبر النسخ، فالتحديث بيركب فوق القديم بدل ما يطلب حذف."),
             ("Offline first", "أوفلاين أولاً", "Music, PDFs, prayer times, add-ons: the app opens and works with the radio off.", "موسيقى، PDF، مواقيت، إضافات: التطبيق بيفتح وبيشتغل والشبكة مقفولة."),
             ("Black and white", "أبيض وأسود", "No accent colour, no gradient, no icon pack. The look is a decision, not a default.", "بدون لون مميز ولا تدرّج ولا حزمة أيقونات. الشكل قرار مش افتراضي.")],
 "minecraft": [("Custom dimensions", "أبعاد مخصوصة", "New worlds with their own floor, height range and ore tables, entered with a key or a command.", "عوالم جديدة بأرضها وارتفاعها وجداول خامها، بتدخلها بمفتاح أو أمر."),
               ("Scripted entities", "كائنات بالسكربت", "Entities that act: a guardian that clears hostiles, a robot that farms and stores.", "كائنات بتتصرف: حارس بينضف الأعداء، وروبوت بيزرع ويخزن."),
               ("Items and tools", "أغراض وأدوات", "Custom items with their own textures, recipes and behaviour — staffs, hammers, pickaxes.", "أغراض بتكستشراتها ووصفاتها وسلوكها — عصي، مطارق، فؤوس."),
               ("Texture packs", "باكجات تكستشر", "Resource packs for sky, fog, water and lava, including a realistic-life look.", "باكجات موارد للسما والضباب والماية واللافا، ومنها شكل حياة واقعية.")],
 "web": [("Hand-written", "مكتوب بالإيد", "HTML, CSS and JS in the repo, no build step, no dependency to update.", "HTML وCSS وJS في المستودع، بدون خطوة بناء وبدون اعتماديات."),
         ("Arabic first", "عربي أول", "RTL is the default layout, not a flipped afterthought: type, spacing and numerals all change.", "RTL هو التصميم الأساسي مش حاجة معكوسة بعدين: الخط والمسافات والأرقام كلها بتتغير."),
         ("Fast by weight", "سريع بالحجم", "Self-hosted fonts, inline SVG, no tracking script, no cookie banner because there is nothing to consent to.", "خطوط محلية، SVG مدمج، بدون سكربت تتبع، وبدون بانر كوكيز لأن مفيش حاجة توافق عليها."),
         ("Static hosting", "استضافة ستاتيك", "GitHub Pages. Nothing to keep alive, nothing to patch, nothing to pay monthly.", "GitHub Pages. مفيش حاجة محتاجة تفضل شغالة، ولا باتش، ولا دفع شهري.")],
}
for _c in CATS_ALL:
    _c.setdefault("caps", EXTRA_CAPS.get(_c["slug"], []))
    _c.setdefault("empty_en", "Nothing published on this platform yet. If you want one built, the four capabilities below are the shape of it.")
    _c.setdefault("empty_ar", "مفيش حاجة منشورة على المنصة دي لسه. لو عايز واحد، القدرات الأربعة تحت هي شكل الحاجة.")
LEDGER = [CATS[0], CATS[1], CATS[2], CATS[3]]
CAT_PAGE = {"android": "android.html", "whatsapp": "whatsapp.html", "telegram": "telegram.html",
            "node": "node.html", "minecraft": "minecraft.html", "web": "web.html"}
COUNTS = {"android": "08", "bots": "04", "minecraft": "25+", "web": "02"}

def w(path, html):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with io.open(full, "w", encoding="utf-8") as f:
        f.write(html)
    return len(html)

def marquee():
    items = "Android apps <i></i> WhatsApp bots <i></i> Telegram bots <i></i> Websites <i></i> Minecraft add-ons <i></i> Kotlin <i></i> Node <i></i> Bedrock <i></i>"
    ar = "تطبيقات أندرويد <i></i> بوتات واتساب <i></i> بوتات تيلجرام <i></i> مواقع <i></i> إضافات ماين كرافت <i></i> Kotlin <i></i> Node <i></i> Bedrock <i></i>"
    block = f'<span class="en">{items}</span><span class="ar">{ar}</span>'
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{block}{block}</div></div>'

def sec_head(k_en, k_ar, t_en, t_ar, note_en="", note_ar="", link=""):
    note = f'<p class="sec-note en">{note_en}</p><p class="sec-note ar">{note_ar}</p>' if note_en else ""
    return f'''<div class="sec-head reveal">
  <div><div class="eyebrow en">{k_en}</div><div class="eyebrow ar">{k_ar}</div>
  <h2 class="en">{t_en}</h2><h2 class="ar">{t_ar}</h2>{link}</div>{note}</div>'''

# ---------------------------------------------------------------- home
def home():
    stats = "".join(f'<div class="stat"><b>{a}</b><span class="en">{b}</span><span class="ar">{c}</span></div>' for a, b, c in HOME["stats"])
    featured = [p for p in PROJECTS if p["slug"] in
                ("turbo-music", "yarn", "lord-bot", "minecraft-addons", "atheer", "rafiq-vet")]
    svc = "".join(f'<div class="svc-row reveal"><span class="svc-num">{i:02d}</span>'
                  f'<span class="svc-name"><span class="en">{a}</span><span class="ar">{b}</span></span>'
                  f'<span class="svc-desc"><span class="en">{c}</span><span class="ar">{d}</span></span></div>'
                  for i, (a, b, c, d) in enumerate(HOME["services"], 1))
    proc = "".join(f'<div class="proc-step reveal"><div class="proc-num">{i:02d}</div>'
                   f'<div class="proc-title"><span class="en">{a}</span><span class="ar">{b}</span></div>'
                   f'<p class="proc-text"><span class="en">{c}</span><span class="ar">{d}</span></p></div>'
                   for i, (a, b, c, d) in enumerate(HOME["steps"], 1))
    body = f'''<section class="hero">
  <div class="wrap">
    <div class="hero-top"><span class="dot"></span>
      <span class="eyebrow en">Independent developer — Egypt</span>
      <span class="eyebrow ar">مطوّر مستقل — مصر</span></div>
    <h1>
      <span class="line"><span class="en">I build</span><span class="ar">أبني</span></span>
      <span class="line"><span class="en">apps, bots</span><span class="ar">تطبيقات، بوتات</span></span>
      <span class="line"><span class="en">&amp; <em>worlds.</em></span><span class="ar">و<em>عوالم.</em></span></span>
    </h1>
    <div class="hero-bottom">
      <div>
        <p class="hero-lede"><span class="en">{HOME['lede_en']}</span><span class="ar">{HOME['lede_ar']}</span></p>
        <div class="hero-cta">
          <a class="btn" href="work.html"><span class="en">See all the work</span><span class="ar">شوف كل الشغل</span><span class="arw">→</span></a>
          <a class="btn ghost" href="contact.html"><span class="en">Talk to me</span><span class="ar">كلمني</span></a>
        </div>
      </div>
      <div class="hero-stats">{stats}</div>
    </div>
  </div>
  <div class="hero-crest" aria-hidden="true">{CREST}</div>
</section>
{marquee()}
<section class="sec" id="index">
  <div class="wrap">
    {sec_head("01 — The index", "٠١ — الفهرس", "Four shelves, <em>everything</em> on them.", "أربع رفوف، <em>كل حاجة</em> عليها.",
              "Apps, bots, worlds and pages. Every item opens a page with the whole story.", "تطبيقات، بوتات، عوالم وصفحات. كل عنصر بيفتح صفحة فيها الحكاية كاملة.")}
    <div class="cat-grid">{cat_cards(LEDGER, COUNTS)}</div>
  </div>
</section>
<section class="sec" id="work">
  <div class="wrap">
    {sec_head("02 — Selected", "٠٢ — مختار", "Things I built and <em>shipped.</em>", "حاجات بنيتها <em>ونزّلتها.</em>",
              "Six of fifteen. The rest are one click away.", "ستة من خمسة عشر. الباقي بعيد بضغطة.",
              '<a class="more-link" href="work.html"><span class="en">All 15 projects</span><span class="ar">الـ ١٥ مشروع</span> <span class="arw">→</span></a>')}
    <div class="work-list">{work_rows(featured)}</div>
  </div>
</section>
<section class="sec" id="services">
  <div class="wrap">
    {sec_head("03 — Services", "٠٣ — الخدمات", "What I can <em>make</em> for you.", "أقدر <em>أعمل</em> إيه لك.", "", "")}
    <div class="svc">{svc}</div>
  </div>
</section>
<section class="sec" id="process">
  <div class="wrap">
    {sec_head("04 — Process", "٠٤ — الطريقة", "Four steps, no <em>surprises.</em>", "أربع خطوات، بدون <em>مفاجآت.</em>", "", "")}
    <div class="proc">{proc}</div>
  </div>
</section>
<section class="sec" id="about">
  <div class="wrap about">
    <div class="reveal">
      <div class="eyebrow en">05 — About</div><div class="eyebrow ar">٠٥ — عني</div>
      <p class="about-lede" style="margin-top:18px"><span class="en">I am Axel. I build the thing, then I use it until it is right.</span><span class="ar">أنا أكسل. ببني الحاجة، وبعدين أستخدمها لحد ما تبقى صح.</span></p>
      <p class="about-body"><span class="en">Most of what is here was built for a real person who was going to open it the same night. That is the standard: it has to work on a phone, offline, with a bad connection, before it is allowed to look good.</span><span class="ar">معظم اللي هنا اتعمل لشخص حقيقي كان هيفتحه نفس الليلة. ده المعيار: لازم يشتغل على الموبايل، أوفلاين، بنت وحش، قبل ما يُسمح له يبان حلو.</span></p>
      <a class="btn ghost" href="about.html" style="margin-top:26px"><span class="en">More about me</span><span class="ar">أكتر عني</span><span class="arw">→</span></a>
    </div>
    <div class="about-mark reveal">
      <span class="ring"></span><span class="ring"></span><span class="ring"></span>
      <span class="corner c1"></span><span class="corner c2"></span><span class="corner c3"></span><span class="corner c4"></span>
      <div class="about-crest">{CREST}</div>
      <span class="tagline">AX · FLASH TEAM</span>
    </div>
  </div>
</section>
<section class="contact" id="contact">
  <div class="wrap">
    <h2><span class="en">Let's build <em>yours.</em></span><span class="ar">خلينا نبني <em>بتاعك.</em></span></h2>
    <div class="contact-links">
      <a class="contact-link" href="{SITE['channel']}" target="_blank" rel="noopener"><span class="k en">WhatsApp channel</span><span class="k ar">قناة واتساب</span><span class="v"><span class="en">Follow</span><span class="ar">تابع</span><span>→</span></span></a>
      <a class="contact-link" href="{SITE['repo_url']}" target="_blank" rel="noopener"><span class="k en">GitHub</span><span class="k ar">جيتهاب</span><span class="v"><span>lord-6-7</span><span>→</span></span></a>
      <a class="contact-link" href="contact.html"><span class="k en">Start a project</span><span class="k ar">ابدأ مشروع</span><span class="v"><span class="en">Say hello</span><span class="ar">قول أهلاً</span><span>→</span></span></a>
    </div>
  </div>
</section>'''
    return page(SITE["title_en"], SITE["desc_en"], body, "index.html")

w("index.html", home())
print("home ok")

# ---------------------------------------------------------------- work index
def work_page():
    filters = [("all", "All", "الكل")] + [(c["slug"], c["en"], c["ar"]) for c in
               [CATS[0], WHATSAPP, TELEGRAM, NODE, CATS[2], CATS[3]]]
    bar = "".join(f'<button class="chip{" on" if s == "all" else ""}" data-filter="{s}">'
                  f'<span class="en">{a}</span><span class="ar">{b}</span></button>' for s, a, b in filters)
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="crumbs"><a href="index.html"><span class="en">Home</span><span class="ar">الرئيسية</span></a><i>/</i>
      <span><span class="en">Work</span><span class="ar">الشغل</span></span></div>
    <div class="eyebrow en">The full index</div><div class="eyebrow ar">الفهرس الكامل</div>
    <h1 class="display"><span class="en">Everything, <em>listed.</em></span><span class="ar">كل حاجة، <em>مكتوبة.</em></span></h1>
    <p class="lede"><span class="en">Fifteen projects with a page each, plus the shelf of twenty-five Minecraft add-ons behind one of them. Filter by what it is.</span><span class="ar">خمسة عشر مشروع لكل واحد صفحة، ومعاهم رف الـ ٢٥ إضافة ماين كرافت ورا واحدة منهم. فلتر باللي إنت عايزه.</span></p>
    <div class="filter-bar" role="group" aria-label="Filter">{bar}</div>
  </div>
</section>
<section class="sec-sm">
  <div class="wrap">
    <div class="work-list" id="work-list">{work_rows(PROJECTS)}</div>
    <p class="empty-note" id="empty-note"><span class="en">Nothing on this shelf yet.</span><span class="ar">مفيش حاجة على الرف ده لسه.</span></p>
  </div>
</section>
<script src="assets/js/work-filter.js"></script>'''
    return page("Work — AXEL", "Every project: Android apps, WhatsApp and Telegram bots, Node services, Minecraft add-ons and websites.", body, "work.html")

# ---------------------------------------------------------------- category
def cat_page(cat, projects, nxt):
    rows = work_rows(projects) if projects else ""
    count_label = (f'<span class="en">{len(projects):02d} projects</span><span class="ar">{len(projects):02d} مشروع</span>'
                   if projects else '<span class="en">Open for builds</span><span class="ar">متاح للطلبات</span>')
    empty = "" if projects else f'''<div class="empty-block reveal">
      <p><span class="en">{cat.get('empty_en','')}</span><span class="ar">{cat.get('empty_ar','')}</span></p></div>'''
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="crumbs"><a href="work.html"><span class="en">Work</span><span class="ar">الشغل</span></a><i>/</i>
      <span><span class="en">{h(cat['en'])}</span><span class="ar">{h(cat['ar'])}</span></span></div>
    <div class="p-top"><span class="p-num">{cat['num']}</span>
      <span class="p-cat">{count_label}</span></div>
    <h1 class="display"><span class="en">{cat['en']}</span><span class="ar">{cat['ar']}</span></h1>
    <p class="lede"><span class="en">{cat['lede_en']}</span><span class="ar">{cat['lede_ar']}</span></p>
    {facts_table(cat['facts'], 'spec-strip')}
  </div>
</section>
<section class="sec-sm"><div class="wrap">
  <div class="work-list">{rows}</div>{empty}
</div></section>
<section class="sec-sm"><div class="wrap">{caps_grid(cat['caps'])}</div></section>
<div class="wrap">{pager(None, nxt)}</div>'''
    return page(f"{cat['en']} — AXEL", cat["lede_en"][:180], body, cat["slug"] + ".html")

# ---------------------------------------------------------------- bots hub
def bots_page():
    cards = [(WHATSAPP, "04", "four bots in service"), (TELEGRAM, "—", "private builds"), (NODE, "—", "under the bots")]
    grid = "".join(f'''<a class="bot-card reveal" href="{c['slug']}.html">
      <span class="bot-num">{c['num']}</span>
      <span class="bot-name"><span class="en">{h(c['en'])}</span><span class="ar">{h(c['ar'])}</span></span>
      <span class="bot-desc"><span class="en">{h(c['short_en'])}</span><span class="ar">{h(c['short_ar'])}</span></span>
      <span class="bot-arw">→</span></a>''' for c, _, _ in cards)
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="crumbs"><a href="work.html"><span class="en">Work</span><span class="ar">الشغل</span></a><i>/</i>
      <span><span class="en">Bots</span><span class="ar">البوتات</span></span></div>
    <div class="eyebrow en">02 — Bots</div><div class="eyebrow ar">٠٢ — البوتات</div>
    <h1 class="display"><span class="en">Bots, and the <em>plumbing</em> under them.</span><span class="ar">بوتات، و<em>المواسير</em> اللي تحتها.</span></h1>
    <p class="lede"><span class="en">Four WhatsApp bots in service, a Telegram line, and the Node services that keep them connected. Each has its own page — this is the shelf.</span><span class="ar">أربع بوتات واتساب شغالة، وخط تيلجرام، وخدمات Node اللي بتخليهم متصلين. كل واحد له صفحته — ده الرف.</span></p>
  </div>
</section>
<section class="sec-sm"><div class="wrap"><div class="bot-grid">{grid}</div></div></section>
<section class="sec-sm"><div class="wrap">
  {sec_head("In service", "شغالة", "The bots <em>running</em> right now.", "البوتات اللي <em>شغالة</em> دلوقتي.", "", "")}
  <div class="work-list">{work_rows(BY['whatsapp'])}</div>
</div></section>
<div class="wrap">{pager(None, CATS[0])}</div>'''
    return page("Bots — AXEL", "WhatsApp, Telegram and Node bots.", body, "bots.html")

# ---------------------------------------------------------------- project
def proj_page(p, prev, nxt):
    secs = "".join(f'''<div class="p-sec">
      <h2><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></h2>
      <p><span class="en">{h(c)}</span><span class="ar">{h(d)}</span></p></div>''' for a, b, c, d in p["secs"])
    mods = ""
    if p.get("mods"):
        items = "".join(f'<li><span class="m-name"><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></span>'
                        f'<span class="m-desc"><span class="en">{h(c)}</span><span class="ar">{h(d)}</span></span></li>'
                        for a, b, c, d in p["mods"])
        mods = f'''<section class="sec-sm"><div class="wrap">
          <h2 class="blk-title big"><span class="en">The shelf — {len(p['mods'])} add-ons</span><span class="ar">الرف — {len(p['mods'])} إضافة</span></h2>
          <ul class="mods">{items}</ul></div></section>'''
    links = ""
    if p.get("url"):
        links += f'<a class="aside-link" href="{p["url"]}" target="_blank" rel="noopener"><span class="en">Open the live site</span><span class="ar">افتح الموقع</span><span>↗</span></a>'
    if p.get("repo"):
        links += f'<a class="aside-link" href="{p["repo"]}" target="_blank" rel="noopener"><span class="en">Repository</span><span class="ar">المستودع</span><span>↗</span></a>'
    facts = [("Year", "السنة", p["year"], p["year"]),
             ("Category", "النوع", p["cat_en"], p["cat_ar"]),
             ("Status", "الحالة", p["status_en"], p["status_ar"]),
             ("Stack", "الستاك", " · ".join(p["stack"]), " · ".join(p["stack"]))]
    body = f'''<section class="p-hero">
  <div class="wrap">
    <div class="crumbs"><a href="work.html"><span class="en">Work</span><span class="ar">الشغل</span></a><i>/</i>
      <a href="{CAT_PAGE[p['cat']]}"><span class="en">{h(p['cat_en'])}</span><span class="ar">{h(p['cat_ar'])}</span></a><i>/</i>
      <span><span class="en">{h(p['en'])}</span><span class="ar">{h(p['ar'])}</span></span></div>
    <div class="p-top"><span class="p-num">{p['num']}</span><span class="p-cat">{h(p['cat_en'])} · {p['year']}</span></div>
    <h1 class="display p-title"><span class="en">{h(p['en'])}</span><span class="ar">{h(p['ar'])}</span></h1>
    <p class="p-sub"><span class="en">{h(p['sub_en'])}</span><span class="ar">{h(p['sub_ar'])}</span></p>
  </div>
</section>
<section class="p-body"><div class="wrap p-cols">
  <div class="p-main">
    <p class="p-lede"><span class="en">{h(p['lede_en'])}</span><span class="ar">{h(p['lede_ar'])}</span></p>
    {secs}
    {feat_grid(p['feats'])}
    {notes_list(p['notes'])}
  </div>
  <aside class="p-aside">
    {facts_table(facts)}
    {links}
  </aside>
</div></section>
{mods}
<div class="wrap">{pager(prev, nxt)}</div>'''
    return page(f"{p['en']} — AXEL", p["sub_en"], body, p["cat"] + ".html")

# ---------------------------------------------------------------- simple pages
def simple_page(slug, key_en, key_ar, title_en, title_ar, lede_en, lede_ar, inner, desc, active=""):
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="crumbs"><a href="index.html"><span class="en">Home</span><span class="ar">الرئيسية</span></a><i>/</i>
      <span><span class="en">{title_en}</span><span class="ar">{title_ar}</span></span></div>
    <div class="eyebrow en">{key_en}</div><div class="eyebrow ar">{key_ar}</div>
    <h1 class="display"><span class="en">{title_en}</span><span class="ar">{title_ar}</span></h1>
    <p class="lede"><span class="en">{lede_en}</span><span class="ar">{lede_ar}</span></p>
  </div>
</section>
{inner}'''
    return page(f"{title_en} — AXEL", desc, body, active)

def about_page():
    body = "".join(f'<p><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></p>' for a, b in zip(ABOUT["body_en"], ABOUT["body_ar"]))
    inner = f'''<section class="sec-sm"><div class="wrap p-cols">
  <div class="p-main prose"><p class="p-lede"><span class="en">{ABOUT['lede_en']}</span><span class="ar">{ABOUT['lede_ar']}</span></p>{body}</div>
  <aside class="p-aside">{facts_table(ABOUT['facts'])}</aside></div></section>'''
    return simple_page("about", "About", "عني", "About", "عني", "", "", inner,
                       "Axel — independent developer in Egypt, shipping as FLASH Team.", "about.html")

def uses_page():
    blocks = "".join(f'''<div class="use-block reveal"><h2><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></h2>
      <ul>{"".join(f'<li>{h(x)}</li>' for x in items)}</ul></div>''' for a, b, items in USES["groups"])
    inner = f'<section class="sec-sm"><div class="wrap"><div class="uses">{blocks}</div></div></section>'
    return simple_page("uses", "The kit", "العدة", "The kit", "العدة", USES["lede_en"], USES["lede_ar"], inner,
                       "The tools and stacks behind the work.", "uses.html")

def contact_page():
    hrefs = [SITE["channel"], SITE["repo_url"], SITE["channel"]]
    rows = ""
    for (a, b, c, d), href in zip(CONTACT["links"], hrefs):
        rows += (f'<a class="contact-link" href="{href}" target="_blank" rel="noopener">'
                 f'<span class="k en">{h(a)}</span><span class="k ar">{h(b)}</span>'
                 f'<span class="v"><span class="en">{h(c)}</span><span class="ar">{h(d)}</span><span>→</span></span></a>')
    inner = f'''<section class="sec-sm"><div class="wrap"><div class="contact-links three">{rows}</div>
  <div class="contact-note reveal">
    <p><span class="en">For a build, a fix, or a bot that stopped working — the channel is the fastest way. Tell me what the thing should do and who opens it.</span>
    <span class="ar">لطلب بناء، تصليح، أو بوت وقف — القناة أسرع طريقة. قولي الحاجة المفروض تعمل إيه ومين هيفتحها.</span></p>
  </div></div></section>'''
    return simple_page("contact", "Contact", "كلمني", "Contact", "كلمني", CONTACT["lede_en"], CONTACT["lede_ar"], inner,
                       "How to reach Axel.", "contact.html")

def colophon_page():
    items = "".join(f'''<div class="colo reveal"><h2><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></h2>
      <p><span class="en">{h(c)}</span><span class="ar">{h(d)}</span></p></div>''' for a, b, c, d in COLOPHON["items"])
    inner = f'<section class="sec-sm"><div class="wrap"><div class="colo-list">{items}</div></div></section>'
    return simple_page("colophon", "Colophon", "كولوفون", "Colophon", "كولوفون", COLOPHON["lede_en"], COLOPHON["lede_ar"], inner,
                       "How this site is made.", "colophon.html")

def notfound():
    body = f'''<section class="page-hero nf"><div class="wrap">
  <div class="eyebrow en">404</div><div class="eyebrow ar">٤٠٤</div>
  <h1 class="display"><span class="en">This page <em>isn't.</em></span><span class="ar">الصفحة دي <em>مش موجودة.</em></span></h1>
  <p class="lede"><span class="en">The link is old, or the page never existed. The work index is a better place to be.</span><span class="ar">اللينك قديم، أو الصفحة مكانتش موجودة أصلاً. فهرس الشغل مكان أحسن.</span></p>
  <a class="btn" href="work.html" style="margin-top:26px"><span class="en">Go to the work</span><span class="ar">روح للشغل</span><span class="arw">→</span></a>
</div></section>'''
    return page("404 — AXEL", "Page not found.", body, "")

# ---------------------------------------------------------------- write
def main():
    n = {}
    n["work.html"] = w("work.html", work_page())
    n["bots.html"] = w("bots.html", bots_page())
    for i, cat in enumerate([CATS[0], WHATSAPP, TELEGRAM, NODE, CATS[2], CATS[3]]):
        nxt = [CATS[0], WHATSAPP, TELEGRAM, NODE, CATS[2], CATS[3]][(i + 1) % 6]
        projs = BY.get(cat["slug"], [])
        n[cat["slug"] + ".html"] = w(cat["slug"] + ".html", cat_page(cat, projs, nxt))
    for i, p in enumerate(PROJECTS):
        prev = PROJECTS[i - 1] if i > 0 else None
        nxt = PROJECTS[i + 1] if i < len(PROJECTS) - 1 else None
        n[p["slug"] + ".html"] = w(p["slug"] + ".html", proj_page(p, prev, nxt))
    n["about.html"] = w("about.html", about_page())
    n["uses.html"] = w("uses.html", uses_page())
    n["contact.html"] = w("contact.html", contact_page())
    n["colophon.html"] = w("colophon.html", colophon_page())
    n["404.html"] = w("404.html", notfound())

    urls = ["index.html", "work.html", "bots.html"] + [c["slug"] + ".html" for c in
            [CATS[0], WHATSAPP, TELEGRAM, NODE, CATS[2], CATS[3]]] + \
           [p["slug"] + ".html" for p in PROJECTS] + ["about.html", "uses.html", "contact.html", "colophon.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>https://lord-6-7.github.io/axel/{u}</loc><lastmod>2026-12-27</lastmod></url>")
    sm.append("</urlset>")
    w("sitemap.xml", "\n".join(sm))
    w("robots.txt", "User-agent: *\nAllow: /\nSitemap: https://lord-6-7.github.io/axel/sitemap.xml\n")
    print("pages:", len(n) + 1, "total bytes:", sum(n.values()))

main()
