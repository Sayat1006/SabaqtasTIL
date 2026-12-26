"""7-бөлім: көлік және жол белгілері"""
from art3d_s6 import *
def wheel(x,y,z,r,w=.22,P=None,hub='#d5dbe2'): cyl((x,y,z),r,w,mat('#23262e',.7),P,rot=(pi/2,0,0)); cyl((x,y-(w/2 if y<0 else -w/2)*1.02,z),r*.58,.05,mat(hub,.2,metal=.8),P,rot=(pi/2,0,0))
def body(prof,w,m,P,bev=.12):
    n=len(prof); o=mesh([(x,-w/2,z) for x,z in prof]+[(x,w/2,z) for x,z in prof],[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,P,smooth=False); mod(o,'BEVEL',width=bev,segments=5); return o
GL=lambda:mat('#9fdcf5',.06,coat=1)
def car(p,rot=0,s=1,c='#e8425a'):
    C=empty(p,rot,s); m=mat(c,.2,coat=1); body([(-1.75,.35),(1.75,.35),(1.8,.85),(1.0,1.0),(-1.75,1.02)],1.5,m,C,.14); body([(-1.35,.95),(1.0,.95),(.45,1.62),(-1.0,1.62)],1.3,m,C,.14)
    for s_ in(-1,1): y=s_*.665; [mesh([(a,y,1.05),(b,y,1.05),(d,y,1.5),(e,y,1.5)],[(0,1,2,3) if s_<0 else (3,2,1,0)],GL(),C,smooth=False) for a,b,d,e in((-1.12,-.3,-.3,-.92),(-.2,.75,.4,-.2))]
    [wheel(x,y,.38,.38,.24,C) for x in(-1.08,1.1) for y in(-.72,.72)]; [sph((1.78,y,.78),(.06,.16,.12),mat('#fff6d0',.1,emit=1.5),C,seg=16) for y in(-.5,.5)]; return C
def bus(p,rot=0,s=1,c='#ffc233'):
    B=empty(p,rot,s); m=mat(c,.25,coat=1); box((0,0,1.4),(4.6,1.6,1.9),m,B,.22); [box((-1.75+.72*i,-.8,1.75),(.6,.05,.72),GL(),B,.05) for i in range(5)]; box((1.85,-.8,1.32),(.55,.05,1.6),GL(),B,.05); box((2.29,0,1.75),(.05,1.3,.8),GL(),B,.05); box((0,-.81,1.05),(4.4,.03,.12),mat('#ffffff',.4),B,0); [wheel(x,y,.42,.42,.24,B) for x in(-1.45,1.3) for y in(-.72,.72)]; [sph((2.3,y,.85),(.05,.16,.12),mat('#fff6d0',.1,emit=1.5),B,seg=16) for y in(-.5,.5)]; return B
def tlight(p,rot=0,s=1,on=2):
    T=empty(p,rot,s); cyl((0,0,1.4),.08,2.8,mat('#59616e',.35,metal=.7),T); box((0,0,3.3),(.72,.5,1.75),mat('#252a35',.35,coat=.5),T,.14)
    for i,(c,d) in enumerate((('#ff3b3b','#5a1c22'),('#ffc928','#5e4a18'),('#2fe06b','#184a2c'))): cyl((0,-.29,3.85-.55*i),.22,.1,mat(c if on in(i,9) else d,.2,emit=2.2 if on in(i,9) else 0,coat=1),T,rot=(pi/2,0,0)); cyl((0,-.33,3.98-.55*i),.25,.2,mat('#252a35',.4),T,rot=(pi/2,0,0)) if 0 else None
    return T
def sign(p,k,s=1,rot=0,h=2.2):
    S=empty(p,rot,s); cyl((0,0,h/2),.06,h,mat('#9aa3ad',.3,metal=.8),S); r=mat('#e2313f',.35,coat=.5); w=mat('#ffffff',.4,coat=.4); b=mat('#1f6fd0',.35,coat=.5); K=mat('#1b2230',.5); y=-.1
    if k=='tri':
        for R,m,d in((.82,r,0),(.58,w,-.04)): cyl((0,y+d,h+.45),R,.08,m,S,rot=(pi/2,-pi/2,0),n=3); 
        cyl((0,y-.1,h+.55),.05,.36,K,S,r2=.075); sph((0,y-.1,h+.27),.06,K,S,seg=12)
    elif k=='no':
        cyl((0,y,h+.5),.68,.08,r,S,rot=(pi/2,0,0)); box((0,y-.05,h+.5),(.95,.05,.24),w,S,.02)
    elif k=='blue':
        cyl((0,y,h+.5),.68,.08,b,S,rot=(pi/2,0,0)); arrow_=[(0,y-.07,h+.15),(0,y-.07,h+.6)]; tube(arrow_,.07,w,S); mesh([(-.24,y-.09,h+.58),(.24,y-.09,h+.58),(0,y-.09,h+.95)],[(0,1,2)],w,S,smooth=False)
    elif k=='cross':
        box((0,y,h+.5),(1.25,.08,1.25),b,S,.08); mesh([(-.5,y-.05,h+.0),(.5,y-.05,h+.0),(0,y-.05,h+1.02)],[(0,1,2)],w,S,smooth=False); sph((.02,y-.08,h+.66),(.07,.02,.07),K,S,seg=14); tube([(0,y-.08,h+.56),(0,y-.08,h+.36)],.05,K,S); [tube([(0,y-.08,h+.36),(d,y-.08,h+.12)],.035,K,S) for d in(-.13,.13)]; [tube([(0,y-.08,h+.52),(d,y-.08,h+.4)],.028,K,S) for d in(-.13,.13)]
    return S
def street(z=.0):
    world('#4aa3e8','#dff1fb',.6); sun((1.0,0,.7),4.2); box((0,0,-.1),(80,80,.2),mat('#8ccf6a',.9,bump=.3),None,0); q=random.Random(4)
    for i,(x,w,h) in enumerate(((-9.5,4,6.5),(-5,3.6,5),(-.8,3.8,7.2),(3.6,3.7,5.4),(8.2,4.4,6.8))):
        c=('#f2b38a','#f7e0a8','#a9cfe8','#f0a5a0','#c9e0b0')[i]; box((x,13,h/2),(w,3,h),mat(c,.8),None,.1); box((x,13,h+.1),(w+.3,3.3,.25),mat('#7d5a4a',.7),None,.05); [box((x-w*.3+w*.3*a,11.48,1.4+1.35*b),(.62,.06,.8),mat('#7fc3e6',.1,coat=1),None,.03) for a in range(3) for b in range(int((h-1.2)/1.35))]
def road(y0,y1): box((0,(y0+y1)/2,.0),(80,y1-y0,.06),mat('#5b626d',.85,bump=.15,bscale=60),None,0); [box((0,y,.05),(80,.25,.22),mat('#d3d6da',.7),None,.03) for y in(y0,y1)]
def s7_crossing():
    street(); road(1.2,8.2); [box((-1.4+.72*i if 0 else .2,1.9+.95*i,.04),(3.4,.5,.02),mat('#ffffff',.7),None,0) for i in range(7)]; sign((2.7,.6,0),'cross',1.0); car((-5.2,4.6,.03),0,1.15,'#1f8fd6'); [boy((x,y,.05),r,c,sc=.92,mood='smile',hair=h,arms=a) for x,y,r,c,h,a in((-.45,.2,.1,GR,'short',[DNL,UP]),(.95,.1,-.1,PK,'braids',[HEARTL,DN]))]; tlight((-3.0,.7,0),0,.92,0); cam((0,-10,3.0),(0,1,1.6),46)
def s7_signs():
    studio('#8fd0f0','#eefaff','#b9e2f2','#86c8e8'); [sign((x,.4,0),k,1.15,0,h) for x,k,h in((-3.0,'tri',1.7),(-1.05,'no',2.05),(3.0,'cross',1.7),(1.0,'blue',2.05))]; boy((0,-1.3,0),0,OR,sc=.82,mood='laugh',arms=[OPENL,OPEN]); cam((0,-11.2,2.6),(0,0,1.75),48)
def s7_car(): 
    street(); road(-2.6,3.4); [box((-9+2.4*i,.5,.04),(1.2,.13,.02),mat('#ffffff',.7),None,0) for i in range(9)]; car((-.1,-.9,.03),.0,1.55); car((4.0,1.9,.03),pi,1.05,'#2f9e63'); cam((1.6,-9,2.6),(.1,0,1.15),44)
def s7_colors():
    studio('#f3d7f5','#fffaff','#ecd2ef','#dfb5e6'); a=car((-2.2,0,0),-.15,.95,'#f4736f'); b=car((1.75,-.2,0),-.15,1.35,'#c60f1f'); [plate(x,3.35,t,c,2.9,.75,.44) for x,t,c in((-2.0,'қызылдау','#f4736f'),(1.9,'қып-қызыл','#c60f1f'))]; cam((-.05,-12,2.8),(-.05,0,1.95),44)
def phonesB(p,rot,c,s=1.1,**k):
    P=boy(p,rot,c,sc=s,**k); return P
def s7_phones():
    street(); road(1.4,8); car((3.0,3.4,.03),pi+.1,1.35,'#ffb52e'); boy((-1.4,-.4,0),.35,BL,sc=1.18,mood='smile',arms=[DNL,HEART],look=(.1,-.3)); H=empty((-1.4,-.4,0),.35,1.18); tube([(.6*math.cos(a),.02,2.4+.62*math.sin(a)) for a in np.linspace(.05,pi-.05,20)],.05,mat('#e8425a',.3,coat=.6),H); [cyl((sx*.6,.0,2.36),.17,.13,mat('#e8425a',.3,coat=.6),H,rot=(0,pi/2,0)) for sx in(-1,1)]
    N=mat('#1b2230',.4)
    for x,z in((-.35,3.35),(-2.6,3.3)): sph((x,-.4,z),(.13,.08,.1),N,seg=16); tube([(x+.11,-.4,z),(x+.11,-.4,z+.48),(x+.3,-.4,z+.38)],.03,N)
    cam((.1,-10,2.6),(.1,0,1.85),47)
def s7_light():
    street(); road(1.6,8); tlight((1.4,.2,0),0,1.12,2); boy((-1.2,-.3,0),.2,GR,sc=1.12,mood='laugh',arms=[HEARTL,UP],look=(.4,.4)); boy((3.3,-.2,0),-.25,PK,hair='braids',sc=.95,mood='smile',arms=[DNL,HEART]); car((-4.6,4.2,.03),0,1.1,'#ffb52e'); cam((.5,-10.4,2.8),(.5,0,2.15),46)
def s7_history():
    day(); land(g=(-9,-2.2,-7,14),n=12000); P=mat('#cba877',.95,bump=.5,bscale=8); mesh([(-1.8,-9,.06),(2.4,-9,.06),(1.0,30,.06),(-.1,30,.06)],[(0,1,2,3)],P); mountains(135,55,'#5f7898',hz=HZ); [rock(x,y,s,i) for i,(x,y,s) in enumerate(((2.6,-1.4,.42),(2.75,.6,.36),(2.55,2.4,.3),(-2.0,1.2,.33),(-1.9,3.0,.28)))]
    C=empty((3.6,1.4,0)); st=mat('#c9c4b8',.9,bump=.5); [box((0,0,z),(1.0-.08*i,.9-.08*i,.55),st,C,.05) for i,z in enumerate((.27,.8,1.33,1.86))]; sph((0,0,2.32),(.36,.26,.24),st,C); sph((0,-.02,2.72),(.21,.22,.27),st,C); sph((0,-.24,2.7),(.045,.06,.07),st,C); H=empty((-.2,.3,0),-.0,1.05); h=horse((0,0,0)) if 0 else None
    human((-.4,-.6,.05),.25,1.12,coat='#8a5a2c',trim='#e9c07a',hat=HK,mood='talk',arms=[DNL,OPEN],look=(.5,.1)); tree((-5.2,6,0),4.6,1.0,n=2500); cam((.6,-10.6,2.8),(.6,0,1.7),46)
def bike(p,rot=0,s=1,c='#1f8a70'):
    B=empty(p,rot,s); m=mat(c,.25,coat=.8); k=mat('#23262e',.6); g=mat('#c9d2dc',.2,metal=1)
    for x in(-1.0,1.0): tube([(x+.6*math.cos(a),0,.62+.6*math.sin(a)) for a in np.linspace(0,2*pi,40)],.055,k,B); [tube([(x,0,.62),(x+.56*math.cos(a),0,.62+.56*math.sin(a))],.01,g,B,2) for a in np.linspace(0,2*pi,13)[:-1]]; sph((x,0,.62),.07,g,B,seg=12)
    A,S,H=(-.12,0,.6),(-.35,0,1.35),(.72,0,1.42); [tube(q,.045,m,B) for q in([A,S],[S,H],[A,H],[(-1,0,.62),A],[(-1,0,.62),S],[(1,0,.62),H,(.67,0,1.62)])]; tube([(.55,-.36,1.72),(.67,0,1.64),(.55,.36,1.72)],.04,k,B); sph((-.38,0,1.45),(.24,.13,.07),k,B); cyl(A,.16,.05,g,B,rot=(pi/2,0,0)); return B
def s7_bike():
    street(); road(3.0,8.4); box((0,.3,.0),(80,5.2,.05),mat('#e9dcc4',.85),None,0); bike((1.5,.0,.03),-.12,1.35); boy((-1.3,-.4,.03),.25,OR,sc=1.15,mood='laugh',arms=[UPL,DN],look=(.4,0)); H=empty((-1.3,-.4,.03),.25,1.15); o=sph((0,.1,2.78),(.62,.64,.42),mat('#1f6fd0',.2,coat=1),H); [tube([(x*.9,-.45,2.9),(x,.05,3.2),(x*.9,.6,2.95)],.035,mat('#ffffff',.4),H) for x in(-.22,0,.22)]; cam((.2,-10,2.6),(.2,0,1.75),47)
def s7_transport():
    day(); land(g=(-9,9,3.5,14),n=16000); mountains(135,55,'#5f7898',hz=HZ); road(-2.2,2.8); bus((-2.0,1.3,.03),0,1.0); bike((2.6,-1.1,.03),0,1.0,'#e8425a'); A=empty((1.6,2.0,4.45),(.0,-.16,.12),1.0); w=mat('#ffffff',.2,coat=1); sph((0,0,0),(1.9,.36,.38),w,A); r=mat('#1f6fd0',.3,coat=.7); [mesh([(.5,s*.2,0),(-.3,s*.2,0),(-1.0,s*2.0,.05),(-.6,s*2.0,.05)],[(0,1,2,3)],r,A,smooth=False) for s in(-1,1)]; mesh([(-1.2,0,.2),(-1.75,0,.2),(-1.95,0,.95),(-1.65,0,.95)],[(0,1,2,3)],r,A,smooth=False); [mesh([(-1.35,s*.1,.05),(-1.75,s*.1,.05),(-2.0,s*.75,.1),(-1.8,s*.75,.1)],[(0,1,2,3)],r,A,smooth=False) for s in(-1,1)]; [sph((x,-.33,.1),(.08,.05,.09),mat('#2b4f7a',.1,coat=1),A,seg=12) for x in np.linspace(-1.1,1.2,8)]
    K=empty((4.3,1.9,.03),0,.8); camel((4.6,4.6,0),pi,.95); cam((.5,-11,2.9),(.5,0,2.3),45)
def s7_bus():
    street(); road(1.0,7.6); bus((1.2,2.4,.03),0,1.35); [boy((x,y,.03),r,c,sc=s,hair=h,mood=m,arms=a) for x,y,r,c,s,h,m,a in((-3.0,-.8,.3,GR,.95,'short','laugh',[HEARTL,UP]),(-1.7,-.6,.15,PK,.9,'braids','smile',[DNL,HEART]))]; elder((2.9,-.8,0),-.3,mood='smile',arms=[HEARTL,DN]); cam((.2,-10.6,3.0),(.2,0,1.8),46)
