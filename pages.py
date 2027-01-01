# Section pages of the AMCIPP site, French, Arabic and English.
# Sources: note de présentation (note.txt), statuts (statuts.txt), règlement intérieur (ri.txt), the president's text.
# A section is a dict: id, h2, and any of paras, items (id, name, text), steps.

P = {}

# The president's word goes online once he has approved its text: until then it stays out of the page and the menu,
# instead of standing on the site under his title with a note saying it is a draft.
PRESIDENT_WORD_VALIDATED = True   # approved by the president (M. Laarabi, 1 Jan 2027)

P['apropos'] = {
 'fr': {'label': 'À propos', 'title': 'Une association de chercheurs en évaluation d’impact',
        'dek': 'L’AMCIPP est une association scientifique à but non lucratif, créée en 2025 par une quarantaine de chercheurs issus de plusieurs universités marocaines.',
        'sections': [
  {'id': 'mot-du-president', 'h2': 'Le mot du président', 'word': [
    'Depuis 2011, la Constitution confie au Parlement l’évaluation des politiques publiques. Dix ans plus tard, le Nouveau Modèle de Développement a demandé que cette évaluation devienne systématique et qu’elle fasse une plus large place à l’expérimentation. Nos universités, de leur côté, ont ouvert des formations et des programmes de recherche consacrés à ces méthodes.',
    'La demande existe, les compétences aussi. Nous avons fondé l’AMCIPP en 2025, à une quarantaine de chercheurs venus de plusieurs universités marocaines, pour que l’une rencontre les autres. Nous partons d’une règle simple : une politique publique se juge sur ses effets mesurés, par des méthodes que d’autres peuvent refaire, et l’évaluateur reste seul maître de ses conclusions.',
    'L’association ne défend aucune politique et n’appartient à aucun parti. Elle répond aux institutions qui veulent savoir ce que leurs programmes changent réellement, et elle tient à publier ses résultats, même lorsqu’ils déçoivent.',
    'L’AMCIPP est ouverte aux chercheurs comme aux praticiens de l’évaluation, et elle fait une place particulière à celles et ceux qui préparent une thèse ou un master dans ce domaine.'],
   'sign': ('Abdellatif Chatri', 'Président de l’AMCIPP'),
   'bio': ['Abdellatif Chatri est professeur de l’enseignement supérieur en économie et finance à l’Université Mohammed V de Rabat, où il coordonne depuis 2017 le master consacré à l’économie et à l’évaluation des politiques publiques. Avant de rejoindre l’université en 2011, il a passé près de dix ans au ministère de l’Économie et des Finances, à la Direction du Trésor et des Finances extérieures, où il a dirigé un service chargé de la macroéconomie et de la dette intérieure. Il intervient également comme consultant auprès de plusieurs institutions nationales et internationales.',
           'Ses recherches portent sur l’économie du développement et l’évaluation d’impact des politiques publiques, le changement structurel et la complexité économique, l’économie du travail, l’économie monétaire et financière et les finances publiques. Ses travaux ont été publiés notamment chez Elsevier, Springer, Wiley et Taylor &amp; Francis. Il est auteur, coauteur ou codirecteur de quatre ouvrages consacrés aux politiques actives du marché du travail, à l’économie monétaire et financière, à l’ouverture et à la croissance au Maroc, et à une vision intégrée de l’économie marocaine.'],
   'img': ('apropos-president-300.jpg', 380, 310, 'Abdellatif Chatri, président de l’AMCIPP', 'apropos-president-600.jpg'),
   'hold': not PRESIDENT_WORD_VALIDATED},
  {'id': 'rubrique', 'h2': 'L’AMCIPP en détail', 'pindex': ['mission', 'histoire', 'gouvernance', 'engagements', 'medias', 'contact']},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'جمعية باحثين في تقييم الأثر',
        'dek': 'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية جمعية علمية لا تسعى إلى الربح، أسّسها سنة 2025 نحو أربعين باحثًا من عدة جامعات مغربية.',
        'sections': [
  {'id': 'mot-du-president', 'h2': 'كلمة الرئيس', 'word': [
    'منذ سنة 2011، يُسند الدستور إلى البرلمان تقييم السياسات العمومية. وبعد عشر سنوات، طالب النموذج التنموي الجديد بأن يصبح هذا التقييم ممارسة منتظمة وأن يفسح مجالًا أوسع للتجريب. وفتحت جامعاتنا من جهتها تكوينات وبرامج بحث مخصصة لهذه المناهج.',
    'فالطلب قائم، والكفاءات كذلك. وقد أسّسنا الجمعية سنة 2025، نحو أربعين باحثًا من عدة جامعات مغربية، للجمع بينهما. وننطلق من قاعدة بسيطة: يُحكم على السياسة العمومية بآثارها المقيسة، وبمناهج يستطيع غيرنا إعادة تطبيقها، ويبقى المقيِّم وحده صاحب استنتاجاته.',
    'لا تدافع الجمعية عن أي سياسة ولا تنتمي إلى أي حزب. وهي تستجيب للمؤسسات التي تريد أن تعرف ما تغيّره برامجها فعلًا، وتحرص على نشر نتائجها حتى حين تأتي مخيِّبة.',
    'والجمعية مفتوحة للباحثين ولممارسي التقييم، وتخصص مكانًا خاصًا لمن يُعدّون أطروحة أو ماستر في هذا المجال.'],
   'sign': ('عبد اللطيف الشطري', 'رئيس الجمعية'),
   'bio': ['عبد اللطيف الشطري أستاذ التعليم العالي في الاقتصاد والمالية بجامعة محمد الخامس بالرباط، حيث يتولى منذ سنة 2017 تنسيق ماستر الاقتصاد وتقييم السياسات العمومية. التحق بالجامعة سنة 2011 بعد قرابة عشر سنوات قضاها بمديرية الخزينة والمالية الخارجية التابعة لوزارة الاقتصاد والمالية، تولى خلالها رئاسة مصلحة مكلفة بالاقتصاد الكلي والدين الداخلي. كما يعمل خبيرًا استشاريًا لدى عدة مؤسسات وطنية ودولية.',
           'تنصبّ أبحاثه على اقتصاد التنمية وتقييم أثر السياسات العمومية، والتحول الهيكلي والتعقيد الاقتصادي، واقتصاد الشغل، والاقتصاد النقدي والمالي، والمالية العمومية. وصدرت أعماله عن عدة دور نشر، من بينها <span lang="en" dir="ltr">Elsevier</span> و<span lang="en" dir="ltr">Springer</span> و<span lang="en" dir="ltr">Wiley</span> و<span lang="en" dir="ltr">Taylor &amp; Francis</span>. وله أربعة كتب، بين تأليف فردي ومشترك وتنسيق، تتناول السياسات النشيطة للتشغيل، والاقتصاد النقدي والمالي، والانفتاح والنمو في المغرب، والاقتصاد المغربي وفق رؤية مندمجة.'],
   'img': ('apropos-president-300.jpg', 380, 310, 'عبد اللطيف الشطري، رئيس الجمعية', 'apropos-president-600.jpg'),
   'hold': not PRESIDENT_WORD_VALIDATED},
  {'id': 'rubrique', 'h2': 'الجمعية بالتفصيل', 'pindex': ['mission', 'histoire', 'gouvernance', 'engagements', 'medias', 'contact']},
 ]},
 'en': {'label': 'About us', 'title': 'An association of impact evaluation researchers',
        'dek': 'AMCIPP is a non-profit scientific association, founded in 2025 by some forty researchers from several Moroccan universities.',
        'sections': [
  {'id': 'mot-du-president', 'h2': 'A word from the president', 'word': [
    'Since 2011, Morocco’s Constitution has given Parliament the task of evaluating public policies. Ten years later, the New Development Model called for that evaluation to become systematic and to make more room for experimentation. Our universities, for their part, have opened courses and research programmes devoted to these methods.',
    'The demand is there, and so are the skills. In 2025, some forty of us, researchers from several Moroccan universities, founded AMCIPP to bring the two together. We start from one simple rule: a public policy is judged by its measured effects, using methods that others can reproduce, and the evaluator alone owns the conclusions.',
    'The association defends no policy and belongs to no party. It answers institutions that want to know what their programmes actually change, and it is committed to publishing its results, even when they disappoint.',
    'AMCIPP is open to researchers and evaluation practitioners alike, and it keeps a special place for those preparing a doctorate or a master’s degree in the field.'],
   'sign': ('Abdellatif Chatri', 'President of AMCIPP'),
   'bio': ['Abdellatif Chatri is Full Professor of Economics and Finance at Mohammed V University in Rabat, where he has coordinated the Master’s programme in Economics and Public Policy Evaluation since 2017. Before joining the university in 2011, he spent nearly ten years at the Ministry of Economy and Finance, in the Treasury and External Finance Department, where he headed a unit covering macroeconomics and domestic debt. He also works as a consultant for several national and international institutions.',
           'His research covers development economics and the impact evaluation of public policies, structural change and economic complexity, labour economics, monetary and financial economics, and public finance. His work has been published by Elsevier, Springer, Wiley and Taylor &amp; Francis, among others. He has written, co-written or co-edited four books on active labour market policy, monetary and financial economics, openness and growth in Morocco, and an integrated vision of the Moroccan economy.'],
   'img': ('apropos-president-300.jpg', 380, 310, 'Abdellatif Chatri, President of AMCIPP', 'apropos-president-600.jpg'),
   'hold': not PRESIDENT_WORD_VALIDATED},
  {'id': 'rubrique', 'h2': 'AMCIPP in detail', 'pindex': ['mission', 'histoire', 'gouvernance', 'engagements', 'medias', 'contact']},
 ]},
}

P['mission'] = {
 'fr': {'label': 'À propos', 'title': 'Mission et valeurs', 'dek': 'La mission de l’AMCIPP et les quatre valeurs sur lesquelles elle fonde son action.', 'sections': [
  {'id': 'valeurs', 'values': True, 'h2': 'Valeurs', 'paras': [
    'Inscrite dans les standards internationaux de l’évaluation, qu’elle adapte au contexte marocain, l’association fonde son action sur quatre valeurs.'],
   'items': [('rigueur', 'Rigueur et intégrité scientifique', 'Des démarches documentées et reproductibles, et le refus de toute manipulation des résultats.'),
             ('independance', 'Indépendance, neutralité et transparence', 'Les conclusions relèvent des seuls évaluateurs. L’association n’a aucune allégeance à une organisation politique ou syndicale, et chaque intervenant déclare ses intérêts au préalable.'),
             ('respect', 'Respect des personnes', 'Consentement éclairé, confidentialité et protection des données.'),
             ('equite', 'Utilité publique et équité', 'Des évaluations au service du bien commun, attentives aux effets distributifs et à la réduction des inégalités.')]},
  {'id': 'mission', 'h2': 'Mission', 'paras': 'MISSION_TEXT'},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'الرسالة والقيم', 'dek': 'رسالة الجمعية والقيم الأربع التي تقوم عليها.', 'sections': [
  {'id': 'valeurs', 'values': True, 'h2': 'القيم', 'paras': [
    'تستند الجمعية في عملها إلى المعايير الدولية للتقييم، وتكيّفها مع السياق المغربي، وتقوم على أربع قيم.'],
   'items': [('rigueur', 'الصرامة والنزاهة العلمية', 'مقاربات موثقة وقابلة للإعادة، ورفض أي تلاعب بالنتائج.'),
             ('independance', 'الاستقلالية والحياد والشفافية', 'تعود الاستنتاجات إلى المقيّمين وحدهم. ولا تدين الجمعية بالولاء لأي تنظيم سياسي أو نقابي، ويصرّح كل متدخل بمصالحه مسبقًا.'),
             ('respect', 'احترام الأشخاص', 'الموافقة المستنيرة والسرية وحماية المعطيات.'),
             ('equite', 'المنفعة العامة والإنصاف', 'تقييمات في خدمة الصالح العام، تولي عناية للآثار التوزيعية وللحد من الفوارق.')]},
  {'id': 'mission', 'h2': 'الرسالة', 'paras': 'MISSION_TEXT'},
 ]},
 'en': {'label': 'About us', 'title': 'Mission and values', 'dek': 'AMCIPP’s mission and the four values on which it bases its work.', 'sections': [
  {'id': 'valeurs', 'values': True, 'h2': 'Values', 'paras': [
    'Rooted in international evaluation standards, which it adapts to the Moroccan context, the association bases its work on four values.'],
   'items': [('rigueur', 'Rigour and scientific integrity', 'Documented, reproducible methods and the refusal of any manipulation of results.'),
             ('independance', 'Independence, neutrality and transparency', 'Conclusions belong to the evaluators alone. The association owes no allegiance to any political party or trade union, and every contributor declares their interests in advance.'),
             ('respect', 'Respect for people', 'Informed consent, confidentiality and data protection.'),
             ('equite', 'Public benefit and equity', 'Evaluations that serve the common good, with attention to distributional effects and to reducing inequality.')]},
  {'id': 'mission', 'h2': 'Mission', 'paras': 'MISSION_TEXT'},
 ]},
}

# The association's history, a page of its own since 1 Jan 2027 (it was a block of the overview): its milestones, each
# one already stated elsewhere on the site, with the photo of the founding members on the day of the constituent assembly
_JN, _JNA = '<i lang="en">Applied Economics and Policy Evaluation Review</i>', '<i lang="en" dir="ltr">Applied Economics and Policy Evaluation Review</i>'
P['histoire'] = {
 'fr': {'label': 'À propos', 'title': 'Histoire', 'dek': 'Les étapes de l’association depuis son assemblée générale constitutive, réunie à Rabat le 3 septembre 2025.', 'sections': [
  {'id': 'reperes', 'h2': 'Repères', 'img': ('apropos-assemblee-350.jpg', 380, 285, 'Les membres fondateurs de l’AMCIPP le jour de l’assemblée générale constitutive, à Rabat, le 3 septembre 2025', 'apropos-assemblee-700.jpg'), 'timeline': [
    ('2025-09-03', 'L’assemblée générale constitutive, réunie à Rabat, adopte les statuts de l’association.'),
    ('2026-05-14', 'Les statuts de l’association sont modifiés.'),
    ('2026-11-28', 'Le bureau adopte le règlement intérieur, qui organise l’adhésion, la gouvernance, la conduite des projets d’évaluation et la déontologie.'),
    ('2026-12', f'La revue scientifique de l’association reçoit son nom : {_JN}.'),
    ('2026-12-30', 'L’association annonce son colloque, qui se tiendra à Rabat le jeudi 6 mai 2027.')]},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'تاريخ الجمعية', 'dek': 'محطات الجمعية منذ جمعها العام التأسيسي المنعقد بالرباط يوم 3 شتنبر 2025.', 'sections': [
  {'id': 'reperes', 'h2': 'محطات', 'img': ('apropos-assemblee-350.jpg', 380, 285, 'الأعضاء المؤسسون للجمعية يوم الجمع العام التأسيسي بالرباط، 3 شتنبر 2025', 'apropos-assemblee-700.jpg'), 'timeline': [
    ('2025-09-03', 'صادق الجمع العام التأسيسي المنعقد بالرباط على القانون الأساسي للجمعية.'),
    ('2026-05-14', 'عُدِّل القانون الأساسي للجمعية.'),
    ('2026-11-28', 'صادق المكتب على النظام الداخلي الذي ينظم الانخراط والحكامة وتدبير مشاريع التقييم وأخلاقيات العمل.'),
    ('2026-12', f'استقر اسم المجلة العلمية للجمعية على {_JNA}.'),
    ('2026-12-30', 'أعلنت الجمعية عن ندوتها التي تنعقد بالرباط يوم الخميس 6 ماي 2027.')]},
 ]},
 'en': {'label': 'About us', 'title': 'History', 'dek': 'The association’s milestones since its constituent general assembly, held in Rabat on 3 September 2025.', 'sections': [
  {'id': 'reperes', 'h2': 'Milestones', 'img': ('apropos-assemblee-350.jpg', 380, 285, 'AMCIPP’s founding members on the day of the constituent general assembly, Rabat, 3 September 2025', 'apropos-assemblee-700.jpg'), 'timeline': [
    ('2025-09-03', 'The constituent general assembly, held in Rabat, adopted the association’s statutes.'),
    ('2026-05-14', 'The association’s statutes were amended.'),
    ('2026-11-28', 'The executive board adopted the internal rules, which govern membership, governance, the conduct of evaluation projects and professional ethics.'),
    ('2026-12', f'The association’s scientific journal was named {_JN}.'),
    ('2026-12-30', 'The association announced its conference, to be held in Rabat on Thursday 6 May 2027.')]},
 ]},
}

# Contact, a page of its own again (1 Jan 2027): the one address, and where each kind of request is answered
P['contact'] = {
 'fr': {'label': 'À propos', 'title': 'Contact', 'dek': 'L’adresse à laquelle écrire à l’AMCIPP, et la page à consulter selon l’objet de la demande.', 'sections': [
  {'id': 'ecrire', 'h2': 'Écrire à l’AMCIPP', 'paras': ['L’association reçoit les demandes à l’adresse suivante.'], 'email': True},
  {'id': 'demandes', 'h2': 'Selon la demande', 'items': [
    ('evaluation', 'Confier une évaluation', 'La démarche proposée aux institutions qui souhaitent faire évaluer une politique ou un programme est décrite sur la page [[commanditaires|Commanditaires]].'),
    ('presse', 'Presse', 'La page [[medias|Médias]] réunit le contact presse, une présentation de l’association et les règles d’usage de son nom et de son logo.'),
    ('adhesion', 'Adhésion', 'Les catégories de membres et la procédure d’adhésion figurent sur la page [[adhesion|Adhésion]].'),
    ('colloque', 'Colloque 2027', 'L’appel à contributions, les dates et les informations pratiques du colloque du 6 mai 2027 sont réunis sur [[colloque|la page du colloque]].')]},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'اتصل بنا', 'dek': 'العنوان الذي تُراسَل عليه الجمعية، والصفحة التي يُرجع إليها حسب موضوع الطلب.', 'sections': [
  {'id': 'ecrire', 'h2': 'مراسلة الجمعية', 'paras': ['تتلقى الجمعية الطلبات على العنوان التالي.'], 'email': True},
  {'id': 'demandes', 'h2': 'حسب الطلب', 'items': [
    ('evaluation', 'طلب تقييم', 'تُعرض المقاربة المقترحة على المؤسسات الراغبة في تقييم سياسة أو برنامج في صفحة [[commanditaires|الجهات صاحبة الطلب]].'),
    ('presse', 'الصحافة', 'تجمع صفحة [[medias|الإعلام]] التواصل الصحفي وتقديمًا للجمعية وقواعد استعمال اسمها وشعارها.'),
    ('adhesion', 'الانخراط', 'ترد فئات الأعضاء ومسطرة الانخراط في صفحة [[adhesion|الانخراط]].'),
    ('colloque', 'ندوة 2027', 'تجمع [[colloque|صفحة الندوة]] الدعوة إلى المساهمة والتواريخ والمعلومات العملية الخاصة بندوة 6 ماي 2027.')]},
 ]},
 'en': {'label': 'About us', 'title': 'Contact', 'dek': 'The address to write to AMCIPP, and the page to consult for each kind of request.', 'sections': [
  {'id': 'ecrire', 'h2': 'Writing to AMCIPP', 'paras': ['The association receives requests at the following address.'], 'email': True},
  {'id': 'demandes', 'h2': 'By request', 'items': [
    ('evaluation', 'Commissioning an evaluation', 'The approach offered to institutions that wish to have a policy or programme evaluated is set out on the [[commanditaires|Commissioning]] page.'),
    ('presse', 'Press', 'The [[medias|Media]] page brings together the press contact, a presentation of the association and the rules for using its name and logo.'),
    ('adhesion', 'Membership', 'The membership categories and the application procedure are on the [[adhesion|Membership]] page.'),
    ('colloque', 'Conference 2027', 'The call for papers, the dates and the practical information for the conference of 6 May 2027 are on [[colloque|the conference page]].')]},
 ]},
}

# Gouvernance opens on a chart of the bodies and what ties them (statutes, articles 11 and 12; internal rules, articles 5,
# 17, 19, 20 and 24): each box leads to its part of the page, the members to Adhésion and the committees to their overview
ORG = {
 'fr': {'caption': 'Les organes de l’AMCIPP et leurs liens',
        'members': ('Membres', 'Actifs, juniors, institutionnels et honoraires'), 'make': 'forment',
        'ag': ('Assemblée générale', 'Instance suprême, réunie tous les quatre ans'), 'elects': 'élit le bureau', 'reports': 'rapports moral et financier',
        'bureau': ('Bureau exécutif', 'Treize membres au plus, réunis au moins une fois par trimestre'), 'appoints': 'désigne', 'advises': 'avis',
        'conseil': ('Conseil scientifique et d’éthique', 'Le président et quatre à six membres, dont deux extérieurs au moins'),
        'creates': 'crée les commissions et désigne leurs coordinateurs', 'semester': 'rapport d’activité tous les six mois',
        'com': ('Commissions', 'Quatre transversales et six sectorielles'), 'side': 'Le bureau désigne le conseil scientifique et d’éthique, qui lui donne son avis.'},
 'ar': {'caption': 'هيئات الجمعية والعلاقات بينها',
        'members': ('الأعضاء', 'العاملون والشباب والمؤسساتيون والشرفيون'), 'make': 'يشكّلون',
        'ag': ('الجمع العام', 'أعلى هيئة، ينعقد كل أربع سنوات'), 'elects': 'ينتخب المكتب', 'reports': 'التقريران الأدبي والمالي',
        'bureau': ('المكتب المسير', 'ثلاثة عشر عضوًا على الأكثر، يجتمع مرة كل ثلاثة أشهر على الأقل'), 'appoints': 'يعيّن', 'advises': 'رأي',
        'conseil': ('المجلس العلمي والأخلاقي', 'الرئيس ومن أربعة إلى ستة أعضاء، منهم اثنان على الأقل من خارج الجمعية'),
        'creates': 'يُحدث اللجان ويعيّن منسقيها', 'semester': 'تقرير نشاط كل ستة أشهر',
        'com': ('اللجان', 'أربع لجان أفقية وست لجان قطاعية'), 'side': 'يعيّن المكتب المجلس العلمي والأخلاقي، ويبدي المجلس رأيه للمكتب.'},
 'en': {'caption': 'AMCIPP’s bodies and how they are linked',
        'members': ('Members', 'Active, junior, institutional and honorary'), 'make': 'make up',
        'ag': ('General assembly', 'Highest body, meets every four years'), 'elects': 'elects the board', 'reports': 'activity and financial reports',
        'bureau': ('Executive board', 'Thirteen members at most, meets at least once a quarter'), 'appoints': 'appoints', 'advises': 'advice',
        'conseil': ('Scientific and ethics council', 'The president and four to six members, at least two from outside'),
        'creates': 'sets up the committees and appoints their coordinators', 'semester': 'activity report every six months',
        'com': ('Committees', 'Four cross-cutting and six sectoral'), 'side': 'The board appoints the scientific and ethics council, which advises it.'},
}
ORG_REFS = {'fr': 'Références : ', 'ar': 'المراجع: ', 'en': 'References: '}

P['commissions'] = {
 'fr': {'label': 'Commissions', 'title': 'Les commissions',
        'dek': 'Les activités de l’AMCIPP sont portées par quatre commissions transversales et six commissions sectorielles.', 'sections': [
  {'id': 'transversales', 'h2': 'Commissions transversales', 'paras': [
    'Les commissions transversales sont permanentes. Elles sont créées dès l’adoption du règlement intérieur, dont l’article 21 fixe leurs attributions.'],
   'items': [('projets-partenariats', 'Projets et partenariats', 'Veille sur les appels d’offres, montage des réponses, relations avec les commanditaires et les bailleurs. Coordination : Redouan Abdenour.' + ' [[com-projets|Page de la commission]]'),
             ('formation', 'Formation et développement des capacités', 'Écoles d’été, ateliers méthodologiques, séminaires de formation, parcours de développement et de certification des compétences. Coordination : Mohammed Bijou.' + ' [[com-formation|Page de la commission]]'),
             ('evenements-publications', 'Événements scientifiques, publications et communication', 'Colloques et conférences, cahiers de recherche, notes de politique, site internet, lettres d’information et communication institutionnelle. Coordination : Selma Sidki.' + ' [[com-evenements|Page de la commission]]'),
             ('donnees-ouvertes', 'Données et données ouvertes', 'Bases de données, éthique, collecte, traitement, documentation et reproduction, qualité et données ouvertes. Coordination : Rachid Maataoui. [[com-donnees|Page de la commission]]')]},
  {'id': 'sectorielles', 'h2': 'Commissions sectorielles', 'paras': [
    'Les commissions sectorielles reflètent les compétences et les domaines d’intérêt des membres. Elles développent les activités scientifiques et les travaux de recherche de leur domaine, en complémentarité avec les commissions transversales.'],
   'items': [('capital-humain', 'Capital humain et marché du travail', 'Coordination : Anass Zidane. [[com-capital|Page de la commission]]'),
             ('pauvrete-inegalites', 'Pauvreté, inégalités et inclusion', 'Coordination : Mohamed Laarabi. [[com-pauvrete|Page de la commission]]'),
             ('climat-territoires', 'Climat, énergie et développement territorial', 'Coordination : Meryem Bouaoud. [[com-climat|Page de la commission]]'),
             ('secteurs-productifs', 'Secteurs productifs, investissements et politiques économiques', 'Coordination : Hicham Baddi. [[com-secteurs|Page de la commission]]'),
             ('gouvernance-institutions', 'Gouvernance et institutions', 'Coordination : Jalal Ktit. [[com-gouvernance|Page de la commission]]'),
             ('digitalisation-ia', 'Digitalisation et intelligence artificielle', 'Coordination : Amina Nafid.' + ' [[com-digital|Page de la commission]]')]},
  {'id': 'fonctionnement', 'h2': 'Fonctionnement', 'paras': [
    'Le coordinateur de chaque commission est un membre actif ou un membre junior désigné par le bureau. Des experts extérieurs peuvent participer aux travaux, sans voix délibérative.',
    'Chaque commission adresse un rapport d’activité au bureau au moins tous les six mois. Lorsqu’une activité mobilise plusieurs commissions, le bureau coordonne leur collaboration.']},
 ]},
 'ar': {'label': 'اللجان', 'title': 'لجان الجمعية',
        'dek': 'تتولى أربع لجان أفقية وست لجان قطاعية أنشطة الجمعية.', 'sections': [
  {'id': 'transversales', 'h2': 'اللجان الأفقية', 'paras': [
    'اللجان الأفقية لجان دائمة، أُحدثت بمجرد المصادقة على النظام الداخلي الذي تحدد مادته الحادية والعشرون اختصاصاتها.'],
   'items': [('projets-partenariats', 'المشاريع والشراكات', 'رصد طلبات العروض، وإعداد الأجوبة عنها، والعلاقات مع الجهات صاحبة الطلب والجهات المانحة. التنسيق: Redouan Abdenour.' + ' [[com-projets|صفحة اللجنة]]'),
             ('formation', 'التكوين وتنمية القدرات', 'المدارس الصيفية والورشات المنهجية وحلقات التكوين ومسارات تطوير الكفاءات والإشهاد عليها. التنسيق: Mohammed Bijou.' + ' [[com-formation|صفحة اللجنة]]'),
             ('evenements-publications', 'التظاهرات العلمية والنشر والتواصل', 'الندوات والمؤتمرات، ودفاتر البحث، ومذكرات السياسات، والموقع الإلكتروني، والنشرات الإخبارية، والتواصل المؤسساتي. التنسيق: Selma Sidki.' + ' [[com-evenements|صفحة اللجنة]]'),
             ('donnees-ouvertes', 'المعطيات والمعطيات المفتوحة', 'قواعد المعطيات، والأخلاقيات، والجمع والمعالجة، والتوثيق وإعادة الإنتاج، والجودة، والمعطيات المفتوحة. التنسيق: Rachid Maataoui. [[com-donnees|صفحة اللجنة]]')]},
  {'id': 'sectorielles', 'h2': 'اللجان القطاعية', 'paras': [
    'تعكس اللجان القطاعية كفاءات الأعضاء ومجالات اهتمامهم، وتطوّر الأنشطة العلمية وأعمال البحث في مجالاتها، في تكامل مع اللجان الأفقية.'],
   'items': [('capital-humain', 'الرأسمال البشري وسوق الشغل', 'التنسيق: Anass Zidane. [[com-capital|صفحة اللجنة]]'),
             ('pauvrete-inegalites', 'الفقر والفوارق والإدماج', 'التنسيق: Mohamed Laarabi. [[com-pauvrete|صفحة اللجنة]]'),
             ('climat-territoires', 'المناخ والطاقة والتنمية الترابية', 'التنسيق: Meryem Bouaoud. [[com-climat|صفحة اللجنة]]'),
             ('secteurs-productifs', 'القطاعات الإنتاجية والاستثمار والسياسات الاقتصادية', 'التنسيق: Hicham Baddi. [[com-secteurs|صفحة اللجنة]]'),
             ('gouvernance-institutions', 'الحكامة والمؤسسات', 'التنسيق: Jalal Ktit. [[com-gouvernance|صفحة اللجنة]]'),
             ('digitalisation-ia', 'الرقمنة والذكاء الاصطناعي', 'التنسيق: Amina Nafid.' + ' [[com-digital|صفحة اللجنة]]')]},
  {'id': 'fonctionnement', 'h2': 'سير عمل اللجان', 'paras': [
    'ينسق كل لجنة عضو عامل أو عضو شاب يعيّنه المكتب، ويمكن لخبراء من خارج الجمعية المشاركة في أشغالها دون صوت تقريري.',
    'ترفع كل لجنة تقرير نشاط إلى المكتب مرة كل ستة أشهر على الأقل، وحين يتطلب نشاط ما تدخّل عدة لجان، يتولى المكتب تنسيق عملها المشترك.']},
 ]},
 'en': {'label': 'Committees', 'title': 'Committees',
        'dek': 'AMCIPP’s work is carried by four cross-cutting committees and six sectoral committees.', 'sections': [
  {'id': 'transversales', 'h2': 'Cross-cutting committees', 'paras': [
    'The cross-cutting committees are permanent. They were created on the adoption of the internal rules, whose article 21 sets out their remit.'],
   'items': [('projets-partenariats', 'Projects and partnerships', 'Monitoring calls for tenders, preparing bids, and relations with commissioning bodies and funders. Coordinator: Redouan Abdenour.' + ' [[com-projets|The committee’s page]]'),
             ('formation', 'Training and capacity development', 'Summer schools, methods workshops, training seminars, and skills development and certification tracks. Coordinator: Mohammed Bijou.' + ' [[com-formation|The committee’s page]]'),
             ('evenements-publications', 'Scientific events, publications and communication', 'Conferences, research papers, policy briefs, the website, newsletters and institutional communication. Coordinator: Selma Sidki.' + ' [[com-evenements|The committee’s page]]'),
             ('donnees-ouvertes', 'Data and open data', 'Databases, ethics, collection, processing, documentation and replication, quality and open data. Coordinator: Rachid Maataoui. [[com-donnees|The committee’s page]]')]},
  {'id': 'sectorielles', 'h2': 'Sectoral committees', 'paras': [
    'The sectoral committees reflect the members’ expertise and interests. They develop scientific activities and research in their fields, in step with the cross-cutting committees.'],
   'items': [('capital-humain', 'Human capital and the labour market', 'Coordinator: Anass Zidane. [[com-capital|The committee’s page]]'),
             ('pauvrete-inegalites', 'Poverty, inequality and inclusion', 'Coordinator: Mohamed Laarabi. [[com-pauvrete|The committee’s page]]'),
             ('climat-territoires', 'Climate, energy and territorial development', 'Coordinator: Meryem Bouaoud. [[com-climat|The committee’s page]]'),
             ('secteurs-productifs', 'Productive sectors, investment and economic policy', 'Coordinator: Hicham Baddi. [[com-secteurs|The committee’s page]]'),
             ('gouvernance-institutions', 'Governance and institutions', 'Coordinator: Jalal Ktit. [[com-gouvernance|The committee’s page]]'),
             ('digitalisation-ia', 'Digitalisation and artificial intelligence', 'Coordinator: Amina Nafid.' + ' [[com-digital|The committee’s page]]')]},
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
    'L’association encourage la publication des résultats, y compris non concluants, afin de limiter les biais de publication.'],
   'soon': {'kind': 'text', 'lead': 'Les premiers cahiers de recherche et notes de politique de l’AMCIPP paraîtront sur cette page.'}},
 ]},
 'ar': {'label': 'المنشورات', 'title': 'منشورات الجمعية', 'dek': '', 'sections': [
  {'id': 'cahiers', 'h2': 'دفاتر البحث ومذكرات السياسات', 'paras': [
    'تُعرض دفاتر البحث ومذكرات السياسات والتقارير التي تصدر باسم الجمعية على المجلس العلمي والأخلاقي للمصادقة، أو على لجنة يعيّنها الرئيس عند الاقتضاء.',
    'وتشجع الجمعية على نشر النتائج، بما فيها غير الحاسمة، للحد من تحيز النشر.'],
   'soon': {'kind': 'text', 'lead': 'ستصدر في هذه الصفحة أولى دفاتر البحث ومذكرات السياسات التي تنشرها الجمعية.'}},
 ]},
 'en': {'label': 'Publications', 'title': 'AMCIPP publications', 'dek': '', 'sections': [
  {'id': 'cahiers', 'h2': 'Research papers and policy briefs', 'paras': [
    'Research papers, policy briefs and reports published in the association’s name are approved by the scientific and ethics council or, failing that, by a committee appointed by the president.',
    'The association encourages the publication of results, including inconclusive ones, to limit publication bias.'],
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

# ---------- the commissions, one page each (bureau meeting of 28 Nov 2026 for the coordinators) ----------
# Each page sits on the grey backdrop with the two ribbons of the journal's cover, in a white panel: the commission's
# name, its coordinator, its field, its themes, reference evaluations, its policy notes to come, how to join.
# Built one commission at a time; a commission joins the row of tabs (SUBNAVS['domaines']) when its page is done.
from colloque import INST as _INST
P['com-pauvrete'] = {
 'fr': {'label': 'Commission sectorielle', 'title': 'Pauvreté, inégalités et inclusion', 'commission': True,
        'coord': ('Mohamed Laarabi', 'Coordinateur', _INST['um5-agdal']['fr']),
        'dek': 'La commission réunit les membres de l’AMCIPP qui évaluent les politiques de lutte contre la pauvreté, de réduction des inégalités et d’inclusion sociale et financière.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-pauvrete-380.jpg', 380, 284, 'Trois glaneuses ramassent les épis laissés après la moisson ; au fond, les meules du grand domaine.', 'commission-pauvrete-760.jpg'),
   'img_credit': 'Jean-François Millet, <i>Des glaneuses</i>, 1857. Musée d’Orsay, Paris.',
   'paras': [
    'L’extrême pauvreté a fortement reculé dans le monde depuis 1990, mais ce recul s’est presque arrêté ces dernières années, et la pauvreté se concentre désormais dans les pays fragiles et à faible croissance, dans les campagnes et parmi ceux que la croissance laisse de côté. Pour y répondre, les États ont multiplié les politiques : transferts monétaires, protection sociale, microfinance, programmes de développement local et accès aux services de base.',
    'Ces politiques mobilisent des ressources publiques considérables, et leurs effets restent souvent mal connus. La commission s’attache à les mesurer par des méthodes d’évaluation d’impact rigoureuses, en s’appuyant sur l’expérience internationale comme sur le cas marocain, de l’Initiative nationale pour le développement humain, lancée en 2005, à l’aide sociale directe versée aux ménages depuis décembre 2023. Elle veut rendre ces résultats utiles à ceux qui conçoivent et financent ces politiques.']},
  {'id': 'themes', 'h2': 'Thèmes de travail', 'items': [
    ('protection-sociale', 'Protection sociale et transferts monétaires', 'Transferts conditionnels et inconditionnels, ciblage des ménages pauvres et couverture maladie ; au Maroc, le Registre social unifié et l’aide sociale directe.'),
    ('sortie-pauvrete', 'Programmes de sortie de la pauvreté', 'Programmes multidimensionnels pour les plus pauvres, développement local et communautaire ; au Maroc, l’INDH.'),
    ('services-de-base', 'Accès aux services de base', 'Eau potable, électricité, logement et assainissement.'),
    ('inclusion-financiere', 'Inclusion financière', 'Microcrédit, épargne, paiement mobile, accès des ménages modestes aux services financiers.'),
    ('mesure', 'Mesure de la pauvreté et des inégalités', 'Pauvreté monétaire et multidimensionnelle, inégalités de revenu et de consommation, enquêtes auprès des ménages.')]},
  {'id': 'references', 'h2': 'Évaluations de référence', 'paras': [
    'Quelques évaluations par assignation aléatoire, dans le monde et au Maroc, donnent la mesure de ce que la commission entend par évaluation rigoureuse.'], 'list': [
    'Subventions scolaires du programme Progresa au Mexique : Schultz (2004), <i lang="en">Journal of Development Economics</i>, <a href="https://doi.org/10.1016/j.jdeveco.2003.12.009">doi.org/10.1016/j.jdeveco.2003.12.009</a>',
    'Programme multidimensionnel pour les plus pauvres dans six pays : Banerjee et al. (2015), <i lang="en">Science</i>, <a href="https://doi.org/10.1126/science.1260799">doi.org/10.1126/science.1260799</a>',
    'Transferts monétaires inconditionnels au Kenya : Haushofer et Shapiro (2016), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjw025">doi.org/10.1093/qje/qjw025</a>',
    'Transferts monétaires pour la scolarisation au Maroc (programme Tayssir) : Benhassine et al. (2015), <i lang="en">American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.20130225">doi.org/10.1257/pol.20130225</a>',
    'Microcrédit en milieu rural au Maroc (Al Amana) : Crépon et al. (2015), <i lang="en">American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20130535">doi.org/10.1257/app.20130535</a>',
    'Raccordement des ménages au réseau d’eau à Tanger : Devoto et al. (2012), <i lang="en">American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.4.4.68">doi.org/10.1257/pol.4.4.68</a>']},
  {'id': 'notes', 'h2': 'Notes de politique', 'soon': {'kind': 'text', 'lead': 'Les notes de politique de la commission seront publiées sur cette page.',
                                                       'more': 'Le bureau a invité chaque commission sectorielle à en préparer dans son domaine.'}},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة قطاعية', 'title': 'الفقر والفوارق والإدماج', 'commission': True,
        'coord': ('Mohamed Laarabi', 'المنسق', _INST['um5-agdal']['ar']),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يقيّمون سياسات محاربة الفقر والحد من الفوارق والإدماج الاجتماعي والمالي.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-pauvrete-380.jpg', 380, 284, 'ثلاث نساء يلتقطن السنابل المتبقية بعد الحصاد، وفي الخلفية أكوام حصاد الضيعة الكبيرة.', 'commission-pauvrete-760.jpg'),
   'img_credit': 'جان فرانسوا ميليه، «جامعات السنابل»، 1857. متحف أورسيه، باريس.',
   'paras': [
    'تراجع الفقر المدقع في العالم تراجعًا كبيرًا منذ سنة 1990، غير أن هذا التراجع توقف أو كاد في السنوات الأخيرة، وصار الفقر يتركز في البلدان الهشة وضعيفة النمو، وفي الأرياف، ولدى الفئات التي يتركها النمو على الهامش. ولمواجهته ضاعفت الدول سياساتها: التحويلات النقدية، والحماية الاجتماعية، والتمويل الأصغر، وبرامج التنمية المحلية، والولوج إلى الخدمات الأساسية.',
    'وتعبّئ هذه السياسات موارد عمومية كبيرة، وكثيرًا ما تبقى آثارها غير معروفة بما يكفي. وتسعى اللجنة إلى قياسها بمناهج صارمة لتقييم الأثر، مستندة إلى التجارب الدولية وإلى الحالة المغربية، من المبادرة الوطنية للتنمية البشرية التي أُطلقت سنة 2005 إلى الدعم الاجتماعي المباشر المصروف للأسر منذ دجنبر 2023، وتريد أن تجعل هذه النتائج مفيدة لمن يصممون هذه السياسات ويموّلونها.']},
  {'id': 'themes', 'h2': 'محاور العمل', 'items': [
    ('protection-sociale', 'الحماية الاجتماعية والتحويلات النقدية', 'التحويلات المشروطة وغير المشروطة، واستهداف الأسر الفقيرة، والتغطية الصحية؛ وبالمغرب، السجل الاجتماعي الموحد والدعم الاجتماعي المباشر.'),
    ('sortie-pauvrete', 'برامج الخروج من الفقر', 'البرامج متعددة الأبعاد لفائدة الأشد فقرًا، والتنمية المحلية والمجتمعية؛ وبالمغرب، المبادرة الوطنية للتنمية البشرية.'),
    ('services-de-base', 'الولوج إلى الخدمات الأساسية', 'الماء الصالح للشرب، والكهرباء، والسكن والتطهير.'),
    ('inclusion-financiere', 'الإدماج المالي', 'القروض الصغرى، والادخار، والأداء عبر الهاتف المحمول، وولوج الأسر محدودة الدخل إلى الخدمات المالية.'),
    ('mesure', 'قياس الفقر والفوارق', 'الفقر النقدي والمتعدد الأبعاد، وفوارق الدخل والاستهلاك، والبحوث لدى الأسر.')]},
  {'id': 'references', 'h2': 'تقييمات مرجعية', 'paras': [
    'بعض التقييمات بالتوزيع العشوائي، في العالم وبالمغرب، تبيّن ما تعنيه اللجنة بالتقييم الصارم.'], 'list': [
    'منح التمدرس في برنامج بروغريسا بالمكسيك: <span dir="ltr" lang="en">Schultz (2004), <i>Journal of Development Economics</i>, <a href="https://doi.org/10.1016/j.jdeveco.2003.12.009">doi.org/10.1016/j.jdeveco.2003.12.009</a></span>',
    'برنامج متعدد الأبعاد لفائدة الأشد فقرًا في ستة بلدان: <span dir="ltr" lang="en">Banerjee et al. (2015), <i>Science</i>, <a href="https://doi.org/10.1126/science.1260799">doi.org/10.1126/science.1260799</a></span>',
    'التحويلات النقدية غير المشروطة بكينيا: <span dir="ltr" lang="en">Haushofer &amp; Shapiro (2016), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjw025">doi.org/10.1093/qje/qjw025</a></span>',
    'التحويلات النقدية من أجل التمدرس بالمغرب (برنامج تيسير): <span dir="ltr" lang="en">Benhassine et al. (2015), <i>American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.20130225">doi.org/10.1257/pol.20130225</a></span>',
    'القروض الصغرى في الوسط القروي بالمغرب (الأمانة): <span dir="ltr" lang="en">Crépon et al. (2015), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20130535">doi.org/10.1257/app.20130535</a></span>',
    'ربط الأسر بشبكة الماء بطنجة: <span dir="ltr" lang="en">Devoto et al. (2012), <i>American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.4.4.68">doi.org/10.1257/pol.4.4.68</a></span>']},
  {'id': 'notes', 'h2': 'مذكرات السياسات', 'soon': {'kind': 'text', 'lead': 'ستُنشر مذكرات السياسات الخاصة باللجنة في هذه الصفحة.',
                                                    'more': 'دعا المكتب كل لجنة قطاعية إلى إعدادها في مجالها.'}},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Sectoral committee', 'title': 'Poverty, inequality and inclusion', 'commission': True,
        'coord': ('Mohamed Laarabi', 'Coordinator', _INST['um5-agdal']['en']),
        'dek': 'The committee brings together AMCIPP members who evaluate policies that fight poverty, reduce inequality and promote social and financial inclusion.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-pauvrete-380.jpg', 380, 284, 'Three women gleaning the ears of wheat left after the harvest, with the large farm’s haystacks behind them.', 'commission-pauvrete-760.jpg'),
   'img_credit': 'Jean-François Millet, <i>The Gleaners</i>, 1857. Musée d’Orsay, Paris.',
   'paras': [
    'Extreme poverty has fallen sharply worldwide since 1990, but that decline has almost come to a halt in recent years, and poverty is now concentrated in fragile and slow-growing countries, in rural areas and among those whom growth leaves behind. Governments have answered with a widening range of policies: cash transfers, social protection, microfinance, local development programmes and access to basic services.',
    'These policies commit large public resources, and their effects are often poorly known. The committee sets out to measure them with rigorous impact evaluation methods, drawing on international experience as well as on the Moroccan case, from the National Initiative for Human Development, launched in 2005, to the direct social assistance paid to households since December 2023. It aims to make those results useful to the people who design and fund these policies.']},
  {'id': 'themes', 'h2': 'Themes', 'items': [
    ('protection-sociale', 'Social protection and cash transfers', 'Conditional and unconditional transfers, targeting of poor households and health coverage; in Morocco, the Unified Social Register and direct social assistance.'),
    ('sortie-pauvrete', 'Graduation programmes', 'Multifaceted programmes for the poorest, local and community development; in Morocco, the National Initiative for Human Development.'),
    ('services-de-base', 'Access to basic services', 'Drinking water, electricity, housing and sanitation.'),
    ('inclusion-financiere', 'Financial inclusion', 'Microcredit, savings, mobile payments, access to financial services for low-income households.'),
    ('mesure', 'Measuring poverty and inequality', 'Monetary and multidimensional poverty, income and consumption inequality, household surveys.')]},
  {'id': 'references', 'h2': 'Reference evaluations', 'paras': [
    'A few randomised evaluations, around the world and in Morocco, show what the committee means by rigorous evaluation.'], 'list': [
    'School subsidies under Mexico’s Progresa programme: Schultz (2004), <i>Journal of Development Economics</i>, <a href="https://doi.org/10.1016/j.jdeveco.2003.12.009">doi.org/10.1016/j.jdeveco.2003.12.009</a>',
    'A multifaceted programme for the very poor in six countries: Banerjee et al. (2015), <i>Science</i>, <a href="https://doi.org/10.1126/science.1260799">doi.org/10.1126/science.1260799</a>',
    'Unconditional cash transfers in Kenya: Haushofer and Shapiro (2016), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjw025">doi.org/10.1093/qje/qjw025</a>',
    'Cash transfers for schooling in Morocco (the Tayssir programme): Benhassine et al. (2015), <i>American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.20130225">doi.org/10.1257/pol.20130225</a>',
    'Microcredit in rural Morocco (Al Amana): Crépon et al. (2015), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20130535">doi.org/10.1257/app.20130535</a>',
    'Connecting households to piped water in Tangier: Devoto et al. (2012), <i>American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.4.4.68">doi.org/10.1257/pol.4.4.68</a>']},
  {'id': 'notes', 'h2': 'Policy notes', 'soon': {'kind': 'text', 'lead': 'The committee’s policy notes will be published on this page.',
                                                'more': 'The executive board has invited each sectoral committee to prepare them in its field.'}},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-secteurs'] = {
 'fr': {'label': 'Commission sectorielle', 'title': 'Secteurs productifs, investissements et politiques économiques', 'commission': True,
        'coord': ('Hicham Baddi', 'Coordinateur', _INST['um5-sale']['fr']),
        'dek': 'La commission réunit les membres de l’AMCIPP qui évaluent les politiques de soutien à l’investissement, aux entreprises et à la transformation des structures productives.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-secteurs-380.jpg', 380, 292, 'Atelier d’épinglier : des ouvriers tirent, coupent et affûtent le fil ; en dessous, les outils de chaque opération.', 'commission-secteurs-760.jpg'),
   'img_credit': 'Planche « Épinglier » (II), gravée par Defehrt d’après Goussier. <i>Encyclopédie</i> de Diderot et d’Alembert.',
   'paras': [
    'Subventions à l’investissement, zones économiques spéciales, promotion des exportations, appui aux petites et moyennes entreprises : les politiques industrielles reviennent au premier plan dans de nombreux pays. Longtemps jugées à partir de corrélations difficiles à interpréter, elles font désormais l’objet d’évaluations rigoureuses, qui en donnent une image plus nuancée que les débats d’autrefois.',
    'Au Maroc, ces politiques occupent une place centrale, du Plan d’accélération industrielle lancé en 2014 à la charte de l’investissement adoptée en 2022 (loi-cadre n° 03-22), qui a remplacé celle de 1995. La commission veut savoir ce que ces instruments ont réellement apporté en investissements, en emplois, en productivité et en exportations, et le dire clairement à ceux qui les conçoivent.']},
  {'id': 'themes', 'h2': 'Thèmes de travail', 'items': [
    ('politique-industrielle', 'Politique industrielle et investissement', 'Primes à l’investissement, zones économiques spéciales, stratégies sectorielles ; au Maroc, la charte de l’investissement et les zones d’accélération industrielle.'),
    ('entreprises', 'Entreprises et productivité', 'Pratiques de gestion, formation des entrepreneurs, accès des petites et moyennes entreprises au financement.'),
    ('commerce', 'Commerce et exportations', 'Promotion des exportations, intégration aux chaînes de valeur mondiales, accords commerciaux.'),
    ('agriculture', 'Agriculture et filières agroalimentaires', 'Productivité agricole, irrigation, organisation des filières ; au Maroc, le Plan Maroc Vert puis la stratégie Génération Green.'),
    ('concurrence', 'Concurrence, prix et régulation', 'Structure des marchés, politique de la concurrence, régulation des prix et des secteurs de réseau.')]},
  {'id': 'references', 'h2': 'Évaluations de référence', 'paras': [
    'Quelques évaluations rigoureuses, dans le monde et en Afrique du Nord, montrent ce que la commission entend par évaluation d’impact.'], 'list': [
    'Subventions régionales à l’investissement au Royaume-Uni : Criscuolo et al. (2019), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20160034">doi.org/10.1257/aer.20160034</a>',
    'Conseil en gestion offert à des usines textiles en Inde : Bloom et al. (2013), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjs044">doi.org/10.1093/qje/qjs044</a>',
    'Subventions aux lauréats d’un concours de plans d’affaires au Nigeria : McKenzie (2017), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20151404">doi.org/10.1257/aer.20151404</a>',
    'Commandes à l’exportation pour de petits producteurs de tapis en Égypte : Atkin, Khandelwal et Osman (2017), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjx002">doi.org/10.1093/qje/qjx002</a>',
    'Formation à l’entrepreneuriat pour les diplômés universitaires en Tunisie : Premand et al. (2016), <i lang="en">World Development</i>, <a href="https://doi.org/10.1016/j.worlddev.2015.08.028">doi.org/10.1016/j.worlddev.2015.08.028</a>']},
  {'id': 'notes', 'h2': 'Notes de politique', 'soon': {'kind': 'text', 'lead': 'Les notes de politique de la commission seront publiées sur cette page.',
                                                       'more': 'Le bureau a invité chaque commission sectorielle à en préparer dans son domaine.'}},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة قطاعية', 'title': 'القطاعات الإنتاجية والاستثمار والسياسات الاقتصادية', 'commission': True,
        'coord': ('Hicham Baddi', 'المنسق', _INST['um5-sale']['ar']),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يقيّمون سياسات دعم الاستثمار والمقاولات وتحوّل البنيات الإنتاجية.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-secteurs-380.jpg', 380, 292, 'ورشة لصناعة الدبابيس: عمال يسحبون السلك ويقطعونه ويشحذونه، وفي الأسفل أدوات كل مرحلة.', 'commission-secteurs-760.jpg'),
   'img_credit': 'لوحة «صانع الدبابيس» (II)، نقشها دوفير عن رسم غوسييه. موسوعة ديدرو ودالمبير.',
   'paras': [
    'منح الاستثمار، والمناطق الاقتصادية الخاصة، وإنعاش الصادرات، ودعم المقاولات الصغرى والمتوسطة: عادت السياسات الصناعية إلى الواجهة في بلدان كثيرة. وبعدما ظل الحكم عليها طويلًا قائمًا على ارتباطات يصعب تأويلها، أصبحت اليوم موضوع تقييمات صارمة ترسم لها صورة أدق من نقاشات الماضي.',
    'وتحتل هذه السياسات مكانة مركزية في المغرب، من مخطط التسريع الصناعي الذي أُطلق سنة 2014 إلى ميثاق الاستثمار الذي اعتُمد سنة 2022 (القانون الإطار رقم 03.22) وحلّ محل ميثاق 1995. وتريد اللجنة أن تعرف ما حققته هذه الأدوات فعلًا من استثمار وتشغيل وإنتاجية وصادرات، وأن تُطلع من يصممونها على ذلك بوضوح.']},
  {'id': 'themes', 'h2': 'محاور العمل', 'items': [
    ('politique-industrielle', 'السياسة الصناعية والاستثمار', 'منح الاستثمار، والمناطق الاقتصادية الخاصة، والاستراتيجيات القطاعية؛ وبالمغرب، ميثاق الاستثمار ومناطق التسريع الصناعي.'),
    ('entreprises', 'المقاولات والإنتاجية', 'ممارسات التدبير، وتكوين المقاولين، وولوج المقاولات الصغرى والمتوسطة إلى التمويل.'),
    ('commerce', 'التجارة والصادرات', 'إنعاش الصادرات، والاندماج في سلاسل القيمة العالمية، والاتفاقيات التجارية.'),
    ('agriculture', 'الفلاحة والسلاسل الغذائية', 'الإنتاجية الفلاحية، والسقي، وتنظيم السلاسل؛ وبالمغرب، مخطط المغرب الأخضر ثم استراتيجية الجيل الأخضر.'),
    ('concurrence', 'المنافسة والأسعار والتقنين', 'بنية الأسواق، وسياسة المنافسة، وتقنين الأسعار وقطاعات الشبكات.')]},
  {'id': 'references', 'h2': 'تقييمات مرجعية', 'paras': [
    'بعض التقييمات الصارمة، في العالم وفي شمال إفريقيا، تبيّن ما تعنيه اللجنة بتقييم الأثر.'], 'list': [
    'منح الاستثمار الجهوية بالمملكة المتحدة: <span dir="ltr" lang="en">Criscuolo et al. (2019), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20160034">doi.org/10.1257/aer.20160034</a></span>',
    'الاستشارة في التدبير لفائدة مصانع النسيج بالهند: <span dir="ltr" lang="en">Bloom et al. (2013), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjs044">doi.org/10.1093/qje/qjs044</a></span>',
    'منح للفائزين في مسابقة لمخططات الأعمال بنيجيريا: <span dir="ltr" lang="en">McKenzie (2017), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20151404">doi.org/10.1257/aer.20151404</a></span>',
    'طلبيات التصدير لصغار منتجي الزرابي بمصر: <span dir="ltr" lang="en">Atkin, Khandelwal &amp; Osman (2017), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjx002">doi.org/10.1093/qje/qjx002</a></span>',
    'تكوين خريجي الجامعات في المقاولة بتونس: <span dir="ltr" lang="en">Premand et al. (2016), <i>World Development</i>, <a href="https://doi.org/10.1016/j.worlddev.2015.08.028">doi.org/10.1016/j.worlddev.2015.08.028</a></span>']},
  {'id': 'notes', 'h2': 'مذكرات السياسات', 'soon': {'kind': 'text', 'lead': 'ستُنشر مذكرات السياسات الخاصة باللجنة في هذه الصفحة.',
                                                    'more': 'دعا المكتب كل لجنة قطاعية إلى إعدادها في مجالها.'}},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Sectoral committee', 'title': 'Productive sectors, investment and economic policy', 'commission': True,
        'coord': ('Hicham Baddi', 'Coordinator', _INST['um5-sale']['en']),
        'dek': 'The committee brings together AMCIPP members who evaluate policies that support investment, firms and structural transformation.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-secteurs-380.jpg', 380, 292, 'A pin-maker’s workshop: workers draw, cut and point the wire; below, the tools for each operation.', 'commission-secteurs-760.jpg'),
   'img_credit': 'Plate “Épinglier” (pin-maker), II, engraved by Defehrt after Goussier. Diderot and d’Alembert’s <i>Encyclopédie</i>.',
   'paras': [
    'Investment subsidies, special economic zones, export promotion and support for small and medium-sized firms: industrial policy is back on the agenda in many countries. Long judged on correlations that were hard to interpret, these policies are now the subject of rigorous evaluations, which give a more nuanced picture than the old debates.',
    'In Morocco these policies hold a central place, from the Industrial Acceleration Plan launched in 2014 to the investment charter adopted in 2022 (framework law 03-22), which replaced the 1995 charter. The committee wants to know what these instruments have actually delivered in investment, jobs, productivity and exports, and to tell the people who design them plainly.']},
  {'id': 'themes', 'h2': 'Themes', 'items': [
    ('politique-industrielle', 'Industrial policy and investment', 'Investment grants, special economic zones, sectoral strategies; in Morocco, the investment charter and the industrial acceleration zones.'),
    ('entreprises', 'Firms and productivity', 'Management practices, training for entrepreneurs, access to finance for small and medium-sized firms.'),
    ('commerce', 'Trade and exports', 'Export promotion, integration into global value chains, trade agreements.'),
    ('agriculture', 'Agriculture and agri-food chains', 'Agricultural productivity, irrigation, organisation of value chains; in Morocco, the Green Morocco Plan and then the Generation Green strategy.'),
    ('concurrence', 'Competition, prices and regulation', 'Market structure, competition policy, regulation of prices and network industries.')]},
  {'id': 'references', 'h2': 'Reference evaluations', 'paras': [
    'A few rigorous evaluations, around the world and in North Africa, show what the committee means by impact evaluation.'], 'list': [
    'Regional investment subsidies in the United Kingdom: Criscuolo et al. (2019), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20160034">doi.org/10.1257/aer.20160034</a>',
    'Management consulting for textile plants in India: Bloom et al. (2013), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjs044">doi.org/10.1093/qje/qjs044</a>',
    'Grants to the winners of a business plan competition in Nigeria: McKenzie (2017), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20151404">doi.org/10.1257/aer.20151404</a>',
    'Export orders for small rug producers in Egypt: Atkin, Khandelwal and Osman (2017), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjx002">doi.org/10.1093/qje/qjx002</a>',
    'Entrepreneurship training for university graduates in Tunisia: Premand et al. (2016), <i>World Development</i>, <a href="https://doi.org/10.1016/j.worlddev.2015.08.028">doi.org/10.1016/j.worlddev.2015.08.028</a>']},
  {'id': 'notes', 'h2': 'Policy notes', 'soon': {'kind': 'text', 'lead': 'The committee’s policy notes will be published on this page.',
                                                'more': 'The executive board has invited each sectoral committee to prepare them in its field.'}},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-climat'] = {
 'fr': {'label': 'Commission sectorielle', 'title': 'Climat, énergie et développement territorial', 'commission': True,
        'coord': ('Meryem Bouaoud', 'Coordinatrice', ''),
        'dek': 'La commission réunit les membres de l’AMCIPP qui évaluent les politiques du climat, de l’énergie, de l’eau et du développement des territoires.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-climat-380.jpg', 380, 380, 'Carte du monde circulaire d’al-Idrîsî, le sud en haut, entourée par l’océan.', 'commission-climat-760.jpg'),
   'img_credit': 'Carte du monde d’al-Idrîsî, <i>Nuzhat al-mushtâq</i>, copie de 1553. Bodleian Libraries, University of Oxford, MS. Pococke 375, CC BY‑NC 4.0.',
   'paras': [
    'Le changement climatique pèse déjà sur les économies : sécheresses répétées, pression sur les ressources en eau, chocs sur les récoltes et sur les prix de l’énergie. Les États y répondent par des programmes d’énergies renouvelables, d’efficacité énergétique, de gestion de l’eau et d’adaptation, souvent conduits à l’échelle des territoires, et dont les effets sur les ménages, les entreprises et les régions restent encore peu évalués.',
    'Le Maroc offre à ces questions un terrain d’étude de premier plan, du complexe solaire Noor Ouarzazate, dont la première centrale a été mise en service en 2016, au Programme national pour l’approvisionnement en eau potable et l’irrigation 2020-2027. La commission mesure ce que ces programmes ont changé sur le terrain, pour que les suivants s’appuient sur des résultats établis.']},
  {'id': 'themes', 'h2': 'Thèmes de travail', 'items': [
    ('transition-energetique', 'Transition énergétique', 'Énergies renouvelables, efficacité énergétique, prix de l’énergie ; au Maroc, le complexe solaire Noor Ouarzazate.'),
    ('eau', 'Eau et sécheresse', 'Barrages, dessalement, irrigation économe en eau, tarification de l’eau ; au Maroc, le programme 2020-2027.'),
    ('adaptation', 'Adaptation et risques climatiques', 'Chocs climatiques sur les revenus, assurance agricole, protection des ménages vulnérables.'),
    ('territoires', 'Développement territorial', 'Politiques régionales, infrastructures, attractivité des territoires ; au Maroc, la régionalisation avancée.'),
    ('environnement-sante', 'Environnement et santé', 'Pollution de l’air et de l’eau, gestion des déchets, effets sur la santé.')]},
  {'id': 'references', 'h2': 'Évaluations de référence', 'paras': [
    'Quelques évaluations rigoureuses, dans le monde et en Afrique, montrent ce que la commission entend par évaluation d’impact.'], 'list': [
    'Programme de développement régional de la vallée du Tennessee aux États-Unis : Kline et Moretti (2014), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjt034">doi.org/10.1093/qje/qjt034</a>',
    'Électrification rurale et emploi en Afrique du Sud : Dinkelman (2011), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.101.7.3078">doi.org/10.1257/aer.101.7.3078</a>',
    'Raccordement des ménages ruraux au réseau électrique au Kenya : Lee, Miguel et Wolfram (2020), <i lang="en">Journal of Political Economy</i>, <a href="https://doi.org/10.1086/705417">doi.org/10.1086/705417</a>',
    'Travaux d’efficacité énergétique dans des logements aux États-Unis : Fowlie, Greenstone et Wolfram (2018), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjy005">doi.org/10.1093/qje/qjy005</a>',
    'Paiements aux propriétaires pour réduire la déforestation en Ouganda : Jayachandran et al. (2017), <i lang="en">Science</i>, <a href="https://doi.org/10.1126/science.aan0568">doi.org/10.1126/science.aan0568</a>']},
  {'id': 'notes', 'h2': 'Notes de politique', 'soon': {'kind': 'text', 'lead': 'Les notes de politique de la commission seront publiées sur cette page.',
                                                       'more': 'Le bureau a invité chaque commission sectorielle à en préparer dans son domaine.'}},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة قطاعية', 'title': 'المناخ والطاقة والتنمية الترابية', 'commission': True,
        'coord': ('Meryem Bouaoud', 'المنسقة', ''),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يقيّمون سياسات المناخ والطاقة والماء وتنمية المجالات الترابية.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-climat-380.jpg', 380, 380, 'خريطة الإدريسي الدائرية للعالم، الجنوب في أعلاها، ويحيط بها المحيط.', 'commission-climat-760.jpg'),
   'img_credit': 'خريطة العالم للإدريسي، «نزهة المشتاق في اختراق الآفاق»، نسخة 1553. مكتبات بودليان، جامعة أكسفورد، <span dir="ltr">MS. Pococke 375, CC BY‑NC 4.0</span>.',
   'paras': [
    'يثقل تغيّر المناخ اليوم على الاقتصادات: جفاف متكرر، وضغط على الموارد المائية، وصدمات تصيب المحاصيل وأسعار الطاقة. وتواجه الدول ذلك ببرامج للطاقات المتجددة والنجاعة الطاقية وتدبير الماء والتكيف، تُنفَّذ في الغالب على مستوى المجالات الترابية، ولا تزال آثارها على الأسر والمقاولات والجهات قليلة التقييم.',
    'ويقدّم المغرب في ذلك مجالًا للدراسة من الطراز الأول، من مركّب نور ورزازات للطاقة الشمسية الذي دخلت محطته الأولى حيز الخدمة سنة 2016، إلى البرنامج الوطني للتزويد بالماء الشروب ومياه السقي 2020-2027. وتقيس اللجنة ما غيّرته هذه البرامج على أرض الواقع، حتى تستند البرامج المقبلة إلى نتائج ثابتة.']},
  {'id': 'themes', 'h2': 'محاور العمل', 'items': [
    ('transition-energetique', 'الانتقال الطاقي', 'الطاقات المتجددة، والنجاعة الطاقية، وأسعار الطاقة؛ وبالمغرب، مركّب نور ورزازات للطاقة الشمسية.'),
    ('eau', 'الماء والجفاف', 'السدود، وتحلية مياه البحر، والسقي المقتصد للماء، وتسعيرة الماء؛ وبالمغرب، برنامج 2020-2027.'),
    ('adaptation', 'التكيف والمخاطر المناخية', 'الصدمات المناخية على المداخيل، والتأمين الفلاحي، وحماية الأسر الهشة.'),
    ('territoires', 'التنمية الترابية', 'السياسات الجهوية، والبنيات التحتية، وجاذبية المجالات الترابية؛ وبالمغرب، الجهوية المتقدمة.'),
    ('environnement-sante', 'البيئة والصحة', 'تلوث الهواء والماء، وتدبير النفايات، والآثار على الصحة.')]},
  {'id': 'references', 'h2': 'تقييمات مرجعية', 'paras': [
    'بعض التقييمات الصارمة، في العالم وفي إفريقيا، تبيّن ما تعنيه اللجنة بتقييم الأثر.'], 'list': [
    'برنامج التنمية الجهوية لوادي تينيسي بالولايات المتحدة: <span dir="ltr" lang="en">Kline &amp; Moretti (2014), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjt034">doi.org/10.1093/qje/qjt034</a></span>',
    'الكهربة القروية والتشغيل بجنوب إفريقيا: <span dir="ltr" lang="en">Dinkelman (2011), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.101.7.3078">doi.org/10.1257/aer.101.7.3078</a></span>',
    'ربط الأسر القروية بشبكة الكهرباء بكينيا: <span dir="ltr" lang="en">Lee, Miguel &amp; Wolfram (2020), <i>Journal of Political Economy</i>, <a href="https://doi.org/10.1086/705417">doi.org/10.1086/705417</a></span>',
    'أشغال النجاعة الطاقية في المساكن بالولايات المتحدة: <span dir="ltr" lang="en">Fowlie, Greenstone &amp; Wolfram (2018), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjy005">doi.org/10.1093/qje/qjy005</a></span>',
    'أداءات لمالكي الأراضي للحد من إزالة الغابات بأوغندا: <span dir="ltr" lang="en">Jayachandran et al. (2017), <i>Science</i>, <a href="https://doi.org/10.1126/science.aan0568">doi.org/10.1126/science.aan0568</a></span>']},
  {'id': 'notes', 'h2': 'مذكرات السياسات', 'soon': {'kind': 'text', 'lead': 'ستُنشر مذكرات السياسات الخاصة باللجنة في هذه الصفحة.',
                                                    'more': 'دعا المكتب كل لجنة قطاعية إلى إعدادها في مجالها.'}},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Sectoral committee', 'title': 'Climate, energy and territorial development', 'commission': True,
        'coord': ('Meryem Bouaoud', 'Coordinator', ''),
        'dek': 'The committee brings together AMCIPP members who evaluate climate, energy and water policies and policies for the development of regions and localities.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-climat-380.jpg', 380, 380, 'Al-Idrisi’s circular world map, with south at the top, ringed by the ocean.', 'commission-climat-760.jpg'),
   'img_credit': 'Al-Idrisi’s world map, <i>Nuzhat al-mushtaq</i>, copy of 1553. Bodleian Libraries, University of Oxford, MS. Pococke 375, CC BY‑NC 4.0.',
   'paras': [
    'Climate change already weighs on economies: repeated droughts, pressure on water resources, shocks to harvests and to energy prices. Governments respond with programmes for renewable energy, energy efficiency, water management and adaptation, often run at the level of regions and localities, and their effects on households, firms and places are still rarely evaluated.',
    'Morocco offers a leading case, from the Noor Ouarzazate solar complex, whose first plant came into service in 2016, to the National Programme for Drinking Water Supply and Irrigation 2020-2027. The committee measures what these programmes have changed on the ground, so that the next ones can build on established results.']},
  {'id': 'themes', 'h2': 'Themes', 'items': [
    ('transition-energetique', 'Energy transition', 'Renewable energy, energy efficiency, energy prices; in Morocco, the Noor Ouarzazate solar complex.'),
    ('eau', 'Water and drought', 'Dams, desalination, water-saving irrigation, water pricing; in Morocco, the 2020-2027 programme.'),
    ('adaptation', 'Adaptation and climate risk', 'Climate shocks to incomes, crop insurance, protection of vulnerable households.'),
    ('territoires', 'Territorial development', 'Regional policy, infrastructure, the attractiveness of places; in Morocco, advanced regionalisation.'),
    ('environnement-sante', 'Environment and health', 'Air and water pollution, waste management, effects on health.')]},
  {'id': 'references', 'h2': 'Reference evaluations', 'paras': [
    'A few rigorous evaluations, around the world and in Africa, show what the committee means by impact evaluation.'], 'list': [
    'The Tennessee Valley Authority’s regional development programme in the United States: Kline and Moretti (2014), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjt034">doi.org/10.1093/qje/qjt034</a>',
    'Rural electrification and employment in South Africa: Dinkelman (2011), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.101.7.3078">doi.org/10.1257/aer.101.7.3078</a>',
    'Connecting rural households to the electricity grid in Kenya: Lee, Miguel and Wolfram (2020), <i>Journal of Political Economy</i>, <a href="https://doi.org/10.1086/705417">doi.org/10.1086/705417</a>',
    'Energy efficiency retrofits of homes in the United States: Fowlie, Greenstone and Wolfram (2018), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjy005">doi.org/10.1093/qje/qjy005</a>',
    'Payments to landowners to reduce deforestation in Uganda: Jayachandran et al. (2017), <i>Science</i>, <a href="https://doi.org/10.1126/science.aan0568">doi.org/10.1126/science.aan0568</a>']},
  {'id': 'notes', 'h2': 'Policy notes', 'soon': {'kind': 'text', 'lead': 'The committee’s policy notes will be published on this page.',
                                                'more': 'The executive board has invited each sectoral committee to prepare them in its field.'}},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-capital'] = {
 'fr': {'label': 'Commission sectorielle', 'title': 'Capital humain et marché du travail', 'commission': True,
        'coord': ('Anass Zidane', 'Coordinateur', ''),
        'dek': 'La commission réunit les membres de l’AMCIPP qui évaluent les politiques d’éducation, de formation, de santé et d’emploi.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-capital-380.jpg', 380, 267, 'Trois ouvriers, torse nu, raclent le parquet d’un appartement parisien.', 'commission-capital-760.jpg'),
   'img_credit': 'Gustave Caillebotte, <i>Raboteurs de parquet</i>, 1875. Musée d’Orsay, Paris.',
   'paras': [
    'L’éducation, la santé et les compétences déterminent ce que chacun peut produire et gagner tout au long de sa vie. Partout, les États investissent dans l’école, la formation professionnelle, l’accompagnement des demandeurs d’emploi et la santé, et c’est dans ces domaines que l’évaluation d’impact a produit certains de ses résultats les plus solides, de la scolarisation des enfants à l’insertion des jeunes.',
    'Au Maroc, le chômage des jeunes et la faible participation des femmes au marché du travail placent ces politiques au premier rang, de la loi-cadre de 2019 sur le système d’éducation, de formation et de recherche scientifique aux programmes d’emploi Awrach et Forsa lancés en 2022. La commission en mesure les effets sur les apprentissages, les compétences, la santé et l’emploi, et met ces résultats au service de ceux qui conçoivent ces politiques.']},
  {'id': 'themes', 'h2': 'Thèmes de travail', 'items': [
    ('education', 'Éducation', 'Accès à l’école, qualité des apprentissages, décrochage scolaire ; au Maroc, la loi-cadre n° 51-17 de 2019.'),
    ('formation', 'Formation professionnelle et compétences', 'Formation initiale et continue, apprentissage, adéquation des compétences aux besoins des entreprises.'),
    ('emploi', 'Emploi et insertion des jeunes', 'Accompagnement des demandeurs d’emploi, subventions à l’embauche, emplois temporaires et appui à la création d’entreprise ; au Maroc, les programmes Awrach et Forsa.'),
    ('sante', 'Santé', 'Accès aux soins, couverture maladie, santé des enfants et productivité.'),
    ('femmes', 'Travail des femmes', 'Participation des femmes au marché du travail, garde des enfants, normes sociales.')]},
  {'id': 'references', 'h2': 'Évaluations de référence', 'paras': [
    'Quelques évaluations rigoureuses, dans le monde et au Moyen-Orient, montrent ce que la commission entend par évaluation d’impact.'], 'list': [
    'Construction d’écoles et salaires en Indonésie : Duflo (2001), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.91.4.795">doi.org/10.1257/aer.91.4.795</a>',
    'Déparasitage des élèves et scolarisation au Kenya : Miguel et Kremer (2004), <i lang="en">Econometrica</i>, <a href="https://doi.org/10.1111/j.1468-0262.2004.00481.x">doi.org/10.1111/j.1468-0262.2004.00481.x</a>',
    'Formation professionnelle des jeunes défavorisés en Colombie : Attanasio, Kugler et Meghir (2011), <i lang="en">American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.3.3.188">doi.org/10.1257/app.3.3.188</a>',
    'Accompagnement renforcé des jeunes demandeurs d’emploi en France : Crépon et al. (2013), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjt001">doi.org/10.1093/qje/qjt001</a>',
    'Subventions salariales pour les jeunes diplômées en Jordanie : Groh et al. (2016), <i lang="en">Review of Economics and Statistics</i>, <a href="https://doi.org/10.1162/REST_a_00584">doi.org/10.1162/REST_a_00584</a>']},
  {'id': 'notes', 'h2': 'Notes de politique', 'soon': {'kind': 'text', 'lead': 'Les notes de politique de la commission seront publiées sur cette page.',
                                                       'more': 'Le bureau a invité chaque commission sectorielle à en préparer dans son domaine.'}},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة قطاعية', 'title': 'الرأسمال البشري وسوق الشغل', 'commission': True,
        'coord': ('Anass Zidane', 'المنسق', ''),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يقيّمون سياسات التعليم والتكوين والصحة والتشغيل.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-capital-380.jpg', 380, 267, 'ثلاثة عمال عراة الصدور يكشطون الأرضية الخشبية لشقة باريسية.', 'commission-capital-760.jpg'),
   'img_credit': 'غوستاف كايبوت، «كاشطو الأرضية الخشبية»، 1875. متحف أورسيه، باريس.',
   'paras': [
    'يحدد التعليم والصحة والمهارات ما يستطيع كل فرد أن ينتجه ويكسبه طوال حياته. وتستثمر الدول في كل مكان في المدرسة والتكوين المهني ومواكبة الباحثين عن الشغل وفي الصحة، وفي هذه المجالات بالذات حقق تقييم الأثر بعضًا من أمتن نتائجه، من تمدرس الأطفال إلى إدماج الشباب في سوق الشغل.',
    'وفي المغرب، تضع بطالة الشباب وضعف مشاركة النساء في سوق الشغل هذه السياسات في الصدارة، من القانون الإطار لسنة 2019 المتعلق بمنظومة التربية والتكوين والبحث العلمي إلى برنامجي «أوراش» و«فرصة» للتشغيل اللذين أُطلقا سنة 2022. وتقيس اللجنة آثار هذه السياسات على التعلمات والمهارات والصحة والتشغيل، وتضع هذه النتائج رهن إشارة من يصممونها.']},
  {'id': 'themes', 'h2': 'محاور العمل', 'items': [
    ('education', 'التعليم', 'الولوج إلى المدرسة، وجودة التعلمات، والهدر المدرسي؛ وبالمغرب، القانون الإطار رقم 51.17 لسنة 2019.'),
    ('formation', 'التكوين المهني والمهارات', 'التكوين الأساسي والمستمر، والتدرج المهني، وملاءمة المهارات مع حاجات المقاولات.'),
    ('emploi', 'التشغيل وإدماج الشباب', 'مواكبة الباحثين عن الشغل، ودعم التشغيل، والأوراش المؤقتة ودعم إنشاء المقاولات؛ وبالمغرب، برنامجا «أوراش» و«فرصة».'),
    ('sante', 'الصحة', 'الولوج إلى العلاج، والتغطية الصحية، وصحة الأطفال والإنتاجية.'),
    ('femmes', 'عمل النساء', 'مشاركة النساء في سوق الشغل، ورعاية الأطفال، والأعراف الاجتماعية.')]},
  {'id': 'references', 'h2': 'تقييمات مرجعية', 'paras': [
    'بعض التقييمات الصارمة، في العالم وفي الشرق الأوسط، تبيّن ما تعنيه اللجنة بتقييم الأثر.'], 'list': [
    'بناء المدارس والأجور بإندونيسيا: <span dir="ltr" lang="en">Duflo (2001), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.91.4.795">doi.org/10.1257/aer.91.4.795</a></span>',
    'تخليص التلاميذ من الديدان والتمدرس بكينيا: <span dir="ltr" lang="en">Miguel &amp; Kremer (2004), <i>Econometrica</i>, <a href="https://doi.org/10.1111/j.1468-0262.2004.00481.x">doi.org/10.1111/j.1468-0262.2004.00481.x</a></span>',
    'التكوين المهني للشباب المحرومين بكولومبيا: <span dir="ltr" lang="en">Attanasio, Kugler &amp; Meghir (2011), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.3.3.188">doi.org/10.1257/app.3.3.188</a></span>',
    'المواكبة المعززة للشباب الباحثين عن الشغل بفرنسا: <span dir="ltr" lang="en">Crépon et al. (2013), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjt001">doi.org/10.1093/qje/qjt001</a></span>',
    'دعم أجور الخريجات الشابات بالأردن: <span dir="ltr" lang="en">Groh et al. (2016), <i>Review of Economics and Statistics</i>, <a href="https://doi.org/10.1162/REST_a_00584">doi.org/10.1162/REST_a_00584</a></span>']},
  {'id': 'notes', 'h2': 'مذكرات السياسات', 'soon': {'kind': 'text', 'lead': 'ستُنشر مذكرات السياسات الخاصة باللجنة في هذه الصفحة.',
                                                    'more': 'دعا المكتب كل لجنة قطاعية إلى إعدادها في مجالها.'}},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Sectoral committee', 'title': 'Human capital and the labour market', 'commission': True,
        'coord': ('Anass Zidane', 'Coordinator', ''),
        'dek': 'The committee brings together AMCIPP members who evaluate policies for education, training, health and employment.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-capital-380.jpg', 380, 267, 'Three shirtless workers scraping the wooden floor of a Paris apartment.', 'commission-capital-760.jpg'),
   'img_credit': 'Gustave Caillebotte, <i>The Floor Scrapers</i>, 1875. Musée d’Orsay, Paris.',
   'paras': [
    'Education, health and skills shape what people can produce and earn over their lives. Governments everywhere invest in schools, vocational training, support for jobseekers and health, and these are the fields where impact evaluation has produced some of its most solid results, from children’s schooling to young people’s entry into work.',
    'In Morocco, youth unemployment and the low participation of women in the labour market put these policies at the top of the agenda, from the 2019 framework law on the education, training and scientific research system to the Awrach and Forsa employment programmes launched in 2022. The committee measures their effects on learning, skills, health and jobs, and puts those results at the service of the people who design these policies.']},
  {'id': 'themes', 'h2': 'Themes', 'items': [
    ('education', 'Education', 'Access to school, quality of learning, dropout; in Morocco, framework law 51-17 of 2019.'),
    ('formation', 'Vocational training and skills', 'Initial and continuing training, apprenticeships, matching skills to firms’ needs.'),
    ('emploi', 'Jobs and youth employment', 'Support for jobseekers, hiring subsidies, temporary jobs and help with starting a business; in Morocco, the Awrach and Forsa programmes.'),
    ('sante', 'Health', 'Access to care, health insurance, child health and productivity.'),
    ('femmes', 'Women’s work', 'Women’s labour force participation, childcare, social norms.')]},
  {'id': 'references', 'h2': 'Reference evaluations', 'paras': [
    'A few rigorous evaluations, around the world and in the Middle East, show what the committee means by impact evaluation.'], 'list': [
    'School construction and wages in Indonesia: Duflo (2001), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.91.4.795">doi.org/10.1257/aer.91.4.795</a>',
    'Deworming pupils and school attendance in Kenya: Miguel and Kremer (2004), <i>Econometrica</i>, <a href="https://doi.org/10.1111/j.1468-0262.2004.00481.x">doi.org/10.1111/j.1468-0262.2004.00481.x</a>',
    'Vocational training for disadvantaged youth in Colombia: Attanasio, Kugler and Meghir (2011), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.3.3.188">doi.org/10.1257/app.3.3.188</a>',
    'Intensive counselling for young jobseekers in France: Crépon et al. (2013), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjt001">doi.org/10.1093/qje/qjt001</a>',
    'Wage subsidies for young women graduates in Jordan: Groh et al. (2016), <i>Review of Economics and Statistics</i>, <a href="https://doi.org/10.1162/REST_a_00584">doi.org/10.1162/REST_a_00584</a>']},
  {'id': 'notes', 'h2': 'Policy notes', 'soon': {'kind': 'text', 'lead': 'The committee’s policy notes will be published on this page.',
                                                'more': 'The executive board has invited each sectoral committee to prepare them in its field.'}},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-gouvernance'] = {
 'fr': {'label': 'Commission sectorielle', 'title': 'Gouvernance et institutions', 'commission': True,
        'coord': ('Jalal Ktit', 'Coordinateur', ''),
        'dek': 'La commission réunit les membres de l’AMCIPP qui évaluent les politiques de gouvernance publique, de lutte contre la corruption et de réforme des institutions.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-gouvernance-380.jpg', 380, 267, 'Une page manuscrite en arabe, dans un cadre, de la main d’Ibn Khaldûn.', 'commission-gouvernance-760.jpg'),
   'img_credit': 'Page de la main d’Ibn Khaldûn, <i>al-Muqaddima</i>, manuscrit Atıf Efendi 1936, f.\xa07a. Bibliothèque Atıf Efendi, Istanbul.',
   'paras': [
    'La qualité des institutions pèse sur tout le reste : la façon dont l’État lève l’impôt, achète, contrôle ses agents et rend des comptes détermine ce que les politiques publiques produisent réellement. Audits, transparence budgétaire, marchés publics électroniques, décentralisation : ces réformes se sont multipliées, et l’évaluation d’impact permet désormais d’en mesurer les effets au lieu de les supposer.',
    'Au Maroc, la Constitution de 2011 consacre tout un titre à la bonne gouvernance et lie la responsabilité à la reddition des comptes, et la loi organique relative à la loi de finances de 2015 a engagé une budgétisation axée sur la performance. La commission examine ce que ces réformes ont changé dans la dépense publique, la qualité des services et la confiance des citoyens, et en rend compte à ceux qui les conduisent.']},
  {'id': 'themes', 'h2': 'Thèmes de travail', 'items': [
    ('finances-publiques', 'Finances publiques et fiscalité', 'Collecte de l’impôt, maîtrise de la dépense, budgétisation axée sur la performance ; au Maroc, la loi organique relative à la loi de finances.'),
    ('marches-publics', 'Marchés publics et lutte contre la corruption', 'Transparence des achats publics, audits et contrôles, détection des irrégularités.'),
    ('decentralisation', 'Décentralisation et collectivités territoriales', 'Transferts aux collectivités, capacités des administrations locales, participation citoyenne.'),
    ('justice', 'Justice et État de droit', 'Accès à la justice, délais de jugement, numérisation des tribunaux.'),
    ('administration', 'Administration et services publics', 'Motivation et performance des agents publics, dématérialisation des procédures, qualité des services.')]},
  {'id': 'references', 'h2': 'Évaluations de référence', 'paras': [
    'Quelques évaluations rigoureuses menées à travers le monde montrent ce que la commission entend par évaluation d’impact.'], 'list': [
    'Audits des chantiers routiers villageois en Indonésie : Olken (2007), <i lang="en">Journal of Political Economy</i>, <a href="https://doi.org/10.1086/517935">doi.org/10.1086/517935</a>',
    'Publication des audits municipaux et réélection des maires au Brésil : Ferraz et Finan (2008), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1162/qjec.2008.123.2.703">doi.org/10.1162/qjec.2008.123.2.703</a>',
    'Rémunération à la performance des collecteurs d’impôt au Pakistan : Khan, Khwaja et Olken (2016), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjv042">doi.org/10.1093/qje/qjv042</a>',
    'Marchés publics électroniques pour les travaux d’infrastructure en Inde et en Indonésie : Lewis-Faupel et al. (2016), <i lang="en">American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.20140258">doi.org/10.1257/pol.20140258</a>',
    'Réforme de la gestion financière d’un programme public d’emploi en Inde : Banerjee et al. (2020), <i lang="en">American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20180302">doi.org/10.1257/app.20180302</a>']},
  {'id': 'notes', 'h2': 'Notes de politique', 'soon': {'kind': 'text', 'lead': 'Les notes de politique de la commission seront publiées sur cette page.',
                'more': 'Le bureau a invité chaque commission sectorielle à en préparer dans son domaine.'}},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة قطاعية', 'title': 'الحكامة والمؤسسات', 'commission': True,
        'coord': ('Jalal Ktit', 'المنسق', ''),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يقيّمون سياسات الحكامة العمومية ومحاربة الفساد وإصلاح المؤسسات.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-gouvernance-380.jpg', 380, 267, 'صفحة مخطوطة بالعربية داخل إطار، بخط ابن خلدون.', 'commission-gouvernance-760.jpg'),
   'img_credit': 'صفحة بخط ابن خلدون، «المقدمة»، مخطوط عاطف أفندي 1936، الورقة 7أ. مكتبة عاطف أفندي، إسطنبول.',
   'paras': [
    'تؤثر جودة المؤسسات في كل ما عداها: فطريقة الدولة في تحصيل الضريبة والشراء ومراقبة موظفيها وتقديم الحساب هي التي تحدد ما تحققه السياسات العمومية فعلًا. وقد تكاثرت الإصلاحات، من الافتحاص والشفافية الميزانياتية إلى الصفقات العمومية الإلكترونية واللامركزية، وصار تقييم الأثر يتيح اليوم قياس آثارها بدل افتراضها.',
    'وفي المغرب، خصص دستور 2011 بابًا كاملًا للحكامة الجيدة وربط المسؤولية بالمحاسبة، واعتمد القانون التنظيمي لقانون المالية لسنة 2015 برمجة ميزانياتية قائمة على نجاعة الأداء. وتدرس اللجنة ما غيّرته هذه الإصلاحات في الإنفاق العمومي وجودة الخدمات وثقة المواطنين، وتعرض خلاصاتها على من يقودونها.']},
  {'id': 'themes', 'h2': 'محاور العمل', 'items': [
    ('finances-publiques', 'المالية العمومية والجبايات', 'تحصيل الضريبة، وضبط النفقات، والبرمجة الميزانياتية القائمة على نجاعة الأداء؛ وبالمغرب، القانون التنظيمي لقانون المالية.'),
    ('marches-publics', 'الصفقات العمومية ومحاربة الفساد', 'شفافية المشتريات العمومية، والافتحاص والمراقبة، ورصد المخالفات.'),
    ('decentralisation', 'اللامركزية والجماعات الترابية', 'التحويلات لفائدة الجماعات، وقدرات الإدارات المحلية، والمشاركة المواطنة.'),
    ('justice', 'العدالة ودولة القانون', 'الولوج إلى العدالة، وآجال البت، ورقمنة المحاكم.'),
    ('administration', 'الإدارة والخدمات العمومية', 'تحفيز الموظفين العموميين وأداؤهم، ورقمنة المساطر، وجودة الخدمات.')]},
  {'id': 'references', 'h2': 'تقييمات مرجعية', 'paras': [
    'بعض التقييمات الصارمة من مختلف أنحاء العالم تبيّن ما تعنيه اللجنة بتقييم الأثر.'], 'list': [
    'افتحاص مشاريع الطرق القروية بإندونيسيا: <span dir="ltr" lang="en">Olken (2007), <i>Journal of Political Economy</i>, <a href="https://doi.org/10.1086/517935">doi.org/10.1086/517935</a></span>',
    'نشر تقارير افتحاص البلديات وإعادة انتخاب العمداء بالبرازيل: <span dir="ltr" lang="en">Ferraz &amp; Finan (2008), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1162/qjec.2008.123.2.703">doi.org/10.1162/qjec.2008.123.2.703</a></span>',
    'الأجر المرتبط بالأداء لمحصلي الضرائب بباكستان: <span dir="ltr" lang="en">Khan, Khwaja &amp; Olken (2016), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjv042">doi.org/10.1093/qje/qjv042</a></span>',
    'الصفقات العمومية الإلكترونية لأشغال البنية التحتية بالهند وإندونيسيا: <span dir="ltr" lang="en">Lewis-Faupel et al. (2016), <i>American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.20140258">doi.org/10.1257/pol.20140258</a></span>',
    'إصلاح التدبير المالي لبرنامج عمومي للتشغيل بالهند: <span dir="ltr" lang="en">Banerjee et al. (2020), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20180302">doi.org/10.1257/app.20180302</a></span>']},
  {'id': 'notes', 'h2': 'مذكرات السياسات', 'soon': {'kind': 'text', 'lead': 'ستُنشر مذكرات السياسات الخاصة باللجنة في هذه الصفحة.',
                'more': 'دعا المكتب كل لجنة قطاعية إلى إعدادها في مجالها.'}},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Sectoral committee', 'title': 'Governance and institutions', 'commission': True,
        'coord': ('Jalal Ktit', 'Coordinator', ''),
        'dek': 'The committee brings together AMCIPP members who evaluate policies on public governance, the fight against corruption and institutional reform.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-gouvernance-380.jpg', 380, 267, 'A framed page of Arabic handwriting by Ibn Khaldun.', 'commission-gouvernance-760.jpg'),
   'img_credit': 'A page in Ibn Khaldun’s own hand, <i>al-Muqaddima</i>, MS Atıf Efendi 1936, f.\xa07a. Atıf Efendi Library, Istanbul.',
   'paras': [
    'The quality of institutions weighs on everything else: how the state raises taxes, buys, oversees its staff and accounts for its actions determines what public policies actually deliver. Audits, budget transparency, electronic procurement, decentralisation: these reforms have multiplied, and impact evaluation now makes it possible to measure their effects instead of assuming them.',
    'In Morocco, the 2011 Constitution devotes a whole title to good governance and ties responsibility to accountability, and the 2015 organic budget law introduced performance-based budgeting. The committee examines what these reforms have changed in public spending, the quality of services and citizens’ trust, and reports its findings to those who lead them.']},
  {'id': 'themes', 'h2': 'Themes', 'items': [
    ('finances-publiques', 'Public finance and taxation', 'Tax collection, control of spending, performance-based budgeting; in Morocco, the organic budget law.'),
    ('marches-publics', 'Public procurement and anti-corruption', 'Transparency in public purchasing, audits and controls, detection of irregularities.'),
    ('decentralisation', 'Decentralisation and local government', 'Transfers to local governments, capacity of local administrations, citizen participation.'),
    ('justice', 'Justice and the rule of law', 'Access to justice, time to judgment, digitisation of the courts.'),
    ('administration', 'Public administration and services', 'Motivation and performance of civil servants, digital procedures, quality of services.')]},
  {'id': 'references', 'h2': 'Reference evaluations', 'paras': [
    'A few rigorous evaluations from around the world show what the committee means by impact evaluation.'], 'list': [
    'Audits of village road projects in Indonesia: Olken (2007), <i>Journal of Political Economy</i>, <a href="https://doi.org/10.1086/517935">doi.org/10.1086/517935</a>',
    'Publicly released municipal audits and mayors’ re-election in Brazil: Ferraz and Finan (2008), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1162/qjec.2008.123.2.703">doi.org/10.1162/qjec.2008.123.2.703</a>',
    'Performance pay for tax collectors in Pakistan: Khan, Khwaja and Olken (2016), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjv042">doi.org/10.1093/qje/qjv042</a>',
    'Electronic procurement for infrastructure works in India and Indonesia: Lewis-Faupel et al. (2016), <i>American Economic Journal: Economic Policy</i>, <a href="https://doi.org/10.1257/pol.20140258">doi.org/10.1257/pol.20140258</a>',
    'A financial management reform of a public works programme in India: Banerjee et al. (2020), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20180302">doi.org/10.1257/app.20180302</a>']},
  {'id': 'notes', 'h2': 'Policy notes', 'soon': {'kind': 'text', 'lead': 'The committee’s policy notes will be published on this page.',
                'more': 'The executive board has invited each sectoral committee to prepare them in its field.'}},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-digital'] = {
 'fr': {'label': 'Commission sectorielle', 'title': 'Digitalisation et intelligence artificielle', 'commission': True,
        'coord': ('Amina Nafid', 'Coordinatrice', ''),
        'dek': 'La commission réunit les membres de l’AMCIPP qui évaluent les politiques de transformation numérique et les usages de l’intelligence artificielle dans l’action publique et l’économie.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-digital-380.png', 380, 304, 'Quatre-vingts chiffres de 0 à 9 écrits à la main, rangés en colonnes.', 'commission-digital-760.png'),
   'img_credit': 'Chiffres manuscrits de la base MNIST, Yann LeCun, Corinna Cortes et Christopher J.&nbsp;C. Burges, CC&nbsp;BY-SA&nbsp;3.0.',
   'paras': [
    'Paiement mobile, services publics en ligne, identité numérique, intelligence artificielle : la transformation numérique change la manière dont les ménages accèdent aux services, dont les entreprises produisent et dont l’État agit. Ces changements vont vite, et leurs effets sur l’emploi, l’inclusion et la qualité des services publics doivent être mesurés avec la même rigueur que ceux de toute autre politique.',
    'Au Maroc, la stratégie Maroc Digital 2030, lancée en septembre 2024, fait de l’administration numérique et de l’économie numérique ses deux axes. La commission mesure ce que ces politiques changent pour les usagers, les entreprises et les administrations, et en tire des enseignements pour leur conception.']},
  {'id': 'themes', 'h2': 'Thèmes de travail', 'items': [
    ('administration-numerique', 'Administration numérique', 'Dématérialisation des procédures, services publics en ligne, identité numérique ; au Maroc, la stratégie Maroc Digital 2030.'),
    ('inclusion-numerique', 'Inclusion financière numérique', 'Paiement mobile, monnaie électronique, accès des ménages modestes aux services financiers en ligne.'),
    ('ia-travail', 'Intelligence artificielle, emploi et productivité', 'Effets de l’automatisation et de l’intelligence artificielle sur les emplois, les compétences et la productivité.'),
    ('donnees-algorithmes', 'Données et algorithmes dans l’action publique', 'Ciblage, prévision et aide à la décision fondés sur les données ; biais et transparence des algorithmes.'),
    ('infrastructures', 'Infrastructures et fracture numérique', 'Accès à l’internet à haut débit, couverture du monde rural, usages numériques des ménages.')]},
  {'id': 'references', 'h2': 'Évaluations de référence', 'paras': [
    'Quelques évaluations rigoureuses, dans le monde et en Afrique, montrent ce que la commission entend par évaluation d’impact.'], 'list': [
    'Paiement mobile et sortie de la pauvreté au Kenya : Suri et Jack (2016), <i lang="en">Science</i>, <a href="https://doi.org/10.1126/science.aah5309">doi.org/10.1126/science.aah5309</a>',
    'Cartes biométriques pour le versement des prestations sociales en Inde : Muralidharan, Niehaus et Sukhtankar (2016), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20141346">doi.org/10.1257/aer.20141346</a>',
    'Arrivée de l’internet à haut débit et emploi en Afrique : Hjort et Poulsen (2019), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20161385">doi.org/10.1257/aer.20161385</a>',
    'Assistant d’intelligence artificielle générative pour des agents de service client : Brynjolfsson, Li et Raymond (2025), <i lang="en">Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjae044">doi.org/10.1093/qje/qjae044</a>',
    'Apprentissage automatique et données téléphoniques pour cibler l’aide au Togo : Aiken et al. (2022), <i lang="en">Nature</i>, <a href="https://doi.org/10.1038/s41586-022-04484-9">doi.org/10.1038/s41586-022-04484-9</a>']},
  {'id': 'notes', 'h2': 'Notes de politique', 'soon': {'kind': 'text', 'lead': 'Les notes de politique de la commission seront publiées sur cette page.',
                'more': 'Le bureau a invité chaque commission sectorielle à en préparer dans son domaine.'}},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة قطاعية', 'title': 'الرقمنة والذكاء الاصطناعي', 'commission': True,
        'coord': ('Amina Nafid', 'المنسقة', ''),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يقيّمون سياسات التحول الرقمي واستعمالات الذكاء الاصطناعي في العمل العمومي وفي الاقتصاد.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-digital-380.png', 380, 304, 'ثمانون رقمًا من 0 إلى 9 مكتوبة باليد، مرتبة في أعمدة.', 'commission-digital-760.png'),
   'img_credit': 'أرقام مكتوبة باليد من قاعدة MNIST، يان لوكان وكورينا كورتيس وكريستوفر بيرجس، <span dir="ltr">CC&nbsp;BY-SA&nbsp;3.0</span>.',
   'paras': [
    'الأداء عبر الهاتف المحمول، والخدمات العمومية عبر الإنترنت، والهوية الرقمية، والذكاء الاصطناعي: يغيّر التحول الرقمي طريقة ولوج الأسر إلى الخدمات، وطريقة إنتاج المقاولات، وطريقة عمل الدولة. وتسير هذه التحولات بسرعة، ويجب قياس آثارها على التشغيل والإدماج وجودة الخدمات العمومية بالصرامة نفسها التي تقاس بها آثار أي سياسة أخرى.',
    'وفي المغرب، تقوم استراتيجية «المغرب الرقمي 2030»، التي أُطلقت في شتنبر 2024، على محورين هما الإدارة الرقمية والاقتصاد الرقمي. وتقيس اللجنة ما تغيّره هذه السياسات بالنسبة للمرتفقين والمقاولات والإدارات، وتستخلص من ذلك دروسًا لتصميمها.']},
  {'id': 'themes', 'h2': 'محاور العمل', 'items': [
    ('administration-numerique', 'الإدارة الرقمية', 'رقمنة المساطر، والخدمات العمومية عبر الإنترنت، والهوية الرقمية؛ وبالمغرب، استراتيجية «المغرب الرقمي 2030».'),
    ('inclusion-numerique', 'الإدماج المالي الرقمي', 'الأداء عبر الهاتف المحمول، والنقود الإلكترونية، وولوج الأسر محدودة الدخل إلى الخدمات المالية الرقمية.'),
    ('ia-travail', 'الذكاء الاصطناعي والتشغيل والإنتاجية', 'آثار الأتمتة والذكاء الاصطناعي على مناصب الشغل والمهارات والإنتاجية.'),
    ('donnees-algorithmes', 'المعطيات والخوارزميات في العمل العمومي', 'الاستهداف والتوقع ودعم القرار بالاعتماد على المعطيات؛ وانحيازات الخوارزميات وشفافيتها.'),
    ('infrastructures', 'البنيات التحتية والفجوة الرقمية', 'الولوج إلى الإنترنت ذي الصبيب العالي، وتغطية العالم القروي، والاستعمالات الرقمية للأسر.')]},
  {'id': 'references', 'h2': 'تقييمات مرجعية', 'paras': [
    'بعض التقييمات الصارمة، في العالم وفي إفريقيا، تبيّن ما تعنيه اللجنة بتقييم الأثر.'], 'list': [
    'الأداء عبر الهاتف المحمول والخروج من الفقر بكينيا: <span dir="ltr" lang="en">Suri &amp; Jack (2016), <i>Science</i>, <a href="https://doi.org/10.1126/science.aah5309">doi.org/10.1126/science.aah5309</a></span>',
    'البطاقات البيومترية لصرف الإعانات الاجتماعية بالهند: <span dir="ltr" lang="en">Muralidharan, Niehaus &amp; Sukhtankar (2016), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20141346">doi.org/10.1257/aer.20141346</a></span>',
    'وصول الإنترنت السريع والتشغيل بإفريقيا: <span dir="ltr" lang="en">Hjort &amp; Poulsen (2019), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20161385">doi.org/10.1257/aer.20161385</a></span>',
    'مساعد ذكاء اصطناعي توليدي لوكلاء خدمة الزبناء: <span dir="ltr" lang="en">Brynjolfsson, Li &amp; Raymond (2025), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjae044">doi.org/10.1093/qje/qjae044</a></span>',
    'التعلم الآلي ومعطيات الهاتف لاستهداف المساعدات بالتوغو: <span dir="ltr" lang="en">Aiken et al. (2022), <i>Nature</i>, <a href="https://doi.org/10.1038/s41586-022-04484-9">doi.org/10.1038/s41586-022-04484-9</a></span>']},
  {'id': 'notes', 'h2': 'مذكرات السياسات', 'soon': {'kind': 'text', 'lead': 'ستُنشر مذكرات السياسات الخاصة باللجنة في هذه الصفحة.',
                'more': 'دعا المكتب كل لجنة قطاعية إلى إعدادها في مجالها.'}},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Sectoral committee', 'title': 'Digitalisation and artificial intelligence', 'commission': True,
        'coord': ('Amina Nafid', 'Coordinator', ''),
        'dek': 'The committee brings together AMCIPP members who evaluate digital transformation policies and the uses of artificial intelligence in government and the economy.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-digital-380.png', 380, 304, 'Eighty handwritten digits from 0 to 9, arranged in columns.', 'commission-digital-760.png'),
   'img_credit': 'Handwritten digits from the MNIST database, Yann LeCun, Corinna Cortes and Christopher J.&nbsp;C. Burges, CC&nbsp;BY-SA&nbsp;3.0.',
   'paras': [
    'Mobile payments, online public services, digital identity, artificial intelligence: digital transformation is changing how households reach services, how firms produce and how the state acts. These changes move fast, and their effects on jobs, inclusion and the quality of public services need to be measured with the same rigour as those of any other policy.',
    'In Morocco, the Digital Morocco 2030 strategy, launched in September 2024, is built on two axes, digital government and the digital economy. The committee measures what these policies change for users, firms and administrations, and draws lessons for how they are designed.']},
  {'id': 'themes', 'h2': 'Themes', 'items': [
    ('administration-numerique', 'Digital government', 'Paperless procedures, online public services, digital identity; in Morocco, the Digital Morocco 2030 strategy.'),
    ('inclusion-numerique', 'Digital financial inclusion', 'Mobile payments, e-money, access to online financial services for low-income households.'),
    ('ia-travail', 'Artificial intelligence, jobs and productivity', 'Effects of automation and artificial intelligence on jobs, skills and productivity.'),
    ('donnees-algorithmes', 'Data and algorithms in public action', 'Targeting, forecasting and decision support based on data; bias and the transparency of algorithms.'),
    ('infrastructures', 'Infrastructure and the digital divide', 'Access to broadband, rural coverage, households’ digital uses.')]},
  {'id': 'references', 'h2': 'Reference evaluations', 'paras': [
    'A few rigorous evaluations, around the world and in Africa, show what the committee means by impact evaluation.'], 'list': [
    'Mobile money and moving out of poverty in Kenya: Suri and Jack (2016), <i>Science</i>, <a href="https://doi.org/10.1126/science.aah5309">doi.org/10.1126/science.aah5309</a>',
    'Biometric smartcards for paying social benefits in India: Muralidharan, Niehaus and Sukhtankar (2016), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20141346">doi.org/10.1257/aer.20141346</a>',
    'The arrival of fast internet and employment in Africa: Hjort and Poulsen (2019), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20161385">doi.org/10.1257/aer.20161385</a>',
    'A generative AI assistant for customer support agents: Brynjolfsson, Li and Raymond (2025), <i>Quarterly Journal of Economics</i>, <a href="https://doi.org/10.1093/qje/qjae044">doi.org/10.1093/qje/qjae044</a>',
    'Machine learning and phone data to target aid in Togo: Aiken et al. (2022), <i>Nature</i>, <a href="https://doi.org/10.1038/s41586-022-04484-9">doi.org/10.1038/s41586-022-04484-9</a>']},
  {'id': 'notes', 'h2': 'Policy notes', 'soon': {'kind': 'text', 'lead': 'The committee’s policy notes will be published on this page.',
                'more': 'The executive board has invited each sectoral committee to prepare them in its field.'}},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-donnees'] = {
 'fr': {'label': 'Commission transversale', 'title': 'Données et données ouvertes', 'commission': True,
        'coord': ('Rachid Maataoui', 'Coordinateur', _INST['um5-agdal']['fr']),
        'dek': 'La commission réunit les membres de l’AMCIPP qui travaillent sur les données de l’évaluation : leur collecte, leur qualité, leur documentation, leur partage et leur usage éthique.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-donnees-380.jpg', 380, 208, 'Deux diagrammes circulaires en pétales colorés montrant, mois par mois, les causes de décès des soldats britanniques pendant la guerre de Crimée.', 'commission-donnees-760.jpg'),
   'img_credit': 'Florence Nightingale, <i lang="en">Diagram of the causes of mortality in the army in the East</i>, 1858.',
   'paras': [
    'Les évaluations d’impact reposent sur des données dont les sources sont de plus en plus variées, des enquêtes auprès des ménages et des registres administratifs jusqu’aux images satellitaires et aux données de téléphonie mobile, et chacune de ces sources pose des exigences de qualité, de confidentialité et de transparence. En économie, les revues exigent de plus en plus que les auteurs publient les données et les programmes qui permettent de reproduire leurs résultats.',
    'Au Maroc, la loi n° 31-13 relative au droit d’accès à l’information, entrée en vigueur en 2019, ouvre l’accès aux informations détenues par les administrations, et la loi n° 09-08 encadre depuis 2009 la protection des données personnelles. La commission appuie les travaux de l’association sur la collecte, le traitement, la documentation et le partage des données, et veille au respect des règles d’éthique.']},
  {'id': 'missions', 'h2': 'Missions', 'items': [
    ('collecte', 'Collecte des données', 'Conception des questionnaires et des protocoles d’enquête, échantillonnage, travail de terrain.'),
    ('qualite', 'Traitement et qualité', 'Nettoyage des bases, contrôles de qualité, construction des indicateurs.'),
    ('reproduction', 'Documentation et reproduction', 'Dictionnaires des variables, programmes commentés, dossiers de réplication des études de l’association.'),
    ('ethique', 'Éthique et protection des données', 'Consentement éclairé, anonymisation, respect de la loi n° 09-08 sur la protection des données personnelles.'),
    ('ouverture', 'Données ouvertes', 'Recensement des bases de données utiles à l’évaluation, partage des données produites par les membres.')]},
  {'id': 'references', 'h2': 'Textes de référence', 'paras': [
    'Quelques textes de référence sur la qualité, la transparence et le partage des données de recherche.'], 'list': [
    'Principes FAIR pour la gestion des données scientifiques : Wilkinson et al. (2016), <i lang="en">Scientific Data</i>, <a href="https://doi.org/10.1038/sdata.2016.18">doi.org/10.1038/sdata.2016.18</a>',
    'Transparence de la recherche en sciences sociales : Miguel et al. (2014), <i lang="en">Science</i>, <a href="https://doi.org/10.1126/science.1245317">doi.org/10.1126/science.1245317</a>',
    'Transparence, reproductibilité et crédibilité de la recherche en économie : Christensen et Miguel (2018), <i lang="en">Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.20171350">doi.org/10.1257/jel.20171350</a>',
    'Reproductibilité et réplicabilité en économie : Vilhuber (2020), <i lang="en">Harvard Data Science Review</i>, <a href="https://doi.org/10.1162/99608f92.4f6b9e67">doi.org/10.1162/99608f92.4f6b9e67</a>']},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة أفقية', 'title': 'المعطيات والمعطيات المفتوحة', 'commission': True,
        'coord': ('Rachid Maataoui', 'المنسق', _INST['um5-agdal']['ar']),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يشتغلون على معطيات التقييم: جمعها وجودتها وتوثيقها وتقاسمها واستعمالها الأخلاقي.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-donnees-380.jpg', 380, 208, 'مخططان دائريان بقطاعات ملونة يبيّنان، شهرًا بشهر، أسباب وفيات الجنود البريطانيين خلال حرب القرم.', 'commission-donnees-760.jpg'),
   'img_credit': 'فلورنس نايتنغيل، «مخطط أسباب الوفيات في الجيش بالشرق»، 1858.',
   'paras': [
    'تعتمد تقييمات الأثر على معطيات تتنوع مصادرها أكثر فأكثر، من البحوث لدى الأسر والسجلات الإدارية إلى صور الأقمار الاصطناعية ومعطيات الهاتف المحمول، ويطرح كل مصدر منها متطلبات في الجودة والسرية والشفافية. وفي علم الاقتصاد، صارت المجلات تشترط أكثر فأكثر أن ينشر الباحثون المعطيات والبرامج التي تسمح بإعادة إنتاج نتائجهم.',
    'وفي المغرب، يفتح القانون رقم 31.13 المتعلق بالحق في الحصول على المعلومات، الذي دخل حيز التنفيذ سنة 2019، الولوج إلى المعلومات التي تحوزها الإدارات، ويؤطر القانون رقم 09.08 منذ سنة 2009 حماية المعطيات الشخصية. وتدعم اللجنة أعمال الجمعية في جمع المعطيات ومعالجتها وتوثيقها وتقاسمها، وتسهر على احترام قواعد الأخلاقيات.']},
  {'id': 'missions', 'h2': 'المهام', 'items': [
    ('collecte', 'جمع المعطيات', 'إعداد الاستمارات وبروتوكولات البحث، والمعاينة، والعمل الميداني.'),
    ('qualite', 'المعالجة والجودة', 'تنقية القواعد، ومراقبة الجودة، وبناء المؤشرات.'),
    ('reproduction', 'التوثيق وإعادة الإنتاج', 'قواميس المتغيرات، والبرامج المشروحة، وملفات إعادة إنتاج دراسات الجمعية.'),
    ('ethique', 'الأخلاقيات وحماية المعطيات', 'الموافقة المستنيرة، وإخفاء الهوية، واحترام القانون رقم 09.08 المتعلق بحماية المعطيات الشخصية.'),
    ('ouverture', 'المعطيات المفتوحة', 'جرد قواعد المعطيات المفيدة للتقييم، وتقاسم المعطيات التي ينتجها الأعضاء.')]},
  {'id': 'references', 'h2': 'نصوص مرجعية', 'paras': [
    'بعض النصوص المرجعية حول جودة معطيات البحث وشفافيتها وتقاسمها.'], 'list': [
    'مبادئ FAIR لتدبير المعطيات العلمية: <span dir="ltr" lang="en">Wilkinson et al. (2016), <i>Scientific Data</i>, <a href="https://doi.org/10.1038/sdata.2016.18">doi.org/10.1038/sdata.2016.18</a></span>',
    'شفافية البحث في العلوم الاجتماعية: <span dir="ltr" lang="en">Miguel et al. (2014), <i>Science</i>, <a href="https://doi.org/10.1126/science.1245317">doi.org/10.1126/science.1245317</a></span>',
    'الشفافية وقابلية إعادة الإنتاج ومصداقية البحث الاقتصادي: <span dir="ltr" lang="en">Christensen &amp; Miguel (2018), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.20171350">doi.org/10.1257/jel.20171350</a></span>',
    'قابلية إعادة الإنتاج والتكرار في علم الاقتصاد: <span dir="ltr" lang="en">Vilhuber (2020), <i>Harvard Data Science Review</i>, <a href="https://doi.org/10.1162/99608f92.4f6b9e67">doi.org/10.1162/99608f92.4f6b9e67</a></span>']},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Cross-cutting committee', 'title': 'Data and open data', 'commission': True,
        'coord': ('Rachid Maataoui', 'Coordinator', _INST['um5-agdal']['en']),
        'dek': 'The committee brings together AMCIPP members who work on evaluation data: how it is collected, checked, documented, shared and used ethically.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-donnees-380.jpg', 380, 208, 'Two polar area diagrams in coloured wedges showing, month by month, the causes of death of British soldiers in the Crimean War.', 'commission-donnees-760.jpg'),
   'img_credit': 'Florence Nightingale, <i>Diagram of the causes of mortality in the army in the East</i>, 1858.',
   'paras': [
    'Impact evaluations rely on data from increasingly varied sources, from household surveys and administrative registers to satellite images and mobile phone records, and each of these sources raises its own demands of quality, confidentiality and transparency. In economics, journals increasingly require authors to publish the data and code that reproduce their results.',
    'In Morocco, law 31-13 on the right of access to information, in force since 2019, opens access to information held by public bodies, and law 09-08 has governed the protection of personal data since 2009. The committee supports the association’s work on collecting, processing, documenting and sharing data, and sees that ethical rules are respected.']},
  {'id': 'missions', 'h2': 'Tasks', 'items': [
    ('collecte', 'Data collection', 'Questionnaire and survey protocol design, sampling, fieldwork.'),
    ('qualite', 'Processing and quality', 'Data cleaning, quality checks, construction of indicators.'),
    ('reproduction', 'Documentation and replication', 'Codebooks, commented code, replication packages for the association’s studies.'),
    ('ethique', 'Ethics and data protection', 'Informed consent, anonymisation, compliance with law 09-08 on personal data protection.'),
    ('ouverture', 'Open data', 'Inventory of datasets useful for evaluation, sharing of data produced by members.')]},
  {'id': 'references', 'h2': 'Reference texts', 'paras': [
    'A few reference texts on the quality, transparency and sharing of research data.'], 'list': [
    'The FAIR principles for scientific data management: Wilkinson et al. (2016), <i>Scientific Data</i>, <a href="https://doi.org/10.1038/sdata.2016.18">doi.org/10.1038/sdata.2016.18</a>',
    'Transparency in social science research: Miguel et al. (2014), <i>Science</i>, <a href="https://doi.org/10.1126/science.1245317">doi.org/10.1126/science.1245317</a>',
    'Transparency, reproducibility and the credibility of economics research: Christensen and Miguel (2018), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.20171350">doi.org/10.1257/jel.20171350</a>',
    'Reproducibility and replicability in economics: Vilhuber (2020), <i>Harvard Data Science Review</i>, <a href="https://doi.org/10.1162/99608f92.4f6b9e67">doi.org/10.1162/99608f92.4f6b9e67</a>']},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-formation'] = {
 'fr': {'label': 'Commission transversale', 'title': 'Formation et développement des capacités', 'commission': True,
        'coord': ('Mohammed Bijou', 'Coordinateur', _INST['um5-agdal']['fr']),
        'dek': 'La commission réunit les membres de l’AMCIPP qui conçoivent et animent les formations de l’association, des écoles d’été aux séminaires destinés aux cadres des administrations.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-formation-380.jpg', 380, 384, 'Miniature du XIIIe siècle montrant des lettrés en turban assis devant les rayonnages d’une bibliothèque.', 'commission-formation-760.jpg'),
   'img_credit': 'Yahya ibn Mahmud al-Wasiti, <i>Une bibliothèque à Bassora</i>, <i>Maqamat</i> d’al-Hariri, 1237. Bibliothèque nationale de France, Arabe 5847.',
   'paras': [
    'L’évaluation d’impact demande des compétences précises, qui vont de la construction d’un contrefactuel crédible et de la conception d’une enquête ou d’une expérimentation au choix de la méthode économétrique, puis à la lecture et à la présentation des résultats. Ces compétences s’acquièrent rarement au cours d’un seul cursus ; c’est pourquoi les universités, les centres de recherche et les organisations internationales les enseignent aussi dans des écoles d’été, des ateliers et des formations courtes, destinés aux chercheurs comme aux cadres qui commandent ou conduisent des évaluations.',
    'Au Maroc, la Constitution de 2011 confie au Parlement l’évaluation des politiques publiques, et le Nouveau Modèle de Développement, publié en 2021, a demandé que cette évaluation devienne systématique. Cette exigence suppose des évaluateurs formés, dans les universités comme dans les administrations. La commission organise l’offre de formation de l’association et veille à ce qu’elle réponde aux besoins des doctorants, des enseignants-chercheurs et des praticiens de l’évaluation.']},
  {'id': 'missions', 'h2': 'Missions', 'items': [
    ('ecoles', 'Écoles d’été', 'Sessions intensives sur les méthodes de l’évaluation d’impact, ouvertes aux doctorants et aux jeunes chercheurs.'),
    ('ateliers', 'Ateliers méthodologiques', 'Séances pratiques consacrées à une méthode ou à un logiciel, conduites sur des données réelles.'),
    ('seminaires', 'Séminaires de formation', 'Formations courtes pour les cadres des administrations, des collectivités territoriales et des organisations qui commandent ou conduisent des évaluations.'),
    ('competences', 'Développement et certification des compétences', 'Parcours de formation progressifs et reconnaissance des compétences acquises.'),
    ('ressources', 'Ressources pédagogiques', 'Supports de cours, études de cas et jeux de données pour l’enseignement, réunis sur la [[ressources|page des ressources pédagogiques]].')]},
  {'id': 'references', 'h2': 'Textes de référence', 'paras': [
    'Quelques textes de référence pour l’enseignement des principales méthodes de l’évaluation d’impact.'], 'list': [
    'Les méthodes de l’évaluation des programmes : Imbens et Wooldridge (2009), <i lang="en">Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.47.1.5">doi.org/10.1257/jel.47.1.5</a>',
    'L’expérimentation aléatoire en économie du développement : Duflo, Glennerster et Kremer (2007), <i lang="en">Handbook of Development Economics</i>, <a href="https://doi.org/10.1016/S1573-4471(07)04061-2">doi.org/10.1016/S1573-4471(07)04061-2</a>',
    'La régression sur discontinuité : Lee et Lemieux (2010), <i lang="en">Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.48.2.281">doi.org/10.1257/jel.48.2.281</a>',
    'Les doubles différences : Roth et al. (2023), <i lang="en">Journal of Econometrics</i>, <a href="https://doi.org/10.1016/j.jeconom.2023.03.008">doi.org/10.1016/j.jeconom.2023.03.008</a>',
    'La méthode du contrôle synthétique : Abadie (2021), <i lang="en">Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.20191450">doi.org/10.1257/jel.20191450</a>']},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة أفقية', 'title': 'التكوين وتنمية القدرات', 'commission': True,
        'coord': ('Mohammed Bijou', 'المنسق', _INST['um5-agdal']['ar']),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يصممون تكوينات الجمعية ويؤطرونها، من المدارس الصيفية إلى الحلقات التكوينية الموجهة لأطر الإدارات.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-formation-380.jpg', 380, 384, 'منمنمة من القرن الثالث عشر تُظهر علماء بعمائم جالسين أمام رفوف مكتبة.', 'commission-formation-760.jpg'),
   'img_credit': 'يحيى بن محمود الواسطي، «مكتبة في البصرة»، من مقامات الحريري، 1237. المكتبة الوطنية الفرنسية، المخطوط العربي 5847.',
   'paras': [
    'يتطلب تقييم الأثر كفاءات دقيقة، تمتد من بناء وضع مضاد موثوق وتصميم بحث ميداني أو تجربة إلى اختيار المنهج القياسي، ثم قراءة النتائج وعرضها. ونادرًا ما تُكتسب هذه الكفاءات في مسار دراسي واحد، ولذلك تنقلها الجامعات ومراكز البحث والمنظمات الدولية اليوم عبر المدارس الصيفية والورشات والتكوينات القصيرة، الموجهة إلى الباحثين وإلى الأطر الذين يطلبون التقييمات أو ينجزونها.',
    'وفي المغرب، يسند دستور 2011 إلى البرلمان تقييم السياسات العمومية، وقد دعا النموذج التنموي الجديد، الصادر سنة 2021، إلى جعل هذا التقييم منهجيًا. ويقتضي ذلك مقيّمين مكوَّنين في الجامعات كما في الإدارات. وتنظم اللجنة العرض التكويني للجمعية، وتسهر على أن يستجيب لحاجات طلبة الدكتوراه والأساتذة الباحثين وممارسي التقييم.']},
  {'id': 'missions', 'h2': 'المهام', 'items': [
    ('ecoles', 'المدارس الصيفية', 'دورات مكثفة في مناهج تقييم الأثر، مفتوحة لطلبة الدكتوراه والباحثين الشباب.'),
    ('ateliers', 'الورشات المنهجية', 'حصص تطبيقية مخصصة لمنهج أو لبرنامج معلوماتي، تُنجز على معطيات حقيقية.'),
    ('seminaires', 'الحلقات التكوينية', 'تكوينات قصيرة لأطر الإدارات والجماعات الترابية والهيئات التي تطلب التقييمات أو تنجزها.'),
    ('competences', 'تطوير الكفاءات والإشهاد عليها', 'مسارات تكوينية متدرجة، والاعتراف بالكفاءات المكتسبة.'),
    ('ressources', 'الموارد البيداغوجية', 'دعامات الدروس ودراسات الحالة وقواعد المعطيات الموجهة للتدريس، مجمّعة في [[ressources|صفحة الموارد البيداغوجية]].')]},
  {'id': 'references', 'h2': 'نصوص مرجعية', 'paras': [
    'بعض النصوص المرجعية لتدريس المناهج الرئيسية لتقييم الأثر.'], 'list': [
    'مناهج تقييم البرامج: <span dir="ltr" lang="en">Imbens &amp; Wooldridge (2009), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.47.1.5">doi.org/10.1257/jel.47.1.5</a></span>',
    'التجارب العشوائية في اقتصاد التنمية: <span dir="ltr" lang="en">Duflo, Glennerster &amp; Kremer (2007), <i>Handbook of Development Economics</i>, <a href="https://doi.org/10.1016/S1573-4471(07)04061-2">doi.org/10.1016/S1573-4471(07)04061-2</a></span>',
    'تصميم انقطاع الانحدار: <span dir="ltr" lang="en">Lee &amp; Lemieux (2010), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.48.2.281">doi.org/10.1257/jel.48.2.281</a></span>',
    'طريقة الفروق المزدوجة: <span dir="ltr" lang="en">Roth et al. (2023), <i>Journal of Econometrics</i>, <a href="https://doi.org/10.1016/j.jeconom.2023.03.008">doi.org/10.1016/j.jeconom.2023.03.008</a></span>',
    'طريقة المراقبة التركيبية: <span dir="ltr" lang="en">Abadie (2021), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.20191450">doi.org/10.1257/jel.20191450</a></span>']},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Cross-cutting committee', 'title': 'Training and capacity development', 'commission': True,
        'coord': ('Mohammed Bijou', 'Coordinator', _INST['um5-agdal']['en']),
        'dek': 'The committee brings together AMCIPP members who design and run the association’s training, from summer schools to seminars for public officials.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-formation-380.jpg', 380, 384, 'Thirteenth-century miniature showing turbaned scholars seated before the shelves of a library.', 'commission-formation-760.jpg'),
   'img_credit': 'Yahya ibn Mahmud al-Wasiti, <i>A library in Basra</i>, from al-Hariri’s <i>Maqamat</i>, 1237. Bibliothèque nationale de France, Arabe 5847.',
   'paras': [
    'Impact evaluation calls for specific skills, from building a credible counterfactual and designing a survey or an experiment to choosing the econometric method, then reading and presenting the results. These skills are rarely acquired within a single degree, which is why universities, research centres and international organisations also teach them in summer schools, workshops and short courses, aimed at researchers as well as at the officials who commission or carry out evaluations.',
    'In Morocco, the 2011 Constitution entrusts Parliament with evaluating public policies, and the New Development Model, published in 2021, called for such evaluation to become systematic. This requires trained evaluators, in universities as well as in public administrations. The committee organises the association’s training and sees that it meets the needs of doctoral students, faculty and evaluation practitioners.']},
  {'id': 'missions', 'h2': 'Tasks', 'items': [
    ('ecoles', 'Summer schools', 'Intensive sessions on impact evaluation methods, open to doctoral students and early-career researchers.'),
    ('ateliers', 'Methods workshops', 'Hands-on sessions on one method or one software package, run on real data.'),
    ('seminaires', 'Training seminars', 'Short courses for officials of public administrations, local authorities and organisations that commission or carry out evaluations.'),
    ('competences', 'Skills development and certification', 'Progressive training tracks and recognition of the skills acquired.'),
    ('ressources', 'Teaching resources', 'Course materials, case studies and datasets for teaching, gathered on the [[ressources|teaching resources page]].')]},
  {'id': 'references', 'h2': 'Reference texts', 'paras': [
    'A few reference texts for teaching the main methods of impact evaluation.'], 'list': [
    'Methods of programme evaluation: Imbens and Wooldridge (2009), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.47.1.5">doi.org/10.1257/jel.47.1.5</a>',
    'Randomised experiments in development economics: Duflo, Glennerster and Kremer (2007), <i>Handbook of Development Economics</i>, <a href="https://doi.org/10.1016/S1573-4471(07)04061-2">doi.org/10.1016/S1573-4471(07)04061-2</a>',
    'Regression discontinuity designs: Lee and Lemieux (2010), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.48.2.281">doi.org/10.1257/jel.48.2.281</a>',
    'Difference-in-differences: Roth et al. (2023), <i>Journal of Econometrics</i>, <a href="https://doi.org/10.1016/j.jeconom.2023.03.008">doi.org/10.1016/j.jeconom.2023.03.008</a>',
    'The synthetic control method: Abadie (2021), <i>Journal of Economic Literature</i>, <a href="https://doi.org/10.1257/jel.20191450">doi.org/10.1257/jel.20191450</a>']},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-projets'] = {
 'fr': {'label': 'Commission transversale', 'title': 'Projets et partenariats', 'commission': True,
        'coord': ('Redouan Abdenour', 'Coordinateur', _INST['um5-agdal']['fr']),
        'dek': 'La commission réunit les membres de l’AMCIPP qui préparent les réponses de l’association aux demandes d’évaluation et entretiennent ses relations avec les commanditaires et les partenaires.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-projets-380.png', 380, 285, 'Réseau de quinze familles florentines reliées par des mariages, au centre duquel se trouvent les Médicis.', 'commission-projets-760.png'),
   'img_credit': 'Alliances matrimoniales entre familles de Florence au début du XV<sup>e</sup>&nbsp;siècle, d’après les données de John Padgett (Breiger et Pattison, 1986).',
   'paras': [
    'Une grande partie des évaluations d’impact est commandée par des administrations, des collectivités territoriales, des agences de coopération ou des bailleurs de fonds, qui les confient à des équipes retenues sur appel d’offres ou par convention. Répondre à ces demandes suppose de suivre les appels, de réunir une équipe compétente et de proposer une méthode adaptée à la question posée, puis de s’entendre avec le commanditaire sur l’accès aux données, le calendrier et la publication des résultats.',
    'Au sein de l’AMCIPP, tout membre peut proposer un projet, de sa propre initiative ou à la suite d’un appel d’offres, et le président décide de l’engagement de l’association dans un délai de quinze jours. La commission assure la veille sur les appels, aide les membres à monter leurs réponses et entretient les relations de l’association avec les commanditaires, les bailleurs et les institutions partenaires.']},
  {'id': 'missions', 'h2': 'Missions', 'items': [
    ('veille', 'Veille sur les appels d’offres', 'Suivi des appels d’offres et des appels à propositions des administrations, des organisations internationales et des bailleurs de fonds, et diffusion aux membres concernés.'),
    ('montage', 'Montage des réponses', 'Constitution des équipes, rédaction des notes méthodologiques et des offres, respect des procédures propres à chaque commanditaire.'),
    ('commanditaires', 'Relations avec les commanditaires', 'Accueil des demandes d’évaluation et cadrage des questions, des méthodes et des calendriers. La [[commanditaires|page des commanditaires]] décrit le déroulement d’une évaluation.'),
    ('partenariats', 'Partenariats et conventions', 'Préparation des conventions avec les universités, les laboratoires, les organismes publics et les organisations nationales et internationales, et suivi des membres institutionnels.'),
    ('qualite', 'Qualité des projets', 'Application à chaque projet des [[engagements|engagements de l’association]], du plan d’analyse rédigé à l’avance à la relecture des livrables, avec au moins un membre junior dans l’équipe lorsque le projet le permet.')]},
  {'id': 'references', 'h2': 'Textes de référence', 'paras': [
    'Quelques textes de référence sur la commande et la conduite des évaluations, et sur l’usage de leurs résultats par les décideurs.'], 'list': [
    'Les normes de qualité de l’évaluation du développement : OCDE (2010), <i lang="en">DAC Quality Standards for Development Evaluation</i>, <a href="https://doi.org/10.1787/9789264083905-en">doi.org/10.1787/9789264083905-en</a>',
    'Les critères d’évaluation du Comité d’aide au développement de l’OCDE : OCDE (2021), <i lang="en">Applying Evaluation Criteria Thoughtfully</i>, <a href="https://doi.org/10.1787/543e84ed-en">doi.org/10.1787/543e84ed-en</a>',
    'Conduire une évaluation aléatoire sur le terrain : Glennerster et Takavarasha (2013), <i lang="en">Running Randomized Evaluations</i>, <a href="https://doi.org/10.1515/9781400848447">doi.org/10.1515/9781400848447</a>',
    'L’effet de la recherche sur les politiques des communes brésiliennes : Hjort et al. (2021), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20190830">doi.org/10.1257/aer.20190830</a>',
    'Les obstacles à l’adoption des résultats de la recherche par les administrations : DellaVigna, Kim et Linos (2024), <i lang="en">Journal of Political Economy</i>, <a href="https://doi.org/10.1086/729447">doi.org/10.1086/729447</a>']},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة أفقية', 'title': 'المشاريع والشراكات', 'commission': True,
        'coord': ('Redouan Abdenour', 'المنسق', _INST['um5-agdal']['ar']),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين يعدّون أجوبة الجمعية عن طلبات التقييم، ويرعون علاقاتها مع الجهات صاحبة الطلب ومع الشركاء.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-projets-380.png', 380, 285, 'شبكة من خمس عشرة عائلة فلورنسية تربط بينها المصاهرات، تتوسطها عائلة ميديشي.', 'commission-projets-760.png'),
   'img_credit': 'التحالفات الزوجية بين عائلات فلورنسا في مطلع القرن الخامس عشر، حسب معطيات جون باجيت <span dir="ltr">(Breiger &amp; Pattison, 1986)</span>.',
   'paras': [
    'تطلب الإدارات والجماعات الترابية ووكالات التعاون والجهات المانحة جزءًا كبيرًا من تقييمات الأثر، وتسندها إلى فرق تختارها عبر طلبات العروض أو بموجب اتفاقيات. ويقتضي الجواب عن هذه الطلبات تتبع الإعلانات، وتكوين فريق كفء، واقتراح منهج يلائم السؤال المطروح، ثم الاتفاق مع الجهة صاحبة الطلب على الولوج إلى المعطيات والجدول الزمني ونشر النتائج.',
    'وداخل الجمعية، يمكن لكل عضو أن يقترح مشروعًا بمبادرة منه أو بناءً على طلب عروض، ويقرر الرئيس التزام الجمعية بالمشروع داخل أجل خمسة عشر يومًا. وتتولى اللجنة رصد طلبات العروض، وتساعد الأعضاء على إعداد أجوبتهم، وترعى علاقات الجمعية مع الجهات صاحبة الطلب والجهات المانحة والمؤسسات الشريكة.']},
  {'id': 'missions', 'h2': 'المهام', 'items': [
    ('veille', 'رصد طلبات العروض', 'تتبع طلبات العروض وطلبات المقترحات التي تعلنها الإدارات والمنظمات الدولية والجهات المانحة، وإبلاغها إلى الأعضاء المعنيين.'),
    ('montage', 'إعداد الأجوبة', 'تكوين الفرق، وتحرير المذكرات المنهجية والعروض، واحترام المساطر الخاصة بكل جهة صاحبة طلب.'),
    ('commanditaires', 'العلاقات مع الجهات صاحبة الطلب', 'استقبال طلبات التقييم وتأطير الأسئلة والمناهج والآجال. وتصف [[commanditaires|صفحة الجهات صاحبة الطلب]] مراحل إنجاز التقييم.'),
    ('partenariats', 'الشراكات والاتفاقيات', 'إعداد الاتفاقيات مع الجامعات والمختبرات والهيئات العمومية والمنظمات الوطنية والدولية، وتتبع الأعضاء المؤسساتيين.'),
    ('qualite', 'جودة المشاريع', 'تطبيق [[engagements|التزامات الجمعية]] على كل مشروع، من خطة التحليل المحررة مسبقًا إلى مراجعة المخرجات، مع إشراك عضو شاب على الأقل في الفريق حين يسمح المشروع بذلك.')]},
  {'id': 'references', 'h2': 'نصوص مرجعية', 'paras': [
    'بعض النصوص المرجعية حول طلب التقييمات وإنجازها، واستعمال نتائجها من طرف أصحاب القرار.'], 'list': [
    'معايير جودة تقييم التنمية: <span dir="ltr" lang="en">OECD (2010), <i>DAC Quality Standards for Development Evaluation</i>, <a href="https://doi.org/10.1787/9789264083905-en">doi.org/10.1787/9789264083905-en</a></span>',
    'معايير التقييم لدى لجنة المساعدة الإنمائية التابعة لمنظمة التعاون الاقتصادي والتنمية: <span dir="ltr" lang="en">OECD (2021), <i>Applying Evaluation Criteria Thoughtfully</i>, <a href="https://doi.org/10.1787/543e84ed-en">doi.org/10.1787/543e84ed-en</a></span>',
    'إنجاز تقييم عشوائي في الميدان: <span dir="ltr" lang="en">Glennerster &amp; Takavarasha (2013), <i>Running Randomized Evaluations</i>, <a href="https://doi.org/10.1515/9781400848447">doi.org/10.1515/9781400848447</a></span>',
    'أثر البحث في سياسات البلديات البرازيلية: <span dir="ltr" lang="en">Hjort et al. (2021), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20190830">doi.org/10.1257/aer.20190830</a></span>',
    'عوائق تبني نتائج البحث من طرف الإدارات: <span dir="ltr" lang="en">DellaVigna, Kim &amp; Linos (2024), <i>Journal of Political Economy</i>, <a href="https://doi.org/10.1086/729447">doi.org/10.1086/729447</a></span>']},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Cross-cutting committee', 'title': 'Projects and partnerships', 'commission': True,
        'coord': ('Redouan Abdenour', 'Coordinator', _INST['um5-agdal']['en']),
        'dek': 'The committee brings together AMCIPP members who prepare the association’s responses to evaluation requests and look after its relations with commissioning bodies and partners.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-projets-380.png', 380, 285, 'Network of fifteen Florentine families linked by marriages, with the Medici at its centre.', 'commission-projets-760.png'),
   'img_credit': 'Marriage alliances between Florentine families in the early fifteenth century, from John Padgett’s data (Breiger and Pattison, 1986).',
   'paras': [
    'Much impact evaluation is commissioned by public administrations, local authorities, cooperation agencies or funders, who entrust it to teams selected through calls for tenders or by agreement. Responding to these requests means following the calls, bringing together a competent team and proposing a method suited to the question asked, then agreeing with the commissioning body on data access, the timetable and the publication of results.',
    'Within AMCIPP, any member may propose a project, on their own initiative or in response to a call for tenders, and the president decides within fifteen days whether the association takes it on. The committee monitors calls, helps members prepare their bids and looks after the association’s relations with commissioning bodies, funders and partner institutions.']},
  {'id': 'missions', 'h2': 'Tasks', 'items': [
    ('veille', 'Monitoring calls for tenders', 'Following the calls for tenders and calls for proposals of public administrations, international organisations and funders, and passing them on to the members concerned.'),
    ('montage', 'Preparing bids', 'Putting teams together, writing methodological notes and proposals, following each commissioning body’s procedures.'),
    ('commanditaires', 'Relations with commissioning bodies', 'Receiving evaluation requests and framing the questions, methods and timetables. The [[commanditaires|page for commissioning bodies]] describes how an evaluation proceeds.'),
    ('partenariats', 'Partnerships and agreements', 'Preparing agreements with universities, laboratories, public bodies and national and international organisations, and following up institutional members.'),
    ('qualite', 'Project quality', 'Applying the [[engagements|association’s commitments]] to every project, from the analysis plan written in advance to the review of deliverables, with at least one junior member on the team where the project allows.')]},
  {'id': 'references', 'h2': 'Reference texts', 'paras': [
    'A few reference texts on commissioning and conducting evaluations, and on how decision-makers use their results.'], 'list': [
    'Quality standards for development evaluation: OECD (2010), <i>DAC Quality Standards for Development Evaluation</i>, <a href="https://doi.org/10.1787/9789264083905-en">doi.org/10.1787/9789264083905-en</a>',
    'The evaluation criteria of the OECD Development Assistance Committee: OECD (2021), <i>Applying Evaluation Criteria Thoughtfully</i>, <a href="https://doi.org/10.1787/543e84ed-en">doi.org/10.1787/543e84ed-en</a>',
    'Running a randomised evaluation in the field: Glennerster and Takavarasha (2013), <i>Running Randomized Evaluations</i>, <a href="https://doi.org/10.1515/9781400848447">doi.org/10.1515/9781400848447</a>',
    'How research affects policy in Brazilian municipalities: Hjort et al. (2021), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20190830">doi.org/10.1257/aer.20190830</a>',
    'Bottlenecks to the adoption of research evidence by public agencies: DellaVigna, Kim and Linos (2024), <i>Journal of Political Economy</i>, <a href="https://doi.org/10.1086/729447">doi.org/10.1086/729447</a>']},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

P['com-evenements'] = {
 'fr': {'label': 'Commission transversale', 'title': 'Événements scientifiques, publications et communication', 'commission': True,
        'coord': ('Selma Sidki', 'Coordinatrice', _INST['um5-souissi']['fr']),
        'dek': 'La commission réunit les membres de l’AMCIPP qui organisent les manifestations scientifiques de l’association, publient ses travaux et font connaître ses activités.',
        'sections': [
  {'id': 'champ', 'h2': 'Champ',
   'img': ('commission-evenements-380.png', 380, 285, 'Quatre nuages de points très différents, traversés par la même droite de régression.', 'commission-evenements-760.png'),
   'img_credit': 'Le quartet d’Anscombe, quatre séries de données aux moyennes, variances et droites de régression identiques, d’après Francis J.&nbsp;Anscombe, 1973.',
   'paras': [
    'Les résultats d’une évaluation ne changent les politiques que s’ils parviennent, sous une forme utilisable, à ceux qui les conçoivent et les financent. Leur diffusion pose aussi une question d’exactitude, car les résultats significatifs sont plus souvent publiés que les autres, et la littérature publiée peut alors surestimer les effets des programmes. Les chercheurs y répondent par l’enregistrement préalable des études, la publication des résultats non concluants et des formats écrits pour les décideurs, comme les notes de politique.',
    'L’AMCIPP encourage la publication des résultats, y compris non concluants, et prépare son colloque du 6 mai 2027 à Rabat. La commission organise les manifestations scientifiques de l’association, diffuse les travaux de ses membres et fait connaître ses activités aux décideurs, aux chercheurs et au public.']},
  {'id': 'missions', 'h2': 'Missions', 'items': [
    ('colloques', 'Colloques et conférences', 'Organisation des manifestations scientifiques de l’association, dont le [[colloque|colloque du 6 mai 2027 à Rabat]], et des conférences et séminaires ouverts aux chercheurs et aux praticiens.'),
    ('cahiers', 'Cahiers de recherche', 'Diffusion des travaux des membres sous forme de cahiers de recherche, avant leur publication dans des revues, sur la [[publications|page des publications]].'),
    ('notes', 'Notes de politique', 'Synthèses courtes des résultats d’évaluation, rédigées pour les décideurs avec les commissions sectorielles.'),
    ('site', 'Site internet et lettres d’information', 'Mise à jour du site de l’association et information régulière des membres et des partenaires sur ses activités.'),
    ('communication', 'Communication institutionnelle', 'Relations avec la presse et présence de l’association sur les réseaux sociaux, avec les supports réunis sur la [[medias|page Médias]].')]},
  {'id': 'references', 'h2': 'Textes de référence', 'paras': [
    'Quelques textes de référence sur la publication des résultats d’évaluation et sur leur usage par les décideurs.'], 'list': [
    'L’identification et la correction du biais de publication : Andrews et Kasy (2019), <i lang="en">American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20180310">doi.org/10.1257/aer.20180310</a>',
    'Les résultats qui se concentrent juste au-dessus des seuils de significativité : Brodeur et al. (2016), <i lang="en">American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20150044">doi.org/10.1257/app.20150044</a>',
    'Les plans d’analyse préenregistrés : Olken (2015), <i lang="en">Journal of Economic Perspectives</i>, <a href="https://doi.org/10.1257/jep.29.3.61">doi.org/10.1257/jep.29.3.61</a>',
    'Les essais publiés et l’ensemble des essais de deux unités de sciences comportementales : DellaVigna et Linos (2022), <i lang="en">Econometrica</i>, <a href="https://doi.org/10.3982/ECTA18709">doi.org/10.3982/ECTA18709</a>',
    'Comment les décideurs révisent leurs croyances : Vivalt et Coville (2023), <i lang="en">Journal of Development Economics</i>, <a href="https://doi.org/10.1016/j.jdeveco.2023.103121">doi.org/10.1016/j.jdeveco.2023.103121</a>']},
  {'id': 'rejoindre', 'h2': 'Rejoindre la commission', 'paras': [
    'La commission est ouverte à tous les membres de l’AMCIPP qui travaillent sur ces questions. Pour la rejoindre, il suffit d’écrire à {email}.'],
   'more': ('commissions', 'Toutes les commissions')},
 ]},
 'ar': {'label': 'لجنة أفقية', 'title': 'التظاهرات العلمية والنشر والتواصل', 'commission': True,
        'coord': ('Selma Sidki', 'المنسقة', _INST['um5-souissi']['ar']),
        'dek': 'تجمع اللجنة أعضاء الجمعية الذين ينظمون تظاهراتها العلمية، وينشرون أعمالها، ويعرّفون بأنشطتها.',
        'sections': [
  {'id': 'champ', 'h2': 'مجال اللجنة',
   'img': ('commission-evenements-380.png', 380, 285, 'أربع سحب نقط مختلفة جدًا، يعبرها خط الانحدار نفسه.', 'commission-evenements-760.png'),
   'img_credit': 'رباعية أنسكومب، أربع مجموعات معطيات لها المتوسطات والتباينات وخطوط الانحدار نفسها، حسب فرانسيس أنسكومب، 1973.',
   'paras': [
    'لا تغيّر نتائج التقييم السياسات إلا إذا بلغت، في صيغة قابلة للاستعمال، من يصممون هذه السياسات ويموّلونها. ويطرح نشرها أيضًا مسألة الدقة، لأن النتائج الدالة إحصائيًا تُنشر أكثر من غيرها، فيمكن أن تبالغ الأدبيات المنشورة في تقدير آثار البرامج. ويواجه الباحثون ذلك بالتسجيل المسبق للدراسات، ونشر النتائج غير الحاسمة، واعتماد صيغ مكتوبة لأصحاب القرار، مثل مذكرات السياسات.',
    'وتشجع الجمعية نشر النتائج، بما فيها النتائج غير الحاسمة، وتحضّر لندوتها المنعقدة يوم 6 ماي 2027 بالرباط. وتنظم اللجنة التظاهرات العلمية للجمعية، وتنشر أعمال أعضائها، وتعرّف بأنشطتها لدى أصحاب القرار والباحثين والجمهور.']},
  {'id': 'missions', 'h2': 'المهام', 'items': [
    ('colloques', 'الندوات والمؤتمرات', 'تنظيم التظاهرات العلمية للجمعية، ومنها [[colloque|ندوة 6 ماي 2027 بالرباط]]، والمؤتمرات والحلقات الدراسية المفتوحة للباحثين والممارسين.'),
    ('cahiers', 'دفاتر البحث', 'نشر أعمال الأعضاء في شكل دفاتر بحث قبل نشرها في المجلات، على [[publications|صفحة المنشورات]].'),
    ('notes', 'مذكرات السياسات', 'خلاصات قصيرة لنتائج التقييم، تُحرَّر لأصحاب القرار بتعاون مع اللجان القطاعية.'),
    ('site', 'الموقع الإلكتروني والنشرات الإخبارية', 'تحيين موقع الجمعية، وإخبار الأعضاء والشركاء بانتظام بأنشطتها.'),
    ('communication', 'التواصل المؤسساتي', 'العلاقات مع الصحافة وحضور الجمعية على شبكات التواصل الاجتماعي، مع الدعامات المجمّعة في [[medias|صفحة الإعلام]].')]},
  {'id': 'references', 'h2': 'نصوص مرجعية', 'paras': [
    'بعض النصوص المرجعية حول نشر نتائج التقييم واستعمالها من طرف أصحاب القرار.'], 'list': [
    'تحديد انحياز النشر وتصحيحه: <span dir="ltr" lang="en">Andrews &amp; Kasy (2019), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20180310">doi.org/10.1257/aer.20180310</a></span>',
    'تمركز النتائج فوق عتبات الدلالة الإحصائية مباشرة: <span dir="ltr" lang="en">Brodeur et al. (2016), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20150044">doi.org/10.1257/app.20150044</a></span>',
    'خطط التحليل المسجلة مسبقًا: <span dir="ltr" lang="en">Olken (2015), <i>Journal of Economic Perspectives</i>, <a href="https://doi.org/10.1257/jep.29.3.61">doi.org/10.1257/jep.29.3.61</a></span>',
    'التجارب المنشورة ومجموع تجارب وحدتين للعلوم السلوكية: <span dir="ltr" lang="en">DellaVigna &amp; Linos (2022), <i>Econometrica</i>, <a href="https://doi.org/10.3982/ECTA18709">doi.org/10.3982/ECTA18709</a></span>',
    'كيف يراجع أصحاب القرار معتقداتهم: <span dir="ltr" lang="en">Vivalt &amp; Coville (2023), <i>Journal of Development Economics</i>, <a href="https://doi.org/10.1016/j.jdeveco.2023.103121">doi.org/10.1016/j.jdeveco.2023.103121</a></span>']},
  {'id': 'rejoindre', 'h2': 'الانضمام إلى اللجنة', 'paras': [
    'اللجنة مفتوحة في وجه جميع أعضاء الجمعية الذين يشتغلون على هذه القضايا، ويكفي للانضمام إليها مراسلة {email}.'],
   'more': ('commissions', 'جميع اللجان')},
 ]},
 'en': {'label': 'Cross-cutting committee', 'title': 'Scientific events, publications and communication', 'commission': True,
        'coord': ('Selma Sidki', 'Coordinator', _INST['um5-souissi']['en']),
        'dek': 'The committee brings together AMCIPP members who organise the association’s scientific events, publish its work and make its activities known.',
        'sections': [
  {'id': 'champ', 'h2': 'Scope',
   'img': ('commission-evenements-380.png', 380, 285, 'Four very different scatter plots crossed by the same regression line.', 'commission-evenements-760.png'),
   'img_credit': 'Anscombe’s quartet, four datasets with identical means, variances and regression lines, after Francis J.&nbsp;Anscombe, 1973.',
   'paras': [
    'Evaluation results change policy only if they reach the people who design and fund it, in a form they can use. Disseminating them also raises a question of accuracy, because significant results are published more often than others, so the published literature can overstate the effects of programmes. Researchers respond with study pre-registration, the publication of inconclusive results and formats written for decision-makers, such as policy briefs.',
    'AMCIPP encourages the publication of results, including inconclusive ones, and is preparing its conference of 6 May 2027 in Rabat. The committee organises the association’s scientific events, disseminates its members’ work and makes its activities known to decision-makers, researchers and the public.']},
  {'id': 'missions', 'h2': 'Tasks', 'items': [
    ('colloques', 'Conferences', 'Organising the association’s scientific events, including the [[colloque|conference of 6 May 2027 in Rabat]], and lectures and seminars open to researchers and practitioners.'),
    ('cahiers', 'Working papers', 'Circulating members’ work as working papers before journal publication, on the [[publications|publications page]].'),
    ('notes', 'Policy briefs', 'Short summaries of evaluation results, written for decision-makers with the sectoral committees.'),
    ('site', 'Website and newsletters', 'Keeping the association’s website up to date and informing members and partners of its activities.'),
    ('communication', 'Institutional communication', 'Press relations and the association’s presence on social media, with materials gathered on the [[medias|Media page]].')]},
  {'id': 'references', 'h2': 'Reference texts', 'paras': [
    'A few reference texts on publishing evaluation results and on how decision-makers use them.'], 'list': [
    'Identifying and correcting publication bias: Andrews and Kasy (2019), <i>American Economic Review</i>, <a href="https://doi.org/10.1257/aer.20180310">doi.org/10.1257/aer.20180310</a>',
    'Results bunched just above significance thresholds: Brodeur et al. (2016), <i>American Economic Journal: Applied Economics</i>, <a href="https://doi.org/10.1257/app.20150044">doi.org/10.1257/app.20150044</a>',
    'Pre-analysis plans: Olken (2015), <i>Journal of Economic Perspectives</i>, <a href="https://doi.org/10.1257/jep.29.3.61">doi.org/10.1257/jep.29.3.61</a>',
    'Published trials and all the trials of two nudge units: DellaVigna and Linos (2022), <i>Econometrica</i>, <a href="https://doi.org/10.3982/ECTA18709">doi.org/10.3982/ECTA18709</a>',
    'How policymakers update their beliefs: Vivalt and Coville (2023), <i>Journal of Development Economics</i>, <a href="https://doi.org/10.1016/j.jdeveco.2023.103121">doi.org/10.1016/j.jdeveco.2023.103121</a>']},
  {'id': 'rejoindre', 'h2': 'Joining the committee', 'paras': [
    'The committee is open to all AMCIPP members who work on these questions. To join, write to {email}.'],
   'more': ('commissions', 'All committees')},
 ]},
}

import re as _re
_SECT = ['com-gouvernance', 'com-secteurs', 'com-digital', 'com-capital', 'com-pauvrete', 'com-climat']   # sectoral committees in the order the president set (1 Jan 2027)
for _l in ('fr', 'ar', 'en'):   # the overview shows each committee as a picture card; its old anchors stay on the cards
    P['commissions'][_l]['overview'] = True
    for _s in P['commissions'][_l]['sections']:
        if _s['id'] in ('transversales', 'sectorielles'):
            _s['cards'] = [(_i, _re.search(r'\[\[(com-[a-z]+)\|', _x).group(1)) for _i, _n, _x in _s.pop('items')]
            if _s['id'] == 'sectorielles':   # the order the president set on 1 Jan 2027
                _s['cards'].sort(key=lambda c: _SECT.index(c[1]))
_TRANSV = ['com-projets', 'com-formation', 'com-evenements', 'com-donnees']   # the cross-cutting committees' pages

# The journal: its own pages, masthead and sub-navigation (journal.py).
from journal import pages as _journal_pages, UI as JUI, KEYS as JKEYS, BLURB as JBLURB
P.update(_journal_pages(_SECT))   # the journal's scope: the six sectoral committees, in the president's order

P['mentions'] = {
 'fr': {'label': 'Informations légales', 'title': 'Mentions légales', 'review': True, 'dek': 'L’éditeur et l’hébergeur de ce site.', 'sections': [
  {'id': 'editeur', 'h2': 'Éditeur', 'items': [
    ('association', 'Association', 'Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP), association à but non lucratif constituée conformément au dahir n° 1-58-376 du 15 novembre 1958 relatif au droit d’association, tel que modifié et complété par la loi n° 75-00.'),
    ('contact', 'Contact', '{email}'),
    ('responsable', 'Responsable de la publication', 'Le président de l’association.')]},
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
    ('responsable', 'مسؤول النشر', 'رئيس الجمعية.')]},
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
    ('responsable', 'Responsible for publication', 'The president of the association.')]},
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


# Descriptions for link previews and search results, for pages that show no lead text of their own.
DESC = {
 'revue': {'fr': 'Applied Economics and Policy Evaluation Review, la revue scientifique de l’AMCIPP : économie appliquée et évaluation des politiques publiques et des programmes de développement.',
           'ar': 'Applied Economics and Policy Evaluation Review، المجلة العلمية للجمعية: الاقتصاد التطبيقي وتقييم السياسات العمومية وبرامج التنمية.',
           'en': 'Applied Economics and Policy Evaluation Review, AMCIPP’s scientific journal: applied economics and the evaluation of public policies and development programmes.'},
 'mission': {'fr': 'La mission de l’AMCIPP et les quatre valeurs sur lesquelles elle fonde son action.',
             'ar': 'رسالة الجمعية والقيم الأربع التي تقوم عليها.',
             'en': 'AMCIPP’s mission and the four values on which it bases its work.'},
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

DESC.update(JBLURB)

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
  [(None, ['apropos', 'mission', 'histoire', 'gouvernance', 'engagements', 'medias', 'contact'])],   # the section's seven pages, as in its row of pages
  ['gouvernance#organes', 'mission#valeurs']),   # featured in the side menu: two parts the list of pages does not name
 ('domaines', {'fr': 'Domaines', 'ar': 'المجالات', 'en': 'Fields'},
  {'fr': 'Domaines d’évaluation', 'ar': 'مجالات التقييم', 'en': 'Fields of evaluation'}, 'commissions',
  [('commissions#transversales', _TRANSV), ('commissions#sectorielles', _SECT)],   # the bar shows only the two groups, each opening its committees to the side
  [('revue-apropos#champ', {'fr': 'Les domaines de la revue', 'ar': 'مجالات المجلة', 'en': 'The journal’s fields'}), 'veille#publications']),
 ('activites', {'fr': 'Activités', 'ar': 'الأنشطة', 'en': 'Activities'},
  {'fr': 'Activités', 'ar': 'الأنشطة', 'en': 'Activities'}, 'activites',
  [('evaluer', ['commanditaires', 'commanditaires#deroulement']),
   ('cooperer', ['projets#projets', 'projets#partenariats', 'com-formation']),
   ('reunir', ['activites#colloque', 'activites#agenda', 'com-evenements'])],
  ['activites#colloque', 'commanditaires']),
 ('revue', {'fr': 'Revue', 'ar': 'المجلة', 'en': 'Journal'}, None, 'revue',
  [(None, JKEYS[1:])],
  ['revue#numero', 'revue-auteurs']),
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
PAGE_RUBRIC = {'ressources': 'ressources', 'commissions': 'domaines', 'com-pauvrete': 'domaines', 'com-secteurs': 'domaines', 'com-climat': 'domaines', 'com-capital': 'domaines', 'com-gouvernance': 'domaines', 'com-digital': 'domaines', 'com-donnees': 'domaines', 'com-formation': 'domaines', 'com-projets': 'domaines', 'com-evenements': 'domaines', 'activites': 'activites', 'commanditaires': 'activites', 'projets': 'activites',
               'revue': 'revue', 'publications': 'publications', 'veille': 'publications',
               'apropos': 'apropos', 'mission': 'apropos', 'actualites': 'actualites'}
GROUPS = {
 'evaluer': {'fr': 'Évaluations sur commande', 'ar': 'التقييمات بطلب', 'en': 'Commissioned evaluations'},
 'cooperer': {'fr': 'Projets et formation', 'ar': 'المشاريع والتكوين', 'en': 'Projects and training'},
 'reunir': {'fr': 'Rencontres scientifiques', 'ar': 'اللقاءات العلمية', 'en': 'Scientific meetings'},
 'la-revue': {'fr': 'Présentation', 'ar': 'تقديم', 'en': 'Overview'},
 'travaux': {'fr': 'Travaux de l’association', 'ar': 'أعمال الجمعية', 'en': 'The association’s work'},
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

# Step 3 (18 Dec 2026): the rest of McKinsey's About Us, written from the statutes (sources/statuts.txt), the internal
# rules adopted on 28 Nov 2026 (sources/ri.txt) and the presentation note (sources/note.txt). The board's composition is
# described without a number of vice-presidents: the statutes name two, the board he gave has three (his call).
P['gouvernance'] = {
 'fr': {'label': 'À propos', 'title': 'Gouvernance', 'dek': 'L’assemblée générale, le bureau exécutif, le conseil scientifique et d’éthique et les commissions, tels que les organisent les statuts et le règlement intérieur.', 'sections': [
  {'id': 'organes', 'h2': 'Organes', 'orgchart': True},
  {'id': 'assemblee', 'articles': 'Statuts, article 11 ; règlement intérieur, articles 5, 13 et 14.', 'h2': 'Assemblée générale', 'paras': [
    'L’assemblée générale réunit tous les membres inscrits au registre de l’association. Les membres actifs et juniors y votent, chaque membre institutionnel y dispose d’une voix exprimée par son représentant, et les membres honoraires y ont voix consultative.',
    'Instance suprême de l’association, elle approuve les rapports moral et financier, adopte les modifications des statuts et élit le bureau exécutif. Elle se réunit tous les quatre ans, et une assemblée extraordinaire peut être convoquée par le bureau ou à la demande des deux tiers des membres.',
    'Le président convoque l’assemblée générale au moins quinze jours à l’avance. Elle délibère valablement lorsque la majorité absolue des membres est présente ou représentée ; à défaut, une seconde assemblée, réunie au moins dix jours plus tard, délibère quel que soit le nombre de présents. Les décisions sont prises à la majorité simple, et la modification des statuts requiert les deux tiers des membres présents ou représentés.']},
  {'id': 'bureau', 'articles': 'Statuts, article 12 ; règlement intérieur, articles 17 à 19.', 'h2': 'Bureau exécutif', 'paras': [
    'Élu par l’assemblée générale, le bureau exécutif dirige l’association. Il réunit le président, les vice-présidents, le secrétaire général, le trésorier, leurs adjoints et jusqu’à six conseillers, soit treize membres au plus.',
    'Le président représente l’association et en est le porte-parole ; il signe les conventions et cosigne les paiements avec le trésorier. Son mandat est de quatre ans, renouvelable une fois. Le secrétaire général rédige les procès-verbaux et tient les registres de l’association, et le trésorier tient sa comptabilité et prépare son budget.',
    'Le bureau se réunit au moins une fois par trimestre et décide à la majorité simple, la voix du président étant prépondérante en cas de partage. Ses membres exercent leurs fonctions bénévolement.']},
  {'id': 'conseil', 'articles': 'Règlement intérieur, article 24.', 'h2': 'Conseil scientifique et d’éthique', 'paras': [
    'Le bureau peut s’appuyer sur un conseil scientifique et d’éthique. Outre le président, ce conseil compte quatre à six membres reconnus pour leur compétence en économie du développement et en évaluation des politiques publiques, dont au moins deux personnalités extérieures à l’association. Le bureau les désigne pour la durée du mandat.',
    'Le conseil donne son avis sur l’engagement de l’association dans chaque projet, organise la relecture des livrables par les pairs, instruit les déclarations de conflit d’intérêts et les saisines éthiques, et veille au respect de la charte de déontologie et à la protection des données. Ses avis sont motivés et consignés, et chacun de ses membres se déporte des projets auxquels il participe.']},
  {'id': 'commissions', 'articles': 'Règlement intérieur, articles 20 à 23.', 'h2': 'Commissions', 'paras': [
    'Le bureau crée les commissions, désigne leurs coordinateurs et peut y mettre fin. Quatre commissions transversales et six commissions sectorielles portent les activités de l’association. Chacune adresse au bureau un rapport d’activité au moins tous les six mois, et aucune n’engage l’association envers les tiers.'],
   'more': ('commissions', 'Les commissions')},
  {'id': 'finances', 'articles': 'Statuts, article 13 ; règlement intérieur, articles 34, 35, 42 et 44.', 'h2': 'Ressources et contrôle financier', 'paras': [
    'Les ressources de l’association proviennent des cotisations de ses membres, de subventions, de dons et des revenus de ses activités. Elles sont déposées sur un compte bancaire ouvert à son nom.',
    'L’exercice coïncide avec l’année civile. Les comptes annuels sont arrêtés par le bureau avant le 31 mars et soumis à l’assemblée générale. Tout paiement requiert la double signature du président et du trésorier, ou de leurs suppléants désignés par écrit. Le bureau peut faire procéder à tout moment à un audit externe, et toute aide reçue d’un bailleur étranger est déclarée au Secrétariat général du gouvernement dans les trente jours.']},
  {'id': 'textes', 'articles': 'Statuts, article 15.', 'h2': 'Statuts et règlement intérieur', 'paras': [
    'Les statuts ont été adoptés par l’assemblée générale constitutive, réunie à Rabat le 3 septembre 2025, puis modifiés le 14 mai 2026. Le règlement intérieur, adopté par le bureau le 28 novembre 2026, en précise l’application ; en cas de contradiction, les statuts prévalent.',
    'Tout membre peut proposer une modification des statuts. Le bureau l’examine avant de la soumettre à l’assemblée générale, et il est tenu de le faire lorsque la proposition émane du tiers des membres.']},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'الحكامة', 'dek': 'الجمع العام والمكتب المسير والمجلس العلمي والأخلاقي واللجان، كما ينظمها القانون الأساسي والنظام الداخلي.', 'sections': [
  {'id': 'organes', 'h2': 'الهيئات', 'orgchart': True},
  {'id': 'assemblee', 'articles': 'القانون الأساسي، المادة 11؛ النظام الداخلي، المواد 5 و13 و14.', 'h2': 'الجمع العام', 'paras': [
    'يضم الجمع العام جميع الأعضاء المسجلين في سجل الجمعية. يصوّت فيه الأعضاء العاملون والأعضاء الشباب، ولكل عضو مؤسساتي صوت واحد يعبّر عنه ممثله، وللأعضاء الشرفيين صوت استشاري.',
    'وهو أعلى هيئة في الجمعية، يصادق على التقريرين الأدبي والمالي وعلى تعديل القانون الأساسي، وينتخب أعضاء المكتب المسير. وينعقد كل أربع سنوات، ويمكن عقد جمع عام استثنائي بدعوة من المكتب المسير أو بطلب من ثلثي الأعضاء.',
    'يدعو الرئيس إلى الجمع العام قبل خمسة عشر يومًا على الأقل من انعقاده. ولا تصح مداولاته إلا بحضور الأغلبية المطلقة للأعضاء أو تمثيلهم، فإن لم يكتمل النصاب انعقد جمع ثانٍ بعد عشرة أيام على الأقل، تصح مداولاته بمن حضر. وتُتخذ القرارات بالأغلبية البسيطة، ويتطلب تعديل القانون الأساسي ثلثي الأعضاء الحاضرين أو الممثَّلين.']},
  {'id': 'bureau', 'articles': 'القانون الأساسي، المادة 12؛ النظام الداخلي، المواد من 17 إلى 19.', 'h2': 'المكتب المسير', 'paras': [
    'ينتخب الجمع العام المكتب المسير الذي يتولى تدبير الجمعية. ويضم الرئيس ونوابه، والكاتب العام وأمين المال ونائبيهما، وستة مستشارين على الأكثر، أي ثلاثة عشر عضوًا على الأكثر.',
    'يمثل الرئيس الجمعية ويعد الناطق الرسمي باسمها، ويوقع الاتفاقيات ويوقع الأداءات إلى جانب أمين المال، ومدة ولايته أربع سنوات قابلة للتجديد مرة واحدة. ويتولى الكاتب العام تحرير المحاضر ومسك سجلات الجمعية، ويتولى أمين المال مسك محاسبتها وإعداد ميزانيتها.',
    'يجتمع المكتب مرة كل ثلاثة أشهر على الأقل، ويتخذ قراراته بالأغلبية البسيطة، ويرجح صوت الرئيس عند تعادل الأصوات. ويمارس أعضاؤه مهامهم تطوعًا.']},
  {'id': 'conseil', 'articles': 'النظام الداخلي، المادة 24.', 'h2': 'المجلس العلمي والأخلاقي', 'paras': [
    'يمكن للمكتب أن يستعين بمجلس علمي وأخلاقي يضم، إضافة إلى الرئيس، من أربعة إلى ستة أعضاء مشهود لهم بالكفاءة في اقتصاد التنمية وتقييم السياسات العمومية، منهم شخصيتان على الأقل من خارج الجمعية. ويعيّنهم المكتب لمدة الولاية.',
    'يبدي المجلس رأيه في التزام الجمعية بكل مشروع، وينظم مراجعة المخرجات من طرف الأقران، ويدرس التصريحات بتضارب المصالح والإحالات الأخلاقية، ويسهر على احترام ميثاق الأخلاقيات وحماية المعطيات. وتكون آراؤه معللة ومدوّنة، ويمتنع كل عضو من أعضائه عن النظر في المشاريع التي يشارك فيها.']},
  {'id': 'commissions', 'articles': 'النظام الداخلي، المواد من 20 إلى 23.', 'h2': 'اللجان', 'paras': [
    'يُحدث المكتب اللجان ويعيّن منسقيها ويمكنه إنهاء عملها. وتتولى أربع لجان أفقية وست لجان قطاعية أنشطة الجمعية، وترفع كل لجنة إلى المكتب تقريرًا عن نشاطها كل ستة أشهر على الأقل، ولا تُلزم أيٌّ منها الجمعية تجاه الغير.'],
   'more': ('commissions', 'لجان الجمعية')},
  {'id': 'finances', 'articles': 'القانون الأساسي، المادة 13؛ النظام الداخلي، المواد 34 و35 و42 و44.', 'h2': 'الموارد والمراقبة المالية', 'paras': [
    'تتكون موارد الجمعية من اشتراكات أعضائها والإعانات والهبات ومداخيل أنشطتها، وتودع في حساب بنكي مفتوح باسمها.',
    'تتطابق السنة المالية مع السنة الميلادية. ويحصر المكتب الحسابات السنوية قبل 31 مارس ويعرضها على الجمع العام. ويستلزم كل أداء توقيعي الرئيس وأمين المال معًا، أو من ينوب عنهما بتفويض كتابي. ويمكن للمكتب أن يُخضع الحسابات لافتحاص خارجي في أي وقت، ويُصرَّح بكل دعم من جهة مانحة أجنبية لدى الأمانة العامة للحكومة داخل أجل ثلاثين يومًا.']},
  {'id': 'textes', 'articles': 'القانون الأساسي، المادة 15.', 'h2': 'القانون الأساسي والنظام الداخلي', 'paras': [
    'صادق الجمع العام التأسيسي المنعقد بالرباط يوم 3 شتنبر 2025 على القانون الأساسي للجمعية، ثم عُدّل يوم 14 ماي 2026. ويحدد النظام الداخلي، الذي صادق عليه المكتب يوم 28 نونبر 2026، كيفيات تطبيقه، وعند التعارض يسود القانون الأساسي.',
    'يحق لكل عضو اقتراح تعديل القانون الأساسي، ويدرس المكتب الاقتراح قبل عرضه على الجمع العام، ويلزمه عرضه إذا تقدم به ثلث الأعضاء.']},
 ]},
 'en': {'label': 'About us', 'title': 'Governance', 'dek': 'The general assembly, the executive board, the scientific and ethics council and the committees, as set out in the statutes and the internal rules.', 'sections': [
  {'id': 'organes', 'h2': 'Bodies', 'orgchart': True},
  {'id': 'assemblee', 'articles': 'Statutes, article 11; internal rules, articles 5, 13 and 14.', 'h2': 'General assembly', 'paras': [
    'The general assembly brings together all members entered in the association’s register. Active and junior members vote, each institutional member has one vote cast by its representative, and honorary members take part in an advisory capacity.',
    'As the association’s highest body, it approves the activity and financial reports, adopts amendments to the statutes and elects the executive board. It meets every four years, and an extraordinary assembly may be called by the board or at the request of two thirds of the members.',
    'The president convenes the general assembly at least fifteen days in advance. It may deliberate when an absolute majority of members is present or represented; failing that, a second assembly, held at least ten days later, deliberates whatever the number present. Decisions are taken by simple majority, and amending the statutes requires two thirds of the members present or represented.']},
  {'id': 'bureau', 'articles': 'Statutes, article 12; internal rules, articles 17 to 19.', 'h2': 'Executive board', 'paras': [
    'Elected by the general assembly, the executive board runs the association. It comprises the president, the vice-presidents, the secretary-general, the treasurer, their deputies and up to six advisers, or thirteen members at most.',
    'The president represents the association and is its spokesperson, signs agreements and co-signs payments with the treasurer. The president’s term is four years, renewable once. The secretary-general writes the minutes and keeps the association’s registers, and the treasurer keeps its accounts and prepares its budget.',
    'The board meets at least once a quarter and decides by simple majority, the president having the casting vote in a tie. Its members serve without pay.']},
  {'id': 'conseil', 'articles': 'Internal rules, article 24.', 'h2': 'Scientific and ethics council', 'paras': [
    'The board may draw on a scientific and ethics council. Besides the president, the council has four to six members recognised for their expertise in development economics and public policy evaluation, at least two of them from outside the association. The board appoints them for the length of the term.',
    'The council gives its opinion on whether the association should take on each project, organises peer review of deliverables, examines declarations of conflicts of interest and ethics referrals, and sees that the ethics charter and the protection of data are respected. Its opinions are reasoned and recorded, and each member stands aside from any project in which they take part.']},
  {'id': 'commissions', 'articles': 'Internal rules, articles 20 to 23.', 'h2': 'Committees', 'paras': [
    'The board sets up the committees, appoints their coordinators and may wind them up. Four cross-cutting committees and six sectoral committees carry the association’s work. Each reports to the board on its activity at least every six months, and none can commit the association to third parties.'],
   'more': ('commissions', 'The committees')},
  {'id': 'finances', 'articles': 'Statutes, article 13; internal rules, articles 34, 35, 42 and 44.', 'h2': 'Resources and financial control', 'paras': [
    'The association’s resources come from members’ fees, grants, donations and income from its activities, and are held in a bank account in its name.',
    'The financial year is the calendar year. The board closes the annual accounts before 31 March and submits them to the general assembly. Every payment requires the signatures of both the president and the treasurer, or of their deputies designated in writing. The board may order an external audit at any time, and any support from a foreign funder is declared to the Secretariat General of the Government within thirty days.']},
  {'id': 'textes', 'articles': 'Statutes, article 15.', 'h2': 'Statutes and internal rules', 'paras': [
    'The statutes were adopted by the constituent general assembly, held in Rabat on 3 September 2025, and amended on 14 May 2026. The internal rules, adopted by the board on 28 November 2026, set out how they apply; where the two conflict, the statutes prevail.',
    'Any member may propose an amendment to the statutes. The board examines it before putting it to the general assembly, and must do so when the proposal comes from a third of the members.']},
 ]},
}

P['engagements'] = {
 'fr': {'label': 'À propos', 'title': 'Nos engagements', 'dek': 'Les règles que l’AMCIPP s’impose pour la qualité de ses travaux, l’ouverture de ses données et la formation de la relève.', 'sections': [
  {'id': 'qualite', 'articles': 'Règlement intérieur, articles 24 et 32.', 'h2': 'Qualité scientifique', 'paras': [
    'Pour les évaluations d’impact quantitatives, un plan d’analyse est rédigé avant l’accès aux données de résultat, chaque fois que le calendrier le permet. Les traitements sont documentés de façon reproductible, avec le code, les données intermédiaires et le journal des choix méthodologiques.',
    'Aucun livrable n’est transmis avant sa validation par le relecteur désigné, et le conseil scientifique et d’éthique organise la relecture des livrables par les pairs.']},
  {'id': 'donnees', 'articles': 'Règlement intérieur, articles 21, 51 et 52.', 'h2': 'Données ouvertes et réplication', 'paras': [
    'Les données anonymisées et le code de chaque projet sont archivés pendant au moins cinq ans après sa clôture, et peuvent être partagés à des fins de réplication lorsque le contrat le permet. Une commission transversale est consacrée aux données et aux données ouvertes.',
    'L’association encourage la publication des résultats, y compris non concluants, afin de limiter les biais de publication.']},
  {'id': 'integrite', 'articles': 'Règlement intérieur, articles 12, 47 et 49.', 'h2': 'Intégrité scientifique', 'paras': [
    'La fabrication ou la falsification de données, le plagiat et la manipulation de résultats constituent des fautes graves, tout comme l’omission volontaire d’un conflit d’intérêts. Ils exposent leur auteur à une procédure disciplinaire, dont la sanction la plus lourde est la révocation.']},
  {'id': 'neutralite', 'articles': 'Règlement intérieur, article 48.', 'h2': 'Neutralité', 'paras': [
    'L’association est indépendante de toute organisation politique, syndicale ou confessionnelle. Ses travaux et ses prises de position publiques ne peuvent servir à soutenir un parti ou un candidat, et ceux de ses membres qui exercent des responsabilités politiques s’expriment à titre personnel.']},
  {'id': 'releve', 'articles': 'Règlement intérieur, articles 5, 15, 17 et 28.', 'h2': 'Relève et parité', 'paras': [
    'Les doctorants, les titulaires d’un master et les étudiants de master peuvent adhérer comme membres juniors. Ils votent à l’assemblée générale ; les doctorants peuvent être élus au bureau et les étudiants de master siéger dans les commissions.',
    'Lorsque le projet le permet, chaque équipe associe au moins un membre junior, afin de renforcer les capacités nationales en évaluation. La parité entre femmes et hommes est recherchée dans la composition du bureau, tout comme la présence de membres juniors de moins de trente ans, deux au moins dans la mesure du possible.']},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'التزاماتنا', 'dek': 'القواعد التي تلتزم بها الجمعية لضمان جودة أعمالها وانفتاح معطياتها وتكوين الخلف.', 'sections': [
  {'id': 'qualite', 'articles': 'النظام الداخلي، المادتان 24 و32.', 'h2': 'الجودة العلمية', 'paras': [
    'في تقييمات الأثر الكمية، تُحرَّر خطة التحليل قبل الاطلاع على معطيات النتائج كلما سمح الجدول الزمني بذلك. وتوثَّق المعالجات بطريقة قابلة لإعادة الإنتاج، تشمل الشفرة البرمجية والمعطيات الوسيطة وسجل الاختيارات المنهجية.',
    'ولا يُسلَّم أي مُخرَج قبل مصادقة المراجع المعيَّن عليه، وينظم المجلس العلمي والأخلاقي مراجعة المخرجات من طرف الأقران.']},
  {'id': 'donnees', 'articles': 'النظام الداخلي، المواد 21 و51 و52.', 'h2': 'المعطيات المفتوحة وإعادة الإنتاج', 'paras': [
    'تُحفظ المعطيات المجهولة الهوية والشفرة البرمجية لكل مشروع مدة خمس سنوات على الأقل بعد اختتامه، ويمكن تقاسمها لأغراض إعادة الإنتاج إذا سمح العقد بذلك. وتختص لجنة أفقية بالمعطيات والمعطيات المفتوحة.',
    'وتشجع الجمعية على نشر النتائج، بما فيها غير الحاسمة، للحد من تحيز النشر.']},
  {'id': 'integrite', 'articles': 'النظام الداخلي، المواد 12 و47 و49.', 'h2': 'النزاهة العلمية', 'paras': [
    'يُعد اختلاق المعطيات أو تزويرها والانتحال والتلاعب بالنتائج أخطاء جسيمة، شأنها شأن الإغفال المتعمد لتضارب المصالح، وتعرّض مرتكبها لمسطرة تأديبية أشد عقوباتها الإقالة.']},
  {'id': 'neutralite', 'articles': 'النظام الداخلي، المادة 48.', 'h2': 'الحياد', 'paras': [
    'الجمعية مستقلة عن كل تنظيم سياسي أو نقابي أو ديني. ولا يجوز أن تُستعمل أعمالها ومواقفها العلنية لدعم حزب أو مرشح، ويعبّر أعضاؤها الذين يتحملون مسؤوليات سياسية عن آرائهم بصفتهم الشخصية.']},
  {'id': 'releve', 'articles': 'النظام الداخلي، المواد 5 و15 و17 و28.', 'h2': 'الخلف والمناصفة', 'paras': [
    'يمكن لطلبة الدكتوراه وحاملي الماستر وطلبته الانخراط بصفة أعضاء شباب. ويصوّتون في الجمع العام، ويحق لطلبة الدكتوراه الترشح لعضوية المكتب، ولطلبة الماستر العضوية في اللجان.',
    'وحين يسمح المشروع بذلك، يضم كل فريق عضوًا شابًا على الأقل، تعزيزًا للقدرات الوطنية في مجال التقييم. ويُسعى إلى المناصفة بين النساء والرجال في تشكيلة المكتب، وإلى حضور عضوين شابين على الأقل دون الثلاثين من العمر كلما أمكن ذلك.']},
 ]},
 'en': {'label': 'About us', 'title': 'Our commitments', 'dek': 'The rules AMCIPP sets itself for the quality of its work, the openness of its data and the training of the next generation.', 'sections': [
  {'id': 'qualite', 'articles': 'Internal rules, articles 24 and 32.', 'h2': 'Scientific quality', 'paras': [
    'For quantitative impact evaluations, an analysis plan is written before the outcome data are accessed, whenever the timetable allows. Processing is documented so that it can be reproduced, with the code, the intermediate data and a log of methodological choices.',
    'No deliverable is released until the designated reviewer has approved it, and the scientific and ethics council organises peer review of deliverables.']},
  {'id': 'donnees', 'articles': 'Internal rules, articles 21, 51 and 52.', 'h2': 'Open data and replication', 'paras': [
    'The anonymised data and code of each project are archived for at least five years after it closes, and may be shared for replication where the contract allows. One cross-cutting committee is devoted to data and open data.',
    'The association encourages the publication of results, including inconclusive ones, to limit publication bias.']},
  {'id': 'integrite', 'articles': 'Internal rules, articles 12, 47 and 49.', 'h2': 'Scientific integrity', 'paras': [
    'Fabricating or falsifying data, plagiarism and the manipulation of results are serious misconduct, as is the deliberate failure to declare a conflict of interest. They expose those responsible to disciplinary proceedings, the heaviest sanction being expulsion.']},
  {'id': 'neutralite', 'articles': 'Internal rules, article 48.', 'h2': 'Neutrality', 'paras': [
    'The association is independent of any political, trade-union or religious organisation. Its work and public positions may not be used to support a party or a candidate, and members who hold political office speak in a personal capacity.']},
  {'id': 'releve', 'articles': 'Internal rules, articles 5, 15, 17 and 28.', 'h2': 'The next generation and parity', 'paras': [
    'Doctoral students, master’s graduates and master’s students may join as junior members. They vote at the general assembly; doctoral students may stand for the board and master’s students may sit on committees.',
    'Where the project allows, each team includes at least one junior member, to build national evaluation capacity. Gender parity is sought in the board’s composition, as is the presence of junior members under thirty, at least two where possible.']},
 ]},
}

_NAME = {'fr': 'Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement',
         'ar': 'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية',
         'en': 'Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes'}
_NAME_IN = lambda l, own: _NAME[l] if l == own else f'<span lang="{l}" dir="{"rtl" if l == "ar" else "ltr"}">{_NAME[l]}</span>'
P['medias'] = {
 'fr': {'label': 'À propos', 'title': 'Médias', 'dek': 'Contact presse, présentation de l’association et usage de son nom et de son logo.', 'sections': [
  {'id': 'presse', 'articles': 'Statuts, article 12.', 'h2': 'Contact presse', 'paras': [
    'Le président est le porte-parole de l’association. Les journalistes peuvent écrire à l’association à l’adresse ci-dessous.'], 'email': True},
  {'id': 'en-bref', 'h2': 'L’AMCIPP en bref', 'paras': [
    'L’Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement (AMCIPP) est une association scientifique à but non lucratif, créée en 2025 à Rabat par une quarantaine de chercheurs issus de plusieurs universités marocaines. Elle promeut la recherche en économie du développement et en évaluation d’impact, diffuse la culture des politiques fondées sur les preuves et renforce les capacités nationales, par la recherche, les études d’évaluation, la formation, l’expertise et l’organisation de manifestations scientifiques.']},
  {'id': 'nom-logo', 'articles': 'Règlement intérieur, article 53.', 'h2': 'Nom et logo', 'paras': [
    'Le nom, le sigle et le logo de l’association ne peuvent être utilisés qu’avec l’autorisation du président. Les demandes sont adressées à l’association par courriel.'],
   'items': [('nom-fr', 'Nom en français', _NAME_IN('fr', 'fr')), ('nom-ar', 'Nom en arabe', _NAME_IN('ar', 'fr')),
             ('nom-en', 'Nom en anglais', _NAME_IN('en', 'fr')), ('sigle', 'Sigle', 'AMCIPP')], 'logos': True},
 ]},
 'ar': {'label': 'عن الجمعية', 'title': 'الإعلام', 'dek': 'التواصل مع الصحافة، وتقديم الجمعية، واستعمال اسمها وشعارها.', 'sections': [
  {'id': 'presse', 'articles': 'القانون الأساسي، المادة 12.', 'h2': 'التواصل مع الصحافة', 'paras': [
    'الرئيس هو الناطق الرسمي باسم الجمعية، ويمكن للصحفيين مراسلة الجمعية على العنوان التالي.'], 'email': True},
  {'id': 'en-bref', 'h2': 'الجمعية في سطور', 'paras': [
    'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية جمعية علمية لا تسعى إلى الربح، أسسها بالرباط سنة 2025 نحو أربعين باحثًا من عدة جامعات مغربية. وتعمل على تنمية البحث في اقتصاد التنمية وتقييم الأثر وتثمينه، ونشر ثقافة السياسات القائمة على الأدلة، وتعزيز القدرات الوطنية، من خلال البحث ودراسات التقييم والتكوين والخبرة وتنظيم التظاهرات العلمية.']},
  {'id': 'nom-logo', 'articles': 'النظام الداخلي، المادة 53.', 'h2': 'الاسم والشعار', 'paras': [
    'لا يجوز استعمال اسم الجمعية أو مختصرها أو شعارها إلا بإذن من الرئيس، وتوجَّه الطلبات إلى الجمعية عبر البريد الإلكتروني.'],
   'items': [('nom-ar', 'الاسم بالعربية', _NAME_IN('ar', 'ar')), ('nom-fr', 'الاسم بالفرنسية', _NAME_IN('fr', 'ar')),
             ('nom-en', 'الاسم بالإنجليزية', _NAME_IN('en', 'ar')), ('sigle', 'المختصر', '<span lang="fr" dir="ltr">AMCIPP</span>')], 'logos': True},
 ]},
 'en': {'label': 'About us', 'title': 'Media', 'dek': 'Press contact, a short presentation of the association and the use of its name and logo.', 'sections': [
  {'id': 'presse', 'articles': 'Statutes, article 12.', 'h2': 'Press contact', 'paras': [
    'The president is the association’s spokesperson. Journalists can write to the association at the address below.'], 'email': True},
  {'id': 'en-bref', 'h2': 'AMCIPP in brief', 'paras': [
    'The Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes (AMCIPP) is a non-profit scientific association, founded in Rabat in 2025 by some forty researchers from several Moroccan universities. It promotes research in development economics and impact evaluation, spreads the culture of evidence-based policy and builds national capacity, through research, evaluation studies, training, expertise and scientific events.']},
  {'id': 'nom-logo', 'articles': 'Internal rules, article 53.', 'h2': 'Name and logo', 'paras': [
    'The association’s name, acronym and logo may be used only with the president’s permission. Requests are sent to the association by email.'],
   'items': [('nom-en', 'Name in English', _NAME_IN('en', 'en')), ('nom-fr', 'Name in French', _NAME_IN('fr', 'en')),
             ('nom-ar', 'Name in Arabic', _NAME_IN('ar', 'en')), ('sigle', 'Acronym', 'AMCIPP')], 'logos': True},
 ]},
}
LOGO_ALT = {'fr': ('Logo de l’AMCIPP en couleurs', 'Logo de l’AMCIPP en blanc'), 'ar': ('شعار الجمعية بالألوان', 'شعار الجمعية بالأبيض'),
            'en': ('AMCIPP logo in colour', 'AMCIPP logo in white')}

DESC['com-pauvrete'] = {'fr': 'La commission Pauvreté, inégalités et inclusion de l’AMCIPP : son champ, ses thèmes de travail, des évaluations de référence dans le monde et au Maroc, et comment la rejoindre.',
                        'ar': 'لجنة الفقر والفوارق والإدماج بالجمعية: مجالها ومحاور عملها وتقييمات مرجعية في العالم وبالمغرب، وكيفية الانضمام إليها.',
                        'en': 'AMCIPP’s committee on poverty, inequality and inclusion: its scope, its themes, reference evaluations around the world and in Morocco, and how to join it.'}
DESC['com-evenements'] = {'fr': 'La commission Événements scientifiques, publications et communication de l’AMCIPP : son champ, ses missions, des textes de référence et comment la rejoindre.',
                          'ar': 'لجنة التظاهرات العلمية والنشر والتواصل بالجمعية: مجالها ومهامها ونصوص مرجعية وكيفية الانضمام إليها.',
                          'en': 'AMCIPP’s committee on scientific events, publications and communication: its scope, its tasks, reference texts and how to join it.'}
DESC['com-projets'] = {'fr': 'La commission Projets et partenariats de l’AMCIPP : son champ, ses missions, des textes de référence et comment la rejoindre.',
                       'ar': 'لجنة المشاريع والشراكات بالجمعية: مجالها ومهامها ونصوص مرجعية وكيفية الانضمام إليها.',
                       'en': 'AMCIPP’s committee on projects and partnerships: its scope, its tasks, reference texts and how to join it.'}
DESC['com-formation'] = {'fr': 'La commission Formation et développement des capacités de l’AMCIPP : son champ, ses missions, des textes de référence et comment la rejoindre.',
                         'ar': 'لجنة التكوين وتنمية القدرات بالجمعية: مجالها ومهامها ونصوص مرجعية وكيفية الانضمام إليها.',
                         'en': 'AMCIPP’s committee on training and capacity development: its scope, its tasks, reference texts and how to join it.'}
DESC['com-donnees'] = {'fr': 'La commission Données et données ouvertes de l’AMCIPP : son champ, ses missions, des textes de référence et comment la rejoindre.',
                       'ar': 'لجنة المعطيات والمعطيات المفتوحة بالجمعية: مجالها ومهامها ونصوص مرجعية وكيفية الانضمام إليها.',
                       'en': 'AMCIPP’s committee on data and open data: its scope, its tasks, reference texts and how to join it.'}
DESC['com-digital'] = {'fr': 'La commission Digitalisation et intelligence artificielle de l’AMCIPP : son champ, ses thèmes de travail, des évaluations de référence et comment la rejoindre.',
                       'ar': 'لجنة الرقمنة والذكاء الاصطناعي بالجمعية: مجالها ومحاور عملها وتقييمات مرجعية وكيفية الانضمام إليها.',
                       'en': 'AMCIPP’s committee on digitalisation and artificial intelligence: its scope, its themes, reference evaluations and how to join it.'}
DESC['com-gouvernance'] = {'fr': 'La commission Gouvernance et institutions de l’AMCIPP : son champ, ses thèmes de travail, des évaluations de référence et comment la rejoindre.',
                          'ar': 'لجنة الحكامة والمؤسسات بالجمعية: مجالها ومحاور عملها وتقييمات مرجعية وكيفية الانضمام إليها.',
                          'en': 'AMCIPP’s committee on governance and institutions: its scope, its themes, reference evaluations and how to join it.'}
DESC['com-capital'] = {'fr': 'La commission Capital humain et marché du travail de l’AMCIPP : son champ, ses thèmes de travail, des évaluations de référence et comment la rejoindre.',
                       'ar': 'لجنة الرأسمال البشري وسوق الشغل بالجمعية: مجالها ومحاور عملها وتقييمات مرجعية وكيفية الانضمام إليها.',
                       'en': 'AMCIPP’s committee on human capital and the labour market: its scope, its themes, reference evaluations and how to join it.'}
DESC['com-climat'] = {'fr': 'La commission Climat, énergie et développement territorial de l’AMCIPP : son champ, ses thèmes de travail, des évaluations de référence et comment la rejoindre.',
                      'ar': 'لجنة المناخ والطاقة والتنمية الترابية بالجمعية: مجالها ومحاور عملها وتقييمات مرجعية وكيفية الانضمام إليها.',
                      'en': 'AMCIPP’s committee on climate, energy and territorial development: its scope, its themes, reference evaluations and how to join it.'}
DESC['com-secteurs'] = {'fr': 'La commission Secteurs productifs, investissements et politiques économiques de l’AMCIPP : son champ, ses thèmes de travail, des évaluations de référence et comment la rejoindre.',
                        'ar': 'لجنة القطاعات الإنتاجية والاستثمار والسياسات الاقتصادية بالجمعية: مجالها ومحاور عملها وتقييمات مرجعية وكيفية الانضمام إليها.',
                        'en': 'AMCIPP’s committee on productive sectors, investment and economic policy: its scope, its themes, reference evaluations and how to join it.'}
DESC['gouvernance'] = {'fr': 'Comment l’AMCIPP est gouvernée : assemblée générale, bureau exécutif, conseil scientifique et d’éthique, commissions et contrôle financier.',
                       'ar': 'كيف تُدبَّر الجمعية: الجمع العام والمكتب المسير والمجلس العلمي والأخلاقي واللجان والمراقبة المالية.',
                       'en': 'How AMCIPP is governed: general assembly, executive board, scientific and ethics council, committees and financial control.'}
DESC['engagements'] = {'fr': 'Les règles que l’AMCIPP s’impose : qualité scientifique, données ouvertes, intégrité, neutralité, relève et parité.',
                       'ar': 'القواعد التي تلتزم بها الجمعية: الجودة العلمية والمعطيات المفتوحة والنزاهة والحياد والخلف والمناصفة.',
                       'en': 'The rules AMCIPP sets itself: scientific quality, open data, integrity, neutrality, the next generation and parity.'}
DESC['medias'] = {'fr': 'Contact presse de l’AMCIPP, présentation courte de l’association et règles d’usage de son nom et de son logo.',
                  'ar': 'التواصل الصحفي مع الجمعية، وتقديم موجز لها، وقواعد استعمال اسمها وشعارها.',
                  'en': 'AMCIPP press contact, a short presentation of the association and the rules for using its name and logo.'}

DESC['histoire'] = {'fr': 'Les étapes de l’AMCIPP depuis son assemblée générale constitutive à Rabat, le 3 septembre 2025 : statuts, règlement intérieur, revue et colloque.',
                    'ar': 'محطات الجمعية منذ جمعها العام التأسيسي بالرباط يوم 3 شتنبر 2025: القانون الأساسي والنظام الداخلي والمجلة والندوة.',
                    'en': 'AMCIPP’s milestones since its constituent general assembly in Rabat on 3 September 2025: statutes, internal rules, journal and conference.'}
DESC['contact'] = {'fr': 'Écrire à l’AMCIPP, et la page à consulter pour confier une évaluation, pour la presse, l’adhésion ou le colloque 2027.',
                   'ar': 'مراسلة الجمعية، والصفحة التي يُرجع إليها لطلب تقييم أو للصحافة أو للانخراط أو لندوة 2027.',
                   'en': 'How to write to AMCIPP, and the page to consult to commission an evaluation, for the press, membership or the 2027 conference.'}
# À propos in the bar (1 Jan 2027): like Domaines, a short list of the section's pages; each one, on hover, shows to the
# side what it is about and the parts it holds, each a link. One way in for every page of the section, and nothing else.
AP_MENU = [('apropos', ['apropos#rubrique']),
           ('mission', ['mission#valeurs', 'mission#mission']),
           ('histoire', ['histoire#reperes']),
           ('gouvernance', ['gouvernance#organes', 'gouvernance#assemblee', 'gouvernance#bureau', 'gouvernance#conseil', 'gouvernance#commissions', 'gouvernance#finances', 'gouvernance#textes']),
           ('engagements', ['engagements#qualite', 'engagements#donnees', 'engagements#integrite', 'engagements#neutralite', 'engagements#releve']),
           ('medias', ['medias#presse', 'medias#en-bref', 'medias#nom-logo']),
           ('contact', ['contact#ecrire', 'contact#demandes'])]
AP_UI = {'fr': 'Sur cette page', 'ar': 'في هذه الصفحة', 'en': 'On this page'}
# The president's word comes first, alone, above the section's pages (the president's wish, 1 Jan 2027)
AP_WORD = 'apropos#mot-du-president'
AP_READ = {'fr': 'Lire le mot du président', 'ar': 'قراءة كلمة الرئيس', 'en': 'Read the president’s word'}
# Sub-navigation shown under the page title on every page of the À propos rubric, like McKinsey's About Us
SUBNAV = {'keys': ['apropos', 'mission', 'histoire', 'gouvernance', 'engagements', 'medias', 'contact'],
 'fr': {'aria': 'Pages de la rubrique À propos', 'apropos': 'Vue d’ensemble', 'mission': 'Mission et valeurs', 'histoire': 'Histoire', 'gouvernance': 'Gouvernance', 'engagements': 'Nos engagements', 'medias': 'Médias', 'contact': 'Contact'},
 'ar': {'aria': 'صفحات ركن عن الجمعية', 'apropos': 'نظرة عامة', 'mission': 'الرسالة والقيم', 'histoire': 'التاريخ', 'gouvernance': 'الحكامة', 'engagements': 'التزاماتنا', 'medias': 'الإعلام', 'contact': 'اتصل بنا'},
 'en': {'aria': 'Pages in About us', 'apropos': 'Overview', 'mission': 'Mission and values', 'histoire': 'History', 'gouvernance': 'Governance', 'engagements': 'Our commitments', 'medias': 'Media', 'contact': 'Contact'}}
for _k in ('gouvernance', 'engagements', 'medias', 'histoire', 'contact'):
    PAGE_RUBRIC[_k] = 'apropos'
for _k in JKEYS:
    PAGE_RUBRIC[_k] = 'revue'
from colloque import pages as _colloque_pages, UI as CUI, KEYS as CKEYS, BLURB as CBLURB, SHOW as _CSHOW
if _CSHOW:  # the 2027 conference section, its entry on the Activities page and its own button in the menu
    P.update(_colloque_pages())
    DESC.update(CBLURB)
    for _k in CKEYS:
        PAGE_RUBRIC[_k] = 'colloque'
    for _l, _h2, _p, _more in (
        ('fr', 'Colloque 2027', 'Le colloque de l’AMCIPP se tiendra à Rabat le jeudi 6 mai 2027. Il réunira des évaluations d’impact rigoureuses de politiques et de programmes mis en œuvre au Maroc.', 'Le colloque 2027'),
        ('ar', 'ندوة 2027', 'تنعقد ندوة الجمعية بالرباط يوم الخميس 6 ماي 2027، وتجمع تقييمات صارمة لأثر سياسات وبرامج نُفّذت بالمغرب.', 'ندوة 2027'),
        ('en', 'Conference 2027', 'AMCIPP’s conference will take place in Rabat on Thursday 6 May 2027. It will bring together rigorous impact evaluations of policies and programmes implemented in Morocco.', 'The 2027 conference')):
        P['activites'][_l]['sections'][0] = {'id': 'colloque', 'h2': _h2, 'paras': [_p], 'more': ('colloque', _more)}
    # The conference is no longer inside Activités (the president's wish, 31 Dec 2026): it has its own green button in
    # the bar and in the drawer, right before Adhésion (build.py, header and drawer)
    for _i, _r in enumerate(RUBRICS):
        if _r[0] == 'activites':
            _g = [(g, [x for x in xs if x != 'activites#colloque']) for g, xs in _r[4]]
            RUBRICS[_i] = _r[:4] + (_g, ['commanditaires', 'projets#projets'])

# The same row on the other rubrics that have several pages
SUBNAVS = {'apropos': SUBNAV,
 'domaines': {'keys': ['commissions', 'com-projets', 'com-gouvernance'],   # two groups, cross-cutting first, each opening a second row of its committees
  'groups': {'com-gouvernance': _SECT,
             'com-projets': ['com-projets', 'com-formation', 'com-evenements', 'com-donnees']},
  'fr': {'aria': 'Pages des commissions', 'aria2': 'Commissions de ce groupe', 'commissions': 'Vue d’ensemble', 'com-gouvernance': 'Commissions sectorielles', 'com-projets': 'Commissions transversales',
         'sub': {'com-capital': 'Capital humain', 'com-pauvrete': 'Pauvreté, inégalités et inclusion', 'com-climat': 'Climat et territoires', 'com-secteurs': 'Secteurs productifs',
                 'com-gouvernance': 'Gouvernance', 'com-digital': 'Digitalisation et IA', 'com-donnees': 'Données et données ouvertes', 'com-formation': 'Formation', 'com-projets': 'Projets et partenariats', 'com-evenements': 'Événements et publications'}},
  'ar': {'aria': 'صفحات اللجان', 'aria2': 'لجان هذه المجموعة', 'commissions': 'نظرة عامة', 'com-gouvernance': 'اللجان القطاعية', 'com-projets': 'اللجان الأفقية',
         'sub': {'com-capital': 'الرأسمال البشري', 'com-pauvrete': 'الفقر والفوارق والإدماج', 'com-climat': 'المناخ والتنمية الترابية', 'com-secteurs': 'القطاعات الإنتاجية',
                 'com-gouvernance': 'الحكامة', 'com-digital': 'الرقمنة والذكاء الاصطناعي', 'com-donnees': 'المعطيات والمعطيات المفتوحة', 'com-formation': 'التكوين', 'com-projets': 'المشاريع والشراكات', 'com-evenements': 'التظاهرات والنشر'}},
  'en': {'aria': 'Committee pages', 'aria2': 'Committees in this group', 'commissions': 'Overview', 'com-gouvernance': 'Sectoral committees', 'com-projets': 'Cross-cutting committees',
         'sub': {'com-capital': 'Human capital', 'com-pauvrete': 'Poverty, inequality and inclusion', 'com-climat': 'Climate and territories', 'com-secteurs': 'Productive sectors',
                 'com-gouvernance': 'Governance', 'com-digital': 'Digitalisation and AI', 'com-donnees': 'Data and open data', 'com-formation': 'Training', 'com-projets': 'Projects and partnerships', 'com-evenements': 'Events and publications'}}},
 'revue': {'keys': JKEYS, **{_l: {'aria': JUI[_l]['aria'], **JUI[_l]['nav']} for _l in ('fr', 'ar', 'en')}},
 'activites': {'keys': ['activites', 'commanditaires', 'projets'],
  'fr': {'aria': 'Pages de la rubrique Activités', 'activites': 'Vue d’ensemble', 'commanditaires': 'Évaluations sur commande', 'projets': 'Projets et partenariats'},
  'ar': {'aria': 'صفحات ركن الأنشطة', 'activites': 'نظرة عامة', 'commanditaires': 'التقييمات بطلب', 'projets': 'المشاريع والشراكات'},
  'en': {'aria': 'Pages in Activities', 'activites': 'Overview', 'commanditaires': 'Commissioned evaluations', 'projets': 'Projects and partnerships'}},
 'publications': {'keys': ['publications', 'veille'],
  'fr': {'aria': 'Pages de la rubrique Publications', 'publications': 'Nos publications', 'veille': 'Veille'},
  'ar': {'aria': 'صفحات ركن المنشورات', 'publications': 'منشورات الجمعية', 'veille': 'الرصد'},
  'en': {'aria': 'Pages in Publications', 'publications': 'Our publications', 'veille': 'Evaluation watch'}},
}
if _CSHOW:
    from colloque import NAV as _CNAV, GROUPS as _CGROUPS
    SUBNAVS['colloque'] = {'keys': _CNAV, 'groups': _CGROUPS,
                           **{_l: {'aria': CUI[_l]['aria'], 'aria2': CUI[_l]['aria2'], 'sub': CUI[_l]['sub'], **CUI[_l]['nav']} for _l in ('fr', 'ar', 'en')}}
