"""«Other projects» block for project pages: a horizontal row of project cards
(3 visible on desktop, scroll / arrows for the rest) ending with a «View all
projects» card. Inserted right before the Contacts section by each build script.
"""

PROJ = [
    # key, page (None = portfolio anchor), image, EN name, UA name, EN place, UA place, EN text, UA text
    ('alberti', 'alberti', 'assets/proj-alberti.jpg', 'Aparthotel “Alberti”', 'Апартготель «Alberti»',
     'Nice, France', 'Ніцца, Франція',
     'Interior concept, space planning, FF&amp;E and full branding. SBID Awards 2025 Finalist.',
     'Концепція інтер’єру, планування, комплектація й повний брендинг. Фіналіст SBID Awards 2025.'),
    ('soshell', 'soshell', 'assets/soshell/hero.webp?v=3', 'Beauty Salon “So. Shell”', 'Б’юті-салон «So. Shell»',
     'London, United Kingdom', 'Лондон, Велика Британія',
     'A luxury, fashion-led nail &amp; brow salon in Carnaby. SBID Awards 2025 Finalist.',
     'Розкішний fashion-салон nail &amp; brow у Carnaby. Фіналіст SBID Awards 2025.'),
    ('avectoi', 'avectoi', 'assets/avectoi/hero.webp?v=2', 'Café “Avec Toi”', 'Кафе «Avec Toi»',
     'Nice, France', 'Ніцца, Франція',
     'A bakery &amp; brunch café on the ground floor of Aparthotel “Alberti”.',
     'Пекарня й бранч-кафе на першому поверсі апартготелю «Alberti».'),
    ('azur', '#p04', 'assets/proj-azur.jpg', 'Apartment “Azur Cap d’Ail”', 'Апартаменти «Azur Cap d’Ail»',
     'Monaco', 'Монако',
     'Interior design of a private apartment on the Riviera.',
     'Дизайн інтер’єру приватних апартаментів на Рив’єрі.'),
    ('villa', '#p05', 'assets/pf/05a.webp', 'Seaside residence “Villa Promenade”', 'Резиденція біля моря «Villa Promenade»',
     'Nice, France', 'Ніцца, Франція',
     'Interior design of a seaside residence.',
     'Дизайн інтер’єру резиденції біля моря.'),
]

TXT = {
    'en': dict(h='Other projects', explore='Explore project', all='View all projects', all_t='See the full portfolio',
               prev='Previous', next='Next', pf='portfolio.html'),
    'ua': dict(h='Інші проєкти', explore='Дивитись проєкт', all='Дивитись усі проєкти', all_t='Усе портфоліо',
               prev='Назад', next='Далі', pf='portfolio-ua.html'),
}

ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

CSS = '''<style id="mp-css">
.mp{--u:calc(100vw / 1920);background:#fff;color:var(--ink);padding:150px 0;position:relative;z-index:3;overflow:hidden;margin-top:-100vh;margin-top:-100svh;box-shadow:0 -30px 80px rgba(0,0,0,.12)}
.mp + .cts{margin-top:0!important;box-shadow:none}
.mp__h{margin:0 0 64px;text-align:center;font:400 var(--h2,clamp(40px,4.2vw,80px))/1.1 var(--serif);text-transform:uppercase;letter-spacing:-.01em}
.mp__row{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding:0 var(--pad,48px);scroll-padding:0 var(--pad,48px);scrollbar-width:none;overscroll-behavior-x:contain}
.mp__row::-webkit-scrollbar{display:none}
.mp__c{flex:0 0 calc((100% - 2 * var(--pad,48px) - 40px) / 3);scroll-snap-align:start;display:flex;flex-direction:column;color:inherit;text-decoration:none}
.mp__img{aspect-ratio:4/5;overflow:hidden;background:#EEF2F5}
.mp__img img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.mp__c:hover .mp__img img{transform:scale(1.04)}
.mp__c h3{margin:24px 0 0;font:400 clamp(24px,1.9vw,36px)/1.15 var(--serif);text-wrap:balance}
.mp__loc{display:flex;align-items:center;gap:8px;margin:12px 0 0;font:600 16px/1.2 var(--sans);text-transform:uppercase;letter-spacing:.02em;color:#5B8DB8}
.mp__loc img{width:16px;height:16px}
.mp__c p{margin:12px 0 0;font:400 16px/1.5 var(--sans);opacity:.8;text-wrap:pretty}
.mp__c .lnk{margin-top:auto;padding-top:24px;width:100%!important}
.mp__c .mp__txt{display:flex;flex-direction:column;flex:1}
.mp__all{justify-content:center;align-items:center;text-align:center;background:#EEF2F5;aspect-ratio:4/5;padding:32px;gap:32px}
.mp__all h3{margin:0}
.mp .arrow{width:clamp(52px,calc(100vw / 1920 * 72),72px)!important;height:auto;aspect-ratio:1}
.mp__nav{display:flex;justify-content:center;gap:8px;margin-top:48px}
@media(max-width:900px){.mp{padding:100px 0 80px}.mp__h{margin-bottom:40px}.mp__row{gap:12px;padding:0 16px;scroll-padding:0 16px}.mp__c{flex-basis:82vw}.mp__nav{margin-top:32px}}
</style>'''

JS = '''<script>
(()=>{const r=document.querySelector('.mp__row');if(!r)return;const p=document.querySelector('.mp .arrow--prev'),n=document.querySelector('.mp .arrow--next');
 const step=()=>{const c=r.querySelector('.mp__c');return c?c.getBoundingClientRect().width+parseFloat(getComputedStyle(r).columnGap||20):r.clientWidth};
 const upd=()=>{p.disabled=r.scrollLeft<4;n.disabled=r.scrollLeft+r.clientWidth>=r.scrollWidth-4};
 p.onclick=()=>r.scrollBy({left:-step(),behavior:'smooth'});n.onclick=()=>r.scrollBy({left:step(),behavior:'smooth'});
 r.addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd();
 r.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY))e.stopPropagation()},{passive:true});})();
</script>'''


def block(L, current):
    t = TXT[L]
    cards = []
    for key, page, img, en, ua, pen, pua, den, dua in PROJ:
        if key == current:
            continue
        name, place, desc = (en, pen, den) if L == 'en' else (ua, pua, dua)
        href = (t['pf'] + page) if page.startswith('#') else (page + ('.html' if L == 'en' else '-ua.html'))
        cards.append(f'<a class="mp__c" href="{href}"><div class="mp__img"><img src="{img}" alt="{name}" loading="lazy"></div>'
                     f'<div class="mp__txt"><h3>{name}</h3><p class="mp__loc"><img src="assets/icon-pin.svg" alt="">{place}</p>'
                     f'<p>{desc}</p><span class="lnk">{t["explore"]} <i></i></span></div></a>')
    cards.append(f'<a class="mp__c mp__all" href="{t["pf"]}"><h3>{t["all_t"]}</h3><span class="btn btn--dark">{t["all"]} <span class="plus"></span></span></a>')
    return (f'<section class="mp" id="more-projects"><h2 class="mp__h">{t["h"]}</h2><div class="mp__row">{"".join(cards)}</div>'
            f'<div class="arrows mp__nav"><button type="button" class="arrow arrow--prev" aria-label="{t["prev"]}">{ARR}</button>'
            f'<button type="button" class="arrow arrow--next" aria-label="{t["next"]}">{ARR}</button></div></section>\n')


def insert(s, L, current):
    """Put the block before the Contacts section; add its CSS/JS once."""
    mark = '<section class="cts" id="contacts">'
    assert s.count(mark) == 1, 'contacts section not found'
    s = s.replace(mark, block(L, current) + mark, 1)
    s = s.replace('</head>', CSS + '</head>', 1)
    s = s.replace('</body>', JS + '</body>', 1)
    return s
