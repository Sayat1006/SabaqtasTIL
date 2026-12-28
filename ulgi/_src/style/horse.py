import sys; sys.path.insert(0,'/home/user/SabaqtasTIL/ulgi/_src')
from b3 import *; import bpy,json,numpy as np,potrace
from PIL import Image
O=sys.argv[1]; reset(); horse((0,0,0),0,1,run=True,tack=False)
# әр материалға таза түс: пішінді ғана аламыз
KEY={'body':(1,0,0),'dark':(0,1,0),'red':(0,0,1),'gold':(1,1,0),'lea':(0,1,1)}
def cls(c):
    r,g,b=c
    if r>.6 and g>.4: return 'gold'
    if r<.06: return 'dark'
    if r>.35: return 'body'
    if r>.15 and g<.03: return 'red'
    return 'lea'
for o in bpy.data.objects:
    if o.type not in('MESH','CURVE'): continue
    for sl in o.material_slots:
        m=sl.material; b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
        if not b: continue
        k='body' if len(m.node_tree.nodes)>0 and any(x.type=='SEPXYZ' for x in m.node_tree.nodes) else cls(tuple(m.diffuse_color)[:3] if tuple(m.diffuse_color)[:3]!=(.8,.8,.8) else tuple(b.inputs['Base Color'].default_value)[:3])
        n=bpy.data.materials.new('k_'+k); n.use_nodes=True; t=n.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*KEY[k],1); u=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],u.inputs[0]); sl.material=n
sc=bpy.context.scene; d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=7.8; c=bpy.data.objects.new('c',d); sc.collection.objects.link(c); c.location=(-.7,-20,2); c.rotation_euler=(pi/2,0,0); sc.camera=c
sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.render.resolution_x=2100; sc.render.resolution_y=1300; sc.render.resolution_percentage=100; sc.render.filepath=O+'/horse.png'; sc.use_nodes=False; bpy.ops.render.render(write_still=True)
a=np.asarray(Image.open(O+'/horse.png').convert('RGBA')).astype(float)/255; al=a[...,3]>.5
near=np.argmin(np.stack([((a[...,:3]-np.array(v))**2).sum(-1) for v in KEY.values()]),0); out={}
from scipy import ndimage as nd
def tr(m,ts=300):
    m=nd.gaussian_filter(m.astype(float),7)>.5
    s=''
    for c in potrace.Bitmap(~m).trace(turdsize=ts,alphamax=1.15,opttolerance=.6):
        s+='M%.1f %.1f'%(c.start_point.x,c.start_point.y)
        for g in c.segments: s+=('L%.1f %.1fL%.1f %.1f'%(g.c.x,g.c.y,g.end_point.x,g.end_point.y)) if g.is_corner else 'C%.1f %.1f %.1f %.1f %.1f %.1f'%(g.c1.x,g.c1.y,g.c2.x,g.c2.y,g.end_point.x,g.end_point.y)
        s+='Z'
    return s
out['all']=tr(al,300)
for i,k in enumerate(KEY): out[k]=tr(al&(near==i))
json.dump(out,open(O+'/horse.json','w')); print({k:len(v) for k,v in out.items()})
