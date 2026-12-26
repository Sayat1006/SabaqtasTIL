"""4-бөлім: жануарлар мен өсімдіктер"""
from art3d_s3 import *
import b3,bpy
def tube(p,r,m,par=None,res=6,smooth=True):
    p=list(p); return b3.tube(p,[r(i/max(1,len(p)-1)) for i in range(len(p))] if callable(r) else r,m,par,res,bool(smooth))
def cyl(c,r,h,m,par=None,r2=None,rot=(0,0,0),n=40):
    r2=r if r2 is None else r2; e=min(r,r2,.03)*.6; pr=[(0,-h/2),(r-e,-h/2),(r,-h/2+e),(r2,h/2-e),(max(r2-e,.001),h/2),(0,h/2)]; o=mesh([(q*math.cos(a*2*pi/n),q*math.sin(a*2*pi/n),z) for q,z in pr for a in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)],m,par,loc=c); o.rotation_euler=rot; return o
def rock(x,y,s,seed=0): 
    o=sph((x,y,s*.35),(s*1.2,s,s*.75),mat(('#8d939b','#a29a8d','#777d86')[seed%3],.95,bump=.8,bscale=5),seg=12); o.rotation_euler=(0,0,seed*1.7); return o
def txt(t,loc,size,m,ext=.02,par=None): return text(t,size,m,loc,par=par,ext=ext)
def _leg(q,p,r,m): pts=np.array(p,float); tube([tuple(x) for x in pts],r,m,q)
def beast(loc,ang,sc,col,L=1.5,H=1.3,R=.42,neck=None,head=(.24,.2,.2),horn=None,tail=.4,hump=0,ear=.16,muzzle=None,belly=None,spots=None):
    """жалпы төрт аяқты: денесі +X-ке қарайды"""
    B=empty(loc,ang,sc); m=mat(col,.75,bump=.35,sss=.05,sheen=.3); mz=mat(muzzle or col,.7,bump=.2); hf=mat('#2a201b',.4); hx=neck or (L*.5+.35,H+.45)
    parts=[((-L*.42,0,H),R*1.02,(L*.38,0,H+.03),R*.95),((L*.36,0,H+.05),R*.72,(hx[0]-.05,0,hx[1]-.05),R*.42)]
    for sx,k in((-1,.42),(1,.36)):
        for s in(-1,1): x=sx*L*k; y=s*R*.55; parts+= [((x,y,H-.1),R*.42,(x+.02*sx,y,H*.5),R*.27),((x+.02*sx,y,H*.5),R*.26,(x,y,.1),R*.2)]; sph((x+.03,y,.07),(R*.27,R*.25,.09),hf,B,seg=14)
    if hump:
        for x in((-.28,.32) if hump==2 else (0,)): parts.append(((x,0,H+R*.7),R*.55,(x,0,H+R*1.45),R*.28))
    blob(parts,m,B,.055,14)
    hd=empty((hx[0],0,hx[1]),0,1); hd.parent=B; hl=head[0]; blob([((0,0,0),head[1],(hl*.9,0,-.07),head[2]*.75)],m,hd,.035,6); sph((hl*1.25,0,-.11),(hl*.45,head[2]*.62,head[2]*.58),mz,hd); 
    for s in(-1,1):
        sph((hl*.35,s*head[1]*.82,.09),(.058,.04,.068),mat('#120a07',.08,coat=1),hd,seg=16); sph((hl*.42,s*head[1]*1.02,.13),.02,mat('#ffffff',.2,emit=1.2),hd,seg=8); sph((hl*1.58,s*head[2]*.28,-.08),.022,hf,hd,seg=8)
        e=sph((-.08,s*(head[1]+ear*.5),.13),(ear*.45,ear,ear*.32),m,hd,seg=16); e.rotation_euler=(s*.35,0,0)
        if horn=='curl': tube([(-.05+.16*math.cos(a)-.1,s*(head[1]*.7+.05*a),.18+.17*math.sin(a)) for a in np.linspace(1.2,6.2,16)],lambda t:.065*(1-.6*t),mat('#cbb68f',.5,bump=.4),hd)
        if horn=='up': tube([(-.05-.06*t*3,s*(head[1]*.45+.1*t),.15+.5*t+.03*math.sin(t*14)) for t in np.linspace(0,1,14)],lambda t:.045*(1-.65*t),mat('#d9b27a',.4,bump=.4),hd)
        if horn=='cow': tube([(-.02,s*(head[1]*.7+.22*math.sin(t*1.6)),.15+.24*t) for t in np.linspace(0,1,10)],lambda t:.05*(1-.7*t),mat('#efe6d2',.4),hd)
    tube([(-L*.42-R*.9,0,H+.12),(-L*.42-R*1.15,0,H-.1),(-L*.42-R*1.1,0,H-tail)],.045,m,B); sph((-L*.42-R*1.1,0,H-tail),(.08,.08,.13),hf if horn=='cow' else m,B,seg=12)
    if spots:
        q=random.Random(4)
        for i in range(9): s=(-1)**i; x=q.uniform(-L*.4,L*.4); z=q.uniform(-.1,.25); sph((x,s*(R*.93*math.sqrt(max(.1,1-(z/R)**2))),H+z),(q.uniform(.1,.2),.07,q.uniform(.09,.16)),mat(spots,.7,bump=.3),B,seg=16)
    return B
def saiga(l,a,s,c='#d9ab72'):
    B=beast(l,a,s,c,1.15,1.05,.32,(.98,1.5),(.22,.17,.18),'up',.2,muzzle='#e6c595',ear=.13); sph((1.32,0,1.33),(.16,.14,.17),mat('#e2bd8a',.7,bump=.3),B); return B
def camel(l,a,s): 
    B=beast(l,a,s,'#c08a52',1.5,1.55,.45,(1.45,2.35),(.27,.2,.2),None,.45,2,.12,'#d9ad78'); blob([((.5,0,1.5),.3,(1.0,0,1.35),.24),((1.0,0,1.35),.24,(1.4,0,2.25),.19)],mat('#c08a52',.75,bump=.35,sheen=.3),B,.05,10); 
    [sph((x,0,2.15),(.2,.2,.17),mat('#7a5230',.95,sheen=.6,bump=1,bscale=12),B) for x in(-.28,.32)]; return B
def sheep(l,a,s,c='#f4efe4'):
    B=beast(l,a,s,'#3a2f2a',.8,.72,.26,(.68,1.05),(.18,.15,.15),None,.1,ear=.14); w=mat(c,.98,sheen=.7,bump=1,bscale=10); q=random.Random(5)
    for i in range(70): t=q.uniform(0,2*pi); u=q.uniform(-1,1); r=math.sqrt(1-u*u); sph((.62*u,.4*r*math.cos(t),.8+.36*r*math.sin(t)),q.uniform(.1,.15),w,B,seg=12)
    sph((0,0,.8),(.6,.38,.35),w,B); [sph((.62+q.uniform(-.06,.06),q.uniform(-.1,.1),1.24),.09,w,B,seg=12) for _ in range(5)]; return B
def goat(l,a,s): B=beast(l,a,s,'#8a8f98',.95,.85,.28,(.78,1.35),(.2,.15,.15),'curl',.05,ear=.15); tube([(1.02,0,1.18),(1.04,0,1.02),(1.0,0,.9)],lambda t:.06*(1-.7*t),mat('#e9e9ee',.95),B); return B
def cow(l,a,s): return beast(l,a,s,'#f3ede4',1.45,1.2,.48,(1.22,1.55),(.3,.23,.22),'cow',.55,ear=.17,muzzle='#e9a79c',spots='#7a3d22')
def s4_saiga():
    day(); land(); mountains(135,45,'#7f93a8',hz=HZ); saiga((-2.3,.3,0),-.3,1.3); saiga((2.2,-.2,0),pi+.35,1.3,'#e0b27a'); saiga((4.6,3.0,0),pi+.2,1.05); saiga((-.2,4.2,0),-.1,.95); q=random.Random(8)
    for i in range(16): rock(q.uniform(-7,7),q.uniform(2,12),q.uniform(.1,.35),seed=i)
    cam((0,-9.6,1.7),(.1,0,1.45),46,4)
def s4_bell():
    studio('#f2a33a','#fff0c0','#f0c878','#f6b34f'); B=empty((-1.75,0,1.5),0,1.15); g=mat('#f0b429',.2,metal=1); pr=[(0,1.75),(.35,1.7),(.6,1.35),(.7,.7),(.82,.3),(1.05,.05),(1.0,0)]; mesh([(r*math.cos(a*pi/32),r*math.sin(a*pi/32),z) for r,z in pr for a in range(64)],[(j*64+i,j*64+(i+1)%64,(j+1)*64+(i+1)%64,(j+1)*64+i) for j in range(6) for i in range(64)],g,B)
    sph((0,0,-.12),.2,mat('#7a4a1c',.3,metal=.8),B); tube([(0,0,1.5),(0,0,-.05)],.05,mat('#7a4a1c',.3,metal=.8),B); tube([(-.16,0,1.85),(0,0,2.05),(.16,0,1.85)],.06,g,B); boy((1.65,-.3,0),-.25,GR,sc=1.3,mood='laugh',arms=[OPENL,UP],look=(-.4,.2)); arrow((-.4,-.7,.95),(-1.3,-.5,1.3),'#c2334a',.06); cam((0,-11,2.6),(0,0,2.0),50)
def s4_river():
    day(); land(g=(-9,-2.6,-7,14),n=16000); mountains(135,60,hz=HZ); w=mat('#4fb3dc',.06,bump=.25,bscale=3,coat=1); n=30; L_=[(1.5*math.sin(i*.42)*(1+i*.05)+1.0,-4+i*.75) for i in range(n)]; mesh([(x+s*(1.3+.03*i),y,.07) for i,(x,y) in enumerate(L_) for s in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],w); q=random.Random(3)
    for i,(x,y) in enumerate(L_[:20]):
        for s in(-1,1): rock(x+s*(1.35+.03*i+q.uniform(-.05,.2)),y+q.uniform(-.3,.3),q.uniform(.1,.26),seed=i*2+(s>0))
    tree((-4.2,2.5,0),4.6,1,('#4f9a3a','#6cb84a','#8ccf5c')); tree((6.2,6.5,0),4.4,2,('#4f9a3a','#6cb84a','#8ccf5c')); boy((-3.3,-.6,0),.4,OR,sc=1.05,mood='smile',arms=[DNL,UP],look=(.5,-.2)); cam((0,-10.8,4.6),(0,1.2,1.5),44)
def s4_poster():
    studio(); wd=mat('#9c5a2c',.45,bump=.2,coat=.3); [cyl((x,.35,1.75),.1,3.5,wd) for x in(-1.75,1.05)]; box((-.35,.25,2.35),(3.3,.16,2.1),wd,None,.04); box((-.35,.15,2.35),(3.0,.05,1.8),mat('#e9c89a',.9,bump=.4)); box((-.35,.09,2.35),(2.1,.03,1.55),mat('#ffffff',.6),None,.02); txt('ХАБАРЛАНДЫРУ',(-.35,.05,2.88),.23,mat('#c2334a',.5),.015); B=mat('#33415c',.6)
    for i,l in enumerate((1.7,1.5,1.75,1.1)): box((-.35-(1.75-l)/2,.06,2.55-.24*i),(l,.02,.07),B,None,.01)
    [sph((-.35+x,.05,3.06),.06,mat('#e33b4e',.2,coat=1)) for x in(-.95,.95)]; boy((2.45,-.4,0),-.3,PK,hair='braids',sc=1.05,mood='smile',arms=[((-.55,-.35,1.35),(-.85,-.6,1.7)),DN],look=(-.6,.3)); cam((.3,-10.4,2.4),(.3,0,2.0),47)
def s4_elephant():
    day(); land(); mountains(135,40,'#a08f7c',hz=HZ); B=empty((-1.3,1.0,0),-.45,1.25); m=mat('#8f97a6',.8,bump=.5,bscale=4); parts=[((-.8,0,1.75),.85,(.5,0,1.8),.8),((.5,0,1.9),.6,(1.35,0,2.3),.52)]; T=[(1.75,0,2.15),(2.1,0,1.7),(2.25,0,1.2),(2.55,0,.95),(2.9,0,1.15)]; parts+= [(T[i],.27-.035*i,T[i+1],.235-.035*i) for i in range(4)]
    for x in(-1.0,.55):
        for s in(-1,1): parts.append(((x,s*.42,1.4),.36,(x,s*.42,.22),.3)); [sph((x+.24,s*.42+k*.12,.1),(.07,.06,.07),mat('#efe6d8',.5),B,seg=10) for k in(-1,0,1)]
    blob(parts,m,B,.08,16)
    for s in(-1,1): e=sph((.95,s*.72,2.35),(.5,.09,.62),m,B); e.rotation_euler=(0,0,s*.65); sph((1.68,s*.36,2.5),(.08,.06,.09),mat('#120a07',.08,coat=1),B); tube([(1.7,s*.24,1.95),(2.0,s*.3,1.72),(2.25,s*.28,1.8)],lambda t:.07*(1-.6*t),mat('#fff6e4',.3,coat=.6),B)
    tube([(2.9,0,1.15),(3.0,0,1.6)],.025,mat('#3f8f3a',.6),B); [sph((3.0+.11*math.cos(a),-.03,1.68+.11*math.sin(a)),(.075,.05,.075),mat('#e8425a',.5,sss=.2),B,seg=12) for a in np.linspace(0,2*pi,7)[:-1]]; sph((3.0,-.08,1.68),.06,mat('#ffd23f',.5),B,seg=12)
    boy((3.0,.1,0),-.5,GR,mood='laugh',sc=.95,arms=[OPENL,UP],look=(-.5,.4)); cam((.3,-11.4,2.4),(.3,0,2.0),48,4)
def eagle(loc,ang,sc):
    B=empty(loc,ang,sc); m=mat('#5a3a22',.75,bump=.6,bscale=8); g=mat('#a8763c',.75,bump=.5,bscale=8); y=mat('#f0b429',.35,coat=.6); blob([((0,.1,.55),.36,(0,-.02,1.05),.26),((0,-.02,1.05),.24,(0,-.08,1.35),.19)],m,B,.04,8); sph((0,-.08,1.38),(.21,.21,.2),g,B)
    b=mat('#e9a92b',.3,coat=.8); blob([((0,-.26,1.37),.075,(0,-.4,1.32),.05),((0,-.4,1.32),.05,(0,-.42,1.22),.022)],b,B,.02)
    for s in(-1,1):
        sph((s*.12,-.24,1.44),(.045,.035,.045),y,B,seg=14); sph((s*.12,-.268,1.44),.022,mat('#0d0705',.1),B,seg=10); tube([(s*.19,-.2,1.5),(s*.06,-.28,1.47)],.022,m,B)
        w=sph((s*.36,.08,.75),(.13,.27,.52),m,B); w.rotation_euler=(.12,s*.16,0); [sph((s*(.42-.02*i),.0+.07*i,.38-.05*i),(.05,.07,.22),mat('#3b2413',.75),B,seg=12) for i in range(4)]
        [tube([(s*.14,-.02,.2),(s*.14+.05*k,-.16,.06)],.035,y,B) for k in(-1,0,1)]
    sph((0,.35,.2),(.2,.12,.35),m,B); return B
def s4_eagle():
    aul(); nat(-1.0,.1,.15,'#1f5fbf',mood='smile',sc=1.12,arms=[DNL,((.62,-.3,1.35),(1.05,-.55,1.6))]); gl=mat('#7a4320',.7,bump=.4); sph((.16,-.65,1.78),(.22,.2,.2),gl); eagle((.2,-.62,1.88),.25,1.15); boy((2.4,-.1,0),-.35,GR,mood='talk',sc=.95,arms=[DNL,HEART],look=(-.6,.5)); cam((.3,-10.8,2.4),(.35,0,2.05),47,4)
def s4_wolves():
    day(); land(False); mountains(135,60,'#5f7898',hz=HZ)
    def wolf(l,a,s,c):
        B=beast(l,a,s,c,1.0,.88,.3,(.92,1.28),(.24,.19,.16),None,.1,ear=.02,muzzle='#e4e2de'); [cyl((.86,x*.12,1.5),.085,.2,mat(c,.8),B,r2=.01) for x in(-1,1)]; sph((1.33,0,1.2),(.05,.06,.045),mat('#111111',.3),B,seg=10); blob([((-.75,0,.85),.12,(-1.1,0,.55),.13),((-1.1,0,.55),.13,(-1.2,0,.35),.06)],mat(c,.9,bump=.5),B,.04); return B
    wolf((-2.1,.1,0),-.35,1.35,'#7f8894'); wolf((2.2,-.1,0),pi+.35,1.25,'#9aa1aa'); wolf((4.2,2.4,0),pi+.2,.95,'#6b727c'); wolf((.15,-1.3,0),-.6,.72,'#a39a8e')
    for i,(x,y) in enumerate(((-6,7),(-3.5,10),(4.5,9),(7,6),(1,12))):
        cyl((x,y,.6),.16,1.2,mat('#5a3a22',.9)); [cyl((x,y,1.4+.85*k),1.25-.3*k,1.3,mat('#2f6b46',.85,bump=.6),None,r2=.05) for k in range(4)]
    cam((0,-9.4,1.7),(0,0,1.25),46,4)
def s4_race():
    day(); land(); mountains(135,55,hz=HZ); saiga((1.7,.4,0),-.12,1.4); B=beast((-1.6,-.1,0),-.12,1.25,'#e0a040',1.25,.98,.3,(1.1,1.35),(.21,.19,.17),None,-.1,ear=.09,muzzle='#fff2dc'); q=random.Random(6); d=mat('#3a2413',.7)
    for i in range(44): a=-.9+1.9*((i*7)%11)/10; x=-.62+1.15*(i//4)/10+.05*((i*7)%3); sph((x,-.27*math.cos(a),1.0+.27*math.sin(a)),(.05,.02,.045),d,B,(-a*.9,0,0),8)
    for i in range(16): sph((q.uniform(-4.4,-2.6),q.uniform(-.6,.5),q.uniform(.08,.45)),q.uniform(.08,.24),mat('#d9c7a5',1),seg=10)
    cam((0,-9.4,1.8),(.1,0,1.3),46,4)
def s4_four():
    aul(); camel((-2.6,1.6,0),-.45,1.05); horse((1.6,1.9,0),pi+.35,.95,run=False,tack=False,coat='#8a4b24'); cow((3.4,-.1,0),pi+.45,.82); sheep((-1.0,-1.0,0),-.5,1.05); goat((1.0,-1.1,0),pi+.6,1.0); cam((.2,-11.6,2.6),(.2,0,1.6),49,4)
def s4_camel():
    day(); land(False); mountains(135,35,'#b39a7c',hz=HZ); camel((-.7,.6,0),-.35,1.35); B=camel((1.75,-.3,0),pi+.5,.62); elder((-3.2,-.2,0),.5,sc=.98,mood='smile',arms=[DNL,OPEN],look=(.6,.2)); yurt((5.5,8,0),0,1.1); cam((0,-11,2.4),(-.1,0,1.9),48,4)
def s4_herd():
    aul(); horse((-1.5,.9,0),.25,1.0,run=False,tack=False,coat='#6b3a1e'); horse((.75,-.5,0),.35,.55,run=False,tack=False,coat='#a8622f'); boy((2.7,-.2,0),-.4,OR,mood='laugh',arms=[OPENL,HEART],look=(-.6,-.2)); sheep((3.9,2.4,0),pi+.3,.9); sheep((-3.9,-.5,0),-.4,.95); sheep((-4.6,1.4,0),-.1,.85,'#6b5544'); cam((0,-11,2.4),(0,0,1.6),48,4)
def s4_garden():
    day(); land(False); ground; mountains(135,55,hz=HZ); tree((-4.6,4.6,0),4.6,1,('#4f9a3a','#6cb84a','#8ccf5c')); tree((4.6,5.0,0),4.4,2,('#f2a7bd','#f8c9d6','#fbe3ea')); so=mat('#6b4427',1,bump=.8); q=random.Random(2)
    for r in range(3):
        box((0,-1.2+.95*r,.08),(3.9,.5,.16),so,None,.08)
        for i in range(7): x=-1.65+.55*i; y=-1.2+.95*r; cyl((x,y,.42),.025,.55,mat('#3f8f3a',.7)); c=mat(('#e8425a','#ffb82e','#8a5fd0')[r],.5,sss=.2); [sph((x+.1*math.cos(a),y+.1*math.sin(a),.75),(.085,.085,.11),c,seg=12) for a in np.linspace(0,2*pi,6)[:-1]]; [sph((x+s*.12,y,.36),(.12,.03,.05),mat('#5fae45',.6),seg=10) for s in(-1,1)]
    boy((-2.9,-.6,0),.45,BL,mood='smile',arms=[DNL,((.55,-.35,1.2),(.65,-.7,1.05))]); C=empty((-2.1,-1.15,.98)); cyl((0,0,0),.2,.36,mat('#2f9e63',.3,metal=.3,coat=.5),C); tube([(.15,0,-.05),(.45,0,.2)],.05,mat('#2f9e63',.3,metal=.3),C); boy((2.9,-.6,0),-.45,PK,hair='braids',mood='laugh',sc=.95,arms=[HEARTL,HEART]); cam((0,-11.2,4.0),(0,0,1.5),48)
def s4_wheat():
    day(); land(False); mountains(135,45,'#8d93a0',hz=HZ); q=random.Random(1); st=[mat(c,.6,bump=.2) for c in('#e0a93a','#efbf55','#d1952b')]
    for i in range(900):
        y=q.uniform(.4,11); x=q.uniform(-1.05,1.05)*(3.4+y*.6); h=q.uniform(1.0,1.45); m=q.choice(st); b=q.uniform(-.14,.14); tube([(x,y,0),(x+b*.3,y,h*.6),(x+b,y,h)],.018,m,None,2,0); e=sph((x+b*1.15,y-.02,h+.14),(.05,.05,.17),m,seg=8); e.rotation_euler=(0,b*1.5,0)
    nat(-1.4,-.7,.2,'#8e5a2a',mood='smile',arms=[DNL,((.6,-.3,1.3),(.7,-.75,1.35))]); boy((1.4,-.8,0),-.2,BL,mood='laugh',arms=[((-.55,-.35,1.2),(-.3,-.8,1.15)),((.55,-.35,1.2),(.3,-.8,1.15))]); s=sph((1.35,-1.65,1.3),(.42,.3,.22),mat('#c9812f',.6,bump=.4,sss=.1)); [tube([(1.12+.2*k,-1.9,1.36),(1.2+.2*k,-1.84,1.5)],.02,mat('#f0cd8c',.8)) for k in range(3)]; cam((0,-10.8,2.4),(0,0,1.6),47,4)
