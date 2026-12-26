"""3-бөлім: отбасылық дәстүрлер"""
from art3d_s2 import *
def dastarkhan(x=0,y=-.6,z=0,w=3.2,d=1.5):
    box((x,y,z+.42),(w,d,.12),mat('#9c5a2c',.45,bump=.2,coat=.3)); [box((x+s*w*.42,y+t*d*.36,z+.2),(.12,.12,.4),mat('#7a4320',.5)) for s in(-1,1) for t in(-1,1)]; box((x,y,z+.49),(w*.98,d*.94,.03),mat('#f6efe0',.9,bump=.2))
    q=random.Random(3)
    for i in(-1,0,1):
        cx=x+i*w*.3; mesh([(cx+r*math.cos(a*pi/16),y+r*math.sin(a*pi/16),z+.5+h) for r,h in((.12,0),(.3,.12),(.33,.14)) for a in range(32)],[(j*32+k,j*32+(k+1)%32,(j+1)*32+(k+1)%32,(j+1)*32+k) for j in(0,1) for k in range(32)],mat('#ffffff',.2,coat=.8))
        for k in range(14): sph((cx+q.uniform(-.2,.2),y+q.uniform(-.2,.2),z+.66+q.uniform(0,.14)),(.085,.07,.06),mat('#e0a045' if i else ('#ffffff','#e33b4e')[k%2],.5,sss=.1),seg=12)
    for i in(-.5,.5): mesh([(x+i*w*.3+r*math.cos(a*pi/12),y-.4+r*math.sin(a*pi/12),z+.5+h) for r,h in((.05,0),(.12,.08),(.14,.15)) for a in range(24)],[(j*24+k,j*24+(k+1)%24,(j+1)*24+(k+1)%24,(j+1)*24+k) for j in(0,1) for k in range(24)],mat('#1f5fbf',.2,coat=.8))
def s3_wedding():
    aul(); p=nat(-.75,0,.15,'#1f5fbf',mood='smile',arms=[DNL,DN]); b=human((.75,0,0),-.15,1,coat='#f6f1e8',trim='#e9b949',hair='braids',hat=('#f6f1e8','#ffffff',.25),mood='smile',arms=[HEARTL,HEART]); hat_stand(.73,3.15,'saukele','#c2334a').location=(.73,-.02,3.0)
    elder((-2.6,.5,0),.3,mood='laugh',arms=[DNL,UP],look=(.5,0)); human((2.6,.5,0),-.3,1.0,coat='#0e7c86',trim='#f6d27a',hair='braids',hat=('#f7f3ea','#f7f3ea',.3),mood='laugh',arms=[UPL,DN],look=(-.5,0)); q=random.Random(5)
    for i in range(46): sph((q.uniform(-3,3),q.uniform(-1.5,.8),q.uniform(3.2,4.9)),q.uniform(.045,.08),mat(q.choice(('#ffd23f','#ffffff','#e33b4e','#35a7c9')),.3,metal=.3),seg=8)
    cam((0,-12.4,2.5),(0,0,2.45),48,4)
def s3_tusau():
    aul(); human((0,.0,0),0,.68,coat='#1f8a70',trim='#f6d27a',hat=HK,mood='laugh',arms=[UPL,UP]); pts=[(-.17,-.32,.22),(0,-.42,.12),(.17,-.32,.22)]
    for i in range(12): t=i/11; a=(-.2+.4*t,-.36-.05*math.sin(t*pi),.24-.1*math.sin(t*pi)); sph(a,.035,mat('#ffffff' if i%2 else '#1b1b22',.7),seg=10)
    human((-1.75,.1,0),.4,1.03,coat='#8e2f2a',trim='#f0c14b',hair='braids',hat=('#f7f3ea','#f7f3ea',.3),mood='smile',arms=[DNL,((.55,-.35,1.2),(.6,-.8,1.15))],look=(.6,-.4)); elder((1.75,.1,0),-.4,sc=1.03,mood='laugh',arms=[((-.55,-.35,1.2),(-.6,-.8,1.15)),HEART],look=(-.6,-.4)); cam((0,-10.8,2.3),(0,0,1.85),48,4)
def s3_asar():
    day(); land(False); mountains(135,55,'#5f7898',hz=HZ); br=mat('#c78a55',.9,bump=.5,vary=.15); q=random.Random(2)
    for j in range(6):
        for i in range(9):
            x=-2.1+.53*i+(.26 if j%2 else 0)
            if 3.3-.3*max(0,j-3)-(x+2.1)*.28*max(0,j-2)>0 and not(.2<x<1.3 and j<5): box((x,1.6,.17+.33*j),(.5,.42,.3),mat(q.choice(('#c78a55','#bb7c48','#d29a66')),.9,bump=.5,vary=.1),None,.03)
    for i in range(3): [box((3.4+.52*k,.9+.02*i,.16+.32*i),(.48,.4,.3),br,None,.03) for k in range(3-i)]
    nat(-2.6,.1,.35,'#1f5fbf',mood='smile',arms=[OPENL,((.6,-.3,1.35),(.55,-.75,1.45))]); box((-2.3,-.75,1.6),(.55,.3,.26),br,None,.03); boy((-.6,-.5,0),.1,GR,mood='laugh',arms=[((-.55,-.35,1.2),(-.4,-.75,1.15)),((.55,-.35,1.2),(.4,-.75,1.15))]); box((-.6,-1.3,1.2),(.6,.34,.28),br,None,.03); nat(1.3,-.1,-.1,'#8e5a2a',mood='talk',arms=[DNL,UP]); boy((2.9,-.3,0),-.35,PK,hair='braids',mood='smile',sc=.92,arms=[HEARTL,HEART]); cam((0,-12.4,2.7),(.2,0,2.0),47,4)
def s3_besik():
    tent(); wd=mat('#c2773a',.4,bump=.2,coat=.4); B=empty((-1.25,-.2,.08))
    for s in(-1,1): tube([(s*.85,-.45*math.cos(a)*1.2,.42-.36*math.sin(a)) for a in np.linspace(.15,pi-.15,14)],.07,wd,B); [tube([(s*.85,t*.38,.25),(s*.85,t*.42,1.35)],.06,wd,B) for t in(-1,1)]; tube([(s*.85,-.42,1.35),(s*.85,0,1.55),(s*.85,.42,1.35)],.06,wd,B)
    tube([(-.95,0,1.6),(.95,0,1.6)],.07,wd,B); box((0,0,.62),(1.7,.72,.16),wd,B); cl=mat('#d23a5c',.9,sheen=.6,bump=.3); blob([((-.1,0,.85),.3,(.55,0,.82),.25)],cl,B,.05,4); sk=mat(SKIN,.5,sss=.3); sph((-.5,-.05,.95),(.27,.25,.25),sk,B); sph((-.5,.02,1.0),(.28,.25,.25),mat('#ffffff',.9,sheen=.5),B); bk=mat('#1a0d08',.2); [tube([(-.5+a*.1-.045,-.29,.96),(-.5+a*.1,-.3,.935),(-.5+a*.1+.045,-.29,.96)],.01,bk,B,2) for a in(-1,1)]
    for i in range(5): tube([(.2+.16*i,-.05,1.6),(.2+.16*i,-.12,1.35)],.015,mat('#e9b949',.4,metal=.6),B,2); sph((.2+.16*i,-.12,1.3),.055,mat(('#35a7c9','#e33b4e','#ffd23f')[i%3],.3,coat=.6),B,seg=12)
    human((1.05,.2,.05),-.45,1.0,coat='#5b2a86',trim='#f0c14b',hat=('#f7f3ea','#f7f3ea',.3),hair='braids',mood='talk',arms=[((-.6,-.35,1.25),(-.75,-.8,1.4)),HEART],look=(-.6,-.5)); boy((2.55,.5,.05),-.4,OR,sc=.85,mood='smile',arms=[DNL,HEART],look=(-.6,0)); cam((.1,-10.4,2.6),(.1,0,1.85),46)
def s3_ashamai():
    aul(); h=horse((.2,.9,0),.15,.82,run=False,tack=True,coat='#c08a4e'); K=human((.05,.88,1.22),.65,.66,coat='#c2334a',trim='#f6d27a',hat=HK,ride=True,mood='laugh',arms=[((-.55,-.35,1.35),(-.2,-.75,1.3)),UP]); elder((2.55,.1,0),-.45,sc=1.0,mood='smile',arms=[OPENL,DN],look=(-.6,.2)); human((-2.4,.1,0),.4,1.0,coat='#0e7c86',trim='#f6d27a',hair='braids',hat=('#f7f3ea','#f7f3ea',.3),mood='laugh',arms=[DNL,UP],look=(.6,.3)); cam((0,-12,2.5),(.1,0,2.1),48,4)
def s3_nauryz():
    aul(); dastarkhan(0,-1.0,0,3.8,1.4); E=empty((0,-.95,.5)); pr=[(.18,0),(.42,.12),(.5,.32),(.46,.5),(.5,.52)]; mesh([(r*math.cos(a*pi/24),r*math.sin(a*pi/24),z) for r,z in pr for a in range(48)],[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(4) for i in range(48)],mat('#8e2f2a',.35,coat=.6),E); sph((0,0,.44),(.45,.45,.04),mat('#fffdf5',.4),E)
    nat(-1.9,.3,.2,'#1f5fbf',mood='laugh',arms=[UPL,HEART]); nat(-.62,.45,.05,'#c22f63','f',mood='smile',arms=[HEARTL,HEART]); elder((.7,.45,0),-.05,sc=1.0,mood='smile',arms=[HEARTL,HEART]); nat(1.95,.3,-.2,'#0e7c86','f',mood='laugh',arms=[HEARTL,UP]); 
    for s in(-1,1): tree((s*5.0,4,0),4.2,1,('#f2a7bd','#f8c9d6','#fbe3ea'),seed=6+s)
    cam((0,-12,2.9),(0,0,2.1),48,4)
