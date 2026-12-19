#!/usr/bin/env python3
"""Saud Bin Dawood — personal site. Arabic default (/), English at /en/.
Each text pair is (Arabic, English). Run: python3 build.py"""
import os, sys, shutil
sys.path.insert(0, '/home/claude/sites/lib')
from common import *

SLUG = 'saud-bin-dawood'
BASE = 'https://nouraldeentofi.github.io/saud-bin-dawood/'
OUT = f'/home/claude/repos/{SLUG}'
SRC = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = 'https://www.linkedin.com/in/saud-bin-dawood-pmp-psm-cct-prince2-capm-a8959b180/'
NEWSLETTER = LINKEDIN + 'recent-activity/newsletter/'
LANG = 'ar'

def T(ar, en):
    return ar if LANG == 'ar' else en

NAV = [('letter', ('رسالة', 'Letter')), ('windows', ('المسيرة', 'Career')), ('newsletter', ('نافذة الرؤية', 'The newsletter')),
       ('plaques', ('الشهادات', 'Credentials')), ('contact', ('تواصل', 'Contact'))]

ROLES = [
    (('2025 – الآن', '2025 – now'), ('قطاع التخطيط', 'Planning Sector'), ('مركز مشاريع البنية التحتية بمنطقة الرياض', 'Riyadh Infrastructure Projects Center'),
     ('في الجهة التي تنسّق مشاريع البنية التحتية في العاصمة.', 'At the centre that coordinates infrastructure projects in the capital.')),
    (('2023 – 2025', '2023 – 2025'), ('مدير إدارة المشاريع', 'Project Management Manager'), ('مركز التأمين الصحي الوطني', 'Center for National Health Insurance'),
     ('مكتب إدارة المشاريع المؤسسي: كراسات الطلب، وميثاق المشروع وخططه، وتقارير أسبوعية للإدارة العليا.', 'Enterprise PMO: RFPs, project charters and plans, and weekly status reports to top management.')),
    (('2022', '2022'), ('رئيس جدولة العمليات', 'Head of Operations Scheduling'), ('شركة الغاز والتصنيع الأهلية', 'GASCO'),
     ('جدولة العمليات في الرياض.', 'Operations scheduling in Riyadh.')),
    (('2020 – 2022', '2020 – 2022'), ('أخصائي عمليات', 'Operations Specialist'), ('شركة المياه الوطنية', 'National Water Company'),
     ('منظومة تشغيل جديدة فُعّلت في كل محطات تعبئة المياه في المملكة، ومتابعة أدائها يوميًا.', 'A new operating system rolled out to every water filling station in the Kingdom, followed daily.')),
    (('2018', '2018'), ('مهندس مدني متدرب', 'Intern Civil Engineer'), ('أمانة منطقة الرياض', 'Riyadh Municipality'),
     ('الإشراف في الموقع على رصف ثلاثة أحياء غرب الرياض.', 'On-site supervision of paving works in three neighbourhoods west of Riyadh.')),
]

EDITIONS = [
    ('الرياض.. وإدارة تطوير البنية التحتية', 'Riyadh and infrastructure development'),
    ('النافذة على عسير', 'A window on Asir'),
    ('اكسبو: مكعب الرياض وإيفيل باريس', 'Expo: the Riyadh Cube and Paris’s Eiffel'),
    ('التكلفة الغارقة.. التوقيت الغروبي.. ومصطلحات اقتصادية', 'Sunk cost, sunset time and other economic terms'),
    ('لمحات من البيت النجدي قديمًا', 'Glimpses of the old Najdi house'),
    ('«وعند المطاف وفي المروتين»', '“By the Tawaf and the two Marwas”'),
    ('الاستراتيجية الوطنية للبيئة', 'The National Environment Strategy'),
    ('كود الطرق السعودي.. التعرية والتجوية في التربة', 'The Saudi Highway Code: soil erosion and weathering'),
    ('الهندسة القيمية.. اسم الجمع في العربية.. المال وسيط', 'Value engineering, Arabic collective nouns, money as a medium'),
    ('الاتفاقيات.. النسبية اللغوية.. والتفكير', 'Agreements, linguistic relativity and thinking'),
]

PLAQUES = [
    ('PMP', ('محترف إدارة المشاريع', 'Project Management Professional')),
    ('PRINCE2', ('محترف PRINCE2', 'PRINCE2 Professional')),
    ('PSM', ('سكرم ماستر محترف', 'Professional Scrum Master')),
    ('CAPM', ('مشارك معتمد في إدارة المشاريع', 'Certified Associate in Project Management')),
    ('CCT', ('فني تكاليف معتمد', 'Certified Cost Technician')),
    ('KPIs', ('ممارس معتمد لمؤشرات الأداء · 2026', 'KPIs Certified Practitioner · 2026')),
]

def faq():
    return [
        (T('من هو سعود بن داود؟', 'Who is Saud Bin Dawood?'),
         T('مهندس مدني من جامعة الملك سعود ومدير مشاريع معتمد (PMP وPRINCE2 وPSM وCAPM وCCT)، يعمل في قطاع التخطيط بمركز مشاريع البنية التحتية بمنطقة الرياض، ويكتب نشرة «نافذة الرؤية» الشهرية على لينكدإن.',
           'A civil engineer from King Saud University and certified project manager (PMP, PRINCE2, PSM, CAPM, CCT) in the Planning Sector of the Riyadh Infrastructure Projects Center. He writes the monthly LinkedIn newsletter «نافذة الرؤية».')),
        (T('ما هي نشرة «نافذة الرؤية»؟', 'What is «نافذة الرؤية»?'),
         T('نشرة شهرية على لينكدإن تسلط الضوء على ما تحقق من نجاحات وطنية، ولها أكثر من 1,800 مشترك.', 'A monthly LinkedIn newsletter on Saudi national achievements, with more than 1,800 subscribers.')),
        (T('كيف أتواصل معه؟', 'How can I reach him?'),
         T('برسالة على لينكدإن.', 'Through a message on LinkedIn.')),
    ]

def window_svg(cls=''):
    return f'''<svg class="wsvg {cls}" viewBox="0 0 60 72" aria-hidden="true"><path d="M8 20 L14 8 L20 20Z M24 20 L30 8 L36 20Z M40 20 L46 8 L52 20Z" class="vent"/><rect x="6" y="26" width="48" height="40" rx="2" class="frame"/><path d="M30 26V66M6 46H54" class="bar"/></svg>'''

def page():
    pre = '' if LANG == 'ar' else '../'
    other = 'en' if LANG == 'ar' else 'ar'
    name = T('سعود بن داود', 'Saud Bin Dawood')
    title = T('سعود بن داود · مهندس مدني ومدير مشاريع · كاتب نشرة نافذة الرؤية', 'Saud Bin Dawood · Civil Engineer & Project Manager · Writer of «نافذة الرؤية»')
    desc = T('سعود بن داود، مهندس مدني ومدير مشاريع معتمد (PMP وPRINCE2 وPSM)، يعمل في قطاع التخطيط بمركز مشاريع البنية التحتية بمنطقة الرياض، ويكتب نشرة «نافذة الرؤية» الشهرية.',
             'Saud Bin Dawood, civil engineer and certified project manager (PMP, PRINCE2, PSM) in the Planning Sector of the Riyadh Infrastructure Projects Center, and writer of the monthly newsletter «نافذة الرؤية».')
    url = BASE + ('' if LANG == 'ar' else 'en/')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Person', '@id': BASE + '#person', 'name': 'Saud Bin Dawood',
         'alternateName': ['سعود بن داود', 'سعود بن داوود', 'سعود داود', 'Saud bin Dawood', 'Saud BinDawood', 'Saud Bin Dawod', 'Saud Bin Dawood PMP'],
         'jobTitle': T('قطاع التخطيط، مركز مشاريع البنية التحتية بمنطقة الرياض', 'Planning Sector, Riyadh Infrastructure Projects Center'),
         'description': desc, 'image': BASE + 'assets/saud-900.webp', 'url': BASE,
         'worksFor': {'@type': 'GovernmentOrganization', 'name': 'Riyadh Infrastructure Projects Center (RIPC)'},
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Riyadh', 'addressCountry': 'SA'},
         'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'King Saud University'},
         'hasOccupation': [{'@type': 'Occupation', 'name': n} for n in ['Civil Engineer', 'Project Manager', 'Infrastructure Planner', 'PMO Manager', 'مهندس مدني', 'مدير مشاريع', 'مخطط بنية تحتية']],
         'knowsAbout': ['Project management', 'PMO', 'Infrastructure planning', 'Civil engineering', 'Scrum', 'PRINCE2', 'Cost control', 'KPIs', 'Value engineering', 'Saudi Vision 2030', 'إدارة المشاريع', 'البنية التحتية', 'الهندسة المدنية'],
         'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': p[0]} for p in PLAQUES],
         'knowsLanguage': ['ar', 'en'], 'sameAs': [LINKEDIN]},
        {'@type': 'WebSite', 'url': BASE, 'name': 'Saud Bin Dawood', 'inLanguage': ['ar', 'en']},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq()]}]}

    nav = ''.join(f'<a href="#{i}">{esc(T(*t))}</a>' for i, t in NAV)
    shut_nav = ''.join(f'<li style="--i:{k}"><a href="#{i}">{esc(T(*t))}</a></li>' for k, (i, t) in enumerate(NAV))
    windows = ''.join(f'''<li class="win" data-reveal style="--d:{k*140}ms"><div class="win-frame"><div class="win-in"><p class="w-yr">{esc(T(*r[0]))}</p><h3>{esc(T(*r[1]))}</h3><p class="w-org">{esc(T(*r[2]))}</p><p class="w-note">{esc(T(*r[3]))}</p></div><span class="sh sh-a" aria-hidden="true"></span><span class="sh sh-b" aria-hidden="true"></span></div><div class="vents" aria-hidden="true"></div></li>''' for k, r in enumerate(ROLES))
    eds = ''.join(f'<li class="ed" data-reveal style="--d:{(k%5)*70}ms"><a href="{NEWSLETTER}" target="_blank" rel="noopener">{window_svg()}<span class="ed-t" lang="ar" dir="rtl">{esc(e[0])}</span>{"" if LANG=="ar" else f"<span class=ed-en>{esc(e[1])}</span>"}</a></li>' for k, e in enumerate(EDITIONS))
    plaques = ''.join(f'<li class="plq" data-reveal style="--d:{k*70}ms"><span class="plq-code" dir="ltr">{p[0]}</span><span class="plq-name">{esc(T(*p[1]))}</span></li>' for k, p in enumerate(PLAQUES))
    faqs = ''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq())

    return f'''<!doctype html>
<html lang="{LANG}" dir="{'rtl' if LANG=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add('js')</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{BASE}"><link rel="alternate" hreflang="en" href="{BASE}en/"><link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="profile"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg"><meta property="og:locale" content="{'ar_SA' if LANG=='ar' else 'en_US'}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#efe4d3">
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}assets/fonts/almarai-{'arabic' if LANG=='ar' else 'latin'}-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/{'aref-ruqaa-arabic-700-normal.woff2' if LANG=='ar' else 'spectral-latin-600-normal.woff2'}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/style.css">
{jsonld(ld)}
</head>
<body>
<a class="skip" href="#letter">{T('تخطَّ إلى المحتوى', 'Skip to content')}</a>
<header class="mast" data-header>
  <div class="mast-in">
    <a class="mast-name" href="#top">{esc(name)}</a>
    <p class="dateline">{T('الرياض · مهندس مدني · مدير مشاريع · كاتب', 'Riyadh · Civil engineer · Project manager · Writer')}</p>
    <nav class="mast-nav" aria-label="{T('أقسام الصفحة', 'Page sections')}">{nav}</nav>
    <a class="lang" href="{'en/' if LANG=='ar' else '../'}" data-lang-switch="{other}" lang="{other}" hreflang="{other}">{'English' if LANG=='ar' else 'العربية'}</a>
    <button class="lattice" type="button" aria-expanded="false" aria-controls="shutters" aria-label="{T('القائمة', 'Menu')}"><span class="lt" aria-hidden="true"><i></i><i></i><i></i><i></i></span></button>
  </div>
</header>
<div class="shutters" id="shutters" role="dialog" aria-modal="true" aria-label="{T('القائمة', 'Menu')}" hidden>
  <span class="leaf la" aria-hidden="true"></span><span class="leaf lb" aria-hidden="true"></span>
  <div class="sh-menu"><ol>{shut_nav}</ol>
    <div class="sh-foot"><a class="lang2" href="{'en/' if LANG=='ar' else '../'}" data-lang-switch="{other}">{'English' if LANG=='ar' else 'العربية'}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">{icon('linkedin','ico',20)} {T('لينكدإن', 'LinkedIn')}</a></div>
    <button class="sh-close" type="button" aria-label="{T('إغلاق القائمة', 'Close menu')}">{icon('close','ico',24)}</button>
  </div>
</div>
<main id="top">
<section class="hero">
  <div class="beam" aria-hidden="true" data-live></div><div class="rays" aria-hidden="true"></div><canvas class="dust" aria-hidden="true" data-live></canvas>
  <div class="hero-in">
    <div class="hero-txt">
      <p class="opener" data-in style="--d:120ms">{T('بعد التحية والسلام..', 'Greetings, and peace be upon you..')}</p>
      <h1 data-in style="--d:240ms">{esc(name)}</h1>
      <p class="sub" data-in style="--d:380ms">{T('أنا مهندس مدني أخطط لمشاريع البنية التحتية في الرياض، وأكتب كل شهر نافذةً على ما تحقق.', 'A civil engineer planning infrastructure projects in Riyadh. Every month I open a window on what the country has achieved.')}</p>
      <div class="cta" data-in style="--d:500ms">
        <a class="btn teal" href="{NEWSLETTER}" target="_blank" rel="noopener">{icon('bell','ico',20)} {T('اقرأ «نافذة الرؤية»', 'Read «نافذة الرؤية»')}</a>
        <a class="btn wood" href="#contact">{T('اكتب لي', 'Write to me')}</a>
      </div>
    </div>
    <figure class="hwin" data-in style="--d:200ms">
      <div class="hw-vents" aria-hidden="true"></div>
      <div class="hw-frame">
        <img src="{pre}assets/saud-480.webp" srcset="{pre}assets/saud-480.webp 480w, {pre}assets/saud-900.webp 512w" sizes="(max-width:700px) 62vw, 340px" width="480" height="480" alt="{T('صورة سعود بن داود', 'Portrait of Saud Bin Dawood')}" fetchpriority="high">
        <span class="sh sh-a" aria-hidden="true"></span><span class="sh sh-b" aria-hidden="true"></span>
      </div>
      <figcaption class="sill"><span>{T('مركز مشاريع البنية التحتية بمنطقة الرياض', 'Riyadh Infrastructure Projects Center')}</span></figcaption>
    </figure>
  </div>
</section>

<section class="letter-sec" id="letter">
  <div class="wrap narrow">
    <article class="letter" data-reveal>
      <p class="l-open">{T('القارئ الكريم،', 'Dear reader,')}</p>
      <p>{T('أنا سعود، مهندس مدني من جامعة الملك سعود. بدأت متدربًا في مواقع رصف الطرق غرب الرياض، ثم تنقّلت بين المياه والغاز والصحة، وأعمل اليوم في قطاع التخطيط بمركز مشاريع البنية التحتية بمنطقة الرياض.',
            'I am Saud, a civil engineer from King Saud University. I started as an intern on paving sites west of Riyadh, then moved through water, gas and health, and today I work in the Planning Sector of the Riyadh Infrastructure Projects Center.')}</p>
      <p>{T('أحمل شهادات PMP وPRINCE2 وPSM وCAPM وCCT، وأكتب نشرة شهرية اسمها «نافذة الرؤية».', 'I hold the PMP, PRINCE2, PSM, CAPM and CCT certifications, and I write a monthly newsletter called «نافذة الرؤية».')}</p>
      <blockquote class="q"><p>{T('«لم يعد جدواها الفني والمالي كافيًا لتبنيها.. بل صدق العاملين عليها وجدارتهم لأخذ الثقة هي الركيزة الأساسية الأهم.»', '“Technical and financial feasibility are no longer enough to adopt a product.. the honesty of the people behind it, and their worthiness of trust, is the most important pillar.”')}</p><cite>{T('من منشور له على لينكدإن', 'From one of his LinkedIn posts')}</cite></blockquote>
    </article>
  </div>
</section>

<section class="sec windows" id="windows">
  <div class="wrap">
    <div class="sec-head" data-reveal><h2>{T('خمس نوافذ على مسيرة واحدة', 'Five windows on one career')}</h2><p>{T('تنفتح كل نافذة حين تصل إليها.', 'Each window opens as you reach it.')}</p></div>
    <ol class="wall">{windows}</ol>
  </div>
</section>

<section class="sec newsletter" id="newsletter">
  <div class="wrap">
    <div class="nl-head" data-reveal>
      <button class="bell" type="button" aria-label="{T('اسمع الجرس', 'Ring the bell')}">{icon('bell','ico',34)}</button>
      <div><h2 class="nl-title">{T('نافذة الرؤية', '«نافذة الرؤية»')}</h2>
      <p>{T('نافذة يدق جرسها مرةً في كل شهر، تسلط الضوء على ما تحقق من نجاحات وطنية.', 'A window whose bell rings once a month, shedding light on the nation’s achievements.')} <span class="subs"><span class="num" data-count="1816" data-loc="en-US" style="--w:5ch">1,816</span> {T('مشتركًا', 'subscribers')}</span></p></div>
      <a class="btn teal" href="{NEWSLETTER}" target="_blank" rel="noopener">{T('اشترك في النشرة', 'Subscribe')}</a>
    </div>
    <ul class="eds">{eds}</ul>
    <p class="more" data-reveal>{T('ولي مقالات منشورة في صحيفة مكة.', 'I have also published articles in Makkah newspaper.')}</p>
  </div>
</section>

<section class="sec plaques" id="plaques">
  <div class="wrap two">
    <div>
      <div class="sec-head" data-reveal><h2>{T('ألواح على الجدار', 'Plaques on the wall')}</h2><p>{T('شهاداتي المهنية.', 'My professional certifications.')}</p></div>
      <ul class="plqs">{plaques}</ul>
    </div>
    <div class="side">
      <article class="card" data-reveal>{icon('cap','ico big',28)}<h3>{T('بكالوريوس الهندسة المدنية', 'BSc, Civil Engineering')}</h3><p>{T('جامعة الملك سعود · 2019', 'King Saud University · 2019')}</p></article>
      <article class="card" data-reveal style="--d:100ms">{icon('award','ico big',28)}<h3>{T('مبادئ القيادة', 'Leadership Principles')}</h3><p>{T('كلية هارفارد للأعمال (أونلاين) · 2026', 'Harvard Business School Online · 2026')}</p></article>
      <article class="card" data-reveal style="--d:200ms">{icon('mic','ico big',28)}<h3>{T('متحدث في ITTEC KSA 2026', 'Speaker, ITTEC KSA 2026')}</h3><p>{T('المعرض والمؤتمر الدولي لتقنيات الأنفاق بدون حفر · فيرمونت الرياض · 14–15 أكتوبر 2026', 'International Trenchless Tunnelling Exhibition & Conference · Fairmont Riyadh · 14–15 October 2026')}</p></article>
    </div>
  </div>
</section>

<section class="sec faqsec"><div class="wrap narrow"><h2 data-reveal>{T('أسئلة قصيرة', 'Short answers')}</h2><div data-reveal>{faqs}</div></div></section>

<section class="sec contact" id="contact">
  <div class="wrap narrow">
    <article class="seal-card" data-reveal>
      <span class="seal" aria-hidden="true">{T('س', 'S')}</span>
      <p class="l-open">{T('ختامًا..', 'In closing..')}</p>
      <h2 class="c-title">{T('بابي مفتوح للحديث عن المشاريع والتخطيط والكتابة.', 'My door is open to talk about projects, planning and writing.')}</h2>
      <div class="cta">
        <a class="btn teal" href="{LINKEDIN}" target="_blank" rel="noopener">{icon('linkedin','ico',20)} {T('راسلني على لينكدإن', 'Message me on LinkedIn')}</a>
        <a class="btn wood" data-cfg="email" href="#" hidden>{icon('mail','ico',20)} <span data-val>Email</span></a>
        <a class="btn wood" data-cfg="whatsapp" data-msg="{esc(T('السلام عليكم م. سعود، زرت موقعك وأود التواصل معك.', 'Hello Saud, I visited your website and would like to connect.'))}" href="#" hidden>{icon('whatsapp','ico',20)} {T('واتساب', 'WhatsApp')}</a>
      </div>
    </article>
  </div>
</section>
</main>
<footer class="foot">
  <div class="vents dark" aria-hidden="true"></div>
  <div class="wrap foot-in">
    <p class="f-name">{esc(name)}</p>
    <a class="f-link" href="{LINKEDIN}" target="_blank" rel="noopener">{icon('linkedin','ico',20)} {T('لينكدإن', 'LinkedIn')}</a>
    <p class="credit">{T('تصميم وتطوير', 'Design & development')} <a href="{MAKER}" target="_blank" rel="noopener">{T('نور الدين طفي', 'Nour Aldeen Tofi')}</a> · <a href="{MAKER}" target="_blank" rel="noopener" lang="{other}">{T('Nour Aldeen Tofi', 'نور الدين طفي')}</a></p>
  </div>
</footer>
<script>window.CONFIG={{whatsapp:"",email:"",phone:"",linkedin:"{LINKEDIN}",BASE_URL:"{BASE}",MAKER:"{MAKER}"}};</script>
<script src="{pre}assets/site.js" defer></script>
</body>
</html>'''


def run(lang):
    global LANG
    LANG = lang
    return page()


def build():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f == '.git': continue
            p = os.path.join(OUT, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    A = OUT + '/assets'; os.makedirs(A, exist_ok=True); os.makedirs(OUT + '/en', exist_ok=True)
    fcss = fonts(A, [('aref-ruqaa', [700], ['arabic']), ('almarai', [400, 700, 800], ['arabic', 'latin']), ('spectral', [400, 600], ['latin'])])
    open(A + '/style.css', 'w', encoding='utf8').write(fcss + '\n' + open(os.path.join(SRC, 'style.css'), encoding='utf8').read())
    open(A + '/site.js', 'w', encoding='utf8').write(CORE_JS + '\n' + open(os.path.join(SRC, 'site.js'), encoding='utf8').read())
    photo('/home/claude/sites/assets_raw/saud.png', A, 'saud', sizes=(480, 900))
    og_image(A + '/og.jpg', '/home/claude/sites/assets_raw/saud.png', 'Saud Bin Dawood', ['Civil Engineer · PMP · PRINCE2 · PSM', 'Planning Sector, RIPC · Riyadh'], '#efe4d3', '#2b231d', '#1e6b62', '/home/claude/fonts/ttf/spectral-600.ttf')
    open(A + '/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#7a5638"/><path d="M14 22l6-10 6 10zM29 22l6-10 6 10zM44 22l-0 0" fill="#efe4d3"/><rect x="14" y="28" width="36" height="28" rx="2" fill="none" stroke="#efe4d3" stroke-width="3.5"/><path d="M32 28v28" stroke="#efe4d3" stroke-width="3"/></svg>')
    open(OUT + '/index.html', 'w', encoding='utf8').write(run('ar'))
    open(OUT + '/en/index.html', 'w', encoding='utf8').write(run('en'))
    open(OUT + '/404.html', 'w', encoding='utf8').write(f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>الصفحة غير موجودة</title><style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#efe4d3;color:#2b231d;font:18px/1.8 system-ui;text-align:center;padding:24px}}a{{color:#1e6b62;text-decoration:none;font-weight:700}}</style><div><p style="font-size:44px;margin:0">404</p><p>هذه النافذة مغلقة.<br>This window is closed.</p><p><a href="{BASE}">العودة للرئيسية · Home</a></p></div></html>')
    open(OUT + '/robots.txt', 'w').write(robots(BASE))
    open(OUT + '/sitemap.xml', 'w').write(sitemap(BASE, ['', 'en/']))
    open(OUT + '/.nojekyll', 'w').write('')
    global LANG; LANG = 'en'
    llms = f'''# Saud Bin Dawood (سعود بن داود)

> Civil engineer (King Saud University, 2019) and certified project manager — PMP, PRINCE2, PSM, CAPM, CCT. Planning Sector, Riyadh Infrastructure Projects Center (RIPC), Riyadh. Writes the monthly LinkedIn newsletter «نافذة الرؤية» (1,816 subscribers).

- العربية: {BASE}
- English: {BASE}en/
- LinkedIn: {LINKEDIN}

## Career
''' + '\n'.join(f'- {r[0][1]}: {r[1][1]}, {r[2][1]}. {r[3][1]}' for r in ROLES) + '''

## Newsletter «نافذة الرؤية» — editions
''' + '\n'.join(f'- {e[0]} ({e[1]})' for e in EDITIONS) + '''

## Credentials
''' + '\n'.join(f'- {p[0]}: {p[1][1]}' for p in PLAQUES) + '''
- Leadership Principles, Harvard Business School Online, 2026
- Speaker, ITTEC KSA 2026 (International Trenchless Tunnelling Exhibition & Conference), Fairmont Riyadh, 14–15 October 2026
'''
    open(OUT + '/llms.txt', 'w', encoding='utf8').write(llms)
    open(OUT + '/llms-full.txt', 'w', encoding='utf8').write(llms)
    os.makedirs(OUT + '/source', exist_ok=True)
    for f in ('build.py', 'style.css', 'site.js'):
        shutil.copy(os.path.join(SRC, f), OUT + '/source/' + f)
    shutil.copy('/home/claude/sites/lib/common.py', OUT + '/source/common.py')
    if os.path.exists(os.path.join(SRC, 'README.md')): shutil.copy(os.path.join(SRC, 'README.md'), OUT + '/README.md')
    print('built', OUT)


if __name__ == '__main__':
    build()
