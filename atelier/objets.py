from base import *
import json,base64,colorsys,numpy as np
SITE=os.environ['SITE'];OR=os.environ['ORI'];VAR=os.environ.get('VAR','')
d=json.load(open(f'x/{SITE}-{OR}.json'));os.makedirs('tx',exist_ok=True);TX=[]
for i,t in enumerate(d['tex']):
    f=os.path.abspath(f'tx/{SITE}-{OR}-{i}.png');open(f,'wb').write(base64.b64decode(t.split(',')[1]));TX.append(f)
if VAR.startswith('tex'):  # une autre teinte de cadran
    pass
CV=Matrix.Rotation(math.pi/2,4,'X')
def M4(a):return Matrix([[a[c*4+r] for c in range(4)] for r in range(4)])
def img(i,brut=False):
    im=D.images.load(TX[i]);
    if brut:im.colorspace_settings.name='Non-Color'
    return im
CO=[0]
def bruit(M,ech,force,dist,det=6,sortie='bump',vor=False,prev=None):
    n=M.node_tree;tc=noeud(M,'ShaderNodeTexCoord');t=noeud(M,'ShaderNodeTexVoronoi' if vor else 'ShaderNodeTexNoise');t.inputs['Scale'].default_value=ech
    if not vor:t.inputs['Detail'].default_value=det
    lien(M,tc.outputs['Object'],t.inputs['Vector']);b=noeud(M,'ShaderNodeBump');b.inputs['Strength'].default_value=force;b.inputs['Distance'].default_value=dist;lien(M,t.outputs[0],b.inputs['Height'])
    if prev:lien(M,prev,b.inputs['Normal'])
    lien(M,b.outputs[0],pb(M).inputs['Normal']);return b.outputs[0],t.outputs[0]
MA=[]
for i,m in enumerate(d['mat']):
    M=D.materials.new(f'm{i}');M.use_nodes=True;b=pb(M);c=m['c'];s=b.inputs
    s['Base Color'].default_value=(*c,1);s['Roughness'].default_value=max(.03,m['r']);s['Metallic'].default_value=m['m'];s['Coat Weight'].default_value=m['cc']*.6;s['Coat Roughness'].default_value=.08;M.use_backface_culling=False
    if m['t']=='gem':MA.append(M);continue
    if m['t']=='MeshBasicMaterial':
        n=M.node_tree
        if m['map'] is not None:  # ombre peinte ou lettres des touches
            t=noeud(M,'ShaderNodeTexImage');t.image=img(m['map']);lien(M,t.outputs[1],s['Alpha'])
            if m['o']<1:s['Base Color'].default_value=(0,0,0,1);s['Specular IOR Level'].default_value=0;s['Roughness'].default_value=1;M['ombre']=1
            else:lien(M,t.outputs[0],s['Base Color']);s['Roughness'].default_value=.5
        else:s['Base Color'].default_value=(0,0,0,1);s['Emission Color'].default_value=(*c,1);s['Emission Strength'].default_value=3.2;M['neon']=1
        MA.append(M);continue
    if m['ei'] and max(m['e'])>0:s['Emission Color'].default_value=(*m['e'],1);s['Emission Strength'].default_value=m['ei']*.7
    out=None
    if m['map'] is not None:
        t=noeud(M,'ShaderNodeTexImage');t.image=img(m['map']);t.interpolation='Cubic';lien(M,t.outputs[0],s['Base Color']);M['map']=1
    if m['vc']:
        a=noeud(M,'ShaderNodeVertexColor');a.layer_name='Col';lien(M,a.outputs[0],s['Base Color'])
    h,sa,va=colorsys.rgb_to_hsv(*c)
    if m['o']<.35:  # verre mince : transparent de face, miroir de côté
        n=M.node_tree;ou=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0];mx=n.nodes.new('ShaderNodeMixShader');tr=n.nodes.new('ShaderNodeBsdfTransparent');gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.01;lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.12;mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.55 if SITE=='montre' else 1.;tr.inputs[0].default_value=(.97,.98,.98,1) if SITE=='montre' else (.6,.63,.68,1);n.links.new(lw.outputs[0],mu.inputs[0]);n.links.new(mu.outputs[0],mx.inputs[0]);n.links.new(tr.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0])
    if False:
        s['Base Color'].default_value=(1,1,1,1);s['Alpha'].default_value=.10 if SITE!='clavier' else .16;s['Roughness'].default_value=.01;s['Specular IOR Level'].default_value=1;s['Coat Weight'].default_value=1;s['Coat Roughness'].default_value=.0
    elif m['o']<1 and SITE=='soin':  # verre teinté rempli
        s['Transmission Weight'].default_value=.55;s['IOR'].default_value=1.46;s['Roughness'].default_value=.04;s['Coat Weight'].default_value=1;s['Coat Roughness'].default_value=.0;s['Subsurface Weight'].default_value=.35;s['Subsurface Radius'].default_value=(*[.3+x for x in c],);s['Subsurface Scale'].default_value=.25
    elif m['o']<1:s['Transmission Weight'].default_value=.6;s['Roughness'].default_value=.22
    if m['m']>.8:  # métal : micro-rayures
        o_,t=bruit(M,140,.05,.002,3);g=noeud(M,'ShaderNodeMapRange');g.inputs[3].default_value=m['r']*.65;g.inputs[4].default_value=m['r']*1.5+.05;lien(M,t,g.inputs[0]);lien(M,g.outputs[0],s['Roughness'])
    if m['bump'] is not None:
        t=noeud(M,'ShaderNodeTexImage');t.image=img(m['bump'],True);q=noeud(M,'ShaderNodeBump');q.inputs['Strength'].default_value=.55;q.inputs['Distance'].default_value=.006;lien(M,t.outputs[0],q.inputs['Height']);lien(M,q.outputs[0],s['Normal'])
    if SITE=='montre' and va<.02 and m['r']>.7:  # cuir
        o_,_=bruit(M,46,.5,.012,vor=True);bruit(M,190,.35,.004,prev=o_);s['Roughness'].default_value=.55;s['Base Color'].default_value=(.012,.010,.009,1)
    if SITE=='restaurant':
        if m['vc']:
            o_,_=bruit(M,5,.55,.09,10);bruit(M,38,.5,.02,8,prev=o_);s['Roughness'].default_value=.78;s['Subsurface Weight'].default_value=.12;s['Subsurface Scale'].default_value=.05
            tc=noeud(M,'ShaderNodeTexCoord');n1=noeud(M,'ShaderNodeTexNoise');n1.inputs['Scale'].default_value=3.4;n1.inputs['Detail'].default_value=10;n1.inputs['Roughness'].default_value=.72;lien(M,tc.outputs['Object'],n1.inputs['Vector']);ra=noeud(M,'ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.36;ra.color_ramp.elements[0].color=(.07,.03,.012,1);ra.color_ramp.elements[1].position=.62;ra.color_ramp.elements[1].color=(1.15,1.08,.95,1);e_=ra.color_ramp.elements.new(.46);e_.color=(.62,.46,.30,1);lien(M,n1.outputs[0],ra.inputs[0]);mu=noeud(M,'ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=.8;a=[x for x in M.node_tree.nodes if x.type=='VERTEX_COLOR'][0];lien(M,a.outputs[0],mu.inputs[6]);lien(M,ra.outputs[0],mu.inputs[7]);lien(M,mu.outputs[2],s['Base Color'])
        elif m['map'] is not None:
            bruit(M,7,.8,.07,9);s['Roughness'].default_value=.36;s['Coat Weight'].default_value=.12;s['Specular IOR Level'].default_value=.35;h=noeud(M,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1.25;h.inputs['Value'].default_value=.72;t=[x for x in M.node_tree.nodes if x.type=='TEX_IMAGE'][0];lien(M,t.outputs[0],h.inputs['Color']);lien(M,h.outputs[0],s['Base Color'])
        elif c[0]>.85 and c[1]>.75:  # mozzarella
            bruit(M,6,.45,.05,8);s['Base Color'].default_value=(.93,.85,.66,1);s['Subsurface Weight'].default_value=.55;s['Subsurface Radius'].default_value=(.5,.35,.2);s['Subsurface Scale'].default_value=.12;s['Roughness'].default_value=.28;s['Coat Weight'].default_value=.35
        elif c[0]>.5 and c[1]<.12:s['Base Color'].default_value=(.52,.018,.01,1);s['Subsurface Weight'].default_value=.3;s['Subsurface Scale'].default_value=.05;s['Roughness'].default_value=.12;bruit(M,9,.12,.02,3)
        elif c[1]>c[0]*1.5:  # basilic
            s['Base Color'].default_value=(.035,.12,.012,1);s['Subsurface Weight'].default_value=.15;s['Subsurface Scale'].default_value=.03;s['Roughness'].default_value=.38;bruit(M,24,.6,.02,4)
        elif va<.05:s['Roughness'].default_value=.13 if m['cc'] else .85;bruit(M,14 if m['cc'] else 4,.25 if m['cc'] else .7,.02,8)
        else:bruit(M,18,.45,.02,8);s['Subsurface Weight'].default_value=.2;s['Subsurface Scale'].default_value=.05
    if SITE=='clavier' and m['m']<.5 and m['o']==1 and m['map'] is None:bruit(M,170,.12,.0025,2);s['Specular IOR Level'].default_value=.4
    if SITE=='soin' and m['cc']==.35:bruit(M,120,.12,.002,3)
    if SITE=='soin' and m['cc']>.7 and m['m']<.5 and m['o']==1:s['Subsurface Weight'].default_value=.12;s['Subsurface Scale'].default_value=.08
    MA.append(M)
# formes
ME=[]
for g in d['geo']:
    v=np.array(g['v'],dtype=np.float32).reshape(-1,3);ix=np.array(g['i'],dtype=np.int32) if g['i'] else np.arange(len(v),dtype=np.int32);nt=len(ix)//3
    me=D.meshes.new('g');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(nt*3);me.loops.foreach_set('vertex_index',ix[:nt*3]);me.polygons.add(nt);me.polygons.foreach_set('loop_start',np.arange(0,nt*3,3,dtype=np.int32))
    if g['u']:u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',np.array(g['u'],dtype=np.float32).reshape(-1,2)[ix[:nt*3]].ravel())
    if g['c']:
        k=np.array(g['c'],dtype=np.float32).reshape(-1,3);a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[k,np.ones(len(k))].astype(np.float32).ravel())
    me.update(calc_edges=True);me.validate()
    if g['n'] and len(me.vertices)==len(v):me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool));me.normals_split_custom_set_from_vertices(np.array(g['n'],dtype=np.float32).reshape(-1,3).tolist())
    ME.append(me)
OB=[];cop={}
def matobj(i):  # couleur propre à chaque exemplaire
    if i not in cop:
        M=MA[i].copy();n=noeud(M,'ShaderNodeObjectInfo');lien(M,n.outputs['Color'],pb(M).inputs['Base Color']);cop[i]=M
    return cop[i]
for k,o in enumerate(d['obj']):
    n=max(1,o['n']);teinte=any(f['o'][k] and 'ic' in f['o'][k] for f in d['img'][:60:7]);M=matobj(o['m']) if teinte else MA[o['m']];l=[]
    for _ in range(n):x=obj(ME[o['g']],None);x.data.materials.append(M) if not x.data.materials else None;x.material_slots[0].link='OBJECT';x.material_slots[0].material=M;x.rotation_mode='QUATERNION';l.append(x)
    if 'ombre' in M or 'neon' in M:
        for x in l:x.visible_shadow=False
    OB.append(l)
cam=camera(50);cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24;cam.rotation_mode='QUATERNION'
# lumières de studio : de grands panneaux doux, comme pour une photo de produit
LU={'montre':[((-5,-4,4.5),3,5,420,(1,.98,.95)),((5.5,-3,2),1.2,6,260,(.9,.95,1)),((0,1,7),6,2,380,(1,1,1)),((1.5,-8,.5),.4,5,70,(1,1,1)),((-3,5,3),3,3,200,(1,.93,.6))],
'soin':[((-5,-4.5,3.5),3,6,470,(1,.97,.94)),((5,-3,2),1.4,6,300,(1,1,1)),((0,1,7),7,3,320,(1,1,1)),((3,5,2.5),3,4,260,(1,.95,.9))],
'restaurant':[((-4,-3,5.5),2.2,2.2,520,(1,.9,.74)),((4.5,2,3.4),2,3,330,(1,.72,.45)),((0,5,3),5,2,240,(1,.6,.35)),((0,-7,2.5),5,2,90,(1,.95,.9))],
'clavier':[((-5,-3,5),3,3,560,(1,.98,.95)),((5.5,-1,3),1.4,5,340,(.92,.96,1)),((0,4,6),8,2,430,(1,1,1)),((0,-8,1.5),6,1,90,(1,1,1))]}.get(SITE,[])
for pos,w,h,e,c in LU:
    l=D.lights.new('s','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=D.objects.new('s',l);S.collection.objects.link(o);o.location=pos;o.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
W=D.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];gr=W.node_tree.nodes.new('ShaderNodeValToRGB');se=W.node_tree.nodes.new('ShaderNodeSeparateXYZ');tc=W.node_tree.nodes.new('ShaderNodeTexCoord');mr=W.node_tree.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1
W.node_tree.links.new(tc.outputs['Generated'],se.inputs[0]);W.node_tree.links.new(se.outputs[2],mr.inputs[0]);W.node_tree.links.new(mr.outputs[0],gr.inputs[0]);W.node_tree.links.new(gr.outputs[0],bg.inputs[0])
S.render.film_transparent=True
def fondu(a,b,t):  # image intermédiaire exacte entre deux images exportées
    if not t or type(a)!=type(b) and not(isinstance(a,(int,float)) and isinstance(b,(int,float))) or a is None:return a if t<.5 else b
    if isinstance(a,dict):return {k:fondu(a[k],b[k],t) if k in b else a[k] for k in a}
    if isinstance(a,list):
        if a and len(a)==len(b) and len(a)>40 and all(isinstance(x,(int,float)) for x in a[:3]) and all(isinstance(x,(int,float)) for x in a):return (np.array(a,dtype=float)*(1-t)+np.array(b,dtype=float)*t).tolist()
        return [fondu(x,y,t) for x,y in zip(a,b)]
    if isinstance(a,(int,float)) and not isinstance(a,bool):return a*(1-t)+b*t
    return a if t<.5 else b
NI=int(os.environ.get('NI','50'));_g=d['img'];d['img']=[fondu(_g[int(i*(len(_g)-1)/(NI-1))],_g[min(len(_g)-1,int(i*(len(_g)-1)/(NI-1))+1)],i*(len(_g)-1)/(NI-1)%1) for i in range(NI)]
N=len(d['img'])
import re as _r
CK={'bleu':(.012,.05,.63),'vert':(.027,.42,.045),'jaune':(1,.56,.01)}
def etat(p,por):
    if p<0:f=dict(d['tous'],cam=d['img'][-1]['cam'],vo=d['img'][-1]['vo'],c=d['img'][-1]['c']);special(f);return
    if p>=2:f=d['poses'][int(round(p))-2];special(f);return
    special(None,p)
def special(f0,p=0):
    S.render.image_settings.color_mode='RGBA';S.view_settings.look='AgX - Punchy' if SITE!='montre' else 'AgX - Medium High Contrast';S.view_settings.exposure={'montre':.15,'soin':.35,'restaurant':.35,'clavier':.25}.get(SITE,.1)
    f=f0 or d['img'][round(p*(N-1))];
    if f0 and 'maps' in f:
        S.render.resolution_x=f['w']*2;S.render.resolution_y=f['h']*2
        for i,t in f['maps']:
            if t is not None and i>=0:
                for x in MA[d['obj'][i]['m']].node_tree.nodes:
                    if x.type=='TEX_IMAGE' and not x.image.colorspace_settings.name=='Non-Color':x.image=img(t)
    gr.color_ramp.elements[0].color=(*f['c'][3:],1);gr.color_ramp.elements[1].color=(*[mi(a,1,.35) for a in f['c'][:3]],1);bg.inputs[1].default_value=.55
    m=CV@M4(f['cam']);cam.matrix_world=m;cam.data.lens=12/math.tan(math.radians(f['fov'])/2);cam.data.shift_y=-f['vo'] if f['vo'] else 0
    if True:
        cam.data.dof.use_dof=True;l,q,_=m.decompose();cam.data.dof.focus_distance=max(.5,l.length*(.97 if SITE!='restaurant' else .93));cam.data.dof.aperture_fstop={'montre':9,'soin':5.6,'restaurant':4,'clavier':5}.get(SITE,5)*(24/36)*.12
    for l,o,r in zip(OB,d['obj'],f['o']):
        if not r:
            for x in l:x.hide_render=True
            continue
        w=CV@M4(r['w'])
        for j,x in enumerate(l):
            t=w@M4(r['i'][j*16:j*16+16]) if o['n'] else w;x.hide_render=abs(t.to_3x3().determinant())<1e-9
            if not x.hide_render:x.matrix_world=t
            if 'ic' in r:x.color=(*r['ic'][j*3:j*3+3],1)
        M=MA[o['m']]
        if 'ombre' in M:pb(M).inputs['Base Color'].default_value=(0,0,0,1);l[0].hide_render=l[0].hide_render or r.get('op',1)<.02
        if 'neon' in M:pb(M).inputs['Emission Color'].default_value=(*r['k'],1)
        elif SITE=='clavier' and 'k' in r and 'map' not in M and 'ombre' not in M and not pb(M).inputs['Base Color'].is_linked:pb(M).inputs['Base Color'].default_value=(*r['k'],1)
        if 'v' in r:l[0].data.vertices.foreach_set('co',np.array(r['v'],dtype=np.float32));l[0].data.update();l[0].data.normals_split_custom_set([(0,0,0)]*len(l[0].data.loops)) if SITE!='clavier' else None
    if VAR.startswith('g_') or VAR=='nu':  # pizza : une seule garniture
        for l,t in zip(OB,d['tag']):
            if t and t!=VAR[2:]:
                for x in l:x.hide_render=True
    if VAR.startswith('c'):  # montre : cadran
        t=[t for i,t in d['poses'][int(VAR[1])]['maps'] if t is not None and i>=0 and d['mat'][d['obj'][i]['m']]['bump'] is not None][0]
        for x in [n for M in MA for n in M.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and n.image.size[0]==1024 and n.image.colorspace_settings.name!='Non-Color']:
            if any(m['map'] is not None and m['bump'] is not None and MA[k].node_tree==x.id_data for k,m in enumerate(d['mat'])):x.image=img(t)
    if VAR in CK:  # clavier : couleur du bureau
        k=CK[VAR]
        for M in MA:
            if 'neon' in M:pb(M).inputs['Emission Color'].default_value=(*k,1)
        for l,o,r in zip(OB,d['obj'],f['o']):
            if r and 'ic' in r:
                for x in l:
                    if x.color[0]>.6 and x.color[1]<.4:x.color=(*k,1)
