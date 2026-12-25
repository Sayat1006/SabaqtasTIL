"""3D сурет кітапханасы (Blender bpy, Cycles). Алды жағы −Y, бойы ~3 бірлік."""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector as V, Matrix, noise, Euler
R=random.Random(7); pi=math.pi
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear()
M={}
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(col,rough=.6,sss=0,metal=0,emit=0,bump=0,bscale=40,sheen=0,vary=0,haze=None,coat=0):
    k=(col,rough,sss,metal,emit,bump,bscale,sheen,vary,haze,coat)
    if k in M: return M[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); L=n.links.new; c=hexc(col)
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.35,.12,.06); b.inputs['Subsurface Scale'].default_value=.25
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if bump or vary:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bscale; t.inputs['Detail'].default_value=5
        tc=n.nodes.new('ShaderNodeTexCoord'); L(tc.outputs['Object'],t.inputs['Vector'])
        if bump:
            u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.03; L(t.outputs[0],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal'])
        if vary:
            t2=n.nodes.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=bscale/6; L(tc.outputs['Object'],t2.inputs['Vector'])
            h=n.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=c; mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=1-vary; mr.inputs['To Max'].default_value=1+vary
            L(t2.outputs[0],mr.inputs['Value']); L(mr.outputs[0],h.inputs['Value']); L(h.outputs[0],b.inputs['Base Color'])
    if haze: addhaze(m,*haze)
    M[k]=m; return m
def addhaze(m,col,d0,d1,mx=.9):
    n=m.node_tree; L=n.links.new; o=next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL'); src=o.inputs['Surface'].links[0].from_socket
    cd=n.nodes.new('ShaderNodeCameraData'); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=d0; mr.inputs['From Max'].default_value=d1; mr.inputs['To Max'].default_value=mx
    e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=hexc(col); mx_=n.nodes.new('ShaderNodeMixShader')
    L(cd.outputs['View Distance'],mr.inputs['Value']); L(mr.outputs[0],mx_.inputs[0]); L(src,mx_.inputs[1]); L(e.outputs[0],mx_.inputs[2]); L(mx_.outputs[0],o.inputs['Surface'])
def add(ob,par=None):
    bpy.context.scene.collection.objects.link(ob)
    if par: ob.parent=par
    return ob
def mesh(vs,fs,m,par=None,smooth=True,loc=(0,0,0)):
    d=bpy.data.meshes.new('x'); d.from_pydata([tuple(v) for v in vs],[],fs); d.materials.append(m)
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    d.update(); o=add(bpy.data.objects.new('x',d),par); o.location=loc; return o
def empty(loc=(0,0,0),rot=0,sc=1,par=None):
    o=add(bpy.data.objects.new('e',None),par); o.location=loc; o.rotation_euler=(0,0,rot) if not hasattr(rot,'__len__') else rot; o.scale=(sc,)*3; return o
def mod(o,t,**k):
    m=o.modifiers.new(t,t); [setattr(m,a,b) for a,b in k.items()]; return m
_S={}
def sph(c,r,m,par=None,rot=(0,0,0),seg=32):
    if seg not in _S:
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1); _S[seg]=([v.co.copy() for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces]); bm.free()
    o=mesh(*_S[seg],m,par,loc=c); o.scale=r if hasattr(r,'__len__') else (r,)*3; o.rotation_euler=rot; return o
def box(c,s,m,par=None,bev=.04,rot=(0,0,0)):
    a,b,d=[x/2 for x in s]; vs=[(x,y,z) for x in(-a,a) for y in(-b,b) for z in(-d,d)]
    o=mesh(vs,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,par,smooth=False,loc=c); o.rotation_euler=rot
    if bev: mod(o,'BEVEL',width=bev,segments=4)
    return o
def tube(pts,r,m,par=None,res=6,smooth=True):
    """қисық түтік; r – сан не нүкте сайынғы радиус"""
    d=bpy.data.curves.new('c','CURVE'); d.dimensions='3D'; d.bevel_depth=1; d.bevel_resolution=res; d.use_fill_caps=True; d.resolution_u=8
    s=d.splines.new('NURBS' if smooth else 'POLY'); s.points.add(len(pts)-1); rr=r if hasattr(r,'__len__') else [r]*len(pts)
    for p,q,w in zip(s.points,pts,rr): p.co=(*q,1); p.radius=w
    if smooth: s.use_endpoint_u=True; s.order_u=min(4,len(pts))
    d.materials.append(m); return add(bpy.data.objects.new('c',d),par)
def blob(parts,m,par=None,vox=.05,sm=8,loc=(0,0,0)):
    """parts: [(p0,r0,p1,r1)] дөңгелек конустар → біртұтас тегіс дене"""
    bm=bmesh.new()
    for p0,r0,p1,r1 in parts:
        p0,p1=V(p0),V(p1); L=(p1-p0).length; n=max(1,int(L/(min(r0,r1)*.35)))
        for i in range(n+1):
            t=i/n; bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r0+(r1-r0)*t,matrix=Matrix.Translation(p0.lerp(p1,t)))
    d=bpy.data.meshes.new('b'); bm.to_mesh(d); bm.free(); d.materials.append(m); o=add(bpy.data.objects.new('b',d),par); o.location=loc
    x=mod(o,'REMESH',mode='VOXEL',voxel_size=vox,use_smooth_shade=True); mod(o,'SMOOTH',factor=.5,iterations=sm); mod(o,'SUBSURF',levels=1,render_levels=1); return o
def text(t,size,m,loc,rot=(pi/2,0,0),par=None,ext=.03,font='/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf',align='CENTER'):
    d=bpy.data.curves.new('t','FONT'); d.body=t; d.font=bpy.data.fonts.load(font,check_existing=True); d.size=size; d.extrude=ext; d.bevel_depth=min(.012,ext*.4); d.align_x=align; d.align_y='CENTER'; d.materials.append(m)
    o=add(bpy.data.objects.new('t',d),par); o.location=loc; o.rotation_euler=rot; return o
# ───── адам ─────
SKIN='#e8a982'; HAIR='#1c1210'
def human(loc,rot=0,sc=1,coat='#1f5fbf',trim='#e9b949',kind='chapan',hat=None,hair='short',mood='smile',beard=None,arms=None,belt='#7a2e1d',head=(0,0,0),ride=False,age=0,look=(0,0),pants='#2b3350',fist=(0,0)):
    P=empty(loc,rot,sc); cl=mat(coat,.85,bump=.25,bscale=60,sheen=.35,vary=.07); tr=mat(trim,.45,bump=.15,bscale=90,metal=.25); sk=mat(SKIN,.5,sss=.25); modern=kind!='chapan'
    lo=.42 if not ride else 1.0
    def rad(th,z):
        u=(z-lo)/(1.86-lo)
        if modern: b=.43-.02*math.sin(u*pi)+(.04 if u<.12 else 0); 
        else: b=.45+(.27 if not ride else .16)*(1-u)**1.5+(.035*math.sin(9*th)+.02*math.sin(5*th+1))*(1-u)**1.2
        if u>.8: b*=math.cos((u-.8)/.2*1.12)**.75
        return max(b,.05)
    def pt(th,z,o=0): r=rad(th,z)+o; return (r*math.sin(th),-r*.86*math.cos(th),z)
    def patch(t0,t1,z0,z1,o,m,nt=60,nz=30):
        vs=[pt(t0+(t1-t0)*i/nt,z0+(z1-z0)*j/nz,o) for j in range(nz+1) for i in range(nt+1)]; W=nt+1
        ob=mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(nz) for i in range(nt)],m,P); mod(ob,'SOLIDIFY',thickness=.03,offset=1); return ob
    zlo=lo if not modern else .82
    patch(0,2*pi,zlo,1.86,0,cl,120,40)
    if not modern:
        patch(0,2*pi,lo,lo+.13,.012,tr,120,4); patch(-.13,.13,lo,1.72,.02,tr,6,40)
        b=mat(belt,.5,bump=.2); patch(0,2*pi,1.12,1.24,.03,b,80,4); sph(pt(0,1.18,.06),(.1,.05,.1),mat('#f3cf6b',.25,metal=.9),P)
        for s in(-1,1):  # қошқар мүйіз
            for z0,k in((lo+.36,1),(1.5,.7)):
                q=[]
                for i in range(26):
                    a=i/25*2.6*pi; rr=.13*k*(1-i/30); q.append(pt(s*(.42*(1 if k==1 else .8)+rr*math.cos(a)),z0+rr*math.sin(a),.035))
                tube(q,.014*k+.004,tr,P,2)
    else:
        w=mat('#f7f5ee',.8); patch(-.26,.26,1.3,1.8,.012,w,12,20)
        for s in(-1,1): tube([pt(s*.05,1.52,.05),pt(s*.3,1.68,.05),pt(s*.55,1.8,.06)],[.02,.05,.03],w,P)
        for i in(1.05,1.2,): sph(pt(0,i,.03),.028,mat(trim,.3,metal=.6),P,seg=12)
        if kind=='girl':
            pl=mat(pants,.85,bump=.2,sheen=.2); W=121; vs=[]
            for j in range(12):
                for i in range(W):
                    th=2*pi*i/120; r=.42+.03*j+.028*(j/11)*(1 if (i//5)%2 else -1); vs.append((r*math.sin(th),-r*.9*math.cos(th),.95-.043*j))
            o=mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(11) for i in range(120)],pl,P); mod(o,'SOLIDIFY',thickness=.02)
    # аяқ
    bt=mat('#3b2014' if not modern else '#23252e',.35,coat=.4); pt_=mat(pants if kind!='girl' else '#f2f2f2',.8)
    if not ride:
        for s in(-1,1):
            tube([(s*.2,0,1.0),(s*.21,0,.55),(s*.21,0,.12)],[.19,.16,.14] if kind!='girl' else [.13,.12,.1],pt_,P)
            blob([((s*.22,.05,.12),.13,(s*.24,-.24,.09),.11),((s*.22,.03,.12),.13,(s*.21,.02,.5 if not modern else .14),.15 if not modern else .12)],bt,P,.03,4)
    else:
        for s in(-1,1):
            tube([(s*.22,0,1.1),(s*.52,-.28,1.0),(s*.62,-.3,.6),(s*.6,-.05,.22)],[.25,.24,.18,.14],mat(pants,.8),P)
            blob([((s*.6,-.02,.3),.15,(s*.6,.02,.05),.13),((s*.6,.02,.05),.13,(s*.63,-.26,0),.1)],bt,P,.03,4)
    # қол
    arms=arms or [((-.62,-.05,1.2),(-.6,-.22,.86)),((.62,-.05,1.2),(.6,-.22,.86))]; hands=[]
    for i,(e,h) in enumerate(arms):
        s=-1 if i==0 else 1; sh=(s*.34,0,1.62); e,h=V(e),V(h); d=(h-e).normalized()
        tube([sh,V(sh).lerp(e,.55),e,e.lerp(h,.5),h-d*.02],[.2,.2,.185,.18,.17 if not modern else .14],cl,P,8)
        tube([h-d*.07,h+d*.02],[.185 if not modern else .15]*2,tr if not modern else mat('#f7f5ee',.8),P,8,False)
        side=d.cross(V((0,1,0))) if abs(d.y)<.9 else V((1,0,0)); side.normalize(); f=d.cross(side); c=h+d*.13
        pr=[(h,.075,c,.105)]
        if fist[i]: pr+=[(c+side*k+f*.07,.045,c+side*k-d*.03+f*.1,.045) for k in(-.08,-.027,.027,.08)]
        else: pr+=[(c+side*k,.05,c+side*k*1.35+d*(.19-abs(k)*.4),.036) for k in(-.075,-.025,.025,.075)]
        pr.append((c+f*.03,.05,c+f*.13*(-s if not fist[i] else 1)+d*.06+side*.05,.036)); blob(pr,sk,P,.018,3); hands.append(c)
    # бас
    H=empty((0,-.02,2.36),head,1,P); tube([(0,0,1.72),(0,-.01,2.0)],.17,sk,P)
    blob([((0,0,.06),.53,(0,0,.1),.53),((0,-.06,-.2),.41,(0,-.08,-.26),.36),((-.23,-.2,-.17),.24,(-.23,-.2,-.17),.24),((.23,-.2,-.17),.24,(.23,-.2,-.17),.24),((-.53,.02,-.06),.09,(-.56,.05,.05),.1),((.53,.02,-.06),.09,(.56,.05,.05),.1)],sk,H,.045,7)
    blob([((0,-.5,-.1),.055,(0,-.545,-.13),.075),((-.05,-.51,-.14),.045,(.05,-.51,-.14),.045)],sk,H,.02,3)
    wh=mat('#fbfaf5',.15,coat=1); ir=mat('#5a2f14',.2,coat=1); bk=mat('#050404',.08,coat=1); gl=mat('#ffffff',.2,emit=2); br=mat(HAIR if not age else '#d8d5cf',.7)
    closed=mood=='sleep'
    for s in(-1,1):
        E=empty((s*.205,-.385,.045),(0,0,s*.24),1,H)
        if closed: tube([(-.12,-.135,.0),(-.05,-.16,-.04),(.05,-.16,-.04),(.12,-.135,0)],.014,br,E,3)
        else:
            sph((0,0,0),(.138,.115,.155),wh,E); a,b=look
            g=lambda x,z,r,q,mm,k: sph((x,-math.sqrt(max(0,1-(x/.138)**2-(z/.155)**2))*.115-k,z),(r,.018,r*1.08),mm,E,(z*2,0,x*4),20)
            ix,iz=a*.05-s*.018,b*.05; g(ix,iz,.092,0,ir,.0); g(ix,iz,.06,0,bk,.007); sph((ix-.03,-.137,iz+.04),.017,gl,E,seg=10); sph((ix+.03,-.134,iz-.03),.009,gl,E,seg=10)
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=20,radius=1); cut={'sad':.35,'flat':.42,'angry':.3,'surprise':.8}.get(mood,.52)
            bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,cut),plane_no=(0,-.28,1),clear_inner=True); d=bpy.data.meshes.new('l'); bm.to_mesh(d); bm.free(); d.materials.append(sk); d.polygons.foreach_set('use_smooth',[True]*len(d.polygons)); o=add(bpy.data.objects.new('l',d),E); o.scale=(.15,.128,.168); mod(o,'SOLIDIFY',thickness=.06)
            tube([(-s*.12,-.09,.155*cut-.01),(-s*.03,-.135,.155*cut+.035),(s*.08,-.12,.155*cut+.025),(s*.155,-.06,.155*cut-.01)],[.006,.013,.014,.007],mat(HAIR,.6),E,3)
        k={'sad':(-.0,.07),'angry':(.06,-.05),'surprise':(.09,.09),'flat':(.0,.0)}.get(mood,(.02,.015)); z=.25 if mood!='surprise' else .27
        tube([(s*.09,-.505,z+k[1]),(s*.2,-.485,z+.035+k[0]*.5),(s*.33,-.405,z-.01+(k[0] if mood!='angry' else .07))],[.022,.034,.012],br,H,4)
    lip=mat('#8e3b30',.5); y=-.462
    if mood in('smile','sleep'): tube([(-.13,y+.02,-.26),(-.06,y-.012,-.305),(.06,y-.012,-.305),(.13,y+.02,-.26)],[.01,.019,.019,.01],lip,H,4)
    elif mood in('laugh','talk'):
        w=.15 if mood=='laugh' else .095; sph((0,y+.05,-.3),(w,.07,.085),mat('#5b1518',.5),H); sph((0,y+.012,-.255),(w*.78,.045,.026),wh,H); sph((0,y+.02,-.345),(w*.6,.045,.035),mat('#d9665f',.4,sss=.2),H)
    elif mood=='surprise': sph((0,y+.03,-.31),(.06,.05,.08),mat('#5b1518',.5),H)
    elif mood in('sad','angry'): tube([(-.1,y+.01,-.325),(-.04,y-.012,-.29),(.04,y-.012,-.29),(.1,y+.01,-.325)],[.009,.017,.017,.009],lip,H,4)
    else: tube([(-.09,y,-.29),(0,y-.012,-.285),(.09,y,-.29)],[.009,.017,.009],lip,H,4)
    for s in(-1,1): sph((s*.33,-.325,-.13),(.09,.05,.06),mat('#e58a70',.6,sss=.3),H,(0,0,s*.75))
    hm=mat(HAIR if not age else '#cfccc6',.42,bump=.5,bscale=25,sheen=.3); rr=random.Random(hash(coat)%999)
    if hair:
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=1); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,-.1,.1),plane_no=(0,.86,.52),clear_inner=True)
        if hat: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,.32),plane_no=(0,0,1),clear_outer=True)
        d=bpy.data.meshes.new('h'); bm.to_mesh(d); bm.free(); d.materials.append(hm); d.polygons.foreach_set('use_smooth',[True]*len(d.polygons)); o=add(bpy.data.objects.new('h',d),H); o.scale=(.58,.58,.585); o.location=(0,.015,.1); mod(o,'SOLIDIFY',thickness=.05)
        n=17 if not hat else 0
        for i in range(n):  # шаш талшықтары
            a=-1.35+2.7*i/(n-1); 
            if hair=='short': p=[(.1*math.sin(a),.12,.7),(.44*math.sin(a),-.3*math.cos(a)-.05,.6),(.56*math.sin(a),-.52*math.cos(a)-.01,.4+rr.uniform(-.04,.05)-.12*abs(a)/1.35)]
            else: 
                s=1 if a>0 else -1; p=[(0,-.02,.7),(.3*math.sin(a),-.4*math.cos(a)-.04,.6),(.56*math.sin(a)+s*.05,-.5*math.cos(a)-.03,.42-.16*abs(a)),(s*.57,-.12,.08)]
            tube(p,[.05,.1,.07,.03][:len(p)] if hair!='short' else [.06,.105,.012],hm,H,4)
        if hair=='braids':
            bow=mat('#f4f4f4' if modern else trim,.6,sheen=.4)
            for s in(-1,1):
                for i in range(13):
                    t=i/12; x=s*(.55+.06*math.sin(t*3)); yy=.02-.3*t; z=-.05-1.15*t; r=.105*(1-.35*t); sph((x+(.03 if i%2 else -.03),yy,z),(r,r*.95,r*.85),hm,H,(0,(.5 if i%2 else -.5),0),16)
                e=(s*(.55+.06*math.sin(3)),-.3,-1.24)
                for q in(-1,1): sph((e[0]+q*.09,e[1]-.02,e[2]+.03),(.1,.045,.065),bow,H,(0,q*.5,0),16)
                sph(e,.04,bow,H,seg=12); tube([e,(e[0],e[1],e[2]-.2)],[.05,.005],hm,H)
    if hat:
        hc,fur,top=hat; fm=mat(fur,.95,bump=1,bscale=30,sheen=.6,vary=.15)
        vs=[];W=49
        for j in range(16):
            t=j/15; r=.64*(1-t**2.6*.93)
            for i in range(W): th=2*pi*i/48; vs.append((r*math.sin(th),-r*math.cos(th)+.02,.3+top*t))
        mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(15) for i in range(48)],mat(hc,.8,sheen=.5,bump=.2,bscale=70),H)
        rf=random.Random(3); vs=[];fs=[]
        for i in range(2600):  # үлбір
            th=rf.uniform(0,2*pi); ph=rf.uniform(0,2*pi); r0=.6+.1*math.cos(ph); c=V((r0*math.sin(th),-r0*math.cos(th)+.02,.27+.11*math.sin(ph)-.03*math.cos(th))); n=V((math.cos(ph)*math.sin(th),-math.cos(ph)*math.cos(th),math.sin(ph)*.9))+V((rf.uniform(-.4,.4),rf.uniform(-.4,.4),rf.uniform(-.4,.4))); n.normalize(); s=n.cross(V((0,0,1.01))).normalized()*.013; k=len(vs); vs+=[c-s,c+s,c+n*rf.uniform(.06,.12)]; fs.append((k,k+1,k+2))
        tube([(.62*math.sin(2*pi*i/24),-.62*math.cos(2*pi*i/24)+.02,.27-.03*math.cos(2*pi*i/24)) for i in range(25)],.1,fm,H); mesh(vs,fs,fm,H)
        for i in range(6):
            th=2*pi*i/6+pi/6; tube([((.65*(1-t**2.6*.93))*math.sin(th),-(.65*(1-t**2.6*.93))*math.cos(th)+.02,.33+top*t) for t in(.1,.35,.6,.8,.95)],.014,tr,H,3)
        sph((0,.02,.33+top),.06,tr,H,seg=16)
    if beard:
        bm_=mat(beard,.7,bump=.6,bscale=30,sheen=.3)
        for i in range(46):
            a=-1.25+2.5*(i%23)/22; q=.0 if i<23 else .05; x=.44*math.sin(a); yy=-.42*math.cos(a)-.02+q; L=.62*math.cos(a*.8)
            tube([(x,yy,-.27+.12*abs(a)),(x*.9,yy-.09,-.42),(x*.5+rr.uniform(-.03,.03),yy-.07,-.42-L)],[.055,.06,.006],bm_,H,3)
        for s in(-1,1): tube([(0,-.52,-.21),(s*.12,-.51,-.235),(s*.25,-.42,-.33)],[.035,.045,.006],bm_,H,4)
    P['hands']=[tuple(h) for h in hands]; return P
# ───── жылқы ─────
def horse(loc,rot=0,sc=1,coat='#c08a4e',dark='#2a1a12',run=True,tack=True,tail=None,head=0,foal=False):
    P=empty(loc,rot,sc); m=mat(coat,.55,bump=.12,bscale=50,sheen=.35,vary=.08).copy(); n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED')
    L=n.links.new; src=b.inputs['Base Color'].links[0].from_socket; g=n.nodes.new('ShaderNodeTexCoord'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.75; mr.inputs['From Max'].default_value=1.35; mr.interpolation_type='SMOOTHSTEP'; mx=n.nodes.new('ShaderNodeMixRGB'); mx.inputs[1].default_value=hexc(dark)
    L(g.outputs['Object'],sp.inputs[0]); L(sp.outputs[2],mr.inputs['Value']); L(mr.outputs[0],mx.inputs[0]); L(src,mx.inputs[2]); L(mx.outputs[0],b.inputs['Base Color'])
    k=.82 if foal else 1
    parts=[((-1.0,0,2.12),.52*k,(-.35,0,2.02),.5*k),((-.35,0,2.02),.5*k,(.55,0,2.08),.52*k),((.55,0,2.08),.5*k,(1.0,0,2.45),.36*k),((1.0,0,2.45),.36*k,(1.42,0,3.05),.245),((1.42,0,3.05),.24,(1.6,0,3.3),.23),((1.6,0,3.28),.25,(1.98,0,2.98),.175),((1.98,0,2.98),.175,(2.25,0,2.74),.135),((2.2,0,2.76),.14,(2.29,0,2.68),.125),((1.62,0,3.12),.2,(1.78,0,2.98),.16)]
    if run: lg=[(.62,.24,[(.62,1.75,.27),(1.3,1.55,.15),(1.75,1.0,.1),(1.95,.62,.1)]),(.62,-.24,[(.62,1.75,.27),(1.05,1.25,.15),(.72,.72,.1),(.42,.72,.095)]),(-1.05,.26,[(-1.05,1.85,.36),(-1.35,1.35,.18),(-1.85,1.0,.1),(-2.3,.62,.09)]),(-1.05,-.26,[(-1.05,1.85,.36),(-.75,1.3,.18),(-1.15,.85,.1),(-1.0,.4,.09)])]
    else: lg=[(a,b_,[(a,1.75,.28 if a>0 else .35),(a+.03 if a>0 else a+.08,1.2,.15 if a>0 else .18),(a if a>0 else a-.17,.78,.105),(a+.0 if a>0 else a-.12,.3,.09)]) for a,b_ in((.62,.25),(.7,-.25),(-1.05,.26),(-.98,-.26))]
    hv=mat('#1b1512',.4)
    for x,y,q in lg:
        for (x0,z0,r0),(x1,z1,r1) in zip(q,q[1:]): parts.append(((x0,y,z0),r0*k,(x1,y,z1),r1*(1.05 if foal else 1)))
        (xa,za,_),(xb,zb,_)=q[-2],q[-1]; d=V((xb-xa,0,zb-za)).normalized() if run else V((.25,0,-1)).normalized(); e=V((xb,y,zb)); parts.append((e,.095,e+d*.12,.1)); tube([e+d*.12,e+d*.2,e+d*.3],[.115,.135,.155],hv,P,6,False)
    o=blob(parts,m,P,.045,9)
    for s in(-1,1):
        blob([((1.5,s*.12,3.48),.075,(1.52,s*.15,3.62),.06),((1.52,s*.15,3.62),.06,(1.56,s*.14,3.78),.02)],m,P,.025,3)
        sph((1.78,s*.185,3.2),(.075,.045,.07),mat('#0c0705',.05,coat=1),P,seg=20); sph((1.8,s*.226,3.225),.013,mat('#ffffff',.2,emit=2),P,seg=8); tube([(1.7,s*.2,3.25),(1.78,s*.222,3.285),(1.86,s*.195,3.25)],[.012,.022,.01],m,P,4)
        sph((2.33,s*.085,2.74),(.03,.018,.035),mat('#1a0d08',.6),P,seg=12)
    tube([(2.2,-.1,2.62),(2.33,-.07,2.6),(2.37,0,2.61),(2.33,.07,2.6),(2.2,.1,2.62)],.01,mat('#3a2015',.6),P,3)
    hm=mat(dark,.45,bump=.3,bscale=20,sheen=.4); rr=random.Random(5); w=1 if run else .25
    for i in range(95):  # жал
        t=rr.random(); p=V((.85,0,2.74)).lerp(V((1.52,0,3.52)),t); s=rr.choice((-1,1)); l=rr.uniform(.45,.7)*(.6 if foal else 1); y=rr.uniform(.02,.1)*s
        tube([p+V((0,y*.3,-.06)),p+V((-.12,y,.08)),p+V((-.18-.4*w*l,y+s*.16,.02 if run else -.2)),p+V((-.2-.85*w*l,s*(.2+rr.uniform(0,.12)),(-.05 if run else -.5)*l+rr.uniform(-.1,.12)))],[.03,.05,.035,.004],hm,P,2)
    for i in range(12): y=rr.uniform(-.07,.07); tube([(1.56,y,3.5),(1.72,y*1.3,3.5),(1.9,y*1.6,3.25+rr.uniform(-.05,.05))],[.03,.045,.004],hm,P,2)
    tm=hm if not tail else mat('#ff9d0a',.3,metal=.35,emit=.55)
    for i in range(80):  # құйрық
        a,b_=rr.gauss(0,.12),rr.gauss(0,.13); l=.62 if foal else 1
        q=[(-1.42*(.97 if foal else 1),a*.2,2.35),(-1.75,a*.6,2.5+b_*.4),(-1.75-.75*l,a*1.5,(2.35 if run else 1.75)+b_*1.2),(-1.75-1.35*l*(1 if run else .2),a*2.6,(1.95 if run else 1.75-1.1*l)+b_*2.2)]
        tube(q,[.04,.055,.05,.004],tm,P,2)
    if tack:
        r=mat('#7c1f1a',.6,bump=.2); gd=mat('#e9b949',.35,metal=.7)
        def girth(x,z,ra,mm,wd,a0=-pi,a1=pi,off=.02): 
            vs=[];N=40
            for i in range(N+1):
                a=a0+(a1-a0)*i/N
                for d in(-wd,wd): vs.append((x+d,(ra+off)*math.sin(a),z+(ra+off)*math.cos(a)))
            o=mesh(vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N)],mm,P); mod(o,'SOLIDIFY',thickness=.03,offset=1)
        girth(-.15,2.04,.52,r,.52,-1.75,1.75,.02); girth(-.15,2.04,.52,gd,.46,-1.78,-1.66,.045); girth(-.15,2.04,.52,gd,.46,1.66,1.78,.045)
        for s in(-1,1): girth(-.15+s*.47,2.04,.52,gd,.035,-1.75,1.75,.045)
        girth(-.1,2.04,.5,mat('#3b2014',.5),.05)
        sd=mat('#5a2d17',.35,coat=.5,bump=.1); blob([((-.5,0,2.68),.16,(.2,0,2.66),.14),((-.55,-.2,2.72),.1,(-.55,.2,2.72),.1),((.25,-.08,2.74),.08,(.27,0,2.92),.06),((.25,.08,2.74),.08,(.27,0,2.92),.06)],sd,P,.035,4)
        l=mat('#3b2014',.5)
        for a,ra in(((1.98,0,2.98),.19),((1.63,0,3.3),.245)):
            d=V((.75,0,-.62)).normalized(); s=V((0,1,0)); u=d.cross(s); tube([V(a)+(s*math.cos(q)+u*math.sin(q))*ra for q in np.linspace(0,2*pi,18)],.02,l,P,3)
        for s in(-1,1): tube([(1.98,s*.19,2.95),(1.75,s*.24,3.12),(1.62,s*.25,3.3)],.018,l,P,3); sph((1.96,s*.21,2.95),.04,gd,P,seg=12); tube([(1.96,s*.21,2.95),(1.3,s*.42,2.75),(.7,s*.3,2.95),(.35,s*.05,3.1)],.016,l,P,3)
    return P
# ───── әлем ─────
def world(top,hor,strength=1,ground=None):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree; L=n.links.new; bg=next(x for x in n.nodes if x.type=='BACKGROUND'); tc=n.nodes.new('ShaderNodeTexCoord'); s=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB')
    L(tc.outputs['Generated'],s.inputs[0]); L(s.outputs[2],r.inputs[0]); L(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength; r.color_ramp.elements[0].color=hexc(hor); r.color_ramp.elements[1].color=hexc(top); r.color_ramp.elements[1].position=.45
def sun(rot,e,col='#fff1dc',ang=.03):
    d=bpy.data.lights.new('s','SUN'); d.energy=e; d.color=hexc(col)[:3]; d.angle=ang; o=add(bpy.data.objects.new('s',d)); o.rotation_euler=rot
def area(loc,to,e,size,col='#ffffff'):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.size=size; d.color=hexc(col)[:3]; o=add(bpy.data.objects.new('a',d)); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
def point(loc,e,r=.2,col='#ffd27a'):
    d=bpy.data.lights.new('p','POINT'); d.energy=e; d.shadow_soft_size=r; d.color=hexc(col)[:3]; o=add(bpy.data.objects.new('p',d)); o.location=loc
def cam(loc,to,lens=45,fstop=None):
    d=bpy.data.cameras.new('c'); d.lens=lens; o=add(bpy.data.objects.new('c',d)); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; d.clip_end=2000
    if fstop: d.dof.use_dof=True; d.dof.focus_distance=(V(to)-V(loc)).length; d.dof.aperture_fstop=fstop
def ground_z(x,y): return .35*noise.noise((x*.05,y*.05,1))*min(1,max(0,(abs(y)+abs(x)-8)/12))*4
def ground(col='#6fa63c',hz=('#cfe6f2',35,260),size=260,n=160):
    vs=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=(i/n*2-1),(j/n*2-1); x,y=size*u*abs(u)**1.2,size*v*abs(v)**1.2; vs.append((x,y,ground_z(x,y)))
    W=n+1; mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(n) for i in range(n)],mat(col,.95,bump=.6,bscale=3,vary=.22,haze=hz))
def grass(area_,n=26000,h=.32,cols=('#5f9a2f','#86b53e','#a9c653'),fl=160,flc=('#ffd23f','#ffffff','#e8553d','#9b6bd6'),seed=1):
    x0,x1,y0,y1=area_; r=np.random.default_rng(seed)
    for c in range(len(cols)):
        k=n//len(cols); x=r.uniform(x0,x1,k); y=y0+(y1-y0)*r.random(k)**1.4; a=r.uniform(0,2*pi,k); l=h*r.uniform(.5,1.25,k); w=.018+.01*r.random(k); bx=r.normal(0,.35,k)*l; by=r.normal(0,.35,k)*l; z=np.array([ground_z(p,q) for p,q in zip(x,y)])
        dx,dy=np.cos(a)*w,np.sin(a)*w; v=np.stack([np.stack([x-dx,y-dy,z],1),np.stack([x+dx,y+dy,z],1),np.stack([x+bx*.4+dx*.7,y+by*.4+dy*.7,z+l*.6],1),np.stack([x+bx*.4-dx*.7,y+by*.4-dy*.7,z+l*.6],1),np.stack([x+bx,y+by,z+l],1)],1).reshape(-1,3)
        f=[]; [f.extend(((5*i,5*i+1,5*i+2,5*i+3),(5*i+3,5*i+2,5*i+4))) for i in range(k)]; mesh(v.tolist(),f,mat(cols[c],.7,vary=.15),smooth=False)
    q=random.Random(seed)
    for i in range(fl):
        x,y=q.uniform(x0,x1),q.uniform(y0,y1); z=ground_z(x,y)+h*q.uniform(.7,1.15); c=mat(q.choice(flc),.6); E=empty((x,y,z),(q.uniform(-.4,.4),q.uniform(-.4,.4),q.random()*6),q.uniform(.7,1.2))
        for j in range(6): a=j*pi/3; sph((.06*math.cos(a),.06*math.sin(a),0),(.045,.03,.012),c,E,(0,-.3,a),8)
        sph((0,0,.012),.028,mat('#f0a81e',.6),E,seg=8); tube([(0,0,-.35),(0,0,0)],.008,mat('#5f9a2f',.7),E,1,False)
def mountains(y=150,h=52,col='#6d84a0',snow='#ffffff',hz=('#cfe6f2',60,330),seed=0,x0=-230,x1=230,snowline=.5):
    m=mat(col,.95,bump=.8,bscale=.4,vary=.2).copy(); n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); L=n.links.new; src=b.inputs['Base Color'].links[0].from_socket
    g=n.nodes.new('ShaderNodeNewGeometry'); s=n.nodes.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],s.inputs[0]); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.12; t.inputs['Detail'].default_value=8; tc=n.nodes.new('ShaderNodeTexCoord'); L(tc.outputs['Object'],t.inputs['Vector'])
    ad=n.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=h*.55; L(t.outputs[0],ad.inputs[0]); L(s.outputs[2],ad.inputs[2]); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=h*(snowline+.25); mr.inputs['From Max'].default_value=h*(snowline+.33); L(ad.outputs[0],mr.inputs['Value'])
    mx=n.nodes.new('ShaderNodeMixRGB'); mx.inputs[2].default_value=hexc(snow); L(mr.outputs[0],mx.inputs[0]); L(src,mx.inputs[1]); L(mx.outputs[0],b.inputs['Base Color']); addhaze(m,*hz)
    nx,ny=300,60; vs=[]
    for j in range(ny+1):
        for i in range(nx+1):
            x=x0+(x1-x0)*i/nx; v=j/ny; yy=y+v*90; e=math.sin(min(1,v*1.3)*pi/2 if v<.77 else pi/2*(1-(v-.77)/.23)); z=0; a=1;f=.014
            for o in range(6): z+=a*(1-abs(noise.noise((x*f+seed,yy*f,o*3.1)))*2); a*=.5; f*=2.05
            vs.append((x,yy,max(-3,(z/1.97)**1.5*h*e*1.1 if z>0 else 0)-3))
    W=nx+1; mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(ny) for i in range(nx)],m)
def cloud(loc,s=6,seed=0,col='#ffffff',e=.25):
    r=random.Random(seed); m=mat(col,1,emit=e)
    for i in range(11): t=r.uniform(-1,1); sph((loc[0]+t*s*1.6,loc[1]+r.uniform(-1,1)*s*.3,loc[2]+r.uniform(-.1,.45)*s*(1-abs(t))),(s*r.uniform(.4,.65)*(1.15-abs(t)*.6),s*.4,s*r.uniform(.24,.42)*(1.1-abs(t)*.6)),m,seg=24)
def yurt(loc,rot=0,sc=1,glow=0):
    P=empty(loc,rot,sc); felt=mat('#efe6d2',.95,bump=.5,bscale=14,vary=.06,sheen=.4); red=mat('#a92a22',.8,bump=.2); gd=mat('#e9b949',.6); wd=mat('#7b4322',.55,bump=.4,bscale=12); W=65
    prof=[(2.6,0),(2.62,.8),(2.6,1.7),(2.35,2.05),(1.75,2.6),(1.1,2.98),(.55,3.15)]; vs=[(r*math.sin(2*pi*i/64)*(1+.006*math.sin(i*2.4)),-r*math.cos(2*pi*i/64),z) for r,z in prof for i in range(W)]
    o=mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(6) for i in range(64)],felt,P); mod(o,'SUBSURF',levels=2,render_levels=2)
    ring=lambda r,z,w,mm: tube([(r*math.sin(2*pi*i/64),-r*math.cos(2*pi*i/64),z) for i in range(65)],w,mm,P,4,False)
    def band(r0,r1,z0,z1,mm): o=mesh([(r*math.sin(2*pi*i/64),-r*math.cos(2*pi*i/64),z) for r,z in((r0,z0),(r1,z1)) for i in range(W)],[(i,i+1,W+i+1,W+i) for i in range(64)],mm,P); mod(o,'SOLIDIFY',thickness=.05)
    band(2.66,2.62,1.32,1.72,red); band(2.66,2.67,.1,.22,red); ring(2.69,1.3,.025,gd); ring(2.65,1.74,.025,gd)
    for i in range(22):
        c=2*pi*(i+.5)/22
        for s in(-1,1): tube([((2.7)*math.sin(c+s*(.05+.035*math.cos(a)*(1-a/9))),-(2.7)*math.cos(c+s*(.05+.035*math.cos(a)*(1-a/9))),1.52+.1*math.sin(a)*(1-a/9)) for a in np.linspace(0,7,16)],.014,gd,P,2)
    for i in range(12): c=2*pi*i/12; tube([((r+.04)*math.sin(c),-(r+.04)*math.cos(c),z+.03) for r,z in((2.62,1.75),(2.38,2.06),(1.76,2.63),(1.1,3.01),(.58,3.18))],.035,red,P,3)
    ring(.58,3.2,.08,wd); 
    for a in(0,pi/2): tube([(.55*math.cos(a),.55*math.sin(a),3.2),(0,0,3.42),(-.55*math.cos(a),-.55*math.sin(a),3.2)],.035,wd,P)
    box((0,-2.62,.85),(1.15,.16,1.75),wd,P); dm=mat('#ffb84d',.5,emit=glow) if glow else mat('#96532b',.5,bump=.3)
    for s in(-1,1): box((s*.25,-2.72,.83),(.44,.06,1.5),dm if not glow else mat('#ffb84d',.5,emit=glow),P,.02); sph((s*.25,-2.76,1.1),(.12,.02,.12),gd,P,seg=16); sph((s*.25,-2.76,.6),(.12,.02,.12),gd,P,seg=16)
    return P
def sabre(P,h,d=(0,0,1),L=1.5):
    E=empty(h,V(d).to_track_quat('Z','Y').to_euler(),1,P); st=mat('#dfe7f0',.12,metal=1); gd=mat('#e9b949',.25,metal=1); N=18; vs=[]
    for i in range(N+1): t=i/N; x=.28*t*t; w=.06*(1-t**6*.98); vs+=[(x-w,0,.12+L*t),(x,-.018,.12+L*t),(x+w,0,.12+L*t),(x,.018,.12+L*t)]
    mesh(vs,[(4*i+a,4*i+(a+1)%4,4*i+4+(a+1)%4,4*i+4+a) for i in range(N) for a in range(4)],st,E,False); tube([(0,0,-.2),(0,0,.12)],.04,mat('#5a2d17',.6),E); tube([(-.16,0,.12),(0,0,.1),(.16,0,.12)],.03,gd,E); sph((0,0,-.22),.055,gd,E,seg=16)
def club(P,h,d=(0,0,1)):
    E=empty(h,V(d).to_track_quat('Z','Y').to_euler(),1,P); w=mat('#7b4a26',.6,bump=.6,bscale=14,vary=.15); ir=mat('#8d939c',.35,metal=1); tube([(0,0,-.35),(0,0,.5),(0,0,1.15)],[.045,.055,.08],w,E); blob([((0,0,1.15),.2,(0,0,1.5),.27)],w,E,.04,4)
    for i in range(14): a=i*2.4; z=1.12+.45*(i/13); r=.24; tube([(r*.9*math.cos(a),r*.9*math.sin(a),z),(r*1.45*math.cos(a),r*1.45*math.sin(a),z+.02)],[.05,.004],ir,E,4,False)
def bubble(loc,w,h,col,tail,par=None,rot=0,t=None,tc='#ffffff',ts=.5):
    P=empty(loc,rot,1,par); r=min(w,h)*.42; pts=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)):
        pts+=[(cx+r*math.cos(a0+q),cz+r*math.sin(a0+q)) for q in np.linspace(0,pi/2,10)]
        if a0==pi: pts+=[(tail-.16,-h/2),(tail-.06*(1 if tail>0 else -1)-.05,-h/2-.38),(tail+.2,-h/2)]
    n=len(pts); d=.12; vs=[(x,-d,z) for x,z in pts]+[(x,d,z) for x,z in pts]; o=mesh(vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],mat(col,.35,coat=.6),P,False); mod(o,'BEVEL',width=.05,segments=4)
    if t: text(t,ts,mat(tc,.5),(0,-d-.02,0),par=P,ext=.012)
    return P
def render(out,w=1600,h=1000,spp=96,exp=1.2,look='AgX - Punchy'):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=2; c.sample_clamp_indirect=6
    s.render.resolution_x,s.render.resolution_y=w,h; s.render.resolution_percentage=100; s.view_settings.view_transform='AgX'; s.view_settings.look=look; s.view_settings.exposure=exp; s.render.filepath=out; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)

def tree(loc,h=4.5,sc=1,col=('#4f8f2c','#74ad38','#9cc44a'),seed=1,n=9000):
    P=empty(loc,0,sc); bk=mat('#5d4130',.9,bump=1,bscale=9,vary=.2); r=np.random.default_rng(seed); q=random.Random(seed)
    tube([(0,0,-.2),(.08,0,h*.25),(-.05,.05,h*.5),(.05,0,h*.75)],[.34,.22,.17,.08],bk,P,6); cs=[]
    for i in range(9): a=i*2.4; R1=h*.28*q.uniform(.6,1); c=(R1*math.cos(a),R1*math.sin(a),h*(.6+.42*q.random())); cs.append((c,h*q.uniform(.17,.25))); tube([(0,0,h*.42),(c[0]*.5,c[1]*.5,h*.55),c],[.12,.07,.02],bk,P,3)
    for k,cc in enumerate(col):
        vs=[];f=[]
        for j in range(n//3):
            c,R1=cs[j%9]; d=V(r.normal(size=3)).normalized(); p=V(c)+d*R1*r.uniform(.75,1.08); u=V(r.normal(size=3)).normalized()*.1; v=d.cross(u).normalized()*.055; i=len(vs); vs+=[p-u,p+v,p+u,p-v]; f.append((i,i+1,i+2,i+3))
        mesh(vs,f,mat(cc,.6,sss=.1),P,False)
    for c,R1 in cs: sph(c,R1*.8,mat(col[0],.9),P,seg=16)
    return P
def flowerpot(loc,broken=False,sc=1):
    P=empty(loc,0,sc); mesh([(r*math.cos(a*pi/16),r*math.sin(a*pi/16),z) for r,z in((.2,0),(.28,.36),(.33,.36),(.33,.46),(.28,.46),(.27,.4),(0,.4)) for a in range(32)],[(j*32+i,j*32+(i+1)%32,(j+1)*32+(i+1)%32,(j+1)*32+i) for j in range(6) for i in range(32)],mat('#c4653a',.8,bump=.3),P); g=mat('#3f8a34',.5,sss=.1)
    for i in range(9):
        a=i*.7+.3; L=.55+.12*(i%3); tube([(0,0,.4),(.18*math.cos(a),.18*math.sin(a),.4+L*.7),(L*.75*math.cos(a),L*.75*math.sin(a),.42+L*.55)],[.03,.065,.004],g,P,3)
    def fl(p,rot,s=1):
        E=empty(p,rot,s,P)
        for j in range(8): a=j*pi/4; sph((.13*math.cos(a),.13*math.sin(a),0),(.1,.055,.025),mat('#e8395f',.5,sss=.2),E,(0,-.25,a),14)
        sph((0,0,.03),.065,mat('#ffc62e',.7,bump=.5),E,seg=14)
    if broken: tube([(0,0,.4),(.03,0,.75),(.05,-.02,.86)],.022,g,P); tube([(.05,-.02,.86),(.16,-.1,.8),(.26,-.2,.6)],.018,g,P)
    else: tube([(0,0,.4),(.04,0,.8),(0,-.05,1.15)],.022,g,P); fl((0,-.07,1.17),(1.1,0,0))
    return P
def flower(P,h,d=(0,0,1)):
    E=empty(h,V(d).to_track_quat('Z','Y').to_euler(),1,P); tube([(0,0,-.25),(0,0,.4)],.022,mat('#3f8a34',.5),E); sph((.1,0,.12),(.12,.05,.02),mat('#3f8a34',.5),E,(0,-.5,0),12)
    for j in range(8): a=j*pi/4; sph((.13*math.cos(a),.13*math.sin(a),.42),(.1,.055,.025),mat('#e8395f',.5,sss=.2),E,(0,-.25,a),14)
    sph((0,0,.45),.065,mat('#ffc62e',.7,bump=.5),E,seg=14)
def goldtail(P,h,d=(0,0,1)):
    E=empty(h,V(d).to_track_quat('Z','Y').to_euler(),1,P); g=mat('#ff9d0a',.3,metal=.35,emit=.45); q=random.Random(4); tube([(0,0,-.12),(0,0,.12)],.06,mat('#7a2e1d',.6),E)
    for i in range(60): a,b=q.gauss(0,.1),q.gauss(0,.1); tube([(a*.2,b*.2,.05),(a*1.2,b*1.2,.5),(a*2.4+.18,b*2,.95),(a*3.2+.5,b*2.5,1.15+q.uniform(-.2,.15))],[.02,.04,.035,.004],g,E,2)
    point(tuple(V(P.location)+V((h[0]*P.scale[0],-.8,h[2]*P.scale[0]+.7))),35,.3)
def dots(P,col='#ffffff',s=.13):
    for i in(-1,0,1): sph((i*.36,-.14,0),(s,.06,s),mat(col,.4),P,seg=20)
