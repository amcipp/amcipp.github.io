# AMCIPP website

Source of the website of the Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP), in French, Arabic and English.

`build.py` turns these files into static pages. On GitHub, the workflow in `.github/workflows/update.yml` runs it and publishes the result with GitHub Pages: on every change to the files, and every hour when the evaluation watch has something new.

## Where to change what

| File | What it holds |
|---|---|
| `content.py` | Contact address, navigation, home page texts, the association's own news (`NEWS`) and events (`EVENTS`) |
| `pages.py` | The text of every inner page, in three languages, and the menu's rubrics (`RUBRICS`) and sub-navigation rows (`SUBNAVS`) |
| `veille.py` | The evaluation watch: Nobel prizes, founders, Moroccan reforms, hand-picked news, and the sources read automatically |
| `blog.py` | The News page (Actualités): each post's text in three languages, its photograph, its sources; photographs from Wikimedia Commons with author and licence. A post shows only once its photograph is in `static/img/blog/` |
| `indexnow.py` | After each publication by push or by hand, tells the search engines that take part in IndexNow (Bing, Yandex, Naver, Seznam, Yep) every address in the sitemap. The build also writes `sitemap.xml` (each page with its other languages), `robots.txt` and the key file |
| `static/` | Style sheet, script, fonts and pictures |
| `data/veille.json` | What the automatic reader last found. Written by `fetch_veille.py`; do not edit by hand |

To change a text on GitHub: open the file, click the pencil icon, edit, then click **Commit changes**. The site is rebuilt and online again about two minutes later (see the **Actions** tab).

Texts marked `'review': True` in `pages.py` show a note saying they await the board's approval. Delete that line once the text is approved. The president's word carries its own `'review'` line.

## The automatic watch

`fetch_veille.py` runs every hour. It reads the Hespress feeds (French, Arabic, English) and keeps only headlines about evaluation. Once a day it also asks Crossref for the newest articles of eight evaluation journals and for studies on Morocco, and asks the Nobel Prize database whether a new prize in economic sciences has been announced. When a source does not answer, what was found before is kept.

GitHub pauses scheduled jobs in a public repository after 60 days without activity. The daily update keeps the repository active; if GitHub ever sends an email saying the job was paused, open **Actions**, choose **Update and publish the site** and click **Enable workflow**.

## Checks

```
python tests/test_fetch_veille.py   # offline tests of the reader
python build.py                     # builds the site into dist/
```

Fonts: Source Sans 3 (French and English pages), IBM Plex Sans Arabic and IBM Plex Sans (Arabic pages), under the SIL Open Font License 1.1.
