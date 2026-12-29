import bpy,math,random,sys,os
from mathutils import Vector,Matrix,Euler
C=bpy.context;D=bpy.data
bpy.ops.wm.read_factory_settings(use_empty=True)
S=C.scene;S.render.engine='CYCLES'
def reglage(w,h,spp,seuil=.03):
    c=S.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=seuil;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.max_bounces=7;c.diffuse_bounces=3;c.glossy_bounces=4;c.transmission_bounces=6;c.transparent_max_bounces=10;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
    r=S.render;r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=100;r.use_persistent_data=True;r.image_settings.file_format='PNG'
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
def pb(M):return M.node_tree.nodes['Principled BSDF']
def mat(nom,col=(.8,.8,.8),r=.5,m=0,**k):
    M=D.materials.new(nom);M.use_nodes=True;b=pb(M);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=(*v,1) if isinstance(v,tuple) else v
    return M
def noeud(M,t,**k):
    n=M.node_tree.nodes.new(t)
    for a,v in k.items():setattr(n,a,v)
    return n
def lien(M,a,b):M.node_tree.links.new(a,b)
def grain(M,c1,c2,ech=6,det=8,relief=.15,dist=.02,obj=True,etire=None,rug=None):
    """bruit de matière : deux teintes, relief et brillance irréguliers"""
    tc=noeud(M,'ShaderNodeTexCoord');mp=noeud(M,'ShaderNodeMapping');lien(M,tc.outputs['Object' if obj else 'Generated'],mp.inputs[0])
    if etire:mp.inputs['Scale'].default_value=etire
    n=noeud(M,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=ech;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=.62;lien(M,mp.outputs[0],n.inputs['Vector'])
    r=noeud(M,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);lien(M,n.outputs[0],r.inputs[0]);lien(M,r.outputs[0],pb(M).inputs['Base Color'])
    if relief:
        b=noeud(M,'ShaderNodeBump');b.inputs['Strength'].default_value=relief;b.inputs['Distance'].default_value=dist;lien(M,n.outputs[0],b.inputs['Height']);lien(M,b.outputs[0],pb(M).inputs['Normal'])
    if rug:
        g=noeud(M,'ShaderNodeMapRange');g.inputs[3].default_value=rug[0];g.inputs[4].default_value=rug[1];lien(M,n.outputs[0],g.inputs[0]);lien(M,g.outputs[0],pb(M).inputs['Roughness'])
    return M
_m={}
def cube(w,d,h,b=0):
    k=(round(w,4),round(d,4),round(h,4),b)
    if k in _m:return _m[k]
    x,y,z=w/2,d/2,h;me=D.meshes.new('b');me.from_pydata([(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    if b:
        import bmesh;m=bmesh.new();m.from_mesh(me);bmesh.ops.bevel(m,geom=m.edges[:],offset=b,segments=3,affect='EDGES',profile=.5);m.to_mesh(me);m.free()
        for p in me.polygons:p.use_smooth=True
    _m[k]=me;return me
def obj(me,M=None,loc=(0,0,0),rot=(0,0,0),par=None,sc=None):
    o=D.objects.new('o',me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if sc:o.scale=sc
    if par:o.parent=par
    if M:
        if me.materials and me.materials[0]!=M:
            o.material_slots[0].link='OBJECT';o.material_slots[0].material=M
        elif not me.materials:me.materials.append(M)
    return o
def B(w,d,h,x,y,z,M,b=0,par=None,rot=(0,0,0)):return obj(cube(w,d,h,b),M,(x,y,z),rot,par)
def vide(par=None,loc=(0,0,0)):
    o=D.objects.new('g',None);S.collection.objects.link(o);o.location=loc
    if par:o.parent=par
    return o
def cl(v,a=0,b=1):return min(b,max(a,v))
def sm(p,a,b):t=cl((p-a)/(b-a));return t*t*(3-2*t)
def mi(a,b,t):return a+(b-a)*t
def pas(p,l):
    if p<=l[0][0]:return l[0][1]
    for (a,x),(b,y) in zip(l,l[1:]):
        if p<=b:
            t=sm(p,a,b);return tuple(mi(u,v,t) for u,v in zip(x,y)) if isinstance(x,tuple) else mi(x,y,t)
    return l[-1][1]
def cache(o,v):
    o.hide_render=not v
    for c in o.children:cache(c,v)
def camera(f=35):
    c=D.cameras.new('c');o=D.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.lens=f;c.clip_start=.02;c.clip_end=2000;return o
def vise(o,p,v,roulis=0):
    o.location=p;q=(Vector(v)-Vector(p)).to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roulis,3,'Z')).to_euler()
