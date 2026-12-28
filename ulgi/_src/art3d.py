"""python art3d.py <сахна> <шығыс.png> [ені] [spp]"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b3 import *
HK=('#8e2320','#3a2417',.42)
def rider(loc,rot,sc,weapon='sabre',**k):
    E=empty(loc,rot,sc); h=horse((0,0,0)); h.parent=E
    P=human((-.18,0,1.62),pi/2,1,coat='#1f5fbf',hat=HK,hair='short',ride=True,arms=[((-.55,-.35,1.35),(-.2,-.78,1.3)),((.68,-.05,1.85),(.72,-.2,2.5))],fist=(1,1),head=k.get('head',(0,0,-.7)),mood=k.get('mood','laugh')); P.parent=E
    H=P['hands'][1]; (sabre if weapon=='sabre' else club)(P,H,(.35,.25,1)); return E
HZ=('#bcd9ee',70,480)
FELT=('#2d2a55','#3a2417',.42)
def day(sr=(1.0,0,.7),e=4.6): world('#2f7fd8','#cfe6f5',.55); sun(sr,e)
def land(mt=True,g=(-9,9,-7,14),n=42000,**k):
    ground(hz=('#bcd9ee',45,420)); grass(g,n,**k)
    if mt: mountains(135,58,'#5f7898',hz=HZ); mountains(80,17,'#5d9150',hz=('#bcd9ee',30,420),seed=9,snowline=3)
    cloud((-40,150,66),9,1); cloud((42,150,76),11,2); cloud((3,155,92),7,3)
def boy(loc,rot,col,hair='short',**k): return human(loc,rot,k.pop('sc',1),coat=col,trim='#e9b949',kind='girl' if hair=='braids' else 'boy',hair=hair,**k)
UP=((.72,-.12,1.75),(.78,-.28,2.3)); UPL=((-.72,-.12,1.75),(-.78,-.28,2.3))
DN=((.6,-.05,1.2),(.58,-.22,.86)); DNL=((-.6,-.05,1.2),(-.58,-.22,.86))
OPEN=((.62,-.2,1.25),(.75,-.62,1.42)); OPENL=((-.62,-.2,1.25),(-.75,-.62,1.42))
HEART=((.6,-.2,1.2),(.18,-.58,1.38)); HEARTL=((-.6,-.2,1.2),(-.18,-.58,1.38))
def ad_cover():
    day(); land(); rider((-.1,0,.2),-.75,1); yurt((-8.5,24,ground_z(-8.5,24)),.5,1.1); yurt((8.5,26,ground_z(8.5,26)),-.3,1.1); cam((1.2,-13.2,1.9),(.15,0,2.75),50,3.5)
def ad_ask():
    world('#0a1740','#3a568f',.5); sun((.9,0,-.6),1.3,'#a9c4ff',.02); ground('#4f7f4a',hz=('#2b437c',30,240)); grass((-9,9,-6,13),36000,cols=('#3f7a3a','#5b9147','#76a552'),fl=60); mountains(135,55,'#4d6391',hz=('#33508c',60,420))
    sph((26,140,66),6.5,mat('#fff6d8',1,emit=5)); q=random.Random(2); m=mat('#ffffff',1,emit=7)
    for i in range(170): x,z=q.uniform(-130,130),q.uniform(26,125); sph((x,190,z),q.uniform(.12,.36),m,seg=6)
    yurt((-6.3,9.5,ground_z(-6.3,9.5)),.45,1.05,3); point((-4.9,5.8,1.3),160,.5,'#ff9a3c')
    horse((3.6,6.0,0),2.75,1.0,coat='#4a3428',dark='#120c0a',run=False,tack=False); f=horse((2.3,2.6,.1),2.75,.66,coat='#d29a55',dark='#5a3a20',run=False,tack=False,tail='#ffbe32',foal=True); point((3.4,1.6,1.7),110,.25); point((0,-2.6,2.4),130,.6,'#ffb27a')
    for k,c in((-1,'#2f855a'),(1,'#b7791f')):
        human((k*2.95,-.2-.25*k,.5),(-1.36,0,k*pi/2),1,coat=c,hat=FELT if k<0 else HK,mood='sleep',head=(.12,0,-.95*k),arms=[HEARTL,HEART]); blob([((k*.72,-.55-.25*k,.16),.26,(k*.72,.35-.25*k,.16),.26)],mat('#a92a22',.8,sheen=.4,bump=.2),None,.05,5)
    for i,(x,z) in enumerate(((-.5,1.75),(-.25,2.3),(.15,2.95))): text('Z',.42+.17*i,mat('#ffffff',.4,emit=.8),(x,-.6,z),(pi/2,-.2,0),ext=.02)
    for i in range(5): a=i*pi/2.5; tube([(-3.9+.4*math.cos(a),-1.9+.4*math.sin(a),.08),(-3.9,-1.9,.35)],.07,mat('#4a2c1a',.9),None)
    for i in range(16): q2=random.Random(i); x,y=-3.9+q2.gauss(0,.13),-1.9+q2.gauss(0,.13); tube([(x,y,.15),(x+q2.uniform(-.1,.1),y,.45),(x+q2.uniform(-.12,.12),y,.7+q2.random()*.35)],[.09,.07,.004],mat(q2.choice(('#ff3a00','#ff7a00')),.9,emit=.55),None,3)
    point((-3.6,-1.6,1.5),150,.3,'#ff8a35'); area((1,-9,6),(0,0,.6),260,3,'#b8ccff'); cam((0,-11.8,3.6),(0,0,1.0),44)
def ad_sonsL():
    world('#101c48','#40588f',.6); sun((.95,0,-.5),1.6,'#a9c4ff'); area((-3,-5,4),(0,0,2),180,2,'#ffb070'); ground('#4f7f4a',hz=('#2b437c',20,200)); grass((-5,5,-5,9),24000,cols=('#3f7a3a','#5b9147','#76a552'),fl=20); yurt((-2.6,8,ground_z(-2.6,8)),.3,1,2.5); mountains(135,50,'#4d6391',hz=('#33508c',60,420))
    human((-.68,.25,0),.2,1,coat='#2f855a',hat=FELT,mood='sleep',head=(.1,.42,-.1)); human((.68,0,0),-.2,1,coat='#b7791f',hat=HK,mood='sleep',head=(.1,-.42,.1))
    for i,(x,z) in enumerate(((.0,3.45),(.28,3.85),(.68,4.35))): text('Z',.34+.14*i,mat('#ffffff',.4,emit=1.1),(x,-.5,z),(pi/2,-.2,0))
    cam((0,-10.6,2.3),(0,0,2.0),58); bpy.context.scene.camera.data.shift_x=-.13
def ad_sonsR():
    day(); land(g=(-5,5,-6,12),n=30000); p=human((0,0,0),.05,1.12,coat='#1f5fbf',hat=HK,mood='laugh',arms=[((-.66,0,1.25),(-.44,-.3,1.12)),UP],fist=(1,1)); goldtail(p,p['hands'][1],(.1,.05,1)); cam((0,-10.6,2.3),(0.1,0,2.2),58); bpy.context.scene.camera.data.shift_x=.13
def tent():
    world('#6a4a3a','#8a5a44',.35); area((0,-1,9),(0,0,0),700,3,'#ffe2b0'); area((-5,-8,5),(0,0,1.6),420,3,'#ffd9b0'); area((6,-6,3.5),(0,0,1.6),160,3,'#ffc8a0')
    wd=mat('#8c3b22',.5,bump=.3,bscale=14); W=49; vs=[]; f=lambda a,z,r=7.2:(r*math.sin(a),2.2-(-r*math.cos(a))-r*.35,z); A=lambda i:-1.5+3*i/48
    mesh([f(A(i),z,7.4) for z in(0,9) for i in range(W)],[(i,i+1,W+i+1,W+i) for i in range(48)],mat('#7a231d',.95,bump=.4,bscale=9,vary=.12,sheen=.4))
    for i in range(0,49):
        for s in(-1,1): tube([f(A(i)+s*t*.36,.1+3.6*t) for t in(0,.5,1)],.035,wd,None,3)
    for z,w,c in((3.95,.3,'#e9b949'),(4.4,.42,'#1f4f8f'),(4.85,.3,'#e9b949')):
        o=mesh([f(A(i),z+d,7.1) for d in(-w/2,w/2) for i in range(W)],[(i,i+1,W+i+1,W+i) for i in range(48)],mat(c,.7,bump=.3,bscale=40)); mod(o,'SOLIDIFY',thickness=.05)
    for i in range(1,48,3): x,y,z=f(A(i),4.4,6.95); [tube([(x+s*(.13+.12*math.cos(a)*(1-a/9)),y,z+.12*math.sin(a)*(1-a/9)) for a in np.linspace(0,7,16)],.022,mat('#f3d27a',.5),None,2) for s in(-1,1)]
    for i in range(0,49,4): x,y,z=f(A(i),5,7); tube([(x,y,z),(x*.75,y*.75,6.6),(x*.35,y*.4,7.8)],.06,wd,None,3)
    box((0,0,-.05),(16,14,.1),mat('#b98b52',.9,bump=.4)); box((0,-.3,.02),(7.6,6.4,.06),mat('#9e2a24',.95,bump=.6,bscale=60,sheen=.4)); 
    for w,h,c in((7.1,5.9,'#e9b949'),(6.8,5.6,'#23406f'),(5.9,4.7,'#e9b949'),(5.7,4.5,'#9e2a24')): box((0,-.3,.03+.006*(8-w)),(w,h,.06),mat(c,.95,bump=.6,bscale=60,sheen=.4),None,0)
    for x in(-2.2,0,2.2):
        for s in(-1,1): tube([(x+s*(.28+.24*math.cos(a)*(1-a/9)),-1.9+.24*math.sin(a)*(1-a/9),.085) for a in np.linspace(0,7,18)],.03,mat('#f3d27a',.8),None,2)
    for s in(-1,1): E=empty((s*3.1,1.6,0)); tube([(0,0,0),(0,0,2.3)],.05,mat('#c9973a',.3,metal=1),E); mesh([(r*math.cos(a*pi/12),r*math.sin(a*pi/12),z) for r,z in((.05,2.2),(.32,2.42),(.3,2.45)) for a in range(24)],[(j*24+i,j*24+(i+1)%24,(j+1)*24+(i+1)%24,(j+1)*24+i) for j in(0,1) for i in range(24)],mat('#c9973a',.3,metal=1),E); tube([(0,0,2.4),(.03,0,2.65),(0,0,2.95)],[.12,.1,.004],mat('#ffb02e',.5,emit=7),E); point((s*3.1,1.2,2.9),90,.25,'#ff9a45')
def ad_khan():
    tent(); g=mat('#d9a53a',.3,metal=1); vv=mat('#6a1a2a',.8,sheen=.6,bump=.2); box((0,1.7,.25),(3.0,1.9,.5),mat('#23406f',.9,sheen=.4)); box((0,1.45,.95),(1.75,1.0,.9),vv); box((0,2.05,2.1),(1.9,.28,3.2),vv,None,.12); 
    for s in(-1,1): tube([(s*.98,2.0,.5),(s*.98,2.0,3.5),(s*.98,2.0,3.75)],[.09,.09,.09],g); sph((s*.98,2,3.9),.17,g); tube([(s*.95,2,1.75),(s*.98,1.1,1.75),(s*.98,.95,1.6)],.1,g)
    tube([(-.98,2,3.65),(-.5,2,3.95),(0,2,4.3),(.5,2,3.95),(.98,2,3.65)],.08,g)
    human((0,1.0,.45),0,1.12,coat='#5b2a86',trim='#f0c14b',hat=('#f3ead6','#efe9dd',.6),beard='#e9e6e0',mood='flat',age=1,belt='#c9973a',arms=[((-.62,-.12,1.25),(-.62,-.5,1.2)),((.62,-.12,1.25),(.62,-.5,1.2))],look=(.6,-.3))
    human((-1.95,-.35,.05),.5,.9,coat='#2f855a',hat=FELT,mood='sad',head=(.15,0,.1),look=(.3,-.6)); human((-2.95,.35,.05),.6,.9,coat='#b7791f',hat=HK,mood='sad',head=(.15,0,.1),look=(.3,-.6))
    p=human((1.75,-.6,.05),-.45,.95,coat='#1f5fbf',hat=HK,mood='talk',arms=[HEARTL,((.66,-.2,1.62),(.66,-.5,2.1))],fist=(0,1),look=(-.4,.3)); goldtail(p,p['hands'][1],(.15,.05,1)); cam((0,-11.2,2.9),(-.05,0,2.15),44)
def giant(loc,rot,sc):
    P=empty(loc,rot,sc); sk=mat('#6f9a4a',.6,sss=.15,bump=.7,bscale=12,vary=.16); fr=mat('#6b4a2e',.95,bump=1,bscale=16,sheen=.4); hn=mat('#e8dcc0',.35); wh=mat('#fbf6dc',.15,coat=1); bk=mat('#120604',.1,coat=1); mo=mat('#4a1014',.5)
    pr=[((0,0,2.1),1.35,(0,0,3.4),1.45)]
    for s in(-1,1): pr+=[((s*.75,0,1.6),.62,(s*.85,-.1,.4),.5),((s*.85,-.1,.3),.42,(s*.95,-.6,.22),.36),((s*1.3,0,3.9),.62,(s*2.2,-.4,3.0),.46),((s*2.2,-.4,3.0),.45,(s*1.95,-1.35,2.7),.36),((s*1.95,-1.4,2.7),.42,(s*1.95,-1.65,2.75),.36)]
    hs=[]; 
    for i in range(7):
        a=(i-3)*.47; R1=2.75+(.5 if i%2 else 0); c=V((R1*math.sin(a)*1.15,-.35-(.45 if i%2==0 else 0),3.9+R1*math.cos(a)*.95)); hs.append((c,a)); pr.append(((math.sin(a)*1.0,0,4.1+.3*math.cos(a)),.4,tuple(c),.33))
    blob(pr,sk,P,.09,7); o=blob([((0,0,1.75),1.4,(0,0,2.25),1.46)],fr,P,.09,3)
    for i in range(26): a=2*pi*i/26; tube([(1.42*math.sin(a),-1.42*math.cos(a),1.7),(1.5*math.sin(a),-1.5*math.cos(a),1.1),(1.45*math.sin(a+.07),-1.45*math.cos(a+.07),.72)],[.2,.17,.01],fr,P,3)
    for i,(c,a) in enumerate(hs):
        H=empty(c,(0,a*.55,0),.98,P); blob([((0,0,.05),.56,(0,-.02,.12),.54),((0,-.16,-.22),.45,(0,-.2,-.28),.42),((-.5,0,.1),.12,(-.72,.05,.25),.05),((.5,0,.1),.12,(.72,.05,.25),.05),((0,-.5,0),.12,(0,-.6,-.06),.13)],sk,H,.055,5)
        for s in(-1,1):
            sph((s*.21,-.43,.15),.14,wh,H,seg=20); sph((s*.19,-.55,.13),(.065,.03,.075),bk,H,seg=16); tube([(s*.06,-.6,.22),(s*.22,-.57,.32),(s*.38,-.45,.4)],[.06,.07,.02],mat('#2c1d12',.8),H,4); tube([(s*.3,-.05,.5),(s*.42,-.08,.78),(s*.3,-.12,1.02)],[.12,.08,.004],hn,H,5)
        sph((0,-.53,-.32),(.27,.1,.13),mo,H); 
        for s in(-.17,-.06,.06,.17): sph((s,-.61,-.25),(.045,.03,.05),hn,H,seg=10)
        for s in(-1,1): tube([(s*.17,-.6,-.42),(s*.18,-.64,-.3),(s*.19,-.63,-.14)],[.05,.045,.004],hn,H,4)
    return P
def ad_giant():
    world('#4a5a9a','#ffb070',.6); sun((1.12,0,1.0),5,'#ffc48a',.03); area((-5,-9,5),(0,0,2.5),500,4,'#ffd8b0'); hz=('#f6b98a',30,330); ground('#b58a4c',hz=hz); grass((-9,9,-7,14),26000,cols=('#a98a3e','#c4a04c','#8f8a3a'),fl=40); mountains(135,58,'#7a5f6c',snow='#ffe3cc',hz=('#f3ad84',60,420),seed=4); mountains(70,14,'#a07048',hz=hz,seed=2,snowline=3); cloud((-35,150,60),10,1,'#ffd9b8'); cloud((36,150,78),12,2,'#ffd9b8')
    giant((2.0,3.6,0),-.25,.92); rider((-2.0,-.6,.15),-.35,.74,'club',mood='angry',head=(0,0,-.35))
    for i in range(12): q=random.Random(i); x,y=q.uniform(-7,7),q.uniform(-3,8); sph((x,y,.05),(q.uniform(.15,.5),q.uniform(.15,.4),q.uniform(.12,.3)),mat('#8b7466',.9,bump=1,bscale=6,vary=.2),seg=12)
    cam((-.2,-13.6,2.0),(.1,0,3.15),42)
def ad_free():
    day(); land(); yurt((-5.8,10,ground_z(-5.8,10)),.4,1.05); yurt((6.2,12,ground_z(6.2,12)),-.35,1.05)
    human((0,0,0),0,1.08,coat='#1f5fbf',hat=HK,mood='laugh',arms=[OPENL,UP]); human((-1.62,.25,0),.2,1,coat='#8e2f2a',hat=('#f3ead6','#3a2417',.45),beard='#5a5048',mood='smile',arms=[DNL,OPEN]); human((1.62,.2,0),-.2,.95,coat='#c22f63',trim='#f6d27a',hair='braids',hat=('#c22f63','#f2eee6',.3),mood='laugh',arms=[HEARTL,((.7,-.12,1.65),(.72,-.28,2.18))])
    horse((-4.4,4.5,0),.4,.8,coat='#8a4a2a',run=False,tack=False); horse((4.7,5.5,0),2.7,.8,coat='#d8c4a0',dark='#6a5a4a',run=False,tack=False); cam((0,-12,2.4),(0,0,2.15),48,4)
def ad_flower():
    classroom(''); boy((-.95,.1,0),.35,'#2458a8',mood='sad',arms=[HEARTL,DN],look=(.3,-.6),head=(.12,0,0)); boy((1.15,.2,0),-.35,'#b8325a',hair='braids',mood='surprise',arms=[DNL,HEART],look=(-.6,-.3)); box((.05,-1.15,.72),(1.5,.75,.1),mat('#d9a86a',.45,bump=.15,coat=.3)); [tube([(.05+s*.62,-1.15+t*.28,0),(.05+s*.62,-1.15+t*.28,.7)],.035,mat('#6b7280',.3,metal=1)) for s in(-1,1) for t in(-1,1)]; flowerpot((-.12,-1.1,.77),True,1); E=empty((0,0,0)); flower(E,(.42,-1.3,.84),(1,-.25,.12)); cam((0,-10.6,2.5),(0,0,1.95),50)
def classroom(t='Қош келдің!'):
    world('#cfe0f2','#ffffff',.35); area((-7,-3,5.5),(0,0,1.4),900,3,'#fff0d6'); area((4,-9,6),(0,0,1.5),420,4); wl=mat('#e9dfc8',.9,bump=.15); wd=mat('#b9824c',.5,bump=.25,bscale=10,vary=.12)
    for i in range(24): box((-7.2+.62*i,0,-.04),(.6,14,.08),mat(('#b98552','#c4915d','#ad7a48')[i%3],.4,bump=.2,bscale=8,vary=.1,coat=.25),None,.012)
    box((0,3.9,3),(16,.2,7),wl,None,0); box((0,3.74,.2),(16,.12,.4),wd); box((0,3.72,3.6),(6.4,.14,2.7),wd); box((0,3.64,3.6),(6.05,.1,2.36),mat('#24583f',.75,bump=.15,vary=.1)); box((0,3.5,2.26),(5,.22,.07),wd); [box((-1.4+i*.35,3.45,2.33),(.2,.06,.06),mat(c,.9)) for i,c in enumerate(('#ffffff','#ffd84d','#ff8fa0'))]
    if t: text(t,.95,mat('#fbfbf4',.95,bump=.8,bscale=60),(0,3.56,3.65),ext=.005)
    else:
        for i,(a,c) in enumerate(((-1.9,'#ffd84d'),(0,'#ffffff'),(1.9,'#9be0ff'))): tube([(a+.42*math.cos(q),3.57,3.65+.42*math.sin(q)) for q in np.linspace(0,2*pi,20)],.02,mat(c,.9)); [tube([(a+.42*math.cos(q),3.57,3.65+.42*math.sin(q)),(a+.72*math.cos(q),3.57,3.65+.72*math.sin(q))],.02,mat(c,.9)) for q in np.linspace(0,2*pi,9)[:-1]]
    for s in(-1,1): box((s*5.3,3.5,.95),(2.2,.6,1.9),wd); [box((s*5.3-.9+i*.2,3.3,2.25+.05*(i%3)),(.14,.42,.68+.1*(i%3)),mat(('#c0392b','#1f5fbf','#e9b949','#2f855a','#6a3d9a')[i%5],.6),None,.01) for i in range(10)]; flowerpot((s*4.15,2.7,0),False,1.5)
def bz_new():
    classroom(); boy((-1.0,.1,0),.3,'#2458a8',mood='flat',arms=[((-.6,-.2,1.25),(-.42,-.45,1.5)),DN],fist=(1,0),look=(.7,0)); boy((1.05,0,0),-.3,'#b8325a',hair='braids',mood='laugh',arms=[HEARTL,UP],look=(-.5,0)); cam((0,-10.6,2.4),(0,0,2.2),48)
def park():
    day((.95,0,.85)); land(False); mountains(135,50,'#5f7898',hz=HZ); tree((-5.2,6,0),5.5,1,seed=1); tree((5.6,7,0),6,1,seed=2); tree((-10,16,0),6,1,seed=3); tree((11,18,0),6.5,1,seed=4)
def tl_cover():
    park(); bubble((-1.35,.1,4.3),2.5,1.15,'#0e7c86',.35,t='Сәлем!',ts=.66); bubble((1.35,0,4.1),2.55,1.05,'#e07b10',-.3,t='Қалайсың?',tc='#ffffff',ts=.52); boy((-1.05,0,0),.3,'#2458a8',mood='laugh',arms=[UPL,DN],look=(.6,0)); boy((1.05,0,0),-.3,'#b8325a',hair='braids',mood='laugh',arms=[HEARTL,OPEN],look=(-.6,0)); cam((0,-12.6,2.4),(0,0,2.5),50,4)
def tl_noword():
    world('#7f93bd','#dbe4f4',.75); area((-5,-7,7),(0,0,1.8),900,4,'#fff2e0'); area((6,-6,4),(0,0,2),300,4,'#d6e4ff'); box((0,0,-.05),(60,60,.1),mat('#c3cfe6',.8),None,0); box((0,9,5),(60,.2,20),mat('#aebfe0',.9),None,0)
    for x,c,h,m,a in((-1.75,'#2458a8','short','surprise',[OPENL,OPEN]),(0,'#1c7f4f','short','flat',[((-.62,-.1,1.25),(-.42,-.45,1.75)),OPEN]),(1.75,'#b8325a','braids','sad',[HEARTL,OPEN])): boy((x,0,0),-x*.12,c,hair=h,mood=m,arms=a); bubble((x,.1,3.95+(0 if x else .3)),1.25,1.0,'#ffffff',.0,t='?',tc='#2458a8',ts=.95)
    cam((0,-12.4,2.4),(0,0,2.45),50)
def tl_f1():
    park(); dots(bubble((-1.1,.1,3.95),1.7,.85,'#2f7be0',.3)); dots(bubble((1.15,0,3.85),1.7,.85,'#ffb020',-.3)); boy((-1.0,0,0),.45,'#2458a8',mood='talk',arms=[OPENL,DN],look=(.6,0)); boy((1.0,0,0),-.45,'#b8325a',hair='braids',mood='smile',arms=[DNL,HEART],look=(-.6,0)); cam((0,-11.4,2.3),(0,0,2.2),50,4)
def tl_f2():
    day((1.0,0,.6)); land(); tree((-2.7,2.6,0),4.6,1,seed=5); p=boy((.35,0,0),-.15,'#e0762a',mood='talk',arms=[((-.8,.05,1.7),(-1.2,-.1,1.95)),OPEN],look=(-.6,.2)); b=bubble((2.0,0,4.05),2.1,1.35,'#ffffff',-.2); mt=empty((.42,-.2,-.42),0,1,b); mesh([(-.5,0,0),(0,0,.95),(.5,0,0),(0,-.25,0)],[(0,3,1),(3,2,1)],mat('#6d84a0',.8),mt,False); mesh([(-.18,-.02,.62),(0,-.02,.97),(.18,-.02,.62),(0,-.11,.6)],[(0,3,1),(3,2,1)],mat('#ffffff',.7),mt,False); tube([(-.5,-.2,-.42),(-.5,-.2,0)],.06,mat('#5d4130',.9),b); [sph((-.5+x,-.2,z),.24,mat('#5d9c33',.8,bump=.5),b,seg=16) for x,z in((-.14,.08),(.14,.08),(0,.3))]; cam((.2,-12,2.3),(.2,0,2.4),50,5)
def tl_f3():
    world('#f3b7c0','#fff0ea',.7); area((-5,-7,7),(0,0,1.8),900,4,'#fff2e0'); area((6,-6,4),(0,0,2),350,4,'#ffd8e4'); box((0,0,-.05),(60,60,.1),mat('#f4c5bd',.8),None,0); box((0,9,5),(60,.2,20),mat('#f0a9ad',.9),None,0)
    boy((-1.95,.4,0),.2,'#e0762a',mood='sad',arms=[HEARTL,DN],look=(0,-.5)); boy((-.65,-.1,0),.05,'#b8325a',hair='braids',mood='laugh',arms=[UPL,OPEN]); boy((.75,.1,0),-.05,'#2458a8',mood='surprise',arms=[OPENL,OPEN]); boy((2.0,.4,0),-.2,'#1c7f4f',mood='angry',arms=[HEARTL,HEART],fist=(1,1)); cam((0,-11.4,2.6),(0,0,1.95),50)
def tl_vowels():
    world('#ffe3ae','#fff6e2',.65); area((-5,-8,8),(0,0,2),1000,4,'#fff0d8'); area((6,-6,3),(0,0,2),250,4,'#ffe0c0'); box((0,0,-.05),(60,60,.1),mat('#e7bd7c',.45,bump=.12,bscale=6,vary=.08,coat=.3),None,0); box((0,9,5),(60,.2,20),mat('#f7dfae',.9),None,0); q=random.Random(3)
    for i,(l,h) in enumerate(zip('аәеоөұүыі','100101010')): x,z=(i%3-1)*1.36,3.27-(i//3)*1.3; E=empty((x,q.uniform(-.06,.06),z+.0),(0,0,q.uniform(-.09,.09))); box((0,0,0),(1.26,1.1,1.26),mat('#1d63c9' if h=='1' else '#159451',.32,coat=.7),E,.12); text(l,1.05,mat('#ffffff',.45),(0,-.57,.0 if l!='ү' else .1),par=E,ext=.05)
    text('көк – жуан, жасыл – жіңішке',.36,mat('#5a3a08',.5),(0,.2,4.35),ext=.01); cam((0,-11.8,2.9),(0,0,2.25),49)
def tl_two():
    world('#8fb6e8','#eef5ff',.7); area((-5,-8,7),(0,0,2),900,4,'#fff2e0'); area((6,-6,4),(0,0,2),300,4); box((0,0,-.05),(60,60,.1),mat('#bcd0ec',.7),None,0); box((0,9,5),(60,.2,20),mat('#a9c4ea',.9),None,0)
    def card(z,parts,sub,c,x0): 
        P=empty((x0,1.0,z)); box((0,.1,0),(4.7,.22,1.75),mat(c,.35,coat=.5),P,.1); box((0,-.02,0),(4.45,.16,1.5),mat('#ffffff',.4,coat=.4),P,.08); os=[text(t,.92,mat(k,.4),(0,-.13,.2),par=P,align='LEFT',ext=.012) for t,k in parts]; bpy.context.view_layer.update(); w=[o.dimensions.x+.05 for o in os]; x=-sum(w)/2
        for o,v in zip(os,w): o.location.x=x; x+=v
        text(sub,.4,mat(c,.4),(0,-.12,-.47),par=P,ext=.004)
    card(3.55,[('Сары','#1b2230'),('а','#17a05d'),('рқа','#1b2230')],'жазамыз','#17a05d',0); card(1.35,[('[сарарқа]','#c25f0c')],'айтамыз','#ef7d1a',0)
    p=boy((-3.55,.2,0),.3,'#1c7f4f',mood='smile',arms=[DNL,((.66,-.2,1.5),(.7,-.5,1.95))],fist=(0,1),look=(.6,.3)); E=empty(p['hands'][1],V((.5,-.2,1)).to_track_quat('Z','Y').to_euler(),1,p); tube([(0,0,-.3),(0,0,.55)],.055,mat('#ffc62e',.4),E,3,False); tube([(0,0,.55),(0,0,.72)],[.055,.008],mat('#e8c9a0',.6),E,3,False)
    boy((3.55,.2,0),-.3,'#e0762a',hair='braids',mood='talk',arms=[OPENL,HEART],look=(-.6,.2)); cam((0,-13.5,2.7),(0,0,2.4),48)
def tl_chat():
    world('#9fd6bd','#eefaf3',.7); area((-5,-8,7),(0,0,2),900,4,'#fff2e0'); area((6,-6,4),(0,0,2),300,4); box((0,0,-.05),(60,60,.1),mat('#cf9f66',.4,bump=.15,bscale=5,vary=.1,coat=.3),None,0); box((0,9,5),(60,.2,20),mat('#8fcfb0',.9),None,0)
    P=empty((0,.3,2.42),(-.1,0,0)); box((0,0,0),(2.75,.24,4.9),mat('#15181f',.2,coat=1),P,.11); box((0,-.1,0),(2.55,.08,4.68),mat('#e9f1f8',.35,emit=.25),P,.03); box((0,-.13,2.02),(2.55,.06,.5),mat('#0e7c86',.4),P,.02); sph((-.95,-.17,2.02),(.17,.03,.17),mat('#ffd9a8',.5),P); text('Достым',.24,mat('#ffffff',.5),(-.68,-.17,2.02),par=P,ext=.008,align='LEFT')
    box((-.12,-.17,.72),(2.15,.09,1.75),mat('#ffffff',.5),P,.04)
    for i,(t,c) in enumerate((('Сәлем! Бүгін','#1b2230'),('келалмаймын.','#d02f2a'),('Кітабыңды ертең','#1b2230'),('апаралам.','#d02f2a'))): text(t,.265,mat(c,.5),(-1.08,-.23,1.33-.4*i),par=P,ext=.006,align='LEFT')
    box((.25,-.17,-.82),(1.85,.09,.9),mat('#17a05d',.45),P,.04); text('Қалай дұрыс',.255,mat('#ffffff',.5),(.25,-.23,-.65),par=P,ext=.006); text('жазамыз?',.255,mat('#ffffff',.5),(.25,-.23,-.98),par=P,ext=.006)
    E=empty((-2.3,-.5,1.0),(0,.42,.2)); tube([(0,0,-.75),(0,0,1.7)],.17,mat('#ffc62e',.35,coat=.4),E,2,False); tube([(0,0,-1.1),(0,0,-.75)],[.02,.17],mat('#ecd0a4',.6),E,2,False); tube([(0,0,-1.14),(0,0,-1.0)],[.004,.06],mat('#222222',.4),E,2,False); tube([(0,0,1.7),(0,0,1.95)],.175,mat('#c9ccd2',.25,metal=1),E,2,False); tube([(0,0,1.95),(0,0,2.2)],.165,mat('#ef7f8c',.6),E,4,False)
    for i,c in enumerate(('#1f5fbf','#c0392b','#2f855a')): box((2.45+.08*(i%2),.1,.18+.34*i),(1.75,1.35,.3),mat(c,.5),None,.04,(0,0,.1*(i-1))); box((2.5+.08*(i%2),.06,.18+.34*i),(1.68,1.36,.2),mat('#f6f0e0',.8),None,.01,(0,0,.1*(i-1)))
    flowerpot((2.45,.1,1.03),False,1); cam((0,-12.2,3.0),(0,0,2.45),52)
def bz_listen():
    park(); w=mat('#a8703c',.6,bump=.3,bscale=10,vary=.12); [box((0,1.0+.0*i,.95+.0*i) if i<0 else (0,1.05,1.25+.35*i),(4.6,.08,.24),w) for i in range(2)]; box((0,.7,.85),(4.6,.6,.1),w); [box((s*1.9,.8,.42),(.12,.6,.85),mat('#3a4048',.4,metal=.8)) for s in(-1,1)]
    dots(bubble((-.95,0,3.95),1.9,.9,'#17a05d',.1)); boy((-1.0,0,0),.4,'#1c7f4f',mood='talk',arms=[OPENL,OPEN],look=(.6,0)); boy((1.0,0,0),-.4,'#6d3fb0',hair='braids',mood='smile',arms=[HEARTL,((.78,-.1,1.75),(.68,-.2,2.12))],look=(-.7,0),head=(0,.12,0)); cam((0,-11.4,2.3),(0,0,2.2),50,4)
if __name__=='__main__':
    sys.modules['art3d']=sys.modules['__main__']; import glob,importlib
    for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/art3d_*.py')): globals().update({k:v for k,v in vars(importlib.import_module(os.path.basename(f)[:-3])).items() if k[:2] in('a1','a3','a5') or k[:3] in('sa_','ae_') or k[0]=='s' and k[1:2].isdigit()})
if __name__=='__main__':
    n,out=sys.argv[1:3]; w=int(sys.argv[3]) if len(sys.argv)>3 else 1600; spp=int(sys.argv[4]) if len(sys.argv)>4 else 96
    reset(); globals()[n]()
    if n[:-1]=='ad_sons': render(out,w//2,w*10//16,spp)
    else: render(out,w,w*10//16,spp)
