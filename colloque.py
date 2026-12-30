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
LIVE = True           # switched on by M. Laarabi on 30 Dec 2026
SHOW = LIVE or os.environ.get('AMCIPP_COLLOQUE_PREVIEW') == '1'

PLATFORM = ''          # https://<short name>.sciencesconf.org once validated by the CCSD
MAIL = 'colloque@amcipp.org'  # forwarding address, created in Porkbun (M. Laarabi, 30 Dec 2026)
LAUNCH = '2027-01-04'  # the call goes out on this day
ANNOUNCED = '2026-12-30'  # the section went online, and the news item is dated, on this day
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
 'umi-encg': {'fr': 'ENCG Meknès, Université Moulay Ismaïl', 'en': 'ENCG Meknes, Moulay Ismail University', 'ar': 'المدرسة الوطنية للتجارة والتسيير مكناس، جامعة مولاي إسماعيل'},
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
# Idriss El Abbassi (FSJES Agdal), written "Driss" in the list; Barka (INPT) as the list gives him; Quarquach
# with no institution, none being given or found; El Oubani (ENCG Meknès), as M. Laarabi gave it on 30 Dec 2026.
COORD = [('Redouan', 'Abdenour', 'um5-agdal'), ('Mohammed', 'Bijou', 'um5-agdal')]
SCI = [
 ('Redouan', 'Abdenour', 'um5-agdal'), ('Hicham', 'Baddi', 'um5-sale'), ('Abdelhafid', 'Barka', 'inpt'),
 ('Mohamed', 'Benchekara', 'umi-meknes'), ('Mohammed', 'Bijou', 'um5-agdal'), ('Abdellatif', 'Chatri', 'um5-agdal'),
 ('Benaissa', 'Chidmi', 'ttu'), ('Atman', 'Dkhissi', 'uit-feg'), ('Ilhame', 'Dkhissi', 'uir'),
 ('Hicham', 'Drissi', 'encg-casa'), ('Idriss', 'El Abbassi', 'um5-agdal'), ('Ahmed', 'El Oubani', 'umi-encg'),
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

# Fourteen short pages, one subject each. The first row of tabs holds eight; the call's pages and the practical pages
# have their own second row (GROUPS), the first page of each group being the one its first-row tab opens.
KEYS = ['colloque', 'colloque-appel', 'colloque-axes', 'colloque-soumettre', 'colloque-modeles', 'colloque-dates', 'colloque-publication',
        'colloque-conferenciers', 'colloque-programme', 'colloque-inscription', 'colloque-pratique', 'colloque-faq',
        'colloque-comites', 'colloque-partenaires']
NAV = ['colloque', 'colloque-appel', 'colloque-conferenciers', 'colloque-programme', 'colloque-inscription', 'colloque-pratique',
       'colloque-comites', 'colloque-partenaires']
GROUPS = {'colloque-appel': ['colloque-appel', 'colloque-axes', 'colloque-soumettre', 'colloque-modeles', 'colloque-dates', 'colloque-publication'],
          'colloque-pratique': ['colloque-pratique', 'colloque-faq']}
SLUGS = {'fr': {'colloque': 'colloque-2027', 'colloque-appel': 'colloque-2027/appel-a-contributions', 'colloque-axes': 'colloque-2027/axes',
                'colloque-soumettre': 'colloque-2027/soumettre', 'colloque-modeles': 'colloque-2027/modeles', 'colloque-dates': 'colloque-2027/dates-importantes',
                'colloque-publication': 'colloque-2027/publication', 'colloque-conferenciers': 'colloque-2027/conferenciers',
                'colloque-programme': 'colloque-2027/programme', 'colloque-inscription': 'colloque-2027/inscription',
                'colloque-pratique': 'colloque-2027/informations-pratiques', 'colloque-faq': 'colloque-2027/questions-frequentes',
                'colloque-comites': 'colloque-2027/comites', 'colloque-partenaires': 'colloque-2027/partenaires'},
         'en': {'colloque': 'conference-2027', 'colloque-appel': 'conference-2027/call-for-papers', 'colloque-axes': 'conference-2027/themes',
                'colloque-soumettre': 'conference-2027/submission', 'colloque-modeles': 'conference-2027/templates', 'colloque-dates': 'conference-2027/key-dates',
                'colloque-publication': 'conference-2027/publication', 'colloque-conferenciers': 'conference-2027/keynote-speakers',
                'colloque-programme': 'conference-2027/programme', 'colloque-inscription': 'conference-2027/registration',
                'colloque-pratique': 'conference-2027/practical-information', 'colloque-faq': 'conference-2027/faq',
                'colloque-comites': 'conference-2027/committees', 'colloque-partenaires': 'conference-2027/partners'}}
UI = {
 'fr': {'tba': 'À annoncer', 'aria': 'Pages du colloque', 'aria2': 'Pages de cette partie', 'open': 'Ouvrir la plateforme du colloque', 'past': 'passé',
        'ics': 'Ajouter ces dates à mon agenda', 'ics_s': 'fichier .ics',
        'nav': {'colloque': 'Le colloque', 'colloque-appel': 'Appel à contributions', 'colloque-conferenciers': 'Conférenciers',
                'colloque-programme': 'Programme', 'colloque-inscription': 'Inscription', 'colloque-pratique': 'Informations pratiques',
                'colloque-comites': 'Comités', 'colloque-partenaires': 'Partenaires'},
        'sub': {'colloque-appel': 'Argumentaire', 'colloque-axes': 'Axes', 'colloque-soumettre': 'Soumettre', 'colloque-modeles': 'Modèles', 'colloque-dates': 'Dates importantes',
                'colloque-publication': 'Publication', 'colloque-pratique': 'Lieu et accès', 'colloque-faq': 'Questions fréquentes'}},
 'ar': {'tba': 'يُعلَن عنه لاحقًا', 'aria': 'صفحات الندوة', 'aria2': 'صفحات هذا الجزء', 'open': 'فتح منصة الندوة', 'past': 'انقضى',
        'ics': 'إضافة هذه المواعيد إلى مفكرتي', 'ics_s': 'ملف ics.',
        'nav': {'colloque': 'الندوة', 'colloque-appel': 'الدعوة إلى المساهمة', 'colloque-conferenciers': 'المحاضرون المدعوون',
                'colloque-programme': 'البرنامج', 'colloque-inscription': 'التسجيل', 'colloque-pratique': 'معلومات عملية',
                'colloque-comites': 'اللجان', 'colloque-partenaires': 'الشركاء'},
        'sub': {'colloque-appel': 'الورقة التأطيرية', 'colloque-axes': 'المحاور', 'colloque-soumettre': 'تقديم مقترح', 'colloque-modeles': 'النماذج', 'colloque-dates': 'المواعيد المهمة',
                'colloque-publication': 'النشر', 'colloque-pratique': 'المكان والوصول', 'colloque-faq': 'أسئلة متكررة'}},
 'en': {'tba': 'To be announced', 'aria': 'Conference pages', 'aria2': 'Pages in this part', 'open': 'Open the conference platform', 'past': 'passed',
        'ics': 'Add these dates to my calendar', 'ics_s': '.ics file',
        'nav': {'colloque': 'Conference home', 'colloque-appel': 'Call for papers', 'colloque-conferenciers': 'Keynote speakers',
                'colloque-programme': 'Programme', 'colloque-inscription': 'Registration', 'colloque-pratique': 'Practical information',
                'colloque-comites': 'Committees', 'colloque-partenaires': 'Partners'},
        'sub': {'colloque-appel': 'Rationale', 'colloque-axes': 'Themes', 'colloque-soumettre': 'Submission', 'colloque-modeles': 'Templates', 'colloque-dates': 'Key dates',
                'colloque-publication': 'Publication', 'colloque-pratique': 'Venue and access', 'colloque-faq': 'FAQ'}},
}

# The countdown on the conference home runs to the first minute of the conference day in Rabat: 6 May 2027, 00:00, Moroccan
# time (UTC+1; Ramadan, when Morocco returns to UTC, ends in March 2027), i.e. 5 May 2027 at 23:00 UTC.
COUNT_TO = '2027-05-05T23:00:00Z'
COUNT = {
 'fr': {'h2': 'Jusqu’au colloque', 'units': ['jours', 'heures', 'minutes', 'secondes'], 'note': 'Jusqu’au jeudi 6 mai 2027, heure de Rabat.',
        'today': 'Le colloque se tient aujourd’hui à Rabat.', 'left': 'Il reste {n} jours avant le colloque.', 'one': 'Il reste un jour avant le colloque.',
        'aria': 'Compte à rebours jusqu’au colloque'},
 'ar': {'h2': 'حتى انعقاد الندوة', 'units': ['الأيام', 'الساعات', 'الدقائق', 'الثواني'], 'note': 'حتى يوم الخميس 6 ماي 2027، بتوقيت الرباط.',
        'today': 'تنعقد الندوة اليوم بالرباط.', 'left': 'تفصلنا {n} يومًا عن انعقاد الندوة.', 'one': 'يفصلنا يوم واحد عن انعقاد الندوة.',
        'aria': 'العد التنازلي حتى انعقاد الندوة'},
 'en': {'h2': 'Until the conference', 'units': ['days', 'hours', 'minutes', 'seconds'], 'note': 'Until Thursday 6 May 2027, Rabat time.',
        'today': 'The conference takes place in Rabat today.', 'left': '{n} days to go before the conference.', 'one': 'One day to go before the conference.',
        'aria': 'Countdown to the conference'},
}

# Pages with nothing in them yet; their tile on the conference home says so
TBA = ['colloque-conferenciers', 'colloque-inscription', 'colloque-partenaires']   # the programme has its date

# The conference home leads to every page through this grid: (page, title, one line)
HUB = {
 'fr': [('colloque-appel', 'Appel à contributions', 'L’argumentaire du colloque et l’appel en PDF, en trois langues.'),
        ('colloque-axes', 'Axes', 'Les contributions attendues et les huit axes de l’appel.'),
        ('colloque-soumettre', 'Soumettre une proposition', 'Le résumé étendu, l’évaluation en double aveugle et le dépôt.'),
        ('colloque-modeles', 'Modèles de texte', 'Les modèles Word et LaTeX du résumé étendu et du texte complet.'),
        ('colloque-dates', 'Dates importantes', 'Du 8 février, date limite des résumés, au colloque du 6 mai 2027.'),
        ('colloque-publication', 'Publication', 'Un ouvrage collectif ou un numéro spécial de la revue de l’AMCIPP.'),
        ('colloque-conferenciers', 'Conférenciers invités', 'Les conférences plénières, annoncées prochainement.'),
        ('colloque-programme', 'Programme', 'Le programme définitif, publié le lundi 26 avril 2027.'),
        ('colloque-inscription', 'Inscription', 'Les modalités d’inscription, publiées prochainement.'),
        ('colloque-pratique', 'Informations pratiques', 'Le lieu, les langues du colloque, l’accès à Rabat et le contact.'),
        ('colloque-faq', 'Questions fréquentes', 'Les réponses aux questions les plus courantes sur l’appel.'),
        ('colloque-comites', 'Comités', 'La coordination, le comité scientifique et le comité d’organisation.'),
        ('colloque-partenaires', 'Partenaires', 'Les partenaires institutionnels et scientifiques du colloque.')],
 'ar': [('colloque-appel', 'الدعوة إلى تقديم المساهمات', 'الورقة التأطيرية للندوة والدعوة بصيغة PDF، بثلاث لغات.'),
        ('colloque-axes', 'المحاور', 'المساهمات المنتظرة والمحاور الثمانية للدعوة.'),
        ('colloque-soumettre', 'تقديم مقترح', 'الملخص الموسع والتحكيم مزدوج السرية والإيداع.'),
        ('colloque-modeles', 'نماذج النصوص', 'نماذج Word وLaTeX للملخص الموسع وللنص الكامل.'),
        ('colloque-dates', 'المواعيد المهمة', 'من 8 فبراير، آخر أجل لتقديم الملخصات، إلى انعقاد الندوة يوم 6 ماي 2027.'),
        ('colloque-publication', 'النشر', 'كتاب جماعي أو عدد خاص من مجلة الجمعية.'),
        ('colloque-conferenciers', 'المحاضرون المدعوون', 'المحاضرات العامة، ويُعلَن عنها قريبًا.'),
        ('colloque-programme', 'البرنامج', 'البرنامج النهائي، ويُنشر يوم الاثنين 26 أبريل 2027.'),
        ('colloque-inscription', 'التسجيل', 'كيفيات التسجيل، وتُنشر قريبًا.'),
        ('colloque-pratique', 'معلومات عملية', 'مكان الانعقاد ولغات الندوة والوصول إلى الرباط والاتصال.'),
        ('colloque-faq', 'أسئلة متكررة', 'أجوبة عن أكثر الأسئلة شيوعًا حول الدعوة.'),
        ('colloque-comites', 'اللجان', 'التنسيق واللجنة العلمية واللجنة التنظيمية.'),
        ('colloque-partenaires', 'الشركاء', 'الشركاء المؤسساتيون والعلميون للندوة.')],
 'en': [('colloque-appel', 'Call for papers', 'The conference’s rationale and the call in PDF, in three languages.'),
        ('colloque-axes', 'Themes', 'The expected contributions and the eight themes of the call.'),
        ('colloque-soumettre', 'Submitting a proposal', 'The extended abstract, double-blind review and submission.'),
        ('colloque-modeles', 'Templates', 'Word and LaTeX templates for the extended abstract and the full paper.'),
        ('colloque-dates', 'Key dates', 'From the abstract deadline on 8 February to the conference on 6 May 2027.'),
        ('colloque-publication', 'Publication', 'An edited volume or a special issue of AMCIPP’s journal.'),
        ('colloque-conferenciers', 'Keynote speakers', 'The keynote lectures, to be announced soon.'),
        ('colloque-programme', 'Programme', 'The final programme, out on Monday 26 April 2027.'),
        ('colloque-inscription', 'Registration', 'How to register, to be published soon.'),
        ('colloque-pratique', 'Practical information', 'The venue, the conference languages, getting to Rabat and the contact.'),
        ('colloque-faq', 'Frequently asked questions', 'Answers to the most common questions about the call.'),
        ('colloque-comites', 'Committees', 'The coordination, the scientific committee and the organising committee.'),
        ('colloque-partenaires', 'Partners', 'The conference’s institutional and scientific partners.')],
}

# Questions with answers taken from the call alone; [[page|words]] links to a page of the site, {cmail} is the conference address
FAQ = {
 'fr': [('Quelles contributions sont attendues ?', 'Des évaluations de l’impact d’une politique, d’un programme ou d’une réforme mis en œuvre au Maroc, à l’aide de méthodes quantitatives d’inférence causale conformes aux standards internationaux. Les huit axes de l’appel figurent sur la page [[colloque-axes|Axes]].'),
        ('Sous quelle forme soumettre une proposition ?', 'Sous la forme d’un résumé étendu de 800 à 1 200 mots, hors références, en Word ou en PDF, avec trois à six mots-clés accompagnés des codes JEL et l’axe dans lequel il s’inscrit. La page [[colloque-soumettre|Soumettre]] en donne le détail.'),
        ('Dans quelle langue rédiger la proposition ?', 'En français, en anglais ou en arabe.'),
        ('Comment l’anonymat des auteurs est-il garanti ?', 'Chaque proposition est évaluée en double aveugle par deux membres du comité scientifique. Le nom et l’affiliation des auteurs n’apparaissent ni dans le texte ni dans les propriétés du fichier ; ils sont indiqués séparément lors du dépôt.'),
        ('Quand les décisions seront-elles communiquées ?', 'Le lundi 22 février 2027.'),
        ('Que doivent envoyer les auteurs retenus ?', 'Leur texte complet, de 6 000 à 9 000 mots, références et annexes comprises, au plus tard le lundi 12 avril 2027.'),
        ('Les textes seront-ils publiés ?', 'Après le colloque, les textes complets feront l’objet d’une seconde évaluation en double aveugle en vue de leur publication dans un ouvrage collectif ou dans un numéro spécial de la revue <i lang="en">Applied Economics and Policy Evaluation Review</i>. D’autres revues partenaires seront annoncées prochainement.'),
        ('Où et quand le colloque se tiendra-t-il ?', 'À Rabat, le jeudi 6 mai 2027. Le lieu précis sera communiqué prochainement.'),
        ('Comment s’inscrire au colloque ?', 'Les modalités d’inscription seront publiées sur la page [[colloque-inscription|Inscription]].'),
        ('À qui adresser une question ?', 'À l’adresse {cmail}.')],
 'ar': [('ما المساهمات المنتظرة؟', 'تقييمات لأثر سياسة أو برنامج أو إصلاح نُفّذ بالمغرب، باستعمال مناهج كمية للاستدلال السببي مطابقة للمعايير الدولية. وتعرض صفحة [[colloque-axes|المحاور]] المحاور الثمانية للدعوة.'),
        ('في أي شكل يُقدَّم المقترح؟', 'في شكل ملخص موسع من 800 إلى 1200 كلمة، دون احتساب المراجع، بصيغة Word أو PDF، مع ثلاث إلى ست كلمات مفتاحية مرفقة برموز JEL، والمحور الذي يندرج فيه. وتفصّل صفحة [[colloque-soumettre|تقديم مقترح]] ذلك.'),
        ('بأي لغة يُحرَّر المقترح؟', 'بالعربية أو الفرنسية أو الإنجليزية.'),
        ('كيف تُضمَن سرية هوية المؤلفين؟', 'يُحكَّم كل مقترح تحكيمًا مزدوج السرية من طرف عضوين في اللجنة العلمية. ولا تظهر أسماء المؤلفين ولا انتماءاتهم في النص ولا في خصائص الملف، بل تُذكَر على حدة عند الإيداع.'),
        ('متى تُعلَن القرارات؟', 'يوم الاثنين 22 فبراير 2027.'),
        ('ماذا يرسل المؤلفون المقبولون؟', 'نصوصهم الكاملة، من 6000 إلى 9000 كلمة بما فيها المراجع والملاحق، في أجل أقصاه يوم الاثنين 12 أبريل 2027.'),
        ('هل ستُنشر النصوص؟', 'بعد الندوة، تخضع النصوص الكاملة لتحكيم ثانٍ مزدوج السرية بهدف نشرها في كتاب جماعي أو في عدد خاص من مجلة <i lang="en" dir="ltr">Applied Economics and Policy Evaluation Review</i>. وسيُعلَن قريبًا عن مجلات شريكة أخرى.'),
        ('أين ومتى تنعقد الندوة؟', 'بالرباط، يوم الخميس 6 ماي 2027. وسيُعلَن قريبًا عن المكان المحدد.'),
        ('كيف يتم التسجيل في الندوة؟', 'ستُنشر كيفيات التسجيل في صفحة [[colloque-inscription|التسجيل]].'),
        ('إلى من تُوجَّه الأسئلة؟', 'إلى العنوان {cmail}.')],
 'en': [('What contributions are expected?', 'Evaluations of the impact of a policy, programme or reform implemented in Morocco, using quantitative methods of causal inference that meet international standards. The eight themes of the call are on the [[colloque-axes|Themes]] page.'),
        ('In what form is a proposal submitted?', 'As an extended abstract of 800 to 1,200 words, excluding references, in Word or PDF format, with three to six keywords and their JEL codes, and the theme of the call under which it falls. The [[colloque-soumettre|Submission]] page gives the details.'),
        ('In which language may a proposal be written?', 'French, English or Arabic.'),
        ('How is the authors’ anonymity protected?', 'Each proposal is reviewed double-blind by two members of the scientific committee. The authors’ names and affiliations appear neither in the text nor in the file’s properties; they are entered separately at submission.'),
        ('When will decisions be sent?', 'On Monday 22 February 2027.'),
        ('What do selected authors send?', 'Their full paper, of 6,000 to 9,000 words including references and appendices, by Monday 12 April 2027.'),
        ('Will the papers be published?', 'After the conference, the full papers will undergo a second double-blind review with a view to publication in an edited volume or in a special issue of <i>Applied Economics and Policy Evaluation Review</i>. Other partner journals will be announced soon.'),
        ('Where and when will the conference take place?', 'In Rabat, on Thursday 6 May 2027. The exact venue will be announced shortly.'),
        ('How do I register for the conference?', 'Registration details will be published on the [[colloque-inscription|Registration]] page.'),
        ('Who should questions be sent to?', 'To {cmail}.')],
}

# The call as the PDFs give it, word for word: the ten paragraphs of the argument and the 52 references, exported from
# the PDFs' own sources (call_pdf/tools/export_for_site.py) after the seven-session audit of 30 Dec 2026.
import json as _json
CALL = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'colloque_call.json'), encoding='utf-8'))

# The six PDFs of the call, in static/docs (copied from the audited files of 30 Dec 2026): (language of the document, kind, file, pages)
DOCS = [('fr', 'full', 'amcipp-2027-appel-a-contributions.pdf', 8), ('fr', 'short', 'amcipp-2027-appel-a-contributions-2-pages.pdf', 2),
        ('en', 'full', 'amcipp-2027-call-for-papers.pdf', 8), ('en', 'short', 'amcipp-2027-call-for-papers-2-pages.pdf', 2),
        ('ar', 'full', 'amcipp-2027-call-arabic.pdf', 8), ('ar', 'short', 'amcipp-2027-call-arabic-2-pages.pdf', 2)]
DOCS_UI = {
 'fr': {'lang': {'fr': 'Français', 'en': 'Anglais', 'ar': 'Arabe'}, 'full': 'Appel complet, {n} pages', 'short': 'Version courte, {n} pages',
        'size': 'PDF, {mb} Mo', 'refs': 'Afficher les {n} références'},
 'ar': {'lang': {'fr': 'بالفرنسية', 'en': 'بالإنجليزية', 'ar': 'بالعربية'}, 'full': 'الدعوة كاملة، {n} صفحات', 'short': 'الصيغة المختصرة، صفحتان',
        'size': 'PDF، {mb} ميغابايت', 'refs': 'عرض المراجع ({n})'},
 'en': {'lang': {'fr': 'French', 'en': 'English', 'ar': 'Arabic'}, 'full': 'Full call, {n} pages', 'short': 'Two-page version',
        'size': 'PDF, {mb} MB', 'refs': 'Show the {n} references'},
}

# The templates for the texts, in static/docs (built by tpl/word/build_docx.js and the LaTeX class amcipp.cls, 30 Dec 2026):
# (language of the template, kind, file); 'latex' is one archive holding the class and both texts of that language
TPL = [('fr', 'resume', 'amcipp-2027-modele-resume-etendu.docx'), ('fr', 'texte', 'amcipp-2027-modele-texte-complet.docx'),
       ('fr', 'latex', 'amcipp-2027-modele-latex.zip'),
       ('en', 'resume', 'amcipp-2027-template-extended-abstract.docx'), ('en', 'texte', 'amcipp-2027-template-full-paper.docx'),
       ('en', 'latex', 'amcipp-2027-latex-template.zip'),
       ('ar', 'resume', 'amcipp-2027-template-extended-abstract-arabic.docx'), ('ar', 'texte', 'amcipp-2027-template-full-paper-arabic.docx'),
       ('ar', 'latex', 'amcipp-2027-latex-template-arabic.zip')]
TPL_UI = {
 'fr': {'resume': 'Résumé étendu, Word', 'texte': 'Texte complet, Word', 'latex': 'LaTeX, les deux textes', 'docx': 'DOCX, {kb} Ko', 'zip': 'ZIP, {kb} Ko'},
 'ar': {'resume': 'الملخص الموسع، Word', 'texte': 'النص الكامل، Word', 'latex': 'LaTeX، النصان معًا', 'docx': 'DOCX، {kb} كيلوبايت', 'zip': 'ZIP، {kb} كيلوبايت'},
 'en': {'resume': 'Extended abstract, Word', 'texte': 'Full paper, Word', 'latex': 'LaTeX, both texts', 'docx': 'DOCX, {kb} KB', 'zip': 'ZIP, {kb} KB'},
}


def pages():
    """The conference's pages, in the shape of pages.P entries ('colloque': True gives them its masthead)."""
    C = {}
    lab = {'fr': 'Colloque 2027', 'ar': 'ندوة 2027', 'en': 'Conference 2027'}
    def pg(lang, title, dek, sections):
        return {'label': lab[lang], 'title': title, 'colloque': True, 'dek': dek, 'sections': sections}
    C['colloque'] = {
     'fr': {'label': 'Colloque 2027', 'title': TITLE['fr'], 'colloque': True, 'dek': 'Le colloque de l’AMCIPP se tient à Rabat le jeudi 6 mai 2027.', 'sections': [
      {'id': 'compte', 'h2': COUNT['fr']['h2'], 'countdown': True},
      {'id': 'presentation', 'h2': 'Le colloque', 'paras': [
        'Le colloque de l’AMCIPP présente et discute des évaluations d’impact rigoureuses de politiques et de programmes mis en œuvre au Maroc. Il entend rendre visible l’offre nationale d’évaluation, en particulier celle des universités, des centres de recherche et des jeunes chercheurs, et nourrir le dialogue entre chercheurs, évaluateurs, administrations, parlementaires et institutions nationales sur l’usage des preuves.']},
      {'id': 'pages', 'h2': 'Pages du colloque', 'hub': True}]},
     'ar': {'label': 'ندوة 2027', 'title': TITLE['ar'], 'colloque': True, 'dek': 'تنعقد ندوة الجمعية بالرباط يوم الخميس 6 ماي 2027.', 'sections': [
      {'id': 'compte', 'h2': COUNT['ar']['h2'], 'countdown': True},
      {'id': 'presentation', 'h2': 'الندوة', 'paras': [
        'تعرض ندوة الجمعية وتناقش تقييمات صارمة لأثر سياسات وبرامج نُفّذت بالمغرب. وتسعى إلى إبراز العرض الوطني في مجال التقييم، ولا سيما عرض الجامعات ومراكز البحث والباحثين الشباب، وإلى إغناء الحوار بين الباحثين والمقيّمين والإدارات والبرلمانيين والمؤسسات الوطنية حول استعمال الأدلة.']},
      {'id': 'pages', 'h2': 'صفحات الندوة', 'hub': True}]},
     'en': {'label': 'Conference 2027', 'title': TITLE['en'], 'colloque': True, 'dek': 'AMCIPP’s conference takes place in Rabat on Thursday 6 May 2027.', 'sections': [
      {'id': 'compte', 'h2': COUNT['en']['h2'], 'countdown': True},
      {'id': 'presentation', 'h2': 'The conference', 'paras': [
        'AMCIPP’s conference presents and discusses rigorous impact evaluations of policies and programmes implemented in Morocco. It aims to make the national supply of evaluation visible, in particular that of universities, research centres and early-career researchers, and to foster dialogue among researchers, evaluators, government departments, parliamentarians and national institutions on the use of evidence.']},
      {'id': 'pages', 'h2': 'Conference pages', 'hub': True}]},
    }
    C['colloque-appel'] = {
     'fr': pg('fr', 'Appel à contributions', 'L’argumentaire du colloque, et l’appel complet à télécharger en trois langues.', [
      {'id': 'documents', 'h2': 'Documents', 'docs': True},
      {'id': 'argumentaire', 'h2': 'Argumentaire', 'paras': CALL['fr']['argument']},
      {'id': 'references', 'h2': 'Références', 'refs': True}]),
     'ar': pg('ar', 'الدعوة إلى تقديم المساهمات', 'الورقة التأطيرية للندوة، والدعوة كاملة للتحميل بثلاث لغات.', [
      {'id': 'documents', 'h2': 'الوثائق', 'docs': True},
      {'id': 'argumentaire', 'h2': 'الورقة التأطيرية', 'paras': CALL['ar']['argument']},
      {'id': 'references', 'h2': 'المراجع', 'refs': True}]),
     'en': pg('en', 'Call for papers', 'The conference’s rationale, and the full call to download in three languages.', [
      {'id': 'documents', 'h2': 'Documents', 'docs': True},
      {'id': 'argumentaire', 'h2': 'Rationale', 'paras': CALL['en']['argument']},
      {'id': 'references', 'h2': 'References', 'refs': True}]),
    }
    C['colloque-axes'] = {
     'fr': pg('fr', 'Axes', 'Les contributions attendues et les huit axes de l’appel.', [
      {'id': 'contributions', 'h2': 'Contributions attendues', 'paras': [
        'Les contributions doivent évaluer l’impact d’une politique, d’un programme ou d’une réforme mis en œuvre au Maroc à l’aide de méthodes quantitatives d’inférence causale conformes aux standards internationaux. Elles expliciteront leur stratégie d’identification, en discuteront les hypothèses et présenteront des tests de robustesse. Les travaux sur l’hétérogénéité des effets, les mécanismes ou les conditions du passage à l’échelle sont particulièrement bienvenus.']},
      {'id': 'axes', 'h2': 'Axes', 'paras': ['Les propositions pourront notamment s’inscrire dans l’un des axes suivants.'], 'axes': True,
       'more': ('colloque-soumettre', 'Soumettre une proposition')}]),
     'ar': pg('ar', 'المحاور', 'المساهمات المنتظرة والمحاور الثمانية للدعوة.', [
      {'id': 'contributions', 'h2': 'المساهمات المنتظرة', 'paras': [
        'يجب أن تقيّم المساهمات أثر سياسة أو برنامج أو إصلاح نُفّذ بالمغرب باستعمال مناهج كمية للاستدلال السببي مطابقة للمعايير الدولية. وتوضّح استراتيجية التعرّف التي تعتمدها، وتناقش فرضياتها، وتقدّم اختبارات للمتانة. وتلقى الأعمال المتعلقة بتباين الآثار أو بآلياتها أو بشروط تعميم البرامج ترحيبًا خاصًا.']},
      {'id': 'axes', 'h2': 'المحاور', 'paras': ['ويمكن أن تندرج المقترحات، على سبيل المثال لا الحصر، في أحد المحاور التالية.'], 'axes': True,
       'more': ('colloque-soumettre', 'تقديم مقترح')}]),
     'en': pg('en', 'Themes', 'The expected contributions and the eight themes of the call.', [
      {'id': 'contributions', 'h2': 'Expected contributions', 'paras': [
        'Contributions must evaluate the impact of a policy, programme or reform implemented in Morocco using quantitative methods of causal inference that meet international standards. They will set out their identification strategy, discuss its assumptions and present robustness checks. Work on heterogeneous effects, mechanisms or the conditions for scaling up is particularly welcome.']},
      {'id': 'axes', 'h2': 'Themes', 'paras': ['Proposals may fall under one of the following themes, among others.'], 'axes': True,
       'more': ('colloque-soumettre', 'Submitting a proposal')}]),
    }
    C['colloque-soumettre'] = {
     'fr': {'label': 'Colloque 2027', 'title': 'Soumettre une proposition', 'colloque': True, 'dek': 'Ce que contient une proposition, comment elle est évaluée et comment la déposer.', 'sections': [
      {'id': 'proposition', 'h2': 'La proposition', 'items': [
        ('resume', 'Résumé étendu', 'De 800 à 1 200 mots, hors références. Il précise la question de recherche et sa contribution au regard des lacunes identifiées, la politique ou le programme évalué, les données, la stratégie d’identification, les principaux résultats, préliminaires le cas échéant, et leur intérêt pour l’action publique.'),
        ('mots-cles', 'Mots-clés', 'Trois à six, accompagnés des codes JEL.'),
        ('axe', 'Axe', 'L’un des huit axes de l’appel.'),
        ('langue', 'Langue', 'Français, anglais ou arabe.'),
        ('fichier', 'Fichier', 'Word ou PDF, anonyme.')], 'more': ('colloque-modeles', 'Modèles Word et LaTeX')},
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
        ('fichier', 'الملف', 'بصيغة Word أو PDF، دون أي إشارة إلى هوية المؤلفين.')], 'more': ('colloque-modeles', 'نماذج Word وLaTeX')},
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
        ('fichier', 'File', 'Word or PDF, anonymous.')], 'more': ('colloque-modeles', 'Word and LaTeX templates')},
      {'id': 'evaluation', 'h2': 'Double-blind review', 'paras': [
        'Each proposal is reviewed double-blind by two members of the scientific committee. The file is therefore anonymous: the authors’ names and affiliations appear neither in the text nor in the file’s properties. Each author’s name, affiliation, position and email address, and the name of the corresponding author, are entered separately at submission.',
        'Reviewers apply five criteria.'], 'criteria': True},
      {'id': 'depot', 'h2': 'Submitting the file', 'platform': True,
       'soon': {'kind': 'text', 'lead': 'Proposals are deposited on the conference platform, whose link will be published on this page.', 'more': 'Proposals are due by Monday 8 February 2027.'}},
      {'id': 'texte-complet', 'h2': 'After acceptance', 'paras': [
        'Selected authors send their full paper, of 6,000 to 9,000 words including references and appendices, by Monday 12 April 2027. After the conference, the full papers undergo a second double-blind review with a view to publication.']},
     ]},
    }
    C['colloque-modeles'] = {
     'fr': pg('fr', 'Modèles de texte', 'Les modèles Word et LaTeX du résumé étendu et du texte complet, en français, en arabe et en anglais.', [
      {'id': 'fichiers', 'h2': 'Fichiers', 'tpl': True},
      {'id': 'contenu', 'h2': 'Contenu des modèles', 'paras': [
        'Les modèles donnent aux textes du colloque une présentation commune : le bandeau du colloque avec l’axe choisi, le titre, les mots-clés et les codes JEL, le nombre de mots, une police Times de 12 points à double interligne, des lignes et des pages numérotées, des tableaux à trois filets et des équations numérotées. Les références suivent la 7<sup>e</sup> édition des normes de l’American Psychological Association (APA).',
        'Les modèles sont anonymes. Le modèle Word demande à Word de retirer le nom de l’auteur des propriétés du fichier à chaque enregistrement, et la classe LaTeX laisse vide le champ « Auteur » du PDF. Le nom et l’affiliation des auteurs sont indiqués séparément lors du dépôt.',
        'L’archive LaTeX contient la classe amcipp, un fichier de références au format biblatex et un exemple de chaque texte avec son PDF. Elle se compile avec pdfLaTeX ou XeLaTeX en français et en anglais, avec XeLaTeX en arabe, et la bibliographie avec biber.'],
       'more': ('colloque-soumettre', 'Soumettre une proposition')}]),
     'ar': pg('ar', 'نماذج النصوص', 'نماذج Word وLaTeX للملخص الموسع وللنص الكامل، بالعربية والفرنسية والإنجليزية.', [
      {'id': 'fichiers', 'h2': 'الملفات', 'tpl': True},
      {'id': 'contenu', 'h2': 'محتوى النماذج', 'paras': [
        'تمنح النماذج نصوص الندوة تقديمًا موحدًا: ترويسة الندوة مع المحور المختار، والعنوان، والكلمات المفتاحية ورموز JEL، وعدد الكلمات، وخط Times بحجم 12 نقطة مع تباعد مزدوج بين الأسطر، وترقيم الأسطر والصفحات، وجداول بثلاثة خطوط أفقية، ومعادلات مرقمة. وتتبع المراجع الطبعة السابعة من معايير الجمعية الأمريكية لعلم النفس (APA).',
        'والنماذج مجهولة الهوية: يطلب نموذج Word من البرنامج حذف اسم المؤلف من خصائص الملف عند كل حفظ، ويترك صنف LaTeX حقل «المؤلف» فارغًا في ملف PDF. ويُذكر اسم المؤلفين وانتماؤهم على حدة عند الإيداع.',
        'ويضم أرشيف LaTeX صنف المستند amcipp، وملف المراجع بصيغة biblatex، ومثالًا لكل نص مع ملف PDF الخاص به. ويُجمَّع بمحرك pdfLaTeX أو XeLaTeX بالفرنسية والإنجليزية، وبمحرك XeLaTeX بالعربية، وتُجمَّع قائمة المراجع ببرنامج biber.'],
       'more': ('colloque-soumettre', 'تقديم مقترح')}]),
     'en': pg('en', 'Templates', 'Word and LaTeX templates for the extended abstract and the full paper, in French, Arabic and English.', [
      {'id': 'fichiers', 'h2': 'Files', 'tpl': True},
      {'id': 'contenu', 'h2': 'Template contents', 'paras': [
        'The templates give the conference texts a common layout: the conference band with the chosen theme, the title, keywords and JEL codes, the word count, a 12-point Times font with double line spacing, numbered lines and pages, three-rule tables and numbered equations. References follow the seventh edition of the Publication Manual of the American Psychological Association (APA).',
        'The templates are anonymous. The Word template asks Word to remove the author’s name from the file’s properties at every save, and the LaTeX class leaves the PDF’s “Author” field empty. Authors’ names and affiliations are entered separately at submission.',
        'The LaTeX archive holds the amcipp class, a biblatex reference file and an example of each text with its PDF. It compiles with pdfLaTeX or XeLaTeX in French and English, with XeLaTeX in Arabic, and the bibliography with biber.'],
       'more': ('colloque-soumettre', 'Submitting a proposal')}]),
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
    C['colloque-dates'] = {
     'fr': pg('fr', 'Dates importantes', 'Le calendrier de l’appel et du colloque.', [{'id': 'calendrier', 'h2': 'Calendrier', 'cal': True, 'ics': True}]),
     'ar': pg('ar', 'المواعيد المهمة', 'الجدول الزمني للدعوة وللندوة.', [{'id': 'calendrier', 'h2': 'الجدول الزمني', 'cal': True, 'ics': True}]),
     'en': pg('en', 'Key dates', 'The timetable of the call and of the conference.', [{'id': 'calendrier', 'h2': 'Timetable', 'cal': True, 'ics': True}]),
    }
    C['colloque-publication'] = {
     'fr': pg('fr', 'Publication', 'La publication des meilleures contributions.', [
      {'id': 'publication', 'h2': 'Publication', 'pubcover': True, 'paras': [
        f'Après le colloque, les textes complets feront l’objet d’une seconde évaluation en double aveugle en vue de leur publication dans un ouvrage collectif ou dans un numéro spécial de la revue {_N}. Le calendrier de cette phase sera communiqué aux auteurs retenus. D’autres revues partenaires seront annoncées prochainement.'],
       'more': ('revue', 'La revue de l’AMCIPP')}]),
     'ar': pg('ar', 'النشر', 'نشر أفضل المساهمات.', [
      {'id': 'publication', 'h2': 'النشر', 'pubcover': True, 'paras': [
        f'بعد الندوة، تخضع النصوص الكاملة لتحكيم ثانٍ مزدوج السرية بهدف نشرها في كتاب جماعي أو في عدد خاص من مجلة {_NA}. وسيُبلَّغ المؤلفون المقبولون بالجدول الزمني لهذه المرحلة. وسيُعلَن قريبًا عن مجلات شريكة أخرى.'],
       'more': ('revue', 'مجلة الجمعية')}]),
     'en': pg('en', 'Publication', 'The publication of the best contributions.', [
      {'id': 'publication', 'h2': 'Publication', 'pubcover': True, 'paras': [
        f'After the conference, the full papers will undergo a second double-blind review with a view to publication in an edited volume or in a special issue of {_N}. The timetable for this stage will be sent to the selected authors. Other partner journals will be announced soon.'],
       'more': ('revue', 'AMCIPP’s journal')}]),
    }
    C['colloque-conferenciers'] = {
     'fr': pg('fr', 'Conférenciers invités', 'Les conférences plénières du colloque.', [
      {'id': 'pleniere', 'h2': 'Conférences plénières', 'soon': {'kind': 'list', 'lead': 'Les conférenciers invités seront annoncés sur cette page.'}}]),
     'ar': pg('ar', 'المحاضرون المدعوون', 'المحاضرات العامة للندوة.', [
      {'id': 'pleniere', 'h2': 'المحاضرات العامة', 'soon': {'kind': 'list', 'lead': 'سيُعلَن عن المحاضرين المدعوّين في هذه الصفحة.'}}]),
     'en': pg('en', 'Keynote speakers', 'The conference’s keynote lectures.', [
      {'id': 'pleniere', 'h2': 'Keynote lectures', 'soon': {'kind': 'list', 'lead': 'The invited speakers will be announced on this page.'}}]),
    }
    C['colloque-pratique'] = {
     'fr': pg('fr', 'Informations pratiques', 'Le lieu, les langues du colloque, l’accès à Rabat et le contact.', [
      {'id': 'essentiel', 'h2': 'L’essentiel', 'items': [
        ('lieu', 'Lieu', 'Rabat, le jeudi 6 mai 2027. Le lieu précis sera communiqué prochainement.'),
        ('langues', 'Langues', 'Les langues du colloque sont le français, l’anglais et l’arabe.'),
        ('acces', 'Accès à Rabat', 'L’aéroport de Rabat-Salé se trouve à environ 8 km de la ville, à laquelle des bus et des taxis le relient (<a href="https://www.onda.ma" rel="noopener">onda.ma</a>). En train, Rabat est desservie par les gares de Rabat-Ville et de Rabat-Agdal ; la seconde accueille le train à grande vitesse Al Boraq entre Tanger et Casablanca (<a href="https://www.oncf.ma" rel="noopener">oncf.ma</a>).'),
        ('hebergement', 'Hébergement', 'Les informations sur l’hébergement seront publiées sur cette page avec le lieu du colloque.'),
        ('contact', 'Contact', 'Pour toute question : {cmail}.')]}]),
     'ar': pg('ar', 'معلومات عملية', 'مكان الانعقاد ولغات الندوة والوصول إلى الرباط والاتصال.', [
      {'id': 'essentiel', 'h2': 'الأساسي', 'items': [
        ('lieu', 'المكان', 'الرباط، يوم الخميس 6 ماي 2027. وسيُعلَن قريبًا عن المكان المحدد.'),
        ('langues', 'اللغات', 'لغات الندوة هي العربية والفرنسية والإنجليزية.'),
        ('acces', 'الوصول إلى الرباط', 'يقع مطار الرباط سلا على بعد نحو 8 كيلومترات من المدينة، وتربطه بها الحافلات وسيارات الأجرة (<a href="https://www.onda.ma" rel="noopener" dir="ltr">onda.ma</a>). وبالقطار، تخدم الرباطَ محطتا الرباط المدينة والرباط أكدال، وتستقبل الثانيةُ القطار فائق السرعة «البراق» الرابط بين طنجة والدار البيضاء (<a href="https://www.oncf.ma" rel="noopener" dir="ltr">oncf.ma</a>).'),
        ('hebergement', 'الإقامة', 'ستُنشر المعلومات المتعلقة بالإقامة في هذه الصفحة مع مكان انعقاد الندوة.'),
        ('contact', 'الاتصال', 'للاستفسار: {cmail}.')]}]),
     'en': pg('en', 'Practical information', 'The venue, the conference languages, getting to Rabat and the contact.', [
      {'id': 'essentiel', 'h2': 'At a glance', 'items': [
        ('lieu', 'Venue', 'Rabat, on Thursday 6 May 2027. The exact venue will be announced shortly.'),
        ('langues', 'Languages', 'The languages of the conference are French, English and Arabic.'),
        ('acces', 'Getting to Rabat', 'Rabat–Salé airport is about 8 km from the city and linked to it by bus and taxi (<a href="https://www.onda.ma" rel="noopener">onda.ma</a>). By train, Rabat is served by the Rabat-Ville and Rabat-Agdal stations; Rabat-Agdal is a stop of the Al Boraq high-speed train between Tangier and Casablanca (<a href="https://www.oncf.ma" rel="noopener">oncf.ma</a>).'),
        ('hebergement', 'Accommodation', 'Information on accommodation will be published on this page with the venue.'),
        ('contact', 'Contact', 'Questions may be sent to {cmail}.')]}]),
    }
    C['colloque-faq'] = {
     'fr': pg('fr', 'Questions fréquentes', 'Les réponses aux questions les plus courantes sur l’appel et le colloque.', [{'id': 'questions', 'h2': 'Questions', 'faq': True}]),
     'ar': pg('ar', 'أسئلة متكررة', 'أجوبة عن أكثر الأسئلة شيوعًا حول الدعوة والندوة.', [{'id': 'questions', 'h2': 'الأسئلة', 'faq': True}]),
     'en': pg('en', 'Frequently asked questions', 'Answers to the most common questions about the call and the conference.', [{'id': 'questions', 'h2': 'Questions', 'faq': True}]),
    }
    C['colloque-partenaires'] = {
     'fr': pg('fr', 'Partenaires', 'Les partenaires institutionnels et scientifiques du colloque.', [
      {'id': 'partenaires', 'h2': 'Partenaires', 'soon': {'kind': 'text', 'lead': 'Les partenaires du colloque seront présentés sur cette page.'}}]),
     'ar': pg('ar', 'الشركاء', 'الشركاء المؤسساتيون والعلميون للندوة.', [
      {'id': 'partenaires', 'h2': 'الشركاء', 'soon': {'kind': 'text', 'lead': 'سيُقدَّم شركاء الندوة في هذه الصفحة.'}}]),
     'en': pg('en', 'Partners', 'The conference’s institutional and scientific partners.', [
      {'id': 'partenaires', 'h2': 'Partners', 'soon': {'kind': 'text', 'lead': 'The conference partners will be presented on this page.'}}]),
    }
    return C


BLURB = {
 'colloque-axes': {'fr': 'Les contributions attendues et les huit axes de l’appel à contributions du colloque 2027 de l’AMCIPP.',
                  'ar': 'المساهمات المنتظرة والمحاور الثمانية للدعوة إلى المساهمة في ندوة الجمعية 2027.',
                  'en': 'The expected contributions and the eight themes of the call for papers for AMCIPP’s 2027 conference.'},
 'colloque-dates': {'fr': 'Les dates importantes du colloque 2027 de l’AMCIPP, du 8 février au 6 mai 2027.',
                   'ar': 'المواعيد المهمة لندوة الجمعية 2027، من 8 فبراير إلى 6 ماي 2027.',
                   'en': 'Key dates of AMCIPP’s 2027 conference, from 8 February to 6 May 2027.'},
 'colloque-publication': {'fr': 'La publication des meilleures contributions du colloque 2027 de l’AMCIPP.',
                         'ar': 'نشر أفضل مساهمات ندوة الجمعية 2027.', 'en': 'The publication of the best contributions to AMCIPP’s 2027 conference.'},
 'colloque-conferenciers': {'fr': 'Les conférenciers invités du colloque 2027 de l’AMCIPP.', 'ar': 'المحاضرون المدعوون في ندوة الجمعية 2027.',
                           'en': 'The keynote speakers of AMCIPP’s 2027 conference.'},
 'colloque-pratique': {'fr': 'Informations pratiques sur le colloque 2027 de l’AMCIPP : lieu, langues, accès à Rabat, contact.',
                      'ar': 'معلومات عملية عن ندوة الجمعية 2027: المكان واللغات والوصول إلى الرباط والاتصال.',
                      'en': 'Practical information on AMCIPP’s 2027 conference: venue, languages, getting to Rabat, contact.'},
 'colloque-faq': {'fr': 'Questions fréquentes sur l’appel à contributions et le colloque 2027 de l’AMCIPP.',
                 'ar': 'أسئلة متكررة حول الدعوة إلى المساهمة وندوة الجمعية 2027.', 'en': 'Frequently asked questions about the call for papers and AMCIPP’s 2027 conference.'},
 'colloque-partenaires': {'fr': 'Les partenaires du colloque 2027 de l’AMCIPP.', 'ar': 'شركاء ندوة الجمعية 2027.', 'en': 'The partners of AMCIPP’s 2027 conference.'},
 'colloque': {'fr': 'Le colloque 2027 de l’AMCIPP à Rabat, le 6 mai 2027 : évaluations d’impact de politiques et de programmes mis en œuvre au Maroc.',
              'ar': 'ندوة الجمعية بالرباط يوم 6 ماي 2027: تقييمات أثر سياسات وبرامج نُفّذت بالمغرب.',
              'en': 'AMCIPP’s 2027 conference in Rabat on 6 May 2027: impact evaluations of policies and programmes implemented in Morocco.'},
 'colloque-appel': {'fr': 'L’appel à contributions du colloque 2027 de l’AMCIPP : argumentaire, références et documents à télécharger.',
                    'ar': 'الدعوة إلى تقديم المساهمات في ندوة الجمعية 2027: الورقة التأطيرية والمراجع والوثائق.',
                    'en': 'The call for papers for AMCIPP’s 2027 conference: rationale, references and documents to download.'},
 'colloque-soumettre': {'fr': 'Soumettre une proposition au colloque 2027 de l’AMCIPP : résumé étendu, évaluation en double aveugle, dépôt.',
                        'ar': 'تقديم مقترح لندوة الجمعية 2027: الملخص الموسع والتحكيم مزدوج السرية والإيداع.',
                        'en': 'Submitting a proposal to AMCIPP’s 2027 conference: extended abstract, double-blind review, submission.'},
 'colloque-modeles': {'fr': 'Les modèles Word et LaTeX du résumé étendu et du texte complet pour le colloque 2027 de l’AMCIPP, en trois langues.',
                      'ar': 'نماذج Word وLaTeX للملخص الموسع وللنص الكامل في ندوة الجمعية 2027، بثلاث لغات.',
                      'en': 'Word and LaTeX templates for the extended abstract and the full paper of AMCIPP’s 2027 conference, in three languages.'},
 'colloque-inscription': {'fr': 'S’inscrire au colloque 2027 de l’AMCIPP.', 'ar': 'التسجيل في ندوة الجمعية 2027.', 'en': 'Registering for AMCIPP’s 2027 conference.'},
 'colloque-programme': {'fr': 'Le programme du colloque 2027 de l’AMCIPP, le 6 mai 2027 à Rabat.', 'ar': 'برنامج ندوة الجمعية يوم 6 ماي 2027 بالرباط.', 'en': 'The programme of AMCIPP’s 2027 conference, 6 May 2027 in Rabat.'},
 'colloque-comites': {'fr': 'La coordination, le comité scientifique et le comité d’organisation du colloque 2027 de l’AMCIPP.',
                      'ar': 'تنسيق ندوة الجمعية 2027 ولجنتها العلمية ولجنتها التنظيمية.',
                      'en': 'The coordination, scientific committee and organising committee of AMCIPP’s 2027 conference.'},
}
