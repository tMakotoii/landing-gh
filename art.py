from PIL import Image,ImageDraw,ImageFont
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
