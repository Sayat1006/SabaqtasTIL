"""8-бөлім: адамның сырт келбеті мен мінезі"""
from art3d_s7 import *
def s8_mirror():
    studio('#f7c9b8','#fff6f1','#efc9b6','#f2b7a2'); g=mat('#e0a83a',.2,metal=1); M=empty((1.45,.5,0)); sph((0,0,2.0),(1.12,.09,1.72),g,M); sph((0,-.05,2.0),(.98,.08,1.56),mat('#cfe9f5',.12,coat=1),M); [tube([(s*.4,.1,.5),(s*.9,-.2,.05)],.07,g,M) for s in(-1,1)]; H=empty((1.45,.42,.62),0,.82); boy((1.45,.62,.55),0,GR,sc=.86,mood='smile',arms=[UPL,DN]) ; boy((-1.35,-.4,0),.35,GR,sc=1.15,mood='smile',arms=[DNL,UP],look=(.5,.1)); cam((0,-10.6,2.5),(0,0,1.9),47)
def pup(p,rot=0,s=1,c='#d79a55'): 
    B=beast(p,rot,s,c,.7,.62,.27,(.62,.98),(.27,.24,.22),None,.1,ear=.02,muzzle='#f7ead2'); [sph((.52,y*.24,.98),(.08,.05,.18),mat('#7a4a24',.8),B) for y in(-1,1)]; return B
def s8_boots():
    studio('#a8d3c4','#f2fbf7','#c2e0d5','#96c7b5'); boy((-1.1,-.3,0),.15,BL,sc=1.2,mood='smile',arms=[HEARTL,HEART],look=(.4,-.4)); mu=mat('#7a5233',.95); [sph((x,-.95+.1*i,z),(r,.05,r*.8),mu,seg=14) for i,(x,z,r) in enumerate(((-1.35,.95,.1),(-.8,.7,.08),(-1.5,1.35,.07)))]; pup((1.2,-.3,0),-.35,1.5); [sph((x,y,.03),(a,b,.03),mu) for x,y,a,b in((.1,-1.2,.5,.3),(-2.4,-.9,.3,.2))]; cam((0,-10,2.4),(0,0,1.7),48)
def s8_friends():
    day(); land(g=(-9,9,-5,14),n=30000); mountains(135,55,'#5f7898',hz=HZ); tree((-4.4,5,0),5,1.1,n=3500); box((0,.35,.75),(5.4,1.0,.14),mat('#b9713a',.6,bump=.2),None,.04); [box((x,.35,.35),(.16,.8,.7),mat('#5b4331',.7),None,.02) for x in(-2.3,2.3)]; [boy((x,-.55,0),r,c,sc=.98,hair=h,mood=m,arms=a,look=l) for x,r,c,h,m,a,l in((-2.5,.3,GR,'short','laugh',[HEARTL,OPEN],(.5,0)),(-.85,.1,PK,'braids','smile',[DNL,HEART],(-.3,0)),(.85,-.1,BL,'short','laugh',[HEARTL,UP],(.2,0)),(2.5,-.3,VI,'braids','talk',[OPENL,DN],(-.5,0)))]; cam((0,-10.6,2.7),(0,0,1.7),46)
def s8_style():
    studio('#ffd0dd','#fff7fa','#f3c6d2','#f9b6c8'); g=mat('#c9d2dc',.2,metal=1); tube([(.2,.4,.05),(.2,.4,3.1),(3.6,.4,3.1),(3.6,.4,.05)],.06,g,smooth=False)
    for i,c in enumerate(('#e8425a','#ffc233','#2f9e63','#1f6fd0','#8a5fd0')):
        x=.65+.63*i; m=mat(c,.8,sheen=.4,bump=.2); tube([(x,.4,3.1),(x,.4,2.92)],.02,g); E=empty((x,.4,0),(0,0,.95)); body([(-.38,1.5),(.38,1.5),(.32,2.75),(.12,2.9),(-.12,2.9),(-.32,2.75)],.2,m,E,.05); [tube([(s*.3,0,2.7),(s*.5,0,1.95)],.09,m,E) for s in(-1,1)]
    boy((-2.6,-.3,0),.25,PK,hair='braids',sc=1.12,mood='laugh',arms=[HEARTL,UP],look=(.5,0)); boy((-.75,-.4,0),-.2,VI,hair='braids',sc=1.12,mood='talk',arms=[OPENL,DN],look=(-.4,.0)); cam((.3,-10.8,2.6),(.3,0,1.95),46)
def face(x,z,c,mood,s=1):
    F=empty((x,0,z),0,s); sph((0,0,0),(.8,.45,.8),mat(c,.3,coat=.8),F,seg=48); K=mat('#1b2230',.3,coat=.5); W=mat('#ffffff',.3); 
    [sph((e*.28,-.42,.16),(.1,.05,.14 if mood!='calm' else .03),K,F,seg=16) for e in(-1,1)]
    p={'joy':(-.12,-.3),'calm':(-.24,-.3),'sad':(-.36,-.2),'angry':(-.36,-.26)}[mood]; tube([(-.3,-.41,p[0]),(-.15,-.46,(p[0]+p[1])/2+(p[1]-p[0])*.3),(0,-.47,p[1]),(.15,-.46,(p[0]+p[1])/2+(p[1]-p[0])*.3),(.3,-.41,p[0])],.04,K,F)
    if mood in('angry','sad'): [tube([(e*.44,-.36,.46 if mood=='angry' else .34),(e*.16,-.42,.32 if mood=='angry' else .46)],.04,K,F) for e in(-1,1)]
    return F
def s8_masks():
    studio('#b9c6f7','#f6f8ff','#ccd6f7','#a9b8f2'); [face(x,z,c,m,1.0) for x,z,c,m in((-2.7,3.3,'#ffd23f','joy'),(-.9,3.75,'#ff6b57','angry'),(.95,3.75,'#7fd0a5','calm'),(2.75,3.3,'#6fb4f0','sad'))]; boy((-.95,-.4,0),.15,GR,sc=1.0,mood='laugh',arms=[UPL,HEART]); boy((.95,-.4,0),-.15,PK,hair='braids',sc=1.0,mood='smile',arms=[HEARTL,UP]); cam((0,-11,2.7),(0,0,2.25),47)
def s8_storm():
    studio('#8c9fc4','#e8eef9','#a7b7d6','#8297c0'); boy((0,-.5,0),0,BL,sc=1.12,mood='smile',arms=[HEARTL,HEART]); S=empty((-2.4,.4,3.3)); sph((0,0,0),.62,mat('#ffd23f',.3,emit=1.0),S); [tube([(.8*math.cos(a),0,.8*math.sin(a)),(1.08*math.cos(a),0,1.08*math.sin(a))],.06,mat('#ffae2e',.4,emit=.6),S) for a in np.linspace(0,2*pi,11)[:-1]]
    blob([((1.8,.4,3.4),.42,(3.0,.4,3.4),.45),((2.2,.4,3.75),.46,(2.7,.4,3.75),.46)],mat('#6b7690',.9),None,.06,6); z=mat('#ffd23f',.3,emit=2); mesh([(2.5,.0,3.05),(2.15,.0,2.35),(2.42,.0,2.4),(2.2,.0,1.75),(2.75,.0,2.6),(2.48,.0,2.55),(2.75,.0,3.05)],[(0,1,2,5,6),(2,3,4,5)],z,smooth=False); [tube([(x,.3,2.8),(x-.1,.3,2.5)],.035,mat('#5aa9e6',.2,coat=1)) for x in(1.75,2.05,2.95,3.2)]; cam((0,-10.8,2.6),(0,0,2.1),47)
def s8_tree():
    day(); land(g=(-9,9,-5,14),n=32000); mountains(135,55,'#5f7898',hz=HZ); cyl((-.6,.0,2.2),.42,4.4,mat('#7a5a3c',.9,bump=.8,bscale=12),r2=.3); [blob([((-.6+x,0,z),r,(-.6+x*.7,.2,z+.4),r)],mat(c,.9,bump=.8,bscale=8),None,.08,4) for x,z,r,c in((-1.1,4.7,.9,'#5f9a35'),(1.1,4.7,.9,'#6fae3e'),(0,5.3,1.0,'#7fbd48'))]; boy((-1.5,-.25,0),.55,OR,sc=.95,mood='surprise' if 0 else 'talk',arms=[DNL,HEART],look=(.6,0)); human((2.3,1.2,0),.5,.98,coat='#5b6b8c',trim='#c9d2dc',kind='boy',hair='short',mood='talk',arms=[HEARTL,OPEN]); human((3.7,1.0,0),-.4,.95,coat='#a03a5b',trim='#f0d9b0',kind='girl',hair='braids',mood='smile',arms=[OPENL,DN]); cam((.7,-10.6,2.7),(.7,0,2.0),46)
def s8_four():
    studio('#ffe1a8','#fffaf0','#f3dcae','#f9cf86'); [boy((x,-.3,0),r,c,sc=1.0,hair=h,mood=m,arms=a) for x,r,c,h,m,a in((-3.0,.2,'#f0b429','short','laugh',[UPL,UP]),(-1.0,.1,'#e8425a','braids','talk',[HEARTL,UP]),(1.0,-.1,'#2f9e63','short','smile',[HEARTL,HEART]),(3.0,-.2,'#1f6fd0','braids','sleep',[DNL,DN]))]; [face(x,3.7,c,m,.62) for x,c,m in((-3,'#ffd23f','joy'),(-1,'#ff6b57','angry'),(1,'#7fd0a5','calm'),(3,'#6fb4f0','sad'))]; cam((0,-11.4,2.6),(0,0,2.0),46)
def s8_plan():
    studio('#a9dbe6','#f2fcff','#bfe3ea','#96cfdc'); box((1.25,.4,2.25),(2.9,.12,2.9),mat('#ffffff',.6),None,.05); box((1.25,.3,3.42),(2.9,.12,.55),mat('#e8425a',.4,coat=.4),None,.05); [sph((x,.2,3.7),(.07,.07,.14),mat('#c9d2dc',.2,metal=1)) for x in(.3,1.25,2.2)]; G=mat('#2f9e63',.4); L=mat('#c3ccd6',.6)
    for i in range(4): z=2.8-.5*i; box((.25,.31,z),(.32,.05,.32),mat('#dff3e6',.5),None,.04); tube([(.13,.26,z),(.23,.26,z-.1),(.42,.26,z+.16)],.035,G) if i<3 else None; box((1.55,.31,z),(1.8-.3*(i%2),.04,.12),L,None,.03)
    boy((-1.65,-.3,0),.3,GR,sc=1.18,mood='laugh',arms=[HEARTL,OPEN],look=(.5,.2)); cam((0,-10.4,2.5),(0,0,1.95),47)
