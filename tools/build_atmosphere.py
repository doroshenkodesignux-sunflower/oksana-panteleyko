#!/usr/bin/env python3
"""Build the Atmosphere branding project page (same template as Alberti, see build_alberti.py) from the main pages (run after build_ua.py).

alberti.html    <- index.html (EN shell)
atmosphere-ua.html <- ua.html    (UA shell)

Layout follows the Figma frame «Страница Проекта - Alberty» (1920 wide); photo
positions below are the frame's own pixel coordinates, scaled with --u on desktop
and stacked on phones. The page reuses the main page's request blocks,
testimonials, contacts and footer.
"""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import more_projects

ROOT = pathlib.Path(__file__).resolve().parent.parent

T = {
    'en': dict(
        title='Restaurant “Atmosphere” — Brand Identity — Oksana Panteleyko',
        big='Atmosphere', t1='Restaurant', t2='“Atmosphere”',
        desc='Atmosphere is a hospitality brand uniting a restaurant, café and hotel within a single historic building in Nice. The identity is built around the idea of time and mood — from light breakfasts to intimate evening dining.',
        place='Nice, France',
        role_k='Scope', role='Brand identity<br>Print &amp; packaging',
        task_k='Task', res_k='Result',
        task='Create a unified identity for three functions within one space while maintaining their distinction; express the transition of states throughout the day within a single visual system; develop a flexible identity adaptable across print and environmental applications.',
        res='A timeless brand experience focused on atmosphere, detail and storytelling. Architectural illustration, refined typography and botanical elements form a cohesive visual system across print and packaging.',
        about='Atmosphère is a concept built around a single Nice historic building, bringing together a café, restaurant, and hotel within one system. Identity is based on the idea of a space that transforms throughout the day: morning, evening, and night. The visual language is rooted in the building’s architecture and natural references, creating a cohesive and recognizable atmosphere.',
        h1s='Facade', x1='<p>The building façade becomes a central element of the identity. It reflects the historical context of the space and reinforces the idea of a unified environment where all functions coexist.</p><p>The detailed line illustration adds a sense of authenticity, while floral elements reference the garden and the origin of the concept.</p>',
        h2s='Logotype', x2='<p>The logotype combines a refined serif with a contrasting script element, balancing structure and softness. The symbol is based on a passionflower, chosen for its layered geometry and natural elegance. Its form echoes both floral motifs and architectural rhythm.</p><p>Together, the mark and logotype create a cohesive system that reflects balance between sophistication and warmth.</p>',
        h3s='Colour &amp; typography', x3='<p>The color palette is built around a deep plum tone, forming the core of the brand’s visual identity. Additional colors introduce contrast and flexibility, reflecting different states of the space while maintaining a cohesive atmosphere.</p><p>The typographic system combines a refined serif with a neutral sans-serif. The serif is used for the logotype and key headings, emphasizing elegance and character; the sans-serif ensures clarity and readability across all materials.</p>',
        h4s='Graphic elements', x4='<p>The visual language is built around a set of distinctive graphic elements. Linear patterns reference the identity of the hotel, creating continuity across the brand.</p><p>Illustrations introduce a narrative layer, adding character and a sense of crafted detail. The symbol mark functions as a signature element, reinforcing recognition across applications.</p>',
        h5s='Photography', x5='<p>The visual direction is built around food and botanical imagery. Photography focuses on textures, light, and tactile details — creating a rich, intimate mood.</p><p>Floral elements reference the brand symbol and reinforce the connection to natural ingredients. Color and lighting shift between soft daylight and deep evening scenes, reflecting different states of the space.</p>',
        h6s='Print &amp; packaging', x6='<p>The identity extends across a full set of printed materials, including menus, business cards, envelopes, and stationery. Each item balances elegant typography, structured layouts, and signature graphic elements.</p><p>Branded coffee cups and carriers expand the identity into everyday interactions, reinforcing the connection between the café and restaurant experiences.</p>',
        alt='Atmosphere brand identity',
        me='atmosphere.html', other='atmosphere-ua.html', home='index.html',
    ),
    'ua': dict(
        title='Ресторан «Atmosphere» — айдентика — Оксана Пантелейко',
        big='Atmosphere', t1='Ресторан', t2='«Atmosphere»',
        desc='Atmosphere — бренд гостинності, що об’єднує ресторан, кафе й готель в одній історичній будівлі в Ніцці. Айдентика побудована навколо ідеї часу й настрою — від легких сніданків до камерної вечері.',
        place='Ніцца, Франція',
        role_k='Обсяг робіт', role='Айдентика бренду<br>Поліграфія й пакування',
        task_k='Завдання', res_k='Результат',
        task='Створити єдину айдентику для трьох функцій в одному просторі, зберігши їхню відмінність; передати зміну станів протягом дня в одній візуальній системі; розробити гнучку айдентику для поліграфії та середовища.',
        res='Позачасовий досвід бренду, зосереджений на атмосфері, деталях і сторітелінгу. Архітектурна ілюстрація, вишукана типографіка й ботанічні елементи складаються в цілісну візуальну систему в поліграфії та пакуванні.',
        about='Atmosphère — концепція, побудована навколо однієї історичної будівлі в Ніцці, що об’єднує кафе, ресторан і готель в одну систему. Айдентика базується на ідеї простору, який змінюється протягом дня: ранок, вечір і ніч. Візуальна мова походить від архітектури будівлі та природних мотивів, створюючи цілісну й упізнавану атмосферу.',
        h1s='Фасад', x1='<p>Фасад будівлі стає центральним елементом айдентики. Він відображає історичний контекст простору й підсилює ідею єдиного середовища, де співіснують усі функції.</p><p>Детальна лінійна ілюстрація додає відчуття автентичності, а квіткові елементи відсилають до саду й витоків концепції.</p>',
        h2s='Логотип', x2='<p>Логотип поєднує вишуканий шрифт із засічками з контрастним рукописним елементом, балансуючи структуру й м’якість. Символ створено на основі пасифлори — за її багатошарову геометрію й природну елегантність. Його форма перегукується і з квітковими мотивами, і з архітектурним ритмом.</p><p>Разом знак і логотип утворюють цілісну систему, що поєднує вишуканість і тепло.</p>',
        h3s='Колір і типографіка', x3='<p>Палітра побудована навколо глибокого сливового тону — ядра візуальної айдентики бренду. Додаткові кольори дають контраст і гнучкість, відображаючи різні стани простору й зберігаючи цілісну атмосферу.</p><p>Типографічна система поєднує вишуканий шрифт із засічками та нейтральний гротеск. Шрифт із засічками використано для логотипа й ключових заголовків, гротеск забезпечує чіткість і читабельність у всіх матеріалах.</p>',
        h4s='Графічні елементи', x4='<p>Візуальна мова побудована на наборі виразних графічних елементів. Лінійні патерни відсилають до айдентики готелю, створюючи безперервність у всьому бренді.</p><p>Ілюстрації додають оповідний шар, характер і відчуття ручної роботи. Знак-символ працює як підпис бренду, підсилюючи впізнаваність.</p>',
        h5s='Фотографія', x5='<p>Візуальний напрям побудований на фуд- і ботанічних образах. Фотографія зосереджена на фактурах, світлі й тактильних деталях — створюючи багатий, камерний настрій.</p><p>Квіткові елементи відсилають до символу бренду й підкреслюють зв’язок із натуральними інгредієнтами. Колір і світло змінюються від м’якого денного до глибоких вечірніх сцен, відображаючи різні стани простору.</p>',
        h6s='Поліграфія й пакування', x6='<p>Айдентика охоплює повний набір поліграфії: меню, візитівки, конверти й канцелярію. Кожен предмет поєднує елегантну типографіку, чітку структуру й фірмові графічні елементи.</p><p>Брендовані стаканчики для кави й тримачі переносять айдентику в щоденні дотики, підсилюючи зв’язок між кафе й рестораном.</p>',
        alt='Айдентика Atmosphere',
        me='atmosphere-ua.html', other='atmosphere.html', home='ua.html',
    ),
}

SIZES = {}   # filled at build time: file -> (w, h)


def stack(files, t):
    """photos one under another, full content width, true proportions"""
    y, items = 0, []
    for f in files:
        w, h = SIZES[f]
        if isinstance(f, str) and '+' in f: pass
        H = round(1824 * h / w)
        items.append((f, 48, y, 1824, H)); y += H + 24
    return gallery(items, 0, y - 24, t)


def gallery(items, top, end, t, extra=''):
    figs = []
    for f, x, y, w, h in items:
        figs.append(f'<figure class="alb-fig" style="--x:{x};--y:{y - top};--w:{w};--h:{h}">'
                    f'<div class="alb-fig__img"><img src="assets/atmosphere/{f}" alt="{t["alt"]}" loading="lazy"></div></figure>')
    return f'<div class="alb-gal" style="--H:{end - top}">' + ''.join(figs) + extra + '</div>'


CSS = '''
<style>/* the header sits outside the page blocks so nothing scrolls over it; it keeps the hero's scale unit */
.header{--u:min(calc(100vw / 1920),calc(100vh / 1080));z-index:60!important}</style>
<style id="alb-css">
/* section heading: space below = half the space above */
.alb .alb-h2{padding-bottom:calc(var(--u) * 80)}@media(max-width:900px){.alb .alb-h2{padding-bottom:36px}}

.alb > .alb-info:last-child{margin-bottom:0}section.alb#top{padding-bottom:clamp(64px,calc(var(--u) * 120),120px)}@media(max-width:900px){section.alb#top{padding-bottom:64px}}

.alb-at{max-width:900px;margin:calc(var(--u)*160) auto 0;padding:0 16px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:40px}.alb-at p{margin:0;font:400 clamp(18px,1.25vw,24px)/1.5 var(--sans);color:var(--ink);text-wrap:balance}.alb-at{max-width:none!important;padding:0 calc(var(--u)*48)!important}.alb-at p{max-width:900px}.alb-at__ph{display:flex;gap:20px;width:100%}.alb-at__ph img{min-width:0;width:100%;height:auto;aspect-ratio:auto;display:block}.alb-at .lnk{width:auto!important;min-width:min(100%,360px);gap:32px}@media(max-width:900px){.alb-at{margin-top:72px;gap:28px;padding:0 16px!important}.alb-at__ph{gap:8px}}

.alb-rel{display:flex;justify-content:center;margin:48px 0 0}.alb-rel .lnk{width:auto!important;min-width:min(100%,360px);gap:32px}

.alb-lead{max-width:900px;margin:0 auto calc(var(--u) * 100);padding:0 16px;text-align:center}.alb-lead p{margin:0;font:400 clamp(16px,1.15vw,22px)/1.55 var(--sans);color:var(--ink);text-wrap:balance}.alb-lead p+p{margin-top:1.2em}.alb-lead--about{margin-top:clamp(64px,calc(var(--u) * 120),120px);margin-bottom:0}@media(max-width:900px){.alb-lead{margin-bottom:36px;text-align:left}}.alb-lead .alb-k{margin:0 0 20px}
.alb .alb-head .alb-head__script--br{aspect-ratio:1877/553;-webkit-mask-image:url(assets/atmosphere/script-branding.png?v=3);mask-image:url(assets/atmosphere/script-branding.png?v=3);width:calc(var(--u) * 760)}@media(max-width:900px){.alb .alb-head .alb-head__script--br{width:min(80vw,380px)}}
@media(min-width:901px){.alb .alb-hero__big{font-size:calc(var(--u) * 303);top:calc(var(--u) * 442)}}@media(max-width:900px){.alb .alb-hero__big{font-size:15.6vw!important}}
.alb-h1-sm{font-size:.62em;font-weight:inherit;-webkit-text-stroke:.018em currentColor;display:inline-block;margin-bottom:.1em}
.alb-sign{display:flex;align-items:center}.alb-sign img{width:min(100%,320px);height:auto;aspect-ratio:auto}

/* ===== Alberti project page — 1920 Figma frame, scaled by --u on desktop ===== */
.alb{--u:calc(100vw / 1920);background:#fff;color:var(--ink);position:relative;z-index:2}
.alb-hero{position:relative;height:calc(var(--u) * 1080);overflow:hidden}
.alb-hero__big{position:absolute;left:50%;top:calc(var(--u) * 390);translate:-50% 0;margin:0;font:400 calc(var(--u) * 400)/1 var(--serif);letter-spacing:-.02em;text-transform:uppercase;color:#333;white-space:nowrap}
.alb-hero__img{position:absolute;left:calc(var(--u) * 670);top:calc(var(--u) * 175);width:calc(var(--u) * 579);height:calc(var(--u) * 829);object-fit:cover;z-index:1}
.alb-head{text-align:center;padding:calc(var(--u) * 190) var(--pad) calc(var(--u) * 140)}
.alb-head h1{margin:0;font:400 calc(var(--u) * 110)/1 var(--serif);text-transform:uppercase;letter-spacing:-.01em;color:var(--ink)}
.alb-head__script{display:block;margin:calc(var(--u) * -40) auto 0;width:calc(var(--u) * 944);aspect-ratio:944/250;background:var(--accent);-webkit-mask:url(assets/alberti/script-interior-design.png) center/contain no-repeat;mask:url(assets/alberti/script-interior-design.png) center/contain no-repeat}
.alb-head__desc{max-width:34em;margin:calc(var(--u) * 60) auto 0;font:400 clamp(16px,.95vw,18px)/1.5 var(--sans);text-wrap:balance}
.alb-head__place{margin:calc(var(--u) * 120) 0 0;font:600 clamp(16px,1.05vw,20px)/1.2 var(--sans);text-transform:uppercase;letter-spacing:.02em;color:#5B8DB8}
.alb-wide{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.alb-info{display:grid;grid-template-columns:1fr 1fr;margin:clamp(64px,calc(var(--u) * 120),120px) var(--pad) 0;border-top:1px solid #D7E6F2;border-bottom:1px solid #D7E6F2}
.alb-info>div{padding:calc(var(--u) * 60) 0 calc(var(--u) * 100)}
.alb-info>div:nth-child(2n){border-left:1px solid #D7E6F2;padding-left:calc(var(--u) * 50)}
.alb-info>div:nth-child(n+3){border-top:1px solid #D7E6F2}
.alb-k{margin:0 0 calc(var(--u) * 40);font:700 16px/1.2 var(--sans);text-transform:uppercase;letter-spacing:.04em;color:#5B8DB8}
.alb-v{margin:0;max-width:none;padding-right:calc(var(--u) * 50);font:400 clamp(16px,1.25vw,24px)/1.45 var(--sans)}
.alb-stats{display:grid;grid-template-columns:repeat(2,max-content);gap:calc(var(--u) * 40) calc(var(--u) * 80)}
.alb-stats b{display:block;font:400 calc(var(--u) * 150)/1 var(--serif);color:#7FB0D8;font-variant-numeric:lining-nums}
.alb-stats b sup{font-size:.45em;vertical-align:.9em}
.alb-stats>div>span{display:block;margin-top:12px;font:400 16px/1.2 var(--sans);opacity:.7}
.alb-h2{margin:0;padding:calc(var(--u) * 160) var(--pad) calc(var(--u) * 110);text-align:center;font:400 var(--h2)/1.1 var(--serif);text-transform:uppercase;letter-spacing:-.01em}
.alb-gal{position:relative;height:calc(var(--u) * var(--H))}
.alb-fig{position:absolute;margin:0;left:calc(var(--u) * var(--x));top:calc(var(--u) * var(--y));width:calc(var(--u) * var(--w))}
.alb-fig__img{height:calc(var(--u) * var(--h));overflow:hidden;background:#F2F2F2}
.alb-fig__img img{display:block;width:100%;height:100%;object-fit:cover;transition:scale 1.2s var(--ease)}
.alb-fig:hover .alb-fig__img img{scale:1.03}
.alb-fig figcaption{display:none!important}   /* no photo captions */
.alb-fig--sketch .alb-fig__img{background:#fff;outline:1px solid #E3E3E3}
.alb-fig--sketch img{object-fit:contain}
.alb-brtext{position:absolute;left:calc(var(--u) * 1272);top:calc(var(--u) * 2030);width:calc(var(--u) * 560);margin:0;font:400 16px/1.5 var(--sans)}
/* ===== motion ===== */
/* hero: letters rise out of a blur, the photo opens from the bottom; on scroll the word drifts and the photo floats */
.alb-hero__big .ch{display:inline-block;opacity:0;transform:translateY(.25em);filter:blur(8px)}
.alb-in .alb-hero__big .ch{animation:ch 1s var(--ease) forwards;animation-delay:calc(.2s + var(--i) * .06s)}
.alb-hero__img{opacity:0;scale:1.03;transition:opacity .7s cubic-bezier(.25,.1,.25,1) .7s,scale 1.2s cubic-bezier(.25,.1,.25,1) .7s}
.alb-in .alb-hero__img{opacity:1;scale:1}
/* title block: everything appears together, quickly */
.alb-head h1,.alb-head__script,.alb-head__desc,.alb-head__place{opacity:0;transition:opacity .6s ease}
.alb-head.in h1,.alb-head.in .alb-head__script,.alb-head.in .alb-head__desc,.alb-head.in .alb-head__place{opacity:1}
/* wide photo: a soft fade with a gentle settle */
.alb-widewrap{overflow:hidden;opacity:0;transition:opacity 1.4s cubic-bezier(.25,.1,.25,1)}
.alb-widewrap .alb-wide{scale:1.04;transition:scale 2.4s cubic-bezier(.25,.1,.25,1)}
.alb-widewrap.in{opacity:1}.alb-widewrap.in .alb-wide{scale:1}
/* info grid: the hairlines draw in, the cells follow one by one, numbers count up */
.alb-info{border-color:transparent!important;background:linear-gradient(#D7E6F2,#D7E6F2) 0 0/0 1px no-repeat,linear-gradient(#D7E6F2,#D7E6F2) 100% 100%/0 1px no-repeat;transition:background-size 1.4s var(--ease)}
.alb-info.in{background-size:100% 1px,100% 1px}
.alb-info>div{opacity:0;translate:0 30px;transition:opacity 1s var(--ease),translate 1s var(--ease)}
.alb-info.in>div{opacity:1;translate:0 0}
.alb-info.in>div:nth-child(2){transition-delay:.12s}.alb-info.in>div:nth-child(3){transition-delay:.24s}.alb-info.in>div:nth-child(4){transition-delay:.36s}
/* section titles: letters rise one by one */
.alb-h2 .ch{display:inline-block;opacity:0;transform:translateY(.5em);filter:blur(4px)}
.alb-h2.in .ch{animation:ch .9s var(--ease) forwards;animation-delay:calc(var(--i) * .035s)}
/* photos: a soft fade-up with a barely-there settle; neighbours in a row follow a beat later */
.alb-fig{--dl:calc(var(--x) / 1920 * .25s)}
.alb-fig__img,.alb-fig figcaption{opacity:0;translate:0 28px;transition:opacity 1.4s cubic-bezier(.25,.1,.25,1) var(--dl),translate 1.6s cubic-bezier(.25,.1,.25,1) var(--dl)}
.alb-fig__img img{scale:1.04;transition:scale 2.4s cubic-bezier(.25,.1,.25,1) var(--dl)}
.alb-fig figcaption{transition-delay:calc(var(--dl) + .25s)}
.alb-fig.in .alb-fig__img{opacity:1;translate:0 0}
.alb-fig.in figcaption{opacity:.8;translate:0 0}
.alb-fig.in .alb-fig__img img{scale:1}
.alb-fig.in:hover .alb-fig__img img{scale:1.02;transition:scale 1.2s var(--ease)}
.alb-brtext{opacity:0;translate:0 24px;transition:opacity 1s var(--ease) .4s,translate 1s var(--ease) .4s}
.alb-brtext.in{opacity:1;translate:0 0}
@media (max-width:900px){
  .alb{--u:calc(100vw / 390)}
  /* phones: two full screens — the word + photo, then the title + text — each centred in the screen below the header */
  .alb-hero{--c:calc(60px + (100svh - 60px) / 2);height:100vh;height:100svh}
  .alb-hero__big{top:calc(var(--c) - var(--u) * 32);font-size:calc(var(--u) * 86)}
  .alb-hero__img{left:calc(50% - var(--u) * 105);top:calc(var(--c) - var(--u) * 150);width:calc(var(--u) * 210);height:calc(var(--u) * 300)}
  .alb-head{display:flex;flex-direction:column;align-items:center;box-sizing:border-box;padding:48px 16px 64px}   /* the title block follows straight after the full-screen hero */
  .alb-head h1{font-size:clamp(34px,10vw,48px)}
  .alb-head__script{width:min(86vw,420px);margin-top:-14px}
  .alb-head__desc{margin-top:24px}
  .alb-head__place{margin-top:32px}
  .alb-wide{aspect-ratio:4/3}
  .alb-info{grid-template-columns:1fr;margin:64px 16px 0}
  .alb-info>div{padding:28px 0 32px}
  .alb-info>div:nth-child(2n){border-left:0;padding-left:0}
  .alb-info>div+div{border-top:1px solid #D7E6F2}
  .alb-k{margin-bottom:16px}
  .alb-stats{gap:24px 32px;grid-template-columns:repeat(2,minmax(0,1fr))}   /* labels wrap inside the screen */
  .alb-stats>div>span{white-space:normal;line-height:1.35}
  .alb-stats b{font-size:64px}
  .alb-h2{padding:72px 16px 32px}
  .alb-gal{height:auto;display:flex;flex-direction:column;gap:16px!important;padding:0 16px}
  .alb-fig{position:static;width:auto}
  .alb-fig__img{height:auto;aspect-ratio:var(--w)/var(--h)}
  .alb-fig figcaption{margin-top:8px}
  .alb-brtext{position:static;width:auto}
}
/* client review: centred — title, the quote, then who said it */
.alb-sp{height:calc(var(--u) * 160)}
.alb-rev{text-align:center;padding:0 var(--pad) calc(var(--u) * 264)}   /* bottom air = top air (spacer + title padding) */
.alb-rev__q{margin:0 auto;max-width:28em;font:400 clamp(18px,1.35vw,26px)/1.55 var(--sans);text-wrap:balance;opacity:0;translate:0 24px;transition:opacity 1.2s cubic-bezier(.25,.1,.25,1),translate 1.2s cubic-bezier(.25,.1,.25,1)}
.alb-rev__who{margin:clamp(44px,4vw,72px) 0 0;font:500 16px/1.4 var(--sans);text-transform:uppercase;letter-spacing:.02em;opacity:0;transition:opacity 1s ease .3s}
.alb-rev.in .alb-rev__q{opacity:1;translate:0 0}.alb-rev.in .alb-rev__who{opacity:.7}
@media (max-width:900px){.alb-sp{height:48px}.alb-rev{padding:0 16px 184px}.alb-rev__who{margin-bottom:0}}
@media (prefers-reduced-motion:reduce){.alb-info{background:none!important;border-color:#D7E6F2!important}.alb *{transition:none!important;animation:none!important;opacity:1!important;translate:none!important;clip-path:none!important;filter:none!important;transform:none!important}}
</style>
'''

JS = '''
<script>
/* Atmosphere page motion */
(()=>{const split=(el,step)=>{let i=0;el.innerHTML=el.textContent.split(' ').map(w=>'<span style="white-space:nowrap">'+[...w].map(c=>`<span class="ch" style="--i:${i++}">${c}</span>`).join('')+'</span>').join(' ')};
  document.querySelectorAll('.alb-hero__big,.alb-h2').forEach(split);
  requestAnimationFrame(()=>requestAnimationFrame(()=>document.body.classList.add('alb-in')));
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  /* numbers count up once */
  const count=box=>box.querySelectorAll('[data-n]').forEach(s=>{const to=+s.dataset.n,fr=+(s.dataset.from||0);if(reduce){s.textContent=to;return}const t0=performance.now(),D=1600;
    const f=t=>{const p=Math.min(1,(t-t0)/D),e=1-Math.pow(1-p,3);s.textContent=Math.round(fr+(to-fr)*e);if(p<1)requestAnimationFrame(f)};s.textContent=fr;requestAnimationFrame(f)});
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.classList.add('in');if(e.target.classList.contains('alb-info'))count(e.target);io.unobserve(e.target)}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
  const all=[...document.querySelectorAll('.alb-head,.alb-widewrap,.alb-info,.alb-h2,.alb-fig,.alb-brtext,.alb-rev')];all.forEach(el=>io.observe(el));
  /* safety net: anything already above the fold line (e.g. after a fast scroll or a jump) is shown at once */
  const sweep=()=>{for(const el of all){if(el.classList.contains('in'))continue;if(el.getBoundingClientRect().top<innerHeight*.94){el.classList.add('in');if(el.classList.contains('alb-info'))count(el);io.unobserve(el)}}};
  addEventListener('scroll',sweep,{passive:true});addEventListener('load',sweep);setTimeout(sweep,300);
  if(reduce)return;
  })();
</script>
'''


HERO_JS = """<style>/* title block: quick, subtle staggered rise, started only when the block is really in view */
.alb-head .alb-sbid,.alb-head h1,.alb-head .alb-head__script,.alb-head .alb-head__desc,.alb-head .alb-head__place{transition:opacity .9s cubic-bezier(.22,.61,.36,1),translate 1s cubic-bezier(.22,.61,.36,1)!important}
.alb-head:not(.on) .alb-sbid,.alb-head:not(.on) h1,.alb-head:not(.on) .alb-head__script,.alb-head:not(.on) .alb-head__desc,.alb-head:not(.on) .alb-head__place{opacity:0!important;translate:0 26px}
.alb-head.on .alb-sbid,.alb-head.on h1,.alb-head.on .alb-head__script,.alb-head.on .alb-head__desc,.alb-head.on .alb-head__place{opacity:1!important;translate:0 0}
.alb-head.on h1{transition-delay:.12s!important}.alb-head.on .alb-head__script{transition-delay:.26s!important}.alb-head.on .alb-head__desc{transition-delay:.38s!important}.alb-head.on .alb-head__place{transition-delay:.48s!important}
@media(prefers-reduced-motion:reduce){.alb-head *{translate:none!important;transition:none!important;opacity:1!important}}
</style><script>
(()=>{const h=document.querySelector('.alb-head');if(!h)return;
/* fires once the block's top has risen into the upper 60% of the screen */
const chk=()=>{if(h.getBoundingClientRect().top<innerHeight*.6){h.classList.add('on');removeEventListener('scroll',chk)}};
const iv=setInterval(()=>{chk();if(h.classList.contains('on'))clearInterval(iv)},80);addEventListener('scroll',chk,{passive:true});chk()})();
</script><style>.alb-hero__img,.alb-in .alb-hero__img{scale:1!important;transition:opacity .7s cubic-bezier(.25,.1,.25,1) .7s!important}</style><script>
/* hero video: plays from the moment it starts fading in; its first 0.7s is a still frame,
   so the motion begins exactly when the video is fully visible. Loops skip that still part. */
(()=>{const v=document.querySelector('.alb-hero__img');if(!v||v.tagName!=='VIDEO')return;let go=false;
const start=()=>{if(go)return;go=true;v.play().catch(()=>{})};
v.addEventListener('transitionstart',e=>{if(e.propertyName==='opacity')start()});
v.addEventListener('ended',()=>{v.currentTime=.7;v.play().catch(()=>{})});
setTimeout(start,3000);/* phones (iOS) may pause or block a video off screen or in low-power mode: retry when it comes into view or on the first touch */const kick=()=>{if(go&&v.paused&&!v.ended)v.play().catch(()=>{})};if('IntersectionObserver'in window)new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){start();kick()}}),{threshold:.2}).observe(v);['touchstart','scroll'].forEach(t=>addEventListener(t,kick,{passive:true}))})();
</script>"""


def build(L, src, out):
    t = T[L]
    s = (ROOT / src).read_text(encoding='utf-8')
    hdr = re.search(r'<header class="header">.*?</header>', s, re.S).group(0)
    start = s.index('<section class="hero" id="top">')
    end = s.index('<section class="cta cta2" id="request">')
    mid = s[start:end]
    contact = re.search(r'<section class="cta" id="contact">.*?</section>', mid, re.S).group(0)
    contact = re.sub(r'(<img src=")[^"]*(" alt="" id="ctaImg">)', r'\1assets/atmosphere/a01.webp\2', contact)
    tst = re.search(r'<section class="tst" id="testimonials">.*?</section>', mid, re.S).group(0)
    m = re.search(r"\['([^']*So\. Shell[^']*)','([^']*)'\]", s)
    who, quote = m.group(1).replace('\\n', ' '), m.group(2)
    stub = mid.replace(contact, '').replace('id="top"', 'id="top-main"')
    stub = re.sub(r'(<img\b[^>]*?)\ssrc="[^"]*"', r'\1', stub)
    stub = re.sub(r'<header class="header">.*?</header>', '', stub, flags=re.S)

    top = f'''{hdr}
<section class="alb" id="top">
  <div class="alb-hero"><p class="alb-hero__big" aria-hidden="true">{t["big"]}</p><video class="alb-hero__img" src="assets/atmosphere/hero.mp4?v=9" poster="assets/atmosphere/hero-poster.jpg?v=2" autoplay muted playsinline preload="auto" aria-label="{t["t2"]}"></video></div>
  <div class="alb-head">
    <h1><span class="alb-h1-sm">{t["t1"]}</span><br>{t["t2"]}</h1>
    <span class="alb-head__script alb-head__script--br" role="img" aria-label="Branding"></span>
    <p class="alb-head__desc">{t["desc"]}</p>
    <p class="alb-head__place">{t["place"]}</p>
  </div>
  <div class="alb-widewrap"><img class="alb-wide" src="assets/atmosphere/a01.webp" alt="{t["t1"]}"></div>
  <div class="alb-info">
    <div><p class="alb-k">{t["role_k"]}</p><p class="alb-v">{t["role"]}</p></div>
    <div><p class="alb-k">{t["task_k"]}</p><p class="alb-v">{t["task"]}</p></div>
    <div class="alb-sign"><img src="assets/logo-brown.svg" alt="Oksana Panteleyko"></div>
    <div><p class="alb-k">{t["res_k"]}</p><p class="alb-v">{t["res"]}</p></div>
  </div>
  <div class="alb-lead alb-lead--about"><p class="alb-k">{"About" if L == "en" else "Про проєкт"}</p><p>{t["about"]}</p></div>
</section>
<section class="alb alb--br">
  <h2 class="alb-h2">{t["h2s"]}</h2><div class="alb-lead">{t["x2"]}</div>
  {stack(["a08.webp", "a03.webp"], t)}
  <div class="alb-sp"></div>
</section>
{contact}
<section class="alb alb--br">
  <h2 class="alb-h2">{t["h3s"]}</h2><div class="alb-lead">{t["x3"]}</div>
  {stack(["a10.webp"], t)}
  <h2 class="alb-h2">{t["h4s"]}</h2><div class="alb-lead">{t["x4"]}</div>
  {stack(["a11.gif", "a13.webp"], t)}
  <h2 class="alb-h2">{t["h5s"]}</h2><div class="alb-lead">{t["x5"]}</div>
  {stack(["a16.webp", "a19.gif"], t)}
  <h2 class="alb-h2">{t["h6s"]}</h2><div class="alb-lead">{t["x6"]}</div>
  {stack(["a14.webp", "a17.webp", "a20.webp"], t)}
  <div class="alb-sp"></div>
</section>
<div class="pf-stub" hidden aria-hidden="true">{stub}</div>
'''
    s = s[:start] + top + s[end:]
    # both request blocks use the same project photo
    s = re.sub(r'(<img src=")[^"]*(" alt="" id="cta2Img">)', r'\1assets/atmosphere/a01.webp\2', s, count=1)
    s = re.sub(r'<script type="module">\s*/\* Project locations:.*?</script>', '', s, count=1, flags=re.S)
    s = re.sub(r'<a href="(ua\.html|index\.html)"( class="lang__on")? lang="uk"', lambda m: f'<a href="atmosphere-ua.html"{m.group(2) or ""} lang="uk"', s)
    s = re.sub(r'<a href="(ua\.html|index\.html)"( class="lang__on")? lang="en"', lambda m: f'<a href="atmosphere.html"{m.group(2) or ""} lang="en"', s)
    keep = {'#top', '#request', '#contacts', '#contact', '#testimonials'}
    s = re.sub(r'href="(#[a-z][\w-]*)"', lambda m: m.group(0) if m.group(1) in keep else f'href="{t["home"]}{m.group(1)}"', s)
    # inner page: no preloader unless loading is slow (same as the portfolio page)
    s = s.replace('<body class="preloading">', '<body>', 1)
    s = s.replace("if(reduce){finish();writeTitle();return}", "if(reduce||window.__noPre){if(!window.__noPre)finish();writeTitle();return}", 1)
    s = s.replace('<div class="pre" id="pre"', "<script>window.__noPre=true;</script>\n<div class=\"pre\" id=\"pre\" style=\"display:none\"", 1)
    s = s.replace('</body>', """<script>
(()=>{const pre=document.getElementById('pre');if(!pre)return;
  const t=setTimeout(()=>{if(document.readyState==='complete')return;const a=pre.querySelector('.pre__art');},700)   /* inner pages: never show the preloader */;
  const done=()=>{clearTimeout(t);if(pre.style.display==='none'){pre.remove();return}pre.animate([{opacity:1},{opacity:0}],{duration:500,easing:'ease',fill:'forwards'}).onfinish=()=>pre.remove()};
  document.readyState==='complete'?done():addEventListener('load',done)})();
</script>
</body>""", 1)
    s = re.sub(r'<title>.*?</title>', f'<title>{t["title"]}</title>', s, count=1, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    s = s.replace('</body>', JS + HERO_JS + '</body>', 1)
    s = more_projects.insert(s, L, 'atmosphere')
    (ROOT / out).write_text(s, encoding='utf-8')
    print(out, 'written')


from PIL import Image
for _f in [f for f in (ROOT / 'assets/atmosphere').iterdir() if f.suffix in ('.webp', '.gif', '.png')]:
    SIZES[_f.name] = Image.open(_f).size
build('en', 'index.html', 'atmosphere.html')
build('ua', 'ua.html', 'atmosphere-ua.html')

import runpy as _r,os as _o;_r.run_path(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'canonical.py'))
