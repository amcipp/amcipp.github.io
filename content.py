# AMCIPP site content, French, Arabic and English.
# Every fact here is traced to the association's documents (note, statuts, ri, brief) or to the
# president's own text. A module appears on the site only when its list below has entries.

LANGS = ['fr', 'ar', 'en']
DIR = {'fr': 'ltr', 'ar': 'rtl', 'en': 'ltr'}
CONTACT = 'contact@amcipp.org'
# The association's pages on social networks (given by M. Laarabi, 25 Dec 2026): shown in the footer, the contact block
# and the news page, and named in the home page's Organization data (sameAs).
# LinkedIn is left out until its true address is known: linkedin.com/in/amcipp gives LinkedIn's "page not found"
# (reported 31 Dec 2026). Paste the page's own address between the quotes and the icon returns everywhere.
LINKEDIN = ''
SOCIAL = [x for x in [('linkedin', 'LinkedIn', LINKEDIN), ('facebook', 'Facebook', 'https://www.facebook.com/assoamcipp/')] if x[2]]
FOLLOW = {'fr': ('Suivre l’AMCIPP', 'L’AMCIPP sur {net}'), 'ar': ('تابعوا الجمعية', 'الجمعية على {net}'), 'en': ('Follow AMCIPP', 'AMCIPP on {net}')}

# Page keys and their address in each language (the Arabic pages keep the French addresses).
# Address of the published site, used for link previews and canonical addresses: change it here when the association has its own domain.
SITE_URL = 'https://amcipp.org'
# IndexNow: the site publishes this key as /{key}.txt; after each publication the workflow tells Bing, Yandex,
# Naver, Seznam and Yep which pages exist (indexnow.py). Not a secret: anyone can read it on the site.
INDEXNOW_KEY = '8676453993a905f94ae568132c60b3d7'
# Visitor counting: the GoatCounter account name (the part before .goatcounter.com). Empty = no counter on the site,
# and the privacy page says the site does not measure its audience. Set it only when the account exists.
GOATCOUNTER = 'amcipp'
OG_LOCALE = {'fr': 'fr_FR', 'ar': 'ar_AR', 'en': 'en_GB'}
SHARE_ALT = {'fr': 'Logo de l’AMCIPP', 'ar': 'شعار الجمعية', 'en': 'AMCIPP logo'}

SLUG = {
    'fr': {'home': '', 'apropos': 'a-propos', 'veille': 'veille', 'mission': 'mission', 'histoire': 'histoire', 'contact': 'contact', 'gouvernance': 'gouvernance', 'engagements': 'nos-engagements', 'medias': 'medias', 'commissions': 'commissions', 'activites': 'activites',
           'publications': 'publications', 'ressources': 'ressources-pedagogiques', 'revue': 'revue', 'projets': 'projets',
           'revue-apropos': 'revue/a-propos', 'revue-numeros': 'revue/numeros', 'revue-comite': 'revue/comite-de-redaction', 'revue-auteurs': 'revue/auteurs', 'revue-politiques': 'revue/politiques',
           'commanditaires': 'commanditaires', 'actualites': 'actualites', 'adhesion': 'adhesion',
           'com-pauvrete': 'commissions/pauvrete-inegalites-inclusion',
           'com-secteurs': 'commissions/secteurs-productifs-investissements',
           'com-climat': 'commissions/climat-energie-territoires',
           'com-capital': 'commissions/capital-humain-marche-travail',
           'com-gouvernance': 'commissions/gouvernance-institutions',
           'com-digital': 'commissions/digitalisation-intelligence-artificielle',
           'com-donnees': 'commissions/donnees-donnees-ouvertes',
           'com-formation': 'commissions/formation-developpement-capacites',
           'com-projets': 'commissions/projets-partenariats',
           'com-evenements': 'commissions/evenements-publications-communication',
           'mentions': 'mentions-legales', 'confidentialite': 'confidentialite', 'accessibilite': 'accessibilite'},
    'en': {'home': '', 'apropos': 'about', 'veille': 'evaluation-watch', 'mission': 'mission', 'histoire': 'history', 'contact': 'contact', 'gouvernance': 'governance', 'engagements': 'our-commitments', 'medias': 'media', 'commissions': 'committees', 'activites': 'events',
           'publications': 'publications', 'ressources': 'teaching-resources', 'revue': 'journal', 'projets': 'projects',
           'revue-apropos': 'journal/about', 'revue-numeros': 'journal/issues', 'revue-comite': 'journal/editorial-board', 'revue-auteurs': 'journal/authors', 'revue-politiques': 'journal/policies',
           'commanditaires': 'commissioning', 'actualites': 'news', 'adhesion': 'membership',
           'com-pauvrete': 'committees/poverty-inequality-inclusion',
           'com-secteurs': 'committees/productive-sectors-investment',
           'com-climat': 'committees/climate-energy-territories',
           'com-capital': 'committees/human-capital-labour',
           'com-gouvernance': 'committees/governance-institutions',
           'com-digital': 'committees/digitalisation-artificial-intelligence',
           'com-donnees': 'committees/data-open-data',
           'com-formation': 'committees/training-capacity-development',
           'com-projets': 'committees/projects-partnerships',
           'com-evenements': 'committees/events-publications-communication',
           'mentions': 'legal-notice', 'confidentialite': 'privacy', 'accessibilite': 'accessibility'},
}
import colloque as _COL
if _COL.SHOW:  # the 2027 conference section (colloque.py): its thirteen pages
    SLUG['fr'].update(_COL.SLUGS['fr'])
    SLUG['en'].update(_COL.SLUGS['en'])
SLUG['ar'] = dict(SLUG['fr'])

# The menu (top bar and drawer) is pages.RUBRICS.

MONTHS = {
    'fr': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'],
    'ar': ['يناير', 'فبراير', 'مارس', 'أبريل', 'ماي', 'يونيو', 'يوليوز', 'غشت', 'شتنبر', 'أكتوبر', 'نونبر', 'دجنبر'],
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
}

T = {}

T['fr'] = {
    'site': 'AMCIPP',
    'fullname': 'Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement',
    'home_title': 'AMCIPP, Association marocaine des chercheurs en évaluation d’impact des politiques et programmes de développement',
    'home_desc': 'L’AMCIPP réunit des chercheurs de plusieurs universités marocaines qui mesurent l’effet des politiques et des programmes de développement.',
    'skip': 'Aller au contenu',
    'veille_h': 'La veille', 'veille_all': 'Toute la veille', 'veille_updated': 'Mise à jour le', 'source_link': 'Source', 'text_link': 'Le texte',
    'search': 'Rechercher', 'search_label': 'Rechercher sur le site', 'search_none': 'Aucun résultat.', 'close': 'Fermer', 'section_all': 'Toute la rubrique',
    'logo_alt': 'AMCIPP, accueil',
    'nav_label': 'Rubriques',
    'menu': 'Menu',
    'join': 'Adhérer',
    'lang_names': {'fr': 'Français', 'ar': 'العربية', 'en': 'English'},
    'nav': {'apropos': 'À propos', 'mission': 'Mission', 'commissions': 'Commissions', 'activites': 'Activités', 'publications': 'Publications',
            'revue': 'Revue', 'projets': 'Projets', 'commanditaires': 'Commanditaires', 'actualites': 'Actualités'},
    'hero': {'title': 'Que changent vraiment les politiques publiques ?',
             'dek': 'L’AMCIPP réunit des chercheurs de plusieurs universités marocaines qui mesurent l’effet des politiques et des programmes de développement.',
             'link': 'Notre mission', 'href': 'mission', 'about': 'En savoir plus sur nous',
             'fork': {'prog': 'le programme', 'with': 'avec', 'without': 'sans', 'impact': 'l’impact', 'cmp': 'groupe de comparaison',
                      'cap': 'L’impact d’un programme est l’écart entre ce que l’on observe avec lui et ce qui se serait passé sans lui.'}},
    # À la une: full-width photographs, each with its news item over it (NEWS 'img'); alt text kept to what he said
    'une': {'label': 'À la une', 'prev': 'Actualité précédente', 'next': 'Actualité suivante', 'stop': 'Arrêter le défilement',
            'play': 'Lancer le défilement', 'go': 'Aller à l’actualité', 'of': 'sur',
            'alt': {'group': 'Photo de groupe de l’AMCIPP', 'meeting': 'Réunion de l’AMCIPP autour d’une table', 'journal': 'Couverture de la revue Applied Economics and Policy Evaluation Review'}},
    # the home page's opening, once a session: the board drawing, then the values
    'intro': {'label': 'Introduction', 'skip': 'Passer', 'values': 'Nos valeurs',
              'lines': ['Que changent vraiment les politiques publiques ?', 'Ce qui se serait passé sans elles ne se voit pas.',
                        'L’écart entre les deux est leur impact.'],
              'words': ['Rigueur', 'Indépendance', 'Respect', 'Équité']},
    'featured_h': 'Travailler avec l’AMCIPP',
    'featured': [
        {'title': 'Confier une évaluation d’impact à l’AMCIPP',
         'dek': 'Un ministère, une collectivité territoriale ou un bailleur de fonds peut commander une évaluation. Le règlement intérieur en fixe les règles d’indépendance et de publication.',
         'href': 'commanditaires',
         'quote': '« Les conclusions et les recommandations relèvent de la seule responsabilité de l’équipe d’évaluation. »',
         'cite': 'Règlement intérieur, article 46'},
        {'title': 'Devenir membre de l’AMCIPP',
         'dek': 'L’adhésion est ouverte aux chercheurs et aux praticiens de l’évaluation, sur dossier examiné par le bureau.',
         'href': 'adhesion', 'list': ['Chercheurs et praticiens de l’évaluation', 'Une demande avec une pièce d’identité et un CV court', 'La réponse du bureau sous soixante jours']},
    ],
    'assoc_h': 'L’association',
    'assoc': [
        {'eyebrow': 'Mission et valeurs', 'title': 'Des évaluations au service du bien commun',
         'dek': 'Fondée en 2025 par une quarantaine de chercheurs, l’association défend une évaluation rigoureuse et indépendante.', 'href': 'mission'},
        {'eyebrow': 'Commissions', 'title': 'Du marché du travail à l’intelligence artificielle',
         'dek': 'Six commissions sectorielles portent les travaux, en lien avec quatre commissions transversales.', 'href': 'commissions'},
    ],
    'news_h': 'Actualités', 'news_all': 'Toutes les actualités',
    'agenda_h': 'Agenda',
    'letter_h': 'Lettre d’information',
    'letter_intro': 'Les appels à contributions et les publications de l’AMCIPP, par courriel.',
    'letter_email': 'Adresse électronique',
    'letter_consent': 'J’accepte que l’AMCIPP utilise mon adresse pour m’envoyer sa lettre d’information. Je peux me désinscrire à tout moment.',
    'letter_privacy': 'Confidentialité',
    'letter_btn': 'S’inscrire',
    'letter_ok': 'Merci. Votre inscription est enregistrée.',
    'letter_err_email': 'Indiquez une adresse électronique valide.',
    'letter_err_consent': 'Cochez la case de consentement pour vous inscrire.',
    'letter_fallback': 'L’inscription en ligne n’est pas encore active. Écrivez à',
    'letter_subject': 'Inscription à la lettre d’information',
    'footer': {'city': 'Rabat, Maroc',
               'cols': [('L’association', ['apropos', 'mission', 'gouvernance', 'commissions', 'adhesion', 'medias']),
                        ('Travaux', ['publications', 'ressources', 'revue', 'projets']),
                        ('Rendez-vous', ['activites', 'actualites', 'veille']),
                        ('Confier une évaluation', ['commanditaires', 'contact'])],
               'legal': ['mentions', 'confidentialite', 'accessibilite']},
    'page': {
        'mission': ('Mission et valeurs', 'Mission et valeurs', ''),
        'commissions': ('Commissions', 'Les commissions', 'Six commissions sectorielles portent les travaux, en lien avec quatre commissions transversales.'),
        'activites': ('Activités', 'Activités', 'Le colloque national et les rendez-vous scientifiques de l’association.'),
        'publications': ('Publications', 'Publications de l’AMCIPP', ''),
        'revue': ('Revue', 'Applied Economics and Policy Evaluation Review', 'La revue scientifique de l’AMCIPP prépare son premier numéro.'),
        'projets': ('Projets', 'Projets et partenariats', ''),
        'commanditaires': ('Espace commanditaires', 'Confier une évaluation d’impact à l’AMCIPP', ''),
        'actualites': ('Actualités', 'Actualités', ''),
        'adhesion': ('Adhésion', 'Devenir membre de l’AMCIPP', 'L’adhésion est ouverte aux chercheurs et aux praticiens de l’évaluation, sur dossier examiné par le bureau.'),
        'mentions': ('Informations légales', 'Mentions légales', ''),
        'confidentialite': ('Informations légales', 'Confidentialité', ''),
        'accessibilite': ('Informations légales', 'Accessibilité', ''),
        'contact': ('Contact', 'Contact', ''),
    },
    'draft': 'Aperçu de travail : cette page sera rédigée au cours des prochaines sessions.',
    'review': 'Texte proposé, à valider par le bureau avant la mise en ligne.',
    'mission_text': [
        'L’AMCIPP répond à la demande croissante d’évaluation rigoureuse des politiques publiques, née de la constitutionnalisation du principe d’évaluation et des recommandations du Nouveau Modèle de Développement en faveur de l’évaluation et de l’expérimentation. Elle prolonge également l’effort des universités marocaines qui ont développé des formations et des programmes de recherche spécialisés en économie du développement et en analyse causale.',
        'Sa mission est de promouvoir et de valoriser la recherche en économie du développement et en évaluation d’impact, de diffuser la culture des politiques fondées sur les preuves et de renforcer les capacités nationales à travers la recherche, les études d’évaluation, la formation, l’expertise, la publication, l’organisation de manifestations scientifiques et le dialogue entre chercheurs, décideurs publics et praticiens.',
    ],
    'nf_title': 'Page introuvable',
    'nf_text': 'L’adresse demandée n’existe pas ou a changé.',
    'nf_home': 'Revenir à l’accueil',
}

T['ar'] = {
    'site': 'AMCIPP',
    'fullname': 'الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية',
    'home_title': 'AMCIPP، الجمعية المغربية للباحثين في تقييم آثار السياسات وبرامج التنمية',
    'home_desc': 'تجمع الجمعية باحثين من عدة جامعات مغربية يقيسون أثر السياسات وبرامج التنمية.',
    'skip': 'الانتقال إلى المحتوى',
    'veille_h': 'الرصد', 'veille_all': 'الرصد كاملًا', 'veille_updated': 'آخر تحيين', 'source_link': 'المصدر', 'text_link': 'النص',
    'search': 'بحث', 'search_label': 'البحث في الموقع', 'search_none': 'لا توجد نتائج.', 'close': 'إغلاق', 'section_all': 'القسم كاملًا',
    'logo_alt': 'AMCIPP، الصفحة الرئيسية',
    'nav_label': 'الأقسام',
    'menu': 'القائمة',
    'join': 'انخرط',
    'lang_names': {'fr': 'Français', 'ar': 'العربية', 'en': 'English'},
    'nav': {'apropos': 'عن الجمعية', 'mission': 'الرسالة', 'commissions': 'اللجان', 'activites': 'الأنشطة', 'publications': 'المنشورات',
            'revue': 'المجلة', 'projets': 'المشاريع', 'commanditaires': 'طلب تقييم', 'actualites': 'المستجدات'},
    'hero': {'title': 'ما الذي تغيّره السياسات العمومية فعلًا؟',
             'dek': 'تجمع الجمعية باحثين من عدة جامعات مغربية يقيسون أثر السياسات وبرامج التنمية.',
             'link': 'رسالتنا', 'href': 'mission', 'about': 'تعرّف على الجمعية',
             'fork': {'prog': 'البرنامج', 'with': 'مع', 'without': 'بدون', 'impact': 'الأثر', 'cmp': 'مجموعة المقارنة',
                      'cap': 'أثر البرنامج هو الفرق بين ما نلاحظه بوجوده وما كان سيحدث بدونه.'}},
    'une': {'label': 'في الواجهة', 'prev': 'الخبر السابق', 'next': 'الخبر التالي', 'stop': 'إيقاف التمرير',
            'play': 'تشغيل التمرير', 'go': 'الانتقال إلى الخبر', 'of': 'من',
            'alt': {'group': 'صورة جماعية للجمعية', 'meeting': 'اجتماع للجمعية حول طاولة', 'journal': 'غلاف مجلة Applied Economics and Policy Evaluation Review'}},
    'intro': {'label': 'مقدمة', 'skip': 'تخطّي', 'values': 'قيمنا',
              'lines': ['ما الذي تغيّره السياسات العمومية فعلًا؟', 'ما كان سيحدث بدونها لا يُرى.', 'والفرق بين المسارين هو أثرها.'],
              'words': ['الصرامة', 'الاستقلالية', 'الاحترام', 'الإنصاف']},
    'featured_h': 'العمل مع الجمعية',
    'featured': [
        {'title': 'تكليف الجمعية بتقييم الأثر',
         'dek': 'يمكن لوزارة أو جماعة ترابية أو جهة مانحة أن تطلب إنجاز تقييم. ويحدد النظام الداخلي قواعد الاستقلالية والنشر.',
         'href': 'commanditaires',
         'quote': 'تقع الاستنتاجات والتوصيات على المسؤولية الحصرية لفريق التقييم.',
         'cite': 'النظام الداخلي، المادة 46'},
        {'title': 'الانخراط في الجمعية',
         'dek': 'الانخراط مفتوح للباحثين وممارسي التقييم، بناءً على ملف يدرسه المكتب المسير.',
         'href': 'adhesion', 'list': ['الباحثون والممارسون في مجال التقييم', 'طلب مرفق بوثيقة هوية وسيرة ذاتية مختصرة', 'يبتّ المكتب في الطلب داخل ستين يومًا']},
    ],
    'assoc_h': 'الجمعية',
    'assoc': [
        {'eyebrow': 'الرسالة والقيم', 'title': 'تقييمات في خدمة الصالح العام',
         'dek': 'أسّسها نحو أربعين باحثًا سنة 2025، وهي تعمل من أجل تقييم صارم ومستقل.', 'href': 'mission'},
        {'eyebrow': 'اللجان', 'title': 'من سوق الشغل إلى الذكاء الاصطناعي',
         'dek': 'تتولى ست لجان قطاعية أعمال الجمعية، بتنسيق مع أربع لجان أفقية.', 'href': 'commissions'},
    ],
    'news_h': 'المستجدات', 'news_all': 'كل المستجدات',
    'agenda_h': 'المواعيد',
    'letter_h': 'النشرة الإخبارية',
    'letter_intro': 'دعوات المساهمة ومنشورات الجمعية، عبر البريد الإلكتروني.',
    'letter_email': 'البريد الإلكتروني',
    'letter_consent': 'أوافق على أن تستعمل الجمعية عنواني لإرسال نشرتها الإخبارية، ويمكنني إلغاء الاشتراك في أي وقت.',
    'letter_privacy': 'حماية المعطيات',
    'letter_btn': 'اشتراك',
    'letter_ok': 'شكرًا، تم تسجيل اشتراكك.',
    'letter_err_email': 'أدخل عنوان بريد إلكتروني صحيحًا.',
    'letter_err_consent': 'ضع علامة في خانة الموافقة لإتمام الاشتراك.',
    'letter_fallback': 'الاشتراك عبر الموقع غير مفعّل بعد. راسلنا على',
    'letter_subject': 'الاشتراك في النشرة الإخبارية',
    'footer': {'city': 'الرباط، المغرب',
               'cols': [('الجمعية', ['apropos', 'mission', 'gouvernance', 'commissions', 'adhesion', 'medias']),
                        ('الأعمال', ['publications', 'ressources', 'revue', 'projets']),
                        ('المواعيد', ['activites', 'actualites', 'veille']),
                        ('طلب تقييم', ['commanditaires', 'contact'])],
               'legal': ['mentions', 'confidentialite', 'accessibilite']},
    'page': {
        'mission': ('الرسالة والقيم', 'الرسالة والقيم', ''),
        'commissions': ('اللجان', 'لجان الجمعية', 'تتولى ست لجان قطاعية أعمال الجمعية، بتنسيق مع أربع لجان أفقية.'),
        'activites': ('الأنشطة', 'الأنشطة', 'الندوة الوطنية والمواعيد العلمية للجمعية.'),
        'publications': ('المنشورات', 'منشورات الجمعية', ''),
        'revue': ('المجلة', 'Applied Economics and Policy Evaluation Review', 'المجلة العلمية للجمعية تُعدّ عددها الأول.'),
        'projets': ('المشاريع', 'المشاريع والشراكات', ''),
        'commanditaires': ('طلب تقييم', 'تكليف الجمعية بتقييم الأثر', ''),
        'actualites': ('المستجدات', 'المستجدات', ''),
        'adhesion': ('الانخراط', 'الانخراط في الجمعية', 'الانخراط مفتوح للباحثين وممارسي التقييم، بناءً على ملف يدرسه المكتب المسير.'),
        'mentions': ('معلومات قانونية', 'البيانات القانونية', ''),
        'confidentialite': ('معلومات قانونية', 'حماية المعطيات الشخصية', ''),
        'accessibilite': ('معلومات قانونية', 'إمكانية الولوج', ''),
        'contact': ('اتصل بنا', 'اتصل بنا', ''),
    },
    'draft': 'معاينة عمل: سيُكتب محتوى هذه الصفحة خلال الجلسات المقبلة.',
    'review': 'نص مقترح، يصادق عليه المكتب قبل النشر.',
    'mission_text': [
        'تستجيب الجمعية للطلب المتزايد على التقييم الصارم للسياسات العمومية، وهو طلب نشأ عن دسترة مبدأ التقييم وعن توصيات النموذج التنموي الجديد الداعية إلى التقييم والتجريب. وتواصل الجمعية أيضًا جهود الجامعات المغربية التي طوّرت تكوينات وبرامج بحث متخصصة في اقتصاد التنمية والتحليل السببي.',
        'تتمثل رسالتها في النهوض بالبحث في اقتصاد التنمية وتقييم الأثر وتثمينه، ونشر ثقافة السياسات المبنية على الأدلة، وتعزيز القدرات الوطنية عبر البحث ودراسات التقييم والتكوين والخبرة والنشر وتنظيم التظاهرات العلمية والحوار بين الباحثين وصنّاع القرار العمومي والممارسين.',
    ],
    'nf_title': 'الصفحة غير موجودة',
    'nf_text': 'العنوان المطلوب غير موجود أو تغيّر.',
    'nf_home': 'العودة إلى الصفحة الرئيسية',
}

T['en'] = {
    'site': 'AMCIPP',
    'fullname': 'Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes',
    'home_title': 'AMCIPP, Moroccan Association of Researchers in Impact Evaluation of Development Policies and Programmes',
    'home_desc': 'AMCIPP brings together researchers from several Moroccan universities who measure the effects of public policies and development programmes.',
    'skip': 'Skip to content',
    'veille_h': 'Evaluation watch', 'veille_all': 'See the full watch', 'veille_updated': 'Updated', 'source_link': 'Source', 'text_link': 'The text',
    'search': 'Search', 'search_label': 'Search the site', 'search_none': 'No results.', 'close': 'Close', 'section_all': 'The whole section',
    'logo_alt': 'AMCIPP, home',
    'nav_label': 'Sections',
    'menu': 'Menu',
    'join': 'Join',
    'lang_names': {'fr': 'Français', 'ar': 'العربية', 'en': 'English'},
    'nav': {'apropos': 'About us', 'mission': 'Mission', 'commissions': 'Committees', 'activites': 'Events', 'publications': 'Publications',
            'revue': 'Journal', 'projets': 'Projects', 'commanditaires': 'Commissioning', 'actualites': 'News'},
    'hero': {'title': 'What do public policies really change?',
             'dek': 'AMCIPP brings together researchers from several Moroccan universities who measure the effects of public policies and development programmes.',
             'link': 'Our mission', 'href': 'mission', 'about': 'Learn more about us',
             'fork': {'prog': 'the programme', 'with': 'with', 'without': 'without', 'impact': 'impact', 'cmp': 'comparison group',
                      'cap': 'A programme’s impact is the gap between what we observe with it and what would have happened without it.'}},
    'une': {'label': 'Featured', 'prev': 'Previous story', 'next': 'Next story', 'stop': 'Stop the slideshow',
            'play': 'Play the slideshow', 'go': 'Go to story', 'of': 'of',
            'alt': {'group': 'AMCIPP group photo', 'meeting': 'AMCIPP meeting around a table', 'journal': 'Cover of Applied Economics and Policy Evaluation Review'}},
    'intro': {'label': 'Introduction', 'skip': 'Skip', 'values': 'Our values',
              'lines': ['What do public policies really change?', 'What would have happened without them cannot be seen.',
                        'The gap between the two is their impact.'],
              'words': ['Rigour', 'Independence', 'Respect', 'Equity']},
    'featured_h': 'Working with AMCIPP',
    'featured': [
        {'title': 'Commission an impact evaluation from AMCIPP',
         'dek': 'A ministry, a local authority or a funder can commission an evaluation. The association’s internal rules set out how independence and publication work.',
         'href': 'commanditaires',
         'quote': 'Conclusions and recommendations are the sole responsibility of the evaluation team.',
         'cite': 'Internal rules, article 46'},
        {'title': 'Become a member of AMCIPP',
         'dek': 'Membership is open to researchers and evaluation practitioners, on an application reviewed by the executive board.',
         'href': 'adhesion', 'list': ['Researchers and evaluation practitioners', 'An application with an identity document and a short CV', 'The executive board’s answer within sixty days']},
    ],
    'assoc_h': 'The association',
    'assoc': [
        {'eyebrow': 'Mission and values', 'title': 'Evaluations that serve the public good',
         'dek': 'Founded in 2025 by some forty researchers, the association stands for rigorous and independent evaluation.', 'href': 'mission'},
        {'eyebrow': 'Committees', 'title': 'From the labour market to artificial intelligence',
         'dek': 'Six sectoral committees carry the work, in coordination with four cross-cutting committees.', 'href': 'commissions'},
    ],
    'news_h': 'News', 'news_all': 'All news',
    'agenda_h': 'Events',
    'letter_h': 'Newsletter',
    'letter_intro': 'Calls for papers and publications from AMCIPP, by email.',
    'letter_email': 'Email address',
    'letter_consent': 'I agree that AMCIPP may use my address to send me its newsletter. I can unsubscribe at any time.',
    'letter_privacy': 'Privacy',
    'letter_btn': 'Subscribe',
    'letter_ok': 'Thank you. Your subscription is recorded.',
    'letter_err_email': 'Enter a valid email address.',
    'letter_err_consent': 'Tick the consent box to subscribe.',
    'letter_fallback': 'Online subscription is not active yet. Write to',
    'letter_subject': 'Newsletter subscription',
    'footer': {'city': 'Rabat, Morocco',
               'cols': [('The association', ['apropos', 'mission', 'gouvernance', 'commissions', 'adhesion', 'medias']),
                        ('Work', ['publications', 'ressources', 'revue', 'projets']),
                        ('Events', ['activites', 'actualites', 'veille']),
                        ('Commissioning', ['commanditaires', 'contact'])],
               'legal': ['mentions', 'confidentialite', 'accessibilite']},
    'page': {
        'mission': ('Mission and values', 'Mission and values', ''),
        'commissions': ('Committees', 'Committees', 'Six sectoral committees carry the work, in coordination with four cross-cutting committees.'),
        'activites': ('Events', 'Events', 'The national conference and the association’s scientific meetings.'),
        'publications': ('Publications', 'AMCIPP publications', ''),
        'revue': ('Journal', 'Applied Economics and Policy Evaluation Review', 'AMCIPP’s scientific journal is preparing its first issue.'),
        'projets': ('Projects', 'Projects and partnerships', ''),
        'commanditaires': ('Commissioning', 'Commission an impact evaluation from AMCIPP', ''),
        'actualites': ('News', 'News', ''),
        'adhesion': ('Membership', 'Become a member of AMCIPP', 'Membership is open to researchers and evaluation practitioners, on an application reviewed by the executive board.'),
        'mentions': ('Legal information', 'Legal notice', ''),
        'confidentialite': ('Legal information', 'Privacy', ''),
        'accessibilite': ('Legal information', 'Accessibility', ''),
        'contact': ('Contact', 'Contact', ''),
    },
    'draft': 'Work in progress: this page will be written in the coming sessions.',
    'review': 'Proposed text, to be approved by the executive board before going live.',
    'mission_text': [
        'AMCIPP responds to the growing demand for rigorous evaluation of public policies, a demand that arose from the constitutional recognition of the principle of evaluation and from the recommendations of the New Development Model in favour of evaluation and experimentation. It also builds on the work of Moroccan universities that have developed specialised training and research programmes in development economics and causal analysis.',
        'Its mission is to promote and advance research in development economics and impact evaluation, to spread a culture of evidence-based policy and to strengthen national capacity through research, evaluation studies, training, expert advice, publication, the organisation of scientific events and dialogue between researchers, public decision-makers and practitioners.',
    ],
    'nf_title': 'Page not found',
    'nf_text': 'The address you requested does not exist or has changed.',
    'nf_home': 'Back to the home page',
}

# Footer link labels that are not section pages.
EXTRA_LABEL = {
    'fr': {'veille': 'Veille', '#lettre': 'Lettre d’information', 'contact': 'Contact', 'adhesion': 'Adhésion', 'revue': 'Revue scientifique', 'actualites': 'Toutes les actualités',
           'mentions': 'Mentions légales', 'confidentialite': 'Confidentialité', 'accessibilite': 'Accessibilité'},
    'ar': {'veille': 'الرصد', '#lettre': 'النشرة الإخبارية', 'contact': 'اتصل بنا', 'adhesion': 'الانخراط', 'revue': 'المجلة العلمية', 'actualites': 'كل المستجدات',
           'mentions': 'البيانات القانونية', 'confidentialite': 'حماية المعطيات', 'accessibilite': 'إمكانية الولوج'},
    'en': {'veille': 'Evaluation watch', '#lettre': 'Newsletter', 'contact': 'Contact', 'adhesion': 'Membership', 'revue': 'Scientific journal', 'actualites': 'All news',
           'mentions': 'Legal notice', 'confidentialite': 'Privacy', 'accessibilite': 'Accessibility'},
}
if _COL.SHOW:
    for _l in ('fr', 'ar', 'en'):
        EXTRA_LABEL[_l]['colloque'] = {'fr': 'Colloque 2027', 'ar': 'ندوة 2027', 'en': 'Conference 2027'}[_l]

# Dated news. The home shows the two most recent. Newest first after sorting.
# The RI's adoption on 28 Nov 2026 and the statutes' amendment on 14 May 2026 were confirmed by M. Laarabi on 18 Dec 2026.
NEWS = [
    # Name settled by consensus in December 2026 (M. Laarabi, 25 Dec 2026); the cover is the site's own (tools/make_cover.py),
    # chosen instead of the AI-made cover sent on 24 Dec, which carried an ISSN the journal does not have. Opens the journal.
    {'date': '2026-12-25', 'slug': 'revue-nom', 'img': 'journal', 'href': 'revue',
     'fr': ('Revue', 'La revue de l’AMCIPP a trouvé son nom',
            'Elle paraîtra sous le titre <i lang="en">Applied Economics and Policy Evaluation Review</i>. Son premier numéro est en préparation.'),
     'ar': ('المجلة', 'مجلة الجمعية تستقر على اسمها',
            'ستصدر تحت عنوان <i lang="en" dir="ltr">Applied Economics and Policy Evaluation Review</i>، وعددها الأول قيد الإعداد.'),
     'en': ('Journal', 'AMCIPP’s journal has found its name',
            'It will appear as <i>Applied Economics and Policy Evaluation Review</i>. Its first issue is in preparation.')},
    {'date': '2026-11-28', 'slug': 'reglement-interieur', 'img': 'meeting',
     'fr': ('Règlement intérieur', 'Le bureau adopte le règlement intérieur',
            'Le texte organise l’adhésion, la gouvernance, la conduite des projets d’évaluation et la déontologie de l’association.'),
     'ar': ('النظام الداخلي', 'المكتب يصادق على النظام الداخلي',
            'ينظم النص الانخراط والحكامة وتدبير مشاريع التقييم وأخلاقيات العمل داخل الجمعية.'),
     'en': ('Internal rules', 'The executive board adopts the internal rules',
            'The text governs membership, governance, the conduct of evaluation projects and professional ethics within the association.')},
    {'date': '2025-09-03', 'slug': 'assemblee-constitutive', 'img': 'group',
     'fr': ('Fondation', 'Assemblée générale constitutive à Rabat',
            'Une quarantaine de chercheurs de plusieurs universités marocaines fondent l’AMCIPP et adoptent ses statuts.'),
     'ar': ('التأسيس', 'الجمع العام التأسيسي بالرباط',
            'نحو أربعين باحثًا من عدة جامعات مغربية يؤسسون الجمعية ويصادقون على قانونها الأساسي.'),
     'en': ('Founding', 'Constituent general assembly in Rabat',
            'Some forty researchers from several Moroccan universities found AMCIPP and adopt its statutes.')},
]

# The À la une strip that opens the home page: news items with a photograph, in this order (the founding group
# first, as he asked). The meeting photo stands for the bureau's adoption of the internal rules until he says otherwise.
UNE = ['assemblee-constitutive', 'reglement-interieur', 'revue-nom']

# Upcoming events. 'when' is shown as written until exact dates exist; 'deadline' (YYYY-MM-DD) turns on the countdown.
# The agenda section and its menu link appear only when this list holds an event. An entry looks like:
# {'when': {'fr': '12 mai 2027', 'ar': '12 ماي 2027', 'en': '12 May 2027'}, 'deadline': '2027-05-12', 'href': 'activites#colloque',
#  'fr': (category, title, one line), 'ar': (...), 'en': (...)}
EVENTS = []

# The newsletter form, its menu and footer links and its privacy item return when this is True:
# set it only once the sending service (Brevo) and the CNDP declaration are in place.
if _COL.SHOW:  # the call for papers opens the À la une strip, on the conference picture, and the footer names the conference
    NEWS.insert(0, {'date': _COL.ANNOUNCED, 'slug': 'colloque-2027-appel', 'img': 'colloque', 'href': 'colloque',
     'fr': ('Colloque 2027', 'Appel à contributions : colloque de l’AMCIPP à Rabat, le jeudi 6 mai 2027',
            'Les résumés étendus sont attendus au plus tard le lundi 8 février 2027. Les meilleures contributions seront publiées.'),
     'ar': ('ندوة 2027', 'دعوة للمساهمة في ندوة الجمعية بالرباط يوم الخميس 6 ماي 2027',
            'آخر أجل لتقديم الملخصات الموسعة هو يوم الاثنين 8 فبراير 2027، وستُنشر أفضل المساهمات.'),
     'en': ('Conference 2027', 'Call for papers: AMCIPP’s conference in Rabat on Thursday 6 May 2027',
            'Extended abstracts are due by Monday 8 February 2027. The best contributions will be published.')})
    UNE.insert(0, 'colloque-2027-appel')
    for _l in ('fr', 'ar', 'en'):
        T[_l]['une']['alt']['colloque'] = _COL.HERO['alt'][_l]
        _cols = T[_l]['footer']['cols']
        _cols[2] = (_cols[2][0], ['colloque'] + _cols[2][1])

NEWSLETTER = False

# Modules that stay off the home page until they have real content.
PUBLICATIONS = []      # Cahiers AMCIPP, once published
PARTNERS = []          # logos supplied and cleared for use
PRESIDENT_WORD = None  # the president's text, once approved
