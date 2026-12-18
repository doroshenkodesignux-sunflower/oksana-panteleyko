#!/usr/bin/env python3
"""Build the Apartment “Azur Cap d’Ail” project page (same template as French House / Alberti)
from the main pages (run after build_ua.py).

azur.html    <- index.html (EN shell)
azur-ua.html <- ua.html    (UA shell)

Rooms: kitchen-living, bedroom 1, bedroom 2, bathroom, hallway; a call to action sits between
every two rooms (the two photo request blocks plus short text CTAs).
"""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import more_projects

ROOT = pathlib.Path(__file__).resolve().parent.parent

T = {
    'en': dict(
        title='Apartment “Azur Cap d’Ail” — Oksana Panteleyko, Interior Architect',
        big='Azur Cap\u00a0d’Ail', t1='Apartment', t2='“Azur Cap d’Ail”',
        desc='A private apartment on the Riviera with a view of the sea: an open kitchen-living room, two calm bedrooms, a spa-like bathroom and a warm entrance hall — in soft beige, light oak and natural textures.',
        place='Monaco',
        role_k='My role', role='Interior Designer<br>Art Director',
        task_k='Task', res_k='Result', scope_k='Spaces',
        scope='Kitchen-living room<br>2 bedrooms<br>Bathroom<br>Hallway',
        task='Create a light, airy home by the sea that feels like a holiday every day: open living space facing the terrace, quiet bedrooms for rest and a bathroom with the mood of a spa.',
        res='A soft, sunlit interior in beige and warm wood: a herringbone oak floor through the whole apartment, rounded furniture, layered light and calm textures that let the sea view lead.',
        h_k='Kitchen &amp; living room', h_b1='Bedroom 1', h_b2='Bedroom 2', h_w='Bathroom', h_h='Hallway',
        cta1='Dreaming of a home like this?', cta2='Every space starts with your story.', cta3='Let’s create a calm, beautiful home together.',
        btn='Discuss your project',
        alt='Apartment Azur Cap d’Ail',
        me='azur.html', other='azur-ua.html', home='index.html',
    ),
    'ua': dict(
        title='Апартаменти «Azur Cap d’Ail» — Оксана Пантелейко, архітектор інтер’єрів',
        big='Azur Cap\u00a0d’Ail', t1='Апартаменти', t2='«Azur Cap d’Ail»',
        desc='Приватні апартаменти на Рив’єрі з видом на море: відкрита кухня-вітальня, дві спокійні спальні, санвузол у настрої спа й теплий передпокій — у м’яких бежевих тонах, світлому дубі й натуральних фактурах.',
        place='Монако',
        role_k='Моя роль', role='Дизайнер інтер’єру<br>Арт-директор',
        task_k='Завдання', res_k='Результат', scope_k='Простори',
        scope='Кухня-вітальня<br>2 спальні<br>Санвузол<br>Передпокій',
        task='Створити світлий, повний повітря дім біля моря, у якому щодня відчуваєш відпочинок: відкритий простір вітальні з виходом на терасу, тихі спальні та санвузол у настрої спа.',
        res='М’який, наповнений сонцем інтер’єр у бежевих тонах і теплому дереві: дубова «ялинка» по всій квартирі, округлі меблі, багатошарове світло й спокійні фактури, що лишають головну роль виду на море.',
        h_k='Кухня-вітальня', h_b1='Спальня 1', h_b2='Спальня 2', h_w='Санвузол', h_h='Передпокій',
        cta1='Мрієте про такий дім?', cta2='Кожен простір починається з вашої історії.', cta3='Створімо разом спокійний, гарний дім.',
        btn='Обговорити проєкт',
        alt='Апартаменти Azur Cap d’Ail',
        me='azur-ua.html', other='azur.html', home='ua.html',
    ),
}

G = 144   # gap between rows, 1920 frame px
K_ = [('k1', 48, 0, 1824, 1140),
      ('k2', 48, 1284, 600, 800), ('k3', 656, 1284, 1216, 800),
      ('k4', 48, 2228, 1216, 800), ('k5', 1272, 2228, 600, 800),
      ('k6', 48, 3172, 908, 1000), ('k8', 964, 3172, 908, 1000),
      ('k9', 48, 4316, 908, 1000), ('k7', 964, 4316, 908, 1000)]
K_END = 5316
B1_ = [('b1', 48, 0, 1824, 1300),
       ('b2', 48, 1444, 600, 800), ('b3', 656, 1444, 600, 800), ('b4', 1264, 1444, 608, 800),
       ('b5', 48, 2388, 908, 1135), ('b7', 964, 2388, 908, 1135),
       ('b8', 48, 3667, 908, 1135), ('b6', 964, 3667, 908, 1135)]
B1_END = 4802
B2_ = [('c1', 48, 0, 1824, 1140),
       ('c2', 48, 1284, 600, 800), ('c3', 656, 1284, 600, 800), ('c4', 1264, 1284, 608, 800)]
B2_END = 2084
W_ = [('w1', 48, 0, 1216, 860), ('w2', 1272, 0, 600, 860),
      ('w3', 48, 1004, 600, 860), ('w4', 656, 1004, 600, 860), ('w5', 1264, 1004, 608, 860),
      ('w6', 48, 2008, 600, 860), ('w7', 656, 2008, 1216, 860)]
W_END = 2868
H_ = [('h1', 48, 0, 1824, 1140),
      ('h2', 48, 1284, 908, 1070), ('h3', 964, 1284, 908, 1070)]
H_END = 2354


def gallery(items, top, end, t, extra=''):
    figs = [f'<figure class="alb-fig" style="--x:{x};--y:{y - top};--w:{w};--h:{h}">'
            f'<div class="alb-fig__img"><img src="assets/azur/{f}.webp" alt="{t["alt"]}" loading="lazy"></div></figure>'
            for f, x, y, w, h in items]
    return f'<div class="alb-gal" style="--H:{end - top}">' + ''.join(figs) + extra + '</div>'


def cta(text, t):
    return (f'<div class="az-cta"><p class="az-cta__t">{text}</p>'
            f'<a class="btn btn--dark az-cta__b" href="#request">{t["btn"]} <span class="plus"></span></a></div>')


CSS = '''
<style>/* the header sits outside the page blocks so nothing scrolls over it; it keeps the hero's scale unit */
.header{--u:min(calc(100vw / 1920),calc(100vh / 1080));z-index:60!important}</style>
<style id="alb-css">
/* section heading: space below = half the space above */
.alb .alb-h2{padding-bottom:calc(var(--u) * 80)}@media(max-width:900px){.alb .alb-h2{padding-bottom:36px}}

.alb > .alb-info:last-child{margin-bottom:0}section.alb#top{padding-bottom:clamp(64px,calc(var(--u) * 120),120px)}@media(max-width:900px){section.alb#top{padding-bottom:64px}}

@media(min-width:901px){.alb .alb-hero__big{font-size:calc(var(--u) * 132);top:calc(var(--u) * 524)}
/* the photo covers the middle: "Azur" sits to its left, "Cap d’Ail" to its right */
.alb .alb-hero__big{display:flex;justify-content:space-between;left:calc(var(--u) * 48);width:calc(var(--u) * 1824);translate:none}}
@media(max-width:900px){.alb .alb-hero__big{font-size:14vw!important}}

/* short text call to action between rooms */
.az-cta{display:flex;flex-direction:column;align-items:center;gap:clamp(28px,calc(var(--u)*40),40px);padding:calc(var(--u)*200) var(--pad) 0;text-align:center}
.az-cta__t{margin:0;font:400 clamp(28px,calc(var(--u)*56),56px)/1.15 var(--serif);text-transform:uppercase;letter-spacing:-.01em;color:var(--ink);text-wrap:balance}
@media(max-width:900px){.az-cta{padding:96px 16px 0;gap:28px}.az-cta__t{font-size:clamp(26px,7.6vw,34px)}.az-cta .btn{width:100%}}
.fh-band{margin:0 0 calc(var(--u)*144);padding:0 16px;display:flex;flex-direction:column;align-items:center;gap:16px}
.fh-band .fh-band__k{margin:0;text-align:center;font:600 clamp(16px,calc(100vw / 1920 * 20),20px)/1.4 var(--serif);letter-spacing:.01em;text-transform:uppercase;color:var(--ink)}
.fh-dn{position:relative;width:min(100%,1200px,calc((100svh - 300px) * 1.34))}
.fh-dn__img{position:relative;aspect-ratio:1.34;overflow:hidden}.fh-dn__img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fh-dn .fh-dn__n{animation:fhdn 5.333s ease-in-out infinite}
.fh-dn__bars{position:absolute;left:24px;right:24px;bottom:24px;display:flex;gap:12px;z-index:2}
.fh-dn__bars i{flex:1;height:2px;background:rgba(255,255,255,.45);overflow:hidden}
.fh-dn__bars b{display:block;height:100%;background:#fff;transform-origin:left;transform:scaleX(0);animation:fhb1 5.333s linear infinite}
.fh-dn__bars i+i b{animation-name:fhb2}
@keyframes fhb1{0%{transform:scaleX(0)}50%,100%{transform:scaleX(1)}}
@keyframes fhb2{0%,50%{transform:scaleX(0)}100%{transform:scaleX(1)}}
@media(max-width:900px){.fh-dn__bars{left:12px;right:12px;bottom:12px;gap:8px}}
@keyframes fhdn{0%,42%{opacity:0}50%,92%{opacity:1}100%{opacity:0}}
.fh-dn__cap{position:absolute;left:24px;bottom:24px;margin:0;display:flex;gap:12px;font:600 16px/1 var(--sans);text-transform:uppercase;letter-spacing:.06em;color:#fff;background:rgba(34,22,19,.55);padding:12px 16px}
.fh-dn__nl{opacity:.45;animation:fhcap 5.333s steps(1) infinite}.fh-dn__d{opacity:1;animation:fhcap2 5.333s steps(1) infinite}
@keyframes fhcap{0%{opacity:.45}44%{opacity:1}94%{opacity:.45}}@keyframes fhcap2{0%{opacity:1}44%{opacity:.45}94%{opacity:1}}
@media(max-width:900px){.fh-band{margin-bottom:40px;gap:20px}.fh-dn__cap{left:12px;bottom:12px;padding:10px 12px}}
@media(prefers-reduced-motion:reduce){.fh-dn__bars b,.fh-dn .fh-dn__n,.fh-dn__d,.fh-dn__nl{animation:none}}

.alb-at{max-width:900px;margin:calc(var(--u)*160) auto 0;padding:0 16px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:40px}.alb-at p{margin:0;font:400 clamp(18px,1.25vw,24px)/1.5 var(--sans);color:var(--ink);text-wrap:balance}.alb-at{max-width:none!important;padding:0 calc(var(--u)*48)!important}.alb-at p{max-width:900px}.alb-at__ph{display:flex;gap:20px;width:100%}.alb-at__ph img{min-width:0;width:100%;height:auto;aspect-ratio:auto;display:block}.alb-at .lnk{width:auto!important;min-width:min(100%,360px);gap:32px}@media(max-width:900px){.alb-at{margin-top:72px;gap:28px;padding:0 16px!important}.alb-at__ph{gap:8px}}

.alb-rel{display:flex;justify-content:center;margin:48px 0 0}.alb-rel .lnk{width:auto!important;min-width:min(100%,360px);gap:32px}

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
/* Azur page motion */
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


JS2 = """<style>/* info block: each cell rises softly when it actually comes into view */
.alb-info>div,.alb-info.in>div{opacity:0;translate:0 14px;transition:opacity .7s cubic-bezier(.22,.61,.36,1),translate .8s cubic-bezier(.22,.61,.36,1);transition-delay:0s}
.alb-info>div.on{opacity:1;translate:0 0}
.alb-info>div.on>*:nth-child(2){transition-delay:.08s}
@media(prefers-reduced-motion:reduce){.alb-info>div{opacity:1!important;translate:none!important}}
</style><script>
(()=>{const cells=[...document.querySelectorAll('.alb-info>div')];if(!cells.length)return;
const io=new IntersectionObserver(es=>{let k=0;es.forEach(e=>{if(!e.isIntersecting)return;const c=e.target;c.style.transitionDelay=(k++*0.1)+'s';c.classList.add('on');io.unobserve(c)})},{threshold:.35,rootMargin:'0px 0px -8% 0px'});
cells.forEach(c=>io.observe(c))})();
</script><style>/* title block: quick, subtle staggered rise, started only when the block is really in view */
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
</script><style>#contact2+section{position:relative;z-index:2;margin-top:-100vh;margin-top:-100svh;box-shadow:0 -30px 80px rgba(0,0,0,.12)}</style><script>
(()=>{const S=document.getElementById('contact2');if(!S)return;const I=S.querySelector('#ctaImg2'),C=S.querySelector('.cta__card'),W=S.querySelector('.cta__wrap');
const cl=v=>Math.min(1,Math.max(0,v));
function lay(){const H=innerHeight,h=C.offsetHeight,hd=document.querySelector('.header').offsetHeight;W.style.paddingBottom=(Math.max(40,H-(hd+24)-h)+H)+'px'}
function on(){const r=S.getBoundingClientRect(),p=cl(-r.top/Math.max(1,r.height-innerHeight));I.style.scale=(1.12-p*.1).toFixed(4);I.style.translate=`0 ${((p-.5)*-4).toFixed(2)}%`;
const t=Math.max(0,innerHeight-S.nextElementSibling.getBoundingClientRect().top),l=.15*t*t/(t+.4*innerHeight);C.style.transform=l?`translate3d(0,${(-l).toFixed(1)}px,0)`:''}
lay();on();addEventListener('resize',()=>{lay();on()});addEventListener('scroll',()=>requestAnimationFrame(on),{passive:true});
S.querySelectorAll('.cta__fields input').forEach(i=>i.addEventListener('input',()=>i.parentNode.classList.toggle('filled',!!i.value)));})();
</script>"""


def build(L, src, out):
    t = T[L]
    s = (ROOT / src).read_text(encoding='utf-8')
    hdr = re.search(r'<header class="header">.*?</header>', s, re.S).group(0)
    start = s.index('<section class="hero" id="top">')
    end = s.index('<section class="cta cta2" id="request">')
    mid = s[start:end]
    contact = re.search(r'<section class="cta" id="contact">.*?</section>', mid, re.S).group(0)
    contact = re.sub(r'(<img src=")[^"]*(" alt="" id="ctaImg">)', r'\1assets/azur/k3.webp\2', contact)
    contact2 = (contact.replace('id="contact"', 'id="contact2"').replace('id="ctaImg"', 'id="ctaImg2"')
                .replace('assets/azur/k3.webp', 'assets/azur/b1.webp'))
    tst = re.search(r'<section class="tst" id="testimonials">.*?</section>', mid, re.S).group(0)
    m = re.search(r"\['([^']*So\. Shell[^']*)','([^']*)'\]", s)
    who, quote = m.group(1).replace('\\n', ' '), m.group(2)
    stub = mid.replace(contact, '').replace('id="top"', 'id="top-main"')
    stub = re.sub(r'(<img\b[^>]*?)\ssrc="[^"]*"', r'\1', stub)
    stub = re.sub(r'<header class="header">.*?</header>', '', stub, flags=re.S)

    top = f'''{hdr}
<section class="alb" id="top">
  <div class="alb-hero"><p class="alb-hero__big" aria-hidden="true">{t["big"]}</p><img class="alb-hero__img" src="assets/azur/k9.webp" alt="{t["t1"]} {t["t2"]}"></div>
  <div class="alb-head">
    <h1>{t["t1"]}<br>{t["t2"]}</h1>
    <span class="alb-head__script" role="img" aria-label="Interior Design"></span>
    <p class="alb-head__desc">{t["desc"]}</p>
    <p class="alb-head__place">{t["place"]}</p>
  </div>
  <div class="alb-widewrap"><img class="alb-wide" src="assets/azur/k4.webp" alt="{t["t1"]}"></div>
  <div class="alb-info">
    <div><p class="alb-k">{t["role_k"]}</p><p class="alb-v">{t["role"]}</p></div>
    <div><p class="alb-k">{t["task_k"]}</p><p class="alb-v">{t["task"]}</p></div>
    <div><p class="alb-k">{t["scope_k"]}</p><p class="alb-v">{t["scope"]}</p></div>
    <div><p class="alb-k">{t["res_k"]}</p><p class="alb-v">{t["res"]}</p></div>
  </div>
</section>
<section class="alb alb--br">
  <h2 class="alb-h2">{t["h_k"]}</h2>
  {gallery(K_, 0, K_END, t)}
  <div class="alb-sp"></div>
</section>
{contact}
<section class="alb alb--br">
  <h2 class="alb-h2">{t["h_b1"]}</h2>
  {gallery(B1_, 0, B1_END, t)}
  {cta(t["cta1"], t)}
  <h2 class="alb-h2">{t["h_b2"]}</h2>
  {gallery(B2_, 0, B2_END, t)}
  <div class="alb-sp"></div>
</section>
{contact2}
<section class="alb alb--br">
  <h2 class="alb-h2">{t["h_w"]}</h2>
  {gallery(W_, 0, W_END, t)}
  {cta(t["cta2"], t)}
  <h2 class="alb-h2">{t["h_h"]}</h2>
  {gallery(H_, 0, H_END, t)}
  <div class="alb-sp"></div>
</section>
<div class="pf-stub" hidden aria-hidden="true">{stub}</div>
'''
    s = s[:start] + top + s[end:]
    # both request blocks use the same project photo
    s = re.sub(r'(<img src=")[^"]*(" alt="" id="cta2Img">)', r'\1assets/azur/b2.webp\2', s, count=1)
    s = re.sub(r'<script type="module">\s*/\* Project locations:.*?</script>', '', s, count=1, flags=re.S)
    s = re.sub(r'<a href="(ua\.html|index\.html)"( class="lang__on")? lang="uk"', lambda m: f'<a href="azur-ua.html"{m.group(2) or ""} lang="uk"', s)
    s = re.sub(r'<a href="(ua\.html|index\.html)"( class="lang__on")? lang="en"', lambda m: f'<a href="azur.html"{m.group(2) or ""} lang="en"', s)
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
    s = s.replace('</body>', JS + JS2 + '</body>', 1)
    s = more_projects.insert(s, L, 'azur')
    (ROOT / out).write_text(s, encoding='utf-8')
    print(out, 'written')


build('en', 'index.html', 'azur.html')
build('ua', 'ua.html', 'azur-ua.html')

import runpy as _r,os as _o;_r.run_path(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'canonical.py'))
