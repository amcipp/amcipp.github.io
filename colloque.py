# The association's 2027 conference: its own pages inside the site (masthead, sub-navigation, call, submission,
# registration, programme, committees), drawn from the call adopted by the coordination ("Appel à contributions
# AMCIPP avec comités") with the fixes listed in the colloque plan, and from M. Laarabi's message of 30 Dec 2026
# (spelling of his name, five members from UIR on the scientific committee).
# Not yet set, and shown as "to be announced" until they are: the venue, the keynote speakers, the partners, the
# registration dates and conditions. Set PLATFORM once the conference space on Sciencesconf is validated, and MAIL
# once colloque@amcipp.org exists (until then the association's contact address is shown).
import datetime, os

# The section stays out of the built site until LIVE is True, so that no other publication can put it online by
# accident. AMCIPP_COLLOQUE_PREVIEW=1 builds it for local review only.
LIVE = False
SHOW = LIVE or os.environ.get('AMCIPP_COLLOQUE_PREVIEW') == '1'

PLATFORM = ''          # https://<short name>.sciencesconf.org once validated by the CCSD
MAIL = 'colloque@amcipp.org'  # forwarding address, created in Porkbun (M. Laarabi, 30 Dec 2026)
LAUNCH = '2027-01-04'  # the call goes out on this day
DAY = '2027-05-06'     # the conference
DATES = [  # (date, what happens), in the call's order
 ('2027-02-08', {'fr': 'Date limite de soumission des résumés étendus', 'ar': 'آخر أجل لتقديم الملخصات الموسعة', 'en': 'Deadline for extended abstracts'}),
 ('2027-02-22', {'fr': 'Notification des décisions aux auteurs', 'ar': 'إخطار المؤلفين بالقرارات', 'en': 'Decisions sent to authors'}),
 ('2027-04-12', {'fr': 'Date limite d’envoi des textes complets', 'ar': 'آخر أجل لإرسال النصوص الكاملة', 'en': 'Deadline for full papers'}),
 ('2027-04-26', {'fr': 'Publication du programme définitif', 'ar': 'نشر البرنامج النهائي', 'en': 'Final programme published'}),
 ('2027-05-06', {'fr': 'Tenue du colloque à Rabat', 'ar': 'انعقاد الندوة بالرباط', 'en': 'Conference in Rabat'}),
]

from journal import NAME as JNAME
_N = f'<i lang="en">{JNAME}</i>'
_NA = f'<i lang="en" dir="ltr">{JNAME}</i>'

def _c(text):
    """A citation or a Latin-script name inside Arabic text, kept left to right."""
    return f'<span dir="ltr" lang="en">{text}</span>'

# The home's picture, across the whole banner: a photomontage of two Pexels photographs (licence: free use, editing
# allowed, no attribution required; not credited on the page, at the bureau's wish), built by hero_scripts/montage.py
# with classical editing only. Sources: Adam Boudari, pexels.com/photo/36733012 (the mausoleum);
# HamZa Nouasria, pexels.com/photo/8141163 (the road). 'wide' fills the banner from 720 px, 'tall' on phones;
# 'sober' is the same picture blurred and darkened, shown under the text ('sober_long' continues below the picture,
# for screens under 1024 px where the text sits under it). None: a plain dark band.
HERO = {
 'wide': {'srcset': [('colloque-rabat-wide-1600.jpg', 1600), ('colloque-rabat-wide-2880.jpg', 2880)], 'w': 2880, 'h': 1516,
          'sober': ('colloque-rabat-wide-sober-1600.jpg', 1600, 842), 'sober_long': ('colloque-rabat-wide-sober-long-1200.jpg', 1200, 1893)},
 'tall': {'srcset': [('colloque-rabat-720.jpg', 720), ('colloque-rabat-1240.jpg', 1240)], 'w': 1240, 'h': 1618,
          'sober_long': ('colloque-rabat-sober-long-720.jpg', 720, 2726)},
 'alt': {
  'fr': 'Photomontage nocturne de Rabat : le mausolée Mohammed V et les colonnes de l’esplanade Hassan, au-dessus d’une route où les phares des voitures tracent des lignes de lumière jusqu’à un tunnel',
  'ar': 'تركيب فوتوغرافي ليلي للرباط: ضريح محمد الخامس وأعمدة ساحة حسان فوق طريق ترسم فيه أضواء السيارات خطوطًا من النور حتى مدخل نفق',
  'en': 'Night photomontage of Rabat: the Mausoleum of Mohammed V and the columns of the Hassan esplanade above a road where car lights draw lines of light into a tunnel'},
}

# The conference mark (hero_scripts/logo_A_engraved.py): the association's symbol and its Montserrat lettering, AMCIPP
# 2027 on one line, with impact-evaluation formulas and two small graphics engraved faintly in the white. White version,
# for the dark banner, as transparent PNG copies of the vector master.
LOGO = {'srcset': [('colloque-logo-485.png', 485), ('colloque-logo-970.png', 970), ('colloque-logo-1455.png', 1455)], 'w': 485, 'h': 80}

SHORT = {'fr': 'Colloque AMCIPP 2027', 'ar': 'ندوة الجمعية 2027', 'en': 'AMCIPP Conference 2027'}
TITLE = {
 'fr': 'De la demande à la visibilité de l’offre d’évaluation d’impact : les méthodes quantitatives au service des politiques de développement fondées sur les preuves au Maroc',
 'ar': 'من الطلب إلى إبراز العرض في مجال تقييم الأثر: المناهج الكمية في خدمة سياسات التنمية المبنية على الأدلة بالمغرب',
 'en': 'From Demand to a Visible Supply of Impact Evaluation: Quantitative Methods for Evidence-Based Development Policy in Morocco'}
PLACE = {'fr': 'Rabat', 'ar': 'الرباط', 'en': 'Rabat'}
WEEKDAY = {'fr': ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche'],
           'ar': ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد'],
           'en': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']}

def day(lang, iso, fmt_date):
    """'lundi 8 février 2027', 'الاثنين 8 فبراير 2027', 'Monday 8 February 2027'."""
    return f'{WEEKDAY[lang][datetime.date.fromisoformat(iso).weekday()]} ' + fmt_date(lang, iso).replace(' ', '\u00a0', 1)  # never break between day and month

def status(lang, today, fmt_date):
    """The line under the masthead, which follows the calendar by itself (the site is rebuilt every day)."""
    d = lambda i: day(lang, DATES[i][0], fmt_date)
    s = today.isoformat()
    lines = {
     'fr': [('Appel à contributions ouvert à partir du ' + day(lang, LAUNCH, fmt_date)), f'Appel à contributions ouvert jusqu’au {d(0)}',
            f'Propositions en cours d’évaluation, décisions le {d(1)}', f'Textes complets attendus au plus tard le {d(2)}',
            f'Publication du programme le {d(3)}', f'Colloque le {d(4)} à Rabat', f'Le colloque s’est tenu le {d(4)} à Rabat'],
     'ar': [f'تُفتح الدعوة إلى تقديم المساهمات يوم {day(lang, LAUNCH, fmt_date)}', f'الدعوة إلى تقديم المساهمات مفتوحة إلى غاية يوم {d(0)}',
            f'المقترحات قيد التقييم، وتُعلَن القرارات يوم {d(1)}', f'آخر أجل لإرسال النصوص الكاملة يوم {d(2)}',
            f'يُنشر البرنامج يوم {d(3)}', f'تنعقد الندوة يوم {d(4)} بالرباط', f'انعقدت الندوة يوم {d(4)} بالرباط'],
     'en': [f'Call for papers opens on {day(lang, LAUNCH, fmt_date)}', f'Call for papers open until {d(0)}',
            f'Proposals under review, decisions on {d(1)}', f'Full papers due by {d(2)}',
            f'Programme out on {d(3)}', f'Conference on {d(4)} in Rabat', f'The conference took place on {d(4)} in Rabat'],
    }[lang]
    bounds = [LAUNCH] + [x[0] for x in DATES]
    if s < bounds[0]:
        return lines[0]
    for i, b in enumerate(bounds[1:]):
        if s <= b:
            return lines[i + 1]
    return lines[-1]

# Where each member works, written as the institution writes itself; names stay in Latin script on the Arabic pages.
INST = {
 'um5-agdal': {'fr': 'FSJES Agdal, Université Mohammed V de Rabat', 'en': 'FSJES Agdal, Mohammed V University in Rabat', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية أكدال، جامعة محمد الخامس بالرباط'},
 'um5-sale': {'fr': 'FSJES Salé, Université Mohammed V de Rabat', 'en': 'FSJES Salé, Mohammed V University in Rabat', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية سلا، جامعة محمد الخامس بالرباط'},
 'um5-souissi': {'fr': 'FSJES Souissi, Université Mohammed V de Rabat', 'en': 'FSJES Souissi, Mohammed V University in Rabat', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية السويسي، جامعة محمد الخامس بالرباط'},
 'umi-meknes': {'fr': 'FSJES Meknès, Université Moulay Ismaïl', 'en': 'FSJES Meknes, Moulay Ismail University', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية مكناس، جامعة مولاي إسماعيل'},
 'uit-feg': {'fr': 'FEG Kénitra, Université Ibn Tofaïl', 'en': 'FEG Kenitra, Ibn Tofail University', 'ar': 'كلية الاقتصاد والتدبير القنيطرة، جامعة ابن طفيل'},
 'encg-casa': {'fr': 'ENCG Casablanca, Université Hassan II de Casablanca', 'en': 'ENCG Casablanca, Hassan II University of Casablanca', 'ar': 'المدرسة الوطنية للتجارة والتسيير الدار البيضاء، جامعة الحسن الثاني بالدار البيضاء'},
 'insea': {'fr': 'INSEA, Rabat', 'en': 'INSEA, Rabat', 'ar': 'المعهد الوطني للإحصاء والاقتصاد التطبيقي، الرباط'},
 'ucd-fsjes': {'fr': 'FSJES El Jadida, Université Chouaïb Doukkali', 'en': 'FSJES El Jadida, Chouaib Doukkali University', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية الجديدة، جامعة شعيب الدكالي'},
 'ucd-encg': {'fr': 'ENCG El Jadida, Université Chouaïb Doukkali', 'en': 'ENCG El Jadida, Chouaib Doukkali University', 'ar': 'المدرسة الوطنية للتجارة والتسيير الجديدة، جامعة شعيب الدكالي'},
 'upec': {'fr': 'Université Paris-Est Créteil et EDHEC Business School, France', 'en': 'Université Paris-Est Créteil and EDHEC Business School, France', 'ar': 'جامعة باريس الشرقية كريتاي ومدرسة EDHEC للأعمال، فرنسا'},
 'uh1-feg': {'fr': 'FEG Settat, Université Hassan I<sup>er</sup>', 'en': 'FEG Settat, Hassan First University', 'ar': 'كلية الاقتصاد والتدبير سطات، جامعة الحسن الأول'},
 'uh2-ainchock': {'fr': 'FSJES Aïn Chock, Université Hassan II de Casablanca', 'en': 'FSJES Ain Chock, Hassan II University of Casablanca', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية عين الشق، جامعة الحسن الثاني بالدار البيضاء'},
 'rbs': {'fr': 'Rabat Business School, Université Internationale de Rabat', 'en': 'Rabat Business School, International University of Rabat', 'ar': f'{_c("Rabat Business School")}، الجامعة الدولية للرباط'},
 'scpo': {'fr': 'Sciences Po Rabat, Université Internationale de Rabat', 'en': 'Sciences Po Rabat, International University of Rabat', 'ar': f'{_c("Sciences Po Rabat")}، الجامعة الدولية للرباط'},
 'uir': {'fr': 'Université Internationale de Rabat', 'en': 'International University of Rabat', 'ar': 'الجامعة الدولية للرباط'},
 'uca-fsjes': {'fr': 'FSJES Marrakech, Université Cadi Ayyad', 'en': 'FSJES Marrakech, Cadi Ayyad University', 'ar': 'كلية العلوم القانونية والاقتصادية والاجتماعية مراكش، جامعة القاضي عياض'},
 'inpt': {'fr': 'INPT, Rabat', 'en': 'INPT, Rabat', 'ar': 'المعهد الوطني للبريد والمواصلات، الرباط'},
 'ttu': {'fr': 'Texas Tech University, États-Unis', 'en': 'Texas Tech University, United States', 'ar': f'{_c("Texas Tech University")}، الولايات المتحدة'},
 'bfh': {'fr': 'Haute école spécialisée bernoise (BFH-HAFL), Suisse', 'en': 'Bern University of Applied Sciences (BFH-HAFL), Switzerland', 'ar': f'جامعة برن للعلوم التطبيقية ({_c("BFH-HAFL")})، سويسرا'},
}

# (given name, surname, institution or None while unknown). Sources: the call; Frija and Ettalibi from their Rabat
# Business School profiles, Rabhi from his UIR profile (Sciences Po Rabat); Dkhissi (UIR) and Lisovskaya as written by the
# coordination. Added on 30 Dec 2026 from the journal's list ("Comité scientifique / Revue"), at M. Laarabi's request,
# those awaiting confirmation included: Chidmi (Texas Tech), Uraguchi (BFH-HAFL) and Ibourk (Cadi Ayyad), as their
# institutions' and RePEc pages write them, Ibourk as "Aomar"; Sadok (FSJES Souissi), written "Sadouk" in the list;
# Idriss El Abbassi (FSJES Agdal), written "Driss" in the list; Barka (INPT) as the list gives him; Quarquach and
# El Oubani with no institution, none being given or found.
COORD = [('Redouan', 'Abdenour', 'um5-agdal'), ('Mohammed', 'Bijou', 'um5-agdal')]
SCI = [
 ('Redouan', 'Abdenour', 'um5-agdal'), ('Hicham', 'Baddi', 'um5-sale'), ('Abdelhafid', 'Barka', 'inpt'),
 ('Mohamed', 'Benchekara', 'umi-meknes'), ('Mohammed', 'Bijou', 'um5-agdal'), ('Abdellatif', 'Chatri', 'um5-agdal'),
 ('Benaissa', 'Chidmi', 'ttu'), ('Atman', 'Dkhissi', 'uit-feg'), ('Ilhame', 'Dkhissi', 'uir'),
 ('Hicham', 'Drissi', 'encg-casa'), ('Idriss', 'El Abbassi', 'um5-agdal'), ('Ahmed', 'El Oubani', None),
 ('Nouhaila', 'Ettalibi', 'rbs'), ('Abdellali', 'Fadlallah', 'insea'), ('Laila', 'Frija', 'rbs'),
 ('Aomar', 'Ibourk', 'uca-fsjes'), ('Marouane', 'Ikira', 'ucd-fsjes'), ('Eric', 'Kadio', 'upec'),
 ('Jalal', 'Ktit', 'um5-agdal'), ('Jawad', 'Laamir', 'uh1-feg'), ('Mohamed', 'Laarabi', 'um5-agdal'),
 ('Mariem', 'Liouaeddine', 'uit-feg'), ('Antonina', 'Lisovskaya', 'rbs'), ('Abdelouahab', 'Maarouf', 'um5-agdal'),
 ('Rachid', 'Maataoui', 'um5-agdal'), ('Adil', 'Msady', 'uh2-ainchock'), ('Mohammed', 'Mzaiz', 'ucd-encg'),
 ('Ben', 'Quarquach', None), ('Ayoub', 'Rabhi', 'scpo'), ('Hicham', 'Sadok', 'um5-souissi'),
 ('Selma', 'Sidki', 'um5-souissi'), ('Zenebe', 'Uraguchi', 'bfh'),
]
ORG = [('Samia', 'Azlaf'), ('Meryem', 'Bouaoud'), ('Aya', 'Boulaid'), ('Hiba', 'Chhib'), ('Anass', 'Hardouch'),
       ('Yassine', 'Moussi'), ('Amina', 'Nafid'), ('Najia', 'Tahir'), ('Anass', 'Zidane')]

AXES = {
 'fr': ['Protection sociale, pauvreté, inégalités et inclusion', 'Éducation, formation professionnelle, santé et capital humain',
        'Emploi et entrepreneuriat', 'Genre, jeunesse, autonomisation économique et innovation sociale',
        'Gouvernance, institutions et politiques structurelles et sectorielles', 'Finances publiques, développement financier et inclusion financière',
        'Migration, territoires, énergie et environnement', 'Méthodes innovantes, données et pratiques de l’évaluation'],
 'ar': ['الحماية الاجتماعية والفقر والفوارق والإدماج', 'التعليم والتكوين المهني والصحة والرأسمال البشري',
        'التشغيل وريادة الأعمال', 'النوع الاجتماعي والشباب والتمكين الاقتصادي والابتكار الاجتماعي',
        'الحكامة والمؤسسات والسياسات الهيكلية والقطاعية', 'المالية العمومية والتنمية المالية والإدماج المالي',
        'الهجرة والمجالات الترابية والطاقة والبيئة', 'المناهج المبتكرة والمعطيات وممارسات التقييم'],
 'en': ['Social protection, poverty, inequality and inclusion', 'Education, vocational training, health and human capital',
        'Employment and entrepreneurship', 'Gender, youth, economic empowerment and social innovation',
        'Governance, institutions, and structural and sectoral policies', 'Public finance, financial development and financial inclusion',
        'Migration, territories, energy and the environment', 'Innovative methods, data and evaluation practice'],
}
AXE = {'fr': 'Axe {n}', 'ar': 'المحور {n}', 'en': 'Theme {n}'}
CRITERIA = {
 'fr': ['Rigueur de la stratégie d’identification et plausibilité de ses hypothèses', 'Qualité des données et puissance statistique',
        'Contribution à la littérature et au comblement des lacunes identifiées', 'Pertinence de la politique ou du programme évalué pour l’action publique au Maroc',
        'Clarté, transparence et discussion des limites'],
 'ar': ['صرامة استراتيجية التعرّف ومعقولية فرضياتها', 'جودة المعطيات والقوة الإحصائية', 'الإسهام في الأدبيات وفي سد الثغرات المحددة',
        'أهمية السياسة أو البرنامج موضوع التقييم للعمل العمومي بالمغرب', 'الوضوح والشفافية ومناقشة حدود الدراسة'],
 'en': ['Rigour of the identification strategy and plausibility of its assumptions', 'Quality of the data and statistical power',
        'Contribution to the literature and to filling the gaps identified', 'Relevance of the policy or programme evaluated for public action in Morocco',
        'Clarity, transparency and discussion of limitations'],
}
STEPS = {  # shown once PLATFORM is set
 'fr': ['Ouvrir la plateforme du colloque et créer un compte, ou se connecter avec un compte HAL ou Sciencesconf existant.',
        'Déposer la proposition en indiquant son titre, ses auteurs, leurs affiliations et l’axe choisi.',
        'Joindre le fichier anonyme et valider le dépôt.', 'Un courriel confirme le dépôt et en donne le numéro.'],
 'ar': ['فتح منصة الندوة وإنشاء حساب، أو الدخول بحساب HAL أو Sciencesconf موجود.',
        'إيداع المقترح مع ذكر عنوانه ومؤلفيه وانتماءاتهم والمحور المختار.',
        'إرفاق الملف مجهول الهوية وتأكيد الإيداع.', 'تصل رسالة إلكترونية تؤكد الإيداع وتحمل رقمه.'],
 'en': ['Open the conference platform and create an account, or sign in with an existing HAL or Sciencesconf account.',
        'Submit the proposal with its title, its authors, their affiliations and the chosen theme.',
        'Attach the anonymised file and confirm the submission.', 'An email confirms the submission and gives its number.'],
}

HOME = {  # the hero's two actions ('submit' once PLATFORM is set, 'rules' before), the row of facts under it, the label of the next date
 'fr': {'submit': 'Soumettre une proposition', 'rules': 'Modalités de soumission', 'read': 'Lire l’appel à contributions', 'next': 'Prochaine échéance',
        'facts': [('date', 0, 'Date limite des résumés étendus'), ('date', 1, 'Décisions aux auteurs'), ('date', 4, 'Colloque à Rabat'),
                  ('text', '8 axes', 'De la protection sociale aux méthodes de l’évaluation')]},
 'ar': {'submit': 'تقديم مقترح', 'rules': 'توجيهات تقديم المقترحات', 'read': 'قراءة الدعوة إلى تقديم المساهمات', 'next': 'الموعد القادم',
        'facts': [('date', 0, 'آخر أجل لتقديم الملخصات الموسعة'), ('date', 1, 'إخطار المؤلفين بالقرارات'), ('date', 4, 'انعقاد الندوة بالرباط'),
                  ('text', '8 محاور', 'من الحماية الاجتماعية إلى مناهج التقييم')]},
 'en': {'submit': 'Submit a proposal', 'rules': 'Submission guidelines', 'read': 'Read the call for papers', 'next': 'Next deadline',
        'facts': [('date', 0, 'Deadline for extended abstracts'), ('date', 1, 'Decisions sent to authors'), ('date', 4, 'Conference in Rabat'),
                  ('text', '8 themes', 'From social protection to evaluation methods')]},
}

KEYS = ['colloque', 'colloque-appel', 'colloque-soumettre', 'colloque-inscription', 'colloque-programme', 'colloque-comites']
UI = {
 'fr': {'aria': 'Pages du colloque', 'open': 'Ouvrir la plateforme du colloque', 'past': 'passé',
        'nav': {'colloque': 'Le colloque', 'colloque-appel': 'Appel à contributions', 'colloque-soumettre': 'Soumettre',
                'colloque-inscription': 'Inscription', 'colloque-programme': 'Programme', 'colloque-comites': 'Comités'}},
 'ar': {'aria': 'صفحات الندوة', 'open': 'فتح منصة الندوة', 'past': 'انقضى',
        'nav': {'colloque': 'الندوة', 'colloque-appel': 'الدعوة إلى المساهمة', 'colloque-soumettre': 'تقديم مقترح',
                'colloque-inscription': 'التسجيل', 'colloque-programme': 'البرنامج', 'colloque-comites': 'اللجان'}},
 'en': {'aria': 'Conference pages', 'open': 'Open the conference platform', 'past': 'passed',
        'nav': {'colloque': 'Conference home', 'colloque-appel': 'Call for papers', 'colloque-soumettre': 'Submission',
                'colloque-inscription': 'Registration', 'colloque-programme': 'Programme', 'colloque-comites': 'Committees'}},
}

# The call as the PDFs give it, word for word: the ten paragraphs of the argument and the 52 references, exported from
# the PDFs' own sources (call_pdf/tools/export_for_site.py) after the seven-session audit of 30 Dec 2026.
import json as _json
CALL = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'colloque_call.json'), encoding='utf-8'))

# The six PDFs of the call, in static/docs (copied from the audited files of 30 Dec 2026): (language of the document, kind, file, pages)
DOCS = [('fr', 'full', 'amcipp-2027-appel-a-contributions.pdf', 9), ('fr', 'short', 'amcipp-2027-appel-a-contributions-2-pages.pdf', 2),
        ('en', 'full', 'amcipp-2027-call-for-papers.pdf', 9), ('en', 'short', 'amcipp-2027-call-for-papers-2-pages.pdf', 2),
        ('ar', 'full', 'amcipp-2027-call-arabic.pdf', 9), ('ar', 'short', 'amcipp-2027-call-arabic-2-pages.pdf', 2)]
DOCS_UI = {
 'fr': {'lang': {'fr': 'Français', 'en': 'Anglais', 'ar': 'Arabe'}, 'full': 'Appel complet, {n} pages', 'short': 'Version courte, {n} pages',
        'size': 'PDF, {mb} Mo', 'refs': 'Afficher les {n} références'},
 'ar': {'lang': {'fr': 'بالفرنسية', 'en': 'بالإنجليزية', 'ar': 'بالعربية'}, 'full': 'الدعوة كاملة، {n} صفحات', 'short': 'الصيغة المختصرة، صفحتان',
        'size': 'PDF، {mb} ميغابايت', 'refs': 'عرض المراجع ({n})'},
 'en': {'lang': {'fr': 'French', 'en': 'English', 'ar': 'Arabic'}, 'full': 'Full call, {n} pages', 'short': 'Two-page version',
        'size': 'PDF, {mb} MB', 'refs': 'Show the {n} references'},
}


def pages():
    """The conference's pages, in the shape of pages.P entries ('colloque': True gives them its masthead)."""
    C = {}
    C['colloque'] = {
     'fr': {'label': 'Colloque 2027', 'title': TITLE['fr'], 'colloque': True, 'dek': 'Le colloque de l’AMCIPP se tient à Rabat le jeudi 6 mai 2027.', 'sections': [
      {'id': 'presentation', 'h2': 'Le colloque', 'paras': [
        'Le colloque de l’AMCIPP présente et discute des évaluations d’impact rigoureuses de politiques et de programmes mis en œuvre au Maroc. Il entend rendre visible l’offre nationale d’évaluation, en particulier celle des universités, des centres de recherche et des jeunes chercheurs, et nourrir le dialogue entre chercheurs, évaluateurs, administrations, parlementaires et institutions nationales sur l’usage des preuves.'],
       'more': ('colloque-appel', 'Lire l’appel à contributions')},
      {'id': 'documents', 'h2': 'Documents', 'docs': True},
      {'id': 'axes', 'h2': 'Axes', 'axecards': True},
      {'id': 'calendrier', 'h2': 'Calendrier', 'cal': True},
      {'id': 'publication', 'h2': 'Publication', 'pubcover': True, 'paras': [
        f'Les meilleures contributions seront publiées, après une seconde évaluation en double aveugle, dans un ouvrage collectif ou dans un numéro spécial de {_N}, la revue de l’association. D’autres revues partenaires seront annoncées prochainement.'],
       'more': ('revue', 'La revue de l’AMCIPP')},
      {'id': 'a-annoncer', 'h2': 'À annoncer', 'items': [
        ('lieu', 'Lieu', 'Le colloque se tiendra à Rabat. Le lieu sera annoncé sur cette page.'),
        ('conferences', 'Conférences plénières', 'Les conférenciers invités seront annoncés sur cette page.'),
        ('partenaires', 'Partenaires', 'Les partenaires du colloque seront annoncés sur cette page.')]},
      {'id': 'contact', 'h2': 'Contact', 'paras': ['Les questions sur le colloque sont à adresser à {cmail}.']},
     ]},
     'ar': {'label': 'ندوة 2027', 'title': TITLE['ar'], 'colloque': True, 'dek': 'تنعقد ندوة الجمعية بالرباط يوم الخميس 6 ماي 2027.', 'sections': [
      {'id': 'presentation', 'h2': 'الندوة', 'paras': [
        'تعرض ندوة الجمعية وتناقش تقييمات صارمة لأثر سياسات وبرامج نُفّذت بالمغرب. وتسعى إلى إبراز العرض الوطني في مجال التقييم، ولا سيما عرض الجامعات ومراكز البحث والباحثين الشباب، وإلى إغناء الحوار بين الباحثين والمقيّمين والإدارات والبرلمانيين والمؤسسات الوطنية حول استعمال الأدلة.'],
       'more': ('colloque-appel', 'قراءة الدعوة إلى تقديم المساهمات')},
      {'id': 'documents', 'h2': 'الوثائق', 'docs': True},
      {'id': 'axes', 'h2': 'المحاور', 'axecards': True},
      {'id': 'calendrier', 'h2': 'الجدول الزمني', 'cal': True},
      {'id': 'publication', 'h2': 'النشر', 'pubcover': True, 'paras': [
        f'ستُنشر أفضل المساهمات، بعد تحكيم ثانٍ مزدوج السرية، في كتاب جماعي أو في عدد خاص من {_NA}، مجلة الجمعية. وسيُعلَن قريبًا عن مجلات شريكة أخرى.'],
       'more': ('revue', 'مجلة الجمعية')},
      {'id': 'a-annoncer', 'h2': 'يُعلَن عنه لاحقًا', 'items': [
        ('lieu', 'مكان الانعقاد', 'تنعقد الندوة بالرباط، وسيُعلَن عن مكان انعقادها في هذه الصفحة.'),
        ('conferences', 'المحاضرات العامة', 'سيُعلَن عن المحاضرين المدعوّين في هذه الصفحة.'),
        ('partenaires', 'الشركاء', 'سيُعلَن عن شركاء الندوة في هذه الصفحة.')]},
      {'id': 'contact', 'h2': 'الاتصال', 'paras': ['تُوجَّه الأسئلة المتعلقة بالندوة إلى العنوان {cmail}.']},
     ]},
     'en': {'label': 'Conference 2027', 'title': TITLE['en'], 'colloque': True, 'dek': 'AMCIPP’s conference takes place in Rabat on Thursday 6 May 2027.', 'sections': [
      {'id': 'presentation', 'h2': 'The conference', 'paras': [
        'AMCIPP’s conference presents and discusses rigorous impact evaluations of policies and programmes implemented in Morocco. It aims to make the national supply of evaluation visible, in particular that of universities, research centres and early-career researchers, and to foster dialogue among researchers, evaluators, government departments, members of parliament and national institutions on the use of evidence.'],
       'more': ('colloque-appel', 'Read the call for papers')},
      {'id': 'documents', 'h2': 'Documents', 'docs': True},
      {'id': 'axes', 'h2': 'Themes', 'axecards': True},
      {'id': 'calendrier', 'h2': 'Key dates', 'cal': True},
      {'id': 'publication', 'h2': 'Publication', 'pubcover': True, 'paras': [
        f'The best contributions will be published, after a second double-blind review, in an edited volume or in a special issue of {_N}, the association’s journal. Other partner journals will be announced soon.'],
       'more': ('revue', 'AMCIPP’s journal')},
      {'id': 'a-annoncer', 'h2': 'To be announced', 'items': [
        ('lieu', 'Venue', 'The conference will take place in Rabat. The venue will be announced on this page.'),
        ('conferences', 'Keynote lectures', 'The invited speakers will be announced on this page.'),
        ('partenaires', 'Partners', 'The conference partners will be announced on this page.')]},
      {'id': 'contact', 'h2': 'Contact', 'paras': ['Questions about the conference can be sent to {cmail}.']},
     ]},
    }
    C['colloque-appel'] = {
     'fr': {'label': 'Colloque 2027', 'title': 'Appel à contributions', 'colloque': True, 'dek': 'Le colloque et la publication des meilleurs articles.', 'sections': [
      {'id': 'documents', 'h2': 'Documents', 'docs': True},
      {'id': 'argumentaire', 'h2': 'Argumentaire', 'paras': CALL['fr']['argument']},
      {'id': 'references', 'h2': 'Références', 'refs': True},
      {'id': 'axes', 'h2': 'Axes', 'paras': ['Les propositions pourront notamment s’inscrire dans l’un des axes suivants.'], 'axes': True},
      {'id': 'contributions', 'h2': 'Contributions attendues', 'paras': [
        'Les contributions doivent évaluer l’impact d’une politique, d’un programme ou d’une réforme mis en œuvre au Maroc à l’aide de méthodes quantitatives d’inférence causale conformes aux standards internationaux. Elles expliciteront leur stratégie d’identification, en discuteront les hypothèses et présenteront des tests de robustesse. Les travaux sur l’hétérogénéité des effets, les mécanismes ou les conditions du passage à l’échelle sont particulièrement bienvenus.'],
       'more': ('colloque-soumettre', 'Consignes de soumission')},
      {'id': 'publication', 'h2': 'Publication', 'paras': [
        f'Après le colloque, les textes complets feront l’objet d’une seconde évaluation en double aveugle en vue de leur publication dans un ouvrage collectif ou dans un numéro spécial de {_N}. Le calendrier de cette phase sera communiqué aux auteurs retenus. D’autres revues partenaires seront annoncées prochainement.'],
       'more': ('revue', 'La revue de l’AMCIPP')},
     ]},
     'ar': {'label': 'ندوة 2027', 'title': 'الدعوة إلى تقديم المساهمات', 'colloque': True, 'dek': 'الندوة ونشر أفضل المقالات.', 'sections': [
      {'id': 'documents', 'h2': 'الوثائق', 'docs': True},
      {'id': 'argumentaire', 'h2': 'الورقة التأطيرية', 'paras': CALL['ar']['argument']},
      {'id': 'references', 'h2': 'المراجع', 'refs': True},
      {'id': 'axes', 'h2': 'المحاور', 'paras': ['ويمكن أن تندرج المقترحات، على سبيل المثال لا الحصر، في أحد المحاور التالية.'], 'axes': True},
      {'id': 'contributions', 'h2': 'المساهمات المنتظرة', 'paras': [
        'يجب أن تقيّم المساهمات أثر سياسة أو برنامج أو إصلاح نُفّذ بالمغرب باستعمال مناهج كمية للاستدلال السببي مطابقة للمعايير الدولية. وتوضّح استراتيجية التعرّف التي تعتمدها، وتناقش فرضياتها، وتقدّم اختبارات للمتانة. وتلقى الأعمال المتعلقة بتباين الآثار أو بآلياتها أو بشروط تعميم البرامج ترحيبًا خاصًا.'],
       'more': ('colloque-soumettre', 'توجيهات تقديم المقترحات')},
      {'id': 'publication', 'h2': 'النشر', 'paras': [
        f'بعد الندوة، تخضع النصوص الكاملة لتحكيم ثانٍ مزدوج السرية بهدف نشرها في كتاب جماعي أو في عدد خاص من {_NA}. وسيُبلَّغ المؤلفون المقبولون بالجدول الزمني لهذه المرحلة. وسيُعلَن قريبًا عن مجلات شريكة أخرى.'],
       'more': ('revue', 'مجلة الجمعية')},
     ]},
     'en': {'label': 'Conference 2027', 'title': 'Call for papers', 'colloque': True, 'dek': 'The conference and the publication of the best papers.', 'sections': [
      {'id': 'documents', 'h2': 'Documents', 'docs': True},
      {'id': 'argumentaire', 'h2': 'Rationale', 'paras': CALL['en']['argument']},
      {'id': 'references', 'h2': 'References', 'refs': True},
      {'id': 'axes', 'h2': 'Themes', 'paras': ['Proposals may fall under one of the following themes, among others.'], 'axes': True},
      {'id': 'contributions', 'h2': 'Expected contributions', 'paras': [
        'Contributions must evaluate the impact of a policy, programme or reform implemented in Morocco using quantitative methods of causal inference that meet international standards. They will set out their identification strategy, discuss its assumptions and present robustness checks. Work on heterogeneous effects, mechanisms or the conditions for scaling up is particularly welcome.'],
       'more': ('colloque-soumettre', 'Submission guidelines')},
      {'id': 'publication', 'h2': 'Publication', 'paras': [
        f'After the conference, the full papers will undergo a second double-blind review with a view to publication in an edited volume or in a special issue of {_N}. The timetable for this stage will be sent to the selected authors. Other partner journals will be announced soon.'],
       'more': ('revue', 'AMCIPP’s journal')},
     ]},
    }
    C['colloque-soumettre'] = {
     'fr': {'label': 'Colloque 2027', 'title': 'Soumettre une proposition', 'colloque': True, 'dek': 'Ce que contient une proposition, comment elle est évaluée et comment la déposer.', 'sections': [
      {'id': 'proposition', 'h2': 'La proposition', 'items': [
        ('resume', 'Résumé étendu', 'De 800 à 1 200 mots, hors références. Il précise la question de recherche et sa contribution au regard des lacunes identifiées, la politique ou le programme évalué, les données, la stratégie d’identification, les principaux résultats, préliminaires le cas échéant, et leur intérêt pour l’action publique.'),
        ('mots-cles', 'Mots-clés', 'Trois à six, accompagnés des codes JEL.'),
        ('axe', 'Axe', 'L’un des huit axes de l’appel.'),
        ('langue', 'Langue', 'Français, anglais ou arabe.'),
        ('fichier', 'Fichier', 'Word ou PDF, anonyme.')]},
      {'id': 'evaluation', 'h2': 'Évaluation en double aveugle', 'paras': [
        'Chaque proposition est évaluée en double aveugle par deux membres du comité scientifique. Le fichier est donc anonyme : le nom et l’affiliation des auteurs n’apparaissent ni dans le texte ni dans les propriétés du fichier. Le nom, l’affiliation, le statut et l’adresse électronique de chaque auteur, ainsi que l’auteur correspondant, sont indiqués séparément lors du dépôt.',
        'Les évaluateurs retiennent cinq critères.'], 'criteria': True},
      {'id': 'depot', 'h2': 'Déposer la proposition', 'platform': True,
       'soon': {'kind': 'text', 'lead': 'Le dépôt se fait sur la plateforme du colloque, dont le lien sera publié sur cette page.', 'more': 'Les propositions sont attendues au plus tard le lundi 8 février 2027.'}},
      {'id': 'texte-complet', 'h2': 'Après acceptation', 'paras': [
        'Les auteurs retenus envoient leur texte complet, de 6 000 à 9 000 mots, références et annexes comprises, au plus tard le lundi 12 avril 2027. Après le colloque, les textes complets font l’objet d’une seconde évaluation en double aveugle en vue de leur publication.']},
     ]},
     'ar': {'label': 'ندوة 2027', 'title': 'تقديم مقترح', 'colloque': True, 'dek': 'محتوى المقترح وطريقة تقييمه وكيفية إيداعه.', 'sections': [
      {'id': 'proposition', 'h2': 'المقترح', 'items': [
        ('resume', 'الملخص الموسع', 'من 800 إلى 1200 كلمة، دون احتساب المراجع. ويحدد سؤال البحث وإسهامه في ضوء الثغرات المحددة، والسياسة أو البرنامج موضوع التقييم، والمعطيات، واستراتيجية التعرّف، وأهم النتائج، الأولية منها عند الاقتضاء، وأهميتها للعمل العمومي.'),
        ('mots-cles', 'الكلمات المفتاحية', 'من ثلاث إلى ست كلمات، مرفقة برموز JEL.'),
        ('axe', 'المحور', 'أحد المحاور الثمانية للدعوة.'),
        ('langue', 'اللغة', 'العربية أو الفرنسية أو الإنجليزية.'),
        ('fichier', 'الملف', 'بصيغة Word أو PDF، دون أي إشارة إلى هوية المؤلفين.')]},
      {'id': 'evaluation', 'h2': 'التحكيم مزدوج السرية', 'paras': [
        'يُحكَّم كل مقترح تحكيمًا مزدوج السرية من طرف عضوين في اللجنة العلمية. لذلك يُقدَّم الملف دون أي إشارة إلى هوية المؤلفين، فلا تظهر أسماؤهم ولا انتماءاتهم في النص ولا في خصائص الملف. أما اسم كل مؤلف وانتماؤه وصفته وعنوان بريده الإلكتروني، وكذا اسم المؤلف المراسل، فتُذكَر على حدة عند الإيداع.',
        'ويعتمد المحكّمون خمسة معايير.'], 'criteria': True},
      {'id': 'depot', 'h2': 'إيداع المقترح', 'platform': True,
       'soon': {'kind': 'text', 'lead': 'يتم الإيداع على منصة الندوة، وسيُنشر رابطها في هذه الصفحة.', 'more': 'تُقدَّم المقترحات في أجل أقصاه يوم الاثنين 8 فبراير 2027.'}},
      {'id': 'texte-complet', 'h2': 'بعد القبول', 'paras': [
        'يرسل المؤلفون المقبولون نصوصهم الكاملة، من 6000 إلى 9000 كلمة بما فيها المراجع والملاحق، في أجل أقصاه يوم الاثنين 12 أبريل 2027. وبعد الندوة، تخضع النصوص الكاملة لتحكيم ثانٍ مزدوج السرية بهدف نشرها.']},
     ]},
     'en': {'label': 'Conference 2027', 'title': 'Submitting a proposal', 'colloque': True, 'dek': 'What a proposal contains, how it is reviewed and how to submit it.', 'sections': [
      {'id': 'proposition', 'h2': 'The proposal', 'items': [
        ('resume', 'Extended abstract', '800 to 1,200 words, excluding references. It states the research question and its contribution in light of the gaps identified, the policy or programme evaluated, the data, the identification strategy, the main results, preliminary where relevant, and their relevance for public policy.'),
        ('mots-cles', 'Keywords', 'Three to six, with JEL codes.'),
        ('axe', 'Theme', 'One of the eight themes of the call.'),
        ('langue', 'Language', 'French, English or Arabic.'),
        ('fichier', 'File', 'Word or PDF, anonymous.')]},
      {'id': 'evaluation', 'h2': 'Double-blind review', 'paras': [
        'Each proposal is reviewed double-blind by two members of the scientific committee. The file is therefore anonymous: the authors’ names and affiliations appear neither in the text nor in the file’s properties. Each author’s name, affiliation, position and email address, and the name of the corresponding author, are entered separately at submission.',
        'Reviewers apply five criteria.'], 'criteria': True},
      {'id': 'depot', 'h2': 'Submitting the file', 'platform': True,
       'soon': {'kind': 'text', 'lead': 'Proposals are deposited on the conference platform, whose link will be published on this page.', 'more': 'Proposals are due by Monday 8 February 2027.'}},
      {'id': 'texte-complet', 'h2': 'After acceptance', 'paras': [
        'Selected authors send their full paper, of 6,000 to 9,000 words including references and appendices, by Monday 12 April 2027. After the conference, the full papers undergo a second double-blind review with a view to publication.']},
     ]},
    }
    C['colloque-inscription'] = {
     'fr': {'label': 'Colloque 2027', 'title': 'Inscription', 'colloque': True, 'dek': 'S’inscrire pour participer au colloque.', 'sections': [
      {'id': 'modalites', 'h2': 'Modalités d’inscription', 'soon': {'kind': 'text', 'lead': 'Les inscriptions ouvriront sur la plateforme du colloque.', 'more': 'Leur calendrier et les conditions de participation seront publiés sur cette page.'}}]},
     'ar': {'label': 'ندوة 2027', 'title': 'التسجيل', 'colloque': True, 'dek': 'التسجيل للمشاركة في الندوة.', 'sections': [
      {'id': 'modalites', 'h2': 'كيفية التسجيل', 'soon': {'kind': 'text', 'lead': 'سيُفتح باب التسجيل على منصة الندوة.', 'more': 'وسيُنشر في هذه الصفحة جدوله الزمني وشروط المشاركة.'}}]},
     'en': {'label': 'Conference 2027', 'title': 'Registration', 'colloque': True, 'dek': 'Registering to attend the conference.', 'sections': [
      {'id': 'modalites', 'h2': 'How to register', 'soon': {'kind': 'text', 'lead': 'Registration will open on the conference platform.', 'more': 'Its dates and the conditions of participation will be published on this page.'}}]},
    }
    C['colloque-programme'] = {
     'fr': {'label': 'Colloque 2027', 'title': 'Programme', 'colloque': True, 'dek': 'Le déroulement de la journée du 6 mai 2027.', 'sections': [
      {'id': 'programme', 'h2': 'Programme définitif', 'soon': {'kind': 'list', 'lead': 'Le programme définitif sera publié sur cette page le lundi 26 avril 2027.'}}]},
     'ar': {'label': 'ندوة 2027', 'title': 'البرنامج', 'colloque': True, 'dek': 'سير أشغال يوم 6 ماي 2027.', 'sections': [
      {'id': 'programme', 'h2': 'البرنامج النهائي', 'soon': {'kind': 'list', 'lead': 'سيُنشر البرنامج النهائي في هذه الصفحة يوم الاثنين 26 أبريل 2027.'}}]},
     'en': {'label': 'Conference 2027', 'title': 'Programme', 'colloque': True, 'dek': 'The order of the day on 6 May 2027.', 'sections': [
      {'id': 'programme', 'h2': 'Final programme', 'soon': {'kind': 'list', 'lead': 'The final programme will be published on this page on Monday 26 April 2027.'}}]},
    }
    C['colloque-comites'] = {
     'fr': {'label': 'Colloque 2027', 'title': 'Comités', 'colloque': True, 'dek': 'La coordination du colloque, le comité scientifique qui évalue les propositions et le comité d’organisation.', 'sections': [
      {'id': 'coordination', 'h2': 'Coordination', 'people': COORD},
      {'id': 'scientifique', 'h2': 'Comité scientifique', 'people': SCI},
      {'id': 'organisation', 'h2': 'Comité d’organisation', 'names': ORG}]},
     'ar': {'label': 'ندوة 2027', 'title': 'اللجان', 'colloque': True, 'dek': 'تنسيق الندوة، واللجنة العلمية التي تقيّم المقترحات، واللجنة التنظيمية.', 'sections': [
      {'id': 'coordination', 'h2': 'التنسيق', 'people': COORD},
      {'id': 'scientifique', 'h2': 'اللجنة العلمية', 'people': SCI},
      {'id': 'organisation', 'h2': 'اللجنة التنظيمية', 'names': ORG}]},
     'en': {'label': 'Conference 2027', 'title': 'Committees', 'colloque': True, 'dek': 'The conference coordination, the scientific committee that reviews the proposals, and the organising committee.', 'sections': [
      {'id': 'coordination', 'h2': 'Coordination', 'people': COORD},
      {'id': 'scientifique', 'h2': 'Scientific committee', 'people': SCI},
      {'id': 'organisation', 'h2': 'Organising committee', 'names': ORG}]},
    }
    return C


BLURB = {
 'colloque': {'fr': 'Le colloque 2027 de l’AMCIPP à Rabat, le 6 mai 2027 : évaluations d’impact de politiques et de programmes mis en œuvre au Maroc.',
              'ar': 'ندوة الجمعية بالرباط يوم 6 ماي 2027: تقييمات أثر سياسات وبرامج نُفّذت بالمغرب.',
              'en': 'AMCIPP’s 2027 conference in Rabat on 6 May 2027: impact evaluations of policies and programmes implemented in Morocco.'},
 'colloque-appel': {'fr': 'L’appel à contributions du colloque 2027 de l’AMCIPP : argumentaire, axes et publication.',
                    'ar': 'الدعوة إلى تقديم المساهمات في ندوة الجمعية 2027: الورقة التأطيرية والمحاور والنشر.',
                    'en': 'The call for papers for AMCIPP’s 2027 conference: rationale, themes and publication.'},
 'colloque-soumettre': {'fr': 'Soumettre une proposition au colloque 2027 de l’AMCIPP : résumé étendu, évaluation en double aveugle, dépôt.',
                        'ar': 'تقديم مقترح لندوة الجمعية 2027: الملخص الموسع والتحكيم مزدوج السرية والإيداع.',
                        'en': 'Submitting a proposal to AMCIPP’s 2027 conference: extended abstract, double-blind review, submission.'},
 'colloque-inscription': {'fr': 'S’inscrire au colloque 2027 de l’AMCIPP.', 'ar': 'التسجيل في ندوة الجمعية 2027.', 'en': 'Registering for AMCIPP’s 2027 conference.'},
 'colloque-programme': {'fr': 'Le programme du colloque 2027 de l’AMCIPP, le 6 mai 2027 à Rabat.', 'ar': 'برنامج ندوة الجمعية يوم 6 ماي 2027 بالرباط.', 'en': 'The programme of AMCIPP’s 2027 conference, 6 May 2027 in Rabat.'},
 'colloque-comites': {'fr': 'La coordination, le comité scientifique et le comité d’organisation du colloque 2027 de l’AMCIPP.',
                      'ar': 'تنسيق ندوة الجمعية 2027 ولجنتها العلمية ولجنتها التنظيمية.',
                      'en': 'The coordination, scientific committee and organising committee of AMCIPP’s 2027 conference.'},
}
