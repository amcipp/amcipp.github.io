"""After each publication by push or by hand, tell the search engines that take part in IndexNow (Bing, Yandex, Naver,
Seznam, Yep) which pages the site has: every address in dist/sitemap.xml, in one request. Google does not take part;
it reads the sitemap through Search Console. Run by the workflow after the deploy job; prints the answer's status."""
import json, re, sys, urllib.error, urllib.parse, urllib.request
from content import SITE_URL, INDEXNOW_KEY

with open('dist/sitemap.xml', encoding='utf-8') as f:
    urls = re.findall(r'<loc>([^<]+)</loc>', f.read())
host = urllib.parse.urlparse(SITE_URL).netloc
body = json.dumps({'host': host, 'key': INDEXNOW_KEY, 'keyLocation': f'{SITE_URL}/{INDEXNOW_KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, method='POST',
                             headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print('IndexNow:', r.status, len(urls), 'addresses for', host)
except urllib.error.HTTPError as e:
    # 200 and 202 mean received. A refusal is reported but does not fail the publication.
    print('IndexNow refused:', e.code, e.read()[:300].decode('utf-8', 'replace'))
except Exception as e:
    print('IndexNow unreachable:', e)
sys.exit(0)
