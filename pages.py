# Section pages of the AMCIPP site, French, Arabic and English.
# Sources: note de présentation (note.txt), statuts (statuts.txt), règlement intérieur (ri.txt), the president's text.
# A section is a dict: id, h2, and any of paras, items (id, name, text), steps.

P = {}

P['apropos'] = {
 'fr': {'label': 'À propos', 'title': 'Une association de chercheurs en évaluation d’impact',
        'dek': 'L’AMCIPP est une association scientifique à but non lucratif, créée en 2025 par une quarantaine de chercheurs issus de plusieurs universités marocaines.',
        'sections': [
  {'id': 'mot-du-president', 'h2': 'Le mot du président', 'word': [
    'Depuis 2011, la Constitution confie au Parlement l’évaluation des politiques publiques. Dix ans plus tard, le Nouveau Modèle de Développement a demandé que cette évaluation devienne systématique et qu’elle fasse plus de place à l’expérimentation. Nos universités ont, de leur côté, ouvert des formations et des programmes de recherche consacrés à ces méthodes.',
    'La demande est là, les compétences aussi. Nous avons fondé l’AMCIPP en 2025, à une quarantaine de chercheurs venus de plusieurs universités marocaines, pour les réunir. Nous partons d’une règle : une politique publique se juge sur ses effets mesurés, par des méthodes que d’autres peuvent refaire, et l’évaluateur reste seul maître de ses conclusions.',
    'L’association ne défend aucune politique et n’appartient à aucun parti. Elle répond aux institutions qui veulent savoir ce que leurs programmes changent, et elle défend la publication de ses résultats, même quand ils déçoivent.',
    'L’AMCIPP est ouverte aux chercheurs comme aux praticiens de l’évaluation, et elle réserve une place à celles et ceux qui préparent une thèse ou un master dans ce domaine.'],
   'sign': ('Pr Abdellatif Chatri', 'Président de l’AMCIPP'),
   'review': 'Projet de texte soumis au président, à valider avant la mise en ligne.',
   'img': ('president.jpg', 512, 400, 'Pr Abdellatif Chatri lors d’une intervention publique')},
  {'id': 'presentation', 'h2': 'Présentation', 'paras': [
    'Ouverte au-delà du monde académique, l’AMCIPP accueille les chercheurs comme les praticiens de l’évaluation, ainsi que des membres institutionnels liés par convention.',
    'Pour former la relève, elle a institué une catégorie de membres juniors, ouverte aux doctorants et aux titulaires de master dans ses domaines, qu’elle associe à ses projets.']},
  {'id': 'objet', 'h2': 'Objet', 'paras': [
    'Selon l’article 3 de ses statuts, l’association promeut la recherche en économie du développement et en évaluation des impacts des politiques, programmes et projets de développement. Elle contribue à diffuser la culture des politiques fondées sur des preuves.',
    'Elle assure des formations, apporte son expertise et réalise des études sur le suivi et l’évaluation des politiques publiques, sectorielles et territoriales. Elle organise des manifestations scientifiques et entretient le dialogue entre chercheurs, décideurs et praticiens.']},
  {'id': 'histoire', 'h2': 'Histoire', 'paras': [
    'L’assemblée générale constitutive, réunie à Rabat le 3 septembre 2025, adopte les statuts de l’association, qui seront modifiés le 14 mai 2026.',
    'Le 28 novembre 2026, le bureau adopte le règlement intérieur, qui organise l’adhésion, la gouvernance, la conduite des projets d’évaluation et la déontologie.']},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'جمعية باحثين في تقييم الأثر',
        'dek': 'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية جمعية علمية لا تسعى إلى الربح، أسّسها سنة 2025 نحو أربعين باحثًا من عدة جامعات مغربية.',
        'sections': [
  {'id': 'mot-du-president', 'h2': 'كلمة الرئيس', 'word': [
    'منذ سنة 2011، يُسند الدستور إلى البرلمان تقييم السياسات العمومية. وبعد عشر سنوات، طالب النموذج التنموي الجديد بأن يصبح هذا التقييم ممارسة منتظمة وأن يفسح مجالًا أوسع للتجريب. وفتحت جامعاتنا من جهتها تكوينات وبرامج بحث مخصصة لهذه المناهج.',
    'فالطلب قائم، والكفاءات كذلك. وقد أسّسنا الجمعية سنة 2025، نحو أربعين باحثًا من عدة جامعات مغربية، للجمع بينهما. وننطلق من قاعدة واحدة: يُحكم على السياسة العمومية بآثارها المقيسة، وبمناهج يستطيع غيرنا إعادة تطبيقها، ويبقى المقيِّم وحده صاحب استنتاجاته.',
    'لا تدافع الجمعية عن أي سياسة ولا تنتمي إلى أي حزب. وهي تستجيب للمؤسسات التي تريد أن تعرف ما تغيّره برامجها، وتدافع عن نشر نتائجها حتى حين تأتي مخيِّبة.',
    'والجمعية مفتوحة للباحثين ولممارسي التقييم، وتخصص مكانًا لمن يُعدّون أطروحة أو ماستر في هذا المجال.'],
   'sign': ('الأستاذ عبداللطيف الشطري', 'رئيس الجمعية'),
   'review': 'مشروع نص معروض على الرئيس للمصادقة قبل النشر.',
   'img': ('president.jpg', 512, 400, 'الأستاذ عبداللطيف الشطري خلال مداخلة في لقاء عمومي')},
  {'id': 'presentation', 'h2': 'تقديم', 'paras': [
    'تنفتح الجمعية على ما هو أبعد من الوسط الأكاديمي، فهي تستقبل الباحثين وممارسي التقييم، وكذلك أعضاء مؤسساتيين تربطهم بها اتفاقيات.',
    'ومن أجل تكوين الخلف، أحدثت الجمعية فئة الأعضاء الشباب المفتوحة لطلبة الدكتوراه وحاملي الماستر في مجالات اشتغالها، وتشركهم في مشاريعها.']},
  {'id': 'objet', 'h2': 'أهداف الجمعية', 'paras': [
    'تنص المادة الثالثة من القانون الأساسي على أن الجمعية تنهض بالبحث في اقتصاد التنمية وفي تقييم آثار السياسات والبرامج والمشاريع التنموية، وتساهم في نشر ثقافة السياسات المبنية على الأدلة.',
    'وتقوم الجمعية بالتكوين وتقديم الخبرة وإنجاز الدراسات حول تتبع وتقييم السياسات العمومية والقطاعية والترابية، كما تنظم التظاهرات العلمية وتفتح باب الحوار بين الباحثين وصناع القرار والممارسين.']},
  {'id': 'histoire', 'h2': 'تاريخ الجمعية', 'paras': [
    'صادق الجمع العام التأسيسي المنعقد بالرباط يوم 3 شتنبر 2025 على القانون الأساسي للجمعية، وقد عُدِّل هذا القانون يوم 14 ماي 2026.',
    'وفي 28 نونبر 2026 صادق المكتب على النظام الداخلي الذي ينظم الانخراط والحكامة وتدبير مشاريع التقييم وأخلاقيات العمل.']},
 ]},
 'en': {'label': 'About us', 'title': 'An association of impact evaluation researchers',
        'dek': 'AMCIPP is a non-profit scientific association, founded in 2025 by some forty researchers from several Moroccan universities.',
        'sections': [
  {'id': 'mot-du-president', 'h2': 'A word from the president', 'word': [
    'Since 2011, Morocco’s Constitution has given Parliament the task of evaluating public policies. Ten years later, the New Development Model called for that evaluation to become systematic and to make more room for experimentation. Our universities, for their part, have opened courses and research programmes devoted to these methods.',
    'The demand is there, and so are the skills. In 2025, some forty of us, researchers from several Moroccan universities, founded AMCIPP to bring the two together. We start from one rule: a public policy is judged by its measured effects, using methods that others can reproduce, and the evaluator alone owns the conclusions.',
    'The association defends no policy and belongs to no party. It answers institutions that want to know what their programmes change, and it argues for publishing its results, even when they disappoint.',
    'AMCIPP is open to researchers and evaluation practitioners alike, and it keeps a place for those preparing a doctorate or a master’s degree in the field.'],
   'sign': ('Professor Abdellatif Chatri', 'President of AMCIPP'),
   'review': 'Draft submitted to the president for approval before going live.',
   'img': ('president.jpg', 512, 400, 'Professor Abdellatif Chatri speaking at a public event')},
  {'id': 'presentation', 'h2': 'Who we are', 'paras': [
    'AMCIPP reaches beyond academia. It welcomes researchers and evaluation practitioners alike, as well as institutional members bound to it by agreement.',
    'To train the next generation, it has created a category of junior members, open to doctoral students and master’s graduates in its fields, whom it involves in its projects.']},
  {'id': 'objet', 'h2': 'Purpose', 'paras': [
    'Under article 3 of its statutes, the association promotes research in development economics and in the evaluation of the impacts of development policies, programmes and projects. It helps to spread a culture of evidence-based policy.',
    'It provides training and expert advice and carries out studies on the monitoring and evaluation of public, sectoral and territorial policies. It organises scientific events and brings researchers, decision-makers and practitioners together.']},
  {'id': 'histoire', 'h2': 'History', 'paras': [
    'The constituent general assembly, held in Rabat on 3 September 2025, adopted the association’s statutes, which were amended on 14 May 2026.',
    'On 28 November 2026, the executive board adopted the internal rules, which govern membership, governance, the conduct of evaluation projects and professional ethics.']},
 ]},
}

P['mission'] = {
 'fr': {'label': 'À propos', 'title': 'Mission et valeurs', 'dek': '', 'sections': [
  {'id': 'valeurs', 'values': True, 'h2': 'Valeurs', 'paras': [
    'Inscrite dans les standards internationaux de l’évaluation, qu’elle adapte au contexte marocain, l’association fonde son action sur quatre valeurs.'],
   'items': [('rigueur', 'Rigueur et intégrité scientifique', 'Des démarches documentées et reproductibles, et le refus de toute manipulation des résultats.'),
             ('independance', 'Indépendance, neutralité et transparence', 'Les conclusions relèvent des seuls évaluateurs. L’association n’a aucune allégeance à une organisation politique ou syndicale, et chaque intervenant déclare ses intérêts au préalable.'),
             ('respect', 'Respect des personnes', 'Consentement éclairé, confidentialité et protection des données.'),
             ('equite', 'Utilité publique et équité', 'Des évaluations au service du bien commun, attentives aux effets distributifs et à la réduction des inégalités.')]},
  {'id': 'mission', 'h2': 'Mission', 'paras': 'MISSION_TEXT'},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'الرسالة والقيم', 'dek': '', 'sections': [
  {'id': 'valeurs', 'values': True, 'h2': 'القيم', 'paras': [
    'تستند الجمعية في عملها إلى المعايير الدولية للتقييم، وتكيّفها مع السياق المغربي، وتقوم على أربع قيم.'],
   'items': [('rigueur', 'الصرامة والنزاهة العلمية', 'مقاربات موثقة وقابلة للإعادة، ورفض أي تلاعب بالنتائج.'),
             ('independance', 'الاستقلالية والحياد والشفافية', 'تعود الاستنتاجات إلى المقيّمين وحدهم. ولا تدين الجمعية بالولاء لأي تنظيم سياسي أو نقابي، ويصرّح كل متدخل بمصالحه مسبقًا.'),
             ('respect', 'احترام الأشخاص', 'الموافقة المستنيرة والسرية وحماية المعطيات.'),
             ('equite', 'المنفعة العامة والإنصاف', 'تقييمات في خدمة الصالح العام، تولي عناية للآثار التوزيعية وللحد من الفوارق.')]},
  {'id': 'mission', 'h2': 'الرسالة', 'paras': 'MISSION_TEXT'},
 ]},
 'en': {'label': 'About us', 'title': 'Mission and values', 'dek': '', 'sections': [
  {'id': 'valeurs', 'values': True, 'h2': 'Values', 'paras': [
    'Rooted in international evaluation standards, which it adapts to the Moroccan context, the association bases its work on four values.'],
   'items': [('rigueur', 'Rigour and scientific integrity', 'Documented, reproducible methods and the refusal of any manipulation of results.'),
             ('independance', 'Independence, neutrality and transparency', 'Conclusions belong to the evaluators alone. The association owes no allegiance to any political party or trade union, and every contributor declares their interests in advance.'),
             ('respect', 'Respect for people', 'Informed consent, confidentiality and data protection.'),
             ('equite', 'Public benefit and equity', 'Evaluations that serve the common good, with attention to distributional effects and to reducing inequality.')]},
  {'id': 'mission', 'h2': 'Mission', 'paras': 'MISSION_TEXT'},
 ]},
}

P['commissions'] = {
 'fr': {'label': 'Commissions', 'title': 'Les commissions',
        'dek': 'Les activités de l’AMCIPP sont portées par quatre commissions transversales et six commissions sectorielles.', 'sections': [
  {'id': 'transversales', 'h2': 'Commissions transversales', 'paras': [
    'Les commissions transversales sont permanentes. Elles sont créées dès l’adoption du règlement intérieur, dont l’article 21 fixe leurs attributions.'],
   'items': [('projets-partenariats', 'Projets et partenariats', 'Veille sur les appels d’offres, montage des réponses, relations avec les commanditaires et les bailleurs.'),
             ('formation', 'Formation et développement des capacités', 'Écoles d’été, ateliers méthodologiques, séminaires de formation, parcours de développement et de certification des compétences.'),
             ('evenements-publications', 'Événements scientifiques, publications et communication', 'Colloques et conférences, cahiers de recherche, notes de politique, site internet, lettres d’information et communication institutionnelle.'),
             ('donnees-ouvertes', 'Données et données ouvertes', 'Bases de données, éthique, collecte, traitement, documentation et reproduction, qualité et données ouvertes.')]},
  {'id': 'sectorielles', 'h2': 'Commissions sectorielles', 'paras': [
    'Les commissions sectorielles reflètent les compétences et les domaines d’intérêt des membres. Elles développent les activités scientifiques et les travaux de recherche de leur domaine, en complémentarité avec les commissions transversales.'],
   'items': [('capital-humain', 'Capital humain et marché du travail', ''),
             ('pauvrete-inegalites', 'Pauvreté, inégalités et inclusion', ''),
             ('climat-territoires', 'Climat, énergie et développement territorial', ''),
             ('secteurs-productifs', 'Secteurs productifs, investissements et politiques économiques', ''),
             ('gouvernance-institutions', 'Gouvernance et institutions', ''),
             ('digitalisation-ia', 'Digitalisation et intelligence artificielle', '')]},
  {'id': 'fonctionnement', 'h2': 'Fonctionnement', 'paras': [
    'Le coordinateur de chaque commission est un membre actif ou un membre junior désigné par le bureau. Des experts extérieurs peuvent participer aux travaux, sans voix délibérative.',
    'Chaque commission adresse un rapport d’activité au bureau au moins tous les six mois. Lorsqu’une activité mobilise plusieurs commissions, le bureau coordonne leur collaboration.']},
 ]},
 'ar': {'label': 'اللجان', 'title': 'لجان الجمعية',
        'dek': 'تتولى أربع لجان أفقية وست لجان قطاعية أنشطة الجمعية.', 'sections': [
  {'id': 'transversales', 'h2': 'اللجان الأفقية', 'paras': [
    'اللجان الأفقية لجان دائمة، أُحدثت بمجرد المصادقة على النظام الداخلي الذي تحدد مادته الحادية والعشرون اختصاصاتها.'],
   'items': [('projets-partenariats', 'المشاريع والشراكات', 'رصد طلبات العروض، وإعداد الأجوبة عنها، والعلاقات مع الجهات صاحبة الطلب والجهات المانحة.'),
             ('formation', 'التكوين وتنمية القدرات', 'المدارس الصيفية والورشات المنهجية وحلقات التكوين ومسارات تطوير الكفاءات والإشهاد عليها.'),
             ('evenements-publications', 'التظاهرات العلمية والنشر والتواصل', 'الندوات والمؤتمرات، ودفاتر البحث، ومذكرات السياسات، والموقع الإلكتروني، والنشرات الإخبارية، والتواصل المؤسساتي.'),
             ('donnees-ouvertes', 'المعطيات والمعطيات المفتوحة', 'قواعد المعطيات، والأخلاقيات، والجمع والمعالجة، والتوثيق وإعادة الإنتاج، والجودة، والمعطيات المفتوحة.')]},
  {'id': 'sectorielles', 'h2': 'اللجان القطاعية', 'paras': [
    'تعكس اللجان القطاعية كفاءات الأعضاء ومجالات اهتمامهم، وتطوّر الأنشطة العلمية وأعمال البحث في مجالاتها، في تكامل مع اللجان الأفقية.'],
   'items': [('capital-humain', 'الرأسمال البشري وسوق الشغل', ''),
             ('pauvrete-inegalites', 'الفقر والفوارق والإدماج', ''),
             ('climat-territoires', 'المناخ والطاقة والتنمية الترابية', ''),
             ('secteurs-productifs', 'القطاعات الإنتاجية والاستثمار والسياسات الاقتصادية', ''),
             ('gouvernance-institutions', 'الحكامة والمؤسسات', ''),
             ('digitalisation-ia', 'الرقمنة والذكاء الاصطناعي', '')]},
  {'id': 'fonctionnement', 'h2': 'سير عمل اللجان', 'paras': [
    'ينسق كل لجنة عضو عامل أو عضو شاب يعيّنه المكتب، ويمكن لخبراء من خارج الجمعية المشاركة في أشغالها دون صوت تقريري.',
    'ترفع كل لجنة تقرير نشاط إلى المكتب مرة كل ستة أشهر على الأقل، وحين يتطلب نشاط ما تدخّل عدة لجان، يتولى المكتب تنسيق عملها المشترك.']},
 ]},
 'en': {'label': 'Committees', 'title': 'Committees',
        'dek': 'AMCIPP’s work is carried by four cross-cutting committees and six sectoral committees.', 'sections': [
  {'id': 'transversales', 'h2': 'Cross-cutting committees', 'paras': [
    'The cross-cutting committees are permanent. They were created on the adoption of the internal rules, whose article 21 sets out their remit.'],
   'items': [('projets-partenariats', 'Projects and partnerships', 'Monitoring calls for tenders, preparing bids, and relations with commissioning bodies and funders.'),
             ('formation', 'Training and capacity development', 'Summer schools, methods workshops, training seminars, and skills development and certification tracks.'),
             ('evenements-publications', 'Scientific events, publications and communication', 'Conferences, research papers, policy briefs, the website, newsletters and institutional communication.'),
             ('donnees-ouvertes', 'Data and open data', 'Databases, ethics, collection, processing, documentation and replication, quality and open data.')]},
  {'id': 'sectorielles', 'h2': 'Sectoral committees', 'paras': [
    'The sectoral committees reflect the members’ expertise and interests. They develop scientific activities and research in their fields, in step with the cross-cutting committees.'],
   'items': [('capital-humain', 'Human capital and the labour market', ''),
             ('pauvrete-inegalites', 'Poverty, inequality and inclusion', ''),
             ('climat-territoires', 'Climate, energy and territorial development', ''),
             ('secteurs-productifs', 'Productive sectors, investment and economic policy', ''),
             ('gouvernance-institutions', 'Governance and institutions', ''),
             ('digitalisation-ia', 'Digitalisation and artificial intelligence', '')]},
  {'id': 'fonctionnement', 'h2': 'How committees work', 'paras': [
    'Each committee is coordinated by an active or junior member appointed by the executive board. Outside experts may take part in its work without a vote.',
    'Each committee reports to the executive board at least every six months. When an activity involves several committees, the board coordinates their work together.']},
 ]},
}

P['activites'] = {
 'fr': {'label': 'Activités', 'title': 'Activités', 'dek': 'Le colloque national et les rendez-vous scientifiques de l’association.', 'sections': [
  {'id': 'colloque', 'h2': 'Colloque national 2027', 'paras': [
    'L’AMCIPP organisera son colloque national en 2027.'],
   'soon': {'kind': 'milestones', 'lead': 'L’appel à contributions, le calendrier et le lieu seront publiés sur cette page et annoncés dans la rubrique Actualités.'}},
  {'id': 'agenda', 'h2': 'Agenda', 'events': True},
 ]},
 'ar': {'label': 'الأنشطة', 'title': 'الأنشطة', 'dek': 'الندوة الوطنية والمواعيد العلمية للجمعية.', 'sections': [
  {'id': 'colloque', 'h2': 'الندوة الوطنية 2027', 'paras': [
    'تنظم الجمعية ندوتها الوطنية سنة 2027.'],
   'soon': {'kind': 'milestones', 'lead': 'ستُنشر الدعوة إلى تقديم المساهمات والجدول الزمني ومكان الانعقاد في هذه الصفحة، ويُعلن عنها في ركن المستجدات.'}},
  {'id': 'agenda', 'h2': 'المواعيد', 'events': True},
 ]},
 'en': {'label': 'Events', 'title': 'Events', 'dek': 'The national conference and the association’s scientific meetings.', 'sections': [
  {'id': 'colloque', 'h2': 'National conference 2027', 'paras': [
    'AMCIPP will hold its national conference in 2027.'],
   'soon': {'kind': 'milestones', 'lead': 'The call for papers, the timetable and the venue will be published on this page and announced on the News page.'}},
  {'id': 'agenda', 'h2': 'Calendar', 'events': True},
 ]},
}

P['publications'] = {
 'fr': {'label': 'Publications', 'title': 'Publications de l’AMCIPP', 'dek': '', 'sections': [
  {'id': 'cahiers', 'h2': 'Cahiers de recherche et notes de politique', 'paras': [
    'Les cahiers de recherche, les notes de politique et les rapports publiés au nom de l’association sont validés par le conseil scientifique et d’éthique ou, à défaut, par un comité désigné par le président.',
    'L’association encourage la publication de tous les résultats, y compris non concluants, afin de limiter les biais de publication.'],
   'soon': {'kind': 'text', 'lead': 'Les premiers cahiers de recherche et notes de politique de l’AMCIPP paraîtront sur cette page.'}},
 ]},
 'ar': {'label': 'المنشورات', 'title': 'منشورات الجمعية', 'dek': '', 'sections': [
  {'id': 'cahiers', 'h2': 'دفاتر البحث ومذكرات السياسات', 'paras': [
    'تُعرض دفاتر البحث ومذكرات السياسات والتقارير التي تصدر باسم الجمعية على المجلس العلمي والأخلاقي للمصادقة، أو على لجنة يعيّنها الرئيس عند الاقتضاء.',
    'وتشجع الجمعية على نشر جميع النتائج، بما فيها غير الحاسمة، للحد من تحيز النشر.'],
   'soon': {'kind': 'text', 'lead': 'ستصدر في هذه الصفحة أولى دفاتر البحث ومذكرات السياسات التي تنشرها الجمعية.'}},
 ]},
 'en': {'label': 'Publications', 'title': 'AMCIPP publications', 'dek': '', 'sections': [
  {'id': 'cahiers', 'h2': 'Research papers and policy briefs', 'paras': [
    'Research papers, policy briefs and reports published in the association’s name are approved by the scientific and ethics council or, failing that, by a committee appointed by the president.',
    'The association encourages the publication of all results, including inconclusive ones, to limit publication bias.'],
   'soon': {'kind': 'text', 'lead': 'AMCIPP’s first research papers and policy briefs will appear on this page.'}},
 ]},
}

P['projets'] = {
 'fr': {'label': 'Projets', 'title': 'Projets et partenariats', 'dek': '', 'sections': [
  {'id': 'projets', 'h2': 'Projets', 'paras': [
    'Tout membre peut proposer un projet, de sa propre initiative ou à la suite d’une sollicitation ou d’un appel d’offres. Le président décide de l’engagement de l’association dans un délai de quinze jours, après avis, le cas échéant, du conseil scientifique et d’éthique.',
    'Lorsque le projet le permet, l’équipe associe au moins un membre junior, afin de renforcer les capacités nationales en évaluation.'],
   'soon': {'kind': 'milestones', 'lead': 'Les projets engagés par l’AMCIPP seront présentés sur cette page.'}},
  {'id': 'partenariats', 'h2': 'Partenariats', 'paras': [
    'Les laboratoires, les universités, les organisations non gouvernementales, les bureaux d’études et les organismes publics peuvent devenir membres institutionnels de l’association par convention.',
    'Les statuts prévoient la conclusion de conventions de partenariat avec des institutions et des organisations nationales et internationales.']},
 ]},
 'ar': {'label': 'المشاريع', 'title': 'المشاريع والشراكات', 'dek': '', 'sections': [
  {'id': 'projets', 'h2': 'المشاريع', 'paras': [
    'يمكن لكل عضو أن يقترح مشروعًا بمبادرة منه أو بناءً على طلب أو طلب عروض. ويقرر الرئيس التزام الجمعية بالمشروع داخل أجل خمسة عشر يومًا، بعد استشارة المجلس العلمي والأخلاقي عند الاقتضاء.',
    'وحين يسمح المشروع بذلك، يضم الفريق عضوًا شابًا على الأقل، تعزيزًا للقدرات الوطنية في مجال التقييم.'],
   'soon': {'kind': 'milestones', 'lead': 'ستُعرض في هذه الصفحة المشاريع التي تلتزم بها الجمعية.'}},
  {'id': 'partenariats', 'h2': 'الشراكات', 'paras': [
    'يمكن للمختبرات والجامعات والمنظمات غير الحكومية ومكاتب الدراسات والهيئات العمومية أن تصبح أعضاء مؤسساتيين في الجمعية بموجب اتفاقية.',
    'وينص القانون الأساسي على إبرام اتفاقيات شراكة مع المؤسسات والمنظمات الوطنية والدولية.']},
 ]},
 'en': {'label': 'Projects', 'title': 'Projects and partnerships', 'dek': '', 'sections': [
  {'id': 'projets', 'h2': 'Projects', 'paras': [
    'Any member may propose a project, on their own initiative or in response to a request or a call for tenders. The president decides within fifteen days whether the association takes it on, after consulting the scientific and ethics council where appropriate.',
    'Where the project allows, the team includes at least one junior member, to build national evaluation capacity.'],
   'soon': {'kind': 'milestones', 'lead': 'Projects taken on by AMCIPP will be presented on this page.'}},
  {'id': 'partenariats', 'h2': 'Partnerships', 'paras': [
    'Laboratories, universities, non-governmental organisations, consultancies and public bodies may become institutional members of the association by agreement.',
    'The statutes provide for partnership agreements with national and international institutions and organisations.']},
 ]},
}

P['commanditaires'] = {
 'fr': {'label': 'Espace commanditaires', 'title': 'Confier une évaluation d’impact à l’AMCIPP',
        'dek': 'Un ministère, une collectivité territoriale ou un bailleur de fonds peut commander une évaluation à l’AMCIPP. Le règlement intérieur fixe les règles de chaque mission.', 'sections': [
  {'id': 'independance', 'h2': 'Indépendance', 'paras': [
    'Les conclusions et les recommandations relèvent de la seule responsabilité de l’équipe d’évaluation. L’association ne s’engage que si le commanditaire n’exerce aucune influence sur les conclusions.',
    'Un membre ne peut évaluer ni un programme qu’il a conçu, mis en œuvre ou dirigé, ni un organisme dont il a été salarié ou administrateur au cours des trois dernières années. Chaque intervenant remplit une déclaration d’intérêts avant chaque projet.']},
  {'id': 'deroulement', 'h2': 'Déroulement d’une mission', 'steps': [
    'Une fiche d’opportunité précise l’objet, le commanditaire, le montant estimé, le délai, l’équipe pressentie et les risques.',
    'Le président décide de l’engagement de l’association dans un délai de quinze jours.',
    'Le bureau désigne un chef de projet. Chaque membre de l’équipe signe une convention de participation et une déclaration d’absence de conflit d’intérêts.',
    'Le chef de projet établit une note méthodologique, un budget et un chronogramme.',
    'La convention avec le commanditaire comporte une clause d’indépendance, les droits de publication, le régime des données, les obligations de confidentialité et le calendrier de paiement.',
    'La mission s’ouvre par une réunion de lancement, et un rapport d’étape accompagne chaque échéance contractuelle.']},
  {'id': 'donnees', 'h2': 'Données et éthique', 'paras': [
    'Les collectes respectent le consentement éclairé, la protection des personnes vulnérables et la loi n° 09-08, et les formalités auprès de la CNDP sont accomplies avant toute collecte.',
    'Les données sont pseudonymisées dès que possible, et les fichiers d’identification sont conservés séparément et chiffrés. Les données anonymisées et le code sont archivés pendant au moins cinq ans et peuvent servir à la réplication lorsque le contrat le permet.']},
  {'id': 'publication', 'h2': 'Publication des résultats', 'paras': [
    'Toute publication issue d’un projet mentionne l’association et le soutien du commanditaire, sauf stipulation contraire du contrat. L’association encourage la publication des résultats, y compris non concluants.']},
  {'id': 'contact-commanditaires', 'h2': 'Prendre contact', 'paras': ['Les demandes d’évaluation sont adressées à l’association par courriel.'], 'email': True},
 ]},
 'ar': {'label': 'طلب تقييم', 'title': 'تكليف الجمعية بتقييم الأثر',
        'dek': 'يمكن لوزارة أو جماعة ترابية أو جهة مانحة أن تطلب من الجمعية إنجاز تقييم. ويحدد النظام الداخلي قواعد كل مهمة.', 'sections': [
  {'id': 'independance', 'h2': 'الاستقلالية', 'paras': [
    'تقع الاستنتاجات والتوصيات على المسؤولية الحصرية لفريق التقييم، ولا تلتزم الجمعية بأي مهمة إلا إذا كانت الجهة صاحبة الطلب لا تمارس أي تأثير على الاستنتاجات.',
    'لا يجوز لعضو أن يقيّم برنامجًا صممه أو نفذه أو أداره، ولا هيئة كان أجيرًا فيها أو متصرفًا خلال السنوات الثلاث الأخيرة. ويملأ كل متدخل تصريحًا بالمصالح قبل كل مشروع.']},
  {'id': 'deroulement', 'h2': 'مراحل المهمة', 'steps': [
    'تحدد بطاقة فرصة موضوع المهمة والجهة صاحبة الطلب والمبلغ التقديري والأجل والفريق المقترح والمخاطر.',
    'يقرر الرئيس التزام الجمعية داخل أجل خمسة عشر يومًا.',
    'يعيّن المكتب رئيسًا للمشروع، ويوقع كل عضو في الفريق اتفاقية مشاركة وتصريحًا بانعدام تضارب المصالح.',
    'يعدّ رئيس المشروع مذكرة منهجية وميزانية وجدولًا زمنيًا.',
    'تتضمن الاتفاقية مع الجهة صاحبة الطلب بندًا للاستقلالية، وحقوق النشر، ونظام المعطيات، والتزامات السرية، وجدول الأداء.',
    'تنطلق المهمة باجتماع افتتاحي، ويرافق تقرير مرحلي كل أجل تعاقدي.']},
  {'id': 'donnees', 'h2': 'المعطيات والأخلاقيات', 'paras': [
    'تحترم عمليات جمع المعطيات الموافقة المستنيرة وحماية الأشخاص في وضعية هشاشة والقانون رقم 09-08، وتُستكمل الإجراءات لدى اللجنة الوطنية لمراقبة حماية المعطيات ذات الطابع الشخصي قبل أي جمع.',
    'تُعالج المعطيات بأسماء مستعارة في أقرب وقت، وتُحفظ ملفات التعريف منفصلة ومشفرة. وتُؤرشف المعطيات المجهولة الهوية والشيفرة البرمجية خمس سنوات على الأقل، ويمكن استعمالها لإعادة التحليل حين يسمح العقد بذلك.']},
  {'id': 'publication', 'h2': 'نشر النتائج', 'paras': [
    'يذكر كل منشور ناتج عن مشروع اسم الجمعية ودعم الجهة صاحبة الطلب، ما لم ينص العقد على خلاف ذلك. وتشجع الجمعية على نشر النتائج، بما فيها غير الحاسمة.']},
  {'id': 'contact-commanditaires', 'h2': 'التواصل', 'paras': ['تُوجَّه طلبات التقييم إلى الجمعية عبر البريد الإلكتروني.'], 'email': True},
 ]},
 'en': {'label': 'Commissioning', 'title': 'Commission an impact evaluation from AMCIPP',
        'dek': 'A ministry, a local authority or a funder can commission an evaluation from AMCIPP. The internal rules set out the terms of every assignment.', 'sections': [
  {'id': 'independance', 'h2': 'Independence', 'paras': [
    'Conclusions and recommendations are the sole responsibility of the evaluation team. The association takes on an assignment only if the commissioning body exerts no influence over the conclusions.',
    'No member may evaluate a programme they designed, implemented or directed, or an organisation that employed them or had them on its board in the previous three years. Every contributor completes a declaration of interests before each project.']},
  {'id': 'deroulement', 'h2': 'How an assignment runs', 'steps': [
    'An opportunity sheet sets out the subject, the commissioning body, the estimated budget, the deadline, the proposed team and the risks.',
    'The president decides within fifteen days whether the association takes the assignment on.',
    'The executive board appoints a project lead. Every team member signs a participation agreement and a declaration of no conflict of interest.',
    'The project lead prepares a methodological note, a budget and a timetable.',
    'The agreement with the commissioning body includes an independence clause, publication rights, the data regime, confidentiality obligations and the payment schedule.',
    'The assignment opens with a kick-off meeting, and a progress report accompanies each contractual milestone.']},
  {'id': 'donnees', 'h2': 'Data and ethics', 'paras': [
    'Data collection respects informed consent, the protection of vulnerable people and Moroccan Law 09-08, and the formalities with the national data protection authority (CNDP) are completed before any collection.',
    'Data are pseudonymised as early as possible, and identification files are kept separately and encrypted. Anonymised data and code are archived for at least five years and may be used for replication where the contract allows.']},
  {'id': 'publication', 'h2': 'Publishing results', 'paras': [
    'Every publication arising from a project acknowledges the association and the support of the commissioning body, unless the contract states otherwise. The association encourages the publication of results, including inconclusive ones.']},
  {'id': 'contact-commanditaires', 'h2': 'Get in touch', 'paras': ['Requests for evaluations can be sent to the association by email.'], 'email': True},
 ]},
}

P['adhesion'] = {
 'fr': {'label': 'Adhésion', 'title': 'Devenir membre de l’AMCIPP',
        'dek': 'L’adhésion est ouverte aux chercheurs et aux praticiens de l’évaluation, sur dossier examiné par le bureau.', 'sections': [
  {'id': 'categories', 'h2': 'Catégories de membres', 'items': [
    ('actifs', 'Membres actifs', 'Enseignants-chercheurs, chercheurs, docteurs et professionnels justifiant d’une expérience en suivi-évaluation ou en économie du développement. Ils votent à l’assemblée générale et deviennent éligibles au bureau après un an d’ancienneté.'),
    ('juniors', 'Membres juniors', 'Doctorants, titulaires d’un master et étudiants de master dans les disciplines de l’association. Ils votent à l’assemblée générale. Les doctorants sont éligibles au bureau, et les étudiants de master peuvent siéger dans les commissions. Un membre junior devient membre actif, sur simple demande, à l’obtention de son doctorat ou de son premier emploi qualifié.'),
    ('institutionnels', 'Membres institutionnels', 'Laboratoires, universités, organisations non gouvernementales, bureaux d’études et organismes publics liés par convention. Chacun dispose d’une voix à l’assemblée générale, exprimée par un représentant désigné.'),
    ('honoraires', 'Membres honoraires', 'Personnalités ayant rendu des services éminents à l’évaluation ou à l’association. Ils siègent avec voix consultative.')]},
  {'id': 'procedure', 'h2': 'Procédure', 'paras': [
    'La demande est adressée au secrétaire général, accompagnée d’une copie de la carte nationale d’identité ou du passeport, d’un CV court et d’un consentement au traitement des données personnelles. Le parrainage par un membre est possible, sans être obligatoire.',
    'Le bureau statue dans un délai de soixante jours. L’adhésion devient effective au paiement du droit d’entrée et de la première cotisation.']},
  {'id': 'donnees-adhesion', 'h2': 'Données personnelles', 'paras': [
    'Les données transmises avec une demande d’adhésion sont traitées conformément à la loi n° 09-08 relative à la protection des personnes physiques à l’égard du traitement des données à caractère personnel.']},
  {'id': 'contact-adhesion', 'h2': 'Prendre contact', 'paras': ['Les questions sur l’adhésion peuvent être adressées à l’association par courriel.'], 'email': True},
 ]},
 'ar': {'label': 'الانخراط', 'title': 'الانخراط في الجمعية',
        'dek': 'الانخراط مفتوح للباحثين وممارسي التقييم، بناءً على ملف يدرسه المكتب المسير.', 'sections': [
  {'id': 'categories', 'h2': 'فئات الأعضاء', 'items': [
    ('actifs', 'الأعضاء العاملون', 'الأساتذة الباحثون والباحثون والدكاترة والمهنيون الذين يثبتون تجربة في التتبع والتقييم أو في اقتصاد التنمية. يصوّتون في الجمع العام، ويصبحون مؤهلين لعضوية المكتب بعد سنة من الأقدمية.'),
    ('juniors', 'الأعضاء الشباب', 'طلبة الدكتوراه وحاملو الماستر وطلبة الماستر في تخصصات الجمعية. يصوّتون في الجمع العام، ويحق لطلبة الدكتوراه الترشح لعضوية المكتب، ولطلبة الماستر العضوية في اللجان. ويصبح العضو الشاب عضوًا عاملًا بمجرد طلب عند حصوله على الدكتوراه أو على أول عمل مؤهل.'),
    ('institutionnels', 'الأعضاء المؤسساتيون', 'المختبرات والجامعات والمنظمات غير الحكومية ومكاتب الدراسات والهيئات العمومية المرتبطة باتفاقية. لكل منها صوت واحد في الجمع العام يعبّر عنه ممثل معيّن.'),
    ('honoraires', 'الأعضاء الشرفيون', 'شخصيات قدمت خدمات جليلة للتقييم أو للجمعية، ولها صوت استشاري.')]},
  {'id': 'procedure', 'h2': 'المسطرة', 'paras': [
    'يُوجَّه الطلب إلى الكاتب العام مرفقًا بنسخة من البطاقة الوطنية أو جواز السفر وسيرة ذاتية مختصرة وموافقة على معالجة المعطيات الشخصية. ويمكن أن يزكّي الطلبَ عضوٌ في الجمعية دون أن يكون ذلك إلزاميًا.',
    'يبتّ المكتب في الطلب داخل أجل ستين يومًا، ويصبح الانخراط نافذًا بعد أداء واجب الانخراط والاشتراك الأول.']},
  {'id': 'donnees-adhesion', 'h2': 'المعطيات الشخصية', 'paras': [
    'تُعالج المعطيات المرفقة بطلب الانخراط وفق القانون رقم 09-08 المتعلق بحماية الأشخاص الذاتيين تجاه معالجة المعطيات ذات الطابع الشخصي.']},
  {'id': 'contact-adhesion', 'h2': 'التواصل', 'paras': ['يمكن توجيه الأسئلة المتعلقة بالانخراط إلى الجمعية عبر البريد الإلكتروني.'], 'email': True},
 ]},
 'en': {'label': 'Membership', 'title': 'Become a member of AMCIPP',
        'dek': 'Membership is open to researchers and evaluation practitioners, on an application reviewed by the executive board.', 'sections': [
  {'id': 'categories', 'h2': 'Membership categories', 'items': [
    ('actifs', 'Active members', 'Academics, researchers, PhD holders and professionals with experience in monitoring and evaluation or in development economics. They vote at the general assembly and may stand for the executive board after one year of membership.'),
    ('juniors', 'Junior members', 'Doctoral students, master’s graduates and master’s students in the association’s disciplines. They vote at the general assembly. Doctoral students may stand for the executive board, and master’s students may sit on committees. A junior member becomes an active member on request on obtaining a doctorate or a first qualified job.'),
    ('institutionnels', 'Institutional members', 'Laboratories, universities, non-governmental organisations, consultancies and public bodies bound by agreement. Each has one vote at the general assembly, cast by an appointed representative.'),
    ('honoraires', 'Honorary members', 'People who have rendered outstanding service to evaluation or to the association. They take part in an advisory capacity.')]},
  {'id': 'procedure', 'h2': 'How to apply', 'paras': [
    'Applications are sent to the secretary general with a copy of a national identity card or passport, a short CV and consent to the processing of personal data. Sponsorship by a member is possible but not required.',
    'The executive board decides within sixty days. Membership takes effect on payment of the entry fee and the first annual subscription.']},
  {'id': 'donnees-adhesion', 'h2': 'Personal data', 'paras': [
    'Data sent with a membership application are processed in accordance with Moroccan Law 09-08 on the protection of individuals with regard to the processing of personal data.']},
  {'id': 'contact-adhesion', 'h2': 'Get in touch', 'paras': ['Questions about membership can be sent to the association by email.'], 'email': True},
 ]},
}


P['veille'] = {
 # The publications note says "eight journals": build.py stops if veille.JOURNALS no longer has eight entries.
 'fr': {'label': 'Veille', 'title': 'Veille sur l’évaluation des politiques publiques',
        'dek': 'Ce qui paraît sur l’évaluation, actualisé chaque jour, avec les prix Nobel d’économie, les textes fondateurs de la discipline et les réformes engagées au Maroc.', 'sections': [
  {'id': 'nouvelles', 'h2': 'Actualité', 'feed': 'news'},
  {'id': 'publications', 'h2': 'Publications récentes', 'feed': 'papers', 'subs': ('Sur le Maroc', 'Dans les revues de l’évaluation'),
   'note': 'Sélection automatique, actualisée chaque jour à partir des notices Crossref de huit revues et d’une recherche consacrée au Maroc. Dernière mise à jour le {date}.'},
  {'id': 'nobel', 'h2': 'Prix Nobel d’économie', 'nobel': True},
  {'id': 'fondateurs', 'h2': 'Les fondateurs', 'founders': True},
  {'id': 'reformes', 'h2': 'Réformes au Maroc', 'reforms': True},
 ]},
 'ar': {'label': 'الرصد', 'title': 'رصد تقييم السياسات العمومية',
        'dek': 'ما يُنشر عن التقييم، محيَّنًا كل يوم، إلى جانب جوائز نوبل في الاقتصاد، والنصوص المؤسِّسة لهذا الحقل، والإصلاحات الجارية في المغرب.', 'sections': [
  {'id': 'nouvelles', 'h2': 'المستجدات', 'feed': 'news'},
  {'id': 'publications', 'h2': 'أحدث المنشورات العلمية', 'feed': 'papers', 'subs': ('عن المغرب', 'في مجلات التقييم'),
   'note': 'اختيار آلي يُحيَّن كل يوم انطلاقًا من بيانات Crossref الخاصة بثماني مجلات علمية وببحث مخصص للمغرب. آخر تحيين: {date}.'},
  {'id': 'nobel', 'h2': 'جوائز نوبل في الاقتصاد', 'nobel': True},
  {'id': 'fondateurs', 'h2': 'المؤسسون', 'founders': True},
  {'id': 'reformes', 'h2': 'الإصلاحات في المغرب', 'reforms': True},
 ]},
 'en': {'label': 'Evaluation watch', 'title': 'Policy evaluation watch',
        'dek': 'What is being published on evaluation, refreshed daily, alongside the Nobel prizes in economics, the founding texts of the field and Morocco’s reforms.', 'sections': [
  {'id': 'nouvelles', 'h2': 'News', 'feed': 'news'},
  {'id': 'publications', 'h2': 'Recent research', 'feed': 'papers', 'subs': ('On Morocco', 'In evaluation journals'),
   'note': 'Selected automatically and refreshed daily from the Crossref records of eight journals and a search focused on Morocco. Last updated {date}.'},
  {'id': 'nobel', 'h2': 'Nobel prizes in economics', 'nobel': True},
  {'id': 'fondateurs', 'h2': 'Founders', 'founders': True},
  {'id': 'reformes', 'h2': 'Reforms in Morocco', 'reforms': True},
 ]},
}

# ---------------------------------------------------------------- S14: journal and legal pages (review: True shows the
# "to be approved by the board" note until the bureau validates the text)
_DOMAINS = ['commissions#capital-humain', 'commissions#pauvrete-inegalites', 'commissions#climat-territoires',
            'commissions#secteurs-productifs', 'commissions#gouvernance-institutions', 'commissions#digitalisation-ia']

P['revue'] = {
 'fr': {'label': 'Revue', 'title': 'African Review of Development Economics and Quantitative Policy Evaluation', 'review': True,
        'dek': 'La revue scientifique de l’AMCIPP est en préparation. Son lancement et son appel à articles seront annoncés dans la rubrique Actualités.',
        'sections': [
  {'id': 'projet', 'h2': 'Le projet', 'paras': [
    'Les statuts de l’association prévoient la publication de certains travaux universitaires, d’études, de rapports et de périodiques (article 4). La revue sera le périodique scientifique de l’AMCIPP. Le bureau en a adopté le titre le 28 novembre 2026.',
    'Elle servira la mission de l’association : promouvoir et valoriser la recherche en économie du développement et en évaluation d’impact, et diffuser la culture des politiques fondées sur les preuves.']},
  {'id': 'domaines', 'h2': 'Domaines', 'paras': [
    'Les domaines envisagés sont ceux des six commissions sectorielles de l’association, avec toutes les méthodes de l’évaluation d’impact.'],
   'links': _DOMAINS},
  {'id': 'regles', 'h2': 'Règles de publication', 'paras': [
    'La charte éditoriale de la revue reste à adopter. Voici les règles qui encadrent déjà les publications de l’association.'],
   'items': [
    ('pairs', 'Relecture par les pairs', 'Le conseil scientifique et d’éthique organise la relecture des livrables par les pairs (règlement intérieur, article 24). Il valide les publications faites au nom de l’association, ou à défaut un comité désigné par le président (article 52).'),
    ('resultats', 'Résultats non concluants', 'L’association encourage la publication des résultats, y compris non concluants, afin de limiter les biais de publication (article 52).'),
    ('integrite', 'Intégrité', 'La fabrication ou la falsification de données, le plagiat et la manipulation de résultats constituent des fautes graves (article 49).'),
    ('replication', 'Réplication', 'Les données anonymisées et le code des projets sont archivés pendant au moins cinq ans après leur clôture et peuvent être partagés à des fins de réplication lorsque le contrat le permet (article 51).'),
    ('auteurs', 'Auteurs', 'L’ordre des auteurs reflète la contribution scientifique effective de chacun (article 52).'),
    ('interets', 'Conflits d’intérêts', 'Le conseil scientifique et d’éthique instruit les déclarations de conflit d’intérêts (article 24).')]},
  {'id': 'soumissions', 'h2': 'Soumissions',
   'soon': {'kind': 'text', 'lead': 'Les soumissions ne sont pas encore ouvertes.', 'more': 'Les consignes aux auteurs et l’appel à articles seront publiés sur cette page et annoncés dans la rubrique Actualités.'},
   'more': ('actualites', 'Toutes les actualités')},
 ]},
 'ar': {'label': 'المجلة', 'title': 'African Review of Development Economics and Quantitative Policy Evaluation', 'review': True,
        'dek': 'المجلة العلمية للجمعية قيد الإعداد، وسيُعلن في ركن المستجدات عن إطلاقها وعن الدعوة إلى تقديم المقالات.',
        'sections': [
  {'id': 'projet', 'h2': 'المشروع', 'paras': [
    'ينص القانون الأساسي للجمعية على نشر بعض البحوث والدراسات الجامعية والتقارير والدوريات (المادة 4). وستكون المجلة الدورية العلمية للجمعية. وقد اعتمد المكتب عنوانها يوم 28 نونبر 2026.',
    'وستخدم رسالة الجمعية: النهوض بالبحث في اقتصاد التنمية وتقييم الأثر وتثمينه، ونشر ثقافة السياسات المبنية على الأدلة.']},
  {'id': 'domaines', 'h2': 'المجالات', 'paras': [
    'المجالات المتوخاة هي مجالات اللجان القطاعية الست للجمعية، مع كل مناهج تقييم الأثر.'],
   'links': _DOMAINS},
  {'id': 'regles', 'h2': 'قواعد النشر', 'paras': [
    'لم يُعتمد بعدُ الميثاق التحريري للمجلة. وفيما يلي القواعد التي تؤطر حاليًا منشورات الجمعية.'],
   'items': [
    ('pairs', 'التحكيم العلمي', 'ينظم المجلس العلمي والأخلاقي تحكيم الأعمال المنجزة من طرف النظراء (النظام الداخلي، المادة 24)، ويصادق على المنشورات الصادرة باسم الجمعية، وإلا تولت ذلك لجنة خاصة يعيّنها الرئيس (المادة 52).'),
    ('resultats', 'النتائج غير الحاسمة', 'تشجع الجمعية نشر النتائج، بما فيها النتائج غير الحاسمة، للحد من تحيز النشر (المادة 52).'),
    ('integrite', 'النزاهة العلمية', 'تُعتبر أخطاءً جسيمة اختلاقُ المعطيات أو تزويرها، والسرقة العلمية، والتلاعب بالنتائج (المادة 49).'),
    ('replication', 'إعادة الإنتاج', 'تُحفظ المعطيات مجهولة الهوية وشفرة البرمجة الخاصة بالمشاريع خمس سنوات على الأقل بعد اختتامها، ويمكن تقاسمها لأغراض إعادة الإنتاج إذا سمح العقد بذلك (المادة 51).'),
    ('auteurs', 'المؤلفون', 'يعكس ترتيب المؤلفين المساهمة العلمية الفعلية لكل منهم (المادة 52).'),
    ('interets', 'تضارب المصالح', 'يدرس المجلس العلمي والأخلاقي التصريحات بتضارب المصالح (المادة 24).')]},
  {'id': 'soumissions', 'h2': 'تقديم المقالات',
   'soon': {'kind': 'text', 'lead': 'لم يُفتح بعدُ باب تقديم المقالات.', 'more': 'ستُنشر توجيهات المؤلفين والدعوة إلى تقديم المقالات في هذه الصفحة، ويُعلن عنها في ركن المستجدات.'},
   'more': ('actualites', 'كل المستجدات')},
 ]},
 'en': {'label': 'Journal', 'title': 'African Review of Development Economics and Quantitative Policy Evaluation', 'review': True,
        'dek': 'AMCIPP’s scientific journal is in preparation. Its launch and its call for papers will be announced on the News page.',
        'sections': [
  {'id': 'projet', 'h2': 'The project', 'paras': [
    'The association’s statutes provide for the publication of selected academic work, studies, reports and periodicals (article 4). The journal will be AMCIPP’s scientific periodical. The bureau adopted its title on 28 November 2026.',
    'It will serve the association’s mission: to promote research in development economics and impact evaluation, and to spread a culture of evidence-based policy.']},
  {'id': 'domaines', 'h2': 'Fields', 'paras': [
    'The fields under consideration are those of the association’s six sectoral committees, with every method of impact evaluation.'],
   'links': _DOMAINS},
  {'id': 'regles', 'h2': 'Publication rules', 'paras': [
    'The journal’s editorial charter has yet to be adopted. These are the rules that already govern the association’s publications.'],
   'items': [
    ('pairs', 'Peer review', 'The scientific and ethics council organises peer review of deliverables (internal rules, article 24). It approves publications issued in the association’s name, or failing that an ad hoc committee appointed by the president does (article 52).'),
    ('resultats', 'Inconclusive results', 'The association encourages the publication of results, inconclusive ones included, to limit publication bias (article 52).'),
    ('integrite', 'Integrity', 'Fabricating or falsifying data, plagiarism and manipulating results are serious misconduct (article 49).'),
    ('replication', 'Replication', 'Anonymised data and project code are archived for at least five years after the project closes and may be shared for replication where the contract allows (article 51).'),
    ('auteurs', 'Authorship', 'The order of authors reflects each author’s actual scientific contribution (article 52).'),
    ('interets', 'Conflicts of interest', 'The scientific and ethics council examines declarations of conflicts of interest (article 24).')]},
  {'id': 'soumissions', 'h2': 'Submissions',
   'soon': {'kind': 'text', 'lead': 'Submissions are not open yet.', 'more': 'Guidelines for authors and the call for papers will be posted on this page and announced on the News page.'},
   'more': ('actualites', 'All news')},
 ]},
}

P['mentions'] = {
 'fr': {'label': 'Informations légales', 'title': 'Mentions légales', 'review': True, 'dek': 'L’éditeur et l’hébergeur de ce site.', 'sections': [
  {'id': 'editeur', 'h2': 'Éditeur', 'items': [
    ('association', 'Association', 'Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP), association à but non lucratif constituée conformément au dahir n° 1-58-376 du 15 novembre 1958 relatif au droit d’association, tel que modifié et complété par la loi n° 75-00.'),
    ('contact', 'Contact', '{email}'),
    ('responsable', 'Responsable de la publication', 'Pr Abdellatif Chatri, président de l’association.')]},
  {'id': 'hebergement', 'h2': 'Hébergement', 'paras': [
    'GitHub, Inc. (service GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.']},
  {'id': 'propriete', 'h2': 'Propriété intellectuelle', 'paras': [
    'Les textes et les photographies publiés sur ce site appartiennent à l’AMCIPP ou à leurs auteurs. Le nom, le sigle et le logo de l’association ne peuvent être utilisés qu’avec l’autorisation du président (règlement intérieur, article 53).',
    'Les polices Source Sans 3, IBM Plex Sans et IBM Plex Sans Arabic sont distribuées sous la licence SIL Open Font License 1.1.']},
  {'id': 'liens', 'h2': 'Liens externes', 'paras': [
    'Les pages Actualités et Veille renvoient vers des articles et des documents publiés par d’autres. Les articles de la rubrique Actualités en résument le contenu et citent leurs sources ; la liste de publications récentes de la Veille est établie automatiquement. L’association ne répond pas du contenu des sites vers lesquels elle renvoie.']},
 ]},
 'ar': {'label': 'معلومات قانونية', 'title': 'البيانات القانونية', 'review': True, 'dek': 'ناشر هذا الموقع والجهة التي تستضيفه.', 'sections': [
  {'id': 'editeur', 'h2': 'الناشر', 'items': [
    ('association', 'الجمعية', 'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية (AMCIPP)، جمعية لا تسعى إلى الربح، أُسست طبقًا لمقتضيات الظهير الشريف رقم 1.58.376 الصادر بتاريخ 3 جمادى الأولى 1378 (15 نونبر 1958) المتعلق بتنظيم حق تأسيس الجمعيات، كما تم تعديله وتتميمه بموجب القانون رقم 75.00.'),
    ('contact', 'الاتصال', '{email}'),
    ('responsable', 'مسؤول النشر', 'الأستاذ عبداللطيف الشطري، رئيس الجمعية.')]},
  {'id': 'hebergement', 'h2': 'الاستضافة', 'paras': [
    'شركة GitHub, Inc.‎ (خدمة GitHub Pages)، 88 Colin P. Kelly Jr. Street، سان فرانسيسكو، كاليفورنيا 94107، الولايات المتحدة الأمريكية.']},
  {'id': 'propriete', 'h2': 'الملكية الفكرية', 'paras': [
    'النصوص والصور المنشورة في هذا الموقع ملك للجمعية أو لأصحابها. ولا يجوز استعمال اسم الجمعية أو مختصرها أو شعارها إلا بإذن من الرئيس (النظام الداخلي، المادة 53).',
    'تُوزَّع الخطوط Source Sans 3 وIBM Plex Sans وIBM Plex Sans Arabic برخصة SIL Open Font License 1.1.']},
  {'id': 'liens', 'h2': 'الروابط الخارجية', 'paras': [
    'تحيل صفحتا المستجدات والرصد على مقالات ووثائق نشرها آخرون. وتلخّص مقالات ركن المستجدات مضمونها وتذكر مصادرها، فيما يجري اختيار أحدث المنشورات العلمية في صفحة الرصد آليًا. ولا تتحمل الجمعية مسؤولية محتوى المواقع التي تحيل عليها.']},
 ]},
 'en': {'label': 'Legal information', 'title': 'Legal notice', 'review': True, 'dek': 'The publisher and the host of this site.', 'sections': [
  {'id': 'editeur', 'h2': 'Publisher', 'items': [
    ('association', 'Association', 'Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP), a non-profit association formed under dahir no. 1-58-376 of 15 November 1958 on the right of association, as amended and supplemented by Law 75-00.'),
    ('contact', 'Contact', '{email}'),
    ('responsable', 'Responsible for publication', 'Professor Abdellatif Chatri, president of the association.')]},
  {'id': 'hebergement', 'h2': 'Hosting', 'paras': [
    'GitHub, Inc. (GitHub Pages service), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States.']},
  {'id': 'propriete', 'h2': 'Intellectual property', 'paras': [
    'The texts and photographs published on this site belong to AMCIPP or to their authors. The association’s name, acronym and logo may be used only with the president’s permission (internal rules, article 53).',
    'The typefaces Source Sans 3, IBM Plex Sans and IBM Plex Sans Arabic are distributed under the SIL Open Font License 1.1.']},
  {'id': 'liens', 'h2': 'External links', 'paras': [
    'The News and evaluation watch pages link to articles and documents published by others. The articles in News summarise them and cite their sources; the watch’s list of recent research is selected automatically. The association is not responsible for the content of the sites it links to.']},
 ]},
}

P['confidentialite'] = {
 'fr': {'label': 'Informations légales', 'title': 'Confidentialité', 'review': True, 'dek': 'Les données personnelles que le site recueille, et l’usage qui en est fait.', 'sections': [
  {'id': 'responsable', 'h2': 'Responsable du traitement', 'paras': [
    'L’AMCIPP, l’association qui édite ce site. Pour toute question sur vos données, écrivez à {email}.']},
  {'id': 'donnees', 'h2': 'Données recueillies', 'items': [
    ('adhesion', 'Demandes d’adhésion', 'Le formulaire d’adhésion et ses pièces (copie de la carte nationale d’identité ou du passeport, CV court, consentement au traitement des données) sont adressés au secrétaire général (règlement intérieur, article 6). Ils servent à l’examen de la demande et à la tenue du registre des membres.'),
    ('messages', 'Messages', 'Les courriels envoyés à l’adresse de contact servent seulement à vous répondre.'),
    ('journaux', 'Journaux de l’hébergeur', 'L’hébergeur, GitHub, enregistre l’adresse IP des visiteurs à des fins de sécurité, qu’ils aient ou non un compte GitHub.')]},
  {'id': 'cookies', 'h2': 'Cookies et mesure d’audience', 'paras': [
    'Le site ne dépose aucun cookie et ne mesure pas son audience. Ses polices de caractères sont servies par le site lui-même, et la recherche fonctionne dans votre navigateur, sans transmettre les mots que vous saisissez.']},
  {'id': 'droits', 'h2': 'Vos droits', 'paras': [
    'La loi n° 09-08 relative à la protection des personnes physiques à l’égard du traitement des données à caractère personnel vous donne un droit d’accès, de rectification et d’opposition. Pour l’exercer, écrivez à {email}.',
    'Vous pouvez aussi saisir la Commission nationale de contrôle de la protection des données à caractère personnel (CNDP), www.cndp.ma.']},
  {'id': 'declaration', 'h2': 'Déclaration à la CNDP', 'paras': [
    'Conformément à l’article 50 du règlement intérieur, l’association accomplit les formalités préalables auprès de la CNDP avant toute collecte. Le numéro de déclaration sera publié sur cette page dès son obtention.']},
 ]},
 'ar': {'label': 'معلومات قانونية', 'title': 'حماية المعطيات الشخصية', 'review': True, 'dek': 'المعطيات الشخصية التي يجمعها الموقع، وكيفية استعمالها.', 'sections': [
  {'id': 'responsable', 'h2': 'المسؤول عن المعالجة', 'paras': [
    'الجمعية التي تنشر هذا الموقع. لكل سؤال يتعلق بمعطياتكم، راسلونا على {email}.']},
  {'id': 'donnees', 'h2': 'المعطيات المجمعة', 'items': [
    ('adhesion', 'طلبات الانخراط', 'تُوجَّه استمارة الانخراط ومرفقاتها (نسخة من البطاقة الوطنية للتعريف أو جواز السفر، وسيرة ذاتية مختصرة، والموافقة على معالجة المعطيات) إلى الكاتب العام (النظام الداخلي، المادة 6)، وتُستعمل لدراسة الطلب ومسك سجل الأعضاء.'),
    ('messages', 'الرسائل', 'تُستعمل الرسائل الموجهة إلى عنوان الاتصال للرد عليكم فقط.'),
    ('journaux', 'سجلات المستضيف', 'تسجل الجهة المستضيفة، GitHub، عنوان IP للزوار لأغراض أمنية، سواء كان لهم حساب في GitHub أم لا.')]},
  {'id': 'cookies', 'h2': 'ملفات تعريف الارتباط وقياس الزيارات', 'paras': [
    'لا يضع الموقع أي ملف لتعريف الارتباط ولا يقيس عدد زواره. وتُحمَّل خطوطه من الموقع نفسه، ويعمل البحث داخل متصفحكم دون إرسال الكلمات التي تكتبونها.']},
  {'id': 'droits', 'h2': 'حقوقكم', 'paras': [
    'يخولكم القانون رقم 09.08 المتعلق بحماية الأشخاص الذاتيين تجاه معالجة المعطيات ذات الطابع الشخصي حق الولوج والتصحيح والتعرض. ولممارسته، راسلونا على {email}.',
    'ويمكنكم أيضًا اللجوء إلى اللجنة الوطنية لمراقبة حماية المعطيات ذات الطابع الشخصي، www.cndp.ma.']},
  {'id': 'declaration', 'h2': 'التصريح لدى اللجنة الوطنية', 'paras': [
    'طبقًا للمادة 50 من النظام الداخلي، تستوفي الجمعية الإجراءات المسبقة لدى اللجنة الوطنية قبل أي جمع للمعطيات. وسيُنشر رقم التصريح في هذه الصفحة فور الحصول عليه.']},
 ]},
 'en': {'label': 'Legal information', 'title': 'Privacy', 'review': True, 'dek': 'The personal data this site collects, and what is done with it.', 'sections': [
  {'id': 'responsable', 'h2': 'Data controller', 'paras': [
    'AMCIPP, the association that publishes this site. For any question about your data, write to {email}.']},
  {'id': 'donnees', 'h2': 'Data collected', 'items': [
    ('adhesion', 'Membership applications', 'The application form and its attachments (a copy of a national identity card or passport, a short CV and consent to data processing) go to the secretary general (internal rules, article 6). They are used to examine the application and to keep the register of members.'),
    ('messages', 'Messages', 'Emails sent to the contact address are used only to reply to you.'),
    ('journaux', 'Host’s logs', 'The host, GitHub, records visitors’ IP addresses for security purposes, whether or not they have a GitHub account.')]},
  {'id': 'cookies', 'h2': 'Cookies and audience measurement', 'paras': [
    'The site sets no cookies and does not measure its audience. Its typefaces are served by the site itself, and the search runs in your browser without sending the words you type.']},
  {'id': 'droits', 'h2': 'Your rights', 'paras': [
    'Law 09-08 on the protection of individuals with regard to the processing of personal data gives you a right of access, rectification and objection. To exercise it, write to {email}.',
    'You may also refer the matter to the National Commission for the Control of Personal Data Protection (CNDP), www.cndp.ma.']},
  {'id': 'declaration', 'h2': 'Declaration to the CNDP', 'paras': [
    'Under article 50 of the internal rules, the association completes the prior formalities with the CNDP before any collection of data. The declaration number will be published on this page once it is issued.']},
 ]},
}

P['accessibilite'] = {
 'fr': {'label': 'Informations légales', 'title': 'Accessibilité', 'review': True, 'dek': 'Ce que le site fait pour être utilisable par tous, et ce qui reste à vérifier.', 'sections': [
  {'id': 'objectif', 'h2': 'Objectif', 'paras': [
    'Le site vise le niveau AA des Règles pour l’accessibilité des contenus web (WCAG 2.2).']},
  {'id': 'verifications', 'h2': 'Vérifications', 'paras': [
    'Le 18 décembre 2026, dix-sept pages types, en français, en arabe et en anglais, ont été testées sur écran d’ordinateur et de téléphone avec l’outil axe-core (règles WCAG 2.2 A et AA) : aucune non-conformité n’a été relevée. Ces tests automatiques ne couvrent qu’une partie des critères, et un audit manuel complet reste à faire.']},
  {'id': 'mesures', 'h2': 'Ce que le site prévoit', 'items': [
    ('clavier', 'Clavier', 'Toutes les pages se parcourent au clavier. Les menus s’ouvrent avec Entrée et se ferment avec Échap.'),
    ('langues', 'Langues', 'La langue et le sens d’écriture sont déclarés pour chaque page et pour chaque titre cité dans une autre langue.'),
    ('mouvement', 'Mouvement', 'Les animations s’arrêtent lorsque le système demande de réduire les mouvements.'),
    ('contraste', 'Contrastes', 'Les couleurs du texte respectent les rapports de contraste minimaux.')]},
  {'id': 'limites', 'h2': 'Limites connues', 'paras': [
    'Les documents externes vers lesquels renvoie la page Veille, dont des fichiers PDF, ne relèvent pas de l’association et peuvent ne pas être accessibles.']},
  {'id': 'signaler', 'h2': 'Signaler un problème', 'paras': [
    'Si un contenu vous est inaccessible, écrivez à {email} en indiquant la page concernée. L’association vous répondra et vous transmettra l’information sous une autre forme.']},
 ]},
 'ar': {'label': 'معلومات قانونية', 'title': 'إمكانية الولوج', 'review': True, 'dek': 'ما يقوم به الموقع ليكون في متناول الجميع، وما يبقى التحقق منه.', 'sections': [
  {'id': 'objectif', 'h2': 'الهدف', 'paras': [
    'يستهدف الموقع المستوى AA من إرشادات إمكانية الولوج إلى محتوى الويب (WCAG 2.2).']},
  {'id': 'verifications', 'h2': 'الاختبارات', 'paras': [
    'يوم 18 دجنبر 2026، اختُبرت سبع عشرة صفحة نموذجية بالعربية والفرنسية والإنجليزية، على شاشة الحاسوب والهاتف، بأداة axe-core (قواعد WCAG 2.2 من المستويين A وAA)، ولم يُرصد أي إخلال. ولا تغطي هذه الاختبارات الآلية إلا جزءًا من المعايير، ويبقى تدقيق يدوي شامل لم يُنجز بعد.']},
  {'id': 'mesures', 'h2': 'ما يوفره الموقع', 'items': [
    ('clavier', 'لوحة المفاتيح', 'يمكن تصفح كل الصفحات بلوحة المفاتيح. وتُفتح القوائم بمفتاح الإدخال وتُغلق بمفتاح الخروج (Esc).'),
    ('langues', 'اللغات', 'تُحدَّد لغة كل صفحة واتجاه كتابتها، وكذلك لغة كل عنوان مقتبس بلغة أخرى.'),
    ('mouvement', 'الحركة', 'تتوقف الحركات المتحركة حين يطلب النظام تقليص الحركة.'),
    ('contraste', 'التباين', 'تحترم ألوان النصوص الحد الأدنى من نسب التباين.')]},
  {'id': 'limites', 'h2': 'حدود معروفة', 'paras': [
    'الوثائق الخارجية التي تحيل عليها صفحة الرصد، ومنها ملفات PDF، لا تخضع للجمعية، وقد لا تكون في متناول الجميع.']},
  {'id': 'signaler', 'h2': 'الإبلاغ عن مشكل', 'paras': [
    'إذا تعذر عليكم الولوج إلى محتوى ما، راسلونا على {email} مع ذكر الصفحة المعنية، وستجيبكم الجمعية وترسل إليكم المعلومة بصيغة أخرى.']},
 ]},
 'en': {'label': 'Legal information', 'title': 'Accessibility', 'review': True, 'dek': 'What the site does to be usable by everyone, and what remains to be checked.', 'sections': [
  {'id': 'objectif', 'h2': 'Target', 'paras': [
    'The site aims for level AA of the Web Content Accessibility Guidelines (WCAG 2.2).']},
  {'id': 'verifications', 'h2': 'Tests', 'paras': [
    'On 18 December 2026, seventeen representative pages in French, Arabic and English were tested at desktop and phone widths with the axe-core tool (WCAG 2.2 A and AA rules), and no failure was found. Automated tests cover only part of the criteria, and a full manual audit has yet to be done.']},
  {'id': 'mesures', 'h2': 'What the site provides', 'items': [
    ('clavier', 'Keyboard', 'Every page can be used with a keyboard. Menus open with Enter and close with Escape.'),
    ('langues', 'Languages', 'The language and writing direction are declared for each page and for each title quoted in another language.'),
    ('mouvement', 'Motion', 'Animations stop when the system asks for reduced motion.'),
    ('contraste', 'Contrast', 'Text colours meet the minimum contrast ratios.')]},
  {'id': 'limites', 'h2': 'Known limitations', 'paras': [
    'External documents linked from the evaluation watch, PDF files among them, do not belong to the association and may not be accessible.']},
  {'id': 'signaler', 'h2': 'Report a problem', 'paras': [
    'If some content is inaccessible to you, write to {email} and name the page concerned. The association will reply and send you the information in another form.']},
 ]},
}

# Contact is the last section of À propos until the association has an official address; it then becomes a page of its own again.
for _lang, _h2 in (('fr', 'Contact'), ('ar', 'اتصل بنا'), ('en', 'Contact')):
    P['apropos'][_lang]['sections'].append({'id': 'contact', 'h2': _h2, 'paras': [], 'email': True})

# Descriptions for link previews and search results, for pages that show no lead text of their own.
DESC = {
 'mission': {'fr': 'La mission de l’AMCIPP et les valeurs qui guident ses évaluations.',
             'ar': 'رسالة الجمعية والقيم التي توجّه تقييماتها.',
             'en': 'AMCIPP’s mission and the values that guide its evaluations.'},
 'actualites': {'fr': 'Les nouvelles de l’AMCIPP et l’actualité de l’évaluation des politiques publiques, au Maroc et dans le monde.',
                'ar': 'أخبار الجمعية ومستجدات تقييم السياسات العمومية في المغرب والعالم.',
                'en': 'News from AMCIPP and on the evaluation of public policies, in Morocco and abroad.'},
 'projets': {'fr': 'Comment l’AMCIPP s’engage dans un projet d’évaluation et noue ses partenariats.',
             'ar': 'كيف تنخرط الجمعية في مشاريع التقييم وتعقد شراكاتها.',
             'en': 'How AMCIPP takes on evaluation projects and enters into partnerships.'},
 'publications': {'fr': 'Les cahiers de recherche et les notes de politique de l’AMCIPP.',
                  'ar': 'دفاتر البحث ومذكرات السياسات الصادرة عن الجمعية.',
                  'en': 'AMCIPP research papers and policy briefs.'},
}

# Visitor counting: when content.GOATCOUNTER holds an account name, build.py adds the counter to every page
# and the privacy page says what it counts, from GoatCounter's own privacy statement.
from content import GOATCOUNTER as _GC
if _GC:
    for _lang, _text in (
        ('fr', 'Le site ne dépose aucun cookie et n’enregistre rien dans votre navigateur. Il compte ses visites avec GoatCounter, un service qui ne stocke rien non plus dans votre navigateur et n’enregistre ni votre adresse IP ni aucun identifiant. Pour ne pas compter deux fois la même visite, ce service garde en mémoire, huit heures au plus, le lien entre votre adresse IP, votre navigateur et un numéro tiré au hasard, sans jamais l’enregistrer. L’association n’en reçoit que des totaux anonymes, limités aux pages consultées, au site de provenance, au navigateur, au système d’exploitation, à la langue, à la taille d’écran et à la localisation approximative. Exploité depuis l’Irlande, GoatCounter conserve ces totaux sur des serveurs situés en Finlande et en Allemagne, et il ne les communique à aucun tiers, comme l’indique sa <a href="https://goatcounter.com/privacy">politique de confidentialité</a>. Les polices de caractères sont servies par le site lui-même, et la recherche fonctionne dans votre navigateur, sans transmettre les mots que vous saisissez.'),
        ('ar', 'لا يضع الموقع أي ملف لتعريف الارتباط، ولا يخزّن أي شيء في متصفحكم. ويُحصي زياراته بواسطة خدمة GoatCounter التي لا تخزّن هي الأخرى شيئًا في متصفحكم، ولا تسجّل عنوان IP الخاص بكم ولا أي معرّف. ولكي لا تُحتسب الزيارة نفسها مرتين، تحتفظ هذه الخدمة في الذاكرة، ثماني ساعات على الأكثر، بالربط بين عنوان IP ومتصفحكم ورقم عشوائي، دون أن تسجّله أبدًا. ولا تتلقى الجمعية منها إلا مجاميع مجهولة الهوية، تقتصر على الصفحات المطّلع عليها، والموقع الذي قدم منه الزائر، والمتصفح، ونظام التشغيل، واللغة، وحجم الشاشة، والمكان التقريبي للزائر. وتُدار خدمة GoatCounter من إيرلندا، وتحفظ هذه المجاميع على خوادم في فنلندا وألمانيا، ولا تُطلع عليها أي طرف ثالث، كما تنص على ذلك <a href="https://goatcounter.com/privacy">سياسة الخصوصية</a> الخاصة بها. أما خطوط الكتابة فتُحمَّل من الموقع نفسه، ويعمل البحث داخل متصفحكم دون إرسال الكلمات التي تكتبونها.'),
        ('en', 'The site sets no cookies and stores nothing in your browser. It counts its visits with GoatCounter, a service that likewise stores nothing in your browser and records neither your IP address nor any identifier. To avoid counting the same visit twice, the service holds in memory, for eight hours at most, the link between your IP address, your browser and a random number, without ever recording it. The association receives only anonymous totals, limited to the pages viewed, the referring site, the browser, the operating system, the language, the screen size and the approximate location. Operated from Ireland, GoatCounter keeps these totals on servers in Finland and Germany and shares them with no third party, as its <a href="https://goatcounter.com/privacy">privacy policy</a> states. The typefaces are served by the site itself, and the search runs in your browser without sending the words you type.')):
        for _s in P['confidentialite'][_lang]['sections']:
            if _s['id'] == 'cookies':
                _s['paras'] = [_text]

# Navigation, laid out like McKinsey's: rubrics in the top bar and in a drawer that opens from the side, each with
# grouped links and two featured items. Every rubric is one of the association's own sections; link labels are read
# from the pages, so a renamed section renames its link. Entry: (id, label in the bar, panel title or None for the
# overview page's title, overview target, [(group heading or None, [targets])], [featured targets] or 'news').
RUBRICS = [
 ('apropos', {'fr': 'À propos', 'ar': 'عن الجمعية', 'en': 'About'},
  {'fr': 'À propos de l’AMCIPP', 'ar': 'عن الجمعية', 'en': 'About AMCIPP'}, 'apropos',
  [('qui', ['apropos#mot-du-president', 'apropos#presentation', 'apropos#bureau', 'apropos#objet', 'apropos#histoire', 'gouvernance']),
   ('mission-engagements', ['mission#mission', 'mission#valeurs', 'engagements']),
   ('organisation', ['commissions#transversales', 'commissions#sectorielles', 'commissions#fonctionnement']),
   ('explorer', ['actualites', 'adhesion', 'medias', 'apropos#contact'])],
  ['mission', 'apropos#histoire']),
 ('domaines', {'fr': 'Domaines', 'ar': 'المجالات', 'en': 'Fields'},
  {'fr': 'Domaines d’évaluation', 'ar': 'مجالات التقييم', 'en': 'Fields of evaluation'}, 'commissions#sectorielles',
  [(None, _DOMAINS)],
  [('revue#domaines', {'fr': 'Les domaines de la revue', 'ar': 'مجالات المجلة', 'en': 'The journal’s fields'}), 'veille#publications']),
 ('activites', {'fr': 'Activités', 'ar': 'الأنشطة', 'en': 'Activities'},
  {'fr': 'Activités', 'ar': 'الأنشطة', 'en': 'Activities'}, 'activites',
  [('evaluer', ['commanditaires', 'commanditaires#deroulement']),
   ('cooperer', ['projets#projets', 'projets#partenariats', 'commissions#formation']),
   ('reunir', ['activites#colloque', 'activites#agenda', 'commissions#evenements-publications'])],
  ['activites#colloque', 'commanditaires']),
 ('revue', {'fr': 'Revue', 'ar': 'المجلة', 'en': 'Journal'}, None, 'revue',
  [(None, ['revue#projet', 'revue#domaines', 'revue#soumissions'])],
  ['revue#soumissions', 'publications#cahiers']),
 ('publications', {'fr': 'Publications', 'ar': 'المنشورات', 'en': 'Publications'}, None, 'publications',
  [('travaux', ['publications#cahiers', 'revue']),
   ('veille', ['veille#nouvelles', 'veille#publications', 'veille#nobel', 'veille#fondateurs', 'veille#reformes'])],
  ['veille', 'revue']),
 ('ressources', {'fr': 'Ressources', 'ar': 'الموارد', 'en': 'Resources'},
  {'fr': 'Ressources pédagogiques', 'ar': 'الموارد البيداغوجية', 'en': 'Teaching resources'}, 'ressources',
  [(None, ['ressources#references', 'ressources#supports'])],
  ['ressources#supports', 'publications#cahiers']),
 ('actualites', {'fr': 'Actualités', 'ar': 'المستجدات', 'en': 'News'},
  {'fr': 'Actualités', 'ar': 'المستجدات', 'en': 'News'}, 'actualites',
  [(None, ['actualites', 'activites#agenda', 'veille#nouvelles', '#lettre'])],
  'news'),
]
# Which rubric a page belongs to, for the mark under the bar's label.
PAGE_RUBRIC = {'ressources': 'ressources', 'commissions': 'domaines', 'activites': 'activites', 'commanditaires': 'activites', 'projets': 'activites',
               'revue': 'revue', 'publications': 'publications', 'veille': 'publications',
               'apropos': 'apropos', 'mission': 'apropos', 'actualites': 'actualites'}
GROUPS = {
 'evaluer': {'fr': 'Évaluations sur commande', 'ar': 'التقييمات بطلب', 'en': 'Commissioned evaluations'},
 'cooperer': {'fr': 'Projets et formation', 'ar': 'المشاريع والتكوين', 'en': 'Projects and training'},
 'reunir': {'fr': 'Rencontres scientifiques', 'ar': 'اللقاءات العلمية', 'en': 'Scientific meetings'},
 'la-revue': {'fr': 'Présentation', 'ar': 'تقديم', 'en': 'Overview'},
 'travaux': {'fr': 'Travaux de l’association', 'ar': 'أعمال الجمعية', 'en': 'The association’s work'},
 'qui': {'fr': 'Qui sommes-nous', 'ar': 'من نحن', 'en': 'The association'},
 'mission-engagements': {'fr': 'Mission et engagements', 'ar': 'الرسالة والالتزامات', 'en': 'Mission and commitments'},
 'organisation': {'fr': 'Notre organisation', 'ar': 'تنظيم الجمعية', 'en': 'How we are organised'},
 'explorer': {'fr': 'Pour aller plus loin', 'ar': 'للمزيد', 'en': 'Keep exploring'},
}
DRAWER_UI = {
 'fr': {'featured': 'À la une', 'back': 'Toutes les rubriques', 'results': 'Résultats de la recherche'},
 'ar': {'featured': 'مختارات', 'back': 'كل الأقسام', 'results': 'نتائج البحث'},
 'en': {'featured': 'Featured', 'back': 'All sections', 'results': 'Search results'},
}

# Teaching resources: a page of its own (its own rubric in the menu). The four references were checked on their
# publishers' pages on 18 December 2026: J-PAL (research resources, partly in French), 3ie (Development Evidence
# Portal), the World Bank handbook (Gertler et al., 2nd ed. 2016, open access in English, Spanish and Portuguese) and
# the DIME Wiki (World Bank impact evaluation unit). Training materials: RI art. 21 (summer schools, workshops).
_JPAL = 'https://www.povertyactionlab.org/research-resources'
_3IE = 'https://developmentevidence.3ieimpact.org/'
_IEP = 'https://openknowledge.worldbank.org/handle/10986/25030'
_DIME = 'https://dimewiki.worldbank.org/'
P['ressources'] = {
 'fr': {'label': 'Ressources', 'title': 'Ressources pédagogiques',
        'dek': 'Des références en libre accès pour apprendre et enseigner l’évaluation d’impact.', 'sections': [
  {'id': 'references', 'h2': 'Ressources de référence', 'paras': [
    'Quatre ressources en libre accès, publiées par des institutions de référence de l’évaluation d’impact.'],
   'items': [
    ('jpal', f'<a href="{_JPAL}">J-PAL Research Resources</a>', 'La bibliothèque de guides pratiques de J-PAL pour concevoir, conduire et analyser une évaluation aléatoire ; une partie est traduite en français.'),
    ('3ie', f'<a href="{_3IE}">3ie Development Evidence Portal</a>', 'La base de l’Initiative internationale pour l’évaluation d’impact (3ie), qui recense les évaluations d’impact et les revues systématiques consacrées aux pays à revenu faible et intermédiaire, avec un filtre par secteur.'),
    ('manuel', f'<a href="{_IEP}">Impact Evaluation in Practice</a>, Banque mondiale', 'Le manuel de Paul Gertler et de ses coauteurs (deuxième édition, 2016), en libre accès en anglais, en espagnol et en portugais : pourquoi évaluer, les principales méthodes, la conduite d’une évaluation, l’échantillonnage et la collecte des données.'),
    ('dime', f'<a href="{_DIME}">DIME Wiki</a>, Banque mondiale', 'Le wiki public de l’unité d’évaluation d’impact de la Banque mondiale, consacré à la mise en œuvre : conception, collecte des données, analyse et publication.')]},
  {'id': 'supports', 'h2': 'Supports de formation',
   'soon': {'kind': 'list', 'lead': 'Les supports des écoles d’été et des ateliers méthodologiques de l’association seront réunis sur cette page.'}},
 ]},
 'ar': {'label': 'الموارد', 'title': 'الموارد البيداغوجية',
        'dek': 'مراجع متاحة مجانًا لتعلّم تقييم الأثر وتدريسه.', 'sections': [
  {'id': 'references', 'h2': 'مراجع أساسية', 'paras': [
    'أربعة موارد متاحة مجانًا، تنشرها مؤسسات مرجعية في تقييم الأثر.'],
   'items': [
    ('jpal', f'<a href="{_JPAL}">J-PAL Research Resources</a>', 'مكتبة الأدلة العملية التي يتيحها مختبر J-PAL لتصميم التقييم العشوائي وإنجازه وتحليله، وجزء منها مترجم إلى الفرنسية.'),
    ('3ie', f'<a href="{_3IE}">3ie Development Evidence Portal</a>', 'قاعدة المبادرة الدولية لتقييم الأثر (3ie)، تحصي تقييمات الأثر والمراجعات المنهجية المتعلقة بالبلدان ذات الدخل المنخفض والمتوسط، مع إمكانية الفرز حسب القطاع.'),
    ('manuel', f'<a href="{_IEP}">Impact Evaluation in Practice</a>، البنك الدولي', 'دليل بول غيرتلر وزملائه (الطبعة الثانية، 2016)، متاح مجانًا بالإنجليزية والإسبانية والبرتغالية: لماذا نقيّم، والمناهج الرئيسية، وتدبير التقييم، والمعاينة وجمع المعطيات.'),
    ('dime', f'<a href="{_DIME}">DIME Wiki</a>، البنك الدولي', 'الويكي العمومي لوحدة تقييم الأثر في البنك الدولي، مخصص للتطبيق العملي: التصميم وجمع المعطيات والتحليل والنشر.')]},
  {'id': 'supports', 'h2': 'دعامات التكوين',
   'soon': {'kind': 'list', 'lead': 'ستُجمع في هذه الصفحة دعامات المدارس الصيفية والورشات المنهجية التي تنظمها الجمعية.'}},
 ]},
 'en': {'label': 'Resources', 'title': 'Teaching resources',
        'dek': 'Open references for learning and teaching impact evaluation.', 'sections': [
  {'id': 'references', 'h2': 'Reference resources', 'paras': [
    'Four free resources published by leading impact evaluation institutions.'],
   'items': [
    ('jpal', f'<a href="{_JPAL}">J-PAL Research Resources</a>', 'J-PAL’s library of practical guides to designing, running and analysing a randomised evaluation; part of it is translated into French.'),
    ('3ie', f'<a href="{_3IE}">3ie Development Evidence Portal</a>', 'The database of the International Initiative for Impact Evaluation (3ie), listing impact evaluations and systematic reviews on low- and middle-income countries, searchable by sector.'),
    ('manuel', f'<a href="{_IEP}">Impact Evaluation in Practice</a>, World Bank', 'The handbook by Paul Gertler and co-authors (second edition, 2016), free in English, Spanish and Portuguese: why to evaluate, the main methods, managing an evaluation, sampling and data collection.'),
    ('dime', f'<a href="{_DIME}">DIME Wiki</a>, World Bank', 'The public wiki of the World Bank’s impact evaluation unit, devoted to practical implementation: design, data collection, analysis and publication.')]},
  {'id': 'supports', 'h2': 'Training materials',
   'soon': {'kind': 'list', 'lead': 'Materials from the association’s summer schools and methods workshops will be gathered on this page.'}},
 ]},
}

# The executive board, shown in À propos > Présentation (his list of 18 Dec 2026: names, roles, order, photos).
# Order on the page: the president, then the others under him in the order he gave. Arabic names: the president's from
# the statutes; the four others written on 18 Dec 2026 at his request, with the statutes' joined "عبد".
BUREAU_ROLES = {
 'president': {'fr': 'Président', 'ar': 'الرئيس', 'en': 'President'},
 'vp': {'fr': 'Vice-président', 'ar': 'نائب الرئيس', 'en': 'Vice-President'},
 'sg': {'fr': 'Secrétaire général', 'ar': 'الكاتب العام', 'en': 'Secretary-General'},
}
BUREAU_UI = {
 'fr': {'h': 'Le bureau exécutif', 'inst': 'Professeur à l’Université Mohammed V de Rabat'},
 'ar': {'h': 'المكتب التنفيذي', 'inst': 'أستاذ بجامعة محمد الخامس بالرباط'},
 'en': {'h': 'The executive board', 'inst': 'Professor, Mohammed V University in Rabat'},
}
BUREAU = [
 {'id': 'chatri', 'img': 'bureau/chatri.jpg', 'role': 'president', 'name': {'fr': 'Abdellatif Chatri', 'ar': 'عبداللطيف الشطري', 'en': 'Abdellatif Chatri'}},
 {'id': 'maarouf', 'img': 'bureau/maarouf.jpg', 'role': 'vp', 'name': {'fr': 'Abdelouahab Maarouf', 'ar': 'عبدالوهاب معروف', 'en': 'Abdelouahab Maarouf'}},
 {'id': 'abdenour', 'img': 'bureau/abdenour.jpg', 'role': 'vp', 'name': {'fr': 'Redouan Abdenour', 'ar': 'رضوان عبدالنور', 'en': 'Redouan Abdenour'}},
 {'id': 'el-maataoui', 'img': 'bureau/el-maataoui.jpg', 'role': 'vp', 'name': {'fr': 'Rachid El Maataoui', 'ar': 'رشيد المعطاوي', 'en': 'Rachid El Maataoui'}},
 {'id': 'bijou', 'img': 'bureau/bijou.jpg', 'role': 'sg', 'name': {'fr': 'Mohammed Bijou', 'ar': 'محمد بيجو', 'en': 'Mohammed Bijou'}},
]
for _lang in ('fr', 'ar', 'en'):
    for _s in P['apropos'][_lang]['sections']:
        if _s['id'] == 'presentation':
            _s['bureau'] = True

# Briefings opened by each photo of the board (B2, 18 Dec 2026). Professional facts only, each from a source opened
# that day (register: amcipp_programme/bureau_research.md). Co-authors are named only in the citations on the Arabic
# page, never transliterated.
BIO_UI = {
 'fr': {'works': 'Travaux choisis', 'close': 'Fermer', 'in': 'Dans', 'ed': 'dir.', 'and': 'et'},
 'ar': {'works': 'أعمال مختارة', 'close': 'إغلاق', 'in': 'Dans', 'ed': 'dir.', 'and': 'et'},
 'en': {'works': 'Selected work', 'close': 'Close', 'in': 'In', 'ed': 'Ed.', 'and': 'and'},
}
_BOOK = 'https://www.policycenter.ma/publications/ouverture-productivit%C3%A9-et-croissance-%C3%A9conomique-au-maroc'
_BOOK_IN = '. {in} A. Chatri ({ed}), <i>Ouverture, productivité et croissance économique au Maroc</i>.'
BIO = {
 'chatri': {
  'fr': ['Abdellatif Chatri est professeur d’économie à la Faculté des sciences juridiques, économiques et sociales de Rabat-Agdal, à l’Université Mohammed V, et membre du Laboratoire d’économie appliquée (LEA).',
         'Ses travaux portent sur la transformation structurelle et la productivité de l’économie marocaine, l’ouverture commerciale, la transmission du taux de change aux prix et l’évaluation des politiques d’emploi et d’éducation. Il a cosigné une évaluation du programme d’emploi subventionné Idmaj, qui en dresse un bilan mitigé sur l’employabilité des bénéficiaires, et une étude des déterminants des résultats des élèves marocains en mathématiques fondée sur l’enquête TIMSS et des modèles multiniveaux.',
         'Il a dirigé en 2019 l’ouvrage collectif <i>Ouverture, productivité et croissance économique au Maroc</i>, issu d’un projet de recherche du LEA et du Policy Center for the New South soutenu par le CNRST.'],
  'ar': ['عبداللطيف الشطري أستاذ الاقتصاد بكلية العلوم القانونية والاقتصادية والاجتماعية أكدال بجامعة محمد الخامس بالرباط، وعضو مختبر الاقتصاد التطبيقي.',
         'تتناول أبحاثه التحول الهيكلي والإنتاجية في الاقتصاد المغربي، والانفتاح التجاري، وانتقال تقلبات سعر الصرف إلى الأسعار، وتقييم سياسات التشغيل والتعليم. وشارك في تأليف تقييم لبرنامج التشغيل المدعّم «إدماج» يخلص إلى حصيلة متباينة في ما يخص قابلية تشغيل المستفيدين منه، وفي دراسة لمحددات نتائج التلاميذ المغاربة في الرياضيات تعتمد على معطيات دراسة TIMSS ونماذج متعددة المستويات.',
         'وأشرف سنة 2019 على الكتاب الجماعي «<i lang="fr" dir="ltr">Ouverture, productivité et croissance économique au Maroc</i>»، الصادر عن مشروع بحث مشترك بين مختبر الاقتصاد التطبيقي ومركز السياسات من أجل الجنوب الجديد بدعم من المركز الوطني للبحث العلمي والتقني.'],
  'en': ['Abdellatif Chatri is a professor of economics at the Faculty of Law, Economics and Social Sciences of Rabat-Agdal, Mohammed V University, and a member of the Laboratoire d’Économie Appliquée (LEA).',
         'His research covers structural change and productivity in the Moroccan economy, trade openness, exchange-rate pass-through to prices and the evaluation of employment and education policies. He co-authored an evaluation of Idmaj, Morocco’s subsidised employment programme, which finds a mixed record on the employability of its beneficiaries, and a study of the determinants of Moroccan pupils’ mathematics scores based on TIMSS data and multilevel models.',
         'In 2019 he edited <i>Ouverture, productivité et croissance économique au Maroc</i>, a collective volume from a research project of the LEA and the Policy Center for the New South supported by the CNRST.'],
  'works': [
   ('fr', 'Chatri, A., Hadef, K. & Samoudi, N. (2023). ', 'Le programme d’emploi subventionné «\u00a0Idmaj\u00a0» au Maroc : un bilan mitigé sur l’employabilité des bénéficiaires', '. <i>Formation emploi</i>, 162, 53–76.', 'https://doi.org/10.4000/formationemploi.11659'),
   ('en', 'Chatri, A., Chahbi, O. & Snihji, M. (2021). ', 'The multilevel analysis of students’ achievement: Evidence from Morocco', '. <i>African Development Review</i>, 33(1), 117–129.', 'https://doi.org/10.1111/1467-8268.12497'),
   ('en', 'Moussir, C.-E. & Chatri, A. (2020). ', 'Structural change and labour productivity growth in Morocco', '. <i>Structural Change and Economic Dynamics</i>, 53, 353–358.', 'https://doi.org/10.1016/j.strueco.2019.06.005'),
   ('fr', 'Chatri, A. ({ed}) (2019). ', 'Ouverture, productivité et croissance économique au Maroc', '. Laboratoire d’économie appliquée, Policy Center for the New South {and} CNRST.', _BOOK)]},
 'maarouf': {
  'fr': ['Abdelouahab Maarouf est professeur d’économie à l’Université Mohammed V de Rabat et membre du Laboratoire d’économie appliquée (LEA).',
         'Ses travaux portent sur la productivité, le commerce extérieur et la transformation structurelle de l’économie marocaine. Il a étudié la performance à l’export et la productivité des industries manufacturières, la transmission des variations du taux de change aux prix, ainsi que la place de l’agriculture dans la transformation structurelle à l’aide de l’analyse entrées-sorties. Il a aussi travaillé sur le capital humain, la croissance et la vitesse de convergence des économies africaines.'],
  'ar': ['عبدالوهاب معروف أستاذ الاقتصاد بجامعة محمد الخامس بالرباط، وعضو مختبر الاقتصاد التطبيقي.',
         'تتناول أبحاثه الإنتاجية والتجارة الخارجية والتحول الهيكلي في الاقتصاد المغربي. وقد درس أداء الصناعات التحويلية في التصدير وإنتاجيتها، وانتقال تقلبات سعر الصرف إلى الأسعار، ودور الفلاحة في التحول الهيكلي باستعمال تحليل المدخلات والمخرجات. كما اشتغل على الرأسمال البشري والنمو وسرعة تقارب الاقتصادات الإفريقية.'],
  'en': ['Abdelouahab Maarouf is a professor of economics at Mohammed V University in Rabat and a member of the Laboratoire d’Économie Appliquée (LEA).',
         'His research deals with productivity, foreign trade and structural change in the Moroccan economy. He has studied the export performance and productivity of manufacturing industries, the pass-through of exchange-rate movements to prices, and the part played by agriculture in structural change, using input-output analysis. He has also worked on human capital, growth and the speed of convergence of African economies.'],
  'works': [
   ('fr', 'Maarouf, A. & Moudafi, M. (2019). ', 'Performance à l’export et productivité des industries manufacturières marocaines', _BOOK_IN, _BOOK),
   ('en', 'Chatri, A., Ezzahid, E., Maarouf, A. & Oumansour, N. (2018). ', 'Human capital, growth, and speed of convergence: Evidence from African economies with augmented Solow model', '. <i>Les Cahiers du Plan</i>, numéro spécial, vol. 1.', 'https://hcp.ma/file/231589'),
   ('fr', 'Chatri, A., Maarouf, A. & Ragbi, A. (2016). ', 'Pass-through du taux de change aux prix au Maroc', '. MPRA Paper 71757.', 'https://mpra.ub.uni-muenchen.de/71757/'),
   ('fr', 'Chatri, A., Maarouf, A. & Ezzahid, E. (2015). ', 'Productivité agricole, intégration et transformation structurelle de l’économie marocaine', '. MPRA Paper 71774.', 'https://mpra.ub.uni-muenchen.de/71774')]},
 'abdenour': {
  'fr': ['Redouan Abdenour enseigne depuis 2014 l’économétrie, la modélisation et les méthodes d’évaluation des politiques publiques à la Faculté des sciences juridiques, économiques et sociales de Rabat-Agdal, à l’Université Mohammed V, où il a obtenu son doctorat en économie en 2017.',
         'Ses travaux portent sur le suivi et l’évaluation des politiques publiques dans les domaines économique et social. Il a participé à l’évaluation du Régime d’assistance médicale (RAMED) pour l’Observatoire national du développement humain, de 2015 à 2017, puis à des évaluations de programmes d’alphabétisation, dans les mosquées en 2018 et dans la région de Rabat-Salé-Zemmour-Zaër en 2019. Il a également contribué à une étude du HCR sur l’intégration des réfugiés au Maroc.',
         'En macroéconomie, il étudie les effets de la politique budgétaire à l’aide de multiplicateurs, de modèles à effets de seuil et de modèles d’équilibre général. En 2022, il a analysé la résilience de l’économie marocaine pendant la crise du Covid-19 dans une note de politique publiée par l’Economic Research Forum.'],
  'ar': ['يدرّس رضوان عبدالنور منذ سنة 2014 الاقتصاد القياسي والنمذجة وطرق تقييم السياسات العمومية بكلية العلوم القانونية والاقتصادية والاجتماعية أكدال بجامعة محمد الخامس بالرباط، حيث حصل على الدكتوراه في الاقتصاد سنة 2017.',
         'تنصبّ أعماله على تتبع السياسات العمومية وتقييمها في المجالين الاقتصادي والاجتماعي. شارك بين 2015 و2017 في تقييم نظام المساعدة الطبية (راميد) لفائدة المرصد الوطني للتنمية البشرية، ثم في تقييم برامج محو الأمية، في المساجد سنة 2018 وفي جهة الرباط سلا زمور زعير سنة 2019. كما ساهم في دراسة للمفوضية السامية للأمم المتحدة لشؤون اللاجئين حول اندماج اللاجئين في المغرب.',
         'وفي الاقتصاد الكلي، يدرس آثار السياسة المالية باستعمال المضاعفات ونماذج العتبة ونماذج التوازن العام. وفي سنة 2022 حلّل صمود الاقتصاد المغربي خلال أزمة كوفيد-19 في ورقة سياسات نشرها منتدى البحوث الاقتصادية.'],
  'en': ['Redouan Abdenour has taught econometrics, modelling and public policy evaluation methods since 2014 at the Faculty of Law, Economics and Social Sciences of Rabat-Agdal, Mohammed V University, where he earned his doctorate in economics in 2017.',
         'His work centres on the monitoring and evaluation of economic and social policies. He took part in the evaluation of RAMED, Morocco’s medical assistance scheme, for the National Observatory of Human Development from 2015 to 2017, then in evaluations of literacy programmes, in mosques in 2018 and in the Rabat-Salé-Zemmour-Zaër region in 2019. He has also contributed to a UNHCR study on the integration of refugees in Morocco.',
         'In macroeconomics he studies the effects of fiscal policy with multipliers, threshold models and general equilibrium models. In 2022 he analysed the resilience of the Moroccan economy during the Covid-19 crisis in a policy brief published by the Economic Research Forum.'],
  'works': [
   ('en', 'Abdenour, R. (2022). ', 'Economic resilience in Morocco during Covid-19', '. ERF Policy Brief 76, Economic Research Forum.', 'https://erf.org.eg/publications/economic-resilience-in-morocco-during-covid-19/')]},
 'el-maataoui': {
  'fr': ['Rachid El Maataoui est professeur à l’Université Mohammed V de Rabat et membre du Laboratoire d’économie appliquée (LEA).',
         'Avec Meriem Abail et Fadoua Lahjouji, il a étudié l’intégration du secteur automobile dans le tissu productif marocain au moyen d’une analyse entrées-sorties. Ce travail a paru en 2019 dans l’ouvrage collectif du LEA consacré à l’ouverture, à la productivité et à la croissance au Maroc.'],
  'ar': ['رشيد المعطاوي أستاذ بجامعة محمد الخامس بالرباط، وعضو مختبر الاقتصاد التطبيقي.',
         'درس اندماج قطاع السيارات في النسيج الإنتاجي المغربي باستعمال تحليل المدخلات والمخرجات، في عمل مشترك نُشر سنة 2019 ضمن الكتاب الجماعي لمختبر الاقتصاد التطبيقي حول الانفتاح والإنتاجية والنمو في المغرب.'],
  'en': ['Rachid El Maataoui is a professor at Mohammed V University in Rabat and a member of the Laboratoire d’Économie Appliquée (LEA).',
         'With Meriem Abail and Fadoua Lahjouji, he has studied how the automotive sector is integrated into Morocco’s productive system, using input-output analysis. The study appeared in 2019 in the LEA’s collective volume on openness, productivity and growth in Morocco.'],
  'works': [
   ('fr', 'El Mataoui, R., Abail, M. & Lahjouji, F. (2019). ', 'L’intégration du secteur automobile dans le tissu productif marocain : analyse input-output', _BOOK_IN, _BOOK)]},
 'bijou': {
  'fr': ['Mohammed Bijou est professeur à la Faculté des sciences juridiques, économiques et sociales de Rabat-Agdal, à l’Université Mohammed V, et docteur en économie de l’Université de Toulon. Il est membre de plusieurs laboratoires de recherche et de comités de rédaction de revues.',
         'Ses travaux appliquent les méthodes économétriques à l’économie de l’éducation, à la formation professionnelle, au marché du travail et au développement. Sa thèse porte sur la qualité de l’éducation, les effets de la taille des classes et la mixité sociale, qu’elle étudie avec des méthodes non paramétriques et semi-paramétriques dans une perspective de comparaison internationale. Elle a reçu en 2022 le prix de la meilleure thèse en économie et gestion au Maroc.',
         'Il a également étudié les déterminants des acquis des élèves marocains à partir des enquêtes TIMSS et PIRLS et de modèles multiniveaux, ainsi que l’attractivité de l’industrie manufacturière marocaine pour les investissements directs étrangers.'],
  'ar': ['محمد بيجو أستاذ بكلية العلوم القانونية والاقتصادية والاجتماعية أكدال بجامعة محمد الخامس بالرباط، وحاصل على الدكتوراه في الاقتصاد من جامعة تولون بفرنسا. وهو عضو في عدة مختبرات بحث وهيئات تحرير مجلات علمية.',
         'تطبّق أبحاثه طرق الاقتصاد القياسي على اقتصاد التعليم والتكوين المهني وسوق الشغل والتنمية. تتناول أطروحته جودة التعليم وآثار حجم الأقسام والتنوع الاجتماعي، وتعتمد مناهج غير معلمية وشبه معلمية من منظور المقارنة الدولية، وقد نالت سنة 2022 جائزة أفضل أطروحة في الاقتصاد والتدبير بالمغرب.',
         'كما درس محددات التحصيل الدراسي للتلاميذ المغاربة اعتمادا على معطيات دراستي TIMSS وPIRLS ونماذج متعددة المستويات، وجاذبية الصناعة التحويلية المغربية للاستثمارات الأجنبية المباشرة.'],
  'en': ['Mohammed Bijou is a professor at the Faculty of Law, Economics and Social Sciences of Rabat-Agdal, Mohammed V University, and holds a doctorate in economics from the University of Toulon. He belongs to several research laboratories and sits on the editorial boards of journals.',
         'His research applies econometric methods to the economics of education, vocational training, labour markets and development. His thesis deals with the quality of education, the effects of class size and social mix, which it examines with non-parametric and semi-parametric methods in an international comparison. It received Morocco’s 2022 award for the best thesis in economics and management.',
         'He has also studied the determinants of Moroccan pupils’ achievement with TIMSS and PIRLS data and multilevel models, and the attractiveness of Moroccan manufacturing to foreign direct investment.'],
  'works': [
   ('en', 'Liouaeddine, M., Bijou, M. & Naji, F. (2017). ', 'The main determinants of Moroccan students’ outcomes', '. <i>American Journal of Educational Research</i>, 5(4), 367–383.', 'https://doi.org/10.12691/education-5-4-5'),
   ('fr', 'Bijou, M. & Elhassouni, M. (2016). ', 'L’attractivité des investissements directs étrangers : cas de l’industrie manufacturière marocaine', '. MPRA Paper 75815.', 'https://mpra.ub.uni-muenchen.de/75815/')]},
}

# Step 3 (18 Dec 2026): the rest of McKinsey's About Us, written from the statutes (sources/statuts.txt), the internal
# rules adopted on 28 Nov 2026 (sources/ri.txt) and the presentation note (sources/note.txt). The board's composition is
# described without a number of vice-presidents: the statutes name two, the board he gave has three (his call).
P['gouvernance'] = {
 'fr': {'label': 'À propos', 'title': 'Gouvernance', 'dek': 'L’assemblée générale, le bureau exécutif, le conseil scientifique et d’éthique et les commissions, tels que les organisent les statuts et le règlement intérieur.', 'sections': [
  {'id': 'assemblee', 'h2': 'Assemblée générale', 'paras': [
    'L’assemblée générale réunit tous les membres inscrits au registre de l’association. Les membres actifs et juniors y votent, chaque membre institutionnel y dispose d’une voix exprimée par son représentant, et les membres honoraires y ont voix consultative (règlement intérieur, article 5).',
    'Instance suprême de l’association, elle approuve les rapports moral et financier, adopte les modifications des statuts et élit le bureau exécutif. Elle se réunit tous les quatre ans, et une assemblée extraordinaire peut être convoquée par le bureau ou à la demande des deux tiers des membres (statuts, article 11).',
    'Le président la convoque au moins quinze jours à l’avance. Elle délibère valablement lorsque la majorité absolue des membres est présente ou représentée ; à défaut, une seconde assemblée, réunie au moins dix jours plus tard, délibère quel que soit le nombre de présents. Les décisions sont prises à la majorité simple, et la modification des statuts requiert les deux tiers des membres présents ou représentés (règlement intérieur, articles 13 et 14).']},
  {'id': 'bureau', 'h2': 'Bureau exécutif', 'paras': [
    'Élu par l’assemblée générale, le bureau exécutif dirige l’association. Il réunit le président, les vice-présidents, le secrétaire général, le trésorier, leurs adjoints et jusqu’à six conseillers, soit treize membres au plus (statuts, article 12 ; règlement intérieur, article 17).',
    'Le président représente l’association et en est le porte-parole ; il signe les conventions et cosigne les paiements avec le trésorier. Son mandat est de quatre ans, renouvelable une fois. Le secrétaire général rédige les procès-verbaux et tient les registres de l’association, et le trésorier tient sa comptabilité et prépare son budget (règlement intérieur, article 18).',
    'Le bureau se réunit au moins une fois par trimestre et décide à la majorité simple, la voix du président étant prépondérante en cas de partage. Ses membres exercent leurs fonctions bénévolement (article 19).'],
   'more': ('apropos#bureau', 'Les membres du bureau')},
  {'id': 'conseil', 'h2': 'Conseil scientifique et d’éthique', 'paras': [
    'Le bureau peut s’appuyer sur un conseil scientifique et d’éthique. Outre le président, ce conseil compte quatre à six membres reconnus pour leur compétence en économie du développement et en évaluation des politiques publiques, dont au moins deux personnalités extérieures à l’association, désignés par le bureau pour la durée du mandat (règlement intérieur, article 24).',
    'Le conseil donne son avis sur l’engagement de l’association dans chaque projet, organise la relecture des livrables par les pairs, instruit les déclarations de conflit d’intérêts et les saisines éthiques, et veille au respect de la charte de déontologie et à la protection des données. Ses avis sont motivés et consignés, et chacun de ses membres se déporte des projets auxquels il participe.']},
  {'id': 'commissions', 'h2': 'Commissions', 'paras': [
    'Le bureau crée les commissions, désigne leurs coordinateurs et peut y mettre fin. Quatre commissions transversales et six commissions sectorielles portent les activités de l’association. Chacune adresse au bureau un rapport d’activité au moins tous les six mois, et aucune n’engage l’association envers les tiers (règlement intérieur, articles 20 à 23).'],
   'more': ('commissions', 'Les commissions')},
  {'id': 'finances', 'h2': 'Ressources et contrôle financier', 'paras': [
    'Les ressources de l’association proviennent des cotisations de ses membres, de subventions, de dons et des revenus de ses activités, déposés sur un compte bancaire à son nom (statuts, article 13 ; règlement intérieur, article 35).',
    'L’exercice coïncide avec l’année civile. Les comptes annuels sont arrêtés par le bureau avant le 31 mars et soumis à l’assemblée générale, et tout paiement requiert la double signature du président et du trésorier, ou de leurs suppléants désignés par écrit. Le bureau peut faire procéder à tout moment à un audit externe, et toute aide reçue d’un bailleur étranger est déclarée au Secrétariat général du gouvernement dans les trente jours (articles 34, 35, 42 et 44).']},
  {'id': 'textes', 'h2': 'Statuts et règlement intérieur', 'paras': [
    'Les statuts ont été adoptés par l’assemblée générale constitutive, réunie à Rabat le 3 septembre 2025, puis modifiés le 14 mai 2026. Le règlement intérieur, adopté par le bureau le 28 novembre 2026, en précise l’application ; en cas de contradiction, les statuts prévalent.',
    'Tout membre peut proposer une modification des statuts. Le bureau l’examine avant de la soumettre à l’assemblée générale, et il est tenu de le faire lorsque la proposition émane du tiers des membres (statuts, article 15).']},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'الحكامة', 'dek': 'الجمع العام والمكتب المسير والمجلس العلمي والأخلاقي واللجان، كما ينظمها القانون الأساسي والنظام الداخلي.', 'sections': [
  {'id': 'assemblee', 'h2': 'الجمع العام', 'paras': [
    'يضم الجمع العام جميع الأعضاء المسجلين في سجل الجمعية. يصوّت فيه الأعضاء العاملون والأعضاء الشباب، ولكل عضو مؤسساتي صوت واحد يعبّر عنه ممثله، وللأعضاء الشرفيين صوت استشاري (النظام الداخلي، المادة 5).',
    'وهو أعلى هيئة في الجمعية، يصادق على التقريرين الأدبي والمالي وعلى تعديل القانون الأساسي، وينتخب أعضاء المكتب المسير. وينعقد كل أربع سنوات، ويمكن عقد جمع عام استثنائي بدعوة من المكتب المسير أو بطلب من ثلثي الأعضاء (القانون الأساسي، المادة 11).',
    'يدعو الرئيس إلى الجمع العام قبل خمسة عشر يومًا على الأقل من انعقاده. ولا تصح مداولاته إلا بحضور الأغلبية المطلقة للأعضاء أو تمثيلهم، فإن لم يكتمل النصاب انعقد جمع ثانٍ بعد عشرة أيام على الأقل، تصح مداولاته بمن حضر. وتُتخذ القرارات بالأغلبية البسيطة، ويتطلب تعديل القانون الأساسي ثلثي الأعضاء الحاضرين أو الممثَّلين (النظام الداخلي، المادتان 13 و14).']},
  {'id': 'bureau', 'h2': 'المكتب المسير', 'paras': [
    'ينتخب الجمع العام المكتب المسير الذي يتولى تدبير الجمعية. ويضم الرئيس ونوابه، والكاتب العام وأمين المال ونائبيهما، وستة مستشارين على الأكثر، أي ثلاثة عشر عضوًا على الأكثر (القانون الأساسي، المادة 12؛ النظام الداخلي، المادة 17).',
    'يمثل الرئيس الجمعية ويعد الناطق الرسمي باسمها، ويوقع الاتفاقيات ويوقع الأداءات إلى جانب أمين المال، ومدة ولايته أربع سنوات قابلة للتجديد مرة واحدة. ويتولى الكاتب العام تحرير المحاضر ومسك سجلات الجمعية، ويتولى أمين المال مسك محاسبتها وإعداد ميزانيتها (النظام الداخلي، المادة 18).',
    'يجتمع المكتب مرة كل ثلاثة أشهر على الأقل، ويتخذ قراراته بالأغلبية البسيطة، ويرجح صوت الرئيس عند تعادل الأصوات. ويمارس أعضاؤه مهامهم تطوعًا (المادة 19).'],
   'more': ('apropos#bureau', 'أعضاء المكتب')},
  {'id': 'conseil', 'h2': 'المجلس العلمي والأخلاقي', 'paras': [
    'يمكن للمكتب أن يستعين بمجلس علمي وأخلاقي يضم، إضافة إلى الرئيس، من أربعة إلى ستة أعضاء مشهود لهم بالكفاءة في اقتصاد التنمية وتقييم السياسات العمومية، منهم شخصيتان على الأقل من خارج الجمعية، يعيّنهم المكتب لمدة الولاية (النظام الداخلي، المادة 24).',
    'يبدي المجلس رأيه في التزام الجمعية بكل مشروع، وينظم مراجعة المخرجات من طرف الأقران، ويدرس التصريحات بتضارب المصالح والإحالات الأخلاقية، ويسهر على احترام ميثاق الأخلاقيات وحماية المعطيات. وتكون آراؤه معللة ومدوّنة، ويمتنع كل عضو من أعضائه عن النظر في المشاريع التي يشارك فيها.']},
  {'id': 'commissions', 'h2': 'اللجان', 'paras': [
    'يُحدث المكتب اللجان ويعيّن منسقيها ويمكنه إنهاء عملها. وتتولى أربع لجان أفقية وست لجان قطاعية أنشطة الجمعية، وترفع كل لجنة إلى المكتب تقريرًا عن نشاطها كل ستة أشهر على الأقل، ولا تُلزم أيٌّ منها الجمعية تجاه الغير (النظام الداخلي، المواد من 20 إلى 23).'],
   'more': ('commissions', 'لجان الجمعية')},
  {'id': 'finances', 'h2': 'الموارد والمراقبة المالية', 'paras': [
    'تتكون موارد الجمعية من اشتراكات أعضائها والإعانات والهبات ومداخيل أنشطتها، وتودع في حساب بنكي مفتوح باسمها (القانون الأساسي، المادة 13؛ النظام الداخلي، المادة 35).',
    'تتطابق السنة المالية مع السنة الميلادية. ويحصر المكتب الحسابات السنوية قبل 31 مارس ويعرضها على الجمع العام، ويستلزم كل أداء توقيعي الرئيس وأمين المال معًا، أو من ينوب عنهما بتفويض كتابي. ويمكن للمكتب أن يُخضع الحسابات لافتحاص خارجي في أي وقت، ويُصرَّح بكل دعم من جهة مانحة أجنبية لدى الأمانة العامة للحكومة داخل أجل ثلاثين يومًا (المواد 34 و35 و42 و44).']},
  {'id': 'textes', 'h2': 'القانون الأساسي والنظام الداخلي', 'paras': [
    'صادق الجمع العام التأسيسي المنعقد بالرباط يوم 3 شتنبر 2025 على القانون الأساسي للجمعية، ثم عُدّل يوم 14 ماي 2026. ويحدد النظام الداخلي، الذي صادق عليه المكتب يوم 28 نونبر 2026، كيفيات تطبيقه، وعند التعارض يسود القانون الأساسي.',
    'يحق لكل عضو اقتراح تعديل القانون الأساسي، ويدرس المكتب الاقتراح قبل عرضه على الجمع العام، ويلزمه عرضه إذا تقدم به ثلث الأعضاء (القانون الأساسي، المادة 15).']},
 ]},
 'en': {'label': 'About us', 'title': 'Governance', 'dek': 'The general assembly, the executive board, the scientific and ethics council and the committees, as set out in the statutes and the internal rules.', 'sections': [
  {'id': 'assemblee', 'h2': 'General assembly', 'paras': [
    'The general assembly brings together all members entered in the association’s register. Active and junior members vote, each institutional member has one vote cast by its representative, and honorary members take part in an advisory capacity (internal rules, article 5).',
    'As the association’s highest body, it approves the moral and financial reports, adopts amendments to the statutes and elects the executive board. It meets every four years, and an extraordinary assembly may be called by the board or at the request of two thirds of the members (statutes, article 11).',
    'The president convenes it at least fifteen days in advance. It may deliberate when an absolute majority of members is present or represented; failing that, a second assembly, held at least ten days later, deliberates whatever the number present. Decisions are taken by simple majority, and amending the statutes requires two thirds of the members present or represented (internal rules, articles 13 and 14).']},
  {'id': 'bureau', 'h2': 'Executive board', 'paras': [
    'Elected by the general assembly, the executive board runs the association. It comprises the president, the vice-presidents, the secretary-general, the treasurer, their deputies and up to six advisers, thirteen members at most (statutes, article 12; internal rules, article 17).',
    'The president represents the association and is its spokesperson, signs agreements and co-signs payments with the treasurer, for a term of four years renewable once. The secretary-general writes the minutes and keeps the association’s registers, and the treasurer keeps its accounts and prepares its budget (internal rules, article 18).',
    'The board meets at least once a quarter and decides by simple majority, the president having the casting vote in a tie. Its members serve without pay (article 19).'],
   'more': ('apropos#bureau', 'Members of the board')},
  {'id': 'conseil', 'h2': 'Scientific and ethics council', 'paras': [
    'The board may draw on a scientific and ethics council. Besides the president, the council has four to six members recognised for their expertise in development economics and public policy evaluation, at least two of them from outside the association, appointed by the board for the length of the term (internal rules, article 24).',
    'The council gives its opinion on whether the association should take on each project, organises peer review of deliverables, examines declarations of conflicts of interest and ethics referrals, and sees that the ethics charter and the protection of data are respected. Its opinions are reasoned and recorded, and each member stands aside from any project in which they take part.']},
  {'id': 'commissions', 'h2': 'Committees', 'paras': [
    'The board sets up the committees, appoints their coordinators and may wind them up. Four cross-cutting committees and six sectoral committees carry the association’s work. Each reports to the board on its activity at least every six months, and none can commit the association to third parties (internal rules, articles 20 to 23).'],
   'more': ('commissions', 'The committees')},
  {'id': 'finances', 'h2': 'Resources and financial control', 'paras': [
    'The association’s resources come from members’ fees, grants, donations and income from its activities, and are held in a bank account in its name (statutes, article 13; internal rules, article 35).',
    'The financial year is the calendar year. The board closes the annual accounts before 31 March and submits them to the general assembly, and every payment requires the signatures of both the president and the treasurer, or of their deputies designated in writing. The board may order an external audit at any time, and any support from a foreign funder is declared to the Secretariat General of the Government within thirty days (articles 34, 35, 42 and 44).']},
  {'id': 'textes', 'h2': 'Statutes and internal rules', 'paras': [
    'The statutes were adopted by the founding general assembly, held in Rabat on 3 September 2025, and amended on 14 May 2026. The internal rules, adopted by the board on 28 November 2026, set out how they apply; where the two conflict, the statutes prevail.',
    'Any member may propose an amendment to the statutes. The board examines it before putting it to the general assembly, and must do so when the proposal comes from a third of the members (statutes, article 15).']},
 ]},
}

P['engagements'] = {
 'fr': {'label': 'À propos', 'title': 'Nos engagements', 'dek': 'Les règles que l’AMCIPP s’impose pour la qualité de ses travaux, l’ouverture de ses données et la formation de la relève.', 'sections': [
  {'id': 'qualite', 'h2': 'Qualité scientifique', 'paras': [
    'Pour les évaluations d’impact quantitatives, un plan d’analyse est rédigé avant l’accès aux données de résultat, chaque fois que le calendrier le permet. Les traitements sont documentés de façon reproductible, avec le code, les données intermédiaires et le journal des choix méthodologiques (règlement intérieur, article 32).',
    'Aucun livrable n’est transmis avant sa validation par le relecteur désigné, et le conseil scientifique et d’éthique organise la relecture des livrables par les pairs (articles 24 et 32).']},
  {'id': 'donnees', 'h2': 'Données ouvertes et réplication', 'paras': [
    'Les données anonymisées et le code de chaque projet sont archivés pendant au moins cinq ans après sa clôture, et peuvent être partagés à des fins de réplication lorsque le contrat le permet (article 51). Une commission transversale est consacrée aux données et aux données ouvertes (article 21).',
    'L’association encourage la publication de tous les résultats, y compris non concluants, afin de limiter les biais de publication (article 52).']},
  {'id': 'integrite', 'h2': 'Intégrité scientifique', 'paras': [
    'La fabrication ou la falsification de données, le plagiat et la manipulation de résultats constituent des fautes graves, tout comme l’omission volontaire d’un conflit d’intérêts. Ils exposent leur auteur à une procédure disciplinaire, dont la sanction la plus lourde est la révocation (articles 12, 47 et 49).']},
  {'id': 'neutralite', 'h2': 'Neutralité', 'paras': [
    'L’association est indépendante de toute organisation politique, syndicale ou confessionnelle. Ses travaux et ses prises de position publiques ne peuvent servir à soutenir un parti ou un candidat, et ceux de ses membres qui exercent des responsabilités politiques s’expriment à titre personnel (article 48).']},
  {'id': 'releve', 'h2': 'Relève et parité', 'paras': [
    'Les doctorants, les titulaires d’un master et les étudiants de master peuvent adhérer comme membres juniors. Ils votent à l’assemblée générale ; les doctorants peuvent être élus au bureau et les étudiants de master siéger dans les commissions (article 5).',
    'Lorsque le projet le permet, chaque équipe associe au moins un membre junior, afin de renforcer les capacités nationales en évaluation (article 28). La parité entre femmes et hommes est recherchée dans la composition du bureau, tout comme la présence de membres juniors de moins de trente ans, deux au moins dans la mesure du possible (articles 15 et 17).']},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'التزاماتنا', 'dek': 'القواعد التي تلتزم بها الجمعية لضمان جودة أعمالها وانفتاح معطياتها وتكوين الخلف.', 'sections': [
  {'id': 'qualite', 'h2': 'الجودة العلمية', 'paras': [
    'في تقييمات الأثر الكمية، تُحرَّر خطة التحليل قبل الاطلاع على معطيات النتائج كلما سمح الجدول الزمني بذلك. وتوثَّق المعالجات بطريقة قابلة لإعادة الإنتاج، تشمل الشفرة البرمجية والمعطيات الوسيطة وسجل الاختيارات المنهجية (النظام الداخلي، المادة 32).',
    'ولا يُسلَّم أي مُخرَج قبل مصادقة المراجع المعيَّن عليه، وينظم المجلس العلمي والأخلاقي مراجعة المخرجات من طرف الأقران (المادتان 24 و32).']},
  {'id': 'donnees', 'h2': 'المعطيات المفتوحة وإعادة الإنتاج', 'paras': [
    'تُحفظ المعطيات المجهولة الهوية والشفرة البرمجية لكل مشروع مدة خمس سنوات على الأقل بعد اختتامه، ويمكن تقاسمها لأغراض إعادة الإنتاج إذا سمح العقد بذلك (المادة 51). وتختص لجنة أفقية بالمعطيات والمعطيات المفتوحة (المادة 21).',
    'وتشجع الجمعية على نشر جميع النتائج، بما فيها غير الحاسمة، للحد من تحيز النشر (المادة 52).']},
  {'id': 'integrite', 'h2': 'النزاهة العلمية', 'paras': [
    'يُعد اختلاق المعطيات أو تزويرها والانتحال والتلاعب بالنتائج أخطاء جسيمة، شأنها شأن الإغفال المتعمد لتضارب المصالح، وتعرّض مرتكبها لمسطرة تأديبية أشد عقوباتها الإقالة (المواد 12 و47 و49).']},
  {'id': 'neutralite', 'h2': 'الحياد', 'paras': [
    'الجمعية مستقلة عن كل تنظيم سياسي أو نقابي أو ديني. ولا يجوز أن تُستعمل أعمالها ومواقفها العلنية لدعم حزب أو مرشح، ويعبّر أعضاؤها الذين يتحملون مسؤوليات سياسية عن آرائهم بصفتهم الشخصية (المادة 48).']},
  {'id': 'releve', 'h2': 'الخلف والمناصفة', 'paras': [
    'يمكن لطلبة الدكتوراه وحاملي الماستر وطلبته الانخراط بصفة أعضاء شباب. ويصوّتون في الجمع العام، ويحق لطلبة الدكتوراه الترشح لعضوية المكتب، ولطلبة الماستر العضوية في اللجان (المادة 5).',
    'وحين يسمح المشروع بذلك، يضم كل فريق عضوًا شابًا على الأقل، تعزيزًا للقدرات الوطنية في مجال التقييم (المادة 28). ويُسعى إلى المناصفة بين النساء والرجال في تشكيلة المكتب، وإلى حضور عضوين شابين على الأقل دون الثلاثين من العمر كلما أمكن ذلك (المادتان 15 و17).']},
 ]},
 'en': {'label': 'About us', 'title': 'Our commitments', 'dek': 'The rules AMCIPP sets itself for the quality of its work, the openness of its data and the training of the next generation.', 'sections': [
  {'id': 'qualite', 'h2': 'Scientific quality', 'paras': [
    'For quantitative impact evaluations, an analysis plan is written before the outcome data are accessed, whenever the timetable allows. Processing is documented so that it can be reproduced, with the code, the intermediate data and a log of methodological choices (internal rules, article 32).',
    'No deliverable is released until the designated reviewer has approved it, and the scientific and ethics council organises peer review of deliverables (articles 24 and 32).']},
  {'id': 'donnees', 'h2': 'Open data and replication', 'paras': [
    'The anonymised data and code of each project are archived for at least five years after it closes, and may be shared for replication where the contract allows (article 51). One cross-cutting committee is devoted to data and open data (article 21).',
    'The association encourages the publication of all results, including inconclusive ones, to limit publication bias (article 52).']},
  {'id': 'integrite', 'h2': 'Scientific integrity', 'paras': [
    'Fabricating or falsifying data, plagiarism and the manipulation of results are serious misconduct, as is the deliberate failure to declare a conflict of interest. They expose those responsible to disciplinary proceedings, the heaviest sanction being expulsion (articles 12, 47 and 49).']},
  {'id': 'neutralite', 'h2': 'Neutrality', 'paras': [
    'The association is independent of any political, trade-union or religious organisation. Its work and public positions may not be used to support a party or a candidate, and members who hold political office speak in a personal capacity (article 48).']},
  {'id': 'releve', 'h2': 'The next generation and parity', 'paras': [
    'Doctoral students, master’s graduates and master’s students may join as junior members. They vote at the general assembly; doctoral students may stand for the board and master’s students may sit on committees (article 5).',
    'Where the project allows, each team includes at least one junior member, to build national evaluation capacity (article 28). Gender parity is sought in the board’s composition, as is the presence of junior members under thirty, at least two where possible (articles 15 and 17).']},
 ]},
}

_NAME = {'fr': 'Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement',
         'ar': 'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية',
         'en': 'Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes'}
_NAME_IN = lambda l, own: _NAME[l] if l == own else f'<span lang="{l}" dir="{"rtl" if l == "ar" else "ltr"}">{_NAME[l]}</span>'
P['medias'] = {
 'fr': {'label': 'À propos', 'title': 'Médias', 'dek': 'Contact presse, présentation de l’association et usage de son nom et de son logo.', 'sections': [
  {'id': 'presse', 'h2': 'Contact presse', 'paras': [
    'Le président est le porte-parole de l’association (statuts, article 12). Les journalistes peuvent écrire à l’association à l’adresse ci-dessous.'], 'email': True},
  {'id': 'en-bref', 'h2': 'L’AMCIPP en bref', 'paras': [
    'L’Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP) est une association scientifique à but non lucratif, créée en 2025 à Rabat par une quarantaine de chercheurs issus de plusieurs universités marocaines. Elle promeut la recherche en économie du développement et en évaluation d’impact, diffuse la culture des politiques fondées sur les preuves et renforce les capacités nationales, par la recherche, les études d’évaluation, la formation, l’expertise et l’organisation de manifestations scientifiques.']},
  {'id': 'nom-logo', 'h2': 'Nom et logo', 'paras': [
    'Le nom, le sigle et le logo de l’association ne peuvent être utilisés qu’avec l’autorisation du président (règlement intérieur, article 53). Les demandes sont adressées à l’association par courriel.'],
   'items': [('nom-fr', 'Nom en français', _NAME_IN('fr', 'fr')), ('nom-ar', 'Nom en arabe', _NAME_IN('ar', 'fr')),
             ('nom-en', 'Nom en anglais', _NAME_IN('en', 'fr')), ('sigle', 'Sigle', 'AMCIPP')], 'logos': True},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'الإعلام', 'dek': 'التواصل مع الصحافة، وتقديم الجمعية، واستعمال اسمها وشعارها.', 'sections': [
  {'id': 'presse', 'h2': 'التواصل مع الصحافة', 'paras': [
    'الرئيس هو الناطق الرسمي باسم الجمعية (القانون الأساسي، المادة 12)، ويمكن للصحفيين مراسلة الجمعية على العنوان التالي.'], 'email': True},
  {'id': 'en-bref', 'h2': 'الجمعية في سطور', 'paras': [
    'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية جمعية علمية لا تسعى إلى الربح، أسسها بالرباط سنة 2025 نحو أربعين باحثًا من عدة جامعات مغربية. وتعمل على تنمية البحث في اقتصاد التنمية وتقييم الأثر وتثمينه، ونشر ثقافة السياسات القائمة على الأدلة، وتعزيز القدرات الوطنية، من خلال البحث ودراسات التقييم والتكوين والخبرة وتنظيم التظاهرات العلمية.']},
  {'id': 'nom-logo', 'h2': 'الاسم والشعار', 'paras': [
    'لا يجوز استعمال اسم الجمعية أو مختصرها أو شعارها إلا بإذن من الرئيس (النظام الداخلي، المادة 53)، وتوجَّه الطلبات إلى الجمعية عبر البريد الإلكتروني.'],
   'items': [('nom-ar', 'الاسم بالعربية', _NAME_IN('ar', 'ar')), ('nom-fr', 'الاسم بالفرنسية', _NAME_IN('fr', 'ar')),
             ('nom-en', 'الاسم بالإنجليزية', _NAME_IN('en', 'ar')), ('sigle', 'المختصر', '<span lang="fr" dir="ltr">AMCIPP</span>')], 'logos': True},
 ]},
 'en': {'label': 'About us', 'title': 'Media', 'dek': 'Press contact, a short presentation of the association and the use of its name and logo.', 'sections': [
  {'id': 'presse', 'h2': 'Press contact', 'paras': [
    'The president is the association’s spokesperson (statutes, article 12). Journalists can write to the association at the address below.'], 'email': True},
  {'id': 'en-bref', 'h2': 'AMCIPP in brief', 'paras': [
    'The Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes (AMCIPP) is a non-profit scientific association, founded in Rabat in 2025 by some forty researchers from several Moroccan universities. It promotes research in development economics and impact evaluation, spreads the culture of evidence-based policy and builds national capacity, through research, evaluation studies, training, expertise and scientific events.']},
  {'id': 'nom-logo', 'h2': 'Name and logo', 'paras': [
    'The association’s name, acronym and logo may be used only with the president’s permission (internal rules, article 53). Requests are sent to the association by email.'],
   'items': [('nom-en', 'Name in English', _NAME_IN('en', 'en')), ('nom-fr', 'Name in French', _NAME_IN('fr', 'en')),
             ('nom-ar', 'Name in Arabic', _NAME_IN('ar', 'en')), ('sigle', 'Acronym', 'AMCIPP')], 'logos': True},
 ]},
}
LOGO_ALT = {'fr': ('Logo de l’AMCIPP en couleurs', 'Logo de l’AMCIPP en blanc'), 'ar': ('شعار الجمعية بالألوان', 'شعار الجمعية بالأبيض'),
            'en': ('AMCIPP logo in colour', 'AMCIPP logo in white')}

DESC['gouvernance'] = {'fr': 'Comment l’AMCIPP est gouvernée : assemblée générale, bureau exécutif, conseil scientifique et d’éthique, commissions et contrôle financier.',
                       'ar': 'كيف تُدبَّر الجمعية: الجمع العام والمكتب المسير والمجلس العلمي والأخلاقي واللجان والمراقبة المالية.',
                       'en': 'How AMCIPP is governed: general assembly, executive board, scientific and ethics council, committees and financial control.'}
DESC['engagements'] = {'fr': 'Les règles que l’AMCIPP s’impose : qualité scientifique, données ouvertes, intégrité, neutralité, relève et parité.',
                       'ar': 'القواعد التي تلتزم بها الجمعية: الجودة العلمية والمعطيات المفتوحة والنزاهة والحياد والخلف والمناصفة.',
                       'en': 'The rules AMCIPP sets itself: scientific quality, open data, integrity, neutrality, the next generation and parity.'}
DESC['medias'] = {'fr': 'Contact presse de l’AMCIPP, présentation courte de l’association et règles d’usage de son nom et de son logo.',
                  'ar': 'التواصل الصحفي مع الجمعية، وتقديم موجز لها، وقواعد استعمال اسمها وشعارها.',
                  'en': 'AMCIPP press contact, a short presentation of the association and the rules for using its name and logo.'}

# Sub-navigation shown under the page title on every page of the À propos rubric, like McKinsey's About Us
SUBNAV = {'keys': ['apropos', 'mission', 'gouvernance', 'engagements', 'medias'],
 'fr': {'aria': 'Pages de la rubrique À propos', 'apropos': 'Vue d’ensemble', 'mission': 'Mission et valeurs', 'gouvernance': 'Gouvernance', 'engagements': 'Nos engagements', 'medias': 'Médias'},
 'ar': {'aria': 'صفحات ركن عن الجمعية', 'apropos': 'نظرة عامة', 'mission': 'الرسالة والقيم', 'gouvernance': 'الحكامة', 'engagements': 'التزاماتنا', 'medias': 'الإعلام'},
 'en': {'aria': 'Pages in About us', 'apropos': 'Overview', 'mission': 'Mission and values', 'gouvernance': 'Governance', 'engagements': 'Our commitments', 'medias': 'Media'}}
for _k in ('gouvernance', 'engagements', 'medias'):
    PAGE_RUBRIC[_k] = 'apropos'

# The same row on the other rubrics that have several pages
SUBNAVS = {'apropos': SUBNAV,
 'activites': {'keys': ['activites', 'commanditaires', 'projets'],
  'fr': {'aria': 'Pages de la rubrique Activités', 'activites': 'Vue d’ensemble', 'commanditaires': 'Évaluations sur commande', 'projets': 'Projets et partenariats'},
  'ar': {'aria': 'صفحات ركن الأنشطة', 'activites': 'نظرة عامة', 'commanditaires': 'التقييمات بطلب', 'projets': 'المشاريع والشراكات'},
  'en': {'aria': 'Pages in Activities', 'activites': 'Overview', 'commanditaires': 'Commissioned evaluations', 'projets': 'Projects and partnerships'}},
 'publications': {'keys': ['publications', 'veille'],
  'fr': {'aria': 'Pages de la rubrique Publications', 'publications': 'Nos publications', 'veille': 'Veille'},
  'ar': {'aria': 'صفحات ركن المنشورات', 'publications': 'منشورات الجمعية', 'veille': 'الرصد'},
  'en': {'aria': 'Pages in Publications', 'publications': 'Our publications', 'veille': 'Evaluation watch'}},
}
