# Content of the "Veille" page. Every fact in NOBEL, FOUNDERS, REFORMS and SEED_NEWS was checked against the source
# it links to (see research/veille_verified.md). The rest of this file configures fetch_veille.py, which refreshes
# data/veille.json on GitHub: news feeds every hour, journals and the Nobel prize once a day.

NOBEL = [
 {'year': 2026, 'url': 'https://www.nobelprize.org/prizes/economic-sciences/2026/summary/',
  'fr': 'Robert E. Hall et Michael Woodford, pour les fondements microéconomiques de la stabilisation macroéconomique.',
  'ar': 'روبرت إي. هول ومايكل وودفورد، عن أسس الاقتصاد الجزئي لتحقيق الاستقرار الاقتصادي الكلي.',
  'en': 'Robert E. Hall and Michael Woodford, “for microeconomic foundations of macroeconomic stabilisation”.'},
 {'year': 2024, 'url': 'https://www.nobelprize.org/prizes/economic-sciences/2024/summary/',
  'fr': 'Daron Acemoglu, Simon Johnson et James A. Robinson, pour leurs travaux sur la formation des institutions et leur effet sur la prospérité.',
  'ar': 'دارون عجم أوغلو وسايمون جونسون وجيمس أ. روبنسون، عن دراساتهم حول كيفية تشكّل المؤسسات وأثرها في الازدهار.',
  'en': 'Daron Acemoglu, Simon Johnson and James A. Robinson, “for studies of how institutions are formed and affect prosperity”.'},
 {'year': 2021, 'url': 'https://www.nobelprize.org/prizes/economic-sciences/2021/summary/',
  'fr': 'David Card, pour ses contributions empiriques à l’économie du travail, ainsi que Joshua D. Angrist et Guido W. Imbens, pour leurs contributions méthodologiques à l’analyse des relations causales.',
  'ar': 'ديفيد كارد عن إسهاماته التجريبية في اقتصاد العمل، وجوشوا د. أنغريست وغيدو و. إمبنز عن إسهاماتهما المنهجية في تحليل العلاقات السببية.',
  'en': 'David Card, “for his empirical contributions to labour economics”, and Joshua D. Angrist and Guido W. Imbens, “for their methodological contributions to the analysis of causal relationships”.'},
 {'year': 2019, 'url': 'https://www.nobelprize.org/prizes/economic-sciences/2019/summary/',
  'fr': 'Abhijit Banerjee, Esther Duflo et Michael Kremer, pour leur approche expérimentale de la lutte contre la pauvreté dans le monde.',
  'ar': 'أبهيجيت بانيرجي وإستير دوفلو ومايكل كريمر، عن مقاربتهم التجريبية في مكافحة الفقر في العالم.',
  'en': 'Abhijit Banerjee, Esther Duflo and Michael Kremer, “for their experimental approach to alleviating global poverty”.'},
 {'year': 2015, 'url': 'https://www.nobelprize.org/prizes/economic-sciences/2015/summary/',
  'fr': 'Angus Deaton, pour son analyse de la consommation, de la pauvreté et du bien-être.',
  'ar': 'أنغوس ديتون، عن تحليله للاستهلاك والفقر والرفاه.',
  'en': 'Angus Deaton, “for his analysis of consumption, poverty, and welfare”.'},
 {'year': 2000, 'url': 'https://www.nobelprize.org/prizes/economic-sciences/2000/summary/',
  'fr': 'James J. Heckman, pour le développement de la théorie et des méthodes d’analyse des échantillons sélectifs, et Daniel L. McFadden, pour le développement de la théorie et des méthodes d’analyse des choix discrets.',
  'ar': 'جيمس ج. هيكمان عن تطويره نظرية وطرقًا لتحليل العينات الانتقائية، ودانيال ل. ماكفادن عن تطويره نظرية وطرقًا لتحليل الاختيارات المنفصلة.',
  'en': 'James J. Heckman, “for his development of theory and methods for analyzing selective samples”, and Daniel L. McFadden, “for his development of theory and methods for analyzing discrete choice”.'},
]

FOUNDERS = [
 {'name': 'Jerzy Neyman', 'life': '1894–1981', 'year': 1923, 'url': 'https://doi.org/10.1214/ss/1177012031',
  'work': 'On the Application of Probability Theory to Agricultural Experiments',
  'fr': 'Formalise les résultats potentiels pour analyser les expériences agricoles. Le texte polonais de 1923 est traduit en anglais en 1990.',
  'ar': 'صاغ مفهوم النتائج المحتملة لتحليل التجارب الزراعية. نُشر النص البولندي سنة 1923 وتُرجم إلى الإنجليزية سنة 1990.',
  'en': 'Formalises potential outcomes for the analysis of agricultural experiments. The 1923 Polish text was translated into English in 1990.'},
 {'name': 'Ronald A. Fisher', 'life': '1890–1962', 'year': 1935, 'url': None, 'work': 'The Design of Experiments',
  'fr': 'Fait de la randomisation le fondement du plan d’expérience.',
  'ar': 'جعل التوزيع العشوائي أساس تصميم التجارب.',
  'en': 'Makes randomisation the foundation of experimental design.'},
 {'name': 'Donald T. Campbell', 'life': '1916–1996', 'year': 1969, 'url': 'https://doi.org/10.1037/h0027982', 'work': 'Reforms as Experiments',
  'fr': 'Appelle les États à traiter leurs réformes comme des expériences, évaluées avec rigueur.',
  'ar': 'دعا الدول إلى التعامل مع إصلاحاتها باعتبارها تجارب تخضع لتقييم صارم.',
  'en': 'Calls on governments to treat their reforms as experiments, rigorously evaluated.'},
 {'name': 'Donald B. Rubin', 'life': 'né en 1943|وُلد سنة 1943|born 1943', 'year': 1974, 'url': 'https://doi.org/10.1037/h0037350',
  'work': 'Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies',
  'fr': 'Définit l’effet causal par les résultats potentiels, dans les études randomisées comme dans les études observationnelles.',
  'ar': 'عرّف الأثر السببي انطلاقًا من النتائج المحتملة، سواء في الدراسات العشوائية أو في الدراسات الرصدية.',
  'en': 'Defines causal effects through potential outcomes, in randomised and observational studies alike.'},
 {'name': 'Orley Ashenfelter', 'life': 'né en 1942|وُلد سنة 1942|born 1942', 'year': 1978, 'url': 'https://doi.org/10.2307/1924332',
  'work': 'Estimating the Effect of Training Programs on Earnings',
  'fr': 'Mesure l’effet des programmes de formation sur les salaires à partir de données longitudinales.',
  'ar': 'قاس أثر برامج التكوين في الأجور اعتمادًا على معطيات طولية.',
  'en': 'Measures the effect of training programmes on earnings using longitudinal data.'},
 {'name': 'James J. Heckman', 'life': 'né en 1944|وُلد سنة 1944|born 1944', 'year': 1979, 'url': 'https://doi.org/10.2307/1912352',
  'work': 'Sample Selection Bias as a Specification Error',
  'fr': 'Traite le biais de sélection comme une erreur de spécification et propose un estimateur en deux étapes.',
  'ar': 'عالج تحيز الانتقاء باعتباره خطأً في التحديد، واقترح مقدّرًا على مرحلتين.',
  'en': 'Treats selection bias as a specification error and proposes a two-step estimator.'},
 # LaLonde's article has no DOI at Crossref: the JSTOR record is the stable reference.
 {'name': 'Robert J. LaLonde', 'life': '', 'year': 1986, 'url': 'https://www.jstor.org/stable/1806062',
  'work': 'Evaluating the Econometric Evaluations of Training Programs with Experimental Data',
  'fr': 'Montre, à partir d’une expérience randomisée, que plusieurs méthodes non expérimentales ne retrouvent pas l’effet mesuré.',
  'ar': 'بيّن انطلاقًا من تجربة عشوائية أن عدة طرق غير تجريبية لا تتوصل إلى الأثر المقيس.',
  'en': 'Shows, using a randomised experiment, that several non-experimental methods fail to recover the measured effect.'},
 {'name': 'Guido W. Imbens et Joshua D. Angrist|غيدو و. إمبنز وجوشوا د. أنغريست|Guido W. Imbens and Joshua D. Angrist', 'life': '', 'year': 1994,
  'url': 'https://doi.org/10.2307/2951620', 'work': 'Identification and Estimation of Local Average Treatment Effects',
  'fr': 'Établissent ce qu’une variable instrumentale permet d’identifier : l’effet moyen local du traitement.',
  'ar': 'حدّدا ما يسمح المتغير الأداتي بالتعرف عليه، أي الأثر المتوسط المحلي للمعالجة.',
  'en': 'Establish what an instrumental variable identifies: the local average treatment effect.'},
]

# Official text of Law 047.26 (dahir 1.26.70 of 28 July 2026, BO n° 7533 of 10 August 2026), Ministry of Justice portal.
_LOI_047_26 = ('https://adala.justice.gov.ma/api/uploads/2026/08/28/%D8%B8%D9%87%DB%8C%D8%B1%20%D8%B4%D8%B1%DB%8C%D9%81%20'
               '%D8%B1%D9%82%D9%85%201.26.70%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20'
               '%D8%B1%D9%82%D9%85%20047.26%20%D8%A7%D9%84%D9%85%D8%AA%D8%B9%D9%84%D9%82%20%D8%A8%D8%A7%D9%84%D9%85%D9%86%D8%AF%D9%88'
               '%D8%A8%D9%8A%D8%A9-1787927322088.pdf')

REFORMS = [
 {'when': {'fr': '28 juillet 2026', 'ar': '28 يوليوز 2026', 'en': '28 July 2026'}, 'url': _LOI_047_26,
  'fr': ('Réforme du Haut-Commissariat au Plan', 'La loi n° 047.26, promulguée le 28 juillet 2026, fait du HCP une instance de bonne gouvernance dotée de l’autonomie administrative et financière. Outre la statistique et la planification, elle lui confie l’évaluation des politiques publiques et leur coordination stratégique.'),
  'ar': ('إصلاح المندوبية السامية للتخطيط', 'صدر الظهير الشريف بتنفيذ القانون رقم 047.26 يوم 28 يوليوز 2026، فأصبحت المندوبية السامية للتخطيط هيئة للحكامة الجيدة تتمتع بالاستقلال الإداري والمالي، وتتولى إلى جانب الإحصاء والتخطيط تقييم السياسات العمومية وتنسيقها الاستراتيجي.'),
  'en': ('Reform of the High Commission for Planning', 'Law 047.26, promulgated on 28 July 2026, makes the HCP a good-governance body with administrative and financial autonomy. Besides statistics and planning, it is now responsible for evaluating public policies and for their strategic coordination.')},
 {'when': {'fr': 'Décembre 2023', 'ar': 'دجنبر 2023', 'en': 'December 2023'}, 'url': 'https://lematin.ma/nation/tout-ce-quil-faut-savoir-sur-le-programme-daide-sociale-directe/203441',
  'fr': ('Aide sociale directe', 'La loi n° 58-23 est publiée au Bulletin officiel le 4 décembre 2023, et les premiers versements commencent le 28 décembre. Le programme s’appuie sur le registre social unifié créé par la loi n° 72-18.'),
  'ar': ('الدعم الاجتماعي المباشر', 'نُشر القانون رقم 58.23 في الجريدة الرسمية يوم 4 دجنبر 2023، وانطلقت أولى الدفعات يوم 28 دجنبر. ويستند البرنامج إلى السجل الاجتماعي الموحد الذي أحدثه القانون رقم 72.18.'),
  'en': ('Direct social assistance', 'Law 58-23 was published in the Official Bulletin on 4 December 2023, and the first payments began on 28 December. The programme relies on the unified social register created by Law 72-18.')},
 {'when': {'fr': '25 mai 2021', 'ar': '25 ماي 2021', 'en': '25 May 2021'}, 'url': 'https://www.hcp.ma/file/243357',
  'fr': ('Nouveau Modèle de Développement', 'Le rapport de la Commission spéciale sur le modèle de développement est présenté au Roi. Il appelle à élargir et à systématiser le suivi et l’évaluation des politiques publiques.'),
  'ar': ('النموذج التنموي الجديد', 'قُدّم تقرير اللجنة الخاصة بالنموذج التنموي إلى جلالة الملك، ودعا إلى توسيع تتبع السياسات العمومية وتقييمها وجعلهما ممارسة منتظمة.'),
  'en': ('New Development Model', 'The report of the Special Commission on the Development Model was presented to the King. It calls for broader, systematic monitoring and evaluation of public policies.')},
 {'when': {'fr': '23 mars 2021', 'ar': '23 مارس 2021', 'en': '23 March 2021'}, 'url': 'https://anss.gov.ma/sites/default/files/decrets/loi-cadre_09-21_FR.pdf',
  'fr': ('Loi-cadre sur la protection sociale', 'La loi-cadre n° 09-21 fixe la généralisation de la protection sociale dans un délai maximal de cinq ans.'),
  'ar': ('القانون الإطار للحماية الاجتماعية', 'يحدد القانون الإطار رقم 09.21 تعميم الحماية الاجتماعية في أجل أقصاه خمس سنوات.'),
  'en': ('Framework law on social protection', 'Framework Law 09-21 sets the extension of social protection to all within five years at most.')},
 {'when': {'fr': 'Juillet 2011', 'ar': 'يوليوز 2011', 'en': 'July 2011'}, 'url': 'https://adala.justice.gov.ma/api/uploads/2024/02/28/costitution-1709118294788.pdf',
  'fr': ('Constitution', 'L’article 70 confie au Parlement l’évaluation des politiques publiques, et l’article 101 lui réserve une séance annuelle de discussion et d’évaluation.'),
  'ar': ('الدستور', 'يُسند الفصل 70 إلى البرلمان تقييم السياسات العمومية، ويخصص له الفصل 101 جلسة سنوية لمناقشتها وتقييمها.'),
  'en': ('Constitution', 'Article 70 gives Parliament the task of evaluating public policies, and article 101 reserves an annual sitting for their discussion and evaluation.')},
]

# News chosen by hand. Shown with what the feeds bring, newest first; an item leaves the page two years after its date.
SEED_NEWS = [
 {'date': '2026-07-14', 'lang': 'fr', 'source': 'Le Matin',
  'title': 'Adoption à l’unanimité de deux projets de loi relatifs au HCP et au Système statistique national',
  'url': 'https://lematin.ma/nation/le-parlement-adopte-la-reforme-du-hcp-et-des-statistiques-nationales/355927'},
 {'date': '2026-07-06', 'lang': 'ar', 'source': 'العمق المغربي',
  'title': '«النواب» يمرر بالإجماع قانوني النظام الإحصائي ومندوبية التخطيط بـ«الأسلوب المختصر»',
  'url': 'https://al3omk.com/?p=1172466'},
 {'date': '2026-06-26', 'lang': 'fr', 'source': 'PNUD', 'title': 'Instaurer une culture du résultat',
  'url': 'https://www.undp.org/fr/node/591416'},
 {'date': '2026-06-04', 'lang': 'fr', 'source': 'Le Matin',
  'title': 'Évaluation des politiques publiques : les prérequis pour un système efficace',
  'url': 'https://lematin.ma/nation/evaluation-des-politiques-publiques-les-prerequis-pour-un-systeme-efficace/349074/amp'},
 {'date': '2026-06-03', 'lang': 'fr', 'source': 'Le360',
  'title': 'Développement humain : à Rabat, l’ONDH et le PNUD plaident pour une efficacité accrue de l’évaluation des politiques publiques',
  'url': 'https://fr.le360.ma/societe/developpement-humain-a-rabat-londh-et-le-pnud-plaident-pour-une-efficacite-accrue-de-levaluation-des_USO47IDMWVCM7H4F7JXLWYSCB4/'},
 {'date': '2026-03', 'lang': 'fr', 'source': 'Ministère de l’Économie et des Finances',
  'title': 'Cadre stratégique de réforme de la gestion des finances publiques (CSR-GFP)',
  'url': 'https://www.finances.gov.ma/Publication/db/2026/CSR_GFP.pdf'},
 {'date': '2025-12-19', 'lang': 'en', 'source': 'OECD',
  'title': 'Unleashing the policy potential of rigorous impact evaluation and randomised trials',
  'url': 'https://www.oecd.org/en/publications/unleashing-the-policy-potential-of-rigorous-impact-evaluation-and-randomised-trials_5c135873-en.html'},
]

# ---------------------------------------------------------------- configuration of fetch_veille.py

# RSS feeds read every hour. A news site's feed holds only its last ten or so articles, hence the hourly reading.
# An article is kept only if its title matches KEYWORDS for its language and none of the exclusions.
FEEDS = [
 {'source': 'Hespress', 'lang': 'fr', 'url': 'https://fr.hespress.com/feed'},
 {'source': 'هسبريس', 'lang': 'ar', 'url': 'https://www.hespress.com/feed'},
 {'source': 'Hespress', 'lang': 'en', 'url': 'https://en.hespress.com/feed'},
]

# Patterns are matched on titles lower-cased, without accents (fr, en) or without vowel marks, with one alef form
# and ة written ه (ar). Write them in that form.
KEYWORDS = {
 'fr': {'keep': [
   r"\bevaluation (des|de la|de l'|du|d'|de) ?(politique|programme|impact|effet|projet|reforme|strategie|plan|dispositif|action publique)",
   r"\bevaluer (l'impact|l'effet|les effets|les politiques|la politique|les programmes|le programme)",
   r"\b(impact|effets?) (des|de la|du) (politique|programme|reforme)s?\b",
   r"\bpolitiques publiques\b.{0,60}\bevaluation\b", r"\bevaluation\b.{0,60}\bpolitiques publiques\b",
   r"\bdonnees probantes\b", r"\bfondees? sur (les|des) (preuves|donnees)\b", r"\brandomis",
   r"\bnobel (d'|de l')economie\b", r"\bprix nobel\b.{0,40}\beconom",
   r"\bondh\b", r"\bobservatoire national du developpement humain\b", r"\binstance nationale d'evaluation\b"],
  'drop': [r"\benvironnement", r"\bevaluation (des|de la|du) (eleves|apprentissages|degats|dommages|risques?|besoins|stocks)",
           r"\bmercato\b|\bfootball\b|\bmatch\b"]},
 'ar': {'keep': [
   r"تقييم (السياسات|السياسه|البرامج|البرنامج|الاثر|اثر|المشاريع|المشروع|الاصلاح|الاصلاحات|الاستراتيجيه|المخطط)",
   r"تقييم.{0,40}السياسات العموميه",
   r"(اثر|اثار) (السياسات|البرامج|البرنامج|الاصلاح)",
   r"المرصد الوطني للتنميه البشريه", r"الهيئه الوطنيه للتقييم",
   r"نوبل.{0,25}(الاقتصاد|للاقتصاد|الاقتصاديه)",
   r"(تجربه|تجارب) عشوائي", r"(قائم|قائمه|مبني|مبنيه) علي الادله"],
  'drop': [r"البيئ", r"كره القدم|المنتخب|مباراه"]},
 'en': {'keep': [
   r"\b(policy|policies|program|programme|impact|public sector) evaluations?\b",
   r"\bevaluat(e|es|ed|ing|ion|ions) (of )?(the )?(impact|effects?|policy|policies|programs?|programmes?|reforms?)\b",
   r"\brandomi[sz]ed\b", r"\brcts?\b", r"\bevidence[- ]based (policy|policies|policymaking|policy-making|decision)",
   r"\bnobel\b.{0,40}\beconomic", r"\beconomics nobel\b",
   r"\bondh\b", r"\bnational (observatory for|human development observatory)"],
  'drop': [r"\benvironmental\b", r"\bfootball\b|\bworld cup\b|\bmatch\b"]},
}

# Journals read once a day through Crossref (api.crossref.org). The page shows at most three articles per journal.
# 'filter': True keeps only titles that carry one of PAPER_MARKERS (for journals wider than evaluation).
JOURNALS = [
 {'name': 'Journal of Development Effectiveness', 'issn': '1943-9342'},
 {'name': 'American Journal of Evaluation', 'issn': '1098-2140'},
 {'name': 'Evaluation', 'issn': '1356-3890'},
 {'name': 'American Economic Journal: Applied Economics', 'issn': '1945-7782'},
 {'name': 'The World Bank Economic Review', 'issn': '0258-6770'},
 {'name': 'Journal of Causal Inference', 'issn': '2193-3685'},
 {'name': 'Campbell Systematic Reviews', 'issn': '1891-1803'},
 {'name': 'Middle East Development Journal', 'issn': '1793-8120', 'filter': True},
]

# Studies on Morocco in any journal: two Crossref searches a day, then the title must name Morocco, carry an
# evaluation marker, avoid the excluded topics, and the publisher must be on the list below.
MOROCCO_QUERIES = ['Morocco impact evaluation program policy effect', 'Maroc évaluation impact programme politique effet']
MOROCCO_NAME = r"\bmorocc|\bmaroc"
PAPER_MARKERS = (r"\bimpacts? of\b|\beffects? of\b|\bevaluat|\brandomi[sz]|\bexperiment|\bcausal|\bdifference-in-differences|\bpropensity"
                 r"|\bregression discontinuity|\bprogram|\bintervention|\bsubsid|\bcash transfer|\bevidence from|\bimpact d|\beffets? d")
MOROCCO_DROP = (r"\bdiscourse|\bcommunication|\blanguage|\blinguistic|\bliterar|\bpoetry|\bhistor|\breligio|\bdiscours\b|\blangue"
                r"|\bthreshold effect|\bdrivers of\b|\bdeterminants of\b")
PUBLISHERS = ['Elsevier', 'Springer', 'Wiley', 'Taylor & Francis', 'Informa UK', 'SAGE', 'Oxford University Press',
              'Cambridge University Press', 'American Economic Association', 'Emerald', 'De Gruyter', 'International Monetary Fund',
              'World Bank', 'University of Chicago Press', 'MIT Press', 'Edward Elgar']
