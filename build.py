from pathlib import Path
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
