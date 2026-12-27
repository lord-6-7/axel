# -*- coding: utf-8 -*-
from templates import bi, h

def work_rows(projects, catname=None):
    out = []
    for p in projects:
        cn_en = p.get("cat_en", catname or "")
        tags = "".join(f'<i class="tag">{h(t)}</i>' for t in p["stack"][:3])
        ext = ' target="_blank" rel="noopener"' if p.get("url") else ""
        href = p.get("url") or (p["slug"] + ".html")
        out.append(f'''<a class="work-row reveal" href="{href}"{ext} data-cat="{p['cat']}" data-peek="{h(p['en'].split()[0])}" data-num="{p['num']}">
  <span class="w-num">{p['num']}</span>
  <span class="w-name"><span class="en">{h(p['en'])}</span><span class="ar">{h(p['ar'])}</span>
    <small class="en">{h(cn_en)} · {h(p['stack'][0])}</small><small class="ar">{h(p.get('cat_ar',''))} · {h(p['stack'][0])}</small></span>
  <span class="w-meta"><span class="en">{h(p['sub_en'])}</span><span class="ar">{h(p['sub_ar'])}</span>
    <span class="w-tags"><span class="en">{tags}</span><span class="ar">{tags}</span></span></span>
  <span class="w-arw">→</span>
</a>''')
    return "\n".join(out)

def cat_cards(cats, counts):
    out = []
    for c in cats:
        n = counts.get(c["slug"], "—")
        out.append(f'''<a class="cat-card reveal" href="{c['slug']}.html">
  <span class="cat-num">{c['num']}</span>
  <span class="cat-name"><span class="en">{h(c['en'])}</span><span class="ar">{h(c['ar'])}</span></span>
  <span class="cat-desc"><span class="en">{h(c['short_en'])}</span><span class="ar">{h(c['short_ar'])}</span></span>
  <span class="cat-count">{n}</span>
  <span class="cat-arw">→</span>
</a>''')
    return "\n".join(out)

def feat_grid(feats, title_en="What is in it", title_ar="اللي جواه"):
    items = "".join(f'<li><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></li>' for a, b in feats)
    return f'''<div class="feat-block">
  <h3 class="blk-title"><span class="en">{title_en}</span><span class="ar">{title_ar}</span></h3>
  <ul class="feat-grid">{items}</ul>
</div>'''

def notes_list(notes):
    items = "".join(f'<li><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></li>' for a, b in notes)
    return f'''<div class="feat-block">
  <h3 class="blk-title"><span class="en">Under the hood</span><span class="ar">تحت الغطا</span></h3>
  <ul class="notes">{items}</ul>
</div>'''

def facts_table(facts, cls="facts"):
    rows = "".join(f'<div><dt><span class="en">{h(k1)}</span><span class="ar">{h(k2)}</span></dt>'
                   f'<dd><span class="en">{h(v1)}</span><span class="ar">{h(v2)}</span></dd></div>'
                   for k1, k2, v1, v2 in facts)
    return f'<dl class="{cls}">{rows}</dl>'

def caps_grid(caps, title_en="What I build here", title_ar="ببني إيه هنا"):
    items = "".join(f'<li><h3><span class="en">{h(a)}</span><span class="ar">{h(b)}</span></h3>'
                    f'<p><span class="en">{h(c)}</span><span class="ar">{h(d)}</span></p></li>' for a, b, c, d in caps)
    return f'''<section class="sec-sm">
  <div class="sec-head reveal"><div>
    <div class="eyebrow en">Capabilities</div><div class="eyebrow ar">القدرات</div>
    <h2 class="en">{title_en}</h2><h2 class="ar">{title_ar}</h2></div></div>
  <ul class="caps">{items}</ul>
</section>'''

def pager(prev, nxt):
    def cell(p, kind):
        if not p:
            return ""
        lab_en = "Previous" if kind == "prev" else "Next"
        lab_ar = "السابق" if kind == "prev" else "التالي"
        return f'''<a class="pager-cell {kind}" href="{p['slug']}.html">
      <span class="pager-k"><span class="en">{lab_en}</span><span class="ar">{lab_ar}</span></span>
      <span class="pager-v"><span class="en">{h(p['en'])}</span><span class="ar">{h(p['ar'])}</span></span></a>'''
    solo = " solo" if not (prev and nxt) else ""
    return f'<nav class="pager{solo}">{cell(prev, "prev")}{cell(nxt, "next")}</nav>'
