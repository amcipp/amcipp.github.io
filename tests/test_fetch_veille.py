"""Offline tests of fetch_veille.py: python3 tests/test_fetch_veille.py (no network, no pytest)."""
import datetime, json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import veille, fetch_veille as fv

TODAY = datetime.date.today()
D = lambda days: (TODAY - datetime.timedelta(days=days))
RFC = lambda d: d.strftime('%a, %d %b %Y 10:00:00 +0000')

RSS = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><title>t</title>
<item><title>Évaluation des politiques publiques&nbsp;: le HCP change de statut</title><link>https://ex.ma/1?utm_source=rss</link><pubDate>{RFC(D(1))}</pubDate></item>
<item><title><![CDATA[<b>Mercato</b> : un attaquant marocain en Espagne]]></title><link>https://ex.ma/2</link><pubDate>{RFC(D(1))}</pubDate></item>
<item><title>Évaluation de l'impact environnemental du port de Nador</title><link>https://ex.ma/3</link><pubDate>{RFC(D(2))}</pubDate></item>
<item><title>L’évaluation de l’impact du programme Awrach - Le Matin</title><link>https://ex.ma/4</link><pubDate>{RFC(D(2))}</pubDate><source url="https://lematin.ma">Le Matin</source></item>
<item><title>Évaluation des programmes sociaux, sans date</title><link>https://ex.ma/5</link></item>
<item><title>Évaluation des programmes sociaux, date future</title><link>https://ex.ma/6</link><pubDate>{RFC(TODAY + datetime.timedelta(days=9))}</pubDate></item>
<item><title>Évaluation des programmes sociaux, date illisible</title><link>https://ex.ma/7</link><pubDate>mardi prochain</pubDate></item>
<item><title>Évaluation d'impact : un essai randomisé à Taroudant</title><link>https://ex.ma/8</link><dc:date>{D(3).isoformat()}T08:00:00Z</dc:date></item>
<item><title>Évaluation d'impact : lien relatif</title><link>/relatif</link><pubDate>{RFC(D(3))}</pubDate></item>
</channel></rss>'''.encode('utf-8')

RSS_AR = f'''<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>
<item><title>البرلمان يناقش تقييم السياسات العمومية في جلسة سنوية</title><link>https://ex.ma/a1</link><pubDate>{RFC(D(1))}</pubDate></item>
<item><title>المنتخب الوطني يستعد لمباراة حاسمة</title><link>https://ex.ma/a2</link><pubDate>{RFC(D(1))}</pubDate></item>
<item><title>تقييم أثر برنامج الدعم الاجتماعي المباشر</title><link>https://ex.ma/a3</link><pubDate>{RFC(D(1))}</pubDate></item>
<item><title>تقييم الأثر البيئي لمشروع ميناء</title><link>https://ex.ma/a4</link><pubDate>{RFC(D(1))}</pubDate></item>
</channel></rss>'''.encode('utf-8')

ATOM = f'''<?xml version="1.0" encoding="utf-8"?><feed xmlns="http://www.w3.org/2005/Atom"><title>t</title>
<entry><title>Randomized evaluation of cash transfers in Morocco</title><link rel="self" href="https://ex.org/self"/>
<link rel="alternate" href="https://ex.org/post"/><updated>{D(4).isoformat()}T00:00:00Z</updated></entry>
<entry><title>World Cup match report</title><link href="https://ex.org/wc"/><updated>{D(4).isoformat()}T00:00:00Z</updated></entry>
</feed>'''.encode('utf-8')

def cr_item(title, doi, created, online=None, kind='journal-article', publisher='Informa UK Limited', journal='J'):
    it = {'DOI': doi, 'title': [title], 'type': kind, 'publisher': publisher, 'container-title': [journal],
          'created': {'date-parts': [[created.year, created.month, created.day]]}}
    if online:
        it['published-online'] = {'date-parts': [online]}
    return it

CR_JOURNAL = {'message': {'items': [
    cr_item('Issue Information', '10.1/a', D(1)),
    cr_item('EVALUATION OF A PROGRAM IN CAPITALS', '10.1/b', D(1)),
    cr_item('Cash &amp; care: <i>experimental</i> evidence from Morocco', '10.1/c', D(2), [D(3).year, D(3).month, D(3).day]),
    cr_item('A later online date falls back to created', '10.1/d', D(5), [TODAY.year + 1, 1, 1]),
    cr_item('A book chapter', '10.1/e', D(2), kind='book-chapter'),
    cr_item('PROTOCOL: A review protocol', '10.1/f', D(2)),
    cr_item('French language abstracts', '10.1/g', D(2)),
]}}
CR_MOROCCO = {'message': {'items': [
    cr_item('Impact of wage subsidies in Morocco: evidence from a pilot', '10.2/a', D(10), publisher='Wiley'),
    cr_item('Impact of wage subsidies in Morocco: a predatory copy', '10.2/b', D(10), publisher='Some Unknown Press'),
    cr_item('Impact of political discourse in Morocco', '10.2/c', D(10), publisher='Elsevier BV'),
    cr_item('Wage subsidies in Tunisia: an evaluation', '10.2/d', D(10), publisher='Elsevier BV'),
    cr_item('Évaluation du programme Tayssir au Maroc', '10.2/e', D(10), publisher='Elsevier BV'),
]}}
NOBEL_JSON = {'nobelPrizes': [{'awardYear': str(max(n['year'] for n in veille.NOBEL) + 1), 'category': {'en': 'Economic Sciences'},
    'laureates': [{'knownName': {'en': 'A. One'}, 'motivation': {'en': '"for causal methods"'}},
                  {'fullName': {'en': 'B. Two'}, 'motivation': {'en': '“for causal methods”'}},
                  {'knownName': {'en': 'C. Three'}, 'motivation': {'en': 'for field experiments'}}]},
    {'awardYear': str(max(n['year'] for n in veille.NOBEL)), 'laureates': []}]}

ROUTES = {'https://feed.fr/': RSS, 'https://feed.ar/': RSS_AR, 'https://feed.atom/': ATOM}

def fake_get(url, tries=2):
    if url in ROUTES:
        return ROUTES[url]
    if url.startswith('https://broken.example/'):
        raise OSError('connection refused')
    if url.startswith('https://api.crossref.org/journals/'):
        return json.dumps(CR_JOURNAL).encode()
    if url.startswith('https://api.crossref.org/works'):
        return json.dumps(CR_MOROCCO).encode()
    if url.startswith('https://api.nobelprize.org/'):
        return json.dumps(NOBEL_JSON).encode()
    raise AssertionError('unexpected URL ' + url)

failures = []
def check(cond, label):
    print(('ok   ' if cond else 'FAIL ') + label)
    if not cond:
        failures.append(label)

fv.get = fake_get
fv.time.sleep = lambda s: None

# feeds and the keyword filter
fr = fv.read_feed({'source': 'X', 'lang': 'fr', 'url': 'https://feed.fr/'})
titles = [i['title'] for i in fr]
check('Évaluation des programmes sociaux, sans date' not in titles, 'item without a date is dropped')
check(not any('future' in t for t in titles), 'item dated in the future is dropped')
check(not any('illisible' in t for t in titles), 'item with an unreadable date is dropped')
check(not any('relatif' in t for t in titles), 'item with a relative link is dropped')
check('L’évaluation de l’impact du programme Awrach' in titles, 'Google-style " - Source" suffix removed when <source> is present')
check('Mercato : un attaquant marocain en Espagne' in titles, 'CDATA and tags cleaned')
check('Évaluation des politiques publiques : le HCP change de statut' in titles, 'HTML entity &nbsp; parsed (then spaces collapsed)')
kept = [i['title'] for i in fr if fv.relevant(i['title'], 'fr')]
check(len(kept) == 3 and not any('Mercato' in t or 'environnemental' in t for t in kept), f'French filter keeps 3 relevant titles: {kept}')
ar = [i['title'] for i in fv.read_feed({'source': 'Y', 'lang': 'ar', 'url': 'https://feed.ar/'}) if fv.relevant(i['title'], 'ar')]
check(len(ar) == 2 and not any('المنتخب' in t or 'البيئي' in t for t in ar), f'Arabic filter keeps 2 relevant titles: {ar}')
at = fv.read_feed({'source': 'Z', 'lang': 'en', 'url': 'https://feed.atom/'})
check(at[0]['url'] == 'https://ex.org/post', 'Atom: rel="alternate" link chosen over rel="self"')
check([i['title'] for i in at if fv.relevant(i['title'], 'en')] == ['Randomized evaluation of cash transfers in Morocco'], 'English filter')

# Crossref
papers = fv.read_journal({'name': 'J', 'issn': '0000-0000'})
dois = [p['doi'] for p in papers]
check(dois == ['10.1/c', '10.1/d'], f'non-articles, capitals, chapters, protocols and abstracts dropped: {dois}')
check(papers[0]['title'] == 'Cash & care: experimental evidence from Morocco', 'entities and tags removed from a Crossref title')
check(papers[0]['date'] == D(3).isoformat() and papers[1]['date'] == D(5).isoformat(), 'online date used, a future one falls back to created')
mor = fv.read_morocco('q')
check([p['doi'] for p in mor] == ['10.2/a', '10.2/e'], f'Morocco: name, marker, topic and publisher rules: {[p["doi"] for p in mor]}')
check(mor[1]['lang'] == 'fr' and mor[0]['lang'] == 'en', 'language of a title guessed from its words')

# Nobel
nob = fv.read_nobel()
check(len(nob) == 1 and nob[0]['groups'] == [{'names': ['A. One', 'B. Two'], 'motivation': 'for causal methods'},
                                              {'names': ['C. Three'], 'motivation': 'for field experiments'}],
      f'Nobel: new prize only, laureates grouped by motivation, quotes stripped: {nob}')

# merge
items = [{'title': 'a', 'url': 'https://ex.ma/1?utm_source=x', 'date': D(1).isoformat()},
         {'title': 'a', 'url': 'https://ex.ma/1', 'date': D(1).isoformat()},
         {'title': 'old', 'url': 'https://ex.ma/old', 'date': D(400).isoformat()},
         {'title': 'month', 'url': 'https://ex.ma/m', 'date': D(40).isoformat()[:7]}]
m = fv.merge(items, 365, 10)
check([i['title'] for i in m] == ['a', 'month'], f'merge: tracking parameters ignored, old items dropped, YYYY-MM kept: {[i["title"] for i in m]}')

# whole run: one broken feed, the rest still saved
tmp = tempfile.mkdtemp()
fv.OUT = os.path.join(tmp, 'veille.json')
json.dump({'updated': '2020-01-01', 'items': [{'x': 1}], 'news': [{'title': 'kept', 'url': 'https://ex.ma/k', 'date': D(30).isoformat(), 'source': 's', 'lang': 'fr'}]},
          open(fv.OUT, 'w'))
veille.FEEDS = [{'source': 'X', 'lang': 'fr', 'url': 'https://feed.fr/'}, {'source': 'B', 'lang': 'fr', 'url': 'https://broken.example/feed'}]
fv.main()
out = json.load(open(fv.OUT))
check('items' not in out and out['updated'] == TODAY.isoformat() and out['daily'] == TODAY.isoformat(), 'run: dates set, first-version key removed')
check(any(n['title'] == 'kept' for n in out['news']) and len(out['news']) == 4, f'run: earlier news kept and new ones added ({len(out["news"])})')
check(len(out['nobel']) == 1 and len(out['morocco']) == 2 and len(out['papers']) == 2, 'run: papers, Morocco studies and Nobel saved')
fv.get = lambda url, tries=2: (_ for _ in ()).throw(OSError('offline'))
json.dump(dict(out, updated='2020-01-01', daily='2020-01-01'), open(fv.OUT, 'w'))
fv.main()
off = json.load(open(fv.OUT))
check(off['updated'] == '2020-01-01' and off['papers'] == out['papers'] and off['news'] == out['news'],
      'offline run: nothing lost, "updated" not advanced when no source answered')

print(f'\n{len(failures)} failure(s)')
sys.exit(1 if failures else 0)
