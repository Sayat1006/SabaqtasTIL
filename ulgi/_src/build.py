"""Үлгілерді жинау: python3 build.py  (физика репозиторийінің pptx кітапханасы үлгі ретінде оқылады, өзгертілмейді)"""
import base64, html, io, json, os, re, subprocess, sys
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(H)
FZ=os.environ.get('FZ','/home/user/sayat1006/fizika-sandygy'); sys.path[:0]=[H, FZ+'/tools/deck']
import build_pptx3 as P3
from pptx import Presentation
import ad, tl, bzhb, ad01, ad03, ad05, dars, tjb
import tempfile,glob as _g
P3.ART=tempfile.mkdtemp()  # слайдқа JPEG көшірме: файл жеңіл болады (атауы .png, pptx түрін мазмұнынан таниды)
from PIL import Image as _I
for _f in _g.glob(H+'/art/*.png'): _i=_I.open(_f).convert('RGB'); _i.thumbnail((1280,1280)); _i.save(P3.ART+'/'+os.path.basename(_f),'JPEG',quality=84)
# ART2: толық суреті әлі жоқ сахнаға уақытша (сынақ) сурет алынатын қалта
_A2=os.environ.get('ART2')
if _A2:
    for _f in _g.glob(_A2+'/*.png'):
        if not os.path.exists(H+'/art/'+os.path.basename(_f)): _i=_I.open(_f).convert('RGB'); _i.save(P3.ART+'/'+os.path.basename(_f),'JPEG',quality=84)
OUT=os.environ.get('OUTD',OUT)
DIR={'ad':OUT+'/5-qazaq-adebieti','tl':OUT+'/5-qazaq-tili'}
TMP=os.environ.get('TMPD','/tmp/ulgi'); os.makedirs(TMP,exist_ok=True)

_art=P3.art
def fart(pg,a,x,y,w,h,**k):  # жазуы бар сурет: 16:10 толық, ортасына
    if a in dars.FIT and not k.get('meet') and w/h<1.45: h2=w/1.6; y+=(h-h2)/2; h=h2
    return _art(pg,a,x,y,w,h,**k)
P3.art=fart
def h2(pg,x,y,w,h,t,size=80,align='l',anchor='t'):  # ең ұзын сөз ортасынан бөлінбейді
    m=max((len(q) for q in t.replace('**','').split()),default=1); return P3.tx(pg,x,y,w,h,t,min(size,int((w-20)/(m*.7))),bold=True,align=align,anchor=anchor,spacing=.95)
P3.h2=h2
def s_aims(pg,s,D):
    h2(pg,128,96,1664,110,s['title'],84); n=len(s['items']); gw=(1664-36*(n-1))/n
    for i,t in enumerate(s['items']):
        x=128+i*(gw+36); pg.click(pg.rect(x,270,gw,680,P3.C['card'],r=36),P3.number(pg,x+44,322,120,str(i+1),P3.C['accent']),pg.text(x+44,490,gw-88,430,t,50 if max(map(len,s['items']))<62 else 44,bold=True))
COLS=['1F8BFF','8B5CF6','F08C00','17A05D']
def s_sort(pg,s,D):  # жоғарыда сөздер, төменде бағандар: басқанда сөз өз бағанына түседі
    h2(pg,128,80,1664,100,s['title'],72); C=s['chips']; per=3 if len(C)>4 else len(C); w=(1664-24*(per-1))/per; rows=-(-len(C)//per)
    for i,(t,_) in enumerate(C): pg.text(128+i%per*(w+24),200+i//per*106,w,90,t,34,bold=True,fill=P3.C['card'],r=24,align='c',anchor='m')
    n=len(s['cols']); gw=(1664-36*(n-1))/n; y0=200+rows*106+24; H=1000-y0; k=[0]*n; mx=max(sum(j==c for _,j in C) for c in range(n)); ch=min(140,(H-110)/mx-14)
    for c,t in enumerate(s['cols']):
        x=128+c*(gw+36); pg.rect(x,y0,gw,H,'FFFFFF',r=32,line=COLS[c],lw=5); pg.text(x,y0,gw,84,t,42,bold=True,color='FFFFFF',fill=COLS[c],r=32,align='c',anchor='m')
    for t,c in C:
        x=128+c*(gw+36); pg.click(pg.text(x+20,y0+100+k[c]*(ch+14),gw-40,ch,t,32,bold=True,fill=P3.C['card'],r=22,align='c',anchor='m')); k[c]+=1
def s_order(pg,s,D):
    lv,col=P3.LV[s['level']]; P3.pill(pg,128,76,f"{s['level']}   {lv}",col,size=34); h2(pg,128,160,1000,90,s['title'],60)
    I=s['items']; h=(990-280-20*(len(I)-1))/len(I); P3.art(pg,s['art'],1192,48,680,984); N={}
    for i,(t,j) in enumerate(I):
        y=280+i*(h+20); pg.rect(128,y,1000,h,P3.C['card'],r=28); d=min(100,h-40); P3.number(pg,156,y+(h-d)/2,d,'?','B8C0CC'); N[j]=P3.number(pg,156,y+(h-d)/2,d,str(j),P3.OK); pg.text(290,y,810,h,t,42,bold=True,anchor='m')
    for j in sorted(N): pg.click(N[j])
def s_myth(pg,s,D):  # түсіндірме карточкасының шеті ашық
    pg.rect(0,0,960,1080,'FDF0EF',r=0); pg.rect(960,0,960,1080,'EEF8F2',r=0); P3.pill(pg,128,150,'✕  Қате пікір',P3.NO,size=32); w=pg.text(128,250,760,500,s['wrong'],62,bold=True,color='ink2')
    for p in w.text_frame.paragraphs:
        for r in p.runs: r.font._rPr.set('strike','sngStrike')
    pg.click(P3.pill(pg,1056,150,'✓  Шындығында',P3.OK,size=32),pg.text(1056,250,736,460,s['right'],62,bold=True)); pg.click(pg.rect(1056,730,736,260,'FFFFFF',r=28),pg.text(1092,730,664,260,s['why'],36,color='ink2',anchor='m'))
def s_who(pg,s,D):
    h2(pg,128,96,860,110,s['title'],84); n=len(s['clues']); h=(990-250-28*(n-1))/n
    pg.rect(1040,48,832,984,'1D2B53',r=48); pg.text(1040,48,832,984,'?',330,bold=True,color='FFFFFF',align='c',anchor='m')
    for i,t in enumerate(s['clues']):
        y=250+i*(h+28); pg.click(pg.rect(128,y,860,h,P3.C['card'],r=32),P3.number(pg,164,y+(h-92)/2,92,str(i+1),COLS[i%4]),pg.text(292,y,670,h,t,44,bold=True,anchor='m'))
    pg.click(P3.art(pg,s['art'],1040,48,832,984,r=48),pg.text(1090,850,732,130,s['answer'],60,bold=True,fill='FFFFFF',r=36,align='c',anchor='m'))
def s_team(pg,s,D):
    P3.pill(pg,128,70,s['kicker'],'E6F0FF',P3.C['accent'],size=30); h2(pg,128,148,1664,100,s['title'],72); n=len(s['items']); gw=(1664-36*(n-1))/n
    for i,it in enumerate(s['items']):
        x=128+i*(gw+36); pg.rect(x,270,gw,560,P3.C['card'],r=36); pg.text(x,270,gw,110,it['name'],46,bold=True,color='FFFFFF',fill=COLS[i%4],r=36,align='c',anchor='m'); y=410; fs=46 if n<3 else 42
        for t in it['list']:
            pg.oval(x+48,y+fs*.62,20,COLS[i%4]); pg.text(x+80,y,gw-110,170,t,fs); y+=P3.lines(t,gw-110,fs,.54)*fs*1.22+30
    pg.text(128,860,1664,130,s['out'],38,bold=True,fill='FFF6DF',r=32,align='c',anchor='m')
def s_table(pg,s,D):
    P3.h2(pg,128,80,1664,100,s['title'],72)
    n=len(s['rows']); y0=220; hh=80; rh=min(190,(980-y0-hh-14*n)/n); xs=[128]; W=1664
    for w in s['w']: xs.append(xs[-1]+w*W)
    for j,t in enumerate(s['head']): pg.text(xs[j]+24,y0,s['w'][j]*W-30,hh,t,36,bold=True,color='accent',anchor='m')
    for i,r in enumerate(s['rows']):
        y=y0+hh+i*(rh+14); pg.rect(128,y,W,rh,P3.C['card'],r=28); sh=[]
        for j,t in enumerate(r):
            hid=j in s['hide']; b=pg.text(xs[j]+24,y,s['w'][j]*W-40,rh,t,40 if len(t)<60 else 36,bold=not hid or len(s['hide'])==1 and all(len(q[j])<30 for q in s['rows']),anchor='m',color=P3.OK if hid else 'ink')
            if hid: sh.append(b)
        pg.click(*sh)
def s_quote(pg,s,D):
    P3.art(pg,s['art'],883,48,989,984,r=48)
    pg.text(110,150,200,160,'“',220,color='accent',bold=True)
    pg.text(128,340,700,420,s['text'],60 if len(s['text'])<130 else 46 if len(s['text'])<260 else 36,bold=True)
    pg.text(128,800,700,120,s['by'],32,color='ink2')
def s_job(pg,s,D):  # көп жолды тапсырма
    lv,col=P3.LV[s['level']]; has='art' in s; tw=1000 if has else 1664
    P3.pill(pg,128,90,f"{s['level']}   {lv}",col,size=34)
    L=s['q'].split('\n'); k=150 if len(L[0])*28<tw*1.75 else 225; pg.text(128,190,tw,k if L[1:] else 560,L[0],54 if len(L)>1 else 56,bold=True)
    if L[1:]: pg.text(128,200+k,tw,570-k,'\n'.join(L[1:]),44 if len(L)>2 else 54,spacing=1.25)
    if has: P3.art(pg,s['art'],1192,48,680,984)
    if s.get('starts'):
        z=P3.lines(s['q'],tw,54)*62+226; pg.text(128,z,tw,44,'СӨЙЛЕМДІ БЫЛАЙ БАСТА',26,bold=True,color='accent'); z+=54; hh=min(104,(766-z)/len(s['starts'])-14)
        for t in s['starts']: pg.text(128,z,tw,hh,'  '+t,38,fill='EEF4FF',r=24,anchor='m'); z+=hh+14
    c=pg.rect(128,790,tw,220,P3.C['card'],r=32); a=pg.text(168,806,tw-80,36,'ЖАУАБЫ',24,bold=True,color=P3.OK)
    b=pg.text(168,848,tw-80,150,s['answer'],34 if len(s['answer'])<140 else 30); pg.click(c,a,b)
T=dict(P3.T,table=s_table,quote=s_quote,job=s_job,aims=s_aims,sort=s_sort,order=s_order,who=s_who,myth=s_myth,team=s_team)

def pptx(m,out):
    prs=Presentation(); prs.slide_width,prs.slide_height=P3.px(1920),P3.px(1080)
    prs.core_properties.title=m.TOPIC; prs.core_properties.author='SABAQTAS Тіл'
    for n,s in enumerate(m.SLIDES,1):
        pg=P3.Page(prs); T[s['t']](pg,s,None)
        if s['t'] not in('cover','bye','ask'): pg.text(1720,1030,150,34,str(n),22,color='ink3',align='r')
        if s.get('notes'): pg.s.notes_slide.notes_text_frame.text=s['notes']
        pg.transition(); pg.timing()
    prs.save(out)

# ── жұмыс парағы ──
sys.path.insert(0,FZ+'/tools/ws'); import build_ws as W
def img(a,w=520):
    im=Image.open(f'{H}/art/{a}.png' if os.path.exists(f'{H}/art/{a}.png') or not _A2 else f'{_A2}/{a}.png').convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=80); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
e=html.escape; ln=W.lines
def tb(head,rows,ws=None,h=9):
    c=''.join(f'<col style="width:{w}%">' for w in ws) if ws else ''
    return f'<table class="tb"><colgroup>{c}</colgroup><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr>'+''.join('<tr>'+''.join(f'<td style="height:{h}mm">{x}</td>' for x in r)+'</tr>' for r in rows)+'</table>'
def quiz(q): return '<p class="hint">Дұрыс жауапты дөңгелекпен белгіле.</p><ol class="quiz">'+''.join(f'<li><p>{e(a)}</p><div class="opts">'+''.join(f'<span class="o"><i>{"ABCD"[j]}</i>{e(o)}</span>' for j,o in enumerate(o_))+'</div></li>' for a,o_,k in q)+'</ol>'
def ws_ad(m):
    t=W.task; q=[r[1] for r in m.ACT]; order=[2,4,0,3,1]; L='АБВГД'
    p=[t(1,'Салыстыр','Талдау','<div class="row"><div class="grow"><p class="q">Ханның балалары мен Кендебай не істеді? Оқулықтың 12–13-бетінен дәлел тап.</p>'+tb(['Сұрақ','Ханның балалары','Кендебай'],[[r[0],'',''] for r in m.CMP],[26,37,37],13)+f'</div><img class="pic sm" src="{img("ad_sons")}"></div>'),
    t(2,'A деңгейі: оқиғалар реті','Түсінемін','<p class="q">Оқиғаларды ертегідегі ретімен нөмірле (1–4).</p>'+''.join(f'<p class="ev"><span class="box"><i></i></span>{e(x)}</p>' for x in m.EV),'lvA'),
    t(3,'B деңгейі: іс-әрекеті мен қасиеті','Қолданамын','<p class="q">Кендебайдың ісін қасиетімен сәйкестендір.</p><div class="match"><ol class="l">'+''.join(f'<li>{i+1}. {e(r[0])}</li>' for i,r in enumerate(m.ACT))+'</ol><ol>'+''.join(f'<li><b>{L[j]}.</b> {e(q[o])}</li>' for j,o in enumerate(order))+'</ol></div><div class="boxes">'+''.join(f'<span class="box">{i+1} – <i></i></span>' for i in range(5))+'</div>','lvB'),
    t(4,'Портрет','Талдау','<p class="q">Ханның балалары сапардан «мойындары ырғайдай, сирақтары шидей болып» оралды (14-бет). Бұл сурет нені білдіреді?</p>'+ln(2)),
    t(5,'C деңгейі','Талдаймын','<p class="q">Кендебай неге «Мен хан баласы емеспін, адам баласымын» дейді? Бұл сөз оның қандай адам екенін көрсетеді?</p>'+ln(3),'lvC'),
    t(6,'Тест','Білу',quiz(m.QUIZ)),
    t(7,'Кендебай қандай адам?','Жазылым',f'<div class="row"><div class="grow"><p class="q">3–4 сөйлеммен сипатта. Кемінде бір дәлел келтір.</p>{ln(4)}</div><img class="pic sm" src="{img("ad_giant")}"></div>')]
    ans=[('1',' '.join(f'{a} Балалары: {b}. Кендебай: {c}.' for a,b,c in m.CMP)),('2 (A)','жоғарыдан төмен: 4, 1, 3, 2'),('3 (B)',', '.join(f'{i+1} – {L[order.index(i)]}' for i in range(5))),('4','Олар қатты жүдеген, азған. Жолда қиналып, түк таппай қайтты.'),('5 (C)','Ол атағымен мақтанбайды, адамды тегіне емес, ісіне қарап бағалайды. Дәлелденген басқа жауап та қабылданады.'),('6 (Тест)','1 – C, 2 – A, 3 – B, 4 – D'),('7','Мысалы: Кендебай – батыр әрі шыншыл жігіт. Ол ханға көргенін жасырмай айтты. Жетібасты дәуден қорықпай, оған қарсы шапты. Ол елінің намысын ойлады.')]
    return p,ans
def ws_tl(m):
    t=W.task
    p=[t(1,'Кластер','Түсіну',f'<div class="row"><div class="grow"><p class="q">Оқулықтың 5-бетіндегі мәтінді оқы. Ана тілінің үш қызметін жаз.</p><div class="cl"><b>Ана тілінің қызметі</b><div><i></i><i></i><i></i></div></div></div><img class="pic sm" src="{img("tl_cover")}"></div>'),
    t(2,'Негізгі ме, қосымша ма?','Талдау',tb(['Ақпарат','Негізгі','Қосымша'],[[e(a),'',''] for a,_ in m.INFO],[70,15,15],8)+'<p class="hint" style="margin-top:4px">Тиісті бағанға ✓ белгісін қой.</p>'),
    t(3,'A деңгейі: жуан ба, жіңішке ме?','Түсінемін','<p class="q">Сөздерді дауысты дыбыстарына қарай бөл: ұлт, сөз, ойын, пікір, халық, көңіл, тұлға, түсінік.</p>'+tb(['Жуан дауысты сөздер','Жіңішке дауысты сөздер'],[['','']],[50,50],16),'lvA'),
    t(4,'B деңгейі: айтылуынан жазылуын тап','Қолданамын',tb(['Айтамыз','Жазамыз'],[[e(a),''] for a,_ in m.TWO],[35,65],8.5),'lvB'),
    t(5,'Чаттағы хатты түзет','Өмірлік жағдаят',f'<div class="row"><div class="grow"><p class="q">«Сәлем! Бүгін келалмаймын. Кітабыңды ертең апаралам». Қай сөздер қате жазылған? Хатты дұрыстап жаз.</p>{ln(3)}</div><img class="pic sm" src="{img("tl_chat")}"></div>'),
    t(6,'C деңгейі','Талдаймын','<p class="q">Неге «бара алмадым» деп жазамыз, бірақ «баралмадым» деп айтамыз? Өз мысалыңды келтір.</p>'+ln(3),'lvC'),
    t(7,'Тест','Білу',quiz(m.QUIZ))]
    ans=[('1','1) адамдардың сөйлесуі, пікір алысуы; 2) айналасы туралы ойын жеткізу; 3) көзқарасы мен сезімін білдіру (оқулық, 5-бет).'),('2',', '.join(f'{i+1} – {b}' for i,(a,b) in enumerate(m.INFO))),('3 (A)','Жуан: ұлт, ойын, халық, тұлға. Жіңішке: сөз, пікір, көңіл, түсінік.'),('4 (B)','; '.join(f'{a} – {b}' for a,b in m.TWO)),('5','«Сәлем! Бүгін келе алмаймын. Кітабыңды ертең апара аламын». Қате жазылған сөздер: келалмаймын, апаралам.'),('6 (C)','Екі дауысты қатар келсе, айтқанда біреуі түсіп қалады, жазғанда екеуі де сақталады. Мысалы: ала алды – [алалды].'),('7 (Тест)','1 – B, 2 – C, 3 – A, 4 – D')]
    return p,ans
XCSS='''.tb{width:100%;border-collapse:collapse;font-size:10pt;table-layout:fixed}.tb th{background:var(--s);color:var(--m);font:700 9pt Carlito;padding:4px 6px;border:1px solid #c9d0da;text-align:left}.tb td{border:1px solid #c9d0da;padding:3px 6px;vertical-align:middle}
.bl{display:inline-block;width:62mm;border-bottom:1.3px solid #7a8494}.ev{margin:4px 0;display:flex;gap:8px;align-items:center}.cl{text-align:center;margin-top:6px}.cl>b{display:inline-block;background:var(--m);color:#fff;border-radius:8px;padding:5px 16px}.cl div{display:flex;gap:10px;margin-top:10px}.cl i{flex:1;height:19mm;border:1.4px solid var(--m);border-radius:10px}.pic.sm{width:46mm}.src{font-size:8pt;color:#5a6475;margin:6px 2px}.t{margin-top:9px}'''
def ws(m,k):
    p,ans=m.WS(sys.modules[__name__]) if hasattr(m,'WS') else (ws_ad if k=='ad' else ws_tl)(m)
    return (f'<!doctype html><html lang="kk"><head><meta charset="utf-8"><style>:root{{--m:{m.COLOR[0]};--s:{m.COLOR[1]}}}{W.CSS}{XCSS}</style></head><body>'
    f'<header class="hd"><div class="num">{m.N}</div><div><small>ЖҰМЫС ПАРАҒЫ · 5-СЫНЫП · {m.SUBJ.upper()}</small><h1>{m.TOPIC}</h1></div></header>'
    '<div class="who"><span>Аты-жөні: <i class="w"></i></span><span>Сынып: <i></i></span><span>Күні: <i></i></span></div>'+''.join(p)
    +'<section class="refl"><h3>Рефлексия</h3><div class="ri">'+''.join(f'<div class="r1">{W.icon(i)}<span>{t}</span><i></i></div>' for i,t in (('face-g','Түсіндім'),('face-y','Сұрағым бар'),('face-r','Көмек керек')))+'</div></section>'
    +f'<section class="key"><h2>Мұғалімге: жауаптар</h2><p class="kt">{m.TOPIC}. Оқулық: {e(m.OQ)}.</p>'+''.join(f'<p><b>{a}:</b> {e(b)}</p>' for a,b in ans)+'</section></body></html>')

JS=r"""const {chromium}=require('playwright');(async()=>{const j=JSON.parse(process.argv[2]);const b=await chromium.launch();for(let i=0;i<j.length;i+=6)await Promise.all(j.slice(i,i+6).map(async([h,p,l])=>{const g=await b.newPage();await g.goto('file://'+h);
// Жұмыс парағы бір беттен сәл ғана асса (рефлексия жалғыз көшсе), аздап кішірейтіп бір бетке сыйғызамыз
await g.setViewportSize({width:710,height:1000});await g.emulateMedia({media:'print'});await g.evaluate(()=>{const r=document.querySelector('.refl');if(!r)return;const H=1036,b=r.getBoundingClientRect().bottom+scrollY;if(b>H&&b<H*1.16)for(let z=.99;z>.83;z-=.01){document.body.style.zoom=z;if(r.getBoundingClientRect().bottom+scrollY<H-6)break}});await g.pdf({path:p,format:'A4',printBackground:true,margin:{top:'10mm',bottom:'12mm',left:'11mm',right:'11mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="width:100%;font:8px Carlito;color:#8a93a3;padding:0 11mm;display:flex;justify-content:space-between"><span>${l}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`});await g.close()}));await b.close()})()"""
jobs=[]
only=set(sys.argv[1:])  # мысалы: python3 build.py ad01 ad03; бос болса, бәрі
TIL=dars.ALL(); ADE=dars.ALL('ade')  # python3 build.py til0 → 1–9-сабақ; til003 → бір сабақ
ON=lambda m: not only or any(m.__name__==o or (o[:3] in('til','ade') and m.__name__.startswith(o)) for o in only)
for k,m in [('ad',ad),('tl',tl),('ad',ad01),('ad',ad03),('ad',ad05)]+[('tl',m) for m in TIL]+[('ad',m) for m in ADE]:
    if not ON(m): continue
    d=DIR[k]; os.makedirs(d,exist_ok=True); n=f'{m.N:02d}'
    pptx(m,f'{d}/2_Слайд_{n}-сабақ.pptx')
    s=f'{TMP}/{k}{n}.json'; json.dump(m.KM,open(s,'w'),ensure_ascii=False); subprocess.run(['node',H+'/kmzh_build.js',s,f'{d}/1_ҚМЖ_{n}-сабақ.docx'],check=True)
    for h,p,l in (('' if hasattr(m,'NOWS') else ws(m,k),f'3_Жұмыс_парағы_{n}-сабақ.pdf','Жұмыс парағы'),(bzhb.page(k,img) if m in(ad,tl) else '','4_БЖБ_№1.pdf','БЖБ №1')):
        if not h: continue
        f=f'{TMP}/{k}{n}{p[0]}.html'; open(f,'w').write(h); jobs.append([f,f'{d}/{p}',f'SABAQTAS Тіл · {m.SUBJ} · 5-сынып · {l}'])
open(TMP+'/r.js','w').write(JS); import tizim; tizim.make(DIR,[('ad',m) for m in(ad01,ad03,ad05) if ON(m)]+[('tl',m) for m in TIL if ON(m)]+[('ad',m) for m in ADE if ON(m)])
for q,X in tjb.X.items():
    if X.get('old') or only and q not in only: continue
    k_='ad' if q[0]=='a' else 'tl'; q_=q.lstrip('a'); nm=('БЖБ' if q_[0]=='b' else 'ТЖБ')+f'_№{q_[1:]}'; f=f'{TMP}/{q}.html'; open(f,'w').write(bzhb.page_of(X)); jobs.append([f,f'{DIR[k_]}/4_{nm}.pdf',f'SABAQTAS Тіл · {X["subj"]} · 5-сынып · {nm.replace("_"," ")}'])
subprocess.run(['node',TMP+'/r.js',json.dumps(jobs)],check=True)
