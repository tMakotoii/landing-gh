## landing/art.py

```py from PIL import Image,ImageDraw,ImageFont
import random as r
from pathlib import Path
out=Path('docs')
out.mkdir(exist_ok=True)
ink='#16161b'
paper='#fff9e9'
font=lambda n:ImageFont.truetype('arialbd.ttf',n)
for i,color in enumerate(['#ff5339']):
 r.seed(i)
 im=Image.new('RGB',(1200,900),paper if not i else color)
 d=ImageDraw.Draw(im)
 for y in range(0,900,7):
  for x in range(y%2*3,1200,7):
   if y<320 and r.random()>y/320:d.point((x,y),ink)
 d.ellipse((380,80,1030,730),color if not i else paper)
 for k in range(28):
  x=r.randrange(1200);y=r.randrange(120,490)
  d.polygon([(x-180,y),(x,y-r.randrange(2,13)),(x+160,y)],paper if not i else color)
 for j,c in enumerate(['#aca59f','#676366',ink]):
  x=-10
  while x<1200:
   w=r.randrange(38,137);y=r.randrange(445,640)+j*115
   d.rectangle((x,y,x+w,900),c)
   d.rectangle((x+9,y-17,x+32,y),c)
   d.line((x+20,y-58,x+20,y),c,3)
   for a in range(x+8,x+w-8,17):
    for b in range(y+13,890,29):
     if r.random()<.38:d.rectangle((a,b,a+8,b+11),paper if j<2 else color)
   x+=w+3
 for x,y,s in [(234,100,1),(1010,365,.61),(811,486,.35)]:
  def line(points,w=4):
   d.line([(x+a*s,y+b*s) for a,b in points],ink,max(1,int(w*s)))
  line([(0,0),(-23,880)],24)
  for h in [35,107,185]:
   line([(-102,h),(98,h)],10)
   line([(-80,h),(0,h+49),(80,h)])
   for a in [-85,-52,54,82]:
    line([(a,h),(a,h-27)],9)
    for b in [9,15,21]:line([(a-8,h-b),(a+8,h-b)])
    if x==234:
     t=h-24
     line([(-320,t-149),(a,t)]+[(a+n,t+n*(1.05+a*.001)-.00091*n*n) for n in range(0,1200,8)],3)
 for k in range(12):
  x=r.randint(490,910);y=r.randint(160,336);w=r.randint(9,33)
  d.polygon([(x-w,y-8),(x-5,y-4),(x,y),(x+6,y-8),(x+w,y-16),(x+9,y-4),(x,y+6)],ink)
 im.save(out/'sky.webp',quality=90)
 im=im.resize((840,630))
 og=Image.new('RGB',(1200,630),paper);og.paste(im,(360,0))
 ImageDraw.Draw(og).multiline_text((38,137),'TOP\nmanga',font=font(148),fill=ink,spacing=-26)
 og.save(out/'share.png')
 ```

## landing/build.py

```py from pathlib import Path
import json,runpy
runpy.run_path('art.py')
out=Path('docs')
base='https://top-manga.ru'
form='[ПОДСТАВИТЬ: ID Formspree]'
contact='[ПОДСТАВИТЬ: рабочий email]'
operator='[ПОДСТАВИТЬ: оператор и адрес]'
terms='[ПОДСТАВИТЬ: обработчики, страны, сроки хранения и удаления, порядок передачи данных]'
google='[ПОДСТАВИТЬ: Google verification]'
ya='[ПОДСТАВИТЬ: Яндекс verification]'
def write(path,value):
 p=out/path
 p.parent.mkdir(exist_ok=True,parents=True)
 p.write_text(value,encoding='utf8')
def read(path):return Path(path).read_text(encoding='utf-8-sig').strip()
write('CNAME','top-manga.ru')
write('.nojekyll','')
write('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
write('icon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="#ff583b"/><path d="M9 10H32L30 16H23L20 31H13L16 16H8Z"/></svg>')
for f in ['style.css','theme.js']:write(f,read(f))
books=[
('Наруто','Приключения','naruto','Наруто хочет стать главой деревни. Пока ему предстоит научиться работать в команде.'),
('Ван-Пис','Приключения','one-piece','Луффи собирает команду и отправляется за сокровищем, которое может сделать его королём пиратов.'),
('Блич','Фэнтези','bleach','Ичиго с детства видит духов. Встреча с Рукией даёт ему силу защищать людей от пустых.'),
('Тетрадь смерти','Триллер','death-note','Лайт находит тетрадь, способную отнять жизнь. Загадочный детектив L идёт по его следу.'),
('Семья шпиона','Комедия','spy-x-family','Шпиону для задания нужна семья. Его новая дочь читает мысли, а у жены есть свой секрет.'),
('Волейбол!!','Спорт','haikyu','Хината мечтает блистать у сетки. В школьной команде ему придётся сыграться с давним соперником.')]
books.extend([
 ('Поднятие уровня в одиночку','Фэнтези','solo-leveling','После вылазки в подземелье слабый охотник получает возможность выполнять задания и повышать свой уровень.'),
 ('Магистр дьявольского культа','Мистика','mo-dao-zu-shi','Вэй Усянь возвращается к жизни в чужом теле. Встреча со старым знакомым вновь втягивает его в расследование.'),
 ('Башня Бога','Приключения','tower-of-god','Бам идёт за подругой в таинственную башню. Чтобы подняться выше, ему предстоит пройти испытания и найти союзников.')])
formats={'solo-leveling':'Манхва · Вебтун','mo-dao-zu-shi':'Маньхуа','tower-of-god':'Манхва · Вебтун'}
def card(book):
 from shutil import copyfile
 n,g,slug,d=book
 cover=''
 for ext in ('webp','jpg','jpeg','png','avif'):
  src=Path('covers')/f'{slug}.{ext}'
  if src.exists():
   copyfile(src,out/src.name)
   cover=f'<img loading="lazy" width="400" height="600" src="/{src.name}" alt="Обложка «{n}»">'
   break
 return f'<article>{cover}<small>{formats.get(slug,"Манга")} · {g}</small><h2>{n}</h2><p>{d}</p></article>'
cards=list(map(card,books))
blog=''
pages={}
for slug,desc in [('read','Разбираем на примерах порядок кадров, реплик и разворотов в японской манге.'),('choose','Как подобрать историю по любимой сцене, сравнить первые главы и проверить издание перед покупкой.')]:
 title,*body=read(slug+'.txt').splitlines()
 count=len(' '.join(t for t in body if not t.startswith('#')).split())
 print(slug,count)
 assert 400<=count<=600
 url='/blog/'+slug+'/'
 blog+=f'<section><h2><a href="{url}">{title} ↗</a></h2><p>{desc}</p></section>'
 pages[url]=(title,desc,''.join(f'<h2>{t[1:]}</h2>' if t.startswith('#') else f'<p>{t}</p>' for t in body if t)+'<a href="/catalog/">Выбрать серию →</a>')
ready=all('[' not in x for x in (form,contact,operator,terms))
signup=f'''<form method="post" action="https://formspree.io/f/{form}">
<label>Email <input type=email autocomplete=email name=email required></label>
<label><input type=checkbox name=consent required value="launch"> Согласен на обработку email для уведомления о запуске по <a href="/privacy/">условиям подписки</a>.</label>
<button class="btn">Подписаться →</button></form>''' if ready else '<p>Подписка пока закрыта. Новости появятся <a href="/blog/">в блоге</a>.</p>'
info=lambda s:'уточняется до открытия подписки' if '[' in s else s
pages.update({
'/':('Манга, манхва, маньхуа и вебтуны','Подберите историю на вечер. В каталоге TOP-manga собраны японская манга, корейская манхва, китайская маньхуа и вебтуны с описаниями на русском языке.',f'''<div class="hero"><div><small>Манга · Манхва · Маньхуа · Вебтуны</small><h1>Что<br>почитать<span>.</span></h1><p>Выберите историю на вечер по жанру и первым событиям сюжета. Развязку оставим за кадром.</p><a class="btn" href="/catalog/">Открыть каталог ↗</a></div><img width="1200" height="900" fetchpriority="high" src="/sky.webp" alt="Птицы над крышами города на фоне красного солнца"></div>
<section><h2>На полке</h2><div class="grid">{''.join([cards[6],cards[4],cards[0]])}</div><a href="/catalog/">Все девять серий →</a></section><section><h2>Письмо о запуске</h2>Сообщим, когда откроется полный каталог.{signup}</section>{blog}'''),
'/catalog/':('Каталог манги, манхвы, маньхуа и вебтунов','Девять историй от «Наруто» до «Башни Бога». Выбирайте мангу, манхву, маньхуа и вебтуны по жанрам и кратким описаниям без спойлеров.','<p>Любите фэнтези? Начните с «Поднятия уровня в одиночку». За спортивным азартом загляните в «Волейбол!!», а за мистикой в «Магистра дьявольского культа».</p><div class="grid">'+''.join(cards)+'</div><a href="/about/#formats">Чем манхва отличается от вебтуна?</a>'),
'/blog/':('Блог о манге','Два практических руководства для начинающих читателей. Учимся читать кадры справа налево и выбирать первую серию.',blog),
'/about/':('О проекте','Чем отличаются манга, манхва и маньхуа, почему у вебтунов бывает сразу две метки и как выбрать историю в TOP-manga.','<p>В <a href="/catalog/">каталоге TOP-manga</a> можно подобрать серию по жанру и завязке. Мы не размещаем страницы произведений.</p><h2 id="formats">Манга, манхва и маньхуа</h2><p>В нашем каталоге манга обозначает японские комиксы, манхва — корейские, а маньхуа — китайские. Эти метки помогают узнать, откуда родом история. Жанр указан отдельно.</p><h2>Что такое вебтун?</h2><p>Вебтун (веб-тун) — комикс, созданный для чтения в интернете. Часто кадры идут вертикально, и читатель прокручивает их на телефоне. Художник может оставить между кадрами длинный просвет, чтобы передать паузу или высоту падения.</p><p>У «Башни Бога» две метки. Это корейская манхва, которая выходила в формате вебтуна.</p><a href="/rights-holders/">Издателям и авторам →</a>'),
'/privacy/':('Конфиденциальность и подписка','Какие сведения нужны для письма о запуске каталога, как отозвать согласие и где хранится выбор темы.',f'<p>Оператор — {info(operator)}.</p><p>При подписке мы получим через Formspree ваш email и отметку согласия для одного письма об открытии каталога. Отозвать согласие и запросить удаление данных можно по почте ({info(contact)}).</p><p>Передача и хранение данных — {info(terms)}.</p><p>Браузер сохраняет выбор темы на устройстве до очистки данных сайта. Сайт размещён на GitHub Pages.</p><p>Мы используем Яндекс Метрику для анализа посещаемости. Счётчик передаёт Яндексу адрес страницы и источник перехода. Карта кликов и Вебвизор помогают анализировать клики, прокрутку и другие действия посетителей.</p>'),
'/rights-holders/':('Правообладателям','Как сообщить об ошибке в карточке манги, предложить официальную ссылку или обсудить использование обложки.',f'<p>Для исправления <a href="/catalog/">карточки</a> укажите название серии, адрес страницы и нужную правку. Если вы представляете издателя, приложите ссылку на официальное издание.</p><p>Для размещения обложки просим указать условия использования и подпись автора. Контакт для обращений — {info(contact)}.</p>'),
'/404.html':('Страница не найдена','Адрес не найден. Вернитесь на главную страницу TOP-manga или откройте каталог серий.','<p>Проверьте адрес или <a href="/catalog/">загляните в каталог</a>.</p>')})
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{base}{u}</loc></url>' for u in pages if u!='/404.html')+'</urlset>')
for u,(h,d,b) in pages.items():
 t=h+' | TOP-manga'
 assert len(t)<=60 and len(d)<=160
 url=base+u
 crumbs=[('Главная','/')]
 if u.startswith('/blog/') and u!='/blog/':crumbs.append(('Блог','/blog/'))
 if u!='/':crumbs.append((h,u))
 data={'@context':'https://schema.org','@graph':[{'@type':k,'name':'TOP-manga','url':base+'/'} for k in ('Organization','WebSite')]+[{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':base+p} for i,(n,p) in enumerate(crumbs,1)]}]}
 meta=''.join(f'<meta property="og:{k}" content="{v}">' for k,v in dict(title=t,description=d,url=url,image=base+'/share.png',type='article' if len(crumbs)==3 else 'website',locale='ru_RU').items())
 meta+=''.join(f'<meta name="{k}" content="{v}">' for k,v in [('google-site-verification',google),('yandex-verification',ya)] if '[' not in v)
 content=b if u=='/' else f'<h1>{h}</h1>'+b
 html=f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{url}">
{meta}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script></head>
<body>
{read("metrika.html")}
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="{'wide' if u in ['/','/catalog/'] else 'text'}">{content}</main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html>'''
 import re
 assert not re.search(r'<a\s[^>]*href="(?!/[^/]|/")',html)
 assert html.count('<h1>')==1
 write(u.strip('/')+('' if u.endswith('html') else '/index.html' if u!='/' else 'index.html'),html)
 ```

## landing/choose.txt

```txt Как выбрать первую мангу на вечер
Бывает, что на выбор книги уходит весь вечер. Открываешь список популярных серий, читаешь десяток аннотаций, смотришь на полку из сорока томов и закрываешь вкладку. Предлагаю маленький эксперимент. Дайте себе пятнадцать минут и попробуйте выбрать одну историю, к которой захочется вернуться завтра.

#Вспомните одну любимую сцену
Возьмите фильм, который вы недавно советовали друзьям. Какой момент хотелось пересказать в первую очередь? Возможно, два соперника наконец сыграли в одной команде. Или детектив задал самый обычный вопрос, а вы вдруг поняли, что подозреваемый уже успел проговориться. Запишите эту сцену одной фразой. Теперь у вас есть довольно точный ориентир.

Если больше всего запомнилось напряжение перед решающей подачей, загляните в «Волейбол!!». Посмотрите, интересно ли вам следить за отношениями игроков между матчами. Если хочется строить догадки и проверять их по ходу чтения, попробуйте «Тетрадь смерти». Обратите внимание на то, как герои распоряжаются сведениями, которые есть только у одного из них.

#Сравните две первые главы
Откройте страницы двух серий у издателя. Если доступен ознакомительный фрагмент на знакомом вам языке, прочитайте по несколько страниц каждой. Отложите телефон на минуту. Чьё имя вы запомнили? Какой вопрос хотелось бы задать герою? Иногда ответ приходит сразу, хотя по описанию больше нравилась другая книга.

Попробуйте вспомнить и то, как вы читали. В одной истории вы задерживались на каждой вывеске и рассматривали кухню на заднем плане. В другой так торопились узнать исход разговора, что едва замечали обстановку. Оба впечатления ценны. Подумайте, какое из них лучше подходит для сегодняшнего вечера.

#Проверьте издание
Перед покупкой посмотрите на язык, номер тома и название серии целиком. У знакомой истории могут быть ответвления с теми же персонажами. Если на обложке стоит единица, а в описании упоминаются события финала, проверьте порядок книг на странице издателя. Заодно уточните, сколько обычных томов входит в выбранное сборное издание.

Для чтения в дороге полезно проверить, насколько хорошо видны мелкие надписи на экране. Попробуйте увеличить одну страницу и перейти к следующей. Если каждый раз приходится заново настраивать масштаб, посмотрите тот же фрагмент на планшете или полистайте бумажную книгу в магазине. Формат заметно влияет на удовольствие от рисунка.

#Оставьте подсказку на завтра
Дочитав главу, запишите пару слов о моменте, который хочется обсудить. Например, почему герой промолчал, когда друг предложил помощь? Такой вопрос быстро вернёт вас в историю даже через неделю. Рядом сохраните ссылку на издание и номер последней прочитанной главы.

А если вопросов совсем нет, вернитесь к фразе о любимой сцене. Возможно, в спортивном фильме вам особенно нравились неловкие семейные ужины после соревнований. Тогда попробуйте комедию «Семья шпиона» и понаблюдайте, как каждый за столом старается сохранить свой секрет.
Для следующего вечера оставьте в закладках только две серии. К каждой добавьте короткую заметку о том, что именно привлекло ваше внимание в первой главе.
 ```

## landing/docs/.nojekyll

```  ```

## landing/docs/404.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Страница не найдена | TOP-manga</title><meta name="description" content="Адрес не найден. Вернитесь на главную страницу TOP-manga или откройте каталог серий."><link rel="canonical" href="https://top-manga.ru/404.html">
<meta property="og:title" content="Страница не найдена | TOP-manga"><meta property="og:description" content="Адрес не найден. Вернитесь на главную страницу TOP-manga или откройте каталог серий."><meta property="og:url" content="https://top-manga.ru/404.html"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Страница не найдена", "item": "https://top-manga.ru/404.html"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>Страница не найдена</h1><p>Проверьте адрес или <a href="/catalog/">загляните в каталог</a>.</p></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/about/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>О проекте | TOP-manga</title><meta name="description" content="Чем отличаются манга, манхва и маньхуа, почему у вебтунов бывает сразу две метки и как выбрать историю в TOP-manga."><link rel="canonical" href="https://top-manga.ru/about/">
<meta property="og:title" content="О проекте | TOP-manga"><meta property="og:description" content="Чем отличаются манга, манхва и маньхуа, почему у вебтунов бывает сразу две метки и как выбрать историю в TOP-manga."><meta property="og:url" content="https://top-manga.ru/about/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "О проекте", "item": "https://top-manga.ru/about/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>О проекте</h1><p>В <a href="/catalog/">каталоге TOP-manga</a> можно подобрать серию по жанру и завязке. Мы не размещаем страницы произведений.</p><h2 id="formats">Манга, манхва и маньхуа</h2><p>В нашем каталоге манга обозначает японские комиксы, манхва — корейские, а маньхуа — китайские. Эти метки помогают узнать, откуда родом история. Жанр указан отдельно.</p><h2>Что такое вебтун?</h2><p>Вебтун (веб-тун) — комикс, созданный для чтения в интернете. Часто кадры идут вертикально, и читатель прокручивает их на телефоне. Художник может оставить между кадрами длинный просвет, чтобы передать паузу или высоту падения.</p><p>У «Башни Бога» две метки. Это корейская манхва, которая выходила в формате вебтуна.</p><a href="/rights-holders/">Издателям и авторам →</a></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/blog/choose/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Как выбрать первую мангу на вечер | TOP-manga</title><meta name="description" content="Как подобрать историю по любимой сцене, сравнить первые главы и проверить издание перед покупкой."><link rel="canonical" href="https://top-manga.ru/blog/choose/">
<meta property="og:title" content="Как выбрать первую мангу на вечер | TOP-manga"><meta property="og:description" content="Как подобрать историю по любимой сцене, сравнить первые главы и проверить издание перед покупкой."><meta property="og:url" content="https://top-manga.ru/blog/choose/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="article"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Блог", "item": "https://top-manga.ru/blog/"}, {"@type": "ListItem", "position": 3, "name": "Как выбрать первую мангу на вечер", "item": "https://top-manga.ru/blog/choose/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>Как выбрать первую мангу на вечер</h1><p>Бывает, что на выбор книги уходит весь вечер. Открываешь список популярных серий, читаешь десяток аннотаций, смотришь на полку из сорока томов и закрываешь вкладку. Предлагаю маленький эксперимент. Дайте себе пятнадцать минут и попробуйте выбрать одну историю, к которой захочется вернуться завтра.</p><h2>Вспомните одну любимую сцену</h2><p>Возьмите фильм, который вы недавно советовали друзьям. Какой момент хотелось пересказать в первую очередь? Возможно, два соперника наконец сыграли в одной команде. Или детектив задал самый обычный вопрос, а вы вдруг поняли, что подозреваемый уже успел проговориться. Запишите эту сцену одной фразой. Теперь у вас есть довольно точный ориентир.</p><p>Если больше всего запомнилось напряжение перед решающей подачей, загляните в «Волейбол!!». Посмотрите, интересно ли вам следить за отношениями игроков между матчами. Если хочется строить догадки и проверять их по ходу чтения, попробуйте «Тетрадь смерти». Обратите внимание на то, как герои распоряжаются сведениями, которые есть только у одного из них.</p><h2>Сравните две первые главы</h2><p>Откройте страницы двух серий у издателя. Если доступен ознакомительный фрагмент на знакомом вам языке, прочитайте по несколько страниц каждой. Отложите телефон на минуту. Чьё имя вы запомнили? Какой вопрос хотелось бы задать герою? Иногда ответ приходит сразу, хотя по описанию больше нравилась другая книга.</p><p>Попробуйте вспомнить и то, как вы читали. В одной истории вы задерживались на каждой вывеске и рассматривали кухню на заднем плане. В другой так торопились узнать исход разговора, что едва замечали обстановку. Оба впечатления ценны. Подумайте, какое из них лучше подходит для сегодняшнего вечера.</p><h2>Проверьте издание</h2><p>Перед покупкой посмотрите на язык, номер тома и название серии целиком. У знакомой истории могут быть ответвления с теми же персонажами. Если на обложке стоит единица, а в описании упоминаются события финала, проверьте порядок книг на странице издателя. Заодно уточните, сколько обычных томов входит в выбранное сборное издание.</p><p>Для чтения в дороге полезно проверить, насколько хорошо видны мелкие надписи на экране. Попробуйте увеличить одну страницу и перейти к следующей. Если каждый раз приходится заново настраивать масштаб, посмотрите тот же фрагмент на планшете или полистайте бумажную книгу в магазине. Формат заметно влияет на удовольствие от рисунка.</p><h2>Оставьте подсказку на завтра</h2><p>Дочитав главу, запишите пару слов о моменте, который хочется обсудить. Например, почему герой промолчал, когда друг предложил помощь? Такой вопрос быстро вернёт вас в историю даже через неделю. Рядом сохраните ссылку на издание и номер последней прочитанной главы.</p><p>А если вопросов совсем нет, вернитесь к фразе о любимой сцене. Возможно, в спортивном фильме вам особенно нравились неловкие семейные ужины после соревнований. Тогда попробуйте комедию «Семья шпиона» и понаблюдайте, как каждый за столом старается сохранить свой секрет.</p><p>Для следующего вечера оставьте в закладках только две серии. К каждой добавьте короткую заметку о том, что именно привлекло ваше внимание в первой главе.</p><a href="/catalog/">Выбрать серию →</a></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/blog/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Блог о манге | TOP-manga</title><meta name="description" content="Два практических руководства для начинающих читателей. Учимся читать кадры справа налево и выбирать первую серию."><link rel="canonical" href="https://top-manga.ru/blog/">
<meta property="og:title" content="Блог о манге | TOP-manga"><meta property="og:description" content="Два практических руководства для начинающих читателей. Учимся читать кадры справа налево и выбирать первую серию."><meta property="og:url" content="https://top-manga.ru/blog/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Блог о манге", "item": "https://top-manga.ru/blog/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>Блог о манге</h1><section><h2><a href="/blog/read/">Как читать мангу справа налево ↗</a></h2><p>Разбираем на примерах порядок кадров, реплик и разворотов в японской манге.</p></section><section><h2><a href="/blog/choose/">Как выбрать первую мангу на вечер ↗</a></h2><p>Как подобрать историю по любимой сцене, сравнить первые главы и проверить издание перед покупкой.</p></section></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/blog/read/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Как читать мангу справа налево | TOP-manga</title><meta name="description" content="Разбираем на примерах порядок кадров, реплик и разворотов в японской манге."><link rel="canonical" href="https://top-manga.ru/blog/read/">
<meta property="og:title" content="Как читать мангу справа налево | TOP-manga"><meta property="og:description" content="Разбираем на примерах порядок кадров, реплик и разворотов в японской манге."><meta property="og:url" content="https://top-manga.ru/blog/read/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="article"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Блог", "item": "https://top-manga.ru/blog/"}, {"@type": "ListItem", "position": 3, "name": "Как читать мангу справа налево", "item": "https://top-manga.ru/blog/read/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>Как читать мангу справа налево</h1><p>Первый разворот может озадачить даже человека, который вырос на комиксах. Героиня уже смеётся, а вы ещё не видели шутку. В соседнем кадре кто-то задаёт вопрос, на который только что прозвучал ответ. Скорее всего, вы просто начали с привычного угла. Давайте попробуем пройти одну страницу вместе.</p><h2>С какой стороны открыть книгу</h2><p>Положите том перед собой обложкой вверх. Если издатель сохранил японское направление чтения, корешок окажется справа. Возьмитесь за левый край обложки и переверните её направо. Иногда на противоположном конце книги издатель оставляет памятку со стрелками. Если встретили её раньше титульного листа, переверните том и начните с другого конца.</p><p>В электронной версии посмотрите на подсказки в окне чтения. Кнопка со стрелкой влево может открывать следующую страницу. Для проверки перейдите на пару экранов вперёд и посмотрите на номера страниц, если они есть. Направление жеста зависит от приложения.</p><h2>Найдите верхний правый кадр</h2><p>Представьте страницу из пяти прямоугольников. Наверху два одинаковых кадра, посередине один широкий, внизу ещё два. Сначала посмотрите на правую картинку верхнего ряда, затем на левую. Теперь спуститесь к широкой полосе. В нижнем ряду снова начните справа. Можно провести пальцем по этому маршруту, пока глаза привыкают к повороту.</p><p>Сложнее, когда один высокий кадр занимает всю левую половину листа, а справа стоят две картинки друг над другом. Обратите внимание на белый промежуток, который тянется сверху донизу. Он разделяет страницу на два блока. Закончите правый блок и только потом переходите к большому рисунку слева.</p><h2>Послушайте разговор</h2><p>Внутри кадра действует похожий принцип. Начните с верхнего облачка справа. Если две реплики находятся на одной высоте, прочитайте правую первой. Хвостик облачка подскажет, кто говорит. Иногда лицо собеседника остаётся за рамкой, а хвостик уходит к краю рисунка. Попробуйте вспомнить, кто стоял с этой стороны в предыдущем кадре.</p><p>Вот короткое упражнение. Выберите сцену разговора двух друзей и прикройте ладонью нижнюю часть страницы. Прочитайте верхний ряд. Какой реакции вы ждёте от собеседника? Откройте следующий кадр и взгляните на выражение его лица до того, как прочтёте ответ. Маленькая пауза часто помогает заметить иронию.</p><h2>Когда стоит отдалить экран</h2><p>Если рисунок обрывается ровно у корешка, попробуйте посмотреть на обе страницы сразу. Возможно, перед вами единая панорама. В телефоне для этого бывает удобно включить горизонтальную ориентацию и режим разворота. Сначала охватите взглядом всю сцену, а затем увеличьте отдельные фрагменты с репликами.</p><p>Оставьте немного времени и для кадров без слов. Пустая лестница после шумной перемены, след мяча на песке или остывающая чашка могут показать, сколько времени прошло между двумя разговорами. Выберите одну такую деталь и посмотрите, появится ли она снова. Когда направление чтения станет привычным, именно за такими мелочами захочется вернуться к первым страницам.</p><a href="/catalog/">Выбрать серию →</a></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/catalog/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Каталог манги, манхвы, маньхуа и вебтунов | TOP-manga</title><meta name="description" content="Девять историй от «Наруто» до «Башни Бога». Выбирайте мангу, манхву, маньхуа и вебтуны по жанрам и кратким описаниям без спойлеров."><link rel="canonical" href="https://top-manga.ru/catalog/">
<meta property="og:title" content="Каталог манги, манхвы, маньхуа и вебтунов | TOP-manga"><meta property="og:description" content="Девять историй от «Наруто» до «Башни Бога». Выбирайте мангу, манхву, маньхуа и вебтуны по жанрам и кратким описаниям без спойлеров."><meta property="og:url" content="https://top-manga.ru/catalog/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Каталог манги, манхвы, маньхуа и вебтунов", "item": "https://top-manga.ru/catalog/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="wide"><h1>Каталог манги, манхвы, маньхуа и вебтунов</h1><p>Любите фэнтези? Начните с «Поднятия уровня в одиночку». За спортивным азартом загляните в «Волейбол!!», а за мистикой в «Магистра дьявольского культа».</p><div class="grid"><article><img loading="lazy" width="400" height="600" src="/naruto.jpg" alt="Обложка «Наруто»"><small>Манга · Приключения</small><h2>Наруто</h2><p>Наруто хочет стать главой деревни. Пока ему предстоит научиться работать в команде.</p></article><article><img loading="lazy" width="400" height="600" src="/one-piece.jpg" alt="Обложка «Ван-Пис»"><small>Манга · Приключения</small><h2>Ван-Пис</h2><p>Луффи собирает команду и отправляется за сокровищем, которое может сделать его королём пиратов.</p></article><article><img loading="lazy" width="400" height="600" src="/bleach.webp" alt="Обложка «Блич»"><small>Манга · Фэнтези</small><h2>Блич</h2><p>Ичиго с детства видит духов. Встреча с Рукией даёт ему силу защищать людей от пустых.</p></article><article><img loading="lazy" width="400" height="600" src="/death-note.jpg" alt="Обложка «Тетрадь смерти»"><small>Манга · Триллер</small><h2>Тетрадь смерти</h2><p>Лайт находит тетрадь, способную отнять жизнь. Загадочный детектив L идёт по его следу.</p></article><article><img loading="lazy" width="400" height="600" src="/spy-x-family.jpg" alt="Обложка «Семья шпиона»"><small>Манга · Комедия</small><h2>Семья шпиона</h2><p>Шпиону для задания нужна семья. Его новая дочь читает мысли, а у жены есть свой секрет.</p></article><article><img loading="lazy" width="400" height="600" src="/haikyu.jpg" alt="Обложка «Волейбол!!»"><small>Манга · Спорт</small><h2>Волейбол!!</h2><p>Хината мечтает блистать у сетки. В школьной команде ему придётся сыграться с давним соперником.</p></article><article><img loading="lazy" width="400" height="600" src="/solo-leveling.jpg" alt="Обложка «Поднятие уровня в одиночку»"><small>Манхва · Вебтун · Фэнтези</small><h2>Поднятие уровня в одиночку</h2><p>После вылазки в подземелье слабый охотник получает возможность выполнять задания и повышать свой уровень.</p></article><article><img loading="lazy" width="400" height="600" src="/mo-dao-zu-shi.jpg" alt="Обложка «Магистр дьявольского культа»"><small>Маньхуа · Мистика</small><h2>Магистр дьявольского культа</h2><p>Вэй Усянь возвращается к жизни в чужом теле. Встреча со старым знакомым вновь втягивает его в расследование.</p></article><article><img loading="lazy" width="400" height="600" src="/tower-of-god.jpg" alt="Обложка «Башня Бога»"><small>Манхва · Вебтун · Приключения</small><h2>Башня Бога</h2><p>Бам идёт за подругой в таинственную башню. Чтобы подняться выше, ему предстоит пройти испытания и найти союзников.</p></article></div><a href="/about/#formats">Чем манхва отличается от вебтуна?</a></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/CNAME

``` top-manga.ru ```

## landing/docs/icon.svg

```svg <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="#ff583b"/><path d="M9 10H32L30 16H23L20 31H13L16 16H8Z"/></svg> ```

## landing/docs/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Манга, манхва, маньхуа и вебтуны | TOP-manga</title><meta name="description" content="Подберите историю на вечер. В каталоге TOP-manga собраны японская манга, корейская манхва, китайская маньхуа и вебтуны с описаниями на русском языке."><link rel="canonical" href="https://top-manga.ru/">
<meta property="og:title" content="Манга, манхва, маньхуа и вебтуны | TOP-manga"><meta property="og:description" content="Подберите историю на вечер. В каталоге TOP-manga собраны японская манга, корейская манхва, китайская маньхуа и вебтуны с описаниями на русском языке."><meta property="og:url" content="https://top-manga.ru/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="wide"><div class="hero"><div><small>Манга · Манхва · Маньхуа · Вебтуны</small><h1>Что<br>почитать<span>.</span></h1><p>Выберите историю на вечер по жанру и первым событиям сюжета. Развязку оставим за кадром.</p><a class="btn" href="/catalog/">Открыть каталог ↗</a></div><img width="1200" height="900" fetchpriority="high" src="/sky.webp" alt="Птицы над крышами города на фоне красного солнца"></div>
<section><h2>На полке</h2><div class="grid"><article><img loading="lazy" width="400" height="600" src="/solo-leveling.jpg" alt="Обложка «Поднятие уровня в одиночку»"><small>Манхва · Вебтун · Фэнтези</small><h2>Поднятие уровня в одиночку</h2><p>После вылазки в подземелье слабый охотник получает возможность выполнять задания и повышать свой уровень.</p></article><article><img loading="lazy" width="400" height="600" src="/spy-x-family.jpg" alt="Обложка «Семья шпиона»"><small>Манга · Комедия</small><h2>Семья шпиона</h2><p>Шпиону для задания нужна семья. Его новая дочь читает мысли, а у жены есть свой секрет.</p></article><article><img loading="lazy" width="400" height="600" src="/naruto.jpg" alt="Обложка «Наруто»"><small>Манга · Приключения</small><h2>Наруто</h2><p>Наруто хочет стать главой деревни. Пока ему предстоит научиться работать в команде.</p></article></div><a href="/catalog/">Все девять серий →</a></section><section><h2>Письмо о запуске</h2>Сообщим, когда откроется полный каталог.<p>Подписка пока закрыта. Новости появятся <a href="/blog/">в блоге</a>.</p></section><section><h2><a href="/blog/read/">Как читать мангу справа налево ↗</a></h2><p>Разбираем на примерах порядок кадров, реплик и разворотов в японской манге.</p></section><section><h2><a href="/blog/choose/">Как выбрать первую мангу на вечер ↗</a></h2><p>Как подобрать историю по любимой сцене, сравнить первые главы и проверить издание перед покупкой.</p></section></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/privacy/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Конфиденциальность и подписка | TOP-manga</title><meta name="description" content="Какие сведения нужны для письма о запуске каталога, как отозвать согласие и где хранится выбор темы."><link rel="canonical" href="https://top-manga.ru/privacy/">
<meta property="og:title" content="Конфиденциальность и подписка | TOP-manga"><meta property="og:description" content="Какие сведения нужны для письма о запуске каталога, как отозвать согласие и где хранится выбор темы."><meta property="og:url" content="https://top-manga.ru/privacy/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Конфиденциальность и подписка", "item": "https://top-manga.ru/privacy/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>Конфиденциальность и подписка</h1><p>Оператор — уточняется до открытия подписки.</p><p>При подписке мы получим через Formspree ваш email и отметку согласия для одного письма об открытии каталога. Отозвать согласие и запросить удаление данных можно по почте (уточняется до открытия подписки).</p><p>Передача и хранение данных — уточняется до открытия подписки.</p><p>Браузер сохраняет выбор темы на устройстве до очистки данных сайта. Сайт размещён на GitHub Pages.</p><p>Мы используем Яндекс Метрику для анализа посещаемости. Счётчик передаёт Яндексу адрес страницы и источник перехода. Карта кликов и Вебвизор помогают анализировать клики, прокрутку и другие действия посетителей.</p></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/rights-holders/index.html

```html <!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Правообладателям | TOP-manga</title><meta name="description" content="Как сообщить об ошибке в карточке манги, предложить официальную ссылку или обсудить использование обложки."><link rel="canonical" href="https://top-manga.ru/rights-holders/">
<meta property="og:title" content="Правообладателям | TOP-manga"><meta property="og:description" content="Как сообщить об ошибке в карточке манги, предложить официальную ссылку или обсудить использование обложки."><meta property="og:url" content="https://top-manga.ru/rights-holders/"><meta property="og:image" content="https://top-manga.ru/share.png"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/theme.js"></script>
<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "WebSite", "name": "TOP-manga", "url": "https://top-manga.ru/"}, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://top-manga.ru/"}, {"@type": "ListItem", "position": 2, "name": "Правообладателям", "item": "https://top-manga.ru/rights-holders/"}]}]}</script></head>
<body>
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
<header><a class="logo" href="/">TOP-manga</a><nav><a href="/catalog/">Каталог</a><a href="/blog/">Блог</a><a href="/about/">О проекте</a></nav><button id="theme" aria-label="Сменить тему">◐</button></header>
<main class="text"><h1>Правообладателям</h1><p>Для исправления <a href="/catalog/">карточки</a> укажите название серии, адрес страницы и нужную правку. Если вы представляете издателя, приложите ссылку на официальное издание.</p><p>Для размещения обложки просим указать условия использования и подпись автора. Контакт для обращений — уточняется до открытия подписки.</p></main>
<footer><a href="/">© TOP-manga</a><a href="/privacy/">Конфиденциальность</a><a href="/rights-holders/">Правообладателям</a></footer></body></html> ```

## landing/docs/robots.txt

```txt User-agent: *
Allow: /
Sitemap: https://top-manga.ru/sitemap.xml
 ```

## landing/docs/sitemap.xml

```xml <?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://top-manga.ru/blog/read/</loc></url><url><loc>https://top-manga.ru/blog/choose/</loc></url><url><loc>https://top-manga.ru/</loc></url><url><loc>https://top-manga.ru/catalog/</loc></url><url><loc>https://top-manga.ru/blog/</loc></url><url><loc>https://top-manga.ru/about/</loc></url><url><loc>https://top-manga.ru/privacy/</loc></url><url><loc>https://top-manga.ru/rights-holders/</loc></url></urlset> ```

## landing/docs/style.css

```css *{box-sizing:border-box}
:root{color-scheme:light;--bg:#fff9e9;--fg:#16161b;--red:#ff5339}
@media(prefers-color-scheme:dark){:root:not([data-mode=light]){color-scheme:dark;--bg:#17171b;--fg:#fff9e9}}
:root[data-mode=dark]{color-scheme:dark;--bg:#17171b;--fg:#fff9e9}
body{background:var(--bg);color:var(--fg);font:18px/1.55 Arial,sans-serif;margin:auto;width:min(91%,1240px)}
header,footer,nav{display:flex;align-items:center;gap:1rem;flex-wrap:wrap;font-size:16px}
header{justify-content:space-between;border-bottom:2px solid;padding:16px 0}
nav{order:3;width:100%;justify-content:space-between}
footer{border-top:2px solid;padding:32px 0;margin-top:70px}
a{color:inherit;text-underline-offset:5px;font-weight:bold}
header a,.btn{text-decoration:none}
a:hover{text-decoration:underline;text-decoration-color:var(--red)}
.logo{font:bold italic 26px Arial;letter-spacing:-1.6px}
.logo:before{content:'';display:inline-block;background:var(--red);width:22px;height:22px;border-radius:100%;margin-right:7px}
button{cursor:pointer;font:inherit;color:inherit;background:none;border:2px solid;border-radius:50%;width:44px;height:44px;font-size:25px}
main{margin:44px auto;min-height:55vh}
.text{max-width:720px}
h1,h2{line-height:1.04;letter-spacing:-.05em;overflow-wrap:anywhere}
h1{font-size:clamp(38px,6vw,82px)}
h2{font-size:clamp(28px,4vw,46px);margin:30px 0 14px}
.hero h1{font-size:clamp(58px,9.3vw,128px);line-height:.91;margin:22px 0;letter-spacing:-.08em}
span{color:var(--red)}
p{max-width:65ch}
.hero p{max-width:39ch}
.btn{display:inline-block;background:var(--fg);color:var(--bg);padding:15px 24px;margin:10px 0;width:auto;height:auto;border:0;border-radius:5px;font:bold 18px Arial}
.btn:hover,button:hover{background:var(--red);color:#111;text-decoration:none}
img{display:block;width:100%;height:auto;border:2px solid #16161b}
.hero img{margin-top:24px;box-shadow:6px 6px var(--fg)}
small{font:bold 14px monospace;letter-spacing:.1em;text-transform:uppercase}
section{border-top:2px solid;margin-top:56px}
.grid,.hero{display:grid;gap:30px}
.grid{margin:30px 0}
article img{aspect-ratio:5/4;object-fit:cover;object-position:top;margin-bottom:16px}
article h2{font-size:29px;margin:8px 0}
article p{margin:10px 0}
label{display:block;margin:16px 0}
input{font:inherit;max-width:100%;padding:10px}
@media(min-width:660px){nav{order:0;width:auto;margin-left:auto;gap:30px}header{gap:34px}.grid{grid-template-columns:repeat(3,1fr)}article img{aspect-ratio:4/5}}
@media(min-width:850px){.hero{grid-template-columns:46% 1fr;align-items:center}.hero img{margin:0;aspect-ratio:1.22;object-fit:cover}.text{margin-top:80px}}
@media(prefers-reduced-motion:no-preference){article img,.btn{transition:transform .25s}article:hover img,article:focus-within img{transform:rotate(-2deg) translateY(-4px)}.btn:hover{transform:translateY(-3px)}}
.hero>*,.grid>*{min-width:0} @media(max-width:380px){nav{font-size:14px;gap:6px}.hero h1{font-size:16vw}}
article{border-top:2px solid;padding-top:18px} article img{object-fit:contain;aspect-ratio:2/3} .hero h1{font-size:clamp(44px,10vw,100px)} @media(min-width:850px){.hero h1{font-size:min(8.1vw,108px)}} ```

## landing/docs/theme.js

```js const root=document.documentElement
try{root.dataset.mode=localStorage.getItem('theme')||''}catch{}
document.querySelector('#theme').onclick=()=>{
 root.dataset.mode=getComputedStyle(root).colorScheme==='dark'?'light':'dark'
 try{localStorage.setItem('theme',root.dataset.mode)}catch{}
} ```

## landing/metrika.html

```html <!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115085550', 'ym');

    ym(115085550, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115085550" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
 ```

## landing/read.txt

```txt Как читать мангу справа налево
Первый разворот может озадачить даже человека, который вырос на комиксах. Героиня уже смеётся, а вы ещё не видели шутку. В соседнем кадре кто-то задаёт вопрос, на который только что прозвучал ответ. Скорее всего, вы просто начали с привычного угла. Давайте попробуем пройти одну страницу вместе.

#С какой стороны открыть книгу
Положите том перед собой обложкой вверх. Если издатель сохранил японское направление чтения, корешок окажется справа. Возьмитесь за левый край обложки и переверните её направо. Иногда на противоположном конце книги издатель оставляет памятку со стрелками. Если встретили её раньше титульного листа, переверните том и начните с другого конца.

В электронной версии посмотрите на подсказки в окне чтения. Кнопка со стрелкой влево может открывать следующую страницу. Для проверки перейдите на пару экранов вперёд и посмотрите на номера страниц, если они есть. Направление жеста зависит от приложения.

#Найдите верхний правый кадр
Представьте страницу из пяти прямоугольников. Наверху два одинаковых кадра, посередине один широкий, внизу ещё два. Сначала посмотрите на правую картинку верхнего ряда, затем на левую. Теперь спуститесь к широкой полосе. В нижнем ряду снова начните справа. Можно провести пальцем по этому маршруту, пока глаза привыкают к повороту.

Сложнее, когда один высокий кадр занимает всю левую половину листа, а справа стоят две картинки друг над другом. Обратите внимание на белый промежуток, который тянется сверху донизу. Он разделяет страницу на два блока. Закончите правый блок и только потом переходите к большому рисунку слева.

#Послушайте разговор
Внутри кадра действует похожий принцип. Начните с верхнего облачка справа. Если две реплики находятся на одной высоте, прочитайте правую первой. Хвостик облачка подскажет, кто говорит. Иногда лицо собеседника остаётся за рамкой, а хвостик уходит к краю рисунка. Попробуйте вспомнить, кто стоял с этой стороны в предыдущем кадре.

Вот короткое упражнение. Выберите сцену разговора двух друзей и прикройте ладонью нижнюю часть страницы. Прочитайте верхний ряд. Какой реакции вы ждёте от собеседника? Откройте следующий кадр и взгляните на выражение его лица до того, как прочтёте ответ. Маленькая пауза часто помогает заметить иронию.

#Когда стоит отдалить экран
Если рисунок обрывается ровно у корешка, попробуйте посмотреть на обе страницы сразу. Возможно, перед вами единая панорама. В телефоне для этого бывает удобно включить горизонтальную ориентацию и режим разворота. Сначала охватите взглядом всю сцену, а затем увеличьте отдельные фрагменты с репликами.

Оставьте немного времени и для кадров без слов. Пустая лестница после шумной перемены, след мяча на песке или остывающая чашка могут показать, сколько времени прошло между двумя разговорами. Выберите одну такую деталь и посмотрите, появится ли она снова. Когда направление чтения станет привычным, именно за такими мелочами захочется вернуться к первым страницам.
 ```

## landing/style.css

```css *{box-sizing:border-box}
:root{color-scheme:light;--bg:#fff9e9;--fg:#16161b;--red:#ff5339}
@media(prefers-color-scheme:dark){:root:not([data-mode=light]){color-scheme:dark;--bg:#17171b;--fg:#fff9e9}}
:root[data-mode=dark]{color-scheme:dark;--bg:#17171b;--fg:#fff9e9}
body{background:var(--bg);color:var(--fg);font:18px/1.55 Arial,sans-serif;margin:auto;width:min(91%,1240px)}
header,footer,nav{display:flex;align-items:center;gap:1rem;flex-wrap:wrap;font-size:16px}
header{justify-content:space-between;border-bottom:2px solid;padding:16px 0}
nav{order:3;width:100%;justify-content:space-between}
footer{border-top:2px solid;padding:32px 0;margin-top:70px}
a{color:inherit;text-underline-offset:5px;font-weight:bold}
header a,.btn{text-decoration:none}
a:hover{text-decoration:underline;text-decoration-color:var(--red)}
.logo{font:bold italic 26px Arial;letter-spacing:-1.6px}
.logo:before{content:'';display:inline-block;background:var(--red);width:22px;height:22px;border-radius:100%;margin-right:7px}
button{cursor:pointer;font:inherit;color:inherit;background:none;border:2px solid;border-radius:50%;width:44px;height:44px;font-size:25px}
main{margin:44px auto;min-height:55vh}
.text{max-width:720px}
h1,h2{line-height:1.04;letter-spacing:-.05em;overflow-wrap:anywhere}
h1{font-size:clamp(38px,6vw,82px)}
h2{font-size:clamp(28px,4vw,46px);margin:30px 0 14px}
.hero h1{font-size:clamp(58px,9.3vw,128px);line-height:.91;margin:22px 0;letter-spacing:-.08em}
span{color:var(--red)}
p{max-width:65ch}
.hero p{max-width:39ch}
.btn{display:inline-block;background:var(--fg);color:var(--bg);padding:15px 24px;margin:10px 0;width:auto;height:auto;border:0;border-radius:5px;font:bold 18px Arial}
.btn:hover,button:hover{background:var(--red);color:#111;text-decoration:none}
img{display:block;width:100%;height:auto;border:2px solid #16161b}
.hero img{margin-top:24px;box-shadow:6px 6px var(--fg)}
small{font:bold 14px monospace;letter-spacing:.1em;text-transform:uppercase}
section{border-top:2px solid;margin-top:56px}
.grid,.hero{display:grid;gap:30px}
.grid{margin:30px 0}
article img{aspect-ratio:5/4;object-fit:cover;object-position:top;margin-bottom:16px}
article h2{font-size:29px;margin:8px 0}
article p{margin:10px 0}
label{display:block;margin:16px 0}
input{font:inherit;max-width:100%;padding:10px}
@media(min-width:660px){nav{order:0;width:auto;margin-left:auto;gap:30px}header{gap:34px}.grid{grid-template-columns:repeat(3,1fr)}article img{aspect-ratio:4/5}}
@media(min-width:850px){.hero{grid-template-columns:46% 1fr;align-items:center}.hero img{margin:0;aspect-ratio:1.22;object-fit:cover}.text{margin-top:80px}}
@media(prefers-reduced-motion:no-preference){article img,.btn{transition:transform .25s}article:hover img,article:focus-within img{transform:rotate(-2deg) translateY(-4px)}.btn:hover{transform:translateY(-3px)}}
.hero>*,.grid>*{min-width:0} @media(max-width:380px){nav{font-size:14px;gap:6px}.hero h1{font-size:16vw}}
article{border-top:2px solid;padding-top:18px} article img{object-fit:contain;aspect-ratio:2/3} .hero h1{font-size:clamp(44px,10vw,100px)} @media(min-width:850px){.hero h1{font-size:min(8.1vw,108px)}}
 ```

## landing/theme.js

```js const root=document.documentElement
try{root.dataset.mode=localStorage.getItem('theme')||''}catch{}
document.querySelector('#theme').onclick=()=>{
 root.dataset.mode=getComputedStyle(root).colorScheme==='dark'?'light':'dark'
 try{localStorage.setItem('theme',root.dataset.mode)}catch{}
}
 ```

## landing/verify.py

```py from pathlib import Path
import re,threading,http.server,urllib.request as req,os,subprocess,tempfile
from PIL import Image
os.chdir('docs')
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),http.server.SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:'+str(server.server_port)
for p in Path('.').rglob('*.html'):
 for link in re.findall('(?:href|src)="(/[^"]*)"',p.read_text(encoding='utf8')):
  assert req.urlopen(url+link).status==200
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
 test=Path(tmp)/'mobile.html'
 for w in (1300,390):
  test.write_text(f'<body style="margin:0"><iframe style="border:0" width="{w}" height="850" src="{url}"></iframe>')
  path=tmp+'/shot.png'
  subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-gpu','--user-data-dir='+tmp+'/profile',f'--window-size={w},850','--screenshot='+path,test.as_uri()],check=True)
  im=Image.open(path);assert im.height>=850;im.thumbnail((550,400));im.save(tempfile.gettempdir()+f'/check{w}.png')
print(tempfile.gettempdir())


 ```

