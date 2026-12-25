# The association's scientific journal: its own pages inside the site (masthead, sub-navigation, issues, articles).
# Name settled by consensus in December 2026 (M. Laarabi, 25 Dec 2026); it replaces the title adopted on 28 Nov 2026.
# The journal has no ISSN yet: none is shown anywhere until the BNRM assigns one (set ISSN then).
# Text is drawn from the statutes (art. 4), the internal rules (art. 24, 49, 51, 52) and the pages already approved;
# the editorial charter, guidelines for authors and policies are written for the bureau's vote and appear here only
# once adopted (CHARTER).

NAME = 'Applied Economics and Policy Evaluation Review'
ISSN = ''              # e-ISSN, once assigned by the BNRM
COVER = ('issue-cover.png', 1200, 1600)   # the inaugural issue's cover in the manner of the old society journals, tools/make_issue_cover.py

# Issues, newest first, and their articles. While ISSUES is empty the pages show the first issue as in preparation.
# An issue:   {'volume': 1, 'number': 1, 'date': '2027-06', 'articles': ['slug', ...]}
# An article: ARTICLES['slug'] = {'lang': 'en', 'type': 'research', 'title': '...', 'authors': [('Name', 'Affiliation', 'ORCID or empty')],
#             'abstract': '...', 'jel': ['C21', 'O12'], 'keywords': ['...'], 'pages': (1, 28), 'doi': '', 'pdf': 'file.pdf' (static/journal/),
#             'data': 'https://... or empty', 'received': 'YYYY-MM-DD', 'accepted': 'YYYY-MM-DD', 'published': 'YYYY-MM-DD'}
ISSUES = []
ARTICLES = {}

# The issue in preparation, shown on the journal home and the issues page while ISSUES is empty: its cover and the
# themes the president proposed (24 Dec 2026), labelled as themes, since no article is accepted yet.
FORTHCOMING = {
 'volume': 1, 'number': 1,
 'label': {'fr': 'Volume 1, numéro 1, numéro inaugural', 'ar': 'المجلد 1، العدد 1، العدد الافتتاحي', 'en': 'Volume 1, issue 1, inaugural issue'},
 'status': {'fr': 'En préparation', 'ar': 'قيد الإعداد', 'en': 'In preparation'},
 'title': {'fr': 'L’avenir des politiques fondées sur les preuves', 'ar': 'مستقبل السياسات المبنية على الأدلة', 'en': 'The Future of Evidence-Based Policymaking'},
 'themes_h': {'fr': 'Thèmes du numéro', 'ar': 'محاور العدد', 'en': 'Themes of the issue'},
 'themes': {
  'fr': [('Résilience macroéconomique et réformes structurelles', 'Évaluer les instruments de politique d’après-crise et l’intégration aux marchés mondiaux'),
         ('Évaluation des politiques publiques fondée sur les preuves', 'Des cadres empiriques rigoureux pour mesurer l’impact économique et social'),
         ('Éclairages fondés sur les données pour les économies émergentes', 'Comment une intervention budgétaire ciblée favorise un développement équitable de long terme'),
         ('Rapport : modélisation économétrique et réforme de la régulation', '')],
  'ar': [('الصمود الاقتصادي الكلي والإصلاحات الهيكلية', 'تقييم أدوات السياسات في مرحلة ما بعد الأزمات والاندماج في الأسواق العالمية'),
         ('تقييم السياسات العمومية المبني على الأدلة', 'أطر تجريبية صارمة لقياس الأثر الاقتصادي والاجتماعي'),
         ('رؤى مستندة إلى البيانات للاقتصادات الصاعدة', 'كيف يدفع التدخل الموازناتي الموجَّه تنمية منصفة على المدى الطويل'),
         ('تقرير: النمذجة الاقتصادية القياسية وإصلاح التنظيم', '')],
  'en': [('Macroeconomic resilience and structural reforms', 'Evaluating post-crisis policy instruments and global market integration'),
         ('Evidence-based public policy evaluation', 'Rigorous empirical frameworks for measuring economic and social impact'),
         ('Data-driven insights for emerging economies', 'How targeted fiscal intervention drives long-term equitable development'),
         ('Report: econometric modelling and regulatory reform', '')]},
}

# The adopted editorial charter: {'fr': [sections], 'ar': [...], 'en': [...]}, same shape as page sections. None until the vote.
CHARTER = None

KEYS = ['revue', 'revue-apropos', 'revue-numeros', 'revue-comite', 'revue-auteurs', 'revue-politiques']

UI = {
 'fr': {'kicker': 'Revue scientifique de l’AMCIPP', 'status': 'Volume 1 en préparation', 'aria': 'Pages de la revue',
        'cover_alt': 'Couverture de la revue Applied Economics and Policy Evaluation Review, publiée par l’AMCIPP',
        'nav': {'revue': 'La revue', 'revue-apropos': 'À propos', 'revue-numeros': 'Numéros', 'revue-comite': 'Comité de rédaction',
                'revue-auteurs': 'Auteurs', 'revue-politiques': 'Politiques éditoriales'},
        'issue': 'Volume {v}, numéro {n}', 'pages': 'p. {a}-{b}', 'current': 'Dernier numéro', 'toc': 'Sommaire',
        'received': 'Reçu le', 'accepted': 'Accepté le', 'published': 'Publié le', 'pdf': 'Lire l’article (PDF)', 'data': 'Données et code',
        'cite': 'Citer l’article', 'abstract': 'Résumé', 'jel': 'Codes JEL', 'keywords': 'Mots-clés', 'doi': 'DOI',
        'type': {'research': 'Article de recherche', 'note': 'Note de recherche', 'replication': 'Réplication'}},
 'ar': {'kicker': 'المجلة العلمية للجمعية', 'status': 'المجلد الأول قيد الإعداد', 'aria': 'صفحات المجلة',
        'cover_alt': 'غلاف مجلة Applied Economics and Policy Evaluation Review الصادرة عن الجمعية',
        'nav': {'revue': 'المجلة', 'revue-apropos': 'تقديم', 'revue-numeros': 'الأعداد', 'revue-comite': 'هيئة التحرير',
                'revue-auteurs': 'المؤلفون', 'revue-politiques': 'السياسات التحريرية'},
        'issue': 'المجلد {v}، العدد {n}', 'pages': 'ص. {a}-{b}', 'current': 'آخر عدد', 'toc': 'المحتويات',
        'received': 'تاريخ الاستلام', 'accepted': 'تاريخ القبول', 'published': 'تاريخ النشر', 'pdf': 'قراءة المقال (PDF)', 'data': 'المعطيات والشفرة',
        'cite': 'الاستشهاد بالمقال', 'abstract': 'الملخص', 'jel': 'رموز JEL', 'keywords': 'الكلمات المفتاحية', 'doi': 'DOI',
        'type': {'research': 'مقال بحثي', 'note': 'مذكرة بحثية', 'replication': 'إعادة إنتاج'}},
 'en': {'kicker': 'AMCIPP’s scientific journal', 'status': 'Volume 1 in preparation', 'aria': 'Journal pages',
        'cover_alt': 'Cover of Applied Economics and Policy Evaluation Review, published by AMCIPP',
        'nav': {'revue': 'Journal home', 'revue-apropos': 'About', 'revue-numeros': 'Issues', 'revue-comite': 'Editorial board',
                'revue-auteurs': 'For authors', 'revue-politiques': 'Policies'},
        'issue': 'Volume {v}, issue {n}', 'pages': 'pp. {a}-{b}', 'current': 'Latest issue', 'toc': 'Contents',
        'received': 'Received', 'accepted': 'Accepted', 'published': 'Published', 'pdf': 'Read the article (PDF)', 'data': 'Data and code',
        'cite': 'Cite this article', 'abstract': 'Abstract', 'jel': 'JEL codes', 'keywords': 'Keywords', 'doi': 'DOI',
        'type': {'research': 'Research article', 'note': 'Research note', 'replication': 'Replication'}},
}

_N = f'<i lang="en">{NAME}</i>'
_NA = f'<i lang="en" dir="ltr">{NAME}</i>'

# The association's rules that already govern its publications (internal rules adopted on 28 Nov 2026).
_RULES = {
 'fr': [
    ('pairs', 'Relecture par les pairs', 'Le conseil scientifique et d’éthique organise la relecture des livrables par les pairs (règlement intérieur, article 24). Il valide les publications faites au nom de l’association, ou à défaut un comité désigné par le président (article 52).'),
    ('resultats', 'Résultats non concluants', 'L’association encourage la publication des résultats, y compris non concluants, afin de limiter les biais de publication (article 52).'),
    ('integrite', 'Intégrité', 'La fabrication ou la falsification de données, le plagiat et la manipulation de résultats constituent des fautes graves (article 49).'),
    ('replication', 'Réplication', 'Les données anonymisées et le code des projets sont archivés pendant au moins cinq ans après leur clôture et peuvent être partagés à des fins de réplication lorsque le contrat le permet (article 51).'),
    ('auteurs', 'Auteurs', 'L’ordre des auteurs reflète la contribution scientifique effective de chacun (article 52).'),
    ('interets', 'Conflits d’intérêts', 'Le conseil scientifique et d’éthique instruit les déclarations de conflit d’intérêts (article 24).')],
 'ar': [
    ('pairs', 'التحكيم العلمي', 'ينظم المجلس العلمي والأخلاقي تحكيم الأعمال المنجزة من طرف النظراء (النظام الداخلي، المادة 24)، ويصادق على المنشورات الصادرة باسم الجمعية، وإلا تولت ذلك لجنة خاصة يعيّنها الرئيس (المادة 52).'),
    ('resultats', 'النتائج غير الحاسمة', 'تشجع الجمعية نشر النتائج، بما فيها النتائج غير الحاسمة، للحد من تحيز النشر (المادة 52).'),
    ('integrite', 'النزاهة العلمية', 'تُعتبر أخطاءً جسيمة اختلاقُ المعطيات أو تزويرها، والسرقة العلمية، والتلاعب بالنتائج (المادة 49).'),
    ('replication', 'إعادة الإنتاج', 'تُحفظ المعطيات مجهولة الهوية وشفرة البرمجة الخاصة بالمشاريع خمس سنوات على الأقل بعد اختتامها، ويمكن تقاسمها لأغراض إعادة الإنتاج إذا سمح العقد بذلك (المادة 51).'),
    ('auteurs', 'المؤلفون', 'يعكس ترتيب المؤلفين المساهمة العلمية الفعلية لكل منهم (المادة 52).'),
    ('interets', 'تضارب المصالح', 'يدرس المجلس العلمي والأخلاقي التصريحات بتضارب المصالح (المادة 24).')],
 'en': [
    ('pairs', 'Peer review', 'The scientific and ethics council organises peer review of deliverables (internal rules, article 24). It approves publications issued in the association’s name, or failing that an ad hoc committee appointed by the president does (article 52).'),
    ('resultats', 'Inconclusive results', 'The association encourages the publication of results, inconclusive ones included, to limit publication bias (article 52).'),
    ('integrite', 'Integrity', 'Fabricating or falsifying data, plagiarism and manipulating results are serious misconduct (article 49).'),
    ('replication', 'Replication', 'Anonymised data and project code are archived for at least five years after the project closes and may be shared for replication where the contract allows (article 51).'),
    ('auteurs', 'Authorship', 'The order of authors reflects each author’s actual scientific contribution (article 52).'),
    ('interets', 'Conflicts of interest', 'The scientific and ethics council examines declarations of conflicts of interest (article 24).')],
}


def pages(domains):
    """The journal's pages, in the shape of pages.P entries ('journal': True gives them the journal's masthead)."""
    J = {}
    J['revue'] = {
     'fr': {'label': 'Revue', 'title': NAME, 'journal': True, 'review': True, 'dek': 'La revue scientifique de l’AMCIPP prépare son premier numéro.', 'sections': [
      {'id': 'numero', 'h2': 'Premier numéro', 'current': True,
       'soon': {'kind': 'text', 'lead': 'Le premier numéro de la revue est en préparation.', 'more': 'Son appel à articles sera publié dans les pages de la revue et annoncé dans la rubrique Actualités.'}},
      {'id': 'projet', 'h2': 'La revue', 'paras': [
        f'{_N} est la revue scientifique de l’AMCIPP. Elle publiera des recherches en économie appliquée et en évaluation des politiques publiques et des programmes de développement.',
        'Elle servira la mission de l’association : promouvoir et valoriser la recherche en économie du développement et en évaluation d’impact, et diffuser la culture des politiques fondées sur les preuves.'],
       'more': ('revue-apropos', 'À propos de la revue')},
      {'id': 'explorer', 'h2': 'Dans la revue', 'index': KEYS[1:]},
     ]},
     'ar': {'label': 'المجلة', 'title': NAME, 'journal': True, 'review': True, 'dek': 'المجلة العلمية للجمعية تُعدّ عددها الأول.', 'sections': [
      {'id': 'numero', 'h2': 'العدد الأول', 'current': True,
       'soon': {'kind': 'text', 'lead': 'العدد الأول من المجلة قيد الإعداد.', 'more': 'ستُنشر الدعوة إلى تقديم المقالات في صفحات المجلة، ويُعلن عنها في ركن المستجدات.'}},
      {'id': 'projet', 'h2': 'المجلة', 'paras': [
        f'{_NA} هي المجلة العلمية للجمعية، وستنشر بحوثًا في الاقتصاد التطبيقي وفي تقييم السياسات العمومية وبرامج التنمية.',
        'وستخدم رسالة الجمعية: النهوض بالبحث في اقتصاد التنمية وتقييم الأثر وتثمينه، ونشر ثقافة السياسات المبنية على الأدلة.'],
       'more': ('revue-apropos', 'تقديم المجلة')},
      {'id': 'explorer', 'h2': 'في المجلة', 'index': KEYS[1:]},
     ]},
     'en': {'label': 'Journal', 'title': NAME, 'journal': True, 'review': True, 'dek': 'AMCIPP’s scientific journal is preparing its first issue.', 'sections': [
      {'id': 'numero', 'h2': 'First issue', 'current': True,
       'soon': {'kind': 'text', 'lead': 'The journal’s first issue is in preparation.', 'more': 'Its call for papers will be posted in the journal’s pages and announced on the News page.'}},
      {'id': 'projet', 'h2': 'The journal', 'paras': [
        f'{_N} is AMCIPP’s scientific journal. It will publish research in applied economics and in the evaluation of public policies and development programmes.',
        'It will serve the association’s mission: to promote research in development economics and impact evaluation, and to spread a culture of evidence-based policy.'],
       'more': ('revue-apropos', 'About the journal')},
      {'id': 'explorer', 'h2': 'In the journal', 'index': KEYS[1:]},
     ]},
    }
    J['revue-apropos'] = {
     'fr': {'label': 'Revue', 'title': 'À propos de la revue', 'journal': True, 'review': True, 'dek': 'L’objet de la revue, son champ et son éditeur.', 'sections': [
      {'id': 'objet', 'h2': 'Objet', 'paras': [
        f'{_N} publiera des travaux de recherche originaux en économie appliquée et en évaluation des politiques publiques et des programmes de développement.',
        'Elle servira la mission de l’association : promouvoir et valoriser la recherche en économie du développement et en évaluation d’impact, et diffuser la culture des politiques fondées sur les preuves. Son nom a été arrêté en décembre 2026.']},
      {'id': 'champ', 'h2': 'Champ', 'paras': [
        'Les domaines envisagés sont ceux des six commissions sectorielles de l’association, avec toutes les méthodes de l’évaluation d’impact.'],
       'links': domains},
      {'id': 'editeur', 'h2': 'Éditeur', 'paras': [
        'La revue est éditée par l’Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP), fondée à Rabat en 2025. Les statuts de l’association prévoient la publication de certains travaux universitaires, d’études, de rapports et de périodiques (article 4).'],
       'more': ('apropos', 'L’association')},
      {'id': 'contact', 'h2': 'Contact', 'paras': ['Les questions sur la revue sont à adresser à {email}.']},
     ]},
     'ar': {'label': 'المجلة', 'title': 'تقديم المجلة', 'journal': True, 'review': True, 'dek': 'موضوع المجلة ومجالها والجهة التي تصدرها.', 'sections': [
      {'id': 'objet', 'h2': 'الموضوع', 'paras': [
        f'ستنشر {_NA} أعمالًا بحثية أصيلة في الاقتصاد التطبيقي وفي تقييم السياسات العمومية وبرامج التنمية.',
        'وستخدم رسالة الجمعية: النهوض بالبحث في اقتصاد التنمية وتقييم الأثر وتثمينه، ونشر ثقافة السياسات المبنية على الأدلة. وقد استقر اسمها في دجنبر 2026.']},
      {'id': 'champ', 'h2': 'المجال', 'paras': [
        'المجالات المتوخاة هي مجالات اللجان القطاعية الست للجمعية، مع كل مناهج تقييم الأثر.'],
       'links': domains},
      {'id': 'editeur', 'h2': 'الناشر', 'paras': [
        'تصدر المجلة عن الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية (AMCIPP)، التي تأسست بالرباط سنة 2025. وينص القانون الأساسي للجمعية على نشر بعض البحوث والدراسات الجامعية والتقارير والدوريات (المادة 4).'],
       'more': ('apropos', 'الجمعية')},
      {'id': 'contact', 'h2': 'الاتصال', 'paras': ['تُوجَّه الأسئلة المتعلقة بالمجلة إلى العنوان {email}.']},
     ]},
     'en': {'label': 'Journal', 'title': 'About the journal', 'journal': True, 'review': True, 'dek': 'The journal’s aims, its scope and its publisher.', 'sections': [
      {'id': 'objet', 'h2': 'Aims', 'paras': [
        f'{_N} will publish original research in applied economics and in the evaluation of public policies and development programmes.',
        'It will serve the association’s mission: to promote research in development economics and impact evaluation, and to spread a culture of evidence-based policy. Its name was settled in December 2026.']},
      {'id': 'champ', 'h2': 'Scope', 'paras': [
        'The fields under consideration are those of the association’s six sectoral committees, with every method of impact evaluation.'],
       'links': domains},
      {'id': 'editeur', 'h2': 'Publisher', 'paras': [
        'The journal is published by the Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes (AMCIPP), founded in Rabat in 2025. The association’s statutes provide for the publication of selected academic work, studies, reports and periodicals (article 4).'],
       'more': ('apropos', 'The association')},
      {'id': 'contact', 'h2': 'Contact', 'paras': ['Questions about the journal can be sent to {email}.']},
     ]},
    }
    J['revue-numeros'] = {
     'fr': {'label': 'Revue', 'title': 'Numéros', 'journal': True, 'dek': 'Tous les numéros de la revue et leurs articles.', 'sections': [
      {'id': 'volume-1', 'h2': 'Volume 1', 'issues': True, 'soon': {'kind': 'list', 'lead': 'Le premier numéro est en préparation. Ses articles paraîtront sur cette page.'}}]},
     'ar': {'label': 'المجلة', 'title': 'الأعداد', 'journal': True, 'dek': 'كل أعداد المجلة ومقالاتها.', 'sections': [
      {'id': 'volume-1', 'h2': 'المجلد الأول', 'issues': True, 'soon': {'kind': 'list', 'lead': 'العدد الأول قيد الإعداد، وستُنشر مقالاته في هذه الصفحة.'}}]},
     'en': {'label': 'Journal', 'title': 'Issues', 'journal': True, 'dek': 'Every issue of the journal and its articles.', 'sections': [
      {'id': 'volume-1', 'h2': 'Volume 1', 'issues': True, 'soon': {'kind': 'list', 'lead': 'The first issue is in preparation. Its articles will appear on this page.'}}]},
    }
    J['revue-comite'] = {
     'fr': {'label': 'Revue', 'title': 'Comité de rédaction', 'journal': True, 'dek': 'Les chercheurs qui conduisent la revue et la relecture de ses articles.', 'sections': [
      {'id': 'composition', 'h2': 'Composition', 'soon': {'kind': 'list', 'lead': 'La composition du comité de rédaction sera publiée sur cette page.'}}]},
     'ar': {'label': 'المجلة', 'title': 'هيئة التحرير', 'journal': True, 'dek': 'الباحثون الذين يسيّرون المجلة ويشرفون على تحكيم مقالاتها.', 'sections': [
      {'id': 'composition', 'h2': 'التركيبة', 'soon': {'kind': 'list', 'lead': 'ستُنشر تركيبة هيئة التحرير في هذه الصفحة.'}}]},
     'en': {'label': 'Journal', 'title': 'Editorial board', 'journal': True, 'dek': 'The researchers who run the journal and the review of its articles.', 'sections': [
      {'id': 'composition', 'h2': 'Members', 'soon': {'kind': 'list', 'lead': 'The composition of the editorial board will be published on this page.'}}]},
    }
    J['revue-auteurs'] = {
     'fr': {'label': 'Revue', 'title': 'Information aux auteurs', 'journal': True, 'dek': 'Soumettre un article à la revue.', 'sections': [
      {'id': 'soumettre', 'h2': 'Soumettre un article',
       'soon': {'kind': 'text', 'lead': 'Les soumissions ne sont pas encore ouvertes.', 'more': 'Elles ouvriront avec l’appel à articles du premier numéro, annoncé dans la rubrique Actualités. Les consignes aux auteurs seront publiées sur cette page.'},
       'more': ('actualites', 'Toutes les actualités')}]},
     'ar': {'label': 'المجلة', 'title': 'معلومات للمؤلفين', 'journal': True, 'dek': 'تقديم مقال إلى المجلة.', 'sections': [
      {'id': 'soumettre', 'h2': 'تقديم مقال',
       'soon': {'kind': 'text', 'lead': 'لم يُفتح بعدُ باب تقديم المقالات.', 'more': 'سيُفتح مع الدعوة إلى تقديم المقالات للعدد الأول، التي سيُعلن عنها في ركن المستجدات، وستُنشر توجيهات المؤلفين في هذه الصفحة.'},
       'more': ('actualites', 'كل المستجدات')}]},
     'en': {'label': 'Journal', 'title': 'Information for authors', 'journal': True, 'dek': 'Submitting an article to the journal.', 'sections': [
      {'id': 'soumettre', 'h2': 'Submitting an article',
       'soon': {'kind': 'text', 'lead': 'Submissions are not open yet.', 'more': 'They will open with the call for papers for the first issue, announced on the News page. Guidelines for authors will be posted on this page.'},
       'more': ('actualites', 'All news')}]},
    }
    J['revue-politiques'] = {
     'fr': {'label': 'Revue', 'title': 'Politiques éditoriales', 'journal': True, 'dek': 'Les règles de relecture, d’intégrité et de publication de la revue.', 'sections': [
      {'id': 'charte', 'h2': 'Charte éditoriale', 'charter': True,
       'soon': {'kind': 'text', 'lead': 'La charte éditoriale de la revue sera publiée sur cette page après son adoption par le bureau.'}},
      {'id': 'regles', 'h2': 'Règles déjà en vigueur', 'paras': ['Ces règles encadrent déjà les publications de l’association.'], 'items': _RULES['fr']}]},
     'ar': {'label': 'المجلة', 'title': 'السياسات التحريرية', 'journal': True, 'dek': 'قواعد التحكيم والنزاهة والنشر في المجلة.', 'sections': [
      {'id': 'charte', 'h2': 'الميثاق التحريري', 'charter': True,
       'soon': {'kind': 'text', 'lead': 'سيُنشر الميثاق التحريري للمجلة في هذه الصفحة بعد أن يصادق عليه المكتب.'}},
      {'id': 'regles', 'h2': 'القواعد المعمول بها', 'paras': ['تؤطر هذه القواعد منشورات الجمعية منذ الآن.'], 'items': _RULES['ar']}]},
     'en': {'label': 'Journal', 'title': 'Editorial policies', 'journal': True, 'dek': 'The journal’s rules on review, integrity and publication.', 'sections': [
      {'id': 'charte', 'h2': 'Editorial charter', 'charter': True,
       'soon': {'kind': 'text', 'lead': 'The journal’s editorial charter will be published on this page once the bureau adopts it.'}},
      {'id': 'regles', 'h2': 'Rules already in force', 'paras': ['These rules already govern the association’s publications.'], 'items': _RULES['en']}]},
    }
    return J


# One line on each page, for the journal home's index and the menu.
BLURB = {
 'revue-apropos': {'fr': 'L’objet de la revue, son champ et son éditeur.', 'ar': 'موضوع المجلة ومجالها والجهة التي تصدرها.', 'en': 'The journal’s aims, its scope and its publisher.'},
 'revue-numeros': {'fr': 'Les numéros parus et leurs articles.', 'ar': 'الأعداد الصادرة ومقالاتها.', 'en': 'Published issues and their articles.'},
 'revue-comite': {'fr': 'Les chercheurs qui conduisent la revue.', 'ar': 'الباحثون الذين يسيّرون المجلة.', 'en': 'The researchers who run the journal.'},
 'revue-auteurs': {'fr': 'Soumettre un article et préparer son manuscrit.', 'ar': 'تقديم مقال وإعداد مخطوطته.', 'en': 'Submitting an article and preparing the manuscript.'},
 'revue-politiques': {'fr': 'Relecture par les pairs, intégrité, réplication.', 'ar': 'التحكيم العلمي والنزاهة وإعادة الإنتاج.', 'en': 'Peer review, integrity and replication.'},
}
