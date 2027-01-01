"""Build the AMCIPP site: python3 build.py  ->  dist/ (static files, any host)."""
import base64, datetime, glob, hashlib, html as H, json, os, re, shutil, urllib.parse
from PIL import Image
from content import (INDEXNOW_KEY, LANGS, DIR, CONTACT, SLUG, MONTHS, T, EXTRA_LABEL, NEWS, UNE, EVENTS, NEWSLETTER, SITE_URL, OG_LOCALE, SHARE_ALT, GOATCOUNTER, SOCIAL, FOLLOW)
from pages import DESC, P, RUBRICS, PAGE_RUBRIC, GROUPS, DRAWER_UI, SUBNAVS, LOGO_ALT, ORG, ORG_REFS, AP_MENU, AP_UI, AP_WORD, AP_READ
from veille import NOBEL, FOUNDERS, REFORMS, SEED_NEWS
from blog import TOPICS, UI as BLOG_UI, IMAGES as BLOG_IMAGES, POSTS, NETWORKS, commons_page
import colloque as COL
from journal import NAME as JNAME, UI as JUI, KEYS as JKEYS, BLURB as JBLURB, ISSUES, ARTICLES, CHARTER, COVER, ISSN, FORTHCOMING
VEILLE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'veille.json'), encoding='utf-8'))
BUILD_DAY = datetime.date.today()

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
YEAR = datetime.date.today().year
SEARCH_DOCS = {l: [] for l in LANGS}


# ---------- paths ----------
def page_path(lang, key):
    s = SLUG[lang][key]
    return f'{lang}/index.html' if not s else f'{lang}/{s}/index.html'

def rel(frm, to):
    return os.path.relpath(to, os.path.dirname(frm)).replace(os.sep, '/')

def assets(frm):
    return rel(frm, 'assets/x')[:-1]

def href(lang, frm, target):
    """target: 'page', 'page#section' or '#anchor-on-home'."""
    if target.startswith('#'):
        home = page_path(lang, 'home')
        return target if frm == home else rel(frm, home) + target
    key, _, anchor = target.partition('#')
    if key == 'home':
        url = rel(frm, page_path(lang, 'home'))
    else:
        url = rel(frm, page_path(lang, key))
    if anchor:
        return (anchor and '#' + anchor) if page_path(lang, key) == frm else url + '#' + anchor
    return url

def label_of(lang, target):
    key, _, anchor = target.partition('#')
    if target.startswith('#'):
        return EXTRA_LABEL[lang][target]
    if anchor and key in P:
        for sec in P[key][lang]['sections']:
            if sec['id'] == anchor:
                return sec['h2']
            for it in sec.get('items', []):
                if it[0] == anchor:
                    return it[1]
    if key in EXTRA_LABEL[lang]:
        return EXTRA_LABEL[lang][key]
    if key in P:
        return P[key][lang]['title'] if key != 'apropos' else T[lang]['nav']['apropos']
    return T[lang]['nav'].get(key) or EXTRA_LABEL[lang][key]

def fmt_date(lang, iso):
    parts = [int(x) for x in iso.split('-')]
    if len(parts) == 2:
        return f'{MONTHS[lang][parts[1] - 1]} {parts[0]}'
    y, m, d = parts
    return f'{d} {MONTHS[lang][m - 1]} {y}'

def pick(lang, text):
    """'fr|ar|en' variants in one string."""
    if '|' not in text:
        return text
    return text.split('|')[LANGS.index(lang)]

def qurl(u):
    """Spaces and non-ASCII letters percent-encoded, reserved characters kept, then escaped for an attribute."""
    return H.escape(urllib.parse.quote(u, safe=":/?#[]@!$&'()*+,;=%~"))

def within(items, days):
    limit = (BUILD_DAY - datetime.timedelta(days=days)).isoformat()
    return [i for i in items if i['date'] >= limit[:len(i['date'])]]

def news_items():
    """Hand-picked news (veille.SEED_NEWS) and what the feeds brought, newest first, for two years."""
    seen, out = set(), []
    for i in sorted(SEED_NEWS + VEILLE.get('news', []), key=lambda i: i['date'], reverse=True):
        if i['url'] not in seen:
            seen.add(i['url'])
            out.append(i)
    return within(out, 730)

def morocco_items(n=6):
    return within(VEILLE.get('morocco', []), 365)[:n]

def journal_items(n=12, per=3):
    """Newest articles of the journal list, at most `per` from one journal, none already shown under Morocco."""
    taken, count, out = {p['doi'] for p in morocco_items()}, {}, []
    for p in within(VEILLE.get('papers', []), 120):
        if p['doi'] in taken or count.get(p['source'], 0) >= per:
            continue
        count[p['source']] = count.get(p['source'], 0) + 1
        out.append(p)
        if len(out) == n:
            break
    return out

def band_items(n=3):
    """Home band: a recent study on Morocco first when there is one, then a recent news item and other journals, one each, newest first."""
    first = within(morocco_items(1), 120)
    picks = within(news_items()[:1], 60)
    used = {i['source'] for i in first + picks}
    for p in journal_items(40, 1) + news_items():
        if len(first) + len(picks) >= n:
            break
        if p['source'] not in used and p not in picks and p not in first:
            picks.append(p)
            used.add(p['source'])
    return first + sorted(picks, key=lambda i: i['date'], reverse=True)[:n - len(first)]

def ref_list(lang, items, heading='h3'):
    """External news and articles: source in italics as in a reference list, then the date, then the linked title."""
    out = []
    for i in items:
        la = f' lang="{i["lang"]}" dir="{"rtl" if i["lang"] == "ar" else "ltr"}"'
        cls = ' class="ar"' if re.search('[\u0600-\u06ff]', i['source']) else ''
        out.append(f'<li><p class="meta cite-line"><cite dir="auto"{cls}>{H.escape(i["source"])}</cite><time datetime="{i["date"]}">{fmt_date(lang, i["date"])}</time></p>'
                   f'<{heading}{la}><a href="{qurl(i["url"])}" rel="noopener">{H.escape(i["title"])}</a></{heading}></li>')
    return f'<ul class="tease feed">{"".join(out)}</ul>' if out else ''

def join_names(lang, names):
    if len(names) == 1:
        return names[0]
    return ', '.join(names[:-1]) + {'fr': ' et ', 'ar': ' و', 'en': ' and '}[lang] + names[-1]

def nobel_rows(lang):
    """Prizes added by fetch_veille.py from the Nobel API (official English wording until someone adds a translation
    to veille.NOBEL), then the prizes written by hand."""
    rows = []
    known = {n['year'] for n in NOBEL}
    for n in VEILLE.get('nobel', []):
        if n['year'] in known:
            continue
        parts = [f'<span lang="en" dir="ltr">{H.escape(join_names("en" if lang == "ar" else lang, g["names"]))}</span>, '
                 f'<q lang="en" dir="ltr">{H.escape(g["motivation"])}</q>' for g in n['groups']]
        rows.append((n['year'], {'fr': ' ; ', 'ar': '؛ ', 'en': '; '}[lang].join(parts) + '.', n['url']))
    rows += [(n['year'], n[lang], n['url']) for n in NOBEL]
    return rows



# ---------- page parts ----------
# Browsers keep site.css and site.js for ten minutes on GitHub Pages; a version tag drawn from their content makes a
# change visible on the next page load instead.
import hashlib
ASSET_V = {f: hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', f), 'rb').read()).hexdigest()[:10]
           for f in ('site.css', 'site.js')}

def head(lang, title, desc, frm, early='', og=None, ld_extra=None):
    a = assets(frm)
    pre = (['IBMPlexSansArabic-400', 'IBMPlexSansArabic-600'] if lang == 'ar' else ['SourceSans3-400', 'SourceSans3-500'])
    pre = ''.join(f'<link rel="preload" href="{a}fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in pre)
    root = rel(frm, 'x')[:-1]
    url = SITE_URL + '/' + (frm[:-len('index.html')] if frm.endswith('index.html') else frm)
    counter = (f'\n<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'
               if GOATCOUNTER else '')
    ld = ''
    if frm == f'{lang}/index.html':
        org = {'@context': 'https://schema.org', '@type': 'Organization', 'name': T[lang]['fullname'], 'alternateName': 'AMCIPP',
               'url': url, 'logo': f'{SITE_URL}/assets/img/logo-hd.png', 'foundingDate': '2025-09-03',
               'foundingLocation': {'@type': 'Place', 'name': 'Rabat'}, 'email': CONTACT, 'description': desc, 'sameAs': [u for _, _, u in SOCIAL]}
        ld = '\n<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + '</script>'
    if ld_extra:
        ld += '\n<script type="application/ld+json">' + json.dumps(ld_extra, ensure_ascii=False) + '</script>'
    og = (f'<link rel="canonical" href="{url}">\n'
          f'<meta property="og:type" content="{og["type"] if og else "website"}">\n<meta property="og:site_name" content="AMCIPP">\n'
          f'<meta property="og:title" content="{H.escape(title)}">\n<meta property="og:description" content="{H.escape(desc)}">\n'
          f'<meta property="og:url" content="{url}">\n<meta property="og:locale" content="{OG_LOCALE[lang]}">\n'
          f'<meta property="og:image" content="{og["image"] if og else SITE_URL + "/assets/img/share.jpg"}">\n'
          f'<meta property="og:image:width" content="{og["w"] if og else 1200}">\n<meta property="og:image:height" content="{og["h"] if og else 630}">\n'
          f'<meta property="og:image:alt" content="{H.escape(og["alt"]) if og else SHARE_ALT[lang]}">\n<meta name="twitter:card" content="summary_large_image">'
          + (f'\n<meta property="article:published_time" content="{og["published"]}">' if og and og.get('published') else ''))
    return f'''<!doctype html>
<html lang="{lang}" dir="{DIR[lang]}" data-root="{root}" data-assets="{a}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{early}<title>{title}</title>
<meta name="description" content="{H.escape(desc)}">
{og}
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{a}img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{a}img/apple-touch-icon.png">
{pre}
<link rel="stylesheet" href="{a}site.css?v={ASSET_V["site.css"]}">
<script src="{a}site.js?v={ASSET_V["site.js"]}" defer></script>{counter}{ld}
</head>
<body>
'''

SHORT = {'fr': 'FR', 'ar': 'عربي', 'en': 'EN'}
SEARCH_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>'

def langs(lang, frm, key, alt=None):
    out = []
    for l in LANGS:
        if l == lang:
            out.append(f'<span class="cur" lang="{l}">{SHORT[l]}</span>')
        else:
            out.append(f'<a href="{rel(frm, alt[l] if alt else page_path(l, key))}" lang="{l}" hreflang="{l}">{SHORT[l]}<span class="sr-only"> {T[lang]["lang_names"][l]}</span></a>')
    return ''.join(out)

def same_label(a, b):
    """True when a section label only repeats the page title, articles and case aside ('Commissions' and 'Les commissions')."""
    def n(s):
        s = s.lower().replace('’', "'").strip()
        for art in ('les ', 'la ', 'le ', "l'", 'the '):
            if s.startswith(art):
                s = s[len(art):]
        return s.strip()
    return n(a) == n(b)

def live(target):
    """False for a link whose destination is switched off: the newsletter, or the agenda while no event is listed."""
    if target == '#lettre':
        return NEWSLETTER
    if target.endswith('#agenda'):
        return bool(EVENTS)
    return True

CHEV_R = '<svg class="chev" width="18" height="18" viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M7 4l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>'
CHEV_D = '<svg class="chev-d" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
ARROW = '<svg class="arr" width="30" height="20" viewBox="0 0 30 20" aria-hidden="true" focusable="false"><path d="M1 10h26M19 2l8 8-8 8" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
BURGER = '<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true" focusable="false"><path d="M3 7h20M3 13h20M3 19h20" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
CROSS = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 5l14 14M19 5 5 19" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'

def first_sentence(text):
    text = re.sub(r'<[^>]+>', '', text).replace('{email}', CONTACT).strip()
    m = re.match(r'(.+?[.!?؟])(?:\s|$)', text, flags=re.S)
    return (m.group(1) if m else text).strip()

def blurb(lang, target):
    """Title and first sentence of a page or section, for a featured item in the menu."""
    key, _, anchor = target.partition('#')
    d, text = P[key][lang], ''
    if anchor:
        s = next((x for x in d['sections'] if x['id'] == anchor), None)
        if s:
            # a section whose text now lives in its coming-up block still gives the menu its first sentence
            text = (s.get('word') or s.get('paras') or ([s['timeline'][0][1]] if s.get('timeline') else None) or ([s['soon']['lead']] if s.get('soon') else None) or [s.get('note', '')])[0]
    return label_of(lang, target), first_sentence(text or DESC.get(key, {}).get(lang) or d.get('dek', ''))

def group_heading(lang, h):
    if h is None:
        return ''
    if '#' in h:
        return label_of(lang, h)
    if h in P:
        return P[h][lang]['label']
    return GROUPS[h][lang]

def rub_title(lang, title, over):
    return title[lang] if title else P[over.partition('#')[0]][lang]['title']

def rub_groups(lang, frm, groups, head_tag):
    """A rubric's groups of links. The drawer heads them with h3 under its h2; the bar's panels, inside the header, with p."""
    gs = []
    for h, targets in groups:
        name = lambda x: SUBNAVS['apropos'][lang][x] if x in SUBNAVS['apropos']['keys'] else label_of(lang, x)   # the About pages by their names in the section's row
        links = ''.join(f'<li><a href="{href(lang, frm, x)}">{name(x)}</a></li>' for x in targets if live(x))
        hh = group_heading(lang, h)
        head = (f'<h3>{hh}</h3>' if head_tag == 'h3' else f'<p class="dr-gh">{hh}</p>') if hh else ''
        gs.append(f'<div class="dr-group">{head}<ul>{links}</ul></div>')
    one = ' one' if len(groups) == 1 else ''
    return f'<div class="dr-groups{one}">{"".join(gs)}</div>'

def rub_featured(lang, frm, featured):
    """Two featured items: title, first sentence of the section or page; for news, the two latest items with their date."""
    if featured == 'news':
        items = [(q[lang]['title'], first_sentence(q[lang]['dek']), rel(frm, post_path(lang, q)), fmt_date(lang, q['date']))
                 for q in live_posts()[:2]]
    else:
        items = []
        for x in featured:
            x, own = x if isinstance(x, tuple) else (x, None)
            ti, de = blurb(lang, x)
            items.append((own[lang] if own else ti, de, href(lang, frm, x), ''))
    return '<ul>' + ''.join(f'<li><a class="dr-f" href="{x}"><span class="dr-f-t">{ti}</span>'
                            + (f'<span class="dr-f-m">{me}</span>' if me else '') + f'<span class="dr-f-d">{de}</span></a></li>'
                            for ti, de, x, me in items) + '</ul>'

def drawer(lang, frm, key, cur, alt=None):
    """The menu that opens from the side: rubrics on a dark column, the chosen rubric's links, two featured items."""
    t, ui, a = T[lang], DRAWER_UI[lang], assets(frm)
    sel = cur if cur in {r[0] for r in RUBRICS} else RUBRICS[0][0]   # the conference's pages have a button, not a rubric
    rubs, layers, feats = [], [], []
    for rid, short, title, over, groups, featured in RUBRICS:
        on = rid == sel
        hid = '' if on else ' hidden'
        rubs.append(f'<li><button class="dr-rub" type="button" data-rubric="{rid}" aria-controls="dl-{rid}" aria-expanded="{"true" if on else "false"}"><span>{short[lang]}</span>{CHEV_R}</button></li>')
        layers.append(f'<section class="dr-layer" id="dl-{rid}" aria-labelledby="dl-{rid}-h"{hid}>'
                      f'<button class="dr-back" type="button">{CHEV_R}{ui["back"]}</button>'
                      f'<h2 class="dr-title" id="dl-{rid}-h"><a href="{href(lang, frm, over)}"><span>{rub_title(lang, title, over)}</span>{ARROW}</a></h2>'
                      f'{ap_list(lang, frm, key) if rid == "apropos" else rub_groups(lang, frm, groups, "h3")}</section>')
        feats.append(f'<div class="dr-feat" data-for="{rid}"{hid}><p class="dr-feat-h">{ui["featured"]}</p>{rub_featured(lang, frm, featured)}</div>')
    return f'''<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="{t["menu"]}" data-cur="{sel}" hidden>
 <div class="dr-side">
  <div class="dr-head"><button class="dr-close" type="button">{CROSS}<span class="sr-only">{t["close"]}</span></button><a class="dr-logo" href="{href(lang, frm, "home")}"><img src="{a}img/logo-white.png" alt="{t["logo_alt"]}" width="157" height="40"></a></div>
  <form class="dr-search" role="search" action="#" data-none="{t["search_none"]}"><label class="sr-only" for="dq-{lang}">{t["search_label"]}</label><input id="dq-{lang}" type="search" placeholder="{t["search_label"]}" autocomplete="off">{SEARCH_ICON}</form>
  <ul class="dr-rubs">{"".join(rubs)}</ul>
  {colloque_button(lang, frm, key, "dr-col")}<a class="dr-join" href="{href(lang, frm, "adhesion")}"{' aria-current="page"' if key == 'adhesion' else ''}>{P["adhesion"][lang]["label"]}</a>
  <div class="dr-langs">{langs(lang, frm, key, alt)}</div>
 </div>
 <div class="dr-main">{"".join(layers)}<section class="dr-layer dr-res" id="dl-search" aria-label="{ui["results"]}" hidden><button class="dr-back" type="button">{CHEV_R}{ui["back"]}</button><ul class="search-results" aria-live="polite"></ul></section></div>
 <div class="dr-aside">{"".join(feats)}</div>
</div>
'''

def mega(lang, frm, rid, title, over, groups, featured):
    """The panel a rubric of the bar drops down on hover or click: its links in groups, two featured items on grey."""
    ui = DRAWER_UI[lang]
    return (f'<div class="mega" id="mm-{rid}" hidden><div class="wrap mega-in">'
            f'<div class="mega-main"><p class="mega-title"><a href="{href(lang, frm, over)}"><span>{rub_title(lang, title, over)}</span>{ARROW}</a></p>'
            f'{rub_groups(lang, frm, groups, "p")}</div>'
            f'<div class="mega-feat dr-feat"><p class="dr-feat-h">{ui["featured"]}</p>{rub_featured(lang, frm, featured)}</div>'
            '</div></div>')

def dd_panel(lang, frm, rid, groups):
    """Domaines: a short list of the two groups of committees; each group links to the overview and opens its committees to the side."""
    rows = []
    for i, (h, targets) in enumerate(groups):
        links = ''.join(f'<li><a href="{href(lang, frm, x)}">{label_of(lang, x)}</a></li>' for x in targets if live(x))
        rows.append(f'<li class="dd-item"><a class="dd-link" href="{href(lang, frm, h)}"><span>{group_heading(lang, h)}</span>{CHEV_R}</a>'
                    f'<div class="dd-fly"><ul aria-label="{group_heading(lang, h)}">{links}</ul></div></li>')
    return f'<div class="mega dd" id="mm-{rid}" hidden><ul class="dd-list">{"".join(rows)}</ul></div>'


def ap_word(lang):
    """The president's word, as the À propos menus show it first and alone: its heading and its opening two sentences,
    or nothing while the word waits for his approval."""
    s = next(x for x in P['apropos'][lang]['sections'] if x['id'] == AP_WORD.split('#')[1])
    if s.get('hold'):
        return None
    sents = re.findall(r'.+?[.!?؟](?:\s|$)', s['word'][0])
    return s['h2'], ''.join(sents[:2]).strip()

def ap_panel(lang, frm, rid, key):
    """À propos: the section's pages in a short list; each opens to the side its one-line summary and its parts. The
    page being read is marked, and its row is the one open when the list drops down."""
    sn, rows = SUBNAVS['apropos'][lang], []
    for k, parts in AP_MENU:
        links = ''.join(f'<li><a href="{href(lang, frm, x)}">{label_of(lang, x)}</a></li>' for x in parts if live(x))
        here, cur = (' here', ' aria-current="page"') if k == key else ('', '')
        rows.append(f'<li class="dd-item{here}"><a class="dd-link" href="{href(lang, frm, k)}"{cur}><span>{sn[k]}</span>{CHEV_R}</a>'
                    f'<div class="dd-fly ap-fly"><p class="ap-d">{P[k][lang]["dek"]}</p><p class="ap-h">{AP_UI[lang]}</p>'
                    f'<ul aria-label="{sn[k]}">{links}</ul></div></li>')
    w = ap_word(lang)
    if w:   # first, alone above the pages: the president's word, its opening sentences to the side
        rows.insert(0, f'<li class="dd-item ap-word"><a class="dd-link" href="{href(lang, frm, AP_WORD)}"><span>{w[0]}</span>{CHEV_R}</a>'
                       f'<div class="dd-fly ap-fly"><p class="ap-q">{w[1]}</p><p class="ap-more"><a href="{href(lang, frm, AP_WORD)}">{AP_READ[lang]}</a></p></div></li>')
    return f'<div class="mega dd ap" id="mm-{rid}" hidden><ul class="dd-list">{"".join(rows)}</ul></div>'


def ap_list(lang, frm, key):
    """À propos in the side menu: the section's pages in one column, each with its one-line summary, the page being read marked."""
    sn, w = SUBNAVS['apropos'][lang], ap_word(lang)
    first = (f'<li class="dr-ap-word"><a href="{href(lang, frm, AP_WORD)}"><span class="dr-ap-t">{w[0]}</span><span class="dr-ap-d">{w[1]}</span></a></li>' if w else '')
    return '<ul class="dr-ap">' + first + ''.join(
        f'<li><a href="{href(lang, frm, k)}"{" aria-current=" + chr(34) + "page" + chr(34) if k == key else ""}><span class="dr-ap-t">{sn[k]}</span>'
        f'<span class="dr-ap-d">{P[k][lang]["dek"]}</span></a></li>' for k, _ in AP_MENU) + '</ul>'


def cards_block(lang, frm, cards):
    """The overview of the committees: each one's picture in a circle, its name and coordinator beneath, the whole a link to its page."""
    a = assets(frm)
    v = lambda f: f'{a}img/{f}?v={hashlib.sha256(open(os.path.join(ROOT, "static", "img", f), "rb").read()).hexdigest()[:10]}'
    out = []
    for anchor, k in cards:
        d, slug = P[k][lang], k[4:]
        ext = 'png' if slug in ('projets', 'evenements', 'digital') else 'jpg'
        n = d['coord'][0]
        out.append(f'<li id="{anchor}"><a class="circ" href="{href(lang, frm, k)}"><span class="circ-img">'
                   f'<img src="{v(f"circle-{slug}-200.{ext}")}" srcset="{v(f"circle-{slug}-400.{ext}")} 2x" width="200" height="200" alt="" loading="lazy" decoding="async"></span>'
                   f'<span class="circ-t">{d["title"]}</span>' + (f'<span class="circ-c">{n}</span>' if n else '') + '</a></li>')
    return f'<ul class="circles" style="--n:{len(cards)}">' + ''.join(out) + '</ul>'

def colloque_button(lang, frm, key, cls):
    """The conference's own button, green, right before Adhésion: in the bar (nav-col) and in the drawer (dr-col)."""
    if not COL.SHOW:
        return ''
    here = ' aria-current="page"' if key == 'colloque' else (' aria-current="true"' if PAGE_RUBRIC.get(key) == 'colloque' else '')
    return f'<a class="{cls}" href="{href(lang, frm, "colloque")}"{here}>{EXTRA_LABEL[lang]["colloque"]}</a>'

def header(lang, frm, key, cur=None, alt=None):
    t, a = T[lang], assets(frm)
    items = []
    for rid, short, title, over, groups, featured in RUBRICS:
        here = ' aria-current="true"' if rid == cur else ''
        panel = (dd_panel(lang, frm, rid, groups) if rid == 'domaines' else ap_panel(lang, frm, rid, key) if rid == 'apropos'
                 else mega(lang, frm, rid, title, over, groups, featured))
        items.append(f'<li class="nav-item{" nav-dd" if rid in ("domaines", "apropos") else ""}"><button class="nav-rub" type="button" data-rubric="{rid}" aria-expanded="false" aria-controls="mm-{rid}"{here}>{short[lang]}{CHEV_D}</button>'
                     f'{panel}</li>')
    if COL.SHOW:
        items.append(f'<li class="nav-join-item nav-col-item">{colloque_button(lang, frm, key, "nav-col")}</li>')
    join_here = ' aria-current="page"' if key == 'adhesion' else ''
    items.append(f'<li class="nav-join-item"><a class="nav-join" href="{href(lang, frm, "adhesion")}"{join_here}>{P["adhesion"][lang]["label"]}</a></li>')
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
 <div class="wrap bar">
  <button class="burger" type="button" aria-haspopup="dialog" aria-controls="drawer" aria-expanded="false">{BURGER}<span class="sr-only">{t["menu"]}</span></button>
  <a class="logo" href="{href(lang, frm, "home")}"><img src="{a}img/logo.png" alt="{t["logo_alt"]}" width="172" height="44"></a>
  <div class="util"><span class="langs">{langs(lang, frm, key, alt)}</span></div>
  <nav class="site-nav" aria-label="{t["nav_label"]}"><ul>{"".join(items)}</ul></nav>
  <button class="search-btn" type="button" aria-expanded="false" aria-controls="search-panel">{SEARCH_ICON}<span class="sr-only">{t["search"]}</span></button>
 </div>
 <div class="search-panel" id="search-panel" hidden>
  <div class="wrap"><form class="search-form" role="search" action="#" data-none="{t["search_none"]}" data-lang="{lang}">
   <label class="sr-only" for="q-{lang}">{t["search_label"]}</label>
   <input id="q-{lang}" type="search" name="q" placeholder="{t["search_label"]}" autocomplete="off">
   <button class="search-go" type="submit">{t["search"]}</button>
   <button class="search-close" type="button">{t["close"]}</button>
  </form><ul class="search-results" aria-live="polite"></ul></div>
 </div>
</header>
{drawer(lang, frm, key, cur, alt)}'''

def social(lang, kind='icons'):
    """The association's LinkedIn and Facebook pages: round icons in the footer, icon and name elsewhere, in black or white
    only. They open in a new tab."""
    head, each = FOLLOW[lang]
    lis = ''.join(f'<li><a href="{H.escape(u)}" target="_blank" rel="noopener me">{SHARE_ICONS[k]}'
                  + (f'<span class="so-n">{name}</span>' if kind != 'icons' else f'<span class="sr-only">{each.format(net=name)}</span>') + '</a></li>'
                  for k, name, u in SOCIAL)
    return f'<div class="follow follow-{kind}"><p class="follow-h">{head}</p><ul class="social">{lis}</ul></div>'

def footer(lang, frm):
    t, a, f = T[lang], assets(frm), T[lang]['footer']
    short = lambda k: t['nav'].get(k) or (EXTRA_LABEL[lang].get(k) if k != 'actualites' else None) or label_of(lang, k)
    cols = ''.join(f'<div><h2>{h}</h2><ul>' + ''.join(f'<li><a href="{href(lang, frm, k)}">{short(k)}</a></li>' for k in ks) + '</ul></div>' for h, ks in f['cols'])
    legal = ''.join(f'<li><a href="{href(lang, frm, k)}">{label_of(lang, k)}</a></li>' for k in f['legal'])
    return f'''<footer class="site-footer dark">
 <div class="wrap">
  <div class="top">
   <div><img src="{a}img/logo-white.png" alt="AMCIPP" width="157" height="40"><p class="name">{t["fullname"]}</p><p class="addr">{f["city"]}<br><a href="mailto:{CONTACT}">{CONTACT}</a></p>{social(lang)}</div>
   {cols}
  </div>
  <div class="bot"><span>© {YEAR} AMCIPP</span><ul>{legal}</ul></div>
 </div>
</footer>
</body>
</html>
'''

# ---------- the home page's opening: the logo's own drawing ----------
# The opening draws the fork of the AMCIPP mark as what an impact evaluation measures. Its lines are the centre lines
# of the mark's three bands, traced from the HD logo (sources/amcipp_logo_full.png; the mark is its 749 x 748 px square
# at x 4-752, y 40-787) and fitted with one cubic each, in a 1000 x 1000 box: the trunk until the programme starts,
# the branch that rises (with it) and the one that flattens (without it, dashed: never observed). The gap between them
# is the mark's orange wedge. At the end the lines thicken into the bands, the square turns navy and the wedge orange,
# and the real logo takes over (static/img/logo-hd.png). Band widths are the bands' perpendicular widths.
MARK_TRUNK = ((-50.0, 788.9), (89.9, 709.8), (230.3, 631.0), (370.0, 551.7))
MARK_UP = ((370.0, 551.7), (536.2, 336.9), (789.3, 199.0), (905.0, -60.0))
MARK_LOW = ((370.0, 551.7), (579.7, 569.4), (838.0, 480.9), (1060.0, 492.5))
MARK_W = {'trunk': 98, 'up': 89, 'low': 90}
MARK_IN_LOGO = (4, 40, 752, 787, 3145, 804)      # the mark's box inside the HD logo, and the logo's size
MEASURE_X = 860
CMP_R = 32       # half-width of the rounded bend of the comparison line at the programme date
CMP_DY = 160     # the comparison group runs this far below, parallel: the path without the programme is its trend carried up


def bez(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    u = 1 - t
    return (u**3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3,
            u**3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3)


def bez_len(p, n=600):
    pts = [bez(p, i / n) for i in range(n + 1)]
    return sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5 for a, b in zip(pts, pts[1:]))


def bez_t(p, x):
    """The parameter of a cubic at which its x is x (the curves used here run left to right)."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if bez(p, mid)[0] < x: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def bez_split(p, t):
    """A cubic cut in two at t (de Casteljau)."""
    lerp = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    p01, p12, p23 = lerp(p[0], p[1]), lerp(p[1], p[2]), lerp(p[2], p[3])
    p012, p123 = lerp(p01, p12), lerp(p12, p23)
    m = lerp(p012, p123)
    return (p[0], p01, p012, m), (m, p123, p23, p[3])


def bez_dir(p, t):
    """The unit tangent of a cubic at t."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    u = 1 - t
    dx = 3 * u * u * (x1 - x0) + 6 * u * t * (x2 - x1) + 3 * t * t * (x3 - x2)
    dy = 3 * u * u * (y1 - y0) + 6 * u * t * (y2 - y1) + 3 * t * t * (y3 - y2)
    n = (dx * dx + dy * dy) ** .5
    return dx / n, dy / n


def bez_x(p, x):
    """The point of a cubic whose x is x (the curves used here run left to right)."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if bez(p, mid)[0] < x: lo = mid
        else: hi = mid
    return bez(p, (lo + hi) / 2)


def intro_art(lang):
    """The opening's drawing: SVG in the mark's 1000 box, the labels beside it, and the logo that takes over."""
    f, a = T[lang]['hero']['fork'], ''
    d = lambda p: 'M{:.1f} {:.1f} C{:.1f} {:.1f} {:.1f} {:.1f} {:.1f} {:.1f}'.format(*[c for pt in p for c in pt])
    L = lambda p: int(bez_len(p)) + 2                       # rounded up: no round-cap dot at a hidden end
    F = MARK_TRUNK[3]
    wedge = (d(MARK_UP) + ' L1080 -60 L1080 {:.1f} L{:.1f} {:.1f} '.format(MARK_LOW[3][1], *MARK_LOW[3])
             + 'C{:.1f} {:.1f} {:.1f} {:.1f} {:.1f} {:.1f} Z'.format(*MARK_LOW[2], *MARK_LOW[1], *F))
    # hatching: hairlines at 45 degrees across the wedge, drawn from the fork outward
    hatch, k = [], 0
    for c in range(176, 1080, 26):
        x0, y0, x1, y1 = c, 640, c + 700, -60
        hatch.append(f'<line class="im-h" data-h="{k}" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" style="--len:992"/>')
        k += 1
    up_m, low_m = bez_x(MARK_UP, MEASURE_X), bez_x(MARK_LOW, MEASURE_X)
    # the comparison group: the treated line before the programme and the path without it, both moved down by CMP_DY
    # the comparison group: the treated line before the programme and the path without it, both moved down by
    # CMP_DY; its bend at the programme date is rounded over CMP_R either side (the gap moves by under 3 px there)
    sh = lambda p: tuple((x, y + CMP_DY) for x, y in p)
    c_tr, c_lo = sh(MARK_TRUNK), sh(MARK_LOW)
    ta, tb = bez_t(c_tr, F[0] - CMP_R), bez_t(c_lo, F[0] + CMP_R)
    s1, s3 = bez_split(c_tr, ta)[0], bez_split(c_lo, tb)[1]
    pa, pb, ua, ub = s1[3], s3[0], bez_dir(c_tr, ta), bez_dir(c_lo, tb)
    k = ((pb[0] - pa[0]) ** 2 + (pb[1] - pa[1]) ** 2) ** .5 / 3
    s2 = (pa, (pa[0] + k * ua[0], pa[1] + k * ua[1]), (pb[0] - k * ub[0], pb[1] - k * ub[1]), pb)
    seg = lambda p: ' C{:.1f} {:.1f} {:.1f} {:.1f} {:.1f} {:.1f}'.format(*[c for pt in p[1:] for c in pt])
    c_d = d(s1) + seg(s2) + seg(s3)
    c_end = bez_x(c_lo, 1000)                               # where it leaves the square
    cmp = (f'<path class="im-c" d="{c_d}" style="--len:{int(bez_len(s1) + bez_len(s2) + bez_len(s3)) + 2}" '
           f'data-pre="{bez_len(s1) + bez_len(s2) / 2:.1f}" data-dy="{CMP_DY}"/>')
    mid = (up_m[1] + low_m[1]) / 2
    X = MEASURE_X
    def ln(cls, x1, y1, x2, y2, extra=''):
        n = int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5) + 2
        return f'<line class="{cls}"{extra} x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" style="--len:{n}"/>'
    # the mark itself, drawn over the lines and uncovered from the fork outward by a growing circle (mask im-rv)
    bands = ''.join(f'<path class="im-band" d="{d(p)}" style="stroke-width:{MARK_W[k]}"/>' for k, p in (('trunk', MARK_TRUNK), ('up', MARK_UP), ('low', MARK_LOW)))
    svg = (f'<svg class="im" viewBox="0 0 1000 1000" aria-hidden="true" focusable="false"><defs>'
           f'<clipPath id="im-sq"><rect width="1000" height="1000"/></clipPath><clipPath id="im-wc"><path d="{wedge}"/></clipPath>'
           f'<mask id="im-cf" maskUnits="userSpaceOnUse" x="-100" y="-100" width="1300" height="1300">'
           f'<path class="im-cfm" d="{d(MARK_LOW)}" style="--len:{L(MARK_LOW)}"/></mask>'
           f'<mask id="im-rv" maskUnits="userSpaceOnUse" x="-100" y="-100" width="1300" height="1300">'
           f'<circle class="im-rvc" cx="{F[0]:.1f}" cy="{F[1]:.1f}" r="1"/></mask></defs>'
           f'<g clip-path="url(#im-sq)"><g class="im-hatch" clip-path="url(#im-wc)">{"".join(hatch)}</g>'
           + cmp + f'<path class="im-b im-trunk" d="{d(MARK_TRUNK)}" style="--len:{L(MARK_TRUNK)}"/>'
           f'<path class="im-b im-up" d="{d(MARK_UP)}" style="--len:{L(MARK_UP)}"/>'
           f'<path class="im-b im-low" d="{d(MARK_LOW)}" mask="url(#im-cf)"/><circle class="im-pen" r="9"/>'
           f'<g class="im-mark" mask="url(#im-rv)"><rect class="im-navy" width="1000" height="1000"/><path class="im-orange" d="{wedge}"/>{bands}</g></g>'
           + ln('im-k', F[0], F[1] - 46, F[0], F[1] + 46)
           + ln('im-m', X - 15, up_m[1], X + 15, up_m[1]) + ln('im-m', X, up_m[1], X, low_m[1]) + ln('im-m', X - 15, low_m[1], X + 15, low_m[1])
           + ln('im-r', X + 24, up_m[1], 1032, up_m[1], ' data-r="up"') + ln('im-r', X + 24, mid, 1032, mid, ' data-r="mid"')
           + ln('im-r', X + 24, low_m[1], 1032, low_m[1], ' data-r="low"') + ln('im-r', 1008, c_end[1], 1032, c_end[1], ' data-r="cmp"')
           + f'<g class="im-scan"><rect class="im-wake" x="-150" y="{F[1] - 130:.1f}" width="150" height="{190 + CMP_DY}"/></g>'
           + f'<g class="im-lift"><line class="im-lc" x1="0" y1="0" x2="0" y2="{CMP_DY}"/><circle class="im-ld" r="6.5"/>'
             f'<circle class="im-ld im-ld2" cy="{CMP_DY}" r="5.5"/></g>'
           + '</svg>')
    def lab(text, x, y, how, key):
        return (f'<span class="im-l" data-l="{H.escape(text, quote=True)}" data-k="{key}" aria-hidden="true" '
                f'style="left:{x / 10:.2f}%;top:{y / 10:.2f}%;transform:{how}"></span>')
    labels = (lab(f['prog'], F[0] + 16, F[1] + 52, 'none', 'prog') + lab(f['with'], 1046, up_m[1], 'translateY(-50%)', 'up')
              + lab(f['without'], 1046, low_m[1], 'translateY(-50%)', 'low') + lab(f['impact'], 1046, mid, 'translateY(-50%)', 'mid')
              + lab(f['cmp'], 1046, c_end[1], 'translateY(-50%)', 'cmp'))
    x0, y0, x1, y1, lw, lh = MARK_IN_LOGO
    s = x1 - x0 + 1
    logo = (f'<img class="ilogo" src="{{A}}img/logo-hd.png" alt="" width="1640" height="419" loading="lazy" decoding="async" '
            f'style="width:{lw / s * 100:.3f}%;left:{-x0 / s * 100:.3f}%;top:{-y0 / (y1 - y0 + 1) * 100:.3f}%" '
            f'data-mark="{y0 / lh * 100:.3f} {(lw - x1 - 1) / lw * 100:.3f} {(lh - y1 - 1) / lh * 100:.3f} {x0 / lw * 100:.3f}">')
    return svg + labels + logo


ICON_PREV = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true" focusable="false"><path d="M15 5 8 12l7 7"/></svg>'
ICON_NEXT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true" focusable="false"><path d="m9 5 7 7-7 7"/></svg>'
ICON_PAUSE = '<svg class="i-pause" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M8.5 5v14M15.5 5v14"/></svg>'
ICON_PLAY = '<svg class="i-play" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7.5 4.8v14.4L19 12z" fill="currentColor"/></svg>'


def une_items():
    """The news items of the À la une strip, in its order, each with a photograph."""
    by = {n['slug']: n for n in NEWS}
    return [by[x] for x in UNE if x in by and by[x].get('img')]


def une(lang, frm):
    """À la une: the home page opens on full-width photographs of the association, each carrying its news item; the
    next one comes in on its own every seven seconds, like a phone's wallpaper changing, and the arrows show when the
    pointer is on the photograph (site.js). Without scripts the first item stands alone, with no buttons."""
    t, u, a = T[lang], T[lang]['une'], assets(frm)
    items = une_items()
    if not items:
        return ''
    k, slides, dots = len(items), [], []
    for i, n in enumerate(items):
        cat, title, text = n[lang]
        load = ' fetchpriority="high"' if i == 0 else ' decoding="async"'
        on = ' is-on' if i == 0 else ''
        cur = ' aria-current="true"' if i == 0 else ''
        if n['img'] == 'journal':
            # the journal's cover standing on a dark stage; the stage takes the photographs' slow zoom (site.js)
            pic = (f'<div class="une-img une-stage"><figure class="une-cover"><img src="{a}img/{COVER[0]}" alt="{u["alt"]["journal"]}" '
                   f'width="{COVER[1]}" height="{COVER[2]}"{load}></figure></div>')
        elif n['img'] == 'colloque':
            # the conference's photomontage, the wide picture on screens and the tall one on phones, as on its own banner
            P = COL.HERO; wide, tall = P.get('une', P['wide']), P['tall']    # the full-width montage when there is one
            ss = lambda k: ', '.join(f'{a}img/{f} {w}w' for f, w in (wide if k == 'wide' else P[k])['srcset'])
            pic = (f'<picture><source media="(max-width:719px)" srcset="{ss("tall")}" sizes="100vw" width="{tall["w"]}" height="{tall["h"]}">'
                   f'<img class="une-img une-colloque" src="{a}img/{wide["srcset"][0][0]}" srcset="{ss("wide")}" sizes="100vw" alt="{u["alt"]["colloque"]}" '
                   f'width="{wide["w"]}" height="{wide["h"]}"{load}></picture>')
        else:
            w, ht = Image.open(os.path.join(ROOT, 'static/img', n['img'] + '.jpg')).size
            pic = f'<img class="une-img une-{n["img"]}" src="{a}img/{n["img"]}.jpg" alt="{u["alt"][n["img"]]}" width="{w}" height="{ht}"{load}>'
        kind = ' une-j' if n['img'] == 'journal' else ''
        slides.append(f'<div class="une-slide{on}{kind}" role="group" aria-roledescription="slide" aria-label="{i + 1} {u["of"]} {k}">{pic}'
                      f'<div class="une-txt"><div class="wrap"><p class="une-meta"><span>{cat}</span><time datetime="{n["date"]}">{fmt_date(lang, n["date"])}</time></p>'
                      f'<p class="une-t"><a href="{news_link(lang, frm, n["slug"])}">{title}</a></p><p class="une-d">{text}</p></div></div></div>')
        dots.append(f'<li><button class="une-dot" type="button" aria-label="{u["go"]} {i + 1}"{cur}><span class="une-fill"><span class="une-fill-in"></span></span></button></li>')
    return f'''<section class="une" aria-roledescription="carousel" aria-label="{u["label"]}">
 <div class="une-view" aria-live="off">{"".join(slides)}</div>
 <button class="une-arrow une-prev" type="button" aria-label="{u["prev"]}" hidden>{ICON_PREV}</button>
 <button class="une-arrow une-next" type="button" aria-label="{u["next"]}" hidden>{ICON_NEXT}</button>
 <div class="une-bar"><div class="wrap"><button class="une-rot" type="button" aria-label="{u["stop"]}" data-stop="{u["stop"]}" data-play="{u["play"]}" hidden>{ICON_PAUSE}{ICON_PLAY}</button><ol class="une-dots" hidden>{"".join(dots)}</ol><a class="une-all" href="{href(lang, frm, "actualites")}">{t["news_all"]}</a></div></div>
</section>
'''


def claim(lang, frm):
    """The association's question, under the strip: the page's title, a sentence, and the way to the mission."""
    h = T[lang]['hero']
    return f'''<section class="claim" aria-labelledby="hero-h">
 <div class="wrap"><h1 id="hero-h">{h["title"]}</h1><div class="claim-side"><p class="dek">{h["dek"]}</p><p><a class="btn" href="{href(lang, frm, "apropos")}">{h["about"]}</a></p></div></div>
</section>
'''


# The home page's opening (site.js plays it) is shown when a visitor arrives from outside the site, or through the
# language page at the root: never on a reload, a back or forward step, or a visit from another page of the site, and
# never with reduced motion or without scripts. The rule reads only the navigation itself (its type and referrer), so
# the site stores nothing in the browser: no cookie, no session or local storage. The stylesheet hides the layer after
# seven seconds if site.js never comes.
INTRO_HEAD = ("<script>try{var h=document.documentElement,n=performance.getEntriesByType?performance.getEntriesByType('navigation')[0]:null,"
              "r=document.referrer,o=location.origin+'/',p=r.indexOf(o)===0?r.slice(o.length-1).split(/[?#]/)[0]:'';"
              "if((!n||n.type==='navigate')&&(r.indexOf(o)!==0||p==='/'||p==='/index.html')"
              "&&matchMedia('(prefers-reduced-motion: no-preference)').matches&&h.animate)h.classList.add('intro')}catch(e){}</script>\n")


def intro_layer(lang, frm):
    it = T[lang]['intro']
    lines = ''.join(f'<p class="iq-l">{x}</p>' for x in it['lines'])
    words = ''.join(f'<li>{w}</li>' for w in it['words'])
    art = intro_art(lang).replace('{A}', assets(frm))
    return (f'<div class="intro-layer" role="region" aria-label="{it["label"]}"><button class="intro-skip" type="button">{it["skip"]}</button>'
            f'<div class="ibg"></div><div class="ist"><div class="iq">{lines}</div><div class="ifig"><div class="icam">{art}</div></div>'
            f'<div class="ivals"><p class="ivals-h">{it["values"]}</p><ul>{words}</ul></div></div></div>\n')


def featured(lang, frm):
    t, a = T[lang], assets(frm)
    out = []
    for c in t['featured']:
        if c.get('quote'):
            fig = f'<figure class="quote"><blockquote>{c["quote"]}</blockquote><figcaption>{c["cite"]}</figcaption></figure>'
        elif c.get('list'):
            fig = '<figure class="typeset"><ul>' + ''.join(f'<li>{x}</li>' for x in c['list']) + '</ul></figure>'
        else:
            fig = f'<figure><img src="{a}img/{c["img"]}.jpg" alt="" width="600" height="600" loading="lazy" decoding="async"></figure>'
        lab = f'<p class="eyebrow">{c["eyebrow"]}</p>' if c.get('eyebrow') else ''
        out.append(f'<article class="card">{fig}{lab}<h3 class="ttl"><a href="{href(lang, frm, c["href"])}">{c["title"]}</a></h3><p class="d">{c["dek"]}</p></article>')
    return f'''<section class="section flush" aria-labelledby="feat-h">
 <div class="wrap">
  <div class="sec-head"><h2 id="feat-h">{t["featured_h"]}</h2></div>
  <div class="cards{" two" if len(out) == 2 else ""}">{"".join(out)}</div>
 </div>
</section>
'''

def assoc(lang, frm):
    t = T[lang]
    out = ''.join(f'<article class="it"><p class="eyebrow">{c["eyebrow"]}</p><h3 class="ttl"><a href="{href(lang, frm, c["href"])}">{c["title"]}</a></h3><p class="d">{c["dek"]}</p></article>' for c in t['assoc'])
    return f'''<section class="section flush" aria-labelledby="assoc-h">
 <div class="wrap">
  <div class="sec-head"><h2 id="assoc-h">{t["assoc_h"]}</h2></div>
  <div class="items{" two" if len(t["assoc"]) == 2 else ""}">{out}</div>
 </div>
</section>
'''

def veille_band(lang, frm):
    t = T[lang]
    items = band_items()
    if not items:
        return ''
    return f'''<section class="section flush" aria-labelledby="veille-h">
 <div class="wrap">
  <div class="sec-head"><h2 id="veille-h">{t["veille_h"]}</h2><a class="link" href="{href(lang, frm, "veille")}">{t["veille_all"]}</a></div>
  <div class="news">
   <div class="side"><p>{P["veille"][lang]["dek"]}</p><p class="updated">{t["veille_updated"]} {fmt_date(lang, VEILLE["updated"])}</p></div>
   <div>{ref_list(lang, items)}</div>
  </div>
 </div>
</section>
'''

def news(lang, frm):
    t = T[lang]
    shown = {n['slug'] for n in une_items()}  # already in the À la une strip
    items = sorted((n for n in NEWS if n['slug'] not in shown), key=lambda n: n['date'], reverse=True)
    if not items:
        return ''
    first, rest = items[0], items[1:3]
    cat, title, text = first[lang]
    lead = (f'<article class="lead"><p class="meta eyebrow"><span>{cat}</span><time datetime="{first["date"]}">{fmt_date(lang, first["date"])}</time></p>'
            f'<h3><a href="{news_link(lang, frm, first["slug"])}">{title}</a></h3><p class="d">{text}</p></article>')
    tease = ''.join(f'<li><p class="meta eyebrow"><span>{n[lang][0]}</span><time datetime="{n["date"]}">{fmt_date(lang, n["date"])}</time></p>'
                    f'<h3><a href="{news_link(lang, frm, n["slug"])}">{n[lang][1]}</a></h3><p class="d">{n[lang][2]}</p></li>' for n in rest)
    tease = f'<ul class="tease">{tease}</ul>' if tease else ''
    return f'''<section class="section" aria-labelledby="news-h">
 <div class="wrap">
  <div class="sec-head"><h2 id="news-h">{t["news_h"]}</h2><a class="link" href="{href(lang, frm, "actualites")}">{t["news_all"]}</a></div>
  <div class="news-body">{lead}{tease}</div>
 </div>
</section>
'''

def home_news(lang, frm):
    """The home page's news: the latest posts of the News page, each with its photograph, and the way to all of them."""
    t, posts = T[lang], live_posts()[:3]
    if not posts:
        return ''
    cards = ''.join(post_card(lang, frm, q, 'h3') for q in posts)
    return f'''<section class="section home-news" aria-labelledby="news-h">
 <div class="wrap">
  <div class="sec-head"><h2 id="news-h">{t["news_h"]}</h2><a class="link" href="{href(lang, frm, "actualites")}">{t["news_all"]}</a></div>
  <ul class="cards blog-cards{" two" if len(posts) == 2 else ""}">{cards}</ul>
 </div>
</section>
'''

def letter(lang, frm):
    t = T[lang]
    return f'''<section class="letter-row" id="lettre" aria-labelledby="letter-h">
  <div><h2 id="letter-h" class="h2">{t["letter_h"]}</h2><p class="letter-intro">{t["letter_intro"]}</p></div>
  <form class="letter" name="lettre" method="post" action="/" data-netlify="true" netlify-honeypot="bot-field" novalidate
   data-ok="{t["letter_ok"]}" data-err-email="{t["letter_err_email"]}" data-err-consent="{t["letter_err_consent"]}"
   data-fallback="{t["letter_fallback"]}" data-mailto="{CONTACT}" data-subject="{t["letter_subject"]}">
   <input type="hidden" name="form-name" value="lettre"><input type="hidden" name="langue" value="{lang}">
   <p class="hp"><label>bot-field <input type="text" name="bot-field" tabindex="-1" autocomplete="off"></label></p>
   <div><label class="f" for="email-{lang}">{t["letter_email"]}</label><input id="email-{lang}" type="email" name="email" autocomplete="email" required></div>
   <button class="btn" type="submit">{t["letter_btn"]}</button>
   <div class="consent"><input id="consent-{lang}" type="checkbox" name="consent" value="1" required><label for="consent-{lang}">{t["letter_consent"]} <a href="{href(lang, frm, "confidentialite")}">{t["letter_privacy"]}</a></label></div>
   <p class="msg" role="status"></p>
  </form>
</section>
'''

def letter_band(lang, frm):
    return f'<div class="section mist">\n <div class="wrap">{letter(lang, frm)}</div>\n</div>\n'

def event_list(lang):
    out = []
    for e in EVENTS:
        cat, title, text = e[lang]
        out.append(f'<article class="item"><p class="meta eyebrow"><span>{cat}</span><span>{e["when"][lang]}</span></p><h3>{title}</h3><p>{text}</p></article>')
    return '<div class="list">' + ''.join(out) + '</div>'



# ---------- blog (Actualités) ----------
BLOG_DIR = os.path.join(ROOT, 'static', 'img', 'blog')
COLON = {'fr': ' : ', 'ar': ': ', 'en': ': '}

def live_posts():
    """Posts whose photograph is in static/img/blog, newest first: a post never appears without its image."""
    return sorted((q for q in POSTS if os.path.exists(os.path.join(BLOG_DIR, q['img'] + '.jpg'))), key=lambda q: q['date'], reverse=True)

def post_path(lang, q):
    return f'{lang}/{SLUG[lang]["actualites"]}/{q["slug"].get(lang, q["slug"]["fr"])}/index.html'

def news_link(lang, frm, slug):
    """A news item of the home page opens the page it names ('href'), else its post when there is one."""
    n = next((n for n in NEWS if n['slug'] == slug), None)
    if n and n.get('href'):
        return href(lang, frm, n['href'])
    q = next((q for q in live_posts() if q['id'] == slug), None)
    return rel(frm, post_path(lang, q)) if q else href(lang, frm, 'actualites#' + slug)

def img_size(name):
    with Image.open(os.path.join(BLOG_DIR, name)) as im:
        return im.size

def blog_text(lang, frm, text):
    """{fullname} and [[target|text]] links (a page of the site or an https address)."""
    text = text.replace('{fullname}', T[lang]['fullname'])
    def link(m):
        target, words = m.group(1), m.group(2)
        url = qurl(target) if target.startswith('https://') else href(lang, frm, target)
        return f'<a href="{url}">{words}</a>'
    return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', link, text)

def plain(html):
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', html))).strip()

def post_card(lang, frm, q, heading='h2'):
    d, a = q[lang], assets(frm)
    w, h = img_size(q['img'] + '.jpg')
    return (f'<li class="card post-card" data-topic="{q["topic"]}" data-year="{q["date"][:4]}">'
            f'<figure><img src="{a}img/blog/{q["img"]}.jpg" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
            f'<p class="meta eyebrow"><span>{TOPICS[q["topic"]][lang]}</span><time datetime="{q["date"]}">{fmt_date(lang, q["date"])}</time></p>'
            f'<{heading} class="ttl"><a href="{rel(frm, post_path(lang, q))}">{d["title"]}</a></{heading}>'
            f'<p class="d">{d["dek"]}</p></li>')

def blog_listing(lang, frm):
    """Every post as a card, its photograph above it; topic and year filters that work in the page (shown by the script)."""
    ui, posts = BLOG_UI[lang], live_posts()
    years = sorted({q['date'][:4] for q in posts}, reverse=True)
    topics = [k for k in TOPICS if any(q['topic'] == k for q in posts)]
    opt_t = f'<option value="">{ui["all_topics"]}</option>' + ''.join(f'<option value="{k}">{TOPICS[k][lang]}</option>' for k in topics)
    opt_y = f'<option value="">{ui["all_years"]}</option>' + ''.join(f'<option value="{y}">{y}</option>' for y in years)
    forms = H.escape(json.dumps(ui['count'], ensure_ascii=False))
    bar = (f'<form class="blog-bar" aria-label="{ui["filters"]}" hidden>'
           f'<div class="bf"><label for="bf-topic">{ui["topic"]}</label><span class="sel"><select id="bf-topic" name="topic">{opt_t}</select>{CHEV_D}</span></div>'
           f'<div class="bf"><label for="bf-year">{ui["year"]}</label><span class="sel"><select id="bf-year" name="year">{opt_y}</select>{CHEV_D}</span></div>'
           f'<p class="bf-count" role="status" data-forms="{forms}"></p></form>')
    cards = ''.join(post_card(lang, frm, q) for q in posts)
    none = f'<div class="blog-none" hidden><p>{ui["none"]}</p><button class="btn" type="button">{ui["reset"]}</button></div>'
    return f'<div class="blog">{bar}<ul class="cards blog-cards">{cards}</ul>{none}{social(lang, "band")}</div>'

SHARE_ICONS = {
 'linkedin': '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M4.2 9.2h3.3V20H4.2zM5.85 3.9a1.9 1.9 0 1 1 0 3.8 1.9 1.9 0 0 1 0-3.8M9.6 9.2h3.15v1.48h.05c.44-.83 1.51-1.71 3.11-1.71 3.33 0 3.94 2.19 3.94 5.04V20h-3.28v-5.24c0-1.25-.02-2.86-1.74-2.86-1.75 0-2.01 1.36-2.01 2.77V20H9.6z"/></svg>',
 'facebook': '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M13.6 21v-7.9h2.66l.4-3.08H13.6V8.05c0-.89.25-1.5 1.53-1.5h1.63V3.8a21.7 21.7 0 0 0-2.38-.12c-2.36 0-3.97 1.44-3.97 4.08v2.27H7.75v3.08h2.66V21z"/></svg>',
 'x': '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.75 3h3.07l-6.7 7.66L22 21h-6.17l-4.83-6.32L5.47 21H2.4l7.17-8.2L2 3h6.33l4.37 5.77zm-1.08 16.18h1.7L7.4 4.73H5.58z"/></svg>',
 'whatsapp': '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="1.6" d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z"/><path fill="currentColor" d="M9.1 7.6c.2-.4.4-.4.6-.4h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.6.8c-.1.2-.2.3 0 .6.5.9 1.2 1.7 2.1 2.3.3.2.5.2.7 0l.7-.8c.2-.2.4-.2.6-.1l1.8.9c.3.1.4.2.4.4 0 .5-.1 1.3-.9 1.8-.7.5-1.8.6-3.3-.1-1.9-.8-3.4-2.4-4.3-4.1-.8-1.5-.6-2.8-.3-3.4z"/></svg>',
 'mail': '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="1.6" d="M3.5 6h17v12h-17zM3.8 6.3 12 13l8.2-6.7"/></svg>',
 'link': '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="1.6" d="M10 14a4 4 0 0 0 5.66 0l3.17-3.17a4 4 0 1 0-5.66-5.66L11.6 6.7M14 10a4 4 0 0 0-5.66 0l-3.17 3.17a4 4 0 1 0 5.66 5.66l1.57-1.57"/></svg>',
}
BACK = '<svg class="back-i" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>'

def share_row(lang, url, title):
    """Plain links to each network's own sharing page (nothing from them loads on the site), e-mail, and a copy button."""
    ui = BLOG_UI[lang]
    u, t = urllib.parse.quote(url, safe=''), urllib.parse.quote(title, safe='')
    items = ''.join(f'<li><a class="sh" href="{H.escape(tpl.format(u=u, t=t))}" target="_blank" rel="noopener noreferrer">{SHARE_ICONS[k]}'
                    f'<span class="sr-only">{ui["share_on"].format(net=name)}</span></a></li>' for k, name, tpl in NETWORKS)
    items += f'<li><a class="sh" href="{H.escape(f"mailto:?subject={t}&body={u}")}">{SHARE_ICONS["mail"]}<span class="sr-only">{ui["mail"]}</span></a></li>'
    items += (f'<li><button class="sh sh-copy" type="button" data-url="{H.escape(url)}" data-done="{ui["copied"]}" hidden>{SHARE_ICONS["link"]}'
              f'<span class="sr-only">{ui["copy"]}</span></button></li>')
    return f'<div class="share"><p class="share-h">{ui["share"]}</p><ul>{items}</ul><p class="sh-msg" role="status"></p></div>'

def photo_credit(lang, key):
    ui, im = BLOG_UI[lang], BLOG_IMAGES[key]
    if im.get('own'):
        return ui['own']
    return (f'<a href="{qurl(commons_page(im["file"]))}" rel="noopener">{im["author"]}</a>, {ui["via"]}, '
            f'{ui["licence"]} <a href="{im["licence_url"]}" rel="license noopener">{im["licence"]}</a>')

def post_sources(lang, q):
    ui = BLOG_UI[lang]
    lis = ''.join(f'<li><p class="meta cite-line"><cite dir="auto">{H.escape(outlet[lang])}</cite><time datetime="{d}">{fmt_date(lang, d)}</time></p>'
                  f'<p class="src-t" lang="{tl}" dir="{"rtl" if tl == "ar" else "ltr"}"><a href="{qurl(u)}" rel="noopener">{H.escape(title)}</a></p></li>'
                  for outlet, title, tl, d, u in q['sources'])
    im = BLOG_IMAGES[q['img']]
    credit = f'{ui["photo"]}{COLON[lang]}{photo_credit(lang, q["img"])}' + ('' if im.get('own') else f', {ui["cropped"]}') + '.'
    src = f'<h2 class="post-sh">{ui["sources"]}</h2><ul class="post-src">{lis}</ul>' if lis else ''
    return f'<footer class="post-foot">{src}<p class="post-credit">{credit}</p></footer>'

def related(q):
    others = [r for r in live_posts() if r['id'] != q['id']]
    return ([r for r in others if r['topic'] == q['topic']] + [r for r in others if r['topic'] != q['topic']])[:3]

def post_page(lang, q):
    frm, ui, d, im = post_path(lang, q), BLOG_UI[lang], q[lang], BLOG_IMAGES[q['img']]
    a = assets(frm)
    url = SITE_URL + '/' + frm[:-len('index.html')]
    w, h = img_size(q['img'] + '-l.jpg')
    ow, oh = img_size(q['img'] + '-og.jpg')
    og = {'type': 'article', 'image': f'{SITE_URL}/assets/img/blog/{q["img"]}-og.jpg', 'w': ow, 'h': oh,
          'alt': im['alt'][lang], 'published': q['date']}
    body = ''.join(f'<p>{blog_text(lang, frm, x)}</p>' for x in d['body'])
    top = (f'<div class="post-head"><div class="wrap post-col"><a class="post-back" href="{href(lang, frm, "actualites")}">{BACK}{ui["back"]}</a>'
           f'<p class="meta eyebrow"><span>{TOPICS[q["topic"]][lang]}</span><time datetime="{q["date"]}">{fmt_date(lang, q["date"])}</time></p>'
           f'<h1>{d["title"]}</h1><p class="dek">{d["dek"]}</p>{share_row(lang, url, d["title"])}</div></div>')
    fig = (f'<figure class="post-fig"><img src="{a}img/blog/{q["img"]}-l.jpg" alt="{im["alt"][lang]}" width="{w}" height="{h}"'
           f' decoding="async" fetchpriority="high"></figure>')
    cards = ''.join(post_card(lang, frm, r, 'h3') for r in related(q))
    more = (f'<section class="section post-more" aria-labelledby="more-h"><div class="wrap"><div class="sec-head"><h2 id="more-h">{ui["related"]}</h2>'
            f'<a class="link" href="{href(lang, frm, "actualites")}">{ui["back"]}</a></div><ul class="cards blog-cards">{cards}</ul></div></section>') if cards else ''
    doc = (head(lang, f'{d["title"]}{COMMA[lang]}AMCIPP', d['dek'], frm, og=og)
           + header(lang, frm, 'actualites', 'actualites', {l: post_path(l, q) for l in LANGS})
           + f'<main id="main">\n<article class="post">{top}<div class="wrap post-col post-main">{fig}<div class="post-text">{body}</div>{post_sources(lang, q)}</div></article>\n{more}</main>\n'
           + footer(lang, frm))
    SEARCH_DOCS[lang].append({'u': frm, 't': d['title'], 's': TOPICS[q['topic']][lang], 'x': plain(d['dek'] + ' ' + body)})
    return doc

def add_photo_credits():
    """The legal notice lists every photograph from Wikimedia Commons with its author and licence."""
    keys = [k for k in dict.fromkeys(q['img'] for q in live_posts()) if not BLOG_IMAGES[k].get('own')]
    for lang in LANGS:
        ui = BLOG_UI[lang]
        items = [(f'photo-{k}', BLOG_IMAGES[k]['alt'][lang], f'{photo_credit(lang, k)}, {BLOG_IMAGES[k]["year"]}.') for k in keys]
        secs = P['mentions'][lang]['sections']
        secs[:] = [x for x in secs if x['id'] != 'credits'] + ([{'id': 'credits', 'h2': ui['credits_h'], 'paras': [ui['credits_lead']], 'items': items}] if items else [])

# ---------- for search engines ----------
def write_seo():
    """sitemap.xml with each page's other languages (hreflang, French as default), robots.txt pointing to it, and the
    IndexNow key file. Left out: the root language page and the forwarding pages, which carry noindex."""
    groups = [{l: page_path(l, k) for l in LANGS} for k in SLUG['fr'] if k not in MOVED]
    groups += [{l: post_path(l, q) for l in LANGS} for q in live_posts()]
    url = lambda path: SITE_URL + '/' + path[:-len('index.html')]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for g in groups:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(g[l])}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(g["fr"])}"/>'
        out += [f'<url><loc>{url(g[l])}</loc>{alts}</url>' for l in LANGS]
    for slug in published_articles():
        out.append(f'<url><loc>{url(article_path(slug))}</loc></url>')
    out.append('</urlset>')
    with open(os.path.join(DIST, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    with open(os.path.join(DIST, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
    with open(os.path.join(DIST, f'{INDEXNOW_KEY}.txt'), 'w', encoding='utf-8') as f:
        f.write(INDEXNOW_KEY)
    return len(groups) * len(LANGS) + len(published_articles())

# ---------- pages ----------
def home(lang):
    frm, t = page_path(lang, 'home'), T[lang]
    doc = (head(lang, t['home_title'], t['home_desc'], frm, INTRO_HEAD) + intro_layer(lang, frm) + header(lang, frm, 'home')
           + '<main id="main">\n' + une(lang, frm) + claim(lang, frm) + home_news(lang, frm)   # the strip, who we are, the news: nothing more
           + (letter_band(lang, frm) if NEWSLETTER else '') + '</main>\n'
           + footer(lang, frm))
    SEARCH_DOCS[lang].append({'u': frm, 't': t['home_title'], 's': '', 'x': strip(doc)})
    return doc

# Coming-up block for a section whose content does not exist yet: a sentence beside a small drawing that writes itself
# once, line by line, when it scrolls into view (site.js). Three drawings, all made of strokes and a pen point, never
# pictures: a page of text (papers, submissions), a ruled list (training materials), a timeline of milestones
# (projects, the conference). Coordinates are for left-to-right pages; Arabic pages mirror them.
SOON_W, SOON_H = 280, 140
SOON_ART = {
 'text': [(0, 14, 168, 14, 'h'), (0, 30, 92, 30, 'm'), (0, 54, 280, 54, 't'), (0, 72, 262, 72, 't'), (0, 90, 274, 90, 't'),
          (0, 108, 252, 108, 't'), (0, 126, 138, 126, 't')],
 'list': [(0, 16, 44, 16, 'h'), (60, 16, 260, 16, 't'), (0, 34, 280, 34, 'r'),
          (0, 52, 44, 52, 'h'), (60, 52, 236, 52, 't'), (0, 70, 280, 70, 'r'),
          (0, 88, 44, 88, 'h'), (60, 88, 270, 88, 't'), (0, 106, 280, 106, 'r'),
          (0, 124, 44, 124, 'h'), (60, 124, 180, 124, 't')],
 'milestones': [(0, 70, 280, 70, 't'),
                (6, 70, 6, 56, 'k'), (6, 32, 46, 32, 'h'), (6, 46, 62, 46, 't'),
                (76, 70, 76, 84, 'k'), (76, 94, 116, 94, 'h'), (76, 108, 132, 108, 't'),
                (146, 70, 146, 56, 'k'), (146, 32, 186, 32, 'h'), (146, 46, 202, 46, 't'),
                (216, 70, 216, 84, 'k'), (216, 94, 256, 94, 'h'), (216, 108, 246, 108, 't')],
}

def soon(lang, d):
    segs, rtl = SOON_ART[d['kind']], DIR[lang] == 'rtl'
    X = (lambda x: SOON_W - x) if rtl else (lambda x: x)
    lines = ''.join(f'<line class="s-{k}" data-seg data-k="{k}" x1="{X(x1)}" y1="{y1}" x2="{X(x2)}" y2="{y2}" '
                    f'style="--len:{round(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5, 1)}"/>' for x1, y1, x2, y2, k in segs)
    ex, ey = X(segs[-1][2]), segs[-1][3]
    art = (f'<svg class="soon-art" viewBox="0 0 {SOON_W} {SOON_H}" width="{SOON_W}" height="{SOON_H}" aria-hidden="true" focusable="false">'
           f'{lines}<circle class="s-pen" r="3.2" transform="translate({ex} {ey})"/></svg>')
    more = f'<p class="soon-more">{d["more"]}</p>' if d.get('more') else ''
    return f'<div class="soon">{art}<div class="soon-tx"><p class="soon-lead">{d["lead"]}</p>{more}</div></div>'

def org_chart(lang, frm):
    """Gouvernance's chart of bodies: members make up the assembly, which elects the board; the board appoints the
    council, which advises it, and sets up the committees, which report to it. Each box leads to its part of the page."""
    o = ORG[lang]
    dn = '<svg class="oa" width="12" height="44" viewBox="0 0 12 44" aria-hidden="true" focusable="false"><path d="M6 1v41M1.5 36.5 6 42l4.5-5.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
    up = '<svg class="oa" width="12" height="44" viewBox="0 0 12 44" aria-hidden="true" focusable="false"><path d="M6 43V2M1.5 7.5 6 2l4.5 5.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
    rt = '<svg class="oh" width="72" height="12" viewBox="0 0 72 12" aria-hidden="true" focusable="false"><path d="M1 6h69M64.5 1.5 70 6l-5.5 4.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
    lf = '<svg class="oh" width="72" height="12" viewBox="0 0 72 12" aria-hidden="true" focusable="false"><path d="M71 6H2M7.5 1.5 2 6l5.5 4.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
    node = lambda k, to, cls='': (f'<a class="org-n org-{k}{cls}" href="{to}"><span class="org-t">{o[k][0]}</span><span class="org-d">{o[k][1]}</span></a>')
    one = lambda r, w: f'<div class="org-v" style="grid-row:{r}"><span></span>{dn}<span class="org-l">{w}</span></div>'
    two = lambda r, w1, w2: f'<div class="org-v org-v2" style="grid-row:{r}"><span class="org-l org-l1">{w1}</span>{dn}{up}<span class="org-l">{w2}</span></div>'
    return (f'<figure class="org" aria-label="{o["caption"]}"><div class="org-g">'
            + node('members', href(lang, frm, 'adhesion')) + one(2, o['make']) + node('ag', '#assemblee', ' org-top')
            + two(4, o['elects'], o['reports']) + node('bureau', '#bureau') + two(6, o['creates'], o['semester']) + node('com', href(lang, frm, 'commissions'))
            + f'<div class="org-x"><span class="org-l">{o["appoints"]}</span>{rt}{lf}<span class="org-l">{o["advises"]}</span></div>'
            + f'<p class="org-xm">{o["side"]}</p>'   # on a phone the council stacks under the chain, with this line in place of the arrows
            + node('conseil', '#conseil', ' org-aux') + '</div></figure>')

def values_grid(items):
    """The four values as a two-by-two grid. On page load a rule draws itself over each value in turn, a pen point
    leading it, then the title and the sentence come in (CSS only, under three seconds, nothing at all with reduced
    motion); the delays are staggered here."""
    cells = ''.join(f'<li class="val" id="{i}" style="--d:{0.25 + 0.55 * n:.2f}s"><span class="val-rule" aria-hidden="true"></span>'
                    f'<span class="val-pen" aria-hidden="true"></span><h3>{t}</h3><p>{x}</p></li>' for n, (i, t, x) in enumerate(items))
    return f'<ul class="vals">{cells}</ul>'

def render_sections(lang, frm, key, secs):
    t = T[lang]
    out = []
    mail = f'<a href="mailto:{CONTACT}">{CONTACT}</a>'
    cmail = f'<a href="mailto:{COL.MAIL or CONTACT}">{COL.MAIL or CONTACT}</a>'
    for s in secs:
        if s.get('hold'):   # text written but not yet approved by the person it speaks for
            continue
        if s.get('events') and not EVENTS:
            continue
        if s.get('countdown') and BUILD_DAY.isoformat() > COL.DAY:   # the clock leaves the page once the conference is over
            continue
        body = ''
        paras = t['mission_text'] if s.get('paras') == 'MISSION_TEXT' else s.get('paras', [])
        body += ''.join(f'<p>{(blog_text(lang, frm, x) if "[[" in x else x).replace("{email}", mail).replace("{cmail}", cmail)}</p>' for x in paras)  # [[page|words]] links, as in the FAQ
        if s.get('platform') and COL.PLATFORM:
            body += ('<ol class="steps">' + ''.join(f'<li>{x}</li>' for x in COL.STEPS[lang]) + '</ol>'
                     f'<p class="cta"><a class="btn" href="{COL.PLATFORM}" rel="noopener">{COL.UI[lang]["open"]}</a></p>')
            s = {k: v for k, v in s.items() if k != 'soon'}
        if s.get('issue_list'):
            body += ''.join(issue_block(lang, frm, x) for x in s['issue_list'])
        elif s.get('current') and ISSUES:
            body += issue_block(lang, frm, ISSUES[0])
        elif (s.get('current') or s.get('issues')) and FORTHCOMING:
            body += forthcoming_block(lang, frm) + (f'<p class="fc-more">{s["soon"]["more"]}</p>' if s.get('soon', {}).get('more') else '')
        elif s.get('soon'):
            body += soon(lang, s['soon'])
        if s.get('cal'):
            body += colloque_calendar(lang)
        if s.get('timeline'):   # dated entries, as a ruled list: the date, then what happened
            cap = lambda t: t[:1].upper() + t[1:]   # a month standing alone opens its cell: Décembre 2026
            body += '<ol class="cal tl">' + ''.join(f'<li><time class="cal-d" datetime="{d}">{cap(fmt_date(lang, d))}</time><span class="cal-t">{x}</span></li>' for d, x in s['timeline']) + '</ol>'
        if s.get('axecards'):
            body += '<ul class="axc">' + ''.join(f'<li><a href="{href(lang, frm, "colloque-axes")}"><span class="axc-k">{COL.AXE[lang].format(n=n)}</span>'
                                                 f'<span class="axc-t">{x}</span></a></li>' for n, x in enumerate(COL.AXES[lang], 1)) + '</ul>'
        if s.get('axes'):
            body += '<ol class="axes">' + ''.join(f'<li><span class="ax-n">{COL.AXE[lang].format(n=n)}</span><span class="ax-t">{x}</span></li>'
                                                  for n, x in enumerate(COL.AXES[lang], 1)) + '</ol>'
        if s.get('countdown'):
            body += colloque_countdown(lang)
        if s.get('docs'):
            body += colloque_docs(lang, frm)
        if s.get('tpl'):
            body += colloque_templates(lang, frm)
        if s.get('hub'):   # the conference home's way to every page
            body += '<ul class="hub">' + ''.join(
                f'<li><a href="{href(lang, frm, k)}"><span class="hub-t">{tt}</span><span class="hub-d">{dd}</span>'
                + (f'<span class="hub-s">{COL.UI[lang]["tba"]}</span>' if k in COL.TBA else '') + '</a></li>' for k, tt, dd in COL.HUB[lang]) + '</ul>'
        if s.get('faq'):   # each question opens on its answer
            body += '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{blog_text(lang, frm, x).replace("{cmail}", cmail)}</p></details>'
                                                 for q, x in COL.FAQ[lang]) + '</div>'
        if s.get('ics'):   # the five dates as a calendar file in the page's language
            body += (f'<p class="ics"><a class="link" href="{assets(frm)}docs/amcipp-2027-{lang}.ics" download type="text/calendar">{COL.UI[lang]["ics"]}</a>'
                     f' <span class="dl-s">({COL.UI[lang]["ics_s"]})</span></p>')
        if s.get('refs'):
            R = COL.CALL[lang]['refs']
            body += (f'<details class="refs-d"><summary>{COL.DOCS_UI[lang]["refs"].format(n=len(R))}</summary>'
                     f'<ul class="refs-l"{" dir=" + chr(34) + "ltr" + chr(34) + " lang=" + chr(34) + "en" + chr(34) if lang == "ar" else ""}>' + ''.join(f'<li>{x}</li>' for x in R) + '</ul></details>')
        if s.get('criteria'):
            body += '<ul class="rl">' + ''.join(f'<li>{x}</li>' for x in COL.CRITERIA[lang]) + '</ul>'
        if s.get('list'):   # a plain list of points (the conference's submission checklist)
            body += '<ul class="rl">' + ''.join(f'<li>{x}</li>' for x in s['list']) + '</ul>'
            if s.get('then_platform') and COL.PLATFORM:   # the checklist done, the way to the platform, once it is open
                body += f'<p class="cta"><a class="btn" href="{COL.PLATFORM}" rel="noopener">{COL.UI[lang]["open"]}</a></p>'
        if s.get('people'):
            body += '<ul class="ppl">' + ''.join(f'<li><span class="ppl-n" lang="fr" dir="ltr">{g} {f}</span>' + (f'<span class="ppl-i">{COL.INST[i][lang]}</span>' if i else '') + '</li>'
                                                 for g, f, i in s['people']) + '</ul>'
        if s.get('names'):
            body += '<ul class="ppl ppl-o">' + ''.join(f'<li><span class="ppl-n" lang="fr" dir="ltr">{g} {f}</span></li>' for g, f in s['names']) + '</ul>'
        if s.get('index'):
            nav = JUI[lang]['nav']
            body += ('<ul class="jx">' + ''.join(f'<li><a href="{href(lang, frm, x)}"><span class="jx-t">{nav[x]}</span>'
                     f'<span class="jx-d">{JBLURB[x][lang]}</span>{CHEV_R}</a></li>' for x in s['index']) + '</ul>')
        if s.get('orgchart'):
            body += org_chart(lang, frm)
        if s.get('pindex'):   # the section's other pages, in the journal's ruled list: the page's name, its summary line
            sn = SUBNAVS['apropos'][lang]
            body += ('<ul class="jx">' + ''.join(f'<li><a href="{href(lang, frm, x)}"><span class="jx-t">{sn[x]}</span>'
                     f'<span class="jx-d">{P[x][lang]["dek"]}</span>{CHEV_R}</a></li>' for x in s['pindex']) + '</ul>')
        if s.get('word'):
            name, role = s['sign']
            body += ('<div class="word">' + ''.join(f'<p>{x}</p>' for x in s['word'])
                     + '<p class="sign">' + (f'<span class="name">{name}</span>' if name else '') + f'<span class="role">{role}</span></p>'
                     + ''.join(f'<p class="bio">{x}</p>' for x in s.get('bio', [])) + '</div>')   # his biography, under his name
        if s.get('values'):
            body += values_grid(s['items'])
        if s.get('items') and not s.get('values'):
            body += '<dl class="defs">' + ''.join(f'<div id="{i}"><dt>{n}</dt>{"<dd>" + (blog_text(lang, frm, x) if "[[" in x else x).replace("{email}", mail).replace("{cmail}", cmail) + "</dd>" if x else ""}</div>' for i, n, x in s['items']) + '</dl>'
        if s.get('links'):
            body += '<ul class="link-list">' + ''.join(f'<li><a href="{href(lang, frm, x)}">{label_of(lang, x)}</a></li>' for x in s['links']) + '</ul>'
        if s.get('steps'):
            body += '<ol class="steps">' + ''.join(f'<li>{x}</li>' for x in s['steps']) + '</ol>'
        if s.get('events'):
            body += event_list(lang)
        if s.get('feed') == 'news':
            body += ref_list(lang, news_items()[:10])
        if s.get('feed') == 'papers':
            body += f'<p class="note">{s["note"].format(date=fmt_date(lang, VEILLE.get("daily") or VEILLE["updated"]))}</p>'
            for sub, items in ((s['subs'][0], morocco_items()), (s['subs'][1], journal_items())):
                if items:
                    body += f'<h3 class="sub">{sub}</h3>' + ref_list(lang, items, 'h4')
        if s.get('nobel'):
            body += '<ol class="years">' + ''.join(f'<li><span class="yr">{y}</span><div><p>{text}</p><p class="src"><a href="{qurl(u)}" rel="noopener">nobelprize.org</a></p></div></li>' for y, text, u in nobel_rows(lang)) + '</ol>'
        if s.get('founders'):
            body += '<ol class="years">' + ''.join(
                f'<li><span class="yr">{x["year"]}</span><div><p class="who">{pick(lang, x["name"])}{" <span class=" + chr(34) + "life" + chr(34) + ">" + pick(lang, x["life"]) + "</span>" if x["life"] else ""}</p>'
                f'<p class="work" lang="en" dir="ltr">{"<a href=" + chr(34) + x["url"] + chr(34) + " rel=" + chr(34) + "noopener" + chr(34) + ">" + x["work"] + "</a>" if x["url"] else "<cite>" + x["work"] + "</cite>"}</p><p>{x[lang]}</p></div></li>' for x in FOUNDERS) + '</ol>'
        if s.get('reforms'):
            body += '<ol class="years">' + ''.join(f'<li><span class="yr small">{x["when"][lang]}</span><div><p class="who">{x[lang][0]}</p><p>{x[lang][1]}</p><p class="src"><a href="{qurl(x["url"])}" rel="noopener">{t["source_link"]}</a></p></div></li>' for x in REFORMS) + '</ol>'
        if s.get('logos'):
            a, alt = assets(frm), LOGO_ALT[lang]
            body += (f'<div class="logos"><figure><img src="{a}img/logo.png" alt="{alt[0]}" width="900" height="230" loading="lazy" decoding="async"></figure>'
                     f'<figure class="dark"><img src="{a}img/logo-white.png" alt="{alt[1]}" width="900" height="230" loading="lazy" decoding="async"></figure></div>')
        if s.get('email'):
            body += f'<p class="mail"><a class="link" href="mailto:{CONTACT}">{CONTACT}</a></p>' + social(lang, 'named')
        if s.get('articles'):   # the articles a section rests on, in one line at the end of its text
            body += f'<p class="arts">{ORG_REFS[lang]}{s["articles"]}</p>'
        if s.get('more') and s['more'][0] != s.get('next'):
            body += f'<p><a class="link" href="{href(lang, frm, s["more"][0])}">{s["more"][1]}</a></p>'
        if s.get('next'):   # the call's pages read in order, as in the PDF: each ends on a signpost to the next one, which replaces its own last link when that link already leads there
            body += (f'<p class="cnext"><a href="{href(lang, frm, s["next"])}"><span class="cnext-k">{COL.NEXT_CALL[lang]}</span>'
                     f'<span class="cnext-t">{COL.UI[lang]["sub"][s["next"]]}{ARROW}</span></a></p>')
        if s.get('review'):
            body += f'<p class="draft-note">{s["review"]}</p>'
        if s.get('pubcover'):  # the journal's cover beside the text and its link
            a = assets(frm)
            body = (f'<div class="pubc"><a class="pubc-cover" href="{href(lang, frm, "revue")}" tabindex="-1" aria-hidden="true"><img src="{a}img/{COVER[0]}" alt="" '
                    f'width="{COVER[1]}" height="{COVER[2]}" loading="lazy" decoding="async"></a><div class="pubc-tx">{body}</div></div>')
        h2 = f'<h2 id="{s["id"]}-h">{s["h2"]}</h2>'
        if s.get('img'):
            src, w, ht, alt, *big = s['img']   # a fifth item: the same picture at twice the size, for sharp screens
            a = assets(frm)
            # each file's address carries its content's fingerprint, so a replaced picture shows at once instead of
            # the copy a browser or GitHub's servers kept under the same name
            v = lambda f: f'{a}img/{f}?v={hashlib.sha256(open(os.path.join(ROOT, "static", "img", f), "rb").read()).hexdigest()[:10]}'
            srcset = f' srcset="{v(src)} 1x, {v(big[0])} 2x"' if big else ''
            lazy = '' if s is secs[0] else ' loading="lazy"'   # the first section's picture is on screen when the page opens
            # a work of art carries its credit line: artist, title, date, collection
            cap = f'<figcaption>{s["img_credit"]}</figcaption>' if s.get('img_credit') else ''
            h2 = (f'<div class="psec-side">{h2}<figure class="side-fig"><img src="{v(src)}"{srcset} alt="{H.escape(alt)}" width="{w}" height="{ht}"'
                  f'{lazy} decoding="async">{cap}</figure></div>')
        wide = ' psec-wide' if s.get('hub') else (' psec-circles' if s.get('cards') else '')   # the conference's tiles take the panel's full width; the committees' circles run under it
        after = cards_block(lang, frm, s['cards']) if s.get('cards') else ''
        out.append(f'<section class="psec{wide}" id="{s["id"]}" aria-labelledby="{s["id"]}-h">{h2}<div class="psec-body">{body}</div>{after}</section>')
    return ''.join(out)


# ---------- the conference ----------
# Its own masthead on every page of its rubric (title, date and place, a status line that follows the calendar), its
# own row of pages, and the dates as a list where the passed ones are marked. Event data for Google on its home page.
def colloque_calendar(lang):
    today = BUILD_DAY.isoformat()
    nxt = next((d for d, _ in COL.DATES if d >= today), None)
    def row(d, w):
        cls = 'done' if d < today else ('next' if d == nxt else '')
        tag = (f'<span class="cal-p">{COL.UI[lang]["past"]}</span>' if d < today else
               f'<span class="cal-n">{COL.HOME[lang]["next"]}</span>' if d == nxt else '')
        return (f'<li{" class=" + chr(34) + cls + chr(34) if cls else ""}><time class="cal-d" datetime="{d}">{COL.day(lang, d, fmt_date)}</time>'
                f'<span class="cal-t">{w[lang]}{tag}</span></li>')
    return '<ol class="cal">' + ''.join(row(d, w) for d, w in COL.DATES) + '</ol>'

def colloque_docs(lang, frm):
    """The PDFs of the call: one sheet per language of the call (French and English), the page's own language first when the
    call exists in it, each sheet holding the full call and the two-page version with their length and weight."""
    U, a = COL.DOCS_UI[lang], assets(frm)
    have = list(dict.fromkeys(l for l, *_ in COL.DOCS))
    order = [x for x in have if x == lang] + [x for x in have if x != lang]
    cards = []
    for dl in order:
        links = []
        for kind in ('full', 'short'):
            fn, n = next((f, n) for l, k, f, n in COL.DOCS if l == dl and k == kind)
            mb = os.path.getsize(os.path.join(ROOT, 'static', 'docs', fn)) / 1e6
            mb = f'{mb:.1f}'.replace('.', ',') if lang == 'fr' else f'{mb:.1f}'
            links.append(f'<a class="dl-a" href="{a}docs/{fn}" hreflang="{dl}" type="application/pdf"><span class="dl-t">{U[kind].format(n=n)}</span>'
                         f'<span class="dl-s">{U["size"].format(mb=mb)}</span></a>')
        cards.append(f'<li class="dl-c" lang="{lang}"><span class="dl-l">{U["lang"][dl]}</span>{"".join(links)}</li>')
    return '<ul class="dl dl-sheets">' + ''.join(cards) + '</ul>'

def colloque_templates(lang, frm):
    """The templates of the texts: one sheet per language, the page's own language first, each holding the two Word files and
    the LaTeX archive with their weight."""
    U, L, a = COL.TPL_UI[lang], COL.DOCS_UI[lang]['lang'], assets(frm)
    mime = {'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'zip': 'application/zip'}
    cards = []
    have = list(dict.fromkeys(l for l, *_ in COL.TPL))
    for dl in [x for x in have if x == lang] + [x for x in have if x != lang]:
        links = []
        for kind in ('resume', 'texte', 'latex'):
            fn = next(f for l, k, f in COL.TPL if l == dl and k == kind)
            ext = fn.rsplit('.', 1)[1]
            kb = round(os.path.getsize(os.path.join(ROOT, 'static', 'docs', fn)) / 1024)
            links.append(f'<a class="dl-a" href="{a}docs/{fn}" hreflang="{dl}" type="{mime[ext]}" download><span class="dl-t">{U[kind]}</span>'
                         f'<span class="dl-s">{U[ext].format(kb=kb)}</span></a>')
        cards.append(f'<li class="dl-c" lang="{lang}"><span class="dl-l">{L[dl]}</span>{"".join(links)}</li>')
    return '<ul class="dl dl-sheets">' + ''.join(cards) + '</ul>'

def colloque_countdown(lang):
    """A split-flap clock counting down to the conference day (site.js runs it). Without scripts, the sentence under it
    gives the number of days left, as counted on the day the site was built (it is rebuilt every day)."""
    K = COL.COUNT[lang]
    n = (datetime.date.fromisoformat(COL.DAY) - BUILD_DAY).days
    left = K['today'] if n <= 0 else (K['one'] if n == 1 else K['left'].format(n=n))
    card = lambda: ''.join(f'<span class="cd-{p}"><b>00</b></span>' for p in ('t', 'b', 'ft', 'fb'))
    units = ''.join(f'<div class="cd-u cd-{k}"><div class="cd-card" aria-hidden="true">{card()}</div><span class="cd-l">{lab}</span></div>'
                    for k, lab in zip(('d', 'h', 'm', 's'), K['units']))
    return (f'<div class="cd" role="timer" aria-label="{K["aria"]}" data-to="{COL.COUNT_TO}" data-today="{H.escape(K["today"], quote=True)}" hidden>'
            f'<div class="cd-row">{units}</div></div><p class="cd-note"><span class="cd-left">{left}</span> {K["note"]}</p>')

def colloque_mast(lang, frm, key):
    when = f'{COL.PLACE[lang]}{COMMA[lang]}{COL.day(lang, COL.DAY, fmt_date)}'
    st = COL.status(lang, BUILD_DAY, fmt_date)
    if key == 'colloque':
        H, a = COL.HOME[lang], assets(frm)
        art = ''
        if COL.HERO:  # the picture across the band, and under the text its blurred, dark twin (see site.css)
            P = COL.HERO
            ss = lambda k: ', '.join(f'{a}img/{f} {w}w' for f, w in P[k]['srcset'])
            wide, tall = P['wide'], P['tall']
            art = (f'<div class="ch-art"><picture><source media="(max-width:719px)" srcset="{ss("tall")}" sizes="100vw" width="{tall["w"]}" height="{tall["h"]}">'
                   f'<img class="ch-img" src="{a}img/{wide["srcset"][0][0]}" srcset="{ss("wide")}" sizes="100vw" alt="{P["alt"][lang]}" '
                   f'width="{wide["w"]}" height="{wide["h"]}" decoding="async" fetchpriority="high"></picture>'
                   f'<picture><source media="(max-width:719px)" srcset="{a}img/{tall["sober_long"][0]}" width="{tall["sober_long"][1]}" height="{tall["sober_long"][2]}">'
                   f'<source media="(max-width:1023px)" srcset="{a}img/{wide["sober_long"][0]}" width="{wide["sober_long"][1]}" height="{wide["sober_long"][2]}">'
                   f'<img class="ch-sober" src="{a}img/{wide["sober"][0]}" alt="" width="{wide["sober"][1]}" height="{wide["sober"][2]}" decoding="async"></picture></div>')
        facts = ''.join(
            f'<div><dt>{fmt_date(lang, COL.DATES[v][0]) if k == "date" else v}</dt><dd>{lab}</dd></div>' for k, v, lab in H['facts'])
        facts = f'<div class="ch-facts"><div class="wrap"><dl>{facts}</dl></div></div>'
        kick = f'<p class="cm-kick">{COL.SHORT[lang]}</p>'
        if COL.LOGO:  # the conference mark in place of the small name line; its alt text is that name
            L = COL.LOGO
            kick = (f'<p class="cm-kick ch-logo"><img src="{a}img/{L["srcset"][0][0]}" srcset="{", ".join(f"{a}img/{f} {w}w" for f, w in L["srcset"])}" '
                    f'sizes="(max-width:719px) 340px, 485px" width="{L["w"]}" height="{L["h"]}" alt="{COL.SHORT[lang]}"></p>')
        act = (f'<a class="btn ch-btn" href="{COL.PLATFORM}" rel="noopener">{H["submit"]}</a>' if COL.PLATFORM else
               f'<a class="btn ch-btn" href="{href(lang, frm, "colloque-soumettre")}">{H["rules"]}</a>')
        head = (f'<div class="wrap ch-in">{kick}'
                f'<h1 class="cm-title">{COL.TITLE[lang]}</h1><p class="cm-when">{when}</p><p class="cm-status">{st}</p>'
                f'<p class="ch-acts">{act}<a class="ch-link" href="{href(lang, frm, "colloque-appel")}">{H["read"]}</a></p></div>')
        if COL.HERO:  # the dates sit on the picture, inside the band
            return f'<div class="cm ch ch-pano">{art}{head}{facts}</div>'
        return f'<div class="cm ch">{head}</div>{facts}'
    return (f'<div class="cm cm-sub"><span class="cm-trail" aria-hidden="true"></span><span class="cm-trail cm-trail2" aria-hidden="true"></span><div class="wrap cm-in"><p class="cm-name"><a href="{href(lang, frm, "colloque")}">{COL.SHORT[lang]}</a></p>'
            f'<p class="cm-when">{when}</p><p class="cm-status">{st}</p></div></div>')

def colloque_event(lang, frm):
    return {'@context': 'https://schema.org', '@type': 'Event', 'name': f'{COL.SHORT[lang]}{COMMA[lang]}{COL.TITLE[lang]}',
            'startDate': COL.DAY, 'endDate': COL.DAY, 'eventStatus': 'https://schema.org/EventScheduled',
            'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'inLanguage': lang,
            'url': SITE_URL + '/' + frm[:-len('index.html')], 'description': DESC['colloque'][lang],
            'location': {'@type': 'Place', 'name': COL.PLACE[lang], 'address': {'@type': 'PostalAddress', 'addressLocality': 'Rabat', 'addressCountry': 'MA'}},
            'organizer': {'@type': 'Organization', 'name': T[lang]['fullname'], 'alternateName': 'AMCIPP', 'url': SITE_URL}}


# ---------- the journal ----------
# Its own masthead on every page of the rubric (the name, the cover on its home), its own row of pages, the issues and
# their articles from journal.ISSUES and journal.ARTICLES, each article on its own page with the citation_* tags Google
# Scholar reads and BibTeX and RIS files beside it. Nothing about issues shows while there are none.
VOL = {'fr': 'Volume {v}', 'ar': 'المجلد {v}', 'en': 'Volume {v}'}

def issue_label(lang, iss):
    return JUI[lang]['issue'].format(v=iss['volume'], n=iss['number']) + COMMA[lang] + fmt_date(lang, iss['date'])

def journal_mast(lang, frm, key):
    J, a = JUI[lang], assets(frm)
    status = issue_label(lang, ISSUES[0]) if ISSUES else J['status']
    name = f'<span lang="en" dir="ltr">{JNAME}</span>'
    issn = f'<p class="jm-issn">e-ISSN {ISSN}</p>' if ISSN else ''
    if key == 'revue':
        return (f'<div class="jm jm-home"><div class="wrap jm-in"><div class="jm-tx"><p class="jm-kick">{J["kicker"]}</p>'
                f'<h1 class="jm-name">{name}</h1><p class="jm-status">{status}</p>{issn}</div>'
                f'<figure class="jm-cover"><img src="{a}img/{COVER[0]}" alt="{J["cover_alt"]}" width="{COVER[1]}" height="{COVER[2]}" decoding="async" fetchpriority="high"></figure></div></div>')
    return (f'<div class="jm jm-sub"><div class="wrap jm-in"><p class="jm-name-s"><a href="{href(lang, frm, "revue")}">{name}</a></p>'
            f'<p class="jm-status">{status}</p></div></div>')

def journal_sections(lang, key, secs):
    """The issues page lists the issues by volume once there are some; the authors and policies pages take the
    adopted charter's text once the bureau has voted it (journal.CHARTER)."""
    if key == 'revue' and ISSUES:
        return [dict(s, h2=JUI[lang]['current']) if s.get('current') else s for s in secs]
    if key == 'revue-numeros' and ISSUES:
        vols = sorted({i['volume'] for i in ISSUES}, reverse=True)
        return [{'id': f'volume-{v}', 'h2': VOL[lang].format(v=v), 'issue_list': [i for i in ISSUES if i['volume'] == v]} for v in vols]
    if CHARTER and key == 'revue-auteurs':
        return CHARTER['authors'][lang]
    if CHARTER and key == 'revue-politiques':
        return CHARTER['policies'][lang] + [s for s in secs if s['id'] == 'regles']
    return secs

def forthcoming_block(lang, frm):
    """The issue in preparation: its cover beside its number, its title and its themes."""
    F, a = FORTHCOMING, assets(frm)
    th = ''.join(f'<li><span class="fc-t">{t}</span>' + (f'<span class="fc-s">{x}</span>' if x else '') + '</li>' for t, x in F['themes'][lang])
    return (f'<div class="fc"><figure class="fc-cover"><a href="{a}img/{COVER[0]}"><img src="{a}img/{COVER[0]}" alt="{JUI[lang]["cover_alt"]}" width="{COVER[1]}" height="{COVER[2]}" loading="lazy" decoding="async"></a></figure>'
            f'<div class="fc-tx"><p class="fc-k"><span>{F["label"][lang]}</span><span class="fc-st">{F["status"][lang]}</span></p>'
            f'<h3 class="fc-h">{F["title"][lang]}</h3><p class="fc-th">{F["themes_h"][lang]}</p><ul class="fc-l">{th}</ul></div></div>')

def article_path(slug):
    l = ARTICLES[slug].get('lang', 'en')
    l = l if l in LANGS else 'en'
    return f'{l}/{SLUG[l]["revue"]}/articles/{slug}/index.html'

def issue_block(lang, frm, iss, latest=False):
    J = JUI[lang]
    lis = []
    for slug in iss['articles']:
        x = ARTICLES[slug]
        pg = f'<span class="ja-pg">{J["pages"].format(a=x["pages"][0], b=x["pages"][1])}</span>' if x.get('pages') else ''
        lis.append(f'<li><p class="ja-type">{J["type"][x.get("type", "research")]}{pg}</p>'
                   f'<h4 class="ja-t" lang="{x.get("lang", "en")}" dir="auto"><a href="{rel(frm, article_path(slug))}">{H.escape(x["title"])}</a></h4>'
                   f'<p class="ja-au" dir="auto">{H.escape(join_names(lang, [n for n, _, _ in x["authors"]]))}</p></li>')
    head = f'<p class="issue-kick">{J["current"]}</p>' if latest else ''
    return f'<div class="issue">{head}<h3 class="issue-h">{issue_label(lang, iss)}</h3><ol class="toc">{"".join(lis)}</ol></div>'

def cite_files(slug, iss, url):
    """BibTeX and RIS for an article, written beside its page."""
    x = ARTICLES[slug]
    y, pages = x['published'][:4], x.get('pages')
    names = [n for n, _, _ in x['authors']]
    def last_first(n):
        p = n.rsplit(' ', 1)
        return f'{p[1]}, {p[0]}' if len(p) == 2 else n
    bib = ['@article{' + re.sub(r'[^a-z0-9]', '', names[0].split()[-1].lower()) + y + slug.split('-')[0] + ',',
           f'  author = {{{" and ".join(last_first(n) for n in names)}}},', f'  title = {{{x["title"]}}},', f'  journal = {{{JNAME}}},',
           f'  year = {{{y}}},', f'  volume = {{{iss["volume"]}}},', f'  number = {{{iss["number"]}}},']
    if pages:
        bib.append(f'  pages = {{{pages[0]}--{pages[1]}}},')
    if x.get('doi'):
        bib.append(f'  doi = {{{x["doi"]}}},')
    if ISSN:
        bib.append(f'  issn = {{{ISSN}}},')
    bib.append(f'  url = {{{url}}}')
    bib.append('}')
    ris = ['TY  - JOUR'] + [f'AU  - {last_first(n)}' for n in names] + [f'TI  - {x["title"]}', f'JO  - {JNAME}', f'PY  - {y}', f'DA  - {x["published"].replace("-", "/")}',
           f'VL  - {iss["volume"]}', f'IS  - {iss["number"]}']
    if pages:
        ris += [f'SP  - {pages[0]}', f'EP  - {pages[1]}']
    if x.get('doi'):
        ris.append(f'DO  - {x["doi"]}')
    if ISSN:
        ris.append(f'SN  - {ISSN}')
    ris += [f'UR  - {url}', f'AB  - {x["abstract"]}', 'ER  - ']
    return '\n'.join(bib) + '\n', '\r\n'.join(ris) + '\r\n'

def article_page(slug):
    x = ARTICLES[slug]
    frm = article_path(slug)
    lang = frm.split('/')[0]
    J, t, a = JUI[lang], T[lang], assets(frm)
    iss = next(i for i in ISSUES if slug in i['articles'])
    url = SITE_URL + '/' + frm[:-len('index.html')]
    pdf = f'{SITE_URL}/assets/journal/{x["pdf"]}' if x.get('pdf') else ''
    E = lambda s: H.escape(str(s), quote=True)
    meta = [('citation_title', x['title']), ('citation_journal_title', JNAME), ('citation_publisher', t['fullname'])]
    for n, aff, orcid in x['authors']:
        meta.append(('citation_author', n))
        if aff:
            meta.append(('citation_author_institution', aff))
        if orcid:
            meta.append(('citation_author_orcid', 'https://orcid.org/' + orcid))
    meta += [('citation_publication_date', x['published'].replace('-', '/')), ('citation_volume', iss['volume']), ('citation_issue', iss['number'])]
    if x.get('pages'):
        meta += [('citation_firstpage', x['pages'][0]), ('citation_lastpage', x['pages'][1])]
    if x.get('doi'):
        meta.append(('citation_doi', x['doi']))
    if ISSN:
        meta.append(('citation_issn', ISSN))
    if pdf:
        meta.append(('citation_pdf_url', pdf))
    meta += [('citation_abstract_html_url', url), ('citation_language', x.get('lang', 'en'))]
    if x.get('keywords'):
        meta.append(('citation_keywords', '; '.join(x['keywords'])))
    early = ''.join(f'<meta name="{k}" content="{E(v)}">\n' for k, v in meta)
    ld = {'@context': 'https://schema.org', '@type': 'ScholarlyArticle', 'headline': x['title'], 'datePublished': x['published'], 'url': url,
          'author': [{'@type': 'Person', 'name': n, **({'affiliation': {'@type': 'Organization', 'name': aff}} if aff else {})} for n, aff, _ in x['authors']],
          'isPartOf': {'@type': 'PublicationIssue', 'issueNumber': str(iss['number']),
                       'isPartOf': {'@type': 'PublicationVolume', 'volumeNumber': str(iss['volume']), 'isPartOf': {'@type': 'Periodical', 'name': JNAME, **({'issn': ISSN} if ISSN else {})}}},
          'abstract': x['abstract'], **({'keywords': ', '.join(x['keywords'])} if x.get('keywords') else {})}
    au = ''.join(f'<li><span class="au-n">{H.escape(n)}</span>' + (f'<span class="au-a">{H.escape(aff)}</span>' if aff else '')
                 + (f'<a class="au-o" href="https://orcid.org/{orcid}" rel="noopener">ORCID</a>' if orcid else '') + '</li>' for n, aff, orcid in x['authors'])
    pg = (COMMA[lang] + J['pages'].format(a=x['pages'][0], b=x['pages'][1])) if x.get('pages') else ''
    doi = f'<p class="art-doi">{J["doi"]} <a href="https://doi.org/{x["doi"]}">https://doi.org/{x["doi"]}</a></p>' if x.get('doi') else ''
    acts = (f'<a class="btn" href="{a}journal/{x["pdf"]}">{J["pdf"]}</a>' if pdf else '') + \
           (f'<a class="link" href="{qurl(x["data"])}" rel="noopener">{J["data"]}</a>' if x.get('data') else '') + \
           f'<span class="art-cite">{J["cite"]}{COLON[lang]}<a href="cite.bib" download>BibTeX</a><a href="cite.ris" download>RIS</a></span>'
    facts = []
    if x.get('jel'):
        facts.append((J['jel'], ', '.join(x['jel'])))
    if x.get('keywords'):
        facts.append((J['keywords'], ', '.join(H.escape(k) for k in x['keywords'])))
    for k in ('received', 'accepted', 'published'):
        if x.get(k):
            facts.append((J[k], f'<time datetime="{x[k]}">{fmt_date(lang, x[k])}</time>'))
    facts = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    al = x.get('lang', 'en')
    body = (f'<article class="art"><div class="jm jm-sub"><div class="wrap jm-in"><p class="jm-name-s"><a href="{href(lang, frm, "revue")}"><span lang="en" dir="ltr">{JNAME}</span></a></p>'
            f'<p class="jm-status">{issue_label(lang, iss)}{pg}</p></div></div>{subnav(lang, frm, "revue-numeros")}'
            f'<div class="art-head"><div class="wrap art-col"><p class="eyebrow">{J["type"][x.get("type", "research")]}</p>'
            f'<h1 lang="{al}" dir="auto">{H.escape(x["title"])}</h1><ul class="art-au" dir="auto">{au}</ul>{doi}<p class="art-acts">{acts}</p></div></div>'
            f'<div class="wrap art-col art-main"><section aria-labelledby="abs-h"><h2 id="abs-h">{J["abstract"]}</h2><p lang="{al}" dir="auto">{H.escape(x["abstract"])}</p></section>'
            f'<dl class="art-facts">{facts}</dl></div></article>')
    alt = {l: page_path(l, 'revue') for l in LANGS}
    alt[lang] = frm
    doc = (head(lang, f'{x["title"]}{COMMA[lang]}{JNAME}', x['abstract'][:300], frm, early, ld_extra=ld)
           + header(lang, frm, 'revue', 'revue', alt) + f'<main id="main">\n{body}\n</main>\n' + footer(lang, frm))
    SEARCH_DOCS[lang].append({'u': frm, 't': x['title'], 's': JNAME, 'x': x['abstract']})
    return doc, cite_files(slug, iss, url)

def published_articles():
    return [s for i in ISSUES for s in i['articles']]

def subnav(lang, frm, key):
    """The row of a rubric's pages under the page title, the current one marked, as on McKinsey's About Us."""
    sn = SUBNAVS[PAGE_RUBRIC[key]]
    ui, groups = sn[lang], sn.get('groups', {})
    grp = next((g for g, ks in groups.items() if key in ks), None)   # the second row the page belongs to, if any
    def mark(k):
        return ' aria-current="page"' if k == key else (' aria-current="true"' if k == grp else '')
    items = ''.join(f'<li><a href="{href(lang, frm, k)}"{mark(k)}>{ui[k]}</a></li>' for k in sn['keys'])
    row = f'<nav class="subnav" aria-label="{ui["aria"]}"><div class="wrap"><ul>{items}</ul></div></nav>'
    if grp:
        sub = ''.join(f'<li><a href="{href(lang, frm, k)}"' + (' aria-current="page"' if k == key else '') + f'>{ui["sub"][k]}</a></li>' for k in groups[grp])
        row += f'<nav class="subnav subnav2" aria-label="{ui["aria2"]}"><div class="wrap"><ul>{sub}</ul></div></nav>'
    return row

def page(lang, key):
    frm, t = page_path(lang, key), T[lang]
    if key in P:
        d = P[key][lang]
        label, title, dek = d['label'], d['title'], d['dek']
        secs = journal_sections(lang, key, d['sections'])
        seq = COL.GROUPS.get('colloque-appel', []) if d.get('colloque') else []
        if key in seq[:-1] and secs:
            secs = secs[:-1] + [{**secs[-1], 'next': seq[seq.index(key) + 1]}]
        com = ''
        if d.get('overview'):   # the committees' overview: the same white panel and ribbons, without a coordinator
            com = f'<header class="com-head"><p class="eyebrow">{label}</p><h1>{title}</h1><p class="dek">{dek}</p></header>'
        if d.get('commission'):   # a commission's page: its name and coordinator open the white panel
            n, role, inst = d['coord']
            com = (f'<header class="com-head"><p class="eyebrow">{label}</p><h1>{title}</h1><p class="dek">{dek}</p>'
                   f'<p class="com-coord">{f'<span class="name">{n}</span>' if n else ''}<span class="role">{role}</span></p></header>')
        body, draft = '<div class="prose-page">' + com + render_sections(lang, frm, key, secs) + '</div>', False
    else:
        label, title, dek = t['page'][key]
        body, draft = '', True
        if key == 'actualites':
            body, draft, dek = blog_listing(lang, frm), False, BLOG_UI[lang]['page_dek']
    head_html = (f'<div class="page-head"><div class="wrap">{"<p class=" + chr(34) + "eyebrow" + chr(34) + ">" + label + "</p>" if not same_label(label, title) else ""}'
                 f'<h1>{title}</h1>{"<p class=" + chr(34) + "dek" + chr(34) + ">" + dek + "</p>" if dek else ""}</div></div>')
    journal, ld = key in P and P[key][lang].get('journal'), None
    if journal:
        sub = ''
        if key != 'revue':
            sub = f'<div class="page-head jph"><div class="wrap"><h1>{title}</h1>{"<p class=" + chr(34) + "dek" + chr(34) + ">" + dek + "</p>" if dek else ""}</div></div>'
        else:
            ld = {'@context': 'https://schema.org', '@type': 'Periodical', 'name': JNAME, 'url': SITE_URL + '/' + frm[:-len('index.html')],
                  'image': f'{SITE_URL}/assets/img/{COVER[0]}', 'description': DESC['revue'][lang],
                  'publisher': {'@type': 'Organization', 'name': t['fullname'], 'alternateName': 'AMCIPP', 'url': SITE_URL}}
            if ISSN:
                ld['issn'] = ISSN
        head_html = journal_mast(lang, frm, key) + subnav(lang, frm, key) + sub
    if key in P and P[key][lang].get('colloque'):
        journal = True  # the same layout as the journal's pages: masthead, row of pages, then the page title
        sub = '' if key == 'colloque' else f'<div class="page-head jph"><div class="wrap"><h1>{title}</h1>{"<p class=" + chr(34) + "dek" + chr(34) + ">" + dek + "</p>" if dek else ""}</div></div>'
        head_html = colloque_mast(lang, frm, key) + subnav(lang, frm, key) + sub
        ld = colloque_event(lang, frm) if key == 'colloque' else None
    if key in P and (P[key][lang].get('commission') or P[key][lang].get('overview')):
        head_html = ''   # the title is inside the panel (com-head)
    note = f'<p class="draft-note">{t["draft"]}</p>' if draft else ''
    if key in P and P[key][lang].get('review'):
        note = f'<p class="draft-note">{t["review"]}</p>'
    cur = PAGE_RUBRIC.get(key)                 # the conference's pages mark their own button, Colloque 2027
    desc = DESC.get(key, {}).get(lang, '')
    og = {'type': 'website', 'image': f'{SITE_URL}/assets/img/journal-share.jpg', 'w': 1200, 'h': 630, 'alt': JUI[lang]['cover_alt']} if journal else None
    doc_title = f'{title}{COMMA[lang]}AMCIPP'
    if PAGE_RUBRIC.get(key) == 'colloque':  # the Rabat picture with the 2027 mark; short titles that Google shows whole
        og = {'type': 'website', 'image': f'{SITE_URL}/assets/img/colloque-share.jpg', 'w': 1200, 'h': 630, 'alt': COL.HERO['alt'][lang]}
        doc_title = (f'{COL.SHORT[lang]}{COMMA[lang]}{COL.PLACE[lang]}{COMMA[lang]}{fmt_date(lang, COL.DAY)}' if key == 'colloque'
                     else f'{title}{COMMA[lang]}{COL.SHORT[lang]}')
    doc = (head(lang, doc_title, desc or dek or t['home_desc'], frm, og=og, ld_extra=ld) + header(lang, frm, key, cur)
           + '<main id="main">\n' + (lambda inner: f'<div class="col-page">{inner}</div>' if PAGE_RUBRIC.get(key) == 'colloque' else (f'<div class="com-page{" com-ov" if P[key][lang].get("overview") else ""}">{inner}</div>' if key in P and (P[key][lang].get('commission') or P[key][lang].get('overview')) else inner))(
               f'{head_html}\n{subnav(lang, frm, key) if PAGE_RUBRIC.get(key) in SUBNAVS and not journal else ""}<div class="page-body"><div class="wrap">{body}{note}</div></div>') + '\n</main>\n'
           + footer(lang, frm))
    x = strip(doc)
    for lead in (label, title):  # the result shows the title already; its snippet starts after it
        if lead and x.startswith(lead):
            x = x[len(lead):].lstrip()
    SEARCH_DOCS[lang].append({'u': frm, 't': title, 's': label, 'x': x})
    return doc

def strip(doc):
    m = re.search(r'<main id="main">(.*)</main>', doc, flags=re.S)
    text = re.sub(r'<(script|style)\b.*?</\1>', ' ', m.group(1) if m else '', flags=re.S)
    text = re.sub(r'<form\b.*?</form>', ' ', text, flags=re.S)
    text = H.unescape(re.sub(r'<[^>]+>', ' ', text))
    return re.sub(r'\s+', ' ', text).strip()[:16000]  # long enough for the board briefings on the À propos page

def not_found():
    blocks = ''.join(f'<div lang="{l}" dir="{DIR[l]}"><h1>{T[l]["nf_title"]}</h1><p>{T[l]["nf_text"]}</p><p><a class="link" href="/{page_path(l, "home")}">{T[l]["nf_home"]}</a></p></div>' for l in LANGS)
    return f'''<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page introuvable, AMCIPP</title>
<meta name="robots" content="noindex"><link rel="icon" href="/assets/img/favicon-32.png"><link rel="stylesheet" href="/assets/site.css?v={ASSET_V["site.css"]}"></head>
<body><main class="nf"><div class="wrap"><a href="/fr/index.html"><img src="/assets/img/logo.png" alt="AMCIPP" width="172" height="44"></a><div class="nf-grid">{blocks}</div></div></main></body>
</html>
'''

def root_index():
    links = ''.join(f'<li><a href="{page_path(l, "home")}" lang="{l}" hreflang="{l}">{T[l]["lang_names"][l]}</a></li>' for l in LANGS)
    return f'''<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>AMCIPP</title>
<meta name="robots" content="noindex">
<meta name="claude:search" content="Website of AMCIPP, a Moroccan association of researchers in impact evaluation, in French, Arabic and English. Visitors read about the association, its committees, events, publications and rules for commissioned evaluations, and search the site. White pages with large sans-serif headlines, drop-down section menus and photographs, in the manner of a consulting firm's site.">
<script>(function(){{var p=navigator.languages||[navigator.language||'fr'];for(var i=0;i<p.length;i++){{var c=String(p[i]).slice(0,2).toLowerCase();if(c==='fr'||c==='ar'||c==='en'){{location.replace(c+'/index.html');return;}}}}location.replace('fr/index.html');}})();</script>
<noscript><meta http-equiv="refresh" content="0; url=fr/index.html"></noscript>
<link rel="stylesheet" href="assets/site.css?v={ASSET_V["site.css"]}"></head>
<body><main class="nf"><div class="wrap"><img src="assets/img/logo.png" alt="AMCIPP" width="172" height="44"><ul class="choose">{links}</ul></div></main></body>
</html>
'''


COMMA = {'fr': ', ', 'ar': '، ', 'en': ', '}  # before the association's name in page titles

# Removed pages: old address -> (page, section) that now holds the content. The old address keeps working.
MOVED = {}   # contact left the overview for a page of its own again, at its old address (1 Jan 2027)

def moved(lang, key, anchor, frm):
    up = '../' * frm.count('/')  # relative links, like every page but 404.html, so the site works in any folder
    h = next(s['h2'] for s in P[key][lang]['sections'] if s.get('id') == anchor)
    to = up + page_path(lang, key) + '#' + anchor
    canon = SITE_URL + '/' + page_path(lang, key)[:-len('index.html')]
    return f'''<!doctype html>
<html lang="{lang}" dir="{DIR[lang]}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{h}{COMMA[lang]}AMCIPP</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{canon}"><meta http-equiv="refresh" content="0; url={to}">
<link rel="icon" href="{up}assets/img/favicon-32.png"><link rel="stylesheet" href="{up}assets/site.css?v={ASSET_V["site.css"]}"></head>
<body><main class="nf"><div class="wrap"><img src="{up}assets/img/logo.png" alt="AMCIPP" width="172" height="44"><p><a class="link" href="{to}">{h}</a></p></div></main></body>
</html>
'''


# ---------- typography ----------
def fr_typo(html):
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', html, flags=re.S)
    out = []
    for p in parts:
        if not p.startswith('<'):
            p = re.sub(r' ([?!;:»])', '\u202f\\1', p).replace('« ', '«\u202f').replace('n° ', 'n°\u00a0')
            for _ in (0, 1):   # thousands stay on one line: 6 000, 23 000, 1 000 000
                p = re.sub(r'(?<![\d,.])(\d{1,3}) (\d{3})(?!\d)', '\\1\u202f\\2', p)
        out.append(p)
    return ''.join(out)


# ---------- assets ----------
ICS_PLACE = {'fr': 'Rabat, Maroc', 'ar': 'الرباط، المغرب', 'en': 'Rabat, Morocco'}   # the conference day's place, in the calendar files


def ics_fold(line):
    """RFC 5545, 3.1: a content line longer than 75 octets is folded, each further part opening on a space, without
    cutting a character's UTF-8 bytes apart"""
    out, cur = [], ''
    for ch in line:
        if len((cur + ch).encode('utf-8')) > 75:
            out.append(cur)
            cur = ' '
        cur += ch
    return '\r\n'.join(out + [cur])


def build_assets():
    dst = os.path.join(DIST, 'assets')
    shutil.copytree(os.path.join(ROOT, 'static'), dst, ignore=None if COL.SHOW else shutil.ignore_patterns('docs'))
    logo = Image.open(os.path.join(ROOT, 'static/img/logo.png')).convert('RGBA')
    logo.resize((344, 88), Image.LANCZOS).save(os.path.join(dst, 'img/logo.png'))
    Image.open(os.path.join(ROOT, 'static/img/logo-white.png')).resize((314, 80), Image.LANCZOS).save(os.path.join(dst, 'img/logo-white.png'))
    sym = Image.open(os.path.join(ROOT, 'static/img/symbol.png')).convert('RGBA')
    sym.resize((32, 32), Image.LANCZOS).save(os.path.join(dst, 'img/favicon-32.png'))
    bg = Image.new('RGBA', (180, 180), (255, 255, 255, 255))
    bg.alpha_composite(sym.resize((140, 140), Image.LANCZOS), (20, 20))
    bg.convert('RGB').save(os.path.join(dst, 'img/apple-touch-icon.png'))
    os.remove(os.path.join(dst, 'img/symbol.png'))
    if COL.SHOW:  # the five dates of the call as calendar files (RFC 5545), one per language
        os.makedirs(os.path.join(dst, 'docs'), exist_ok=True)
        esc = lambda x: x.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,')
        stamp = BUILD_DAY.strftime('%Y%m%dT000000Z')
        for lg in LANGS:
            ev = []
            for n, (d, w) in enumerate(COL.DATES, 1):
                d0 = datetime.date.fromisoformat(d)
                ev += ['BEGIN:VEVENT', f'UID:amcipp-2027-{n}-{lg}@amcipp.org', f'DTSTAMP:{stamp}', f'DTSTART;VALUE=DATE:{d0:%Y%m%d}',
                       f'DTEND;VALUE=DATE:{d0 + datetime.timedelta(days=1):%Y%m%d}', f'SUMMARY:{esc(COL.SHORT[lg] + COMMA[lg] + w[lg])}',
                       f'URL:{SITE_URL}/{lg}/{SLUG[lg]["colloque-dates"]}/'] + ([f'LOCATION:{esc(ICS_PLACE[lg])}'] if d == COL.DAY else []) + ['END:VEVENT']
            cal = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//AMCIPP//Colloque 2027//' + lg.upper(), 'CALSCALE:GREGORIAN',
                   f'X-WR-CALNAME:{esc(COL.SHORT[lg])}'] + ev + ['END:VCALENDAR']
            with open(os.path.join(dst, 'docs', f'amcipp-2027-{lg}.ics'), 'w', encoding='utf-8', newline='') as fh:
                fh.write('\r\n'.join(ics_fold(x) for x in cal) + '\r\n')
    if not COL.SHOW:  # the conference's pictures go online only with its pages
        for f in glob.glob(os.path.join(dst, 'img/colloque-*')):
            os.remove(f)
    card = Image.new('RGBA', (1200, 630), (255, 255, 255, 255))
    big = logo.resize((780, round(780 * logo.height / logo.width)), Image.LANCZOS)
    card.alpha_composite(big, ((1200 - big.width) // 2, (630 - big.height) // 2))
    card.convert('RGB').save(os.path.join(dst, 'img/share.jpg'), quality=90)


# A Content-Security-Policy on every page: the browser runs only the site's own script, the two inline scripts it
# writes (allowed by their hash) and GoatCounter's counter (script from gc.zgo.at, counts sent to amcipp.goatcounter.com,
# as GoatCounter's own CSP page asks), so that text slipped into a page could not run as a script. Inline style
# attributes stay allowed. A newsletter service, if it returns, must be added to connect-src.
CSP = ("default-src 'self'; script-src 'self' https://gc.zgo.at{h}; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data: https://amcipp.goatcounter.com; connect-src 'self' https://amcipp.goatcounter.com; font-src 'self'; "
       "object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")

def with_csp(html):
    hashes = []
    for attrs, body in re.findall(r'<script([^>]*)>(.*?)</script>', html, flags=re.S):
        kind = re.search(r'type="([^"]+)"', attrs)
        if 'src=' in attrs or (kind and kind.group(1) not in ('text/javascript', 'module')):
            continue   # outside scripts are allowed by host; JSON-LD is data and never runs
        h = "'sha256-" + base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode() + "'"
        if h not in hashes:
            hashes.append(h)
    meta = f'<meta http-equiv="Content-Security-Policy" content="{CSP.format(h="".join(" " + x for x in hashes))}">'
    assert '<meta charset="utf-8">' in html
    return html.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + meta, 1)


def write(path, html, lang):
    if lang == 'fr':
        html = fr_typo(html)
    if path.endswith('.html'):
        html = with_csp(html)
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(html)


def main():
    from veille import JOURNALS
    assert len(JOURNALS) == 8, 'veille.JOURNALS changed: update "eight journals" in the publications note (pages.py)'
    shutil.rmtree(DIST, ignore_errors=True)
    os.makedirs(DIST)
    build_assets()
    add_photo_credits()
    n = 0
    for lang in LANGS:
        write(page_path(lang, 'home'), home(lang), lang); n += 1
        for key in SLUG[lang]:
            if key != 'home':
                write(page_path(lang, key), page(lang, key), lang); n += 1
        for q in live_posts():
            write(post_path(lang, q), post_page(lang, q), lang); n += 1
        docs = SEARCH_DOCS[lang]
        if lang == 'fr':
            for d in docs:
                d['t'], d['x'] = fr_typo(d['t']), fr_typo(d['x'])
        with open(os.path.join(DIST, f'assets/search-{lang}.json'), 'w', encoding='utf-8') as f:
            json.dump(docs, f, ensure_ascii=False, separators=(',', ':'))
    for slug in published_articles():
        doc, (bib, ris) = article_page(slug)
        frm = article_path(slug)
        write(frm, doc, frm.split('/')[0]); n += 1
        for name, text in (('cite.bib', bib), ('cite.ris', ris)):
            with open(os.path.join(DIST, os.path.dirname(frm), name), 'w', encoding='utf-8', newline='') as f:
                f.write(text)
    write('index.html', root_index(), 'en')
    write('404.html', fr_typo(not_found()), 'en')
    for lang in LANGS:
        for old, (key, anchor) in MOVED.items():
            frm = f'{lang}/{old}/index.html'
            write(frm, moved(lang, key, anchor, frm), lang)
    urls = write_seo()
    print('built', n + 2, 'pages into', DIST, '; sitemap', urls, 'addresses')


if __name__ == '__main__':
    main()
