"""2-бөлім: киім, сән, талғам"""
from art3d_s1 import *
from art3d_ad import water
def hat_stand(x,z,kind,c,tr='#e9b949'):
    E=empty((x,.2,z)); tube([(0,0,-.5),(0,0,0)],.09,mat('#8a5a34',.5),E); sph((0,0,-.52),(.38,.38,.06),mat('#8a5a34',.5),E); m=mat(c,.85,sheen=.5,bump=.3); f=mat('#4a2f1c',.95,bump=1,bscale=22,sheen=.5); t=mat(tr,.4,metal=.4)
    if kind=='taqia': mesh([(r*math.cos(a*pi/24),r*math.sin(a*pi/24),z_) for r,z_ in((.52,.05),(.52,.42),(.4,.5),(0,.52)) for a in range(48)],[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(3) for i in range(48)],m,E); tube([(.53*math.cos(a),.53*math.sin(a),.12) for a in np.linspace(0,2*pi,40)],.03,t,E); [tube([(.535*math.cos(b+.1*math.cos(a)),.535*math.sin(b+.1*math.cos(a)),.29+.08*math.sin(a)) for a in np.linspace(0,2*pi,12)],.014,t,E,2) for b in np.linspace(0,2*pi,13)[:-1]]
    if kind=='borik': sph((0,0,.28),(.52,.52,.52),m,E); blob([((.52*math.cos(a),.52*math.sin(a),.14),.16,(.52*math.cos(a+.3),.52*math.sin(a+.3),.14),.16) for a in np.linspace(0,2*pi,22)],f,E,.04,3); tube([(0,0,.75),(.05,0,1.0),(.0,0,1.3)],[.03,.12,.004],mat('#fbf8ee',.9,sheen=.6),E)
    if kind=='tymaq': mesh([(r*math.cos(a*pi/24),r*math.sin(a*pi/24),z_) for r,z_ in((.5,.1),(.46,.5),(.25,.95),(0,1.12)) for a in range(48)],[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(3) for i in range(48)],m,E); blob([((-.5,0,.15),.2,(-.62,0,-.35),.17),((.5,0,.15),.2,(.62,0,-.35),.17),((-.3,-.45,.2),.17,(.3,-.45,.2),.17),((-.3,.42,.1),.2,(.3,.42,-.1),.2)],f,E,.04,4)
    if kind=='saukele':
        mesh([(r*math.cos(a*pi/24),r*math.sin(a*pi/24),z_) for r,z_ in((.5,.05),(.44,.5),(.27,1.2),(.18,1.45),(0,1.5)) for a in range(48)],[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(4) for i in range(48)],m,E)
        for z_,r in((.12,.51),(.5,.455),(.85,.37),(1.2,.29)): tube([(r*math.cos(a),r*math.sin(a),z_) for a in np.linspace(0,2*pi,40)],.028,t,E); [sph((r*1.04*math.cos(a),r*1.04*math.sin(a),z_-.16),.042,mat(('#e33b4e','#ffffff','#35a7c9')[k%3],.2,coat=.6),E,seg=10) for k,a in enumerate(np.linspace(0,2*pi,13)[:-1])]
        for a in np.linspace(-pi*.9,-pi*.1,9): tube([(.51*math.cos(a),.51*math.sin(a),.05),(.53*math.cos(a),.53*math.sin(a),-.22)],.02,t,E,2)
    if kind=='qarqara': hat_stand(x,z,'borik',c); [tube([(x+.05*i,.0,z+.7),(x+.12*i,-.05,z+1.25),(x+.3*i+.05,-.05,z+1.6)],[.02,.09,.004],mat('#5b6672' if i%2 else '#f2f2f2',.8,sheen=.5),None,3) for i in(-1,0,1,2)]
    return E
def shelf(z,w=8): box((0,.35,z),(w,.9,.12),mat('#a8703c',.5,bump=.2,coat=.3))
def s2_hats():
    studio('#e8c9a0','#fff6e6','#c99a62','#ead3ae'); shelf(2.55); shelf(.7)
    for x,k,c in((-2.7,'taqia','#c2334a'),(-.9,'borik','#1f5fbf'),(.9,'tymaq','#2f7a4f'),(2.7,'taqia','#6d3fb0')): hat_stand(x,3.13,k,c)
    for x,k,c in((-2.7,'saukele','#c2334a'),(-.9,'qarqara','#1f7a8c'),(.9,'borik','#8e2f2a'),(2.7,'saukele','#f0e6d2')): hat_stand(x,1.28,k,c)
    cam((0,-10.8,3.0),(0,0,2.6),46)
def s2_shop():
    studio('#a9d8d2','#f2fffb','#c9a373','#b9dfd9'); tube([(-3.4,1.2,3.6),(3.4,1.2,3.6)],.05,mat('#9aa3ad',.25,metal=1)); [tube([(s*3.4,1.2,0),(s*3.4,1.2,3.6)],.06,mat('#9aa3ad',.25,metal=1)) for s in(-1,1)]
    for i,(c,t) in enumerate((('#c2334a','#e9b949'),('#ffffff','#cfd6de'),('#1f5fbf','#e9b949'),('#2b2f3a','#5a6270'),('#2f855a','#e9b949'),('#e9a23b','#fff2d8'))):
        x=-2.7+i*1.08; m=mat(c,.85,sheen=.4,bump=.3); blob([((x-.2,1.2,3.1),.2,(x+.2,1.2,3.1),.2),((x-.17,1.2,2.9),.26,(x-.2,1.2,1.9),.3),((x+.17,1.2,2.9),.26,(x+.2,1.2,1.9),.3),((x-.36,1.2,3.0),.14,(x-.46,1.2,2.1),.11),((x+.36,1.2,3.0),.14,(x+.46,1.2,2.1),.11)],m,None,.05,5); tube([(x,.92,3.15),(x,.9,1.7)],.03,mat(t,.4,metal=.3)); tube([(x,1.2,3.3),(x,1.2,3.6)],.02,mat('#9aa3ad',.25,metal=1))
    boy((-1.1,-.6,0),.25,OR,mood='surprise',arms=[DNL,HEART],look=(.3,.5)); human((1.1,-.6,0),-.3,1.05,coat='#0e7c86',trim='#f6d27a',hair='braids',mood='smile',arms=[OPENL,UP],look=(-.5,0)); cam((0,-12,2.7),(0,0,2.25),49)
def s2_modern():
    studio('#c9b8f0','#fbf7ff','#b9a5e2','#d2c5f3')
    for x,c in((-2.9,'#ffb020'),(0,'#ff6b8a'),(2.9,'#2fb7a3')): E=empty((x,2.2,2.3)); box((0,0,0),(2.4,.12,4.0),mat(c,.5,coat=.3),E,.2)
    boy((-1.9,0,0),.15,OR,mood='laugh',arms=[UPL,DN]); boy((0,-.2,0),0,PK,hair='braids',mood='smile',arms=[((-.7,-.1,1.25),(-.38,-.35,1.1)),OPEN]); boy((1.9,0,0),-.15,GR,mood='smile',arms=[DNL,((.7,-.1,1.25),(.38,-.35,1.1))]); cam((0,-11.4,2.4),(0,0,2.1),48)
def nat(x,y,r,c,k='m',**a):
    return human((x,y,a.pop('z',0)),r,a.pop('sc',1),coat=c,trim='#f0c14b',hat=HK if k=='m' else ('#c22f63','#f2eee6',.32),hair='short' if k=='m' else 'braids',**a)
def s2_national():
    aul(); nat(-1.9,.1,.15,'#1f5fbf',mood='smile',arms=[UPL,DN]); nat(-.65,-.1,.05,'#c22f63','f',mood='laugh',arms=[HEARTL,OPEN]); elder((.75,.1,0),-.05,sc=1.02,mood='smile',arms=[DNL,HEART]); nat(2.05,.1,-.15,'#0e7c86','f',mood='smile',arms=[OPENL,UP]); cam((0,-11.6,2.4),(0,0,2.1),48,4)
def s2_qarqara():
    day(); land(); water(-60,60,6,40)
    P=empty((-1.5,.2,0),.5,1.15); g=mat('#7f8d9b',.7,sheen=.4,bump=.3); d=mat('#1d222b',.6); w=mat('#f7f5ef',.7)
    blob([((-.35,0,1.75),.42,(.35,0,1.85),.38),((-.5,0,1.75),.34,(-.95,0,1.45),.14)],g,P,.05,5); tube([(.55,0,2.0),(.85,0,2.5),(.7,0,3.0),(.78,0,3.3)],[.2,.13,.1,.11],g,P); sph((.85,0,3.4),(.2,.17,.17),d,P); tube([(1.0,0,3.38),(1.5,0,3.28)],[.07,.008],mat('#d6b25a',.4),P); [sph((.93,s*.15,3.44),.035,mat('#e33b2e',.2,coat=1),P,seg=10) for s in(-1,1)]
    [tube([(.78,0,3.5),(.45-.1*i,.05*i,3.85-.08*i)],[.03,.004],mat('#e9c766',.5),P,3) for i in range(5)]; [tube([(s,s*.4,1.5),(s+.05,s*.4,.75),(s,s*.4,0)],.04,d,P) for s in(-.12,.16)]; [tube([(-.6,.03*i,1.7),(-1.1-.06*i,.05*i,1.3),(-1.25-.08*i,.05*i,.95)],[.14,.12,.01],mat('#46505c',.7),P,3) for i in(-2,0,2)]
    nat(1.35,-.1,-.35,'#c22f63','f',mood='smile',arms=[OPENL,HEART],look=(-.6,.4)); H=(1.35,-.12,3.25); [tube([(1.35+.05*i,-.25,3.05),(1.35+.14*i,-.25,3.55),(1.35+.3*i,-.2,3.95)],[.02,.1,.004],mat('#59646f' if i%2 else '#f2f2f2',.8,sheen=.5),None,3) for i in(-1,0,1)]; cam((0,-11.6,2.6),(0,0,2.25),48,4)
def s2_ad():
    studio('#ffd08a','#fff8ea','#e0a868','#ffdca6'); B=empty((0,1.2,2.75)); box((0,.1,0),(5.6,.2,3.3),mat('#8e2f2a',.4,coat=.4),B,.12); box((0,-.02,0),(5.3,.15,3.0),mat('#fff9ee',.5),B,.08); text('ЖЫЛЫ ШАПАН',.62,mat('#c2334a',.4),(0,-.12,.85),par=B,ext=.02); text('Киіп көріңіз!',.42,mat('#0e7c86',.4),(.95,-.12,.1),par=B,ext=.012); text('Сағат 10–18',.32,mat('#5a3a08',.5),(.95,-.12,-.6),par=B,ext=.01)
    m=mat('#1f5fbf',.85,sheen=.4,bump=.3); x=-1.6; blob([((x-.17,-.2,.35),.2,(x+.17,-.2,.35),.2),((x-.15,-.2,.2),.24,(x-.22,-.2,-1.0),.3),((x+.15,-.2,.2),.24,(x+.22,-.2,-1.0),.3),((x-.35,-.2,.25),.14,(x-.6,-.25,-.6),.12),((x+.35,-.2,.25),.14,(x+.6,-.25,-.6),.12)],m,B,.05,5); tube([(x,-.5,.35),(x,-.52,-1.2)],.04,mat('#e9b949',.4,metal=.3),B)
    boy((-3.2,-.3,0),.3,GR,mood='talk',arms=[DNL,UP],look=(.6,.3)); boy((3.2,-.3,0),-.3,PK,hair='braids',mood='laugh',arms=[OPENL,HEART],look=(-.6,.3)); cam((0,-12.6,2.7),(0,0,2.35),48)
def s2_scarf():
    tent(); human((-1.0,-.1,.05),.35,.95,coat='#0e7c86',trim='#f6d27a',hair='braids',hat=('#f3ead6','#f3ead6',.25),mood='smile',arms=[HEARTL,HEART],look=(.5,.2)); human((1.15,.0,.05),-.35,1.05,coat='#8e5a2a',hat=('#2b2f3a','#2b2f3a',.2),beard='#7a7268',mood='smile',arms=[((-.6,-.35,1.4),(-.55,-.85,1.6)),((.6,-.35,1.4),(.55,-.85,1.6))],look=(-.5,.1))
    n=26; vs=[]; 
    for j in range(n+1):
        for i in range(n+1): u,v=i/n,j/n; vs.append((.42+1.35*u,-1.05+.12*math.sin(u*9+v*3),1.72-1.25*v+.12*math.sin(u*pi)*-1+.05*math.sin(u*14)))
    mod(mesh(vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],mat('#d6304f',.3,sheen=1,vary=.1)),'SOLIDIFY',thickness=.02); cam((0,-10.8,2.7),(0,0,2.0),47)
def s2_show():
    world('#2a1e52','#5d4aa0',.5); area((-4,-8,7),(0,0,2),700,3,'#ffe6cc'); area((5,-6,5),(0,0,2),300,3,'#b9c8ff'); box((0,0,-.05),(60,60,.1),mat('#2f2659',.4,coat=.4),None,0); box((0,-1,.12),(7.6,6,.3),mat('#f0e8ff',.25,coat=.8),None,.08); box((0,6,5),(60,.2,20),mat('#4a3a8a',.9),None,0)
    for i in range(9): sph((-3.6+.9*i,-3.9,.3),.08,mat('#ffe28a',.4,emit=4),seg=12)
    for x,c in((-3,'#ff6b8a'),(0,'#ffd36b'),(3,'#5fd4ff')): point((x,3.8,3.5),260,.4,c)
    text('МЕКТЕП СӘНІ',.95,mat('#ffd36b',.4,emit=.9),(0,3.6,4.15)); nat(-1.8,-.4,.15,'#1f5fbf',mood='smile',sc=.95,arms=[UPL,DN]).location.z=.27; nat(1.8,-.4,-.15,'#c22f63','f',mood='laugh',sc=.95,arms=[DNL,UP]).location.z=.27; p=boy((0,-.8,.27),0,GR,hair='braids',mood='smile',arms=[((-.7,-.1,1.25),(-.38,-.35,1.1)),OPEN]); cam((0,-12,2.8),(0,0,2.45),47)
def s2_horsegift():
    day((.95,0,.9)); land(); mountains(60,16,'#8a7f6a',hz=('#bcd9ee',30,400),seed=6,snowline=3); horse((2.2,1.0,0),.3,1.0,coat='#8d99a8',dark='#2e343d',run=False,tack=True); human((-2.5,0,0),.35,1,coat='#8a6a42',hat=FELT,mood='surprise',arms=[OPENL,HEART],look=(.6,.1)); human((-.65,-.4,0),-.45,1.04,coat='#7a1f2b',trim='#f0c14b',hat=HK,beard='#3a2a20',mood='smile',arms=[OPENL,((.68,.1,1.45),(1.0,.25,1.7))],look=(-.6,0)); cam((0,-11.8,2.5),(0,0,2.2),47,4)
