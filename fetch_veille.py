"""Refresh data/veille.json for the watch page ("Veille"). Runs on GitHub every hour (.github/workflows/update.yml).
Standard library only. Three kinds of source, each allowed to fail without stopping the others:
  1. every run, the RSS feeds in veille.FEEDS; an article stays only if its title matches veille.KEYWORDS;
  2. once a day, the newest articles of veille.JOURNALS and the studies on Morocco, from Crossref (api.crossref.org);
  3. once a day, the Nobel Prize API (api.nobelprize.org): a new prize in economic sciences is added after its announcement.
When a source fails, what the file already holds is kept, so the page never empties.
`python fetch_veille.py --daily` forces the daily part."""
import datetime, email.utils, html, html.entities, json, os, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import veille
from content import CONTACT

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'data', 'veille.json')
UA = f'AMCIPP-veille/2.0 (mailto:{CONTACT})'
NEWS_DAYS, PAPER_DAYS, MOROCCO_DAYS = 365, 120, 365
KEEP_NEWS, KEEP_PAPERS, KEEP_MOROCCO = 40, 60, 30
ATOM, DC = '{http://www.w3.org/2005/Atom}', '{http://purl.org/dc/elements/1.1/}'
NON_ARTICLE = re.compile(r'^(issue information|editorials?\b|from the (section )?editors?|notes? from the editors?|erratum|errata|correction'
                         r'|corrigendum|retraction|reviewers?\b|reviewer acknowledg|thank you|acknowledg|masthead|front matter|back matter'
                         r'|table of contents|in this issue|call for papers|book reviews?|counterpoint|about the authors?|protocol\b'
                         r'|(french|spanish|arabic|portuguese|german) language abstracts)', re.I)
FR_WORDS = {'le', 'la', 'les', 'des', 'du', 'de', 'et', 'une', 'un', 'dans', 'pour', 'sur', 'au', 'aux', 'par', 'est'}
EN_WORDS = {'the', 'of', 'and', 'in', 'on', 'for', 'a', 'an', 'to', 'with', 'from', 'by', 'is', 'using'}


def today():
    return datetime.date.today()


# ---------------------------------------------------------------- text
def clean(text):
    """Feed or Crossref text to plain text: entities decoded, tags (also escaped ones) removed, spaces collapsed."""
    text = html.unescape(text or '')
    text = html.unescape(re.sub(r'<[^>]+>', ' ', text))
    return re.sub(r'\s+', ' ', text).strip()


def norm(text, lang):
    """The form in which veille.KEYWORDS are written."""
    text = text.lower().replace('’', "'").replace('ʼ', "'")
    if lang == 'ar':
        text = re.sub('[\u064b-\u0652\u0670\u0640]', '', text)
        return text.translate(str.maketrans('أإآٱىة', 'اااايه'))
    return ''.join(c for c in unicodedata.normalize('NFKD', text) if not unicodedata.combining(c))


_RULES = {}

def relevant(title, lang):
    if lang not in _RULES:
        k = veille.KEYWORDS[lang]
        _RULES[lang] = ([re.compile(norm(p, lang)) for p in k['keep']], [re.compile(norm(p, lang)) for p in k['drop']])
        # norm() only changes letters, so the regular-expression syntax of each pattern survives it
    keep, drop = _RULES[lang]
    t = norm(title, lang)
    return any(p.search(t) for p in keep) and not any(p.search(t) for p in drop)


def parse_date(text):
    """RFC 822 or ISO 8601 date to YYYY-MM-DD; None when missing, unreadable or later than tomorrow."""
    text = (text or '').strip()
    if not text:
        return None
    d = None
    try:
        d = email.utils.parsedate_to_datetime(text).date()
    except (TypeError, ValueError, IndexError):
        m = re.match(r'(\d{4})-(\d{2})-(\d{2})', text)
        if m:
            try:
                d = datetime.date(*map(int, m.groups()))
            except ValueError:
                d = None
    if d is None or d > today() + datetime.timedelta(days=1):
        return None
    return min(d, today()).isoformat()


# ---------------------------------------------------------------- network
def get(url, tries=2):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*'})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503, 504) and attempt + 1 < tries:
                wait = e.headers.get('Retry-After', '')
                time.sleep(min(int(wait) if wait.isdigit() else 20, 60))
                continue
            raise


def xml_root(raw):
    raw = raw.lstrip(b'\xef\xbb\xbf \t\r\n')
    try:
        return ET.fromstring(raw)
    except ET.ParseError:
        # HTML named entities (&nbsp;, &eacute;) are not XML: turn them into numeric references and try once more
        text = raw.decode('utf-8', 'replace')
        text = re.sub(r'&([A-Za-z][A-Za-z0-9]*);', lambda m: m.group(0) if m.group(1) in ('amp', 'lt', 'gt', 'quot', 'apos')
                      else f'&#{html.entities.name2codepoint[m.group(1)]};' if m.group(1) in html.entities.name2codepoint else '', text)
        return ET.fromstring(text.encode('utf-8'))


# ---------------------------------------------------------------- 1. feeds
def read_feed(feed):
    root = xml_root(get(feed['url']))
    items = []
    for it in root.iter('item'):
        title, link = clean(it.findtext('title')), (it.findtext('link') or '').strip()
        src = it.find('source')
        if src is not None and src.text and title.endswith(' - ' + src.text.strip()):
            title = title[: -len(' - ' + src.text.strip())]
        date = parse_date(it.findtext('pubDate') or it.findtext(DC + 'date'))
        items.append({'title': title, 'url': link, 'source': feed['source'], 'date': date, 'lang': feed['lang']})
    for it in root.iter(ATOM + 'entry'):
        links = it.findall(ATOM + 'link')
        link = next((l.get('href') for l in links if l.get('rel', 'alternate') == 'alternate'), links[0].get('href') if links else '')
        date = parse_date(it.findtext(ATOM + 'published') or it.findtext(ATOM + 'updated'))
        items.append({'title': clean(it.findtext(ATOM + 'title')), 'url': (link or '').strip(), 'source': feed['source'], 'date': date, 'lang': feed['lang']})
    return [i for i in items if i['title'] and i['url'].startswith(('http://', 'https://')) and i['date']]


# ---------------------------------------------------------------- 2. Crossref
SELECT = 'DOI,title,created,published-online,published-print,container-title,publisher,type'   # 'language' cannot be selected

def crossref(path, params):
    params = dict(params, select=SELECT, mailto=CONTACT)
    data = json.loads(get(f'https://api.crossref.org/{path}?{urllib.parse.urlencode(params)}'))
    return data['message']['items']


def paper_date(it):
    for key in ('published-online', 'published-print', 'created'):
        parts = (it.get(key) or {}).get('date-parts', [[None]])[0]
        if parts and parts[0] and len(parts) >= 2:
            d = '-'.join(f'{x:02d}' if i else str(x) for i, x in enumerate(parts[:3]))
            if d <= today().isoformat():
                return d
    return None


def paper(it, source):
    title = clean((it.get('title') or [''])[0])
    letters = [c for c in title if c.isalpha()]
    if (not title or not it.get('DOI') or it.get('type') != 'journal-article' or NON_ARTICLE.match(title)
            or (letters and sum(c.isupper() for c in letters) > 0.8 * len(letters))):   # all-capital titles
        return None
    date = paper_date(it)
    if not date:
        return None
    words = re.findall(r"[a-zà-ÿ]+", title.lower().replace("'", ' '))
    lang = 'fr' if sum(w in FR_WORDS for w in words) > sum(w in EN_WORDS for w in words) else 'en'
    return {'title': title, 'url': 'https://doi.org/' + it['DOI'], 'doi': it['DOI'].lower(), 'source': source, 'date': date, 'lang': lang}


def read_journal(j):
    since = (today() - datetime.timedelta(days=PAPER_DAYS)).isoformat()
    items = crossref(f'journals/{j["issn"]}/works', {'filter': f'from-created-date:{since},type:journal-article',
                                                     'sort': 'created', 'order': 'desc', 'rows': 12})
    out = [p for p in (paper(it, j['name']) for it in items) if p]
    if j.get('filter'):
        out = [p for p in out if re.search(veille.PAPER_MARKERS, norm(p['title'], 'en'))]
    return out


def read_morocco(query):
    since = (today() - datetime.timedelta(days=MOROCCO_DAYS)).isoformat()
    items = crossref('works', {'query': query, 'filter': f'from-created-date:{since},type:journal-article', 'rows': 100})
    out = []
    for it in items:
        publisher = it.get('publisher') or ''
        if not any(p.lower() in publisher.lower() for p in veille.PUBLISHERS):
            continue
        p = paper(it, clean((it.get('container-title') or [''])[0]))
        if not p or not p['source']:
            continue
        t = norm(p['title'], 'en')
        if re.search(veille.MOROCCO_NAME, t) and re.search(veille.PAPER_MARKERS, t) and not re.search(veille.MOROCCO_DROP, t):
            out.append(p)
    return out


# ---------------------------------------------------------------- 3. Nobel
def read_nobel():
    latest = max(n['year'] for n in veille.NOBEL)
    y = today().year
    data = json.loads(get(f'https://api.nobelprize.org/2.1/nobelPrizes?nobelPrizeCategory=eco&nobelPrizeYear={y - 1}&yearTo={y}'))
    out = []
    for p in data.get('nobelPrizes', []):
        year = int(p.get('awardYear') or 0)
        if year <= latest:
            continue
        groups = []
        for l in p.get('laureates') or []:
            name = next((l[k]['en'] for k in ('knownName', 'fullName', 'orgName') if isinstance(l.get(k), dict) and l[k].get('en')), '')
            motivation = ((l.get('motivation') or {}).get('en') or '').strip().strip('"“”').strip()
            if not name or not motivation:
                continue
            for g in groups:
                if g['motivation'] == motivation:
                    g['names'].append(name)
                    break
            else:
                groups.append({'names': [name], 'motivation': motivation})
        if groups:
            out.append({'year': year, 'url': f'https://www.nobelprize.org/prizes/economic-sciences/{year}/summary/', 'groups': groups})
    return out


# ---------------------------------------------------------------- merging
def key(item):
    if item.get('doi'):
        return item['doi']
    u = urllib.parse.urlsplit(item['url'])
    q = '&'.join(x for x in u.query.split('&') if x and not x.startswith('utm_'))
    return f'{u.netloc.lower()}{u.path}?{q}'


def merge(items, days, keep):
    limit = (today() - datetime.timedelta(days=days)).isoformat()
    seen, out = set(), []
    for i in items:
        k = key(i)
        if k in seen or i['date'] < limit[:len(i['date'])]:
            continue
        seen.add(k)
        out.append(i)
    out.sort(key=lambda i: i['date'], reverse=True)
    return out[:keep]


def main(force_daily=False):
    try:
        with open(OUT, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    data.pop('items', None)                     # first version of the file, replaced by veille.SEED_NEWS
    report, reached = [], False

    fresh = []
    for feed in veille.FEEDS:
        try:
            got = read_feed(feed)
            kept = [i for i in got if relevant(i['title'], i['lang'])]
            fresh += kept
            reached = True
            report.append(f'ok   feed     {len(got):3d} read, {len(kept):2d} kept  {feed["url"]}')
        except Exception as e:                  # one bad source must not stop the others
            report.append(f'FAIL feed     {feed["url"]}  ({type(e).__name__}: {str(e)[:80]})')
    data['news'] = merge(fresh + data.get('news', []), NEWS_DAYS, KEEP_NEWS)

    if force_daily or data.get('daily') != today().isoformat():
        papers, done = [], set()
        for j in veille.JOURNALS:
            try:
                got = read_journal(j)
                papers += got
                done.add(j['name'])
                report.append(f'ok   journal  {len(got):3d}  {j["name"]}')
            except Exception as e:
                report.append(f'FAIL journal  {j["name"]}  ({type(e).__name__}: {str(e)[:80]})')
            time.sleep(2)
        papers += [p for p in data.get('papers', []) if p['source'] not in done]
        data['papers'] = merge(papers, PAPER_DAYS, KEEP_PAPERS)

        morocco, found = [], False
        for q in veille.MOROCCO_QUERIES:
            try:
                got = read_morocco(q)
                morocco += got
                found = True
                report.append(f'ok   morocco  {len(got):3d}  {q}')
            except Exception as e:
                report.append(f'FAIL morocco  {q}  ({type(e).__name__}: {str(e)[:80]})')
            time.sleep(2)
        data['morocco'] = merge(morocco + data.get('morocco', []), MOROCCO_DAYS, KEEP_MOROCCO)

        try:
            new = read_nobel()
            years = {n['year'] for n in new}
            data['nobel'] = sorted(new + [n for n in data.get('nobel', []) if n['year'] not in years], key=lambda n: -n['year'])
            report.append(f'ok   nobel    {len(new):3d} new prize(s)')
        except Exception as e:
            report.append(f'FAIL nobel    ({type(e).__name__}: {str(e)[:80]})')

        if done or found:
            data['daily'] = today().isoformat()
            reached = True

    if reached:
        data['updated'] = today().isoformat()
    for k in ('news', 'papers', 'morocco', 'nobel'):
        data.setdefault(k, [])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('\n'.join(report))
    print(f'news {len(data["news"])}, papers {len(data["papers"])}, morocco {len(data["morocco"])}, nobel {len(data["nobel"])}'
          f' -> {OUT}')


if __name__ == '__main__':
    main(force_daily='--daily' in sys.argv)
