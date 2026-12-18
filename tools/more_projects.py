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
    ('azur', 'azur', 'assets/proj-azur.jpg', '', 'Apartment “Azur Cap d’Ail”', 'Апартаменти «Azur Cap d’Ail»',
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
/* phones: title and text first, then the hero animation full screen, edge to edge, without the big word behind it */
@media(max-width:900px){section.alb#top{display:flex;flex-direction:column}/* phones, project pages: no closing "Selected Projects / View all projects" screen before the contacts */
#projects .prj__screen--end{display:none!important}
#projects{padding-bottom:120px!important}
section.alb#top>.alb-head{order:-1;box-sizing:border-box;min-height:100vh;min-height:100svh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:calc(60px + 24px)!important;padding-bottom:calc(60px + 24px)!important}
/* title up top, the text in the middle, the place at the bottom: the free space is shared out evenly */
section.alb#top>.alb-head .alb-head__desc{margin-top:var(--hg1,64px)!important}section.alb#top>.alb-head .alb-head__place{margin-top:var(--hg2,64px)!important}section.alb#top>.alb-head .alb-h1-sm{font-size:1em;-webkit-text-stroke:0}
section.alb#top>.alb-hero{height:auto!important;margin:0}section.alb#top .alb-hero__big{display:none!important}
section.alb#top>.alb-widewrap{display:none!important}
section.alb#top .alb-hero__img{position:static!important;display:block;width:100vw!important;height:100vh!important;height:100svh!important;left:auto!important;top:auto!important;object-fit:cover}}
.pcard__q{white-space:nowrap}@media(min-width:901px){.pcard__q{display:block}}
/* the pinned Selected Projects section sits after the final CTA; it takes over the
   «slide over the CTA» role from Contacts, which then simply follows it */
.cta2 + .prj{position:relative;z-index:3;margin-top:-100vh;margin-top:-100svh;background:#fff;box-shadow:0 -30px 80px rgba(0,0,0,.12)}
.cta2 + .prj + .cts{margin-top:0!important}
@media(min-width:901px){.cta2 + .prj .prj__track{height:calc(100vh + var(--w) * 4800)}.cta2 + .prj .prj__row{width:calc(var(--w) * 6720)}}
</style>'''


def qsplit(name):
    """the quoted name goes on its own line on desktop; on phones it stays on one line when it fits"""
    for q in ('“', '«'):
        i = name.find(' ' + q)
        if i >= 0:
            return name[:i] + ' <span class="pcard__q">' + name[i + 1:] + '</span>'
    return name


def cards(L, current):
    t = TXT[L]
    out = []
    for key, page, img, sbid, en, ua, pen, pua, den, dua in PROJ:
        if key == current:
            continue
        name, place, desc = (en, pen, den) if L == 'en' else (ua, pua, dua)
        href = (t['pf'] + page) if page.startswith('#') else (page + ('.html' if L == 'en' else '-ua.html'))
        tl = {'id': 'Interior Design' if L == 'en' else 'Дизайн інтер’єру', 'br': 'Branding' if L == 'en' else 'Брендинг'}
        tags = ''.join(f'<span>{tl[x]}</span>' for x in (['id', 'br'] if key == 'alberti' else ['id']))
        badge = f'<img class="pcard__badge" src="assets/sbid-finalist-{sbid}.png" alt="{t["fin"].format(y=sbid)}" loading="lazy">' if sbid else ''
        out.append(f'''      <article class="pcard">
        <div class="pcard__img"><img src="{img}" alt="{name}" loading="lazy">{badge}</div>
        <div class="pcard__head"><span class="ln" style="--d:.35s"><h3>{qsplit(name)}</h3></span><span class="ln" style="--d:.5s"><a class="lnk" href="{href}">{t["explore"]} <i></i></a></span></div>
        <div class="pcard__meta"><span class="ln" style="--d:.6s"><span class="pcard__loc pcard__tags">{tags}</span></span><span class="ln" style="--d:.72s"><p class="pcard__desc">{desc}</p></span></div>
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
    return family(s, L, current)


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


# ---- one building, three projects: Aparthotel Alberti, Café Avec Toi, Restaurant Atmosphere ----
FAMILY = [
    # key, page, image, SBID year, EN type, UA type, EN name, UA name, EN text, UA text
    ('alberti', 'alberti', 'assets/proj-alberti.jpg', '2025', 'Aparthotel', 'Апартготель',
     'Aparthotel “Alberti”', 'Апартготель «Alberti»',
     'Eight apartments in a historic building in the heart of Nice: interior, renovation supervision and full branding.',
     'Вісім апартаментів в історичній будівлі в серці Ніцци: інтер’єр, супровід реновації й повний брендинг.'),
    ('avectoi', 'avectoi', 'assets/avectoi/hero.webp?v=2', '', 'Café', 'Кафе',
     'Café “Avec Toi”', 'Кафе «Avec Toi»',
     'A bakery &amp; brunch café on the ground floor: natural materials, soft light and a calm atmosphere.',
     'Пекарня й бранч-кафе на першому поверсі: натуральні матеріали, м’яке світло й спокійна атмосфера.'),
    ('atmosphere', 'atmosphere', 'assets/atmosphere/a08.webp', '', 'Restaurant', 'Ресторан',
     'Restaurant “Atmosphere”', 'Ресторан «Atmosphere»',
     'The brand identity of the restaurant: architectural illustration, refined typography and botanical elements.',
     'Айдентика ресторану: архітектурна ілюстрація, вишукана типографіка й ботанічні елементи.'),
]

FAM_CSS = """<style id="fam-css">
.fam{background:#fff;padding:clamp(72px,calc(100vw / 1920 * 160),160px) var(--pad);position:relative;z-index:2;scroll-margin-top:60px}
.fam--line{padding-top:calc(100vw / 1920 * 264 - 8px)}@media(max-width:900px){.fam--line{padding-top:176px}}
.fam--line::before{content:"";position:absolute;top:0;left:var(--pad);right:var(--pad);border-top:1px solid var(--line)}
.fam__k{margin:0 0 16px;text-align:center;font:600 16px/1.3 var(--sans);text-transform:uppercase;letter-spacing:.04em;color:#5B8DB8}
.fam__h{margin:0 auto;text-align:center;font:400 var(--h2)/1.1 var(--serif);text-transform:uppercase;letter-spacing:-.01em}
.fam__logo{display:block;width:clamp(220px,24vw,420px);height:auto;margin:8px auto 0}
.fam__k--sub{margin:clamp(64px,calc(100vw / 1920 * 120),120px) 0 0}
.fam__addr{margin:0 0 clamp(48px,calc(100vw / 1920 * 96),96px);text-align:center;font:600 clamp(16px,1.05vw,20px)/1.2 var(--sans);text-transform:uppercase;letter-spacing:.02em;color:#5B8DB8}
.fam__addr a{position:relative;color:inherit;text-decoration:none}.fam__addr a::after{content:"";position:absolute;left:0;right:0;bottom:-10px;height:2px;background:currentColor;transform:scaleX(0);transform-origin:right;transition:transform .45s var(--ease)}.fam__addr a:hover::after{transform:scaleX(1);transform-origin:left}.fam__addr a{display:inline-block}.fam__addr a:hover .roll>span:first-child{transform:translateY(-110%)}.fam__addr a:hover .roll>span+span{transform:none}
@media(min-width:901px){.fam{--fh:calc(min(100vw - 2 * var(--pad), 920px) * .6126)}.fam .fam__facade{margin-top:max(72px,calc((100svh - var(--fh)) / 2 + 24px))}.fam .fam__addr{margin-bottom:max(96px,calc((100svh - var(--fh)) / 2 - 32px))}}
.fam__lead{margin:24px auto 0;max-width:34em;text-align:center;font:400 clamp(16px,1.15vw,22px)/1.55 var(--sans);text-wrap:balance}
.fam__facade{display:block;width:min(100%,920px);height:auto;margin:clamp(40px,calc(100vw / 1920 * 72),72px) auto clamp(20px,calc(100vw / 1920 * 32),32px);opacity:.9}
.fam__row{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(16px,calc(100vw / 1920 * 40),40px)}
.fam__c{display:flex;flex-direction:column}
.fam__img{position:relative;display:block;aspect-ratio:4/3;overflow:hidden;background:#F2F2F2}
.fam__img>img:first-child{width:100%;height:100%;object-fit:cover;display:block;transition:scale 1.2s var(--ease)}
a.fam__img:hover>img:first-child{scale:1.03}
.fam__badge{position:absolute;top:0;right:0;width:clamp(64px,5.4vw,100px);height:auto;padding:6px;background:#fff;box-shadow:inset 0 0 0 1px rgba(34,22,19,.18)}
.fam__t{display:flex;justify-content:space-between;gap:12px;margin:20px 0 0;font:600 14px/1.3 var(--sans);text-transform:uppercase;letter-spacing:.04em;color:#5B8DB8}
.fam__c h3{margin:10px 0 0;font:400 clamp(22px,calc(100vw / 1920 * 34),34px)/1.15 var(--serif);text-transform:uppercase;letter-spacing:-.01em}
.fam__d{margin:12px 0 0;max-width:none;font:400 16px/1.5 var(--sans);opacity:.75;text-wrap:wrap}
.fam__c .lnk{margin-top:0;align-self:flex-start}
.fam .lnk{font-size:12px!important;font-weight:600!important;line-height:1.5!important;padding:0 0 9px!important;width:clamp(170px,12vw,230px)!important}@media(max-width:900px){.fam .lnk{font-size:16px!important;padding-bottom:16px!important}}.fam__c .fam__d{margin-bottom:24px}
.fam__tags{display:flex;flex-wrap:wrap;gap:8px;margin:auto 0 28px}.fam__tags span{padding:10px 16px;border-radius:300px;background:#F6F6F6;font:500 clamp(13px,.9vw,16px)/1.2 var(--sans);white-space:nowrap}.fam__c--here .fam__tags{opacity:.6;margin-bottom:23px}
.fam__chk{display:block;flex:none;width:12px;height:12px;position:relative}.fam__chk::before{content:"";position:absolute;left:1px;top:2px;width:10px;height:5px;border-left:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg);box-sizing:content-box}
.fam__here{color:var(--ink);opacity:.55}
.fam__seen{display:flex;justify-content:space-between;align-items:center;margin:0;align-self:flex-start;width:clamp(170px,12vw,230px);padding:0 0 9px;border-bottom:1px solid currentColor;font:600 12px/1.5 var(--sans);text-transform:uppercase;letter-spacing:.02em;color:var(--ink);opacity:.45;zoom:1.3}@media(max-width:900px){.fam__seen{zoom:1;width:100%;font-size:16px;padding-bottom:16px;border-bottom-width:2px}.fam__chk{width:16px;height:16px}}
.fam__c--here .fam__img>img:first-child{opacity:.45;filter:grayscale(.3)}
.fam__c--here h3,.fam__c--here .fam__d{opacity:.5}
.alb-fam{display:inline-block;margin:28px 0 0;font:600 14px/1.3 var(--sans);text-transform:uppercase;letter-spacing:.04em;color:#5B8DB8;text-decoration:none;border-bottom:1px solid currentColor;padding-bottom:4px}
.alb-fam:hover{opacity:.7}
@media(max-width:900px){.fam__row{grid-template-columns:1fr;gap:48px}.fam__facade{margin:32px auto 40px}.fam__d{text-wrap:wrap}.fam__c .lnk{align-self:stretch;width:100%!important;display:flex;justify-content:space-between}}
/* cards in the style of the Selected Projects: hairline columns, title + button on one row, tags and text at the bottom */
.fam .fam__row{grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.fam .fam__c{padding:clamp(16px,calc(100vw / 1920 * 32),32px) clamp(16px,calc(100vw / 1920 * 32),32px) clamp(28px,calc(100vw / 1920 * 48),48px)}
.fam .fam__c+.fam__c{border-left:1px solid var(--line)}
.fam .fam__head{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-top:10px}
.fam .fam__head h3{margin:0}
.fam .fam__head .lnk,.fam .fam__head .fam__seen{margin:4px 0 0;flex:none}
.fam .fam__meta{margin-top:auto;padding-top:clamp(40px,calc(100vw / 1920 * 72),72px)}
.fam .fam__tags{margin:0 0 16px}
.fam .fam__d{margin:0}
@media(max-width:900px){.fam .fam__row{border-bottom:0}.fam .fam__c{padding:24px 0 40px}.fam .fam__c+.fam__c{border-left:0;border-top:1px solid var(--line)}.fam .fam__head{flex-direction:column;gap:16px}.fam .fam__meta{padding-top:24px}}
.fam .fam__head .fam__tags{margin:4px 0 0;flex:none;justify-content:flex-end}
.fam .fam__meta .fam__d{margin:0 0 32px}.fam .fam__meta .lnk,.fam .fam__meta .fam__seen{margin:0}
.fam .fam__meta{display:flex;flex-direction:column;align-items:flex-start}
@media(max-width:900px){.fam .fam__head .fam__tags{justify-content:flex-start;margin:0}.fam .fam__meta .lnk{align-self:stretch}}
.fam .fam__row{border-left:1px solid var(--line);border-right:1px solid var(--line)}@media(max-width:900px){.fam .fam__row{border-left:0;border-right:0}}
.fam .fam__head{align-items:center}.fam .fam__head .fam__tags{margin:0}.fam .fam__head h3{line-height:1.1}
@media(max-width:900px){.fam .fam__row{grid-template-columns:1fr}.fam .fam__head{flex-direction:row;align-items:center;flex-wrap:wrap}}
</style>"""


def family(s, L, current):
    """'9 Alberti' block on the three pages of the one building: the facade, then all three parts (this one marked)."""
    if current not in [f[0] for f in FAMILY]:
        return s
    t = TXT[L]
    en = L == 'en'
    k = 'One building · three projects' if en else 'Один будинок · три проєкти'
    h = '9 Alberti, Nice' if en else '9 Alberti, Ніцца'
    lead = ('A historic building in the heart of Nice: an aparthotel, a café and a restaurant — designed as one whole.' if en
            else 'Історична будівля в центрі Ніцци: апартготель, кафе й ресторан — спроєктовані як одне ціле.')
    here = 'You are here' if en else 'Ви тут'
    addr = '9 Rue Alberti, Nice, France' if en else '9 Rue Alberti, Ніцца, Франція'
    seen = '<span>You are here</span><i class="fam__chk" aria-hidden="true"></i>' if en else '<span>Ви тут</span><i class="fam__chk" aria-hidden="true"></i>'
    TAGN = {'id': 'Interior Design' if en else 'Дизайн інтер’єру', 'br': 'Branding' if en else 'Брендинг'}
    TAGS = {'alberti': ['id', 'br'], 'avectoi': ['id'], 'atmosphere': ['br']}
    cards = ''
    for n, (key, page, img, sbid, ten, tua, nen, nua, den, dua) in enumerate(FAMILY, 1):
        name, typ, desc = (nen, ten, den) if en else (nua, tua, dua)
        href = page + ('.html' if en else '-ua.html')
        tags = '<div class="fam__tags">' + ''.join(f'<span>{TAGN[x]}</span>' for x in TAGS[key]) + '</div>'
        badge = f'<img class="fam__badge" src="assets/sbid-finalist-{sbid}.png" alt="{t["fin"].format(y=sbid)}" loading="lazy">' if sbid else ''
        # the type is already above the name (01 · Hotel), so only the quoted name is shown
        name2 = name[min([i for i in (name.find('“'), name.find('«')) if i >= 0] or [0]):]
        img_html = (f'<div class="fam__img"><img src="{img}" alt="" loading="lazy">{badge}</div>' if key == current else
                    f'<a class="fam__img" href="{href}" tabindex="-1" aria-hidden="true"><img src="{img}" alt="" loading="lazy">{badge}</a>')
        act = f'<p class="fam__seen">{seen}</p>' if key == current else f'<a class="lnk" href="{href}">{t["explore"]} <i></i></a>'
        cards += (f'<div class="fam__c{" fam__c--here" if key == current else ""}">{img_html}'
                  f'<p class="fam__t"><span>{n:02d} · {typ}</span></p><div class="fam__head"><h3>{name2}</h3>{tags}</div>'
                  f'<div class="fam__meta"><p class="fam__d">{desc}</p>{act}</div></div>')
    alt = 'The 9 Alberti building in Nice: line drawing of the façade' if en else 'Будинок 9 Alberti у Ніцці: лінійний малюнок фасаду'
    facade = f'<img class="fam__facade" src="assets/alberti/facade-line.png" alt="{alt}" loading="lazy">'
    line = ' fam--line' if current == 'alberti' else ''
    block = (f'<section class="fam{line}" id="alberti-family"><h2 class="fam__h"><img class="fam__logo" src="assets/alberti/logo-9alberti.svg" alt="{h}"></h2><p class="fam__k fam__k--sub">{k}</p><p class="fam__lead">{lead}</p>'
             f'{facade}<p class="fam__addr"><a href="https://maps.app.goo.gl/wqhYW84RDiNSSjCMA" target="_blank" rel="noopener"><span class="roll"><span>{addr}</span><span aria-hidden="true">{addr}</span></span></a></p><div class="fam__row">{cards}</div></section>\n')
    mark = '<section class="cta cta2" id="request">'
    assert s.count(mark) == 1
    s = s.replace(mark, block + mark, 1)
    return s.replace('</head>', FAM_CSS + '</head>', 1)
