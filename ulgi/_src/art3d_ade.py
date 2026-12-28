"""Қазақ әдебиеті, 5-сынып: 6–69-сабақтардың суреттері (ae_*)"""
from art3d_sa import *
from art3d_s7 import *
from art3d_s4 import tube,cyl,rock,txt,sheep,camel,beast
import b3,bpy
WD=lambda:mat('#9c5a2c',.45,bump=.2,coat=.3)
KM=('#ffffff','#ffffff',.35)
def rid(loc,rot,sc,coat,hc,hat=HK,weapon=None,mood='laugh',run=True,dark='#2a1a12',**k):
    E=empty(loc,rot,sc); h=horse((0,0,0),0,1,coat=hc,dark=dark,run=run); h.parent=E
    P=human((-.18,0,1.62),pi/2,1,coat=coat,hat=hat,hair=k.get('hair','short'),ride=True,arms=[((-.55,-.35,1.35),(-.2,-.78,1.3)),((.68,-.05,1.85),(.72,-.2,2.5)) if weapon else ((.55,-.35,1.35),(.2,-.78,1.3))],fist=(1,1),head=(0,0,k.get('turn',-.7)),mood=mood,beard=k.get('beard')); P.parent=E
    if weapon=='sabre': sabre(P,P['hands'][1],(.35,.25,1))
    if weapon=='spear':
        H=V(P['hands'][1]); d=V((.5,-.1,1)).normalized(); tube([tuple(H-d*1.0),tuple(H+d*1.7)],.045,mat('#6b4426',.6),P); tube([tuple(H+d*1.7),tuple(H+d*2.1)],[.1,.004],mat('#dfe6ee',.2,metal=1),P); tube([tuple(H+d*1.55),tuple(H+d*1.35+V((.1,0,-.3)))],[.1,.02],mat('#c2334a',.8),P)
    return E
def fort(x,y,s=1,w=5,c='#d9b98a'):
    F=empty((x,y,0),0,s); m=mat(c,.9,bump=.5,bscale=6,vary=.12); d=mat('#b48f5c',.9,bump=.4); n=int(w/.55)
    box((0,0,1.0),(w,.6,2.0),m,F,.03); [box((-w/2+.28+i*.55,0,2.18),(.32,.62,.36),m,F,.03) for i in range(n)]
    for s_ in(-1,1): cyl((s_*w/2,0,1.45),.75,2.9,m,F,r2=.66); cyl((s_*w/2,0,3.0),.82,.22,d,F); sph((s_*w/2,0,3.1),(.62,.62,.7),mat('#2f7f8f',.3,coat=.6),F); tube([(s_*w/2,0,3.75),(s_*w/2,0,4.2)],[.05,.01],mat('#e9b949',.2,metal=1),F)
    box((0,-.28,.75),(1.1,.12,1.5),mat('#6b3f1f',.7,bump=.3),F,.05); [box((-.36+i*.24,-.36,.75),(.03,.04,1.4),mat('#3a2417',.7),F,0) for i in range(4)]; return F
def bag(p,s=1,P=None): E=empty(p,0,s,P); blob([((0,0,.2),.26,(0,0,.42),.17)],mat('#c8a56a',.95,bump=.5),E,.04,4); return E
def sticks(P,c=(0,.52,1.5),n=16,L=1.7):
    q=random.Random(4); [tube([(c[0]-L/2+q.uniform(-.12,.12),c[1]+q.uniform(-.2,.2),c[2]+q.uniform(-.2,.2)),(c[0]+L/2+q.uniform(-.12,.12),c[1]+q.uniform(-.2,.2),c[2]+q.uniform(-.2,.2))],q.uniform(.04,.07),mat(('#7a5230','#94683c','#5f3f24')[i%3],.9,bump=.6),P,3) for i in range(n)]
    [tube([(c[0]+x+.0*a,c[1]+.33*math.cos(a),c[2]+.33*math.sin(a)) for a in np.linspace(0,2*pi,18)],.03,mat('#d8c08a',.9),P,3) for x in(-.4,.4)]
def ear(x,y,h,b,m,k=1):  # масақ: b – иілуі
    tube([(x,y,0),(x+b*.15,y,h*.6),(x+b*.7,y,h*.95),(x+b*1.2,y,h*.9)],.03*k,m,None,4); e=empty((x+b*1.2,y,h*.9) if abs(b)>.1 else (x,y,h*1.05),(0,math.copysign(2.5,b) if abs(b)>.1 else 0,0)); e.location.z-=(.12*k if abs(b)>.1 else 0); [sph((s*.08*k+(.0),0,(j-2)*.13*k),(.075*k,.075*k,.1*k),m,e,seg=10) for j in range(5) for s in(-1,1)]; [tube([(0,0,.25*k),(s*.12*k,0,.62*k)],[.012*k,.003],m,e,2) for s in(-1,0,1)]
def ground2(c='#8fb85a',**k): ground(c,**k)
# ── Қобыланды ──
def ae_qob():
    day((.95,0,.8)); land(g=(-9,9,-6,14)); rid((-.2,0,.1),-.7,1.0,'#8e2f2a','#9a9fa8',weapon='spear',dark='#3a3f4a'); yurt((-8.2,22,ground_z(-8.2,22)),.5,1.1); yurt((8.5,24,ground_z(8.5,24)),-.3,1.1); cam((1.1,-13.4,1.9),(.2,0,2.75),48,4)
def ae_qurtqa():
    day(); land(g=(-9,9,-6,14)); horse((-2.5,1.5,0),.35,1.0,coat='#b9bfc6',dark='#4a5058',run=False,tack=False); horse((-1.0,-.1,0),.25,.62,coat='#8d96a3',dark='#343a44',run=False,tack=False,foal=True); human((1.7,-.2,0),-.4,1.05,coat='#b8325a',trim='#f6d27a',kind='girl' if 0 else 'chapan',hair='braids',hat=('#b8325a','#f2eee6',.3),mood='smile',arms=[OPENL,HEART],look=(-.6,-.2)); yurt((6.4,12,ground_z(6.4,12)),-.35,1.05); cam((0,-11.6,2.4),(0,0,1.8),46,4)
def ae_two():
    day((.95,0,.9)); land(g=(-9,9,-6,14)); rid((-2.3,.6,.1),-.5,.88,'#8e2f2a','#9a9fa8',weapon='spear',dark='#3a3f4a'); rid((2.5,1.6,.1),-.5,.84,'#1c6b57','#6a3f26',hat=FELT,beard='#3a2a20',mood='smile'); cam((.6,-14,2.1),(.3,0,2.5),46,5)
def ae_fort():
    day((.95,0,.8)); land(g=(-9,9,-6,9),n=30000); fort(2.2,11.5,1.35,6.4); rid((-2.6,-.2,.55),-.35,.82,'#8e2f2a','#9a9fa8',weapon='spear',dark='#3a3f4a'); q=random.Random(1); [sph((-4.3+q.uniform(-1.2,.6),-.2+q.uniform(-.5,.5),.2+q.uniform(0,.5)),q.uniform(.16,.4),mat('#e9dcc0',.95),seg=12) for _ in range(16)]; cam((.4,-13.4,2.2),(.2,0,2.7),45,6)
def ae_give():
    day(); land(); yurt((-6,11,ground_z(-6,11)),.4,1.05); human((-1.5,0,0),.35,1.12,coat='#8e2f2a',hat=HK,mood='smile',arms=[DNL,((.62,-.25,1.35),(.9,-.6,1.4))],look=(.5,-.1)); elder((1.4,.1,0),-.35,sc=1.0,coat='#7a6a4a',mood='smile',arms=[((-.6,-.25,1.25),(-.75,-.6,1.4)),HEART],look=(-.5,.1)); boy((2.8,.4,0),-.35,OR,sc=.8,mood='laugh',arms=[HEARTL,UP]); [sheep((x,y,0),a,.9) for x,y,a in((-4.3,2.2,.4),(4.6,3.2,2.6),(-3.2,4.6,.1))]; horse((5.0,6.2,0),2.8,.85,coat='#8a4a2a',run=False,tack=False); cam((0,-11.6,2.4),(0,0,1.9),47,4)
def ae_qarlyga():
    world('#4a5a9a','#ffb070',.7); sun((1.05,0,.8),4.6,'#ffd0a0',.03); land(g=(-9,9,-6,14),n=36000); human((1.35,0,0),-.3,1.06,coat='#5a3f9a',trim='#f6d27a',hair='braids',hat=('#5a3f9a','#f2eee6',.3),mood='flat',arms=[HEARTL,HEART],look=(-.6,.1)); human((-1.4,.1,0),.35,1.12,coat='#8e2f2a',hat=HK,mood='flat',arms=[DNL,OPEN],look=(.5,.0)); horse((-4.6,3.4,0),.5,.9,coat='#9a9fa8',dark='#3a3f4a',run=False); fort(4.8,14,1.2,5); cam((0,-11.8,2.3),(0,0,2.0),46,4)
# ── Асанқайғы ──
def asan(p,r,s=1.1,**k): return human(p,r,s,coat=k.pop('coat','#2f6b8f'),trim='#f0c14b',hat=('#f3ead6','#efe9dd',.6),beard='#e9e6e0',age=1,belt='#c9973a',**k)
def ae_asan():
    day(); land(g=(-9,9,-6,14)); R=empty((.4,1.0,0),.12,1.0); c=camel((0,0,0),0,1.25); c.parent=R; asan((-1.9,-.6,0),.35,1.12,mood='talk',arms=[DNL,UP],look=(.4,.3)); water(-60,60,9,15,.1); cam((.3,-11.8,2.4),(.3,0,2.0),46,4)
def ae_places():
    studio('#a9d8ea','#f3fbff','#cfe6ee','#8fc6df')
    for i,(x,k) in enumerate(((-2.9,'mal'),(0,'jemis'),(2.9,'tau'))):
        E=empty((x,.2,0)); cyl((0,0,.22),1.3,.44,mat(('#d9b36a','#7fb84a','#b88a5c')[i],.9,bump=.5),E,r2=1.2)
        if k=='mal': sheep((x-.4,-.1,.44),.3,.8); sheep((x+.5,.5,.44),2.4,.65); cyl((-.0,.7,.9),.5,.95,mat('#c98f5a',.9,bump=.6),E,r2=.32)
        if k=='jemis': tree((x,.4,.42),2.4,.42,n=1800); [sph((x+a,-.25+abs(a)*.4,b),.1,mat('#e8425a',.25,coat=.8),seg=14) for a,b in((-.3,1.2),(.05,1.02),(.32,1.25),(-.1,1.5),(.22,1.52))]
        if k=='tau': [cyl((a,b,.44+h/2),r,h,mat(c,.8,bump=.8,bscale=5),E,r2=.03,n=9) for a,b,r,h,c in((-.3,.3,.75,1.7,'#8d7560'),(.45,.1,.6,1.2,'#a1846a'))]; [sph((x+a,-.6,.55),(.14,.1,.1),mat('#d98a3a',.2,metal=1),seg=8) for a in(-.4,-.1,.25,.5)]
    [plate(x,.95,t,c,2.4,.62,.4,y=-1.35) if 0 else None for x,t,c in()]; cam((0,-10.8,3.4),(0,0,1.25),44)
def ae_dream():
    day(); land(g=(-9,-.4,-7,14),n=22000); w=mat('#4fb3dc',.06,bump=.25,bscale=3,coat=1); mesh([(.6,-9,.1),(4.0,-9,.1),(5.5,30,.1),(1.5,30,.1)],[(0,1,2,3)],w); grass((4.4,9,-7,14),9000,fl=60); [tree((x,y,0),4.8,1,seed=i) for i,(x,y) in enumerate(((6.4,5,),(-6.2,9),(8.6,11)))]; [rock((.6+i*.03) if i%2 else 4.2,-3+i*1.1,.22,i) for i in range(10)]; sheep((-4.0,1.6,0),.3,1.0); sheep((-5.2,3.4,0),2.6,.85)
    B=empty((-4.0,1.55,1.55)); sph((0,0,0),(.16,.1,.1),mat('#8a6a42',.9),B); sph((.14,-.02,.08),.07,mat('#8a6a42',.9),B); tube([(.2,-.02,.08),(.28,-.02,.07)],[.02,.003],mat('#e8a02e',.5),B); asan((-1.4,-.5,0),.35,1.1,mood='smile',arms=[HEARTL,OPEN],look=(.4,0)); cam((.3,-11.2,3.4),(.3,.4,1.6),45,5)
# ── Дулат ──
def ae_dulat():
    tent(); T=mat('#8a4b24',.4,bump=.2,coat=.4); box((0,-.75,.8),(3.4,1.1,.12),T,None,.03); [box((x,-.75,.42),(.12,.9,.7),T,None,.02) for x in(-1.5,1.5)]; human((0,.2,.05),0,1.1,coat='#2f5f4a',trim='#f0c14b',hat=('#1b2230','#1b2230',.2),beard='#4a3a30',mood='smile',arms=[((-.55,-.35,1.2),(-.4,-.8,1.05)),((.55,-.35,1.2),(.4,-.8,1.05))],look=(0,-.6),belt='#c9a24a'); box((0,-.85,.88),(1.5,.75,.02),mat('#f6ecd2',.8),None,0); [box((-.05,-1.1+.13*i,.895),(1.0 if i%2 else 1.15,.03,.005),mat('#5a4632',.8),None,0) for i in range(4)]; tube([(1.1,-.75,.88),(1.1,-.75,1.1)],.13,mat('#2b3350',.2,coat=.8)); tube([(1.1,-.75,1.1),(.95,-.72,1.6),(.8,-.7,1.95)],[.03,.05,.02],mat('#ffffff',.7)); cam((0,-10.0,2.9),(0,0,1.7),47)
def ae_aqtan():
    world('#4a5a9a','#ffb070',.65); sun((1.1,0,.9),4.6,'#ffcc96',.03); land(g=(-9,9,-6,14),n=38000); boy_=human((.9,-.2,0),-.1,.95,coat='#7a6248',trim='#a58a5c',hair='short',mood='sad',arms=[HEARTL,HEART],look=(-.4,-.5),head=(.1,0,0)); yurt((-7.5,17,ground_z(-7.5,17)),.4,1.0,1.5); sheep((3.0,1.0,0),2.7,.7); rock(-2.2,.6,.7,1); rock(-3.1,1.2,.45,2); cam((0,-10.6,2.0),(0,0,1.75),46,4)
def ae_aqtan2():
    day(); land(g=(-9,9,-6,14)); human((-1.55,.1,0),.4,1.12,coat='#2f5f4a',trim='#f0c14b',hat=('#1b2230','#1b2230',.2),beard='#4a3a30',mood='talk',arms=[DNL,((.62,-.2,1.4),(.95,-.5,1.62))],look=(.4,-.4),belt='#c9a24a'); human((1.0,-.2,0),-.35,.92,coat='#7a6248',trim='#a58a5c',hair='short',mood='smile',arms=[HEARTL,HEART],look=(-.4,.5)); horse((4.6,2.8,0),2.8,.95,coat='#b0743c',run=False); yurt((-6.8,13,ground_z(-6.8,13)),.4,1.05); cam((.3,-11.2,2.3),(.3,0,1.95),46,4)
def ae_wish():
    night('#1b2a6b','#6a5bc9','#3a3f8f'); stars(50,6,3.0,5.8,1.8); human((-2.9,-.6,0),.45,1.0,coat='#7a6248',trim='#a58a5c',hair='short',mood='laugh',arms=[HEARTL,OPEN],look=(.6,.5)); blob([((-.2,.6,3.2),.75,(1.8,.6,3.5),1.0),((1.8,.6,3.5),1.0,(3.6,.6,3.1),.75),((.4,.7,2.5),.7,(3.2,.7,2.4),.75)],mat('#ffffff',.9,sss=.2),None,.09,6); [sph((-1.55+.33*i,.2,1.75+.3*i),.1+.05*i,mat('#ffffff',.9)) for i in range(3)]; rid((1.3,-.75,2.05),-.35,.42,'#1f5fbf','#b0743c',weapon='sabre'); cam((.2,-10.8,2.7),(.2,0,2.35),46)
# ── Ыбырай ──
def ae_seit():
    day(); land(False); P=mat('#a5764a',.95,bump=.9,bscale=5,vary=.15); mesh([(-9,-8,.03),(9,-8,.03),(12,16,.03),(-12,16,.03)],[(0,1,2,3)],P); w=mat('#4fb3dc',.06,bump=.25,bscale=3,coat=1); mesh([(1.4,-9,.09),(2.5,-9,.09),(2.0,26,.09),(1.0,26,.09)],[(0,1,2,3)],w); [sph((x,-5+j*.45,.08),(.24,.3,.16),P,seg=10) for j in range(38) for x in(1.25-.01*j,2.6-.015*j)]
    m=mat('#6fae3e',.8); [tube([(x+random.Random(i*31+j).uniform(-.05,.05),y,0),(x+.04,y,.42)],[.03,.006],m,None,2) for i,x in enumerate(np.arange(3.2,8.5,.5)) for j,y in enumerate(np.arange(-1.5,12,.5))]
    p=human((-.1,-.3,0),.25,1.12,coat='#8a5a2c',trim='#e9c07a',hat=FELT,mood='smile',arms=[((-.6,-.25,1.2),(-.1,-.75,1.15)),((.6,-.25,1.3),(.35,-.75,1.45))],fist=(1,1),look=(.4,-.1)); tube([(.55,-1.35,.15),(.05,-1.1,1.4),(-.25,-.95,2.3)],.045,mat('#7a5230',.7)); box((.62,-1.5,.18),(.42,.12,.36),mat('#9aa3ad',.3,metal=1),None,.03,(.3,0,.2))
    human((-2.7,1.0,0),.4,1.0,coat='#6a7a4a',trim='#c9b98a',hat=FELT,mood='smile',arms=[DNL,HEART]); human((-4.4,2.6,0),.4,.95,coat='#7a4a5a',trim='#d9b98a',hat=HK,beard='#4a3a30',mood='smile',arms=[HEARTL,DN]); cam((.3,-11.2,3.2),(.3,0,1.75),46,5)
def ae_plan():
    day(); land(g=(-9,9,-6,14)); human((-.9,-.2,0),.3,1.14,coat='#8a5a2c',trim='#e9c07a',hat=FELT,mood='flat',arms=[HEARTL,((.6,-.2,1.3),(.3,-.55,1.95))],look=(.5,.3)); dots(bubble((1.4,.2,4.0),2.0,.95,'#0e7c86',.3)); [yurt((x,y,ground_z(x,y)),r,s) for x,y,r,s in((-7,12,.4,.9),(-3.4,17,.2,.8),(2,19,0,.75),(6.8,14,-.3,.9))]; w=mat('#4fb3dc',.06,bump=.25,coat=1); mesh([(-60,7.0,.1),(60,6.0,.1),(60,8.4,.1),(-60,9.2,.1)],[(0,1,2,3)],w); cam((0,-11.6,2.6),(.1,0,2.25),46,5)
def ae_atym():
    day(); land(g=(-9,9,-6,14)); p=human((.1,-.2,0),.15,1.14,coat='#8f7a58',trim='#6f5c3e',hat=('#8a7a5a','#6a5a3e',.3),beard='#5a4a3c',mood='smile',arms=[((-.6,-.2,1.35),(-.62,-.45,1.85)),((.6,-.2,1.35),(.62,-.45,1.85))],fist=(1,1),look=(.2,.1)); sticks(empty((.1,-.2,0),.15,1.14),(0,.62,2.05),26,3.3); [tree((x,y,0),5.0,1,seed=i+3) for i,(x,y) in enumerate(((-5.6,5.5),(6.4,8),(-9,13)))]; yurt((4.6,13,ground_z(4.6,13)),-.3,1.05); cam((0,-10.6,2.2),(0,0,1.85),47,4)
def ae_share():
    day(); land(); yurt((-5.6,10,ground_z(-5.6,10)),.4,1.1); human((-1.5,.1,0),.35,1.14,coat='#8f7a58',trim='#6f5c3e',hat=('#8a7a5a','#6a5a3e',.3),beard='#5a4a3c',mood='laugh',arms=[OPENL,((.6,-.25,1.3),(.75,-.7,1.35))],look=(.5,-.1)); box((-.45,-.95,1.55),(.55,.4,.2),mat('#c9812f',.7,bump=.4),None,.09); human((1.0,0,0),-.35,.98,coat='#6a7a4a',trim='#c9b98a',hair='short',mood='smile',arms=[((-.6,-.25,1.2),(-.7,-.65,1.4)),HEART],look=(-.5,.2)); boy((2.3,.3,0),-.35,PK,hair='braids',sc=.82,mood='laugh',arms=[HEARTL,UP]); [bag((-3.4+.5*i,.4+.2*(i%2),0),1.1) for i in range(3)]; cam((0,-11.2,2.3),(0,0,1.85),47,4)
def ae_anton():
    day(); land(g=(-9,-2.6,-7,14),n=16000); P=mat('#d2b387',.95,bump=.5,bscale=8); mesh([(-2.4,-9,.05),(3.2,-9,.05),(1.4,34,.05),(-.2,34,.05)],[(0,1,2,3)],P); grass((3.2,9,-7,14),12000); [tree((x,y,0),5.0,.9,seed=i) for i,(x,y) in enumerate(((-4.6,5),(5.0,6),(-5.4,13),(5.6,14)))]
    human((-1.6,-.1,.05),.35,1.02,coat='#6f6658',trim='#5a5246',hair='short',beard='#6a5a48',mood='sad',arms=[HEARTL,((.6,-.25,1.2),(.85,-.65,1.25))],look=(.5,.2),head=(.06,0,0)); human((1.0,.1,.05),-.35,1.16,coat='#24324f',trim='#d9c9a0',hair='short',mood='talk',arms=[DNL,((.62,-.2,1.4),(.8,-.5,1.75))],look=(-.5,-.1)); H=empty((1.0,.1,.05),-.35,1.16); cyl((0,.05,2.98),.75,.06,mat('#1b2230',.6),H); cyl((0,.05,3.25),.45,.55,mat('#1b2230',.6),H,r2=.42); boy((2.6,.6,.05),-.4,'#7a4a5a',sc=1.0,mood='smile',arms=[HEARTL,DN]); cam((.3,-11.2,2.5),(.3,0,2.0),46,5)
def ae_paper():
    street(); road(3.0,8.4) if 0 else None; B=empty((-.2,-.2,0)); wd=mat('#8a5a2c',.7,bump=.3); [box((0,s*.55,1.0),(2.4,.06,.5),wd,B,.02) for s in(-1,1)]; box((0,0,.78),(2.4,1.1,.08),wd,B,.02); [ (tube([(.0+.62*math.cos(a),s*.72,.62+.62*math.sin(a)) for a in np.linspace(0,2*pi,34)],.06,mat('#5a3a1c',.7),B),[tube([(0,s*.72,.62),(.6*math.cos(a),s*.72,.62+.6*math.sin(a))],.03,wd,B,2) for a in np.linspace(0,2*pi,9)[:-1]]) for s in(-1,1)]; tube([(1.1,-.3,.95),(2.4,-.3,1.0)],.045,wd,B); q=random.Random(3); cs=('#c2334a','#1f6fd0','#f0b429','#e9e2d2','#2f9e63'); [blob([((q.uniform(-.9,.9),q.uniform(-.3,.3),1.2+.12*(i//5)),.2,(q.uniform(-.9,.9),q.uniform(-.3,.3),1.25+.12*(i//5)),.16)],mat(cs[i%5],.95,bump=.5,sheen=.3),B,.05,3) for i in range(14)]
    beast((3.1,-.1,0),0,1.0,'#8f8a86',1.15,1.0,.36,(1.0,1.5),(.24,.17,.18),None,.4,ear=.3,muzzle='#e9e2d8'); human((-2.7,-.4,0),.35,1.1,coat='#24324f',trim='#d9c9a0',hair='short',mood='laugh',arms=[HEARTL,UP],look=(.4,0)); cam((.4,-10.8,2.6),(.4,0,1.7),46)
# ── Ахмет ──
def ae_bidai():
    day(); land(False); mountains(135,45,'#8d93a0',hz=HZ); q=random.Random(2); st=[mat(c,.6,bump=.2) for c in('#e0a93a','#efbf55','#d1952b')]
    for i in range(420): y=q.uniform(3.2,12); x=q.uniform(-1.05,1.05)*(3.4+y*.6); h=q.uniform(1.3,1.7); b=q.uniform(.15,.3); tube([(x,y,0),(x+b*.3,y,h*.7),(x+b,y,h)],.018,st[i%3],None,2,0); sph((x+b*1.3,y,h-.04),(.13,.05,.08),st[i%3],seg=8)
    for x,h,b in((-3.4,2.2,.55),(-2.4,2.5,.6),(-1.3,2.3,.55),(1.35,2.4,-.55),(2.4,2.55,-.6),(3.4,2.2,-.55)): ear(x,.3,h,b,st[0],1.6)
    ear(.1,-.1,3.5,.0,mat('#c9c06a',.7),1.5); cam((0,-10.4,2.5),(0,0,2.1),46,3)
def ae_father():
    day(); land(False); mountains(135,45,'#8d93a0',hz=HZ); q=random.Random(1); st=[mat(c,.6,bump=.2) for c in('#e0a93a','#efbf55','#d1952b')]
    for i in range(850): y=q.uniform(.9,11); x=q.uniform(-1.05,1.05)*(3.4+y*.6); h=q.uniform(1.0,1.45); b=q.uniform(.06,.2); tube([(x,y,0),(x+b*.3,y,h*.6),(x+b,y,h)],.018,st[i%3],None,2,0); sph((x+b*1.2,y-.02,h+.08),(.09,.05,.12),st[i%3],seg=8)
    ear(3.0,.2,2.3,0,mat('#c9c06a',.7),1.2); human((-1.2,-.5,0),.35,1.14,coat='#7a4a2a',trim='#e9c07a',hat=FELT,beard='#4a3a30',mood='talk',arms=[DNL,((.62,-.2,1.4),(1.0,-.5,1.65))],look=(.5,-.2)); human((1.0,-.7,0),-.2,.8,coat='#1f5fbf',hat=HK,mood='surprise',arms=[HEARTL,((.65,-.15,1.5),(.95,-.35,1.9))],look=(.4,.2)); cam((.2,-10.8,2.4),(.2,0,1.75),47,4)
def ae_sower():
    world('#4a5a9a','#ffb070',.7); sun((1.05,0,.8),4.8,'#ffd0a0',.03); land(False); P=mat('#8a5f3c',.95,bump=.9,bscale=5,vary=.15); mesh([(-14,-9,.03),(14,-9,.03),(16,20,.03),(-16,20,.03)],[(0,1,2,3)],P); [tube([(x*.5,-9,.06),(x,18,.06)],.12,mat('#74492b',.95,bump=.6),None,3) for x in range(-12,13,2)]
    human((-1.2,-.2,0),.35,1.14,coat='#2f5f8a',trim='#f0c14b',hair='short',mood='smile',arms=[((-.55,-.35,1.15),(-.25,-.7,1.1)),((.7,-.15,1.45),(1.1,-.4,1.7))],look=(.4,-.1)); bag((-1.45,-1.1,.85),1.0); q=random.Random(5); [sph((.3+t*3.0+q.uniform(-.15,.15),-.9+q.uniform(-.4,.4),2.0+.6*t-1.9*t*t+q.uniform(-.12,.12)),.07,mat('#ffd23f',.3,emit=3),seg=10) for t in np.linspace(0,1,24)]; g=mat('#6fae3e',.7,sss=.1)
    for x,y in((2.0,1.2),(3.4,.6),(4.6,1.6),(3.0,2.6),(5.6,3.0)): tube([(x,y,0),(x+.03,y,.5)],.04,g); [sph((x+s*.17,y,.55),(.17,.05,.09),g,seg=12) for s in(-1,1)]; sph((x,y,.75),.11,mat('#ff8a7a',.4,emit=.8))
    cam((.7,-11,2.6),(.7,0,1.85),46,5)
# ── Қожа ──
QB='#3f6fb0'
def cap(P,c='#8b9098'): m=mat(c,.8,bump=.2); sph((0,.05,2.78),(.62,.62,.34),m,P); box((0,-.62,2.66),(.62,.42,.07),m,P,.03)
def qoja(p,r,s=1.05,hat=True,**k):
    b=boy(p,r,QB,sc=s,**k)
    if hat: cap(empty(p,r,s))
    return b
def ae_qoja():
    studio('#ffd591','#fff8ea','#f3d7a4','#f7c777'); qoja((-1.4,-.3,0),.25,1.18,mood='laugh',arms=[((-.62,-.1,1.25),(-.42,-.4,1.3)),UP],look=(.4,.1)); [book((1.6,-.2,.15+.28*i),c,1.4,1.0,.24,r) for i,(c,r) in enumerate((('#1f6fd0',.05),('#e8425a',-.1),('#2f9e63',.12),('#f0b429',-.04)))]; bell_((1.6,-.2,1.35),.55); cam((0,-10.4,2.5),(0,0,1.9),47)
def bell_(p,s=1): E=empty(p,0,s); m=mat('#f0b429',.18,metal=1); pr=[(.02,1.2),(.32,1.12),(.42,.6),(.55,.2),(.72,0),(.68,-.04)]; n=30; mesh([(a*math.cos(k*2*pi/n),a*math.sin(k*2*pi/n),z) for a,z in pr for k in range(n)],[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(len(pr)-1) for k in range(n)],m,E); tube([(0,0,1.2),(0,0,1.9)],.13,mat('#7a4320',.4,coat=.5),E); sph((0,0,-.08),.13,m,E)
def ae_shop():
    studio('#a7d3b4','#eefaf0','#d9b98a','#9fcbab'); w=WD(); box((1.2,-.1,.6),(4.4,.9,1.2),w,None,.04); [box((1.2,1.3,z),(4.6,.6,.1),w) for z in(1.7,2.75,3.8)]; q=random.Random(2); [box((-.9+.24*i,1.25,z+.38),(.17,.45,.6+.1*(i%3)),mat(q.choice(('#c0392b','#1f5fbf','#e9b949','#2f855a','#6a3d9a')),.6),None,.01) for z in(1.75,2.8) for i in range(18)]; human((2.2,.6,0),-.25,1.08,coat='#8a5fd0',trim='#ffffff',kind='girl',hair='bun' if 0 else 'braids',mood='smile',arms=[OPENL,HEART],look=(-.4,-.3)); [book((.5,-.2,1.28+.17*i),c,.8,.55,.15,r) for i,(c,r) in enumerate((('#1f6fd0',.05),('#e8425a',-.1),('#2f9e63',.1)))]; qoja((-1.6,-.6,0),.35,1.05,mood='smile',arms=[HEARTL,((.62,-.2,1.35),(.95,-.5,1.55))],look=(.5,0)); human((-3.3,.2,0),.35,1.15,coat='#2f9e8f',trim='#ffffff',kind='girl',hair='braids',mood='angry',arms=[HEARTL,((.62,-.2,1.4),(.9,-.5,1.7))],look=(.5,-.2)); cam((-.1,-10.8,2.6),(-.1,0,2.0),46)
def frog(p,s=1,r=0): 
    E=empty(p,r,s); m=mat('#5fae3a',.35,coat=.6,bump=.2); blob([((0,0,.22),.26,(0,-.12,.36),.2)],m,E,.03,5); [ (sph((a*.14,-.22,.58),.1,m,E),sph((a*.14,-.29,.6),.07,mat('#ffffff',.2),E),sph((a*.14,-.35,.6),.035,mat('#0d0705',.1),E,seg=10),tube([(a*.2,.05,.2),(a*.42,-.02,.32),(a*.34,-.22,.03)],[.1,.07,.05],m,E,5)) for a in(-1,1)]; tube([(-.13,-.31,.36),(0,-.36,.32),(.13,-.31,.36)],.014,mat('#23421a',.5),E); return E
def ae_frog():
    classroom('Қазақ тілі'); table(.9,-.7,2.6,1.0,1.0); B=empty((.7,-.75,1.05)); box((0,0,.28),(.95,.42,.55),mat('#7a3d22',.5,coat=.4,bump=.2),B,.08); tube([(-.25,0,.55),(-.2,0,.8),(.2,0,.8),(.25,0,.55)],.035,mat('#5a2a16',.5),B); frog((.9,-1.0,1.95),1.15,-.3); human((2.5,.2,0),-.35,1.12,coat='#2f9e8f',trim='#ffffff',kind='girl',hair='braids',mood='surprise',arms=[((-.66,-.15,1.6),(-.6,-.35,2.1)),UP],look=(-.6,-.2)); qoja((-2.2,-.2,0),.35,1.02,False,mood='surprise',arms=[((-.6,-.2,1.3),(-.35,-.5,1.75)),HEART],look=(.6,0)); cam((.1,-10.8,2.6),(.1,0,2.1),46)
def ae_bell():
    classroom(''); qoja((-1.0,-.2,0),.15,1.1,False,mood='sad',arms=[HEARTL,((.62,-.2,1.35),(.42,-.5,1.85))],look=(.4,.3)); human((2.1,.1,0),-.35,1.14,coat='#e0a03a',trim='#ffffff',kind='girl',hair='braids',mood='smile',arms=[HEARTL,HEART],look=(-.5,0)); bell_((.6,-.7,2.9),.6); [tube([(.6+s*(.55+.18*i),-.7,3.0-.1*i),(.6+s*(.62+.18*i),-.7,3.2),(.6+s*(.55+.18*i),-.7,3.4+.1*i)],.03,mat('#ffd23f',.4,emit=1)) for s in(-1,1) for i in(0,1)]; [sph((-1.35+.06*i,-.95,2.75-.17*i),(.035,.035,.055),mat('#8fd6ff',.05,coat=1),seg=10) for i in range(3)]; cam((.2,-10.6,2.5),(.2,0,2.05),46)
def ae_tree():
    world('#0a1740','#3a568f',.55); sun((.9,0,-.6),1.5,'#a9c4ff',.02); ground('#4f7f4a',hz=('#2b437c',30,240)); grass((-9,9,-6,10),22000,cols=('#3f7a3a','#5b9147','#76a552'),fl=20); q=random.Random(2); m=mat('#ffffff',1,emit=7); [sph((q.uniform(-130,130),190,q.uniform(26,125)),q.uniform(.12,.36),m,seg=6) for _ in range(150)]
    W=mat('#e8dcc4',.9,bump=.2); box((2.6,3.6,2.0),(5.6,3.0,4.0),W,None,.03); mesh([(-.5,1.9,4.0),(5.7,1.9,4.0),(5.7,3.6,5.2),(-.5,3.6,5.2)],[(0,1,2,3)],mat('#8e2f2a',.8),smooth=False); yl=mat('#ffe39a',.5,emit=2.6); [box((x,2.05,2.1),(1.7,.12,1.7),yl,None,.02) for x in(1.2,3.9)]; [box((x,1.96,2.1),(.07,.08,1.7),mat('#ffffff',.6),None,0) for x in(1.2,3.9)]; dk=mat('#6b4a2a',.9); [ (sph((x,1.93,2.15),.24,dk),box((x,1.93,1.6),(.55,.06,.65),dk,None,.1)) for x in(.8,1.65,3.5,4.3)]; point((2.4,-.6,2.0),160,.5,'#ffcf7a')
    cyl((-2.6,.2,2.0),.3,4.0,mat('#7a5a3c',.9,bump=.8,bscale=12),r2=.22); tube([(-2.6,.2,2.2),(-1.7,.0,2.45),(-1.0,-.1,2.55)],[.17,.13,.08],mat('#7a5a3c',.9,bump=.8)); [blob([((-2.6+x,.5,z),r,(-2.6+x*.7,.7,z+.4),r)],mat(c,.9,bump=.8,bscale=8),None,.08,4) for x,z,r,c in((-1.1,4.4,.8,'#3f7a35'),(.9,4.9,.7,'#4d8a3a'),(0,5.1,.9,'#5b9a42'))]; qoja((-1.75,-.25,2.45),.7,.8,mood='surprise',arms=[HEARTL,HEART],look=(.6,0)); area((-3,-8,5),(-1.5,0,3),220,3,'#b8ccff'); cam((.4,-12.4,2.9),(.4,0,2.75),46)
def ae_mirror():
    studio('#c9bfe8','#faf8ff','#ddd3f5','#b7aadf'); F=empty((1.35,.1,2.05),(0,.03,0)); n=48; g=mat('#c79a3a',.25,metal=.9); tube([(1.15*math.cos(a),0,1.55*math.sin(a)) for a in np.linspace(0,2*pi,n)],.1,g,F); cyl((0,.04,0),1.1,.05,mat('#d9ecf7',.12,coat=1),F,rot=(pi/2,0,0)).scale=(1,1.4,1); qoja((1.35,-.12,.65),-.1,.82,False,mood='flat',arms=[HEARTL,HEART]); qoja((-1.5,-.5,0),.35,1.1,mood='laugh',arms=[OPENL,UP],look=(.5,0)); cam((0,-10.6,2.5),(0,0,1.95),47)
# ── Бауыр ──
def ae_bench():
    park(); w=mat('#a8703c',.6,bump=.3,bscale=10,vary=.12); [box((0,1.05,1.25+.35*i),(4.8,.08,.24),w) for i in range(2)]; box((0,.65,.85),(4.8,.65,.1),w); [box((s*2.0,.8,.42),(.12,.6,.85),mat('#3a4048',.4,metal=.8)) for s in(-1,1)]; human((-1.35,-.1,0),.35,1.12,coat='#5b6b8c',trim='#c9d2dc',kind='boy',hair='short',mood='sad',arms=[HEARTL,OPEN],look=(.6,0)); boy((1.4,-.1,0),.25,'#e8425a',sc=1.08,mood='flat',arms=[HEARTL,HEART],look=(.5,-.3)); B=empty((.1,.55,.95)); box((0,0,.16),(1.0,.6,.28),mat('#24324f',.7,sheen=.4,bump=.1),B,.05); box((0,-.02,.32),(.3,.56,.05),mat('#ffffff',.6),B,.01); cam((0,-11,2.4),(0,0,1.95),48,4)
def house(x,y,c='#e9c89a',n=4):
    H=empty((x,y,0)); box((0,0,2.0),(8.5,2.4,4.0),mat(c,.9,bump=.2),H,.03); box((0,0,4.15),(8.9,2.8,.3),mat('#a5452f',.8),H,.02); [box((-3.3+i*2.2,-1.22,z),(1.1,.08,1.0),mat('#8fd0ea',.1,coat=1),H,.02) for i in range(n) for z in(1.3,3.0) if not(z<2 and i==n//2)]; box((1.1,-1.25,.95),(1.2,.1,1.9),mat('#7a4320',.6),H,.02); [box((1.1,-1.5-.3*i,.3-.1*i),(1.8,.35,.2),mat('#cfc6b4',.9),H,.02) for i in range(3)]; return H
def ae_home():
    park(); house(1.2,7.5); human((-1.0,-.2,0),.2,1.14,coat='#5b6b8c',trim='#c9d2dc',kind='boy',hair='short',mood='smile',arms=[DNL,HEART],look=(.4,.2)); E=empty((-1.75,-.45,.62),.2); box((0,0,0),(.8,.22,.55),mat('#5a2a16',.4,coat=.5),E,.04); tube([(-.14,0,.28),(-.12,0,.4),(.12,0,.4),(.14,0,.28)],.03,mat('#3a1a0c',.4),E); [boy((x,y,0),r,c,sc=.8,hair=h,mood='laugh',arms=a) for x,y,r,c,h,a in((2.2,2.0,-.3,GR,'short',[UPL,HEART]),(3.5,2.4,-.3,PK,'braids',[HEARTL,UP]))]; cam((.3,-11.4,2.5),(.3,0,2.2),46,5)
def ae_door():
    park(); house(.8,4.2); boy((1.9,1.8,.35),-.1,'#e8425a',sc=1.0,mood='smile',arms=[HEARTL,UP]); human((-2.0,-.5,0),.75,1.14,coat='#5b6b8c',trim='#c9d2dc',kind='boy',hair='short',mood='sad',arms=[DNL,((.62,-.15,1.45),(.8,-.4,1.9))],look=(.6,.1)); cam((0,-10.8,2.5),(0,0,2.1),47,5)
def ae_box():
    studio('#a9c4ea','#f2f7ff','#c9d6ee','#93b3e2'); tube([(1.7,.2,4.6),(1.7,.2,3.6)],.03,mat('#59616e',.4,metal=.8)); blob([((1.7,.2,3.1),.45,(1.7,.2,1.6),.5)],mat('#c2334a',.35,coat=.6,bump=.1),None,.06,6); b=boy((-.6,-.3,0),.45,'#e8425a',sc=1.12,mood='smile',arms=[((-.5,-.4,1.35),(-.25,-.7,1.7)),((.6,-.35,1.45),(.75,-.95,1.7))],fist=(1,1),look=(.4,.1)); P=empty((-.6,-.3,0),.45,1.12); [sph(b['hands'][i],.25,mat('#1f6fd0',.3,coat=.7),P) for i in(0,1)]; M=empty((-3.1,.2,2.8)); sph((0,0,0),(.2,.2,.9),mat('#f2f5f8',.3,coat=.7),M,rot=(0,1.35,0)); box((0,0,.02),(.35,2.2,.05),mat('#1f6fd0',.3),M,.02); box((-.75,0,.18),(.2,.05,.4),mat('#1f6fd0',.3),M,.02); cam((-.3,-10.6,2.5),(-.3,0,1.95),46)
# ── Анасын сағынған бала ──
def vine(x0,x1,y,z=3.2):
    w=mat('#8a6238',.8,bump=.4); [cyl((x,y,z/2),.07,z,w) for x in np.linspace(x0,x1,4)]; [tube([(x0-.3,y+d,z),(x1+.3,y+d,z)],.05,w) for d in(-.5,0,.5)]; q=random.Random(7)
    for i in range(130): x=q.uniform(x0-.3,x1+.3); sph((x,y+q.uniform(-.7,.7),z+q.uniform(-.12,.28)),(q.uniform(.16,.3),q.uniform(.14,.26),.07),mat(q.choice(('#4f9a3a','#6cb84a','#3f8430')),.7,bump=.3),seg=8)
    for i in range(9): x=x0+(x1-x0)*(i+.5)/9; [sph((x+q.uniform(-.13,.13)*(1-j/5),y-.45+q.uniform(-.08,.08),z-.2-.1*j),.085,mat(('#6a3d9a','#8a5fd0')[i%2],.2,coat=.7,sss=.2),seg=10) for j in range(5) for _ in(0,1)]
def ata(p,r,s=1.12,**k): return human(p,r,s,coat='#8f9db5',trim='#ffffff',kind='boy',hair='short',beard=None if 0 else None,mood=k.pop('mood','smile'),age=1,**k)
def ae_sand():
    day(); land(g=(-9,9,-3,14),n=26000); vine(-4.6,4.6,1.4); S=mat('#ecd29a',.98,bump=.5,bscale=30); blob([((.2,-1.3,-.15),.55,(1.6,-1.2,-.15),.5)],S,None,.06,8); boy((-.6,-.9,0),.35,'#ffffff',sc=.82,mood='laugh',arms=[HEARTL,OPEN],look=(.4,-.4)); cyl((1.9,-1.6,.22),.2,.42,mat('#e8425a',.3,coat=.7),r2=.27); tube([(.25,-1.7,.75),(.55,-1.75,.35)],.035,mat('#1f6fd0',.3)); box((.6,-1.76,.24),(.2,.05,.26),mat('#1f6fd0',.3),None,.03); ata((-3.0,.2,0),.5,look=(.6,-.4),arms=[HEARTL,OPEN]); cam((0,-10.6,2.5),(-.2,0,1.75),47,4)
def cone(p,c,s=1,P=None): E=empty(p,0,s,P); cyl((0,0,0),.02,.5,mat('#d99a4a',.7,bump=.5),E,r2=.17); sph((0,0,.33),.2,mat(c,.5,sss=.2),E); sph((0,0,.55),.14,mat('#fff6ea',.5,sss=.2),E)
def ae_ice():
    street(); a=ata((-1.4,-.1,0),.25,1.18,arms=[DNL,OPEN],look=(.4,-.4)); boy((.9,-.4,0),-.1,'#ffffff',sc=.85,mood='laugh',arms=[UPL,UP],fist=(1,1)); [cone((x,-.75,2.2),c,1.1) for x,c in((.22,'#ff9db5'),(1.6,'#8fd6a8'))]; [cone((2.9+.0*i,-.2,1.0+1.0*i),c,1.4) for i,c in enumerate(()) ]; T=empty((3.4,1.0,0)); box((0,0,.75),(1.7,.9,1.5),mat('#7fc3ea',.3,coat=.7),T,.08); box((0,-.02,1.55),(1.8,1.0,.12),mat('#ffffff',.3,coat=.5),T,.03); cone((0,-.5,.75),'#ffb0c4',1.5,T); cam((.4,-10.4,2.5),(.4,0,1.85),47)
def ae_car():
    street(); road(2.6,8.0); car((2.6,3.4,.05),0,1.25,'#5a7fb8'); boy((-1.5,-.5,0),.4,'#ffffff',sc=.9,mood='sad',arms=[HEARTL,DN],look=(.6,0),head=(.06,0,-.15)); tube([(-.95,-1.0,1.05),(-.85,-1.1,.45)],.035,mat('#1f6fd0',.3)); box((-.83,-1.11,.32),(.22,.05,.28),mat('#1f6fd0',.3),None,.03); human((-3.6,1.2,0),.35,1.08,coat='#7a4a5a',trim='#e9d2b0',hat=KM,hair='short',age=1,mood='smile',arms=[HEARTL,UP]); cam((0,-10.4,2.5),(0,0,1.75),47)
def ae_moon():
    night('#1b2a6b','#6a5bc9','#3a3f8f'); stars(60); boy((-1.7,-.4,0),.35,'#ffffff',sc=.95,mood='smile',arms=[HEARTL,HEART],look=(.5,.5)); blob([((.5,.5,3.0),.8,(2.6,.5,3.2),.95),((.9,.6,2.4),.6,(2.6,.6,2.4),.7)],mat('#ffffff',.9,sss=.2),None,.09,6); [sph((-.75+.3*i,0,2.4+.12*i),.09+.04*i,mat('#ffffff',.9)) for i in range(3)]; human((1.65,-.75,1.75),-.15,.62,coat='#c2475f',trim='#f6d27a',kind='girl',hair='braids',mood='smile',arms=[OPENL,OPEN]); cam((0,-10.4,2.6),(0,0,2.2),47)
# ── Нағыз әже ──
def aje(p,r,s=1.08,**k): return human(p,r,s,coat=k.pop('coat','#5b2a86'),trim='#f0c14b',hat=KM,hair='short',age=1,mood=k.pop('mood','smile'),**k)
def kiim(P):  # кимешектің омырауы
    blob([((-.3,-.28,1.75),.2,(.3,-.28,1.75),.2),((0,-.36,1.5),.24,(0,-.34,1.7),.24)],mat('#ffffff',.85,sheen=.3),P,.05,5)
def ae_aje():
    tent(); aje((.9,.1,.05),-.3,1.12,arms=[OPENL,UP],look=(-.4,-.3)); kiim(empty((.9,.1,.05),-.3,1.12)); boy((-1.2,-.3,.05),.35,PK,hair='braids',sc=.85,mood='laugh',arms=[HEARTL,HEART],look=(.5,.3)); boy((-2.4,.2,.05),.4,VI,hair='braids',sc=.78,mood='surprise',arms=[UPL,HEART],look=(.5,.3)); U=empty((2.6,-.7,.05)); tube([(0,0,.4),(0,0,1.7)],[.03,.045],mat('#8a5a2c',.6),U); cyl((0,0,.5),.3,.12,mat('#8a5a2c',.6),U); sph((0,0,1.05),(.24,.24,.4),mat('#f4efe4',.95,bump=.6,sheen=.4),U); cam((0,-10.4,2.8),(0,0,1.75),46)
def ae_seek():
    studio('#ffc9d6','#fff7fa','#f3c6d2','#f9b6c8'); boy((-2.5,-.4,0),.25,PK,hair='braids',sc=1.0,mood='talk',arms=[HEARTL,UP],look=(.4,.4)); boy((-.9,-.5,0),.15,VI,hair='braids',sc=.88,mood='surprise',arms=[UPL,HEART],look=(.4,.4)); blob([((1.2,.5,3.1),.85,(3.2,.5,3.2),.9),((1.5,.6,2.4),.6,(3.0,.6,2.4),.65)],mat('#ffffff',.9,sss=.2),None,.09,6); [sph((-.1+.3*i,.0,2.3+.12*i),.09+.04*i,mat('#ffffff',.9)) for i in range(3)]; aje((2.2,-.75,1.75),-.15,.62,arms=[OPENL,OPEN]); kiim(empty((2.2,-.75,1.75),-.15,.62)); cam((0,-10.6,2.6),(0,0,2.15),47)
def ae_guest():
    studio('#ffd9a8','#fff8ee','#d9b07a','#f7c98f'); table(0,-.7,4.6,1.2,1.0,'#ffffff'); human((1.7,.3,0),-.2,1.05,coat='#6fb4d8',trim='#ffffff',kind='girl',hat=('#e88aa0','#e88aa0',.12),hair='short',age=1,mood='flat',arms=[HEARTL,HEART],look=(-.4,-.1)); boy((-.4,.2,0),.2,PK,hair='braids',sc=.92,mood='talk',arms=[HEARTL,UP],look=(.5,.2)); boy((-1.9,.2,0),.3,VI,hair='braids',sc=.85,mood='sad',arms=[HEARTL,HEART],look=(.5,.1)); [ (cyl((x,-.95,1.1),.16,.18,mat('#ffffff',.2,coat=1),r2=.2),cyl((x,-.95,1.03),.26,.03,mat(c,.2,coat=1))) for x,c in((-1.4,'#1f6fd0'),(.2,'#e8425a'),(1.6,'#2f9e63'))]; sph((-.6,-.75,1.15),(.4,.3,.12),mat('#ffffff',.2,coat=1)); [sph((-.8+.13*i,-.8+.1*(i%2),1.28),.1,mat('#d98a3a',.6),seg=12) for i in range(5)]; cam((0,-10.4,2.8),(0,0,1.85),46)
# ── Мексика ұлы ──
def ring():
    world('#141a33','#2a3358',.5); area((0,-3,9),(0,0,0),1300,3,'#fff2d8'); area((-6,-8,5),(0,0,1.5),420,3,'#cfe0ff'); area((6,-7,4),(0,0,1.5),220,3,'#ffd0b0'); box((0,1.0,-.1),(9.4,7.0,.2),mat('#d9dee6',.8,bump=.2),None,.03); box((0,1.0,-.6),(9.6,7.2,.8),mat('#1f3f7f',.7),None,.02); [ (cyl((x,4.2,1.1),.13,2.4,mat('#c2334a' if x<0 else '#1f6fd0',.4,coat=.5))) for x in(-4.4,4.4)]; [tube([(-4.4,4.2,z),(4.4,4.2,z)],.05,mat(c,.5)) for z,c in((.75,'#ffffff'),(1.35,'#e8425a'),(1.95,'#ffffff'))]; [tube([(s*4.4,4.2,z),(s*4.7,-3,z)],.05,mat(c,.5)) for s in(-1,1) for z,c in((.75,'#ffffff'),(1.35,'#e8425a'),(1.95,'#ffffff'))]; q=random.Random(6); [sph((-9+i*.82+q.uniform(-.2,.2),6.5+r*1.2,1.7+r*.75+q.uniform(-.1,.1)),.33,mat(q.choice(('#6a5a7a','#4a5a8a','#7a5a4a','#55607a')),.9),seg=12) for r in range(4) for i in range(23)]
def boxer(p,r,s,c,g,**k): b=boy(p,r,c,sc=s,**k); P=empty(p,r,s); [sph(b['hands'][i],.27,mat(g,.3,coat=.7),P) for i in(0,1)]; return b
GA=[((-.5,-.4,1.35),(-.25,-.75,1.75)),((.55,-.4,1.4),(.35,-.8,1.75))]
def ae_ring():
    ring(); boxer((-1.35,-.2,0),.95,1.1,'#c8872e','#c2334a',mood='flat',arms=[((-.5,-.4,1.35),(-.2,-.75,1.7)),((.6,-.35,1.5),(.7,-1.0,1.75))],fist=(1,1)); boxer((1.35,.1,0),-.95,1.2,'#e9edf2','#1f6fd0',mood='angry',arms=GA,fist=(1,1)); cam((0,-10.8,2.5),(0,0,1.9),47,6)
def ae_corner():
    ring(); boxer((-1.0,-.1,0),.2,1.14,'#c8872e','#c2334a',mood='flat',arms=[HEARTL,HEART],fist=(1,1),look=(.4,0)); human((2.0,.2,0),-.4,1.16,coat='#3a3f4a',trim='#c9a24a',kind='boy',hair='short',mood='angry',arms=[HEARTL,((.62,-.2,1.4),(.75,-.6,1.7))],look=(-.5,0)); dots(bubble((1.7,.2,4.15),1.7,.8,'#59616e',.3)); cyl((-3.0,.6,.45),.42,.1,mat('#a8703c',.6)); [cyl((-3.0+a,.6+b,.2),.04,.45,mat('#59616e',.4,metal=.8)) for a in(-.25,.25) for b in(-.2,.2)]; cam((0,-10.8,2.5),(0,0,2.05),47,6)
def ae_win():
    ring(); boxer((0,-.2,0),0,1.2,'#c8872e','#c2334a',mood='smile',arms=[DNL,UP],fist=(1,1)); human((1.75,.1,0),-.3,1.12,coat='#ffffff',trim='#1b2230',kind='boy',hair='short',mood='sad',arms=[DNL,HEART],look=(-.3,-.3)); E=empty((-2.5,1.0,2.4)); box((0,0,0),(1.7,.04,1.0),mat('#ffffff',.7),E,.01); box((-.57,-.03,0),(.57,.02,1.0),mat('#1f8a4c',.7),E,0); box((.57,-.03,0),(.57,.02,1.0),mat('#c2334a',.7),E,0); sph((0,-.05,0),(.13,.02,.13),mat('#8a5a2c',.6),E); cyl((-.9,0,-.7),.035,3.3,mat('#c9973a',.3,metal=1),E); cam((0,-10.6,2.5),(0,0,2.05),47,6)
