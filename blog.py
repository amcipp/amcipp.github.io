# The Actualités page, laid out like McKinsey's blog: one card per post with its photograph above it, a filter by
# topic and by year, and a page for each post with its sources and a share row.
#
# Every fact below was checked on 18 December 2026 against the source the post links to, or against the association's
# own documents (sources/statuts.txt, ri.txt, note.txt). In body text, [[target|text]] is a link: a page of the site
# ('adhesion', 'veille#reformes') or an address that starts with https://. A post whose photograph is missing from
# static/img/blog/ is left out of the build, so no post ever appears without its image.

TOPICS = {
 'association': {'fr': 'L’association', 'ar': 'الجمعية', 'en': 'The association'},
 'maroc': {'fr': 'Maroc', 'ar': 'المغرب', 'en': 'Morocco'},
 'international': {'fr': 'International', 'ar': 'دولي', 'en': 'International'},
}

UI = {
 'fr': {'page_dek': 'Les nouvelles de l’association et l’actualité de l’évaluation des politiques publiques, au Maroc et dans le monde.', 'topic': 'Parcourir par thème', 'year': 'Parcourir par année', 'all_topics': 'Tous les thèmes', 'all_years': 'Toutes les années',
        'count': {'one': '{n} article', 'other': '{n} articles'}, 'none': 'Aucun article ne correspond à ces critères.',
        'reset': 'Voir tous les articles', 'filters': 'Filtrer les actualités', 'back': 'Toutes les actualités', 'share': 'Partager',
        'share_on': 'Partager sur {net}', 'mail': 'Envoyer par courriel', 'copy': 'Copier le lien', 'copied': 'Lien copié',
        'sources': 'Sources', 'photo': 'Photo', 'related': 'À lire aussi', 'via': 'via Wikimedia Commons', 'cropped': 'recadrée',
        'licence': 'licence', 'own': 'AMCIPP', 'credits_h': 'Crédits photographiques',
        'credits_lead': 'Les photographies de l’AMCIPP lui appartiennent. Les autres proviennent de Wikimedia Commons et sont reproduites, recadrées, selon la licence choisie par leur auteur.',
        'own_alt_note': ''},
 'ar': {'page_dek': 'أخبار الجمعية ومستجدات تقييم السياسات العمومية في المغرب والعالم.', 'topic': 'تصفّح حسب الموضوع', 'year': 'تصفّح حسب السنة', 'all_topics': 'كل المواضيع', 'all_years': 'كل السنوات',
        'count': {'zero': 'لا مقالات', 'one': 'مقال واحد', 'two': 'مقالان', 'few': '{n} مقالات', 'many': '{n} مقالًا', 'other': '{n} مقال'},
        'none': 'لا يوجد مقال يطابق هذه المعايير.', 'reset': 'عرض كل المقالات', 'filters': 'تصفية المستجدات', 'back': 'كل المستجدات',
        'share': 'مشاركة', 'share_on': 'المشاركة على {net}', 'mail': 'الإرسال بالبريد الإلكتروني', 'copy': 'نسخ الرابط', 'copied': 'تم نسخ الرابط',
        'sources': 'المصادر', 'photo': 'الصورة', 'related': 'اقرأ أيضًا', 'via': 'عبر ويكيميديا كومنز', 'cropped': 'مقتطعة',
        'licence': 'رخصة', 'own': 'الجمعية', 'credits_h': 'مصادر الصور',
        'credits_lead': 'صور الجمعية ملك لها. أما الصور الأخرى فمصدرها ويكيميديا كومنز، وهي منشورة، بعد اقتطاعها، وفق الرخصة التي اختارها أصحابها.',
        'own_alt_note': ''},
 'en': {'page_dek': 'News from the association and on the evaluation of public policies, in Morocco and abroad.', 'topic': 'Browse by topic', 'year': 'Browse by year', 'all_topics': 'All topics', 'all_years': 'All years',
        'count': {'one': '{n} article', 'other': '{n} articles'}, 'none': 'No article matches these filters.',
        'reset': 'Show all articles', 'filters': 'Filter the news', 'back': 'All news', 'share': 'Share',
        'share_on': 'Share on {net}', 'mail': 'Send by email', 'copy': 'Copy link', 'copied': 'Link copied',
        'sources': 'Sources', 'photo': 'Photo', 'related': 'Read next', 'via': 'via Wikimedia Commons', 'cropped': 'cropped',
        'licence': 'licence', 'own': 'AMCIPP', 'credits_h': 'Photo credits',
        'credits_lead': 'AMCIPP’s photographs belong to the association. The others come from Wikimedia Commons and are reproduced, cropped, under the licence their authors chose.',
        'own_alt_note': ''},
}

# Photographs. 'own' ones belong to the association; the others were chosen on Wikimedia Commons for showing a building
# and no identifiable person, and carry their author, licence and file page. 'focus' is the vertical point kept when
# a photograph is cropped to 3:2 (0 top, 1 bottom).
IMAGES = {
 'meeting': {'own': True, 'focus': 0.42,
             'alt': {'fr': 'Réunion de l’AMCIPP autour d’une table', 'ar': 'اجتماع للجمعية حول طاولة', 'en': 'AMCIPP meeting around a table'}},
 'group': {'own': True, 'focus': 0.6,
           'alt': {'fr': 'Photo de groupe de l’AMCIPP', 'ar': 'صورة جماعية للجمعية', 'en': 'AMCIPP group photo'}},
 'parlement': {'file': 'Moroccan Parliament Building.jpg', 'author': 'Fernando Pascullo', 'year': 2019,
               'licence': 'CC BY-SA 4.0', 'licence_url': 'https://creativecommons.org/licenses/by-sa/4.0/', 'focus': 0.5,
               'alt': {'fr': 'Le siège du Parlement, avenue Mohammed V à Rabat', 'ar': 'مقر البرلمان بشارع محمد الخامس في الرباط',
                       'en': 'The Parliament building on Avenue Mohammed V in Rabat'}},
 'academie': {'file': 'Main building of the Royal Swedish Academy of Sciences (Kungliga Vetenskapsakademien), Frescati, Norra Djurgården, Stockholm.jpg',
              'author': 'Hackspett', 'year': 2006, 'licence': 'CC BY-SA 2.5', 'licence_url': 'https://creativecommons.org/licenses/by-sa/2.5/', 'focus': 0.5,
              'alt': {'fr': 'Le bâtiment principal de l’Académie royale des sciences de Suède, à Stockholm',
                      'ar': 'المبنى الرئيسي للأكاديمية الملكية السويدية للعلوم في ستوكهولم',
                      'en': 'The main building of the Royal Swedish Academy of Sciences in Stockholm'}},
 'muette': {'file': 'Château de la Muette, Paris 19 March 2019 001.jpg', 'author': 'mySociety', 'year': 2019,
            'licence': 'CC BY 2.0', 'licence_url': 'https://creativecommons.org/licenses/by/2.0/', 'focus': 0.5,
            'alt': {'fr': 'Le château de la Muette, siège de l’OCDE à Paris, vu depuis le parc',
                    'ar': 'قصر لا مويت، مقر منظمة التعاون والتنمية في الميدان الاقتصادي بباريس، من جهة الحديقة',
                    'en': 'The Château de la Muette, the OECD’s headquarters in Paris, seen from the park'}},
 'rabat': {'file': 'Aerial view of Ave Mohammed V, Rabat.jpg', 'author': 'Mustapha Ennaimi', 'year': 2013,
           'licence': 'CC BY 2.0', 'licence_url': 'https://creativecommons.org/licenses/by/2.0/', 'focus': 0.5,
           'alt': {'fr': 'L’avenue Mohammed V à Rabat, vue d’en haut', 'ar': 'شارع محمد الخامس بالرباط، منظر من الأعلى',
                   'en': 'Avenue Mohammed V in Rabat, seen from above'}},
}

def commons_page(file):
    return 'https://commons.wikimedia.org/wiki/File:' + file.replace(' ', '_')

_LOI_047_26 = ('https://adala.justice.gov.ma/api/uploads/2026/08/28/%D8%B8%D9%87%DB%8C%D8%B1%20%D8%B4%D8%B1%DB%8C%D9%81%20'
               '%D8%B1%D9%82%D9%85%201.26.70%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20'
               '%D8%B1%D9%82%D9%85%20047.26%20%D8%A7%D9%84%D9%85%D8%AA%D8%B9%D9%84%D9%82%20%D8%A8%D8%A7%D9%84%D9%85%D9%86%D8%AF%D9%88'
               '%D8%A8%D9%8A%D8%A9-1787927322088.pdf')

# Posts, newest first. 'slug' per language (Arabic pages use the French one, like the rest of the site).
# Sources: (outlet by language, title as published, language of that title, ISO date, address).
POSTS = [
 {'id': 'reglement-interieur', 'date': '2026-11-28', 'topic': 'association', 'img': 'meeting',
  'slug': {'fr': 'reglement-interieur', 'en': 'internal-rules'},
  'fr': {'title': 'Le bureau adopte le règlement intérieur',
         'dek': 'Le texte organise l’adhésion, la gouvernance, la conduite des projets d’évaluation et la déontologie de l’association.',
         'body': [
          'Le bureau de l’AMCIPP a adopté le règlement intérieur de l’association le 28 novembre 2026 à Rabat. Le texte précise les modalités d’application des statuts amendés le 14 mai 2026 et entre en vigueur dès son adoption. Ses cinquante-six articles, répartis en huit titres, traitent des membres, des instances, de la conduite des projets, de la gestion financière, de l’éthique, des données et des publications.',
          'Le règlement définit qui peut être reconnu comme chercheur : les titulaires d’un doctorat, d’un master, d’un diplôme d’ingénieur d’État ou d’un diplôme équivalent dans les disciplines de l’analyse et de l’évaluation des politiques de développement, les personnes inscrites en doctorat ou en master dans ces disciplines, et celles qui justifient d’au moins cinq années d’expérience dans ce champ.',
          'Il fixe aussi les huit étapes d’un projet d’évaluation, de l’initiation à la clôture, avec une assurance qualité, et les règles d’éthique qui s’imposent aux membres : indépendance et impartialité, prévention des conflits d’intérêts, neutralité, intégrité scientifique, protection des données personnelles et règles de publication. L’association s’y inscrit dans les standards internationaux de l’évaluation, qu’elle adapte au contexte marocain.',
          'Le règlement intérieur et les statuts peuvent être téléchargés depuis la page [[adhesion|Adhésion]].']},
  'ar': {'title': 'المكتب يصادق على النظام الداخلي',
         'dek': 'ينظم النص الانخراط والحكامة وتدبير مشاريع التقييم وأخلاقيات العمل داخل الجمعية.',
         'body': [
          'صادق مكتب الجمعية يوم 28 نونبر 2026 بالرباط على نظامها الداخلي، الذي يحدد كيفيات تطبيق القانون الأساسي المعدّل في 14 ماي 2026، ويدخل حيز التنفيذ بمجرد المصادقة عليه. وتتوزع مواده الست والخمسون على ثمانية أبواب تتناول الأعضاء والأجهزة وتدبير المشاريع والتدبير المالي والأخلاقيات والمعطيات والنشر.',
          'ويحدد النظام من يُعترف له بصفة الباحث: حاملو الدكتوراه أو الماستر أو دبلوم مهندس الدولة أو شهادة معادلة في التخصصات التي يعتمد عليها تحليل سياسات التنمية وتقييمها، والمسجلون في سلك الدكتوراه أو الماستر في هذه التخصصات، ومن يثبت خبرة لا تقل عن خمس سنوات في هذا المجال.',
          'كما يضبط المراحل الثماني لمشروع التقييم، من إطلاقه إلى اختتامه، مع ضمان الجودة، وقواعد الأخلاقيات التي يلتزم بها الأعضاء: الاستقلالية والتجرد، والوقاية من تضارب المصالح، والحياد، والنزاهة العلمية، وحماية المعطيات الشخصية، وقواعد النشر. وتلتزم الجمعية من خلاله بالمعايير الدولية للتقييم، مع ملاءمتها للسياق المغربي.',
          'ويمكن تحميل النظام الداخلي والقانون الأساسي من صفحة [[adhesion|الانخراط]].']},
  'en': {'title': 'The executive board adopts the internal rules',
         'dek': 'The text governs membership, governance, the conduct of evaluation projects and professional ethics within the association.',
         'body': [
          'AMCIPP’s executive board adopted the association’s internal rules in Rabat on 28 November 2026. The text sets out how the statutes amended on 14 May 2026 are applied, and it took effect on adoption. Its fifty-six articles, in eight titles, cover members, the association’s bodies, the conduct of projects, financial management, ethics, data and publication.',
          'The rules define who counts as a researcher: holders of a doctorate, a master’s degree, a state engineering degree or an equivalent qualification in the disciplines used to analyse and evaluate development policies, people enrolled in a doctorate or a master’s in those disciplines, and people with at least five years of experience in the field.',
          'They also set out the eight stages of an evaluation project, from initiation to closure, with quality assurance, and the ethical rules binding members: independence and impartiality, prevention of conflicts of interest, neutrality, scientific integrity, protection of personal data and rules on publication. Through them the association adopts the international standards of evaluation, adapted to the Moroccan context.',
          'The internal rules and the statutes can be downloaded from the [[adhesion|Membership]] page.']},
  'sources': []},

 {'id': 'prix-nobel-2026', 'date': '2026-10-12', 'topic': 'international', 'img': 'academie',
  'slug': {'fr': 'prix-nobel-economie-2026', 'en': 'nobel-prize-economics-2026'},
  'fr': {'title': 'Prix Nobel d’économie 2026 : Robert E. Hall et Michael Woodford',
         'dek': 'L’Académie royale des sciences de Suède récompense leurs travaux sur les fondements microéconomiques de la stabilisation macroéconomique.',
         'body': [
          'L’Académie royale des sciences de Suède a annoncé le 12 octobre 2026 l’attribution du prix de la Banque de Suède en sciences économiques en mémoire d’Alfred Nobel à Robert E. Hall et Michael Woodford, pour les fondements microéconomiques de la stabilisation macroéconomique.',
          'Le prix a déjà distingué à plusieurs reprises les méthodes de l’évaluation : James J. Heckman en 2000, pour l’analyse des échantillons sélectifs ; Abhijit Banerjee, Esther Duflo et Michael Kremer en 2019, pour leur approche expérimentale de la lutte contre la pauvreté ; Joshua D. Angrist et Guido W. Imbens en 2021, pour leurs contributions méthodologiques à l’analyse des relations causales. Ces prix sont rassemblés dans la [[veille#nobel|veille de l’association]].']},
  'ar': {'title': 'جائزة نوبل في الاقتصاد 2026: روبرت إي. هول ومايكل وودفورد',
         'dek': 'كافأت الأكاديمية الملكية السويدية للعلوم أعمالهما حول أسس الاقتصاد الجزئي لتحقيق الاستقرار الاقتصادي الكلي.',
         'body': [
          'أعلنت الأكاديمية الملكية السويدية للعلوم يوم 12 أكتوبر 2026 منح جائزة بنك السويد في العلوم الاقتصادية تخليدًا لذكرى ألفريد نوبل لروبرت إي. هول ومايكل وودفورد، عن أسس الاقتصاد الجزئي لتحقيق الاستقرار الاقتصادي الكلي.',
          'وسبق للجائزة أن كافأت طرق التقييم مرات عدة: جيمس ج. هيكمان سنة 2000 عن تحليل العينات الانتقائية، وأبهيجيت بانيرجي وإستير دوفلو ومايكل كريمر سنة 2019 عن مقاربتهم التجريبية في مكافحة الفقر، وجوشوا د. أنغريست وغيدو و. إمبنز سنة 2021 عن إسهاماتهما المنهجية في تحليل العلاقات السببية. وتجمع [[veille#nobel|صفحة الرصد]] التي تعدها الجمعية هذه الجوائز.']},
  'en': {'title': '2026 Nobel prize in economics: Robert E. Hall and Michael Woodford',
         'dek': 'The Royal Swedish Academy of Sciences rewards their work on the microeconomic foundations of macroeconomic stabilisation.',
         'body': [
          'On 12 October 2026 the Royal Swedish Academy of Sciences announced that the Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel goes to Robert E. Hall and Michael Woodford, “for microeconomic foundations of macroeconomic stabilisation”.',
          'The prize has rewarded the methods of evaluation several times before: James J. Heckman in 2000, for the analysis of selective samples; Abhijit Banerjee, Esther Duflo and Michael Kremer in 2019, for their experimental approach to alleviating global poverty; Joshua D. Angrist and Guido W. Imbens in 2021, for their methodological contributions to the analysis of causal relationships. These prizes are listed on the association’s [[veille#nobel|evaluation watch]].']},
  'sources': [({'fr': 'NobelPrize.org', 'ar': 'NobelPrize.org', 'en': 'NobelPrize.org'},
               'The Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel 2026', 'en', '2026-10-12',
               'https://www.nobelprize.org/prizes/economic-sciences/2026/summary/')]},

 {'id': 'loi-hcp', 'date': '2026-07-28', 'topic': 'maroc', 'img': 'parlement',
  'slug': {'fr': 'loi-047-26-haut-commissariat-au-plan', 'en': 'law-047-26-high-commission-for-planning'},
  'fr': {'title': 'Le HCP devient une instance de bonne gouvernance chargée de l’évaluation',
         'dek': 'Promulguée le 28 juillet 2026, la loi n° 047.26 confie au Haut-Commissariat au Plan l’évaluation et la coordination stratégique des politiques publiques.',
         'body': [
          'Adopté en Conseil de gouvernement le 2 juillet 2026, le projet de loi n° 047.26 relatif au Haut-Commissariat au Plan (HCP) a été voté à l’unanimité par la Chambre des représentants le 6 juillet. Le Parlement l’a adopté à l’unanimité en même temps que le projet de loi relatif au système statistique national.',
          'La loi a été promulguée par le dahir n° 1.26.70 du 28 juillet 2026 et publiée au Bulletin officiel n° 7533 du 10 août 2026. Elle fait du HCP une instance de bonne gouvernance au sens de l’article 159 de la Constitution, dotée de la personnalité morale et de l’autonomie administrative et financière. Outre la statistique et la planification, l’institution est désormais chargée de l’évaluation et de la coordination stratégique des politiques publiques.',
          'La loi s’ajoute aux dispositions de la Constitution de 2011, dont l’article 70 confie au Parlement l’évaluation des politiques publiques. Les principales réformes qui touchent l’évaluation au Maroc sont rassemblées dans la [[veille#reformes|veille de l’association]].']},
  'ar': {'title': 'المندوبية السامية للتخطيط تصبح هيئة للحكامة الجيدة مكلفة بالتقييم',
         'dek': 'صدر القانون رقم 047.26 يوم 28 يوليوز 2026، وهو يسند إلى المندوبية السامية للتخطيط تقييم السياسات العمومية وتنسيقها الاستراتيجي.',
         'body': [
          'صادق مجلس الحكومة يوم 2 يوليوز 2026 على مشروع القانون رقم 047.26 المتعلق بالمندوبية السامية للتخطيط، وصوّت عليه مجلس النواب بالإجماع يوم 6 يوليوز. وصادق البرلمان عليه بالإجماع إلى جانب مشروع القانون المتعلق بالنظام الإحصائي الوطني.',
          'وصدر الظهير الشريف رقم 1.26.70 بتنفيذه يوم 28 يوليوز 2026، ونُشر في الجريدة الرسمية عدد 7533 بتاريخ 10 غشت 2026. ويجعل القانون من المندوبية هيئة للحكامة الجيدة وفق الفصل 159 من الدستور، تتمتع بالشخصية الاعتبارية والاستقلال الإداري والمالي. وإلى جانب الإحصاء والتخطيط، أصبحت تتولى تقييم السياسات العمومية وتنسيقها الاستراتيجي.',
          'ويضاف هذا القانون إلى أحكام دستور 2011، الذي يسند فصله السبعون إلى البرلمان تقييم السياسات العمومية. وترد أهم الإصلاحات المتصلة بالتقييم في المغرب في [[veille#reformes|صفحة الرصد]] التي تعدها الجمعية.']},
  'en': {'title': 'The HCP becomes a good-governance body responsible for evaluation',
         'dek': 'Promulgated on 28 July 2026, Law 047.26 gives the High Commission for Planning responsibility for evaluating and strategically coordinating public policies.',
         'body': [
          'Adopted by the Government Council on 2 July 2026, bill 047.26 on the High Commission for Planning (HCP) was passed unanimously by the House of Representatives on 6 July. Parliament adopted it unanimously together with the bill on the national statistical system.',
          'The law was promulgated by dahir 1.26.70 of 28 July 2026 and published in Official Bulletin No. 7533 of 10 August 2026. It makes the HCP a good-governance body under article 159 of the Constitution, with legal personality and administrative and financial autonomy. Besides statistics and planning, the institution is now responsible for evaluating and strategically coordinating public policies.',
          'The law adds to the provisions of the 2011 Constitution, whose article 70 gives Parliament the task of evaluating public policies. The main reforms bearing on evaluation in Morocco are listed on the association’s [[veille#reformes|evaluation watch]].']},
  'sources': [({'fr': 'Bulletin officiel n° 7533', 'ar': 'الجريدة الرسمية عدد 7533', 'en': 'Official Bulletin No. 7533'},
               'ظهير شريف رقم 1.26.70 بتنفيذ القانون رقم 047.26 المتعلق بالمندوبية السامية للتخطيط', 'ar', '2026-08-10', _LOI_047_26),
              ({'fr': 'Le Matin', 'ar': 'Le Matin', 'en': 'Le Matin'},
               'Adoption à l’unanimité de deux projets de loi relatifs au HCP et au Système statistique national', 'fr', '2026-07-14',
               'https://lematin.ma/nation/le-parlement-adopte-la-reforme-du-hcp-et-des-statistiques-nationales/355927'),
              ({'fr': 'Al3omk', 'ar': 'العمق المغربي', 'en': 'Al3omk'},
               '«النواب» يمرر بالإجماع قانوني النظام الإحصائي ومندوبية التخطيط بـ«الأسلوب المختصر»', 'ar', '2026-07-06',
               'https://al3omk.com/?p=1172466')]},

 {'id': 'atelier-ondh-pnud', 'date': '2026-06-03', 'topic': 'maroc', 'img': 'rabat',
  'slug': {'fr': 'atelier-ondh-pnud-evaluation', 'en': 'ondh-undp-evaluation-workshop'},
  'fr': {'title': 'L’évaluation au service de la décision publique, un atelier de l’ONDH et du PNUD',
         'dek': 'Le 3 juin 2026 à Rabat, l’Observatoire national du développement humain et le PNUD ont réuni des représentants de plusieurs départements ministériels.',
         'body': [
          'L’Observatoire national du développement humain (ONDH) a organisé à Rabat, le 3 juin 2026, un atelier intitulé « L’évaluation au service de la décision publique », avec le Programme des Nations unies pour le développement (PNUD) et son Bureau indépendant d’évaluation, qui en a coanimé les sessions. Des représentants de plusieurs départements ministériels y ont participé.',
          'En ouvrant l’atelier, le président de l’ONDH, Otmane Gair, a souligné les difficultés des politiques publiques à atteindre les résultats attendus et la nécessité de renforcer les capacités des acteurs nationaux. La représentante résidente du PNUD au Maroc, Ilaria Carnevali, a présenté l’évaluation comme un élément central de la gouvernance, destiné à éclairer la décision et à rendre les politiques plus efficaces plutôt qu’à satisfaire une obligation de conformité.',
          'Les sessions ont porté sur l’évaluation axée sur l’utilisation et sur l’analyse de contribution, sur les principes qui fondent la crédibilité d’une évaluation, dont l’indépendance, la transparence et l’éthique, et sur les normes du Groupe des Nations unies pour l’évaluation. Elles ont décrit un système national d’évaluation reposant sur trois piliers, un environnement favorable, des capacités institutionnelles et des capacités individuelles, en prenant l’exemple du système colombien SINERGIA.',
          'Selon le billet publié le 26 juin 2026 par le Bureau indépendant d’évaluation du PNUD, une enquête menée à l’ouverture indiquait que 89 % des institutions présentes avaient déjà recouru à des évaluations dans leurs décisions. Les difficultés relevées tiennent au calendrier des évaluations, à l’écart entre leurs constats et les besoins des ministères et à l’adaptation des recommandations au contexte.']},
  'ar': {'title': 'التقييم في خدمة القرار العمومي: ورشة للمرصد الوطني للتنمية البشرية وبرنامج الأمم المتحدة الإنمائي',
         'dek': 'جمع المرصد الوطني للتنمية البشرية وبرنامج الأمم المتحدة الإنمائي يوم 3 يونيو 2026 بالرباط ممثلين عن عدة قطاعات وزارية.',
         'body': [
          'نظم المرصد الوطني للتنمية البشرية يوم 3 يونيو 2026 بالرباط ورشة بعنوان «التقييم في خدمة القرار العمومي»، بشراكة مع برنامج الأمم المتحدة الإنمائي ومكتب التقييم المستقل التابع له، الذي أطّر جلساتها. وشارك فيها ممثلون عن عدة قطاعات وزارية.',
          'وأبرز رئيس المرصد، عثمان كاير، في افتتاح الورشة الصعوبات التي تواجهها السياسات العمومية في بلوغ النتائج المنتظرة، وضرورة تعزيز قدرات الفاعلين الوطنيين. وقدّمت الممثلة المقيمة لبرنامج الأمم المتحدة الإنمائي بالمغرب، إيلاريا كارنيفالي، التقييم باعتباره ركيزة من ركائز الحكامة، غايته إنارة القرار والرفع من نجاعة السياسات لا مجرد الامتثال لالتزام شكلي.',
          'وتناولت الجلسات التقييم الموجّه نحو الاستعمال وتحليل المساهمة، والمبادئ التي تقوم عليها مصداقية التقييم، ومنها الاستقلالية والشفافية والأخلاقيات، ومعايير فريق الأمم المتحدة المعني بالتقييم. ووصفت نظامًا وطنيًا للتقييم يقوم على ثلاث دعامات، هي البيئة المواتية والقدرات المؤسساتية والقدرات الفردية، مستشهدة بالنظام الكولومبي SINERGIA.',
          'وحسب تدوينة نشرها مكتب التقييم المستقل لبرنامج الأمم المتحدة الإنمائي يوم 26 يونيو 2026، أفاد استطلاع أُجري في افتتاح الورشة بأن 89 في المائة من المؤسسات الحاضرة سبق لها أن اعتمدت على تقييمات في قراراتها. أما الصعوبات المرصودة فتتعلق بتوقيت التقييمات، وبالفجوة بين نتائجها وحاجيات الوزارات، وبملاءمة التوصيات للسياق.']},
  'en': {'title': 'Evaluation for public decision-making, an ONDH and UNDP workshop',
         'dek': 'On 3 June 2026 in Rabat, the National Observatory for Human Development and UNDP brought together representatives of several ministries.',
         'body': [
          'The National Observatory for Human Development (ONDH) held a workshop in Rabat on 3 June 2026 entitled “L’évaluation au service de la décision publique” (evaluation for public decision-making), with the United Nations Development Programme (UNDP) and its Independent Evaluation Office, which co-facilitated the sessions. Representatives of several ministries took part.',
          'Opening the workshop, the president of the ONDH, Otmane Gair, stressed the difficulty public policies have in achieving their expected results and the need to strengthen the capacities of national actors. UNDP’s resident representative in Morocco, Ilaria Carnevali, described evaluation as a core part of governance, meant to inform decisions and make policies more effective rather than to satisfy a compliance requirement.',
          'The sessions covered utilisation-focused evaluation and contribution analysis, the principles on which an evaluation’s credibility rests, among them independence, transparency and ethics, and the norms of the United Nations Evaluation Group. They described a national evaluation system resting on three pillars, an enabling environment, institutional capacities and individual capacities, taking Colombia’s SINERGIA system as an example.',
          'According to a post published by UNDP’s Independent Evaluation Office on 26 June 2026, a survey at the opening found that 89 per cent of the institutions present had already used evaluations in their decisions. The difficulties raised concern the timing of evaluations, the gap between their findings and ministries’ needs, and fitting recommendations to the context.']},
  'sources': [({'fr': 'Le360', 'ar': 'Le360', 'en': 'Le360'},
               'Développement humain : à Rabat, l’ONDH et le PNUD plaident pour une efficacité accrue de l’évaluation des politiques publiques', 'fr', '2026-06-03',
               'https://fr.le360.ma/societe/developpement-humain-a-rabat-londh-et-le-pnud-plaident-pour-une-efficacite-accrue-de-levaluation-des_USO47IDMWVCM7H4F7JXLWYSCB4/'),
              ({'fr': 'Le Matin', 'ar': 'Le Matin', 'en': 'Le Matin'},
               'Évaluation des politiques publiques : les prérequis pour un système efficace', 'fr', '2026-06-04',
               'https://lematin.ma/nation/evaluation-des-politiques-publiques-les-prerequis-pour-un-systeme-efficace/349074/amp'),
              ({'fr': 'PNUD, Bureau indépendant d’évaluation', 'ar': 'برنامج الأمم المتحدة الإنمائي، مكتب التقييم المستقل', 'en': 'UNDP Independent Evaluation Office'},
               'Instaurer une culture du résultat', 'fr', '2026-06-26', 'https://www.undp.org/fr/node/591416')]},

 {'id': 'ocde-evaluation', 'date': '2025-12-10', 'topic': 'international', 'img': 'muette',
  'slug': {'fr': 'ocde-evaluations-impact-rigoureuses', 'en': 'oecd-rigorous-impact-evaluation'},
  'fr': {'title': 'Évaluations d’impact rigoureuses : un document de travail de l’OCDE',
         'dek': 'Publié le 10 décembre 2025, le document examine pourquoi les gouvernements recourent encore peu aux essais randomisés et comment lever les obstacles.',
         'body': [
          'L’OCDE a publié le 10 décembre 2025, dans sa série de documents de travail sur la gouvernance publique (n° 87), un texte de Peter Bowers intitulé « Unleashing the policy potential of rigorous impact evaluation and randomised trials ». Il part d’un constat : les évaluations d’impact rigoureuses, en particulier les essais randomisés, montrent si les politiques et les programmes publics atteignent les résultats attendus et peuvent améliorer l’allocation des ressources et les services publics, mais elles restent peu utilisées en raison d’obstacles techniques et politiques.',
          'Le document, de 58 pages, décrit les principales méthodes, des essais randomisés aux approches quasi expérimentales, et les situations auxquelles chacune convient. Il examine les objections éthiques, auxquelles une conception soignée et l’association des parties prenantes permettent selon lui de répondre, et évoque le rôle que l’intelligence artificielle pourrait jouer dans l’évaluation d’impact.']},
  'ar': {'title': 'التقييمات الصارمة للأثر: وثيقة عمل لمنظمة التعاون والتنمية في الميدان الاقتصادي',
         'dek': 'تبحث الوثيقة، المنشورة يوم 10 دجنبر 2025، في أسباب قلة لجوء الحكومات إلى التجارب العشوائية وفي سبل تجاوز العوائق.',
         'body': [
          'نشرت منظمة التعاون والتنمية في الميدان الاقتصادي يوم 10 دجنبر 2025، ضمن سلسلة وثائق العمل حول الحكامة العمومية (العدد 87)، نصًا لبيتر باورز بعنوان «Unleashing the policy potential of rigorous impact evaluation and randomised trials». وينطلق النص من أن التقييمات الصارمة للأثر، ولا سيما التجارب العشوائية، تبيّن ما إذا كانت السياسات والبرامج العمومية تحقق النتائج المنتظرة، ويمكن أن تحسّن توزيع الموارد والخدمات العمومية، غير أنها تظل قليلة الاستعمال بسبب عوائق تقنية وسياسية.',
          'وتعرض الوثيقة، الواقعة في 58 صفحة، أهم الطرق، من التجارب العشوائية إلى المقاربات شبه التجريبية، والحالات التي تلائم كل واحدة منها. كما تتناول الاعتراضات الأخلاقية، التي يرى الكاتب أن التصميم المتأني وإشراك الأطراف المعنية يتيحان معالجتها، وتشير إلى الدور الذي قد يؤديه الذكاء الاصطناعي في تقييم الأثر.']},
  'en': {'title': 'Rigorous impact evaluation: an OECD working paper',
         'dek': 'Published on 10 December 2025, the paper asks why governments still make little use of randomised trials and how the barriers can be overcome.',
         'body': [
          'On 10 December 2025 the OECD published, in its series of Working Papers on Public Governance (No. 87), a paper by Peter Bowers entitled “Unleashing the policy potential of rigorous impact evaluation and randomised trials”. Its starting point is that rigorous impact evaluations, randomised trials in particular, show whether public policies and programmes achieve their intended outcomes and can improve the allocation of resources and public services, yet they remain underused because of technical and political barriers.',
          'The 58-page paper describes the main methods, from randomised trials to quasi-experimental approaches, and the situations each one suits. It examines ethical objections, which it argues careful design and the involvement of stakeholders can address, and discusses the role artificial intelligence could play in impact evaluation.']},
  'sources': [({'fr': 'OCDE', 'ar': 'منظمة التعاون والتنمية في الميدان الاقتصادي', 'en': 'OECD'},
               'Unleashing the policy potential of rigorous impact evaluation and randomised trials', 'en', '2025-12-10',
               'https://doi.org/10.1787/5c135873-en')]},

 {'id': 'assemblee-constitutive', 'date': '2025-09-03', 'topic': 'association', 'img': 'group',
  'slug': {'fr': 'assemblee-generale-constitutive', 'en': 'constituent-general-assembly'},
  'fr': {'title': 'Assemblée générale constitutive à Rabat',
         'dek': 'Une quarantaine de chercheurs de plusieurs universités marocaines fondent l’AMCIPP et adoptent ses statuts.',
         'body': [
          'L’{fullname} (AMCIPP) a tenu son assemblée générale constitutive à Rabat le 3 septembre 2025. Une quarantaine de chercheurs issus de plusieurs universités marocaines y ont fondé l’association et adopté ses statuts.',
          'L’AMCIPP répond à la demande croissante d’évaluation des politiques publiques, née de l’inscription du principe d’évaluation dans la Constitution et des recommandations du Nouveau Modèle de Développement en faveur de l’évaluation et de l’expérimentation. Elle prolonge l’effort des universités marocaines qui ont développé des formations et des programmes de recherche dans ce domaine.',
          'Sa mission est de promouvoir la recherche en économie du développement et en évaluation d’impact, de diffuser la culture des politiques fondées sur les preuves et de renforcer les capacités nationales. Les statuts ont été amendés le 14 mai 2026 ; ils peuvent être téléchargés depuis la page [[adhesion|Adhésion]], et la page [[mission|Mission et valeurs]] présente la mission et les valeurs de l’association.']},
  'ar': {'title': 'الجمع العام التأسيسي بالرباط',
         'dek': 'نحو أربعين باحثًا من عدة جامعات مغربية يؤسسون الجمعية ويصادقون على قانونها الأساسي.',
         'body': [
          'عقدت {fullname} جمعها العام التأسيسي بالرباط يوم 3 شتنبر 2025، وفيه أسسها نحو أربعين باحثًا من عدة جامعات مغربية وصادقوا على قانونها الأساسي.',
          'وتستجيب الجمعية للطلب المتزايد على تقييم السياسات العمومية، الذي نشأ عن دسترة مبدأ التقييم وعن توصيات النموذج التنموي الجديد الداعية إلى التقييم والتجريب. كما تواصل جهود الجامعات المغربية التي طورت تكوينات وبرامج بحث متخصصة في هذا المجال.',
          'وتتمثل رسالتها في النهوض بالبحث في اقتصاد التنمية وتقييم الأثر، ونشر ثقافة السياسات المبنية على الأدلة، وتعزيز القدرات الوطنية. وقد عُدّل القانون الأساسي يوم 14 ماي 2026، ويمكن تحميله من صفحة [[adhesion|الانخراط]]، فيما تعرض صفحة [[mission|الرسالة والقيم]] رسالة الجمعية وقيمها.']},
  'en': {'title': 'Constituent general assembly in Rabat',
         'dek': 'Some forty researchers from several Moroccan universities found AMCIPP and adopt its statutes.',
         'body': [
          'The {fullname} (AMCIPP) held its constituent general assembly in Rabat on 3 September 2025. Some forty researchers from several Moroccan universities founded the association there and adopted its statutes.',
          'AMCIPP responds to the growing demand for the evaluation of public policies that followed the inclusion of the principle of evaluation in the Constitution and the New Development Model’s recommendations in favour of evaluation and experimentation. It also builds on the work of Moroccan universities that have developed degree courses and research programmes in the field.',
          'Its mission is to promote research in development economics and impact evaluation, spread the culture of evidence-based policy and strengthen national capacities. The statutes were amended on 14 May 2026 and can be downloaded from the [[adhesion|Membership]] page; the [[mission|Mission and values]] page sets out the association’s mission and values.']},
  'sources': []},
]

# Share links: plain addresses that open the network's own sharing page. No script from these networks runs on the
# site and nothing is stored in the visitor's browser.
NETWORKS = [
 ('linkedin', 'LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url={u}'),
 ('facebook', 'Facebook', 'https://www.facebook.com/sharer/sharer.php?u={u}'),
 ('x', 'X', 'https://x.com/intent/tweet?url={u}&text={t}'),
 ('whatsapp', 'WhatsApp', 'https://wa.me/?text={t}%20{u}'),
]
