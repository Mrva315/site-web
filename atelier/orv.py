# ORVANE : un long comptoir de terrasse, trois ambiances du soir, puis la plongée dans la canette
from base import *
import json,base64,numpy as np
OR=os.environ['ORI'];P_=OR=='p';R=random.Random(4);W=D.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];VAR=''
_o=open('objets.py').read();exec(_o[_o.index('CV='):_o.index('def img(')]);exec(_o[_o.index('def bruit('):_o.index('MA=[]')])
_l=open('lieux.py').read();exec(_l[_l.index('def col('):_l.index('# On retire')])
d=json.load(open('x/orvane.json'));TX=[]
for i,t in enumerate(d['tex']):f=os.path.abspath(f'tx/orvane-{i}.png');open(f,'wb').write(base64.b64decode(t.split(',')[1]));TX.append(f)
PAL=[['#1a0a05','#c2410c','#ffb347','#fff1e6'],['#16060d','#b3123f','#ff6b8f','#ffe9ef'],['#0b1206','#4a6614','#c6e64b','#f4f8e6']];PC=[[col(x) for x in p] for p in PAL]
io=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def al(i,k=0):x=math.sin(i*127.1+k*311.7)*43758.5453;return x-math.floor(x)
MA=[]
for i,m in enumerate(d['mat']):
    M=mat('o',tuple(m['c']),max(.03,m['r']),m['m'],Coat_Weight=m['cc']*.7,Coat_Roughness=.06)
    if m['map'] is not None:t=noeud(M,'ShaderNodeTexImage');t.image=D.images.load(TX[m['map']]);t.interpolation='Cubic';lien(M,t.outputs[0],pb(M).inputs['Base Color'])
    if m['o']<.5:s=pb(M).inputs;s['Transmission Weight'].default_value=1;s['IOR'].default_value=1.33;s['Roughness'].default_value=0;s['Coat Weight'].default_value=0
    elif m['m']>.85 and m['r']>.2:_,t=bruit(M,150,.05,.002,3)
    if m['c'][0]>.5 and m['c'][2]<.12 and m['c'][1]<.05 and m['m']==0:s=pb(M).inputs;s['Subsurface Weight'].default_value=.45;s['Subsurface Radius'].default_value=(.8,.12,.15);s['Subsurface Scale'].default_value=.05;bruit(M,30,.12,.005,3)
    MA.append(M)
ME=[]
for g in d['geo']:
    v=np.array(g['v'],dtype=np.float32).reshape(-1,3);ix=np.array(g['i'],dtype=np.int32) if g['i'] else np.arange(len(v),dtype=np.int32);nt=len(ix)//3;me=D.meshes.new('g');me.from_pydata(v.tolist(),[],ix.reshape(-1,3).tolist())
    if g['u']:u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',np.array(g['u'],dtype=np.float32).reshape(-1,2)[ix].ravel())
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    try:me.normals_split_custom_set_from_vertices(np.array(g['n'],dtype=np.float32).reshape(-1,3).tolist())
    except Exception:pass
    ME.append(me)
def pose_(o,m):o.matrix_basis=m
def piece(l,par):
    o=[]
    for j in range(max(1,l['n'])):
        x=obj(ME[l['g']],None);x.data.materials.append(None) if not x.data.materials else None;x.material_slots[0].link='OBJECT';x.material_slots[0].material=MA[l['m'][0]];x.parent=par;m=M4(l['w']);x.matrix_basis=CV@(m@M4(l['i'][j*16:j*16+16]) if l['i'] else m);o.append(x)
    return o
def famille(g):
    l=[g]
    for c in g.children:l+=famille(c)
    return l
# canettes
CAN=[]
for g in range(3):
    k=vide();P=[piece(l,k) for l in d['can'][g]['can']];CAN.append((k,P,d['can'][g]['can']))
def ouvre(g,o):
    k,P,L=CAN[g];e=max(0,min(8,o*8));a=int(min(7,e));t=e-a
    for p,l in zip(P,L):
        et=[(l['w'],l['v0'])]+l['ou'];w=[x*(1-t)+y*t for x,y in zip(et[a][0],et[a+1][0])];v=et[round(e)][1]
        for j,x in enumerate(p):
            x.hide_render=not v
            if not l['i']:x.matrix_basis=CV@M4(w)
# fruits
im_or=[t for t,m in zip(range(99),[1]) ] and None
def rondelle(ep=.09,demi=False):
    g=vide();mt=[m for m in d['mat'] if m['map'] is not None];M=mat('pulpe',r=.22,Coat_Weight=.8,Subsurface_Weight=.3,Subsurface_Scale=.05);t=noeud(M,'ShaderNodeTexImage');t.image=D.images.load(TX[[m['map'] for m in d['mat'] if m['map'] is not None and m['m']==0][0]]);lien(M,t.outputs[0],pb(M).inputs['Base Color']);lien(M,t.outputs[0],pb(M).inputs['Emission Color']);pb(M).inputs['Emission Strength'].default_value=.10;bruit(M,26,.4,.012,5)
    def face(z,s):
        v=[(0,0,z)]+[(math.cos(a)*.485,math.sin(a)*.485,z) for a in [i*2*math.pi/64 for i in range(64)]];me=D.meshes.new('f');me.from_pydata(v,[],[(0,1+i,1+(i+1)%64)[::s] for i in range(64)]);u=me.uv_layers.new();
        for lo in me.loops:p=v[lo.vertex_index];u.data[lo.index].uv=(p[0]/1.0+.5,p[1]/1.0+.5)
        obj(me,M,(0,0,0),(0,0,0),g)
    face(ep/2,1);E=ECORCE
    if demi:rond([(.485,ep/2),(.5,ep/2-.01)]+[(math.cos(a)*.5,ep/2-.01-math.sin(a)*.46) for a in [i*math.pi/2/12 for i in range(1,13)]],E,par=g)
    else:face(-ep/2,-1);rond([(.485,ep/2),(.5,ep/2-.012),(.5,-ep/2+.012),(.485,-ep/2)],E,par=g)
    return g
ECORCE=mat('ecorce',(.78,.20,.02),.38,0,Coat_Weight=.35,Subsurface_Weight=.15,Subsurface_Scale=.05);bruit(ECORCE,34,.35,.012,2,vor=True)
def orange():g=vide();rond([(0,.47)]+[(math.sin(a)*.5,math.cos(a)*.47) for a in [i*math.pi/24 for i in range(1,24)]]+[(0,-.47)],ECORCE,par=g,seg=64);return g
def fruit(g,i):
    if g==0:return [orange,lambda:rondelle(.1),lambda:rondelle(.1,True)][i%3]()
    k=vide()
    for l in d['can'][g]['fr'][i%4]:piece(l,k)
    return k
menthe=grain(mat('menthe',r=.42),(.03,.13,.02),(.08,.26,.05),ech=9,relief=.3,dist=.01)
# --- la terrasse
Z0=-1.16;SX=18;bo=bois((.055,.024,.011),(.17,.08,.035),(1,14,1),(.12,.5));CO=vide()
for i in range(5):B(80,.72,.2,18,-1.7+i*.735,Z0-.2+R.uniform(-.004,.004),bo,.02,CO)
B(80,.1,7,18,-2.1,Z0-7.2,bo,.02,CO)
ea=mat('eau',(1,1,1),0,0,Transmission_Weight=1,IOR=1.33);gl=mat('glace',(.93,.97,1),.04,0,Transmission_Weight=1,IOR=1.31);bruit(gl,3,.5,.05,4)
gm=D.meshes.new('gt');_v=[(0,0,.42)]+[(math.cos(a*math.pi/6)*r,math.sin(a*math.pi/6)*r,h) for r,h in((.55,.34),(.92,.14),(1,0)) for a in range(12)];gm.from_pydata(_v,[],[(0,1+i,1+(i+1)%12) for i in range(12)]+[(1+k*12+i,13+k*12+i,13+k*12+(i+1)%12,1+k*12+(i+1)%12) for k in range(2) for i in range(12)]);gm.polygons.foreach_set('use_smooth',[True]*len(gm.polygons));gm.materials.append(ea)
FRU=[];LUM=[[],[],[]]
def L_(g,*a):l=lampe(*a);LUM[g].append((l,l.data.energy));l.parent=CO;return l
for g in range(3):
    X=g*SX
    for i in range(130):
        a=R.uniform(0,6.28);r=.62+R.random()**.8*2.6;s=.012+R.random()**3*.05;o=D.objects.new('g',gm);S.collection.objects.link(o);o.parent=CO;o.location=(X+math.cos(a)*r,math.sin(a)*r*.75-.1,Z0+.001);o.scale=(s*R.uniform(.8,1.5),s,s*.8)
    for i in range(9):
        a=[2.5,2.9,3.4,.5,.15,-.25,5.2,3.9,1.9][i];r=[1.05,1.5,1.2,1.0,1.45,1.15,1.35,1.5,1.3][i];o=B(.34,.34,.32,X+math.cos(a)*r,math.sin(a)*r*.8,Z0+.0,gl,.05,CO);o.rotation_euler=(R.uniform(-.1,.1),R.uniform(-.1,.1),R.uniform(0,3))
    # les fruits tombent sur le comptoir quand la caméra arrive
    PO=[[(-1.0,.55,.47,0,(0,0,0),1.),(1.05,.35,.40,2,(-1.2,.25,.3),.92),(-.75,-.55,.05,1,(.0,.05,1),.8),(.72,-.6,.05,1,(0,.06,2.),.8),(1.75,.9,.47,0,(1,1,0),1.),(-1.75,.35,.42,2,(-1.25,-.35,-.2),.9)],
        [(-.85+.31*(i%4)-(i//4)*.05,-.62+.27*(i//4)+(i%2)*.06,.17,i,(1.2+i,.3*i,i),.52) for i in range(0,3)]+[(.78+.34*(i%3),-.55+.3*(i//3),.17,i+1,(1.4,i,.4*i),.52) for i in range(7)]+[(-.95-.33*(i%3),-.2+.32*(i//3),.17,i,(1.3+i,i,.2),.52) for i in range(7)]+[(1.0,-.36,.44,2,(1,2,1),.52),(-1.2,.0,.44,3,(2,1,1),.52)],
        [(-1.15,.5,.52,0,(0,.05,.4),1.),(1.2,.45,.50,2,(.06,-.06,2.),.95),(.78,-.55,.06,1,(-1.5,0,.5),.8),(-.85,-.5,.06,3,(-1.5,0,-.4),.8),(1.95,.9,.5,2,(0,.1,3),.95)]][g]
    for i,(x,y,z,t,r,s) in enumerate(PO):q=fruit(g,t);q.scale=(s,)*3;q.location=(X+x,y,Z0+z);q.rotation_euler=r;q.parent=CO;FRU.append((q,g,i,Vector(q.location),Euler(r)))
    c=PC[g];L_(g,(X-3.2,2.9,1.9),(X,0,0),1.4,3,520,tuple(mi(x,1,.12) for x in c[2]));L_(g,(X+3.4,2.4,1.2),(X,0,0),1,3,430,tuple(mi(x,1,.1) for x in c[1]));L_(g,(X-2.4,-4.2,3.),(X,0,0),1.6,2.4,150,(1,.93,.86));L_(g,(X+.6,-6,.5),(X,0,.2),.5,3,38,(1,1,1))
    for i in range(9):  # guirlande
        x=X-8+i*2;z=2.9+.09*(i-4)**2*.55-(.35 if P_ else .75);rond([(0,.15),(.08,.1),(.11,0),(.07,-.1),(0,-.13)],lum((1,.66,.32),26),(x,6.4,z+.2),14,CO);B(2.05,.015,.015,x+1,6.4,z+.37,NOIR,0,CO)
# 1. la mer au couchant
def degrade(st,axe=2,e=1.):
    M=D.materials.new('ciel');M.use_nodes=True;n=M.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');em=n.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=e;tc=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=4;nz.inputs['Detail'].default_value=7;mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.5,1,4.5);ad=n.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.16;ra=n.nodes.new('ShaderNodeValToRGB');e_=ra.color_ramp.elements
    for i,(p,c) in enumerate(st):x=e_[i] if i<2 else e_.new(p);x.position=p;x.color=(*c,1)
    n.links.new(tc.outputs['Generated'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs['Vector']);n.links.new(tc.outputs['Generated'],sp.inputs[0]);n.links.new(nz.outputs[0],ad.inputs[0]);n.links.new(sp.outputs[2],ad.inputs[2]);n.links.new(ad.outputs[0],ra.inputs[0]);n.links.new(ra.outputs[0],em.inputs[0]);n.links.new(em.outputs[0],ou.inputs[0]);return M
B(160,.2,46,0,120,-9,degrade([(.12,(1,.30,.06)),(.30,(.95,.16,.05)),(.52,(.30,.035,.05)),(.95,(.05,.010,.03))],e=1.25),0,CO)
so=vide(CO,(-9 if not P_ else 3.6,118,3.4));rond([(0,0),(4.4,0)],lum((1,.52,.16),11),(0,0,0),64,so,(math.pi/2,0,0))
me_=mat('mer',(.02,.008,.012),.10);bruit(me_,1.1,.75,.35,6);B(260,108,.1,0,66,-6.3,me_,0,CO)
B(20,.12,.12,0,4.6,Z0+.75,bo,.02,CO);[B(.1,.1,1.7,-9+i*1.5,4.6,Z0-.95,NOIR,.01,CO) for i in range(13)];[B(20,.03,.03,0,4.6,Z0-.6+i*.35,NOIR,0,CO) for i in range(4)]
for s,x,y in((1,8.2,15),(1.2,-9.4,18)) if not P_ else((1.,3.4,20),):  # palmiers en contre-jour
    pa=vide(CO,(x,y,-6));NO=mat('palme',(.012,.006,.006),.8)
    for k in range(12):B(.34-.012*k,.34-.012*k,.95*s,.08*k*k*.16,0,k*.9*s,NO,.03,pa)
    for k in range(13):
        a=k*.4833*2+.2;v=[];f=[]
        for j in range(15):
            t=j/14;r=t*3.6*s;z=11*s+math.sin(t*2.2)*1.1-t*t*2.5;px,py=1.55+math.cos(a)*r,math.sin(a)*r;w_=.5*math.sin(min(1,t*1.15+.1)*math.pi)**.6
            for q in(-1,1):n=len(v);v+=[(px,py,z),(px+math.cos(a+q*1.1)*w_*1.5,py+math.sin(a+q*1.1)*w_*1.5,z-.55),(px+math.cos(a)*.17,py+math.sin(a)*.17,z-.02)];f.append((n,n+1,n+2))
        me=D.meshes.new('p');me.from_pydata(v,[],f);obj(me,NO,(0,0,0),(0,0,0),pa)
TR=[MA[l['m'][0]] for l in d['can'][0]['can'] if not l['v0'] and l['n']==0][0];MOT=lum((1,.24,.025),1.2);big=large(texte('ORVANE','BigShouldersDisplay',2.6,MOT,(0,3.2,1.62) if P_ else (0,3.4,.42),ep=.09,bis=.012,par=CO),2.75 if P_ else 8.6)
# cloisons
cl_=grain(mat('cloison',r=.8),(.05,.022,.016),(.10,.045,.03),ech=1.4,relief=.5,dist=.05,etire=(6,1,1))
for x in(-9,9,27,45):B(.4,10,14,x,7.4,-6,cl_,.02,CO);B(.7,.7,14,x,2.6,-6,cl_,.03,CO)
# 2. le bar de nuit
mn=grain(mat('nuit',r=.6),(.035,.006,.02),(.075,.012,.04),ech=1.2,relief=.3);B(18,.3,16,SX,9.6,-6,mn,0,CO);ro=lum((1,.05,.16),9);bv=[(.35,.01,.06),(.05,.012,.09),(.5,.10,.05),(.02,.05,.06),(.6,.35,.4)]
for h in range(3):
    zz=Z0+.1+h*1.75;B(15,.9,.08,SX,8.9,zz,bo,.01,CO);B(15,.04,.05,SX,9.36,zz+.12,ro,0,CO)
    for i in range(34):
        x=SX-7.2+i*.43+R.uniform(-.07,.07);t=R.uniform(.9,1.3);rond([(0,0),(.14,0),(.15,.03),(.15,.62*t),(.06,.8*t),(.05,1.08*t),(.06,1.1*t),(0,1.12*t)],mat('bt',bv[R.randrange(5)],.05,0,Transmission_Weight=.75,Coat_Weight=1),(x,8.75,zz+.08),16,CO)
# 3. le jardin
fe=[grain(mat('fj%d'%i,r=.45,Subsurface_Weight=.0,Transmission_Weight=.0),a,b,ech=2,relief=0) for i,(a,b) in enumerate([((.05,.14,.012),(.16,.32,.03)),((.03,.09,.012),(.10,.22,.03)),((.12,.22,.02),(.32,.45,.05))])]
B(18,.1,16,2*SX,14,-6,degrade([(.2,(.10,.18,.02)),(.45,(.62,.85,.16)),(.7,(.75,.85,.30)),(.95,(.20,.32,.04))],e=1.6),0,CO)
for i in range(34):x=2*SX+R.uniform(-8.6,8.6);z=R.choice([R.uniform(-3,-.3),R.uniform(1.6,5.2)]);o=feuillage(x,R.uniform(7,12),z,1.5,150,fe[i%3],(.16,.42),i+900);o.parent=CO
for x in(-6.2,4.7) if not P_ else(-2.4,3.4):[setattr(B(.3-.01*k,.3-.01*k,1.,2*SX+x+math.sin(k*.7)*.12,8,-6+k,mat('tronc',(.045,.022,.012),.9),.05,CO),'name','t') for k in range(13)]
for i in range(5):
    x=2*SX+[-2.6,-2.2,2.6,-.45,.55][i];o=feuillage(x,[.7,1.1,1.3,-.62,-.75][i],Z0+.07,.07,8,menthe,(.13,.22),i);o.parent=CO
# --- dedans
DE=vide(None,(0,500,0));BR=[];FM=[]
def brume_(M):
    n=M.node_tree;ou=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0];s=ou.inputs[0].links[0].from_socket;mx=n.nodes.new('ShaderNodeMixShader');em=n.nodes.new('ShaderNodeEmission');c=n.nodes.new('ShaderNodeCameraData');mr=n.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs[1].default_value=1.5;mr.inputs[2].default_value=13;mr.inputs[4].default_value=.97;n.links.new(c.outputs['View Distance'],mr.inputs[0]);n.links.new(mr.outputs[0],mx.inputs[0]);n.links.new(s,mx.inputs[1]);n.links.new(em.outputs[0],mx.inputs[2]);ge=n.nodes.new('ShaderNodeNewGeometry');sx=n.nodes.new('ShaderNodeSeparateXYZ');ma=n.nodes.new('ShaderNodeMapRange');ma.interpolation_type='SMOOTHSTEP';ma.inputs[1].default_value=.42;ma.inputs[2].default_value=-.5;cm=n.nodes.new('ShaderNodeMix');cm.data_type='RGBA';n.links.new(ge.outputs['Incoming'],sx.inputs[0]);n.links.new(sx.outputs[2],ma.inputs[0]);n.links.new(ma.outputs[0],cm.inputs[0]);n.links.new(cm.outputs[2],em.inputs[0]);n.links.new(mx.outputs[0],ou.inputs[0]);FM.append((em,cm))
cp={}
FR=[]
for g,z0,z1 in((2,-2.5,-11),(1,-11.5,-18.5),(0,-19,-29)):
    n=13 if not P_ else 10
    for i in range(n):
        q=fruit(g,i);a=i*2.4+g;r=1.35+al(i,g)*1.6;x=math.cos(a)*r*(.62 if P_ else 1.15);y=math.sin(a)*r*(1.15 if P_ else .72);z=mi(z0,z1,(i+.5)/n);q.parent=DE;q.scale=(.75+al(i,g+5)*.55,)*3;FR.append((q,i,Vector((x,-z,y))))
        for o in famille(q):
            for sl in getattr(o,'material_slots',[]):
                M=sl.material
                if M.name not in cp:cp[M.name]=M.copy();brume_(cp[M.name])
                sl.link='OBJECT';sl.material=cp[M.name]
bm=D.materials.new('bulle');bm.use_nodes=True;n=bm.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeMixShader');tr=n.nodes.new('ShaderNodeBsdfTransparent');ad=n.nodes.new('ShaderNodeAddShader');em=n.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=1.5;gs=n.nodes.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.05;lw=n.nodes.new('ShaderNodeLayerWeight');pw=n.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=4.6;n.links.new(lw.outputs[1],pw.inputs[0]);n.links.new(pw.outputs[0],mx.inputs[0]);n.links.new(tr.outputs[0],mx.inputs[1]);n.links.new(em.outputs[0],ad.inputs[0]);n.links.new(gs.outputs[0],ad.inputs[1]);n.links.new(ad.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0]);BRI=[em]
brume_(bm);bs=D.meshes.new('b');import bmesh;_b=bmesh.new();bmesh.ops.create_uvsphere(_b,u_segments=24,v_segments=14,radius=1);_b.to_mesh(bs);bs.polygons.foreach_set('use_smooth',[True]*len(bs.polygons));bs.materials.append(bm);BU=[]
for i in range(900):o=D.objects.new('b',bs);S.collection.objects.link(o);o.parent=DE;BU.append((o,al(i,1)*6.283,.35+al(i,2)*3.1,al(i,3),al(i,4)*31-1,.014+al(i,5)**5*.10,.25+al(i,6)*.5))
su=D.materials.new('surface');su.use_nodes=True;n=su.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');SU=n.nodes.new('ShaderNodeEmission');tc=n.nodes.new('ShaderNodeTexCoord');vo=n.nodes.new('ShaderNodeTexVoronoi');vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=.9;ra=n.nodes.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.25;ra.color_ramp.elements[0].color=(.7,.7,.7,1);ra.color_ramp.elements[1].position=.85;ra.color_ramp.elements[1].color=(1.8,1.8,1.8,1);SC=n.nodes.new('ShaderNodeMix');SC.data_type='RGBA';SC.blend_type='MULTIPLY';SC.inputs[0].default_value=1;n.links.new(tc.outputs['Object'],vo.inputs['Vector']);n.links.new(vo.outputs[0],ra.inputs[0]);n.links.new(ra.outputs[0],SC.inputs[6]);n.links.new(SC.outputs[2],SU.inputs[0]);n.links.new(SU.outputs[0],ou.inputs[0]);brume_(su);sf=B(90,110,.02,0,16,5.4,su,0,DE)
RA_=D.materials.new('rayon');RA_.use_nodes=True;n=RA_.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeAddShader');tr=n.nodes.new('ShaderNodeBsdfTransparent');em=n.nodes.new('ShaderNodeEmission');tc=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');ra=n.nodes.new('ShaderNodeValToRGB');el=ra.color_ramp.elements;el[0].color=(0,0,0,1);el[1].color=(0,0,0,1);q=el.new(.5);q.color=(.075,.075,.075,1);mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';n.links.new(tc.outputs['UV'],sp.inputs[0]);n.links.new(sp.outputs[0],ra.inputs[0]);n.links.new(ra.outputs[0],mu.inputs[0]);n.links.new(sp.outputs[1],mu.inputs[1]);n.links.new(mu.outputs[0],em.inputs[1]);n.links.new(em.outputs[0],mx.inputs[0]);n.links.new(tr.outputs[0],mx.inputs[1]);n.links.new(mx.outputs[0],ou.inputs[0]);BRI.append(em)
for i in range(46):
    x=(al(i,31)-.5)*13;y=al(i,32)*33+1;w_=.25+al(i,33)*.8;me=D.meshes.new('r');me.from_pydata([(-w_*1.9,0,-7),(w_*1.9,0,-7),(w_*.6,0,5.6),(-w_*.6,0,5.6)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[k],'uv',c) for k,c in enumerate([(0,0),(1,0),(1,1),(0,1)])];o=obj(me,RA_,(x,y,0),(0,.28+(al(i,34)-.5)*.2,0),DE);o.visible_shadow=False
ds=mat('fond',(0,0,0),1);brume_(ds);_b=bmesh.new();bmesh.ops.create_uvsphere(_b,u_segments=48,v_segments=24,radius=70);me=D.meshes.new('s');_b.to_mesh(me);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));fo_=obj(me,ds,(0,14,0),(0,0,0),DE);fo_.visible_shadow=False;fo_.visible_diffuse=False
SDE=lampe((0,512,9),(0,512,0),16,36,9000,(1,1,1));SD2=lampe((0,496,-1),(0,510,0),5,5,500)
cam=camera(50);cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24;cam.rotation_mode='QUATERNION';cam.data.dof.use_dof=True
S.view_settings.look='AgX - Medium High Contrast'
W1,DD=3.1,(2. if P_ else 3.);NF=72
def yd(p):  # avancée du film -> hauteur de page
    return pas(p,[(0,0),(.001,0)]) if p<=0 else (p*NF/ (NF-1)*0+p)
# découpage : y de 0 à W1, puis la plongée ; les images sont réparties selon ce qui bouge
CL=[(0,0.),(12,1.0),(20,1.8),(28,2.6),(31,3.1),(45,3.1+.262),(46,3.1+.264),(63,3.1+.82),(64,3.1+.824),(71,4.1)]
def lieu(i):
    for (a,x),(b,y) in zip(CL,CL[1:]):
        if i<=b:return mi(x,y,(i-a)/(b-a))
    return CL[-1][1]
def vise_(pos,cib,f):
    cam.matrix_world=Matrix.Translation(pos)@(Vector(cib)-Vector(pos)).to_track_quat('-Z','Y').to_matrix().to_4x4();cam.data.lens=12/math.tan(math.radians(f)/2);cam.data.dof.focus_distance=max(.2,(Vector(cib)-Vector(pos)).length)
_v=[None]
def etat(p,por,ouverte=None):
    if p<5:return etat_(p,por,ouverte)
    t=p-5;etat_(0.,por);u=(1-t)**1.7;P0=cam.location.copy();cib=Vector((0,0,.05));Q=cib+Matrix.Rotation(math.radians(36*u),3,'Z')@((P0-cib)*mi(1,1.25,u))+Vector((0,0,1.5*u));f=cam.data.lens;sx=cam.data.dof.aperture_fstop;vise_(Q,cib+Vector((0,0,(cam.location.z*0))),28);cam.data.dof.aperture_fstop=sx
def etat_(p,por,ouverte=None):
    u=lieu(p*(NF-1));y=min(u,W1);d_=max(0,u-W1);T=p*9;de=.263<d_<.822;S.view_settings.exposure=.1;S.view_settings.look='AgX - Medium High Contrast'
    if _v[0]!=de:
        _v[0]=de;cache(CO,not de);cache(DE,de)
        for k,_,_ in CAN:cache(k,not de)
    for i,(k,P,L) in enumerate(CAN):k.location=(i*SX,0,0)
    SDE.hide_render=SD2.hide_render=not de
    if de:
        q=(d_-.262)/.56;z=1.5-q*27;g=pas(q,[(.30,0),(.36,1),(.63,1),(.69,2)]);f=lambda j:tuple(mi(a,b,g%1) for a,b in zip(PC[2-int(g)][j],PC[2-min(2,int(g)+1)][j]));c0,c1,c2,c3=[f(j) for j in range(4)];fo=tuple(mi(a,b,.42) for a,b in zip(c0,c1))
        bg.inputs[0].default_value=(*fo,1);bg.inputs[1].default_value=1.1;S.view_settings.exposure=.0;S.view_settings.look='AgX - High Contrast'
        fb=(*[x*.16+y*.5 for x,y in zip(c1,c0)],1);fh=(*[mi(x,y,.05)*.62 for x,y in zip(c2,c3)],1)
        for e,c in FM:c.inputs[6].default_value=fb;c.inputs[7].default_value=fh;e.inputs[1].default_value=1.
        for q_ in BRI:q_.inputs[0].default_value=(*[mi(x,1,.45) for x in c3],1)
        SC.inputs[7].default_value=(*[mi(a,b,.35) for a,b in zip(c2,c3)],1);SDE.data.color=tuple(mi(x,1,.35) for x in c3);SDE.location.y=500-z+4;SD2.location=(0,500-z-1.5,.6);SD2.rotation_euler=(math.pi/2,0,0);SD2.data.color=c3
        x,h=math.sin(q*7)*.35,math.sin(q*4.4)*.3+sm(q,.86,1)*2.6;pos=Vector((x,500-z,h));t=sm(q,.8,1)*.75;ro_=math.sin(q*5)*.09;vise_(pos,pos+Vector((0,math.cos(t),math.sin(t)))*5,62 if P_ else 50);cam.matrix_world=cam.matrix_world@Matrix.Rotation(ro_,4,'Z');cam.data.dof.aperture_fstop=2.4*(24/36)*.12;cam.data.dof.focus_distance=3.6
        for o,i,l in FR:o.location=l+Vector((0,0,math.sin(T*.8+i)*.14));o.rotation_euler=(al(i,7)*6+T*.18,al(i,9)*6,al(i,8)*6+T*.14)
        for o,a,r,b,l,s,v in BU:o.location=(math.cos(a)*r,l,(b*9+T*v*1.5)%9-4.2);o.scale=(s,s,s*.93)
        return
    bg.inputs[0].default_value=(.05,.03,.035,1);bg.inputs[1].default_value=.35
    av=d_<.3;dd=sm(d_,.02,.262) if av else 1-sm(d_,.822,.99);s=io(cl((y-1.12)/.56))+io(cl((y-1.92)/.56));g=(2 if av else 0) if d_>0 else round(s);X=(s if av else 0)*SX
    for i,L in enumerate(LUM):
        for l,e in L:l.hide_render=abs(X-i*SX)>14
    pb(MOT).inputs['Emission Strength'].default_value=1.15*(1-sm(y,.3,.8))+.03 if av else 1.15*sm(d_,.95,1.)+.03;pb(MOT).inputs['Base Color'].default_value=(.10,.03,.01,1);ho=PC[g];pb(TR).inputs['Base Color'].default_value=(*[x*.35+y_*.12 for x,y_ in zip(ho[0],ho[1])],1);pb(TR).inputs['Emission Color'].default_value=(*[x*.5+y_*.10 for x,y_ in zip(ho[0],ho[1])],1);pb(TR).inputs['Emission Strength'].default_value=.5
    ta=sm(y,.3,.95)*(1-sm(d_,.02,.13)) if av else 0
    for i in range(3):
        ouvre(i,(ouverte if ouverte is not None else sm(d_,.03,.13) if av else 1) if i==g else 0);k=CAN[i][0];k.rotation_euler=(0,0,-(math.sin(u*2.1+i)*.3)*(1-dd)-(1-sm(y,0,.9))*1.1*(i==0 and av))
    for o,i,n,l,r in FRU:  # chute puis petit rebond
        t=1 if i==0 and not av else cl((y-([.12,1.2,2.0][i]+n*.018))/.34);h=0 if t>=1 else (1-t*t/.36)*3.6 if t<.6 else abs(math.sin((t-.6)/.4*math.pi))*.22*(1-t);o.location=l+Vector((0,0,max(0,h)));o.rotation_euler=(r.x+(1-t)*2.2,r.y+(1-t)*1.4,r.z)
        cache(o,t>0)
    dep=mi(7.5,7.9,ta) if not P_ else mi(9.4,9.9,ta);cx=-1.55*ta if not P_ else 0;cy=.1 if not P_ else mi(-.35,-.72,ta)*(1-0);PM=[(0,cy+.42,dep),(0,2.7,2.6),(0,1.62,.72),(0,1.2,.27)];PL=[(0,cy,0),(0,.95,0),(0,1.12,.2),(0,1.05,.23)];m=dd*3;a=int(min(2,m));q=sm(m-a,0,1);f=lambda L:[mi(x,z_,q) for x,z_ in zip(L[a],L[a+1])];o,l=f(PM),f(PL);k=1-cl(m)
    if ouverte:o[1]+=.62*dep;l[1]+=.35;o[2]*=.86
    vise_((X+o[0]+cx*k,-o[2],o[1]),(X+l[0]+cx*k,-l[2],l[1]),28);cam.data.clip_start=.01;cam.data.dof.aperture_fstop=mi(3.4,9,sm(dd,.2,.6))*(24/36)*.12
reglage=reglage
def _r(w,h,spp):
    globals()['_reg'](w,h,spp);S.cycles.max_bounces=9;S.cycles.transmission_bounces=8;S.cycles.transparent_max_bounces=16
_reg=reglage;reglage=_r
