"""1-бөлім (тіл) сахналары + ортақ көмекшілер"""
from art3d import *
from b3 import *
def studio(c1='#8fb6e8',c2='#eef5ff',fl='#bcd0ec',wl='#a9c4ea'):
    world(c1,c2,.7); area((-5,-8,7),(0,0,2),900,4,'#fff2e0'); area((6,-6,4),(0,0,2),300,4); box((0,0,-.05),(60,60,.1),mat(fl,.7),None,0); box((0,9,5),(60,.2,20),mat(wl,.9),None,0)
def cube(x,z,t,c,s=1.2,y=0,r=0,tc='#ffffff',ts=.92): E=empty((x,y,z),(0,0,r)); box((0,0,0),(s,s*.9,s),mat(c,.32,coat=.7),E,.12); text(t,s*ts*.85,mat(tc,.45),(0,-s*.47,0),par=E,ext=.04); return E
def plate(x,z,t,c,w=3.4,h=1.1,ts=.6,y=.3,tc='#1b2230',sub=None):
    P=empty((x,y,z)); box((0,.1,0),(w+.25,.22,h+.25),mat(c,.35,coat=.5),P,.1); box((0,-.02,0),(w,.16,h),mat('#ffffff',.4,coat=.4),P,.08); text(t,ts,mat(tc,.4),(0,-.13,.0 if not sub else h*.14),par=P,ext=.012)
    if sub: text(sub,ts*.5,mat(c,.4),(0,-.13,-h*.3),par=P,ext=.004)
    return P
def arrow(a,b,c='#ef7d1a',r=.09,bend=.5):
    a,b=V(a),V(b); m=(a+b)/2+V((0,0,bend)); m2=mat(c,.35,coat=.4); q=[a.lerp(m,t).lerp(m.lerp(b,t),t) for t in np.linspace(0,.88,14)]; tube([tuple(p) for p in q],r,m2,None,3); d=(b-q[-1]).normalized(); tube([tuple(q[-1]),tuple(b)],[r*2.6,.004],m2,None,5,False)
def elder(loc,rot,**k): return human(loc,rot,k.pop('sc',1.08),coat=k.pop('coat','#5b2a86'),trim='#f0c14b',hat=('#f3ead6','#efe9dd',.6),beard='#e9e6e0',age=1,belt='#c9973a',**k)
GR='#1c7f4f'; BL='#2458a8'; PK='#b8325a'; OR='#e0762a'; VI='#6d3fb0'
def s1_lost():
    world('#8fc4ea','#fff1da',.6); sun((.9,0,.5),4,'#ffe9c8'); area((-5,-8,6),(0,0,2),300,4); box((0,0,-.05),(60,60,.1),mat('#cbb08a',.85,bump=.3,bscale=6,vary=.12),None,0); box((0,8.5,5),(40,.2,12),mat('#e7c98f',.9,bump=.2),None,0)
    q=random.Random(4)
    for s,cc in((-1,('#d9423a','#fff3e2')),(1,('#1f7a8c','#fff3e2'))):
        X=s*3.4; [box((X+d,3.4+e_,1.6),(.12,.12,3.2),mat('#8a5a34',.6,bump=.3)) for d in(-1.6,1.6) for e_ in(-.9,.9)]; box((X,2.6,1.0),(3.4,1.1,.14),mat('#a8703c',.6,bump=.3)); box((X,2.6,.5),(3.3,1.0,.9),mat('#b98552',.7,bump=.3))
        for i in range(8): box((X-1.5+.43*i,3.1,3.35),(.43,2.6,.08),mat(cc[i%2],.8),None,.02,(-.25,0,0)); sph((X-1.5+.43*i,1.86,3.0),(.21,.06,.2),mat(cc[i%2],.8),seg=16)
        for i in range(26): sph((X-1.4+.24*(i%13),2.35+.4*(i//13),1.18+.02*(i%3)),.15,mat(q.choice(('#e5322d','#f08a1c','#f2c21f','#5da637')),.35,coat=.4),seg=14)
    boy((-.6,.2,0),.35,PK,hair='braids',sc=.92,mood='talk',arms=[HEARTL,OPEN],look=(.6,.2)); human((1.15,.5,0),-.4,1.06,coat='#0e7c86',trim='#f6d27a',hair='braids',hat=('#f3ead6','#f3ead6',.3),mood='smile',arms=[OPENL,HEART],look=(-.6,-.2)); bubble((-1.35,.1,3.9),2.7,1.0,'#ffffff',.35,t='Анам қайда?',tc=BL,ts=.46); cam((0,-12,2.6),(0,0,2.25),48,4)
def s1_babies():
    world('#f6d5df','#fffaf4',.75); area((-5,-7,7),(0,0,1.4),800,4,'#fff0dc'); area((6,-6,4),(0,0,1.5),320,4,'#ffe3ee'); box((0,0,-.05),(60,60,.1),mat('#e6c39c',.5,bump=.12,vary=.08,coat=.3),None,0); box((0,6,5),(60,.2,20),mat('#f3dbe2',.9),None,0); sk=mat(SKIN,.5,sss=.3); wd=mat('#f8f3ea',.4,coat=.3)
    for x,c,s_ in((-2.5,'#7fb6ea',0),(0,'#f4a6b8',1),(2.5,'#f3cf6b',0)):
        E=empty((x,.2,0)); box((0,0,.75),(2.0,1.3,.16),wd,E); [box((a*.95,0,1.12),(.1,1.3,.9),wd,E) for a in(-1,1)]; [tube([(a,-.62,.8),(a,-.62,1.3)],.035,wd,E,2) for a in np.linspace(-.8,.8,8)]; tube([(-.95,-.62,1.32),(.95,-.62,1.32)],.05,wd,E); [tube([(a*.8,b*.5,.7),(a*.95,b*.55,.04)],.06,wd,E) for a in(-1,1) for b in(-1,1)]
        F=empty((0,.05,1.2),(-.5,0,0),1,E); blob([((-.15,0,-.1),.42,(.35,0,-.15),.36)],mat(c,.95,sheen=.6,bump=.4,bscale=60),F,.05,5); H=empty((-.35,-.2,.42),(-.15,0,.15),.72,F); sph((0,0,0),(.6,.56,.56),sk,H); sph((0,.12,.12),(.62,.56,.56),mat(c,.95,sheen=.6,bump=.3),H); bk=mat('#1a0d08',.15,coat=1)
        for a in(-1,1):
            if s_: sph((a*.22,-.53,.02),(.085,.05,.1),bk,H,seg=16)
            else: tube([(a*.22-.1,-.545,.02),(a*.22,-.57,-.03),(a*.22+.1,-.545,.02)],.018,bk,H,3)
            sph((a*.36,-.45,-.15),(.09,.04,.06),mat('#ee8f86',.7),H,seg=12)
        tube([(-.12,-.545,-.2),(0,-.57,-.27),(.12,-.545,-.2)],.022,mat('#a3423a',.5),H,3); sph((0,-.6,-.06),.055,sk,H,seg=12)
    bubble((0,.3,3.75),2.5,1.0,'#ffffff',.0,t='Айналайын!',tc=PK,ts=.46); cam((0,-10.6,3.6),(0,0,1.85),48,5)
def s1_soft():
    studio('#ffe3ae','#fff6e2','#e7bd7c','#f7dfae')
    for i,t in enumerate('балалар'): cube(-3.0+i*1.0,3.0,t,'#1d63c9' if i<4 else '#5b9bea',.94,.6)
    for i,t in enumerate('үйлер'): cube(-2.0+i*1.0,1.0,t,'#159451' if i<2 else '#5fc48c',.94,.6)
    boy((-4.0,.2,0),.4,BL,mood='laugh',arms=[DNL,UP],look=(.6,.2)); boy((4.0,.2,0),-.4,GR,hair='braids',mood='smile',arms=[UPL,HEART],look=(-.6,.2)); cam((0,-14,2.9),(0,0,2.1),48)
def s1_link():
    studio('#b9a7e6','#f6f1ff','#cfc3ee','#c0b1e8'); plate(-1.7,2.9,'мектеп','#6d3fb0',2.9,1.15,.75); plate(1.75,2.9,'те','#ef7d1a',1.5,1.15,.75); arrow((-.7,-.1,3.65),(1.6,-.1,3.65),'#ef7d1a',.08,.9); text('п',.62,mat('#6d3fb0',.4),(-.35,-.1,4.55)); text('т',.62,mat('#ef7d1a',.4),(1.15,-.1,4.55))
    boy((-2.9,-.6,0),.35,VI,hair='braids',sc=.8,mood='talk',arms=[DNL,OPEN],look=(.5,.4)); boy((2.9,-.6,0),-.35,OR,sc=.8,mood='laugh',arms=[OPENL,DN],look=(-.5,.4)); cam((0,-12.6,2.8),(0,0,2.4),50)
def aul(n=30000): day(); land(n=n); yurt((-6.4,11,ground_z(-6.4,11)),.4,1.05); yurt((6.8,13,ground_z(6.8,13)),-.35,1.05)
def s1_greet():
    aul(); elder((1.0,0,0),-.5,mood='smile',arms=[((-.55,-.35,1.2),(-.62,-.85,1.3)),DN],look=(-.5,-.4)); boy((-1.05,-.15,0),.5,BL,sc=.9,mood='laugh',arms=[DNL,((.55,-.35,1.35),(.6,-.8,1.5))],look=(.6,.4)); bubble((-1.9,.1,3.75),2.9,1.0,'#0e7c86',.5,t='Сәлеметсіз бе?',ts=.4); cam((0,-11.4,2.4),(-.1,0,2.2),48,4)
def s1_bye():
    aul(); horse((2.7,1.0,0),2.7,.95,run=False,tack=True); boy((-1.5,0,0),.35,GR,hair='braids',mood='smile',arms=[DNL,UP],look=(.6,.1)); human((.75,-.2,0),-.3,1.05,coat='#1f5fbf',hat=HK,mood='laugh',arms=[UPL,DN],look=(-.6,0)); bubble((-1.75,.1,4.05),3.0,1.0,'#e07b10',.35,t='Жолыңыз болсын!',ts=.38); cam((0,-12,2.5),(.3,0,2.25),48,4)
def s1_listen():
    classroom('Менің жобам'); boy((0,1.0,0),0,GR,mood='talk',arms=[OPENL,((.68,-.05,1.7),(.95,-.05,2.2))]); 
    for x,c,h,m in((-2.5,BL,'short','smile'),(2.5,PK,'braids','laugh')): boy((x,-.9,0),-x*.22,c,hair=h,sc=.92,mood=m,arms=[HEARTL,HEART],look=(-x*.25,.3))
    cam((0,-11.6,2.6),(0,0,2.25),48)
def s1_sheshen():
    aul(); elder((.9,.1,0),-.35,mood='talk',coat='#8e2f2a',arms=[OPENL,HEART],look=(-.5,-.4)); human((-1.05,-.1,0),.45,.85,coat='#1c7f4f',hat=HK,mood='surprise',arms=[HEARTL,DN],look=(.6,.5)); tube([(2.05,.0,0),(2.0,0,2.2)],.05,mat('#7b4a26',.5,bump=.3)); dots(bubble((-.1,.2,4.15),1.9,.9,'#ffffff',.4),'#8e2f2a'); cam((0,-11.4,2.4),(.1,0,2.2),48,4)
def s1_bata():
    tent(); elder((1.1,.3,.05),-.35,mood='smile',arms=[((-.5,-.4,1.4),(-.32,-.8,1.75)),((.5,-.4,1.4),(.2,-.85,1.75))],look=(-.4,-.4)); human((-.95,0,.05),.4,.86,coat='#1f5fbf',hat=HK,mood='smile',arms=[((-.5,-.4,1.35),(-.2,-.75,1.5)),((.5,-.4,1.35),(.2,-.75,1.5))],look=(.5,.4)); cam((0,-10.8,2.7),(0,0,2.05),46)
