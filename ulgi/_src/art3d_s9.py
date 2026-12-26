"""9-бөлім: аспан әлемі"""
from art3d_s8 import *
def nland(): 
    world('#0a1740','#3a568f',.55); sun((.9,0,-.6),1.5,'#a9c4ff',.02); ground('#4f7f4a',hz=('#2b437c',30,240)); grass((-9,9,-5,12),24000,cols=('#3f7a3a','#5b9147','#76a552'),fl=40); mountains(135,48,'#4d6391',hz=('#33508c',60,420)); q=random.Random(5); m=mat('#ffffff',1,emit=7)
    for i in range(190): x,z=q.uniform(-130,130),q.uniform(30,135); sph((x,190,z),q.uniform(.12,.36),m,seg=6)
    area((-4,-7,6),(0,0,2),420,4,'#ffd9b0')
def scope(p,rot=0,s=1):
    T=empty(p,rot,s); w=mat('#f2f4f8',.2,coat=.8); k=mat('#2b3350',.35); [tube([(0,0,1.35),(.65*math.cos(a),.65*math.sin(a),0)],.05,mat('#b9773f',.45),T) for a in(-pi/2,pi/6,5*pi/6)]; B=empty((0,0,1.55),(0,-.65,0),1,T); cyl((.25,0,0),.2,1.7,w,B,rot=(0,pi/2,0)); cyl((1.12,0,0),.26,.22,k,B,rot=(0,pi/2,0)); cyl((-.72,0,0),.11,.35,k,B,rot=(0,pi/2,0)); cyl((.1,-.02,0),.215,.12,mat('#e8425a',.3),B,rot=(0,pi/2,0)); return T
def planet(x,y,z,r,c,ring=None,spots=()):
    sph((x,y,z),r,mat(c,.5,vary=.12,bump=.15,bscale=6),seg=48); [sph((x+r*.93*math.sin(a),y-r*.93*math.cos(a)*math.cos(b),z+r*.93*math.sin(b)),r*k,mat(d,.6),seg=16) for a,b,k,d in spots]
    if ring: n=64; mesh([(x+R*math.cos(t),y+R*math.sin(t)*.9,z+R*math.cos(t)*.22+R*math.sin(t)*.22) for R in(r*1.35,r*2.0) for t in np.linspace(0,2*pi,n+1)[:-1]],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat(ring,.4,metal=.3))
def s9_sky(): 
    nland(); [boy((x,-.2,0),r,c,sc=1.05,hair=h,mood='smile',arms=a,head=(-.32,0,0),look=(0,.5)) for x,r,c,h,a in((-1.4,.2,BL,'short',[DNL,UP]),(.6,-.1,PK,'braids',[HEARTL,DN]))]; yurt((5.6,7.5,ground_z(5.6,7.5)),-.3,1.0,3); point((4.2,4.4,1.3),130,.5,'#ff9a3c'); S=mat('#fff0a8',.3,emit=4); sph((-.1,60,20.5),.9,S,seg=16); [sph((-.1,60,20.5),(.15,.15,2.6),S,seg=10),sph((-.1,60,20.5),(2.6,.15,.15),S,seg=10)]; cam((0,-10.5,2.0),(0,0,2.65),42)
def s9_seven():
    nland(); P=[(-19,20.5),(-13.5,22.8),(-8.5,21.4),(-3,20),(-1.8,16.2),(5.2,15.6),(6.6,20.6)]; S=mat('#fff0a8',.3,emit=5); [sph((x,60,z),.6,S,seg=16) for x,z in P]; [tube([(P[a][0],60,P[a][1]),(P[b][0],60,P[b][1])],.09,mat('#bcd4ff',.5,emit=1.2)) for a,b in((0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,3))]; elder((1.7,-.2,0),-.2,mood='talk',arms=[OPENL,UP]); boy((-.6,-.3,0),.2,GR,sc=.86,mood='laugh',arms=[UPL,HEART],head=(-.2,0,0)); horse((-3.9,4.5,0),.4,.85,run=False,tack=False); cam((0,-10.5,2.0),(0,0,2.75),42)
def s9_star():
    nland(); yurt((-4.4,5.5,ground_z(-4.4,5.5)),.35,1.0,3); point((-3.0,2.6,1.3),130,.5,'#ff9a3c'); human((.9,-.3,0),.1,1.15,coat='#2b3f8f',trim='#f0c14b',hat=HK,beard='#f2f2ee',age=1,mood='smile',arms=[HEARTL,UP],look=(.2,.5)); S=mat('#fff0a8',.3,emit=4); [sph((x,60,z),r,S,seg=14) for x,z,r in((14,20,1.0),(9,17,.4),(20,17,.45),(18,23,.4),(-3,21,.45),(-9,18,.35))]; sph((14,60,20),(.16,.16,3.0),S,seg=10); sph((14,60,20),(3.0,.16,.16),S,seg=10); cam((.4,-10.5,2.0),(.4,0,2.65),42)
def s9_planets():
    night('#101a4d','#4a3f9f','#23286a'); stars(70,6.2,.4,5.4,2.4,3); sph((-6.0,1.2,2.4),2.35,mat('#ffb52e',.5,emit=1.8,bump=.3,bscale=5),seg=64); L=[(-3.25,.16,'#b9a58c'),(-2.55,.26,'#eec27a'),(-1.7,.29,'#3f8fe0'),(-.85,.2,'#d9552e'),(.55,.78,'#d9a878'),(2.35,.6,'#ecd39a'),(3.65,.4,'#8fdbe0'),(4.6,.38,'#4a6fe0')]
    for i,(x,r,c) in enumerate(L): planet(x*.86-.15,0,2.4+.16*math.sin(i*1.4),r,c,'#d9b877' if i==5 else None,((.4,.25,.35,'#5fae45'),(-.3,-.2,.3,'#5fae45')) if i==2 else ((.3,-.25,.22,'#c25a3a'),) if i==4 else ())
    cam((0,-11,2.5),(0,0,2.4),44)
def s9_numbers():
    studio('#a9b8f5','#f5f7ff','#c3cdf6','#98a9f0'); [cube(x,z,t,c,s,r=r) for x,z,t,c,s,r in((-3.0,.72,'5','#e8425a',1.4,.05),(-1.35,.62,'8','#ffb52e',1.2,-.08),(-2.2,1.95,'3','#2f9e63',1.2,.1))]; [plate(1.7,z,t,c,3.6,.72,.42) for z,t,c in((3.7,'бесінші','#e8425a'),(2.72,'бесеу','#2f9e63'),(1.74,'бес-бестен','#1f6fd0'),(.76,'бестен бір','#8a5fd0'))]; cam((-.3,-10.8,2.6),(-.3,0,2.05),46)
def s9_scope():
    nland(); scope((1.35,-.2,0),.0,1.35); boy((-.85,-.2,0),.45,OR,sc=1.12,mood='smile',arms=[DNL,OPEN],look=(.5,.2)); sph((-15,60,19),3.8,mat('#fff2cf',.8,emit=1.6,bump=.8,bscale=3),seg=48); [sph((-15+x*.9,56.7,19+z*.9),(r,.3,r),mat('#e3d2a5',.9,emit=.9),seg=20) for x,z,r in((-1.4,.9,.7),(1.2,-.6,.9),(.3,1.9,.45),(-.9,-1.6,.5))]; cam((.3,-10.5,2.0),(.3,0,2.65),42)
def s9_rocket():
    street(); rocket((1.8,.3,1.0),0,1.65); [blob([((1.8+x,.2,.35),r,(1.8+x*1.4,.0,.3),r)],mat('#ffffff',.9),None,.07,5) for x,r in((-.8,.42),(.8,.42),(0,.4),(-1.4,.28),(1.4,.28))]; [boy((x,-.7,0),r,c,sc=.92,hair=h,mood='laugh',arms=a,look=(.4,.4)) for x,r,c,h,a in((-2.9,.3,GR,'short',[UPL,UP]),(-1.2,.2,PK,'braids',[HEARTL,UP]))]; cam((0,-11,2.7),(0,0,2.25),46)
def s9_moon():
    night('#0f1950','#5a4fb5','#272d74'); stars(80,6,1.6,5.8,2.6,8); n=48; m=mat('#d6d2c8',.95,bump=.9,bscale=3); sph((0,2,-6.6),(12,9,7.3),m,seg=96); [ (cyl((x,y,z),r,.1,mat('#b7b2a6',.95,bump=.5)),tube([(x+r*math.cos(t),y+r*math.sin(t),z+.06) for t in np.linspace(0,2*pi,30)],.09,m)) for x,y,z,r in((3.0,-.9,.06,.55),(-3.0,-.4,.17,.45))]; planet(3.2,2.0,4.0,.95,'#3f8fe0',None,((.3,.3,.4,'#5fae45'),(-.4,-.2,.35,'#5fae45'),(.1,.75,.3,'#ffffff')))
    P=boy((-.5,-.7,.35),.15,'#eef1f5',sc=1.1,mood='laugh',arms=[HEARTL,UP]); H=empty((-.5,-.7,.35),.15,1.1); g=bpy.data.materials.new('glass'); g.use_nodes=True; b=g.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(1,1,1,1); b.inputs['Roughness'].default_value=.02; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.02; sph((0,0,2.42),.92,g,H,seg=48); tube([(.62*math.cos(t),.55*math.sin(t),1.72) for t in np.linspace(0,2*pi,30)],.09,mat('#c9d2dc',.2,metal=.9),H); box((0,.55,1.3),(.7,.3,.85),mat('#d5dbe4',.4,coat=.4),H,.1)
    F=empty((1.35,-.6,.25)); tube([(0,0,0),(0,0,2.1)],.04,mat('#c9d2dc',.2,metal=1),F); mesh([(.03,0,1.3),(1.25,0,1.3),(1.25,0,2.05),(.03,0,2.05)],[(0,1,2,3)],mat('#ff8a3e',.6),F,smooth=False); 0; cam((0,-10.8,2.8),(0,0,2.35),45)
