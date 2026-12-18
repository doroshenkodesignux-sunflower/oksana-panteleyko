# SEO head block for every public page (idempotent). Run after any build.
# Adds: canonical, description, hreflang (absolute + x-default), favicon/touch icon,
# Open Graph + Twitter preview card, and JSON-LD business info on the home pages.
import os, re, json, html
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://panteleyko.com/'
ALIAS = {'alberti2': 'alberti', 'alberti2-ua': 'alberti-ua'}

# page -> (description, og image); UA pages use the same image as their EN pair
META = {
 'index': ("Oksana Panteleyko — interior architect in Nice, France. Residential and hospitality interiors, "
           "branding and consultations: spaces people love to be in, planned to budget and checked for risks.", 'home'),
 'ua': ("Оксана Пантелейко — архітектор інтер’єрів у Ніцці, Франція. Житлові інтер’єри, готелі, ресторани, "
        "брендинг і консультації: простори, у яких хочеться бути, у межах бюджету та без ризиків.", 'home'),
 'portfolio': ("Selected interior design and branding projects by Oksana Panteleyko: aparthotels, cafés, "
               "restaurants, beauty salons and private residences on the French Riviera.", 'alberti'),
 'portfolio-ua': ("Портфоліо Оксани Пантелейко: дизайн інтер’єрів і брендинг апартготелів, кафе, ресторанів, "
                  "салонів краси та приватних резиденцій на Лазурному узбережжі.", 'alberti'),
 'alberti': ("Aparthotel “Alberti” in Nice: interior concept, space planning, FF&E, renovation supervision "
             "and full branding. SBID International Design Awards 2025 finalist.", 'alberti'),
 'alberti-ua': ("Апартготель «Alberti» у Ніцці: концепція інтер’єру, планування, FF&E, авторський нагляд "
                "і повний брендинг. Фіналіст SBID International Design Awards 2025.", 'alberti'),
 'soshell': ("Beauty salon “So. Shell” — interior design by Oksana Panteleyko, interior architect in Nice.", 'soshell'),
 'soshell-ua': ("Салон краси «So. Shell» — дизайн інтер’єру від Оксани Пантелейко, архітектора інтер’єрів у Ніцці.", 'soshell'),
 'avectoi': ("Café “Avec Toi” in Nice — interior design by Oksana Panteleyko, part of the 9 Alberti building.", 'avectoi'),
 'avectoi-ua': ("Кафе «Avec Toi» у Ніцці — дизайн інтер’єру від Оксани Пантелейко, частина будинку 9 Alberti.", 'avectoi'),
 'frenchhouse': ("Private residence “French House” — interior design by Oksana Panteleyko, interior architect "
                 "on the French Riviera.", 'frenchhouse'),
 'frenchhouse-ua': ("Приватна резиденція «French House» — дизайн інтер’єру від Оксани Пантелейко, "
                    "архітектора інтер’єрів на Лазурному узбережжі.", 'frenchhouse'),
 'azur': ("Apartment “Azur Cap d’Ail” on the Riviera — interior design by Oksana Panteleyko: an open kitchen-living room "
          "with a sea view, two bedrooms, a spa-like bathroom and a warm hallway.", 'azur'),
 'azur-ua': ("Апартаменти «Azur Cap d’Ail» на Рив’єрі — дизайн інтер’єру від Оксани Пантелейко: відкрита кухня-вітальня "
             "з видом на море, дві спальні, санвузол у настрої спа й теплий передпокій.", 'azur'),
 'atmosphere': ("Restaurant “Atmosphere” in Nice — brand identity by Oksana Panteleyko: a hospitality brand "
                "uniting a restaurant, café and hotel in one historic building.", 'atmosphere'),
 'atmosphere-ua': ("Ресторан «Atmosphere» у Ніцці — брендинг від Оксани Пантелейко: бренд, що об’єднує "
                   "ресторан, кафе та готель в одній історичній будівлі.", 'atmosphere'),
 'consultations': ("Individual interior consultations with Oksana Panteleyko: planning, budget, materials and "
                   "risk check before you invest — online or in Nice.", 'home'),
 'consultations-ua': ("Індивідуальні консультації з інтер’єру з Оксаною Пантелейко: планування, бюджет, матеріали "
                      "та перевірка ризиків до того, як ви інвестуєте — онлайн або в Ніцці.", 'home'),
}

def url(p):
    q = ALIAS.get(p, p)
    return B if q == 'index' else B + q + '.html'

def pair(p):
    q = ALIAS.get(p, p)
    if q in ('index', 'ua'): return 'index', 'ua'
    base = q[:-3] if q.endswith('-ua') else q
    return base, base + '-ua'

LD = {
 "@context": "https://schema.org", "@type": "ProfessionalService",
 "name": "Oksana Panteleyko — Interior Architect", "url": B,
 "image": B + "assets/og/home.jpg", "logo": B + "assets/icons/icon-512.png",
 "telephone": "+33 7 49 38 58 27", "email": "oksanadesign7@gmail.com",
 "address": {"@type": "PostalAddress", "streetAddress": "Promenade des Anglais",
             "addressLocality": "Nice", "addressCountry": "FR"},
 "areaServed": "French Riviera",
 "founder": {"@type": "Person", "name": "Oksana Panteleyko", "jobTitle": "Interior Architect"},
 "sameAs": ["https://www.instagram.com/oksi_didi/", "https://www.linkedin.com/in/oksana-panteleyko/"],
}

START, END = '<!-- seo -->', '<!-- /seo -->'
for p in list(META) + list(ALIAS):
    f = os.path.join(D, p + '.html')
    if not os.path.exists(f): continue
    s = open(f, encoding='utf-8').read()
    q = ALIAS.get(p, p)
    desc, img = META[q]
    title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
    uk = q == 'ua' or q.endswith('-ua')
    en, ua = pair(p)
    e = lambda t: html.escape(t, quote=True)
    tags = [
     f'<link rel="canonical" href="{url(p)}">',
     f'<meta name="description" content="{e(desc)}">',
     f'<link rel="alternate" hreflang="en" href="{url(en)}">',
     f'<link rel="alternate" hreflang="uk" href="{url(ua)}">',
     f'<link rel="alternate" hreflang="x-default" href="{url(en)}">',
     '<link rel="icon" type="image/png" sizes="32x32" href="assets/icons/favicon-32.png">',
     '<link rel="apple-touch-icon" sizes="180x180" href="assets/icons/apple-touch-icon.png">',
     '<meta name="theme-color" content="#221613">',
     '<meta property="og:type" content="website">',
     '<meta property="og:site_name" content="Oksana Panteleyko">',
     f'<meta property="og:locale" content="{"uk_UA" if uk else "en_US"}">',
     f'<meta property="og:title" content="{e(title)}">',
     f'<meta property="og:description" content="{e(desc)}">',
     f'<meta property="og:url" content="{url(p)}">',
     f'<meta property="og:image" content="{B}assets/og/{img}.jpg">',
     '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
     '<meta name="twitter:card" content="summary_large_image">',
    ]
    if q in ('index', 'ua'):
        tags.append('<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>')
    block = START + '\n' + '\n'.join(tags) + '\n' + END
    # drop anything this script (or an older version of it) put in before
    s = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', s, flags=re.S)
    s = re.sub(r'\s*<link rel="canonical"[^>]*>', '', s)
    s = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)
    s = s.replace('</title>', '</title>\n' + block, 1)
    open(f, 'w', encoding='utf-8').write(s)
