#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COPY of the Alberti page (alberti2.html) — the working version we edit; the original alberti.html stays as it was.
Build the Alberti project page from the main pages (run after build_ua.py).

alberti.html    <- index.html (EN shell)
alberti2-ua.html <- ua.html    (UA shell)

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
        title='Aparthotel “Alberti” — Oksana Panteleyko, Interior Architect',
        big='Alberti', t1='“Alberti”', t2='Apart hotel',
        desc='A boutique aparthotel in the vibrant heart of Nice on the French Riviera: eight unique apartments in a historic 1876 building, a five-minute walk from Place Masséna and ten minutes from the Old Town and the sea. The project covers the interiors and the hotel’s full branding.',
        place='Nice, France',
        role_k='My role', role='Interior Designer<br>Art Director',
        task_k='Task', res_k='Result',
        task='Turn a historic 19th-century building into a modern, comfortable aparthotel with a touch of luxurious elegance, where every apartment has its own character, its own colour palette and a fully equipped kitchen.',
        res='Eight apartments, each unique in its decoration and mood, united by one calm, elegant style that answers the light of the Côte d’Azur. The project is an SBID Awards 2025 finalist in Hotel Bedroom & Suites Design.',
        area='Total area', rooms='Rooms in different configurations', cafe='Café', entr='Entrance hall', year='Year',
        bk_h='Guest reviews from Booking', bk_s='Excellent', bk_n='325 reviews', bk_all='See all reviews', bk_more='Read more', bk_less='Show less', bk_url='https://www.booking.com/hotel/fr/9-alberti.html#tab-reviews', bk=[('Maxim', 'The best hotel of our whole trip along the C\xf4te d\u2019Azur! Everything is new and modern, thought through to the smallest detail. Expensive, quality materials and excellent tableware. A perfect location \u2014 five minutes from the main sights, and yet quiet and pleasant to sleep (the bed is very comfortable too). Friendly staff, always in touch and always ready to help. The hotel has a great caf\xe9 where we had breakfast. Definitely recommend!'), ('Sam', 'A truly beautiful modern building and rooms. Fully equipped with everything you need to enjoy your stay.'), ('Irina', 'If you want an amazing experience in Nice, this aparthotel is highly recommended. Very friendly staff, everything is new, the bed is very comfortable. We stayed in apartment 102 \u2014 a lovely living room with a real French view, high ceilings, original parquet\u2026 We loved the place and the service and will definitely come back.'), ('Yordan', 'We really enjoyed our stay! \u2764\ufe0f A beautiful, cosy and spotlessly clean apartment in a perfect location. Close to everything, yet quiet and peaceful. The host was wonderful, friendly and very helpful. We would definitely stay here again!'), ('Annalisa', 'My third stay here and always great. Excellent location. A modern apartment and staff\u2026 never felt so at home!'), ('Jane', 'Very nice location and street view. Clean, very well equipped, spacious, comfortable. Very helpful and responsive staff. Quiet with the windows closed. Effective air conditioning.'), ('Gulnaz', 'It is rare to find a place you truly don\u2019t want to leave \u2014 these apartments were exactly that. Special thanks for the incredible hospitality: we were welcomed with such care that from the first minutes it felt like visiting good friends. The location is wonderful too, everything you need is nearby. Thank you for the beautiful memories \u2014 if we come to Nice again, we will stay here without a doubt.'), ('Zhanna', 'A clean, cosy apartment in a great location \U0001f44d We loved everything.'), ('Bella', 'Magnificent apartments \u2014 hard to imagine better, especially in Nice. Everything brand new, beautiful and comfortable; the bedding and linen are superb. Special thanks to the owners for the fully equipped modern kitchen. A pleasant surprise was the daily cleaning and the good water thoughtfully left in the fridge. On the ground floor the same owners are preparing to open a caf\xe9 \u2014 I\u2019m sure it will be one of the best places in town.')], h_int='Apartments', apt_d='Eight apartments on two floors, four on each. Every one is designed in its own colour palette and carries its own philosophy, with a fully equipped kitchen — and some open onto a balcony over the city.', view='View apartment', close='Close', apt={'101':'Apartment with balcony, city view','102':'Apartment, city view','103':'Majestic Studio','104':'Superior Studio','201':'Deluxe Apartment with balcony','202':'Design Apartment with balcony','203':'Deluxe Studio','204':'Design Studio'}, h_br='Branding', h_ext='Facade', fac='<p>The historic building’s façade became the key symbol of Alberti’s identity. It reflects the architectural heritage of the place and serves as a visual element that unites the three spaces — the hotel, the restaurant, and the café. The graphic interpretation of the façade forms the foundation of the visual system.</p><p>It functions both as a standalone mark and as a style-defining element, allowing each of the three directions to maintain its individuality while remaining part of a cohesive brand.</p>', h_cafe='Café & Restaurant', tabs=('Exterior','Café & Restaurant','Apartments','Branding'), nav_l='Page sections',
        cap={'ek': 'Entrance + Kitchen', 'k': 'Kitchen', 'b1': 'Bedroom 1', 'b2': 'Bedroom 2', 'lr': 'Living room', 'lr2': 'Living room 2',
             'r1': 'Room 1', 'cu': 'Close-up', 'mask': 'Eye mask for sleeping', 'keys': 'Room keys', 'logo': 'Logo',
             'bc': 'Business cards', 'wl': 'Welcome letter', 'sk': 'Facade sketch'},
        brtext='Each apartment is designed in a unique color palette and carries its own philosophy. Every space invites you to experience a different emotion.',
        tst_k='Client review',
        me='alberti2.html', other='alberti2-ua.html', home='index.html',
    ),
    'ua': dict(
        title='Апартготель «Alberti» — Оксана Пантелейко, архітектор інтер’єрів',
        big='Alberti', t1='«Alberti»', t2='Апарт-готель',
        desc='Бутік-апартготель у самому серці Ніцци на Лазурному березі: вісім унікальних апартаментів в історичній будівлі 1876 року, за п’ять хвилин пішки від площі Массена й за десять — від Старого міста та моря. Проєкт охоплює інтер’єри й повний брендинг готелю.',
        place='Ніцца, Франція',
        role_k='Моя роль', role='Дизайнер інтер’єру<br>Арт-директор',
        task_k='Завдання', res_k='Результат',
        task='Перетворити історичну будівлю XIX століття на сучасний, комфортний апартготель із ноткою розкішної елегантності, де кожні апартаменти мають власний характер, власну колірну палітру й повністю обладнану кухню.',
        res='Вісім апартаментів, кожні унікальні за оформленням і настроєм, об’єднані одним спокійним, елегантним стилем, що відповідає світлу Лазурного берега. Проєкт — фіналіст SBID Awards 2025 у категорії Hotel Bedroom & Suites Design.',
        area='Загальна площа', rooms='Номерів різної конфігурації', cafe='Кафе', entr='Вхідна група', year='Рік',
        bk_h='Відгуки клієнтів з Booking', bk_s='Відмінно', bk_n='325 відгуків', bk_all='Дивитись усі відгуки', bk_more='Читати більше', bk_less='Згорнути', bk_url='https://www.booking.com/hotel/fr/9-alberti.uk.html#tab-reviews', bk=[('Maxim', '\u0426\u0435 \u043d\u0430\u0439\u043a\u0440\u0430\u0449\u0438\u0439 \u0433\u043e\u0442\u0435\u043b\u044c \u0437\u0430 \u0432\u0441\u044e \u043d\u0430\u0448\u0443 \u043f\u043e\u0434\u043e\u0440\u043e\u0436 \u041b\u0430\u0437\u0443\u0440\u043d\u0438\u043c \u0431\u0435\u0440\u0435\u0433\u043e\u043c! \u0423\u0441\u0435 \u043d\u043e\u0432\u0435, \u0441\u0443\u0447\u0430\u0441\u043d\u0435, \u043f\u0440\u043e\u0434\u0443\u043c\u0430\u043d\u0435 \u0434\u043e \u0434\u0440\u0456\u0431\u043d\u0438\u0446\u044c. \u0414\u043e\u0440\u043e\u0433\u0456, \u044f\u043a\u0456\u0441\u043d\u0456 \u043c\u0430\u0442\u0435\u0440\u0456\u0430\u043b\u0438. \u0427\u0443\u0434\u043e\u0432\u0438\u0439 \u043f\u043e\u0441\u0443\u0434. \u0406\u0434\u0435\u0430\u043b\u044c\u043d\u0435 \u0440\u043e\u0437\u0442\u0430\u0448\u0443\u0432\u0430\u043d\u043d\u044f \u2014 \u0437\u0430 5 \u0445\u0432\u0438\u043b\u0438\u043d \u0432\u0456\u0434 \u0433\u043e\u043b\u043e\u0432\u043d\u0438\u0445 \u043f\u0430\u043c\u2019\u044f\u0442\u043e\u043a. \u0406 \u0432\u043e\u0434\u043d\u043e\u0447\u0430\u0441 \u0442\u0438\u0445\u043e, \u043f\u0440\u0438\u0454\u043c\u043d\u043e \u0441\u043f\u0430\u0442\u0438 (\u0456 \u043b\u0456\u0436\u043a\u043e \u0434\u0443\u0436\u0435 \u0437\u0440\u0443\u0447\u043d\u0435)! \u041f\u0440\u0438\u0432\u0456\u0442\u043d\u0438\u0439 \u043f\u0435\u0440\u0441\u043e\u043d\u0430\u043b, \u0437\u0430\u0432\u0436\u0434\u0438 \u043d\u0430 \u0437\u0432\u2019\u044f\u0437\u043a\u0443, \u0437\u0430\u0432\u0436\u0434\u0438 \u0434\u043e\u043f\u043e\u043c\u043e\u0436\u0443\u0442\u044c. \u041f\u0440\u0438 \u0433\u043e\u0442\u0435\u043b\u0456 \u2014 \u0447\u0443\u0434\u043e\u0432\u0435 \u043a\u0430\u0444\u0435, \u0434\u0435 \u043c\u0438 \u0441\u043d\u0456\u0434\u0430\u043b\u0438. \u041e\u0434\u043d\u043e\u0437\u043d\u0430\u0447\u043d\u043e \u0440\u0435\u043a\u043e\u043c\u0435\u043d\u0434\u0443\u044e!'), ('Sam', '\u0414\u0456\u0439\u0441\u043d\u043e \u0433\u0430\u0440\u043d\u0430 \u0441\u0443\u0447\u0430\u0441\u043d\u0430 \u0431\u0443\u0434\u0456\u0432\u043b\u044f \u0442\u0430 \u043d\u043e\u043c\u0435\u0440\u0438. \u041f\u043e\u0432\u043d\u0456\u0441\u0442\u044e \u043e\u0431\u043b\u0430\u0434\u043d\u0430\u043d\u0438\u0439 \u0443\u0441\u0456\u043c \u043d\u0435\u043e\u0431\u0445\u0456\u0434\u043d\u0438\u043c \u0434\u043b\u044f \u043d\u0430\u0441\u043e\u043b\u043e\u0434\u0438 \u043f\u0435\u0440\u0435\u0431\u0443\u0432\u0430\u043d\u043d\u044f\u043c.'), ('Irina', '\u042f\u043a\u0449\u043e \u0432\u0438 \u0445\u043e\u0447\u0435\u0442\u0435 \u043e\u0442\u0440\u0438\u043c\u0430\u0442\u0438 \u043d\u0435\u0439\u043c\u043e\u0432\u0456\u0440\u043d\u0438\u0439 \u0434\u043e\u0441\u0432\u0456\u0434 \u0443 \u041d\u0456\u0446\u0446\u0456, \u0430\u043f\u0430\u0440\u0442-\u0433\u043e\u0442\u0435\u043b\u044c \u0434\u0443\u0436\u0435 \u0440\u0435\u043a\u043e\u043c\u0435\u043d\u0434\u0443\u0454\u0442\u044c\u0441\u044f. \u0414\u0443\u0436\u0435 \u043f\u0440\u0438\u0432\u0456\u0442\u043d\u0438\u0439 \u043f\u0435\u0440\u0441\u043e\u043d\u0430\u043b, \u0432\u0441\u0435 \u043d\u043e\u0432\u0435, \u043b\u0456\u0436\u043a\u043e \u0434\u0443\u0436\u0435 \u0437\u0440\u0443\u0447\u043d\u0435. \u041c\u0438 \u0437\u0443\u043f\u0438\u043d\u0438\u043b\u0438\u0441\u044f \u0432 \u043a\u0432\u0430\u0440\u0442\u0438\u0440\u0456 102, \u0447\u0443\u0434\u043e\u0432\u0430 \u0432\u0456\u0442\u0430\u043b\u044c\u043d\u044f \u0437\u0456 \u0441\u043f\u0440\u0430\u0432\u0436\u043d\u0456\u043c \u0444\u0440\u0430\u043d\u0446\u0443\u0437\u044c\u043a\u0438\u043c \u0432\u0438\u0434\u043e\u043c, \u0432\u0438\u0441\u043e\u043a\u0438\u043c\u0438 \u0441\u0442\u0435\u043b\u044f\u043c\u0438, \u043e\u0440\u0438\u0433\u0456\u043d\u0430\u043b\u044c\u043d\u0438\u043c \u043f\u0430\u0440\u043a\u0435\u0442\u043e\u043c\u2026 \u043d\u0430\u043c \u0434\u0443\u0436\u0435 \u0441\u043f\u043e\u0434\u043e\u0431\u0430\u043b\u043e\u0441\u044f \u043c\u0456\u0441\u0446\u0435 \u0442\u0430 \u043e\u0431\u0441\u043b\u0443\u0433\u043e\u0432\u0443\u0432\u0430\u043d\u043d\u044f, \u043c\u0438 \u043e\u0431\u043e\u0432\u2019\u044f\u0437\u043a\u043e\u0432\u043e \u043f\u043e\u0432\u0435\u0440\u043d\u0435\u043c\u043e\u0441\u044f.'), ('\u0419\u043e\u0440\u0434\u0430\u043d', '\u041d\u0430\u043c \u0434\u0443\u0436\u0435 \u0441\u043f\u043e\u0434\u043e\u0431\u0430\u043b\u043e\u0441\u044f \u043d\u0430\u0448\u0435 \u043f\u0435\u0440\u0435\u0431\u0443\u0432\u0430\u043d\u043d\u044f! \u2764\ufe0f \u0413\u0430\u0440\u043d\u0430, \u0437\u0430\u0442\u0438\u0448\u043d\u0430 \u0442\u0430 \u0431\u0435\u0437\u0434\u043e\u0433\u0430\u043d\u043d\u043e \u0447\u0438\u0441\u0442\u0430 \u043a\u0432\u0430\u0440\u0442\u0438\u0440\u0430 \u0432 \u0456\u0434\u0435\u0430\u043b\u044c\u043d\u043e\u043c\u0443 \u043c\u0456\u0441\u0446\u0456. \u0411\u043b\u0438\u0437\u044c\u043a\u043e \u0434\u043e \u0432\u0441\u044c\u043e\u0433\u043e, \u0430\u043b\u0435 \u0432\u043e\u0434\u043d\u043e\u0447\u0430\u0441 \u0442\u0438\u0445\u043e \u0442\u0430 \u0441\u043f\u043e\u043a\u0456\u0439\u043d\u043e. \u0413\u043e\u0441\u043f\u043e\u0434\u0430\u0440 \u0431\u0443\u0432 \u0447\u0443\u0434\u043e\u0432\u0438\u0439, \u0434\u043e\u0431\u0440\u043e\u0437\u0438\u0447\u043b\u0438\u0432\u0438\u0439 \u0456 \u0434\u0443\u0436\u0435 \u043a\u043e\u0440\u0438\u0441\u043d\u0438\u0439. \u041c\u0438 \u0431 \u0442\u043e\u0447\u043d\u043e \u0437\u0443\u043f\u0438\u043d\u0438\u043b\u0438\u0441\u044f \u0442\u0443\u0442 \u0437\u043d\u043e\u0432\u0443!'), ('Annalisa', '\u0417\u0443\u043f\u0438\u043d\u044f\u044e\u0441\u044f \u0442\u0443\u0442 \u0432\u0436\u0435 \u0432\u0442\u0440\u0435\u0442\u0454, \u0456 \u0437\u0430\u0432\u0436\u0434\u0438 \u0447\u0443\u0434\u043e\u0432\u043e. \u0427\u0443\u0434\u043e\u0432\u0435 \u0440\u043e\u0437\u0442\u0430\u0448\u0443\u0432\u0430\u043d\u043d\u044f. \u0421\u0443\u0447\u0430\u0441\u043d\u0430 \u043a\u0432\u0430\u0440\u0442\u0438\u0440\u0430 \u0442\u0430 \u043f\u0435\u0440\u0441\u043e\u043d\u0430\u043b\u2026 \u043d\u0456\u043a\u043e\u043b\u0438 \u043d\u0435 \u043f\u043e\u0447\u0443\u0432\u0430\u043b\u0430\u0441\u044f \u0442\u0430\u043a, \u044f\u043a \u0443\u0434\u043e\u043c\u0430!'), ('Jane', '\u0414\u0443\u0436\u0435 \u0433\u0430\u0440\u043d\u0435 \u0440\u043e\u0437\u0442\u0430\u0448\u0443\u0432\u0430\u043d\u043d\u044f \u0442\u0430 \u0432\u0438\u0434 \u043d\u0430 \u0432\u0443\u043b\u0438\u0446\u044e. \u0427\u0438\u0441\u0442\u043e, \u0434\u0443\u0436\u0435 \u0434\u043e\u0431\u0440\u0435 \u043e\u0431\u043b\u0430\u0434\u043d\u0430\u043d\u043e, \u043f\u0440\u043e\u0441\u0442\u043e\u0440\u043e, \u043a\u043e\u043c\u0444\u043e\u0440\u0442\u043d\u043e. \u0414\u0443\u0436\u0435 \u043a\u043e\u0440\u0438\u0441\u043d\u0438\u0439 \u0442\u0430 \u0447\u0443\u0439\u043d\u0438\u0439 \u043f\u0435\u0440\u0441\u043e\u043d\u0430\u043b. \u0422\u0438\u0445\u043e, \u043a\u043e\u043b\u0438 \u0432\u0456\u043a\u043d\u0430 \u0437\u0430\u0447\u0438\u043d\u0435\u043d\u0456. \u0415\u0444\u0435\u043a\u0442\u0438\u0432\u043d\u0435 \u043a\u043e\u043d\u0434\u0438\u0446\u0456\u043e\u043d\u0443\u0432\u0430\u043d\u043d\u044f \u043f\u043e\u0432\u0456\u0442\u0440\u044f.'), ('Gulnaz', '\u0420\u0456\u0434\u043a\u043e \u0442\u0440\u0430\u043f\u043b\u044f\u044e\u0442\u044c\u0441\u044f \u043c\u0456\u0441\u0446\u044f, \u0437 \u044f\u043a\u0438\u0445 \u0441\u043f\u0440\u0430\u0432\u0434\u0456 \u043d\u0435 \u0445\u043e\u0447\u0435\u0442\u044c\u0441\u044f \u0457\u0445\u0430\u0442\u0438. \u0426\u0456 \u0430\u043f\u0430\u0440\u0442\u0430\u043c\u0435\u043d\u0442\u0438 \u0441\u0442\u0430\u043b\u0438 \u0441\u0430\u043c\u0435 \u0442\u0430\u043a\u0438\u043c\u0438. \u041e\u043a\u0440\u0435\u043c\u0435 \u0441\u043f\u0430\u0441\u0438\u0431\u0456 \u0437\u0430 \u043d\u0435\u0439\u043c\u043e\u0432\u0456\u0440\u043d\u0443 \u0433\u043e\u0441\u0442\u0438\u043d\u043d\u0456\u0441\u0442\u044c: \u043d\u0430\u0441 \u0437\u0443\u0441\u0442\u0440\u0456\u043b\u0438 \u0437 \u0442\u0430\u043a\u043e\u044e \u0442\u0443\u0440\u0431\u043e\u0442\u043e\u044e, \u0449\u043e \u0437 \u043f\u0435\u0440\u0448\u0438\u0445 \u0445\u0432\u0438\u043b\u0438\u043d \u0437\u0434\u0430\u043b\u043e\u0441\u044f, \u043d\u0456\u0431\u0438 \u043c\u0438 \u043f\u0440\u0438\u0457\u0445\u0430\u043b\u0438 \u0434\u043e \u0434\u043e\u0431\u0440\u0438\u0445 \u0434\u0440\u0443\u0437\u0456\u0432. \u0420\u043e\u0437\u0442\u0430\u0448\u0443\u0432\u0430\u043d\u043d\u044f \u0442\u0435\u0436 \u043f\u0440\u0435\u043a\u0440\u0430\u0441\u043d\u0435 \u2014 \u0443\u0441\u0435 \u043d\u0435\u043e\u0431\u0445\u0456\u0434\u043d\u0435 \u043f\u043e\u0440\u0443\u0447. \u0414\u044f\u043a\u0443\u0454\u043c\u043e \u0437\u0430 \u0447\u0443\u0434\u043e\u0432\u0456 \u0441\u043f\u043e\u0433\u0430\u0434\u0438. \u042f\u043a\u0449\u043e \u0437\u043d\u043e\u0432\u0443 \u043f\u0440\u0438\u0457\u0434\u0435\u043c\u043e \u0434\u043e \u041d\u0456\u0446\u0446\u0438, \u0431\u0435\u0437 \u0441\u0443\u043c\u043d\u0456\u0432\u0456\u0432 \u0437\u0443\u043f\u0438\u043d\u0438\u043c\u043e\u0441\u044f \u0441\u0430\u043c\u0435 \u0442\u0443\u0442.'), ('\u0416\u0430\u043d\u043d\u0430', '\u0427\u0438\u0441\u0442\u0430, \u0437\u0430\u0442\u0438\u0448\u043d\u0430 \u043a\u0432\u0430\u0440\u0442\u0438\u0440\u0430 \u0432 \u0445\u043e\u0440\u043e\u0448\u0456\u0439 \u043b\u043e\u043a\u0430\u0446\u0456\u0457 \U0001f44d \u0423\u0441\u0435 \u0434\u0443\u0436\u0435 \u0441\u043f\u043e\u0434\u043e\u0431\u0430\u043b\u043e\u0441\u044f.'), ('Bella', '\u0427\u0443\u0434\u043e\u0432\u0456 \u0430\u043f\u0430\u0440\u0442\u0430\u043c\u0435\u043d\u0442\u0438, \u043a\u0440\u0430\u0449\u0435 \u0432\u0430\u0436\u043a\u043e \u0443\u044f\u0432\u0438\u0442\u0438, \u043e\u0441\u043e\u0431\u043b\u0438\u0432\u043e \u0432 \u041d\u0456\u0446\u0446\u0456. \u0423\u0441\u0435 \u043d\u043e\u0432\u0456\u0442\u043d\u0454, \u043a\u0440\u0430\u0441\u0438\u0432\u0435, \u043a\u043e\u043c\u0444\u043e\u0440\u0442\u043d\u0435, \u044f\u043a\u0456\u0441\u0442\u044c \u043f\u043e\u0441\u0442\u0435\u043b\u0456 \u0439 \u0431\u0456\u043b\u0438\u0437\u043d\u0438 \u2014 \u0441\u0443\u043f\u0435\u0440. \u041e\u043a\u0440\u0435\u043c\u0435 \u0441\u043f\u0430\u0441\u0438\u0431\u0456 \u0432\u043b\u0430\u0441\u043d\u0438\u043a\u0430\u043c \u0437\u0430 \u043f\u043e\u0432\u043d\u0456\u0441\u0442\u044e \u043e\u0431\u043b\u0430\u0434\u043d\u0430\u043d\u0443 \u0441\u0443\u0447\u0430\u0441\u043d\u0443 \u043a\u0443\u0445\u043d\u044e. \u041f\u0440\u0438\u0454\u043c\u043d\u0430 \u043d\u0435\u0441\u043f\u043e\u0434\u0456\u0432\u0430\u043d\u043a\u0430 \u2014 \u0449\u043e\u0434\u0435\u043d\u043d\u0435 \u043f\u0440\u0438\u0431\u0438\u0440\u0430\u043d\u043d\u044f \u0442\u0430 \u0434\u043e\u0431\u0440\u0430 \u0432\u043e\u0434\u0430, \u044f\u043a\u0443 \u0434\u0431\u0430\u0439\u043b\u0438\u0432\u043e \u0437\u0430\u043b\u0438\u0448\u0430\u043b\u0438 \u0432 \u0445\u043e\u043b\u043e\u0434\u0438\u043b\u044c\u043d\u0438\u043a\u0443. \u041d\u0430 \u043f\u0435\u0440\u0448\u043e\u043c\u0443 \u043f\u043e\u0432\u0435\u0440\u0441\u0456 \u0442\u0456 \u0441\u0430\u043c\u0456 \u0432\u043b\u0430\u0441\u043d\u0438\u043a\u0438 \u0433\u043e\u0442\u0443\u044e\u0442\u044c \u0434\u043e \u0432\u0456\u0434\u043a\u0440\u0438\u0442\u0442\u044f \u043a\u0430\u0444\u0435 \u2014 \u0432\u043f\u0435\u0432\u043d\u0435\u043d\u0430, \u0446\u0435 \u0431\u0443\u0434\u0435 \u043e\u0434\u043d\u0435 \u0437 \u043d\u0430\u0439\u043a\u0440\u0430\u0449\u0438\u0445 \u043c\u0456\u0441\u0446\u044c \u0443 \u043c\u0456\u0441\u0442\u0456.')], h_int='Апартаменти', apt_d='Вісім апартаментів на двох поверхах, по чотири на кожному. Кожні оформлені у власній колірній палітрі й мають власну філософію, повністю обладнану кухню, а деякі — балкон із видом на місто.', view='Дивитись номер', close='Закрити', apt={'101':'Апартаменти з балконом, вид на місто','102':'Апартаменти, вид на місто','103':'Студія Majestic','104':'Студія Superior','201':'Апартаменти Deluxe з балконом','202':'Апартаменти Design з балконом','203':'Студія Deluxe','204':'Студія Design'}, h_br='Брендинг', h_ext='Фасад', fac='<p>Фасад історичної будівлі став ключовим символом айдентики Alberti. Він відображає архітектурну спадщину місця й слугує візуальним елементом, що об’єднує три простори — готель, ресторан і кафе. Графічна інтерпретація фасаду лягла в основу візуальної системи.</p><p>Він працює і як самостійний знак, і як стилеутворювальний елемент, дозволяючи кожному з трьох напрямів зберегти індивідуальність і водночас залишатися частиною цілісного бренду.</p>', h_cafe='Кафе й ресторан', tabs=('Екстер’єр','Кафе й ресторан','Апартаменти','Брендинг'), nav_l='Розділи сторінки',
        cap={'ek': 'Передпокій + кухня', 'k': 'Кухня', 'b1': 'Спальня 1', 'b2': 'Спальня 2', 'lr': 'Вітальня', 'lr2': 'Вітальня 2',
             'r1': 'Кімната 1', 'cu': 'Деталі', 'mask': 'Маска для сну', 'keys': 'Ключі від номера', 'logo': 'Логотип',
             'bc': 'Візитівки', 'wl': 'Вітальний лист', 'sk': 'Ескіз фасаду'},
        brtext='Кожні апартаменти мають власну колірну палітру й філософію. Кожен простір запрошує відчути іншу емоцію.',
        tst_k='Відгук клієнта',
        me='alberti2-ua.html', other='alberti2.html', home='ua.html',
    ),
}

# (file, x, y, w, h, caption key) — Figma pixels, y relative to the gallery top
INTERIOR_TOP = 4680
INTERIOR = [
    ('i01', 48, 4680, 600, 648, 'ek'), ('i02', 656, 4680, 1216, 1312, 'k'),
    ('i03', 48, 6128, 600, 808, 'b1'), ('i04', 656, 6128, 1216, 808, 'lr'),
    ('i05', 48, 7080, 1216, 1304, 'r1'), ('i06', 1272, 7736, 600, 648, 'cu'),
    ('i07', 48, 8528, 600, 800, 'b1'), ('i08', 656, 8528, 1216, 800, 'lr'),
    ('i09', 664, 9472, 592, 648, 'b2'), ('i10', 1272, 9472, 600, 640, 'lr2'),
    ('i11', 48, 10256, 1824, 1008, 'k'),
    ('i12', 48, 11408, 1216, 800, 'lr'), ('i13', 1272, 11408, 600, 800, 'b1'),
]
INTERIOR_END = 12208
SKETCH = [('sketch', 51, 12356, 1818, 1074, None)]
APTS = [('101','i02',['i02','i01','i06']),('102','i04',['i04','i03']),('103','i05',['i05','i06']),('104','i08',['i08','i07']),
        ('201','i11',['i11','i09']),('202','i12',['i12','i13']),('203','i03',['i03','i10']),('204','i10',['i10','i09'])]
EXTERIOR = [('x01', 660, 0, 600, 808, None), ('sketch', 51, 952, 1818, 1074, None)]
CAFE = [('c01', 48, 0, 600, 808, None), ('c03', 656, 0, 1216, 808, None),
        ('c05', 48, 952, 1216, 808, None), ('c02', 1272, 952, 600, 808, None),
        ('c04', 48, 1904, 1824, 1008, None),
        ('c06', 48, 3056, 600, 808, None), ('c07', 656, 3056, 1216, 808, None),
        ('c08', 48, 4008, 1824, 1008, None)]
BRAND_TOP = 14040
BRAND = [
    ('b01', 48, 14040, 600, 648, 'cu'), ('b02', 656, 14040, 1216, 1304, 'mask'),
    ('b03', 48, 15488, 600, 640, 'keys'), ('b04', 656, 15488, 600, 640, 'mask'),
    ('b05', 48, 16264, 1216, 1312, 'r1'), ('b06', 1272, 16928, 600, 640, 'logo'),
    ('b07', 48, 17712, 600, 648, 'bc'), ('b08', 664, 17712, 600, 648, 'wl'),
    ('b09', 664, 18504, 1200, 768, 'bc'),
    ('b10', 48, 19424, 1824, 1080, None),
]
BRAND_END = 20504


def gallery(items, top, end, t, extra=''):
    figs = []
    for f, x, y, w, h, cap in items:
        alt = t['cap'][cap] if cap else ('Aparthotel Alberti' if f != 'sketch' else t['cap']['sk'])
        cls = ' alb-fig--sketch' if f == 'sketch' else ''
        figs.append(f'<figure class="alb-fig{cls}" style="--x:{x};--y:{y - top};--w:{w};--h:{h}">'
                    f'<div class="alb-fig__img"><img src="assets/alberti/{f}.webp" alt="{alt}" loading="lazy"></div>'
                    + (f'<figcaption>{t["cap"][cap]}</figcaption>' if cap else '') + '</figure>')
    return f'<div class="alb-gal" style="--H:{end - top}">' + ''.join(figs) + extra + '</div>'


CSS = '''
<style>/* the header sits outside the page blocks so nothing scrolls over it; it keeps the hero's scale unit */
.header{--u:min(calc(100vw / 1920),calc(100vh / 1080));z-index:60!important}</style>
<style id="alb-css">
/* section heading: space below = half the space above */
.alb .alb-h2{padding-bottom:calc(var(--u) * 80)}@media(max-width:900px){.alb .alb-h2{padding-bottom:36px}}

.alb > .alb-info:last-child{margin-bottom:0}section.alb#top{padding-bottom:clamp(64px,calc(var(--u) * 120),120px)}@media(max-width:900px){section.alb#top{padding-bottom:64px}}

.alb-rel{display:flex;justify-content:center;margin:48px 0 0}.alb-rel .lnk{width:auto!important;min-width:min(100%,360px);gap:32px}

/* ===== Alberti project page — 1920 Figma frame, scaled by --u on desktop ===== */
.alb{--u:calc(100vw / 1920);background:#fff;color:var(--ink);position:relative;z-index:2}
.alb-hero{position:relative;height:calc(var(--u) * 1080);overflow:hidden}
.alb-hero__big{position:absolute;left:50%;top:calc(var(--u) * 330);translate:-50% 0;margin:0;font:400 calc(var(--u) * 520)/1 var(--serif);letter-spacing:-.02em;text-transform:uppercase;color:#333;white-space:nowrap}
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
.alb-lead{max-width:900px;margin:0 auto calc(var(--u) * 120);padding:0 16px;text-align:center}.alb-lead p{margin:0;font:400 clamp(16px,1.15vw,22px)/1.55 var(--sans);color:var(--ink);text-wrap:balance}.alb-lead p+p{margin-top:1.2em}@media(max-width:900px){.alb-lead{margin-bottom:40px;text-align:left}}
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
  .alb-hero__big{top:calc(var(--c) - var(--u) * 40);font-size:calc(var(--u) * 112)}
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
/* Alberti page motion */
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


PNAV = """<style>
.pnav{position:fixed;left:0;right:0;top:var(--pnt,72px);z-index:45;display:flex;flex-direction:column;align-items:center;gap:20px;padding:20px var(--pad) 18px;background:rgba(255,255,255,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);transform:translateY(-12px);opacity:0;pointer-events:none;transition:opacity .4s,transform .4s}
.pnav.on{opacity:1;transform:none;pointer-events:auto}
.pnav .pnav__tabs{display:flex;gap:8px!important}.pnav .pnav__t{margin:0}@media(min-width:901px){.pnav .pnav__tabs{display:grid;grid-template-columns:repeat(4,1fr)}.pnav .pnav__t{text-align:center}}
.pnav__t{all:unset;cursor:pointer;padding:18px 24px;font:500 16px/1.2 var(--sans,inherit);letter-spacing:.03em;text-transform:uppercase;color:#35597C;background:#E6EFF8;transition:background .3s,color .3s}
.pnav__t:hover{background:#D5E4F2}
.pnav__t.on{background:#8DB4DA;color:#fff}
.pnav__bar{display:block;width:var(--bw,800px);height:3px;background:#E6EFF8;position:relative;overflow:hidden}
.pnav__bar b{position:absolute;inset:0;background:#8DB4DA;transform-origin:left;transform:scaleX(var(--p,0));transition:transform .35s}
@media(max-width:900px){.pnav{padding:12px 0 12px;gap:12px}.pnav__tabs{max-width:100%;overflow-x:auto;scrollbar-width:none;gap:8px;padding:0 16px}.pnav__tabs::-webkit-scrollbar{display:none}.pnav__t{flex:none;white-space:nowrap;padding:12px 16px}.pnav__bar{width:calc(100% - 32px)}}
.alb-h2.apts-h{padding-bottom:32px}.apts-d,.bk__h,.apt__n{text-wrap:balance}.bk__c blockquote,.alb-v,.alb-head__desc{text-wrap:pretty}
.apts-d{max-width:900px;margin:0 auto calc(var(--u)*110);padding:0 16px;text-align:center;font:400 18px/1.5 var(--sans,inherit);color:var(--ink)}@media(max-width:900px){.apts-d{margin-bottom:40px}}
.bk{padding:calc(var(--u)*160) calc(var(--u)*48) 0}
.bk__h{margin:0 0 40px;text-align:center;font:400 var(--h2)/1.1 var(--serif);text-transform:uppercase;letter-spacing:-.01em;color:var(--ink)}
.bk__vp{overflow:hidden}.bk__track{display:flex;gap:16px;transition:transform .7s cubic-bezier(.2,.7,.2,1)}
.bk__track{align-items:flex-start}.bk__c{flex:0 0 calc((100% - 32px)/3);margin:0;background:#F1F5FA;padding:32px;display:flex;flex-direction:column;box-sizing:border-box;height:var(--ch,440px)}.bk--sm .bk__c{padding:20px 24px}.bk--sm .bk__q{font-size:64px;height:28px}.bk--sm .bk__c blockquote{margin-top:8px}.bk--sm .bk__c figcaption{padding-top:12px}.bk--sm .bk__more{margin-top:8px}
.bk__c.open{height:auto;min-height:var(--ch,440px)}
.bk__q{font:400 96px/.6 var(--serif);color:#8DB4DA;height:44px}
.bk__c blockquote{margin:16px 0 0;font:400 18px/1.55 var(--sans,inherit);color:var(--ink);display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:var(--lc,8);overflow:hidden}.bk__c.open blockquote{-webkit-line-clamp:unset;display:block}
.bk__more{all:unset;cursor:pointer;align-self:flex-start;margin-top:12px;font:500 16px/1.2 var(--sans,inherit);letter-spacing:.03em;text-transform:uppercase;color:var(--ink);border-bottom:1px solid var(--ink);padding-bottom:4px}.bk__more[hidden]{display:none}
.bk__c figcaption{margin-top:auto;padding-top:24px}
.bk__c figcaption{font:500 20px/1.2 var(--serif);color:var(--ink)}
.bk__foot{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:24px;margin-top:32px}.bk__mid{display:flex;gap:8px;align-items:stretch}.bk__mid .arrow{width:var(--bh,56px)!important;height:var(--bh,56px)}.bk__mid{align-items:center}.bk__score b{border-radius:0!important;width:var(--bh,56px)!important;height:var(--bh,56px)!important}.bk .bk__nav{margin:0!important}
.bk__l{display:flex;align-items:center;gap:32px;flex-wrap:wrap}
.bk__score{display:flex;align-items:center;gap:16px}.bk__score b{display:grid;place-items:center;width:64px;height:64px;background:#2F4F8F;color:#fff;font:600 24px/1 var(--sans,inherit);border-radius:10px}
.bk__score span{display:flex;flex-direction:column;font:400 16px/1.3 var(--sans,inherit);color:var(--ink);opacity:.9}.bk__score strong{font-size:20px;font-weight:500}

@media(max-width:900px){.bk__foot{grid-template-columns:1fr;justify-items:center}.bk__foot>span{display:none}.bk__l{justify-content:center}.bk{padding:72px 16px 0}.bk__h{margin-bottom:32px}.bk__c{flex-basis:100%;padding:24px}}
.apts{display:grid;grid-template-columns:1fr 1fr;gap:calc(var(--u)*64) 20px;padding:0 calc(var(--u)*48)}
.apt__img{aspect-ratio:1/1.08;overflow:hidden;cursor:pointer}.apt__img img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.apt:hover .apt__img img{transform:scale(1.04)}
.apt__row{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:8px}
.apt__n{margin:0;font:400 18px/1.3 var(--sans,inherit);color:var(--ink)}.apt__n b{font-weight:inherit;margin-right:12px}
.apt__btn{flex:none}.apt .apt__row{align-items:center}
.apt-lb{position:fixed;inset:0;z-index:300;background:rgba(20,16,14,.94);display:flex;align-items:center;justify-content:center}.apt-lb[hidden]{display:none}
.apt-lb img{max-width:86vw;max-height:82vh;object-fit:contain}
.apt-lb button{all:unset;cursor:pointer;color:#fff;font:300 48px/1 var(--serif,serif);padding:16px}
.apt-lb .apt-lb__x{position:absolute;top:16px;right:24px}.apt-lb .apt-lb__p{position:absolute;left:16px}.apt-lb .apt-lb__n{position:absolute;right:16px}
.apt-lb__c{position:absolute;bottom:24px;left:0;right:0;text-align:center;color:#fff;font:400 18px/1.3 var(--sans,inherit);margin:0}
@media(max-width:900px){.apts{grid-template-columns:1fr;gap:40px;padding:0 16px}.apt__row{flex-direction:column;align-items:stretch}.apt__btn{min-width:0}}
</style>
<script>
(()=>{const tr=document.querySelector('.bk__track');if(!tr)return;const cs=[...tr.children],P=document.querySelector('.bk__prev'),N=document.querySelector('.bk__next');let i=0;
 const per=()=>innerWidth>900?3:1,go=()=>{const m=cs.length-per();i=Math.max(0,Math.min(i,m));tr.style.transform=`translateX(${-(cs[i].offsetLeft-cs[0].offsetLeft)}px)`;P.disabled=i<=0;N.disabled=i>=m};
 const bk=document.querySelector('.bk');bk.style.setProperty('--bh',bk.querySelector('.bk__all').offsetHeight+'px');const H=bk.querySelector('.bk__h'),F=bk.querySelector('.bk__foot');
 const fit=()=>{const top=(document.querySelector('.header')?.offsetHeight||72)+(document.getElementById('pnav')?.offsetHeight||0)+24;
  const w=cs[0].offsetWidth,av=innerHeight-top-H.offsetHeight-40-F.offsetHeight-32-24,ch=Math.round(Math.max(200,Math.min(w,av)));tr.classList.toggle('bk--sm',ch<380);
  tr.style.setProperty('--ch',ch+'px');tr.style.setProperty('--lc',Math.max(2,Math.floor((ch-(ch<380?140:236))/28)));
  cs.forEach(c=>{const q=c.querySelector('blockquote'),b=c.querySelector('.bk__more');if(c.classList.contains('open'))return;b.hidden=true;b.hidden=!(q.scrollHeight>q.clientHeight+2)})};
 fit();addEventListener('resize',fit);
 cs.forEach(c=>{const q=c.querySelector('blockquote'),b=c.querySelector('.bk__more');b.onclick=()=>{const o=c.classList.toggle('open');b.textContent=o?b.dataset.less:b.dataset.more}});
 P.onclick=()=>{i-=per();go()};N.onclick=()=>{i+=per();go()};addEventListener('resize',go);go()})();
(()=>{const lb=document.getElementById('aptLb');if(!lb)return;document.body.appendChild(lb);const im=lb.querySelector('img'),cap=lb.querySelector('.apt-lb__c');let L=[],k=0,name='';
 const show=()=>{im.src='assets/alberti/'+L[k]+'.webp';cap.textContent=name+'  ·  '+(k+1)+' / '+L.length};
 document.querySelectorAll('.apt').forEach(a=>{const open=()=>{L=a.dataset.imgs.split(',');k=0;name=a.querySelector('.apt__n').textContent;show();lb.hidden=false;window.lenis&&lenis.stop()};
  a.querySelector('.apt__btn').onclick=e=>{e.preventDefault();open()};a.querySelector('.apt__img').onclick=open});
 const close=()=>{lb.hidden=true;window.lenis&&lenis.start()};
 lb.querySelector('.apt-lb__x').onclick=close;lb.onclick=e=>{if(e.target===lb)close()};
 lb.querySelector('.apt-lb__p').onclick=()=>{k=(k+L.length-1)%L.length;show()};lb.querySelector('.apt-lb__n').onclick=()=>{k=(k+1)%L.length;show()};
 addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')lb.querySelector('.apt-lb__n').click();if(e.key==='ArrowLeft')lb.querySelector('.apt-lb__p').click()})})();
</script>
<script>
(()=>{const nav=document.getElementById('pnav');if(!nav)return;
 const spot=document.getElementById('pnavSpot'),hdr=document.querySelector('.header'),bar=nav.querySelector('.pnav__bar b'),tw=nav.querySelector('.pnav__tabs');
 const tabs=[...nav.querySelectorAll('.pnav__t')],parts=[...document.querySelectorAll('.pnav-part')].sort((a,b)=>a.dataset.tab-b.dataset.tab);
 const items=parts.map(p=>{const f=[...p.querySelectorAll('.alb-fig,.apt')];return f.length?f:[p]});
 const pad=n=>String(n).padStart(2,'0');
 const go=i=>{const y=parts[i].getBoundingClientRect().top+scrollY-(hdr?hdr.offsetHeight:72)-40;window.lenis?lenis.scrollTo(y):scrollTo({top:y,behavior:'smooth'})};
 tabs.forEach((b,i)=>b.onclick=()=>go(i));
 const tick=()=>{const h=hdr?hdr.getBoundingClientRect().bottom:72;nav.style.setProperty('--pnt',Math.max(0,h)+'px');
  const vh=innerHeight,line=h+nav.offsetHeight;nav.classList.toggle('on',spot.getBoundingClientRect().top<line&&parts[3].getBoundingClientRect().bottom>line);
  let cur=0;parts.forEach((p,i)=>{if(p.getBoundingClientRect().top<vh*.5)cur=i});
  const f=items[cur],seen=f.filter(e=>e.getBoundingClientRect().top<vh*.85).length;bar.style.setProperty('--p',Math.max(seen,1)/f.length);
  if(innerWidth>900)nav.style.setProperty('--bw',tw.offsetWidth+'px');
  tabs.forEach((b,i)=>b.classList.toggle('on',i===cur))};
 addEventListener('scroll',tick,{passive:true});addEventListener('resize',tick);tick();
 (function raf(){tick();requestAnimationFrame(raf)})();})();
</script>
"""

def build(L, src, out):
    t = T[L]
    s = (ROOT / src).read_text(encoding='utf-8')
    hdr = re.search(r'<header class="header">.*?</header>', s, re.S).group(0)
    start = s.index('<section class="hero" id="top">')
    end = s.index('<section class="cta cta2" id="request">')
    mid = s[start:end]
    contact = re.search(r'<section class="cta" id="contact">.*?</section>', mid, re.S).group(0)
    contact = re.sub(r'(<img src=")[^"]*(" alt="" id="ctaImg">)', r'\1assets/alberti/wide.webp\2', contact)
    tst = re.search(r'<section class="tst" id="testimonials">.*?</section>', mid, re.S).group(0)
    m = re.search(r"\['(CEO,\\n[^']*Alberti[^']*)','([^']*)'\]", s)
    who, quote = m.group(1).replace('\\n', ' '), m.group(2)
    review = f'''<section class="alb alb-rev" id="review">
  <h2 class="alb-h2">{t["tst_k"]}</h2>
  <blockquote class="alb-rev__q">{quote}</blockquote>
  <p class="alb-rev__who">{who}</p>
</section>'''
    stub = mid.replace(contact, '').replace('id="top"', 'id="top-main"')
    stub = re.sub(r'(<img\b[^>]*?)\ssrc="[^"]*"', r'\1', stub)
    stub = re.sub(r'<header class="header">.*?</header>', '', stub, flags=re.S)

    top = f'''{hdr}
<section class="alb" id="top">
  <div class="alb-hero"><p class="alb-hero__big" aria-hidden="true">{t["big"]}</p><img class="alb-hero__img" src="assets/alberti/hero.webp" alt="{t["t1"]}"></div>
  <div class="alb-head">
    <h1>{t["t1"]}<br>{t["t2"]}</h1>
    <span class="alb-head__script" role="img" aria-label="Interior Design"></span>
    <p class="alb-head__desc">{t["desc"]}</p>
    <p class="alb-head__place">{t["place"]}</p>
    <p class="alb-rel"><a class="lnk" href="{"avectoi.html" if L=="en" else "avectoi-ua.html"}">{"Café “Avec Toi” on the ground floor" if L=="en" else "Кафе «Avec Toi» на першому поверсі"} <i></i></a></p>
  </div>
  <div class="alb-widewrap"><img class="alb-wide" src="assets/alberti/wide.webp" alt="{t["t1"]}"></div>
  <div class="alb-info">
    <div><p class="alb-k">{t["role_k"]}</p><p class="alb-v">{t["role"]}</p></div>
    <div><p class="alb-k">{t["task_k"]}</p><p class="alb-v">{t["task"]}</p></div>
    <div><div class="alb-stats"><div><b><span data-n="8">8</span></b><span>{t["rooms"]}</span></div><div><b><span data-n="1">1</span></b><span>{t["cafe"]}</span></div><div><b><span data-n="1">1</span></b><span>{t["entr"]}</span></div><div><b><span data-n="2024" data-from="2000">2024</span></b><span>{t["year"]}</span></div></div></div>
    <div><p class="alb-k">{t["res_k"]}</p><p class="alb-v">{t["res"]}</p></div>
  </div>
  <div class="pnav-spot" id="pnavSpot"></div>
  <div class="pnav-part" id="p-ext" data-tab="0"><h2 class="alb-h2">{t["h_ext"]}</h2><div class="alb-lead">{t["fac"]}</div>
  {gallery(EXTERIOR, 0, 2026, t)}</div>
  <div class="pnav-part" id="p-cafe" data-tab="1"><h2 class="alb-h2">{t["h_cafe"]}</h2>
  {gallery(CAFE, 0, 5016, t)}</div>
  <div class="pnav-part" id="p-int" data-tab="2"><h2 class="alb-h2 apts-h">{t["h_int"]}</h2><p class="apts-d">{t["apt_d"]}</p>
  <div class="apts">{''.join(f'<article class="apt" data-imgs="{",".join(im)}"><div class="apt__img"><img src="assets/alberti/{c}.webp" alt="{t["apt"][n]}" loading="lazy"></div><div class="apt__row"><p class="apt__n"><b>№{n}</b> {t["apt"][n]}</p><a href="#" role="button" class="btn btn--dark apt__btn">{t["view"]} <span class="plus"></span></a></div></article>' for n,c,im in APTS)}</div>
  <div class="bk"><h3 class="bk__h">{t["bk_h"]}</h3>
   <div class="bk__vp"><div class="bk__track">{''.join(f'<figure class="bk__c"><span class="bk__q" aria-hidden="true">“</span><blockquote>{q}</blockquote><button type="button" class="bk__more" hidden data-more="{t["bk_more"]}" data-less="{t["bk_less"]}">{t["bk_more"]}</button><figcaption>{n}</figcaption></figure>' for n,q in t["bk"])}</div></div>
   <div class="bk__foot"><div class="bk__score"><b>9,7</b><span><strong>{t["bk_s"]}</strong>{t["bk_n"]}</span></div><div class="bk__mid"><button type="button" class="arrow arrow--prev bk__prev" aria-label="Previous"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button><a class="btn btn--dark bk__all" href="{t["bk_url"]}" target="_blank" rel="noopener">{t["bk_all"]} <span class="plus"></span></a><button type="button" class="arrow arrow--next bk__next" aria-label="Next"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></div><span></span></div></div></div>
  <div class="apt-lb" id="aptLb" hidden><button class="apt-lb__x" aria-label="{t["close"]}">×</button><button class="apt-lb__a apt-lb__p" aria-label="prev">‹</button><img alt=""><button class="apt-lb__a apt-lb__n" aria-label="next">›</button><p class="apt-lb__c"></p></div>
  <div class="alb-sp"></div>
</section>
{contact}
<section class="alb alb--br pnav-part" id="p-br" data-tab="3">
  <h2 class="alb-h2">{t["h_br"]}</h2>
  {gallery(BRAND, BRAND_TOP, BRAND_END, t, f'<p class="alb-brtext">{t["brtext"]}</p>')}
  <div class="alb-sp"></div>
</section>
{review}
<nav class="pnav" id="pnav" aria-label="{t["nav_l"]}"><div class="pnav__tabs">{''.join(f'<button type="button" class="pnav__t" data-i="{i}"><span>{n}</span></button>' for i,n in enumerate(t["tabs"]))}</div><i class="pnav__bar"><b></b></i></nav>
<div class="pf-stub" hidden aria-hidden="true">{stub}</div>
'''
    s = s[:start] + top + s[end:]
    # both request blocks use the same project photo
    s = re.sub(r'(<img src=")[^"]*(" alt="" id="cta2Img">)', r'\1assets/alberti/wide.webp\2', s, count=1)
    s = re.sub(r'<script type="module">\s*/\* Project locations:.*?</script>', '', s, count=1, flags=re.S)
    s = re.sub(r'<a href="(ua\.html|index\.html)"( class="lang__on")? lang="uk"', lambda m: f'<a href="alberti2-ua.html"{m.group(2) or ""} lang="uk"', s)
    s = re.sub(r'<a href="(ua\.html|index\.html)"( class="lang__on")? lang="en"', lambda m: f'<a href="alberti2.html"{m.group(2) or ""} lang="en"', s)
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
    s = s.replace('</body>', JS + PNAV + '</body>', 1)
    s = more_projects.sbid_badge(s, '2025')
    s = more_projects.insert(s, L, 'alberti')
    (ROOT / out).write_text(s, encoding='utf-8')
    print(out, 'written')


build('en', 'index.html', 'alberti2.html')
build('ua', 'ua.html', 'alberti2-ua.html')
