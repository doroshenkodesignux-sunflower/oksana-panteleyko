"""«Selected Projects» block on project pages — the same horizontal pinned
section as on the home page (intro screen → project cards → end screen), but
with five projects: every project except the one the page is about.
It goes after the final CTA, right before Contacts.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

PROJ = [
    # key, page or portfolio anchor, image, SBID badge year, EN name, UA name, EN place, UA place, EN text, UA text
    ('alberti', 'alberti', 'assets/proj-alberti.jpg', '2025', 'Aparthotel “Alberti”', 'Апартготель «Alberti»',
     'Nice, France', 'Ніцца, Франція',
     'Interior concept, space planning, FF&amp;E, renovation supervision and full branding. SBID&nbsp;Awards&nbsp;2025&nbsp;Finalist.',
     'Концепція інтер’єру, планування, комплектація, супровід реновації й повний брендинг. Фіналіст SBID&nbsp;Awards&nbsp;2025.'),
    ('french', 'frenchhouse', 'assets/frenchhouse/f506.webp?v=2', '2022', 'Private Residence “French House”', 'Приватна резиденція «French House»',
     'Nice, France', 'Ніцца, Франція',
     'A family residence with a double-height living hall, arched French windows and a fireplace lounge. SBID&nbsp;Awards&nbsp;2022&nbsp;Finalist.',
     'Резиденція для родини з вітальнею у два поверхи, арочними французькими вікнами й камінною зоною. Фіналіст SBID&nbsp;Awards&nbsp;2022.'),
    ('soshell', 'soshell', 'assets/proj-soshell.webp', '2025', 'Beauty Salon “So. Shell”', 'Б’юті-салон «So. Shell»',
     'London, United Kingdom', 'Лондон, Велика Британія',
     'A luxury, fashion-led nail &amp; brow salon in Carnaby, London. SBID&nbsp;Awards&nbsp;2025&nbsp;Finalist.',
     'Розкішний fashion-салон nail &amp; brow у Carnaby, Лондон. Фіналіст SBID&nbsp;Awards&nbsp;2025.'),
    ('avectoi', 'avectoi', 'assets/avectoi/hero.webp?v=2', '', 'Café “Avec Toi”', 'Кафе «Avec Toi»',
     'Nice, France', 'Ніцца, Франція',
     'A bakery &amp; brunch café on the ground floor of Aparthotel “Alberti”: natural materials, soft light and a calm atmosphere.',
     'Пекарня й бранч-кафе на першому поверсі апартготелю «Alberti»: натуральні матеріали, м’яке світло й спокійна атмосфера.'),
    ('azur', '#p04', 'assets/proj-azur.jpg', '', 'Apartment “Azur Cap d’Ail”', 'Апартаменти «Azur Cap d’Ail»',
     'Monaco', 'Монако',
     'Interior design of a private apartment on the Riviera.',
     'Дизайн інтер’єру приватних апартаментів на Рив’єрі.'),
    ('villa', '#p05', 'assets/pf/05a.webp?v=3', '', 'Seaside residence “Villa Promenade”', 'Резиденція біля моря «Villa Promenade»',
     'Nice, France', 'Ніцца, Франція',
     'Interior design of a seaside residence.',
     'Дизайн інтер’єру резиденції біля моря.'),
]

TXT = {'en': dict(explore='Explore project', pf='portfolio.html', fin='SBID International Design Awards {y} Finalist'),
       'ua': dict(explore='Дивитись проєкт', pf='portfolio-ua.html', fin='Фіналіст SBID International Design Awards {y}')}

CSS = '''<style id="mp-css">
/* the pinned Selected Projects section sits after the final CTA; it takes over the
   «slide over the CTA» role from Contacts, which then simply follows it */
.cta2 + .prj{position:relative;z-index:3;margin-top:-100vh;margin-top:-100svh;background:#fff;box-shadow:0 -30px 80px rgba(0,0,0,.12)}
.cta2 + .prj + .cts{margin-top:0!important}
@media(min-width:901px){.cta2 + .prj .prj__track{height:calc(100vh + var(--w) * 4800)}.cta2 + .prj .prj__row{width:calc(var(--w) * 6720)}}
</style>'''


def cards(L, current):
    t = TXT[L]
    out = []
    for key, page, img, sbid, en, ua, pen, pua, den, dua in PROJ:
        if key == current:
            continue
        name, place, desc = (en, pen, den) if L == 'en' else (ua, pua, dua)
        href = (t['pf'] + page) if page.startswith('#') else (page + ('.html' if L == 'en' else '-ua.html'))
        badge = f'<img class="pcard__badge" src="assets/sbid-finalist-{sbid}.png" alt="{t["fin"].format(y=sbid)}" loading="lazy">' if sbid else ''
        out.append(f'''      <article class="pcard">
        <div class="pcard__img"><img src="{img}" alt="{name}" loading="lazy">{badge}</div>
        <div class="pcard__head"><span class="ln" style="--d:.35s"><h3>{name}</h3></span><span class="ln" style="--d:.5s"><a class="lnk" href="{href}">{t["explore"]} <i></i></a></span></div>
        <div class="pcard__meta"><span class="ln" style="--d:.6s"><span class="pcard__loc"><img src="assets/icon-pin.svg" alt="">{place}</span></span><span class="ln" style="--d:.72s"><p class="pcard__desc">{desc}</p></span></div>
      </article>
''')
    return ''.join(out[:5])   # always five cards, also on pages whose project is not in the list


def insert(s, L, current):
    src = (ROOT / ('index.html' if L == 'en' else 'ua.html')).read_text(encoding='utf-8')
    sec = re.search(r'<section class="prj" id="projects">.*?</section>', src, re.S).group(0)
    sec = re.sub(r'(<div class="prj__screen prj__screen--intro">.*?</a></div>\n)\s*<article class="pcard">.*</article>\n',
                 lambda m: m.group(1) + cards(L, current), sec, count=1, flags=re.S)
    assert sec.count('<article class="pcard">') == 5, 'cards not replaced'
    # the hidden copy of the home page sections must not keep a second #projects
    s = re.sub(r'<section class="prj" id="projects">.*?</section>', '', s, count=1, flags=re.S)
    mark = '<section class="cts" id="contacts">'
    assert s.count(mark) == 1
    s = s.replace(mark, sec + '\n' + mark, 1)
    s = s.replace('</head>', CSS + '</head>', 1)
    return s


def sbid_badge(s, year):
    """SBID finalist badge at the top of the project title block."""
    mark = '<div class="alb-head">'
    assert s.count(mark) == 1
    alt = f'SBID International Design Awards {year} Finalist'
    s = s.replace(mark, mark + f'<img class="alb-sbid" src="assets/sbid-finalist-{year}.png" alt="{alt}">', 1)
    css = ('<style>.alb-head .alb-sbid{display:block;width:clamp(110px,calc(100vw / 1920 * 170),170px);height:auto;margin:0 auto clamp(32px,calc(100vw / 1920 * 56),56px)}'
           '.alb-head h1,.alb-head .alb-head__desc{color:#111}'
           # desktop: the whole title block (badge → link) fits one screen
           '@media(min-width:901px){.alb .alb-head{--hu:min(calc(100vw / 1920),calc((100svh - 100px) / 980));min-height:100svh;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:calc(var(--hu) * 130) var(--pad) calc(var(--hu) * 60)}'
           '.alb .alb-head .alb-sbid{width:calc(var(--hu) * 130);margin:0 auto calc(var(--hu) * 40)}'
           '.alb .alb-head h1{font-size:calc(var(--hu) * 104)}'
           '.alb .alb-head .alb-head__script{width:calc(var(--hu) * 760);margin-top:calc(var(--hu) * -36)}'
           '.alb .alb-head .alb-head__desc{margin-top:calc(var(--hu) * 36)}'
           '.alb .alb-head .alb-head__place{margin-top:calc(var(--hu) * 48)}'
           '.alb .alb-head .alb-rel{margin-top:calc(var(--hu) * 32)}}</style>')
    return s.replace('</head>', css + '</head>', 1)
