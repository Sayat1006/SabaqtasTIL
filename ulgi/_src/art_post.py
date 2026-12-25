"""Рендер → art/*.png: жарық пен түсті теңестіру, ad_sons жинау. python art_post.py <рендер қалтасы>"""
import sys, glob, os
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont
D=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))
def g(im,night): return ImageEnhance.Color(im if night else ImageOps.autocontrast(im,cutoff=(.3,.6),preserve_tone=True)).enhance(1.12)
I={os.path.basename(f)[:-4]:g(Image.open(f).convert('RGB'),os.path.basename(f) in('ad_ask.png','ad_sonsL.png')) for f in glob.glob(D+'/*.png')}
if 'ad_sonsL' in I and 'ad_sonsR' in I:
    a,b=I.pop('ad_sonsL'),I.pop('ad_sonsR'); w,h=a.size; o=Image.new('RGB',(2*w,h),'white'); o.paste(a,(0,0)); o.paste(b,(w,0)); d=ImageDraw.Draw(o); d.rectangle((w-w//130,0,w+w//130,h),fill='white'); f=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf',h//17)
    for x,t,c in((w-270*w//800,'Ханның балалары','#b3261e'),(w+270*w//800,'Кендебай','#12803c')):
        l=d.textlength(t,font=f); y=int(h*.925); d.rounded_rectangle((x-l/2-h//40,y-h//25,x+l/2+h//40,y+h//25),h//25,fill=c); d.text((x,y),t,font=f,fill='white',anchor='mm')
    I['ad_sons']=o
for k,v in I.items(): v.save(f'{H}/art/{k}.png',optimize=True)
for k in('ad_sons','tl_f1'):
    if k in I: v=I[k].copy(); v.thumbnail((720,720)); v.save(f'{H}/art/km_{k}.png',optimize=True)  # ҚМЖ-ға
print(len(I))
