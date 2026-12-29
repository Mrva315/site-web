# Pièces détachées photoréalistes sur fond transparent : bijoux, fleurs, ingrédients, canettes, et le couloir du barber
import sys
from base import *
import json,base64,numpy as np
SITE=sys.argv[1];ESS=len(sys.argv)>2;P_=False;R=random.Random(5);W=D.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];VAR=''
_o=open('objets.py').read();exec(_o[_o.index('CV='):_o.index('def img(')]);exec(_o[_o.index('def bruit('):_o.index('MA=[]')])
_l=open('lieux.py').read();exec(_l[_l.index('def col('):_l.index('# On retire')])
OUT=f'rp/{SITE}';os.makedirs(OUT,exist_ok=True);reglage(100,100,28);S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.view_settings.look='AgX - Medium High Contrast'
rx=lambda a:Matrix.Rotation(a,4,'X');ry=lambda a:Matrix.Rotation(a,4,'Y');rz=lambda a:Matrix.Rotation(a,4,'Z')
cam=camera(50);cam.location=(0,-30,0);cam.rotation_euler=(math.pi/2,0,0);cam.data.type='ORTHO'
def rend(nom,w,h,ech):
    f=os.path.abspath(f'{OUT}/{nom}.png')
    if os.path.exists(f) and not ESS:return
    k=.4 if ESS else 1;S.render.resolution_x=int(w*k);S.render.resolution_y=int(h*k);cam.data.ortho_scale=ech*(max(w,h)/w if w>=h else 1);S.render.filepath=f;bpy.ops.render.render(write_still=True);print('IMG',nom,flush=True)
def studio(e=1,c=(1,.97,.93)):
    lampe((-4,-5,5),(0,0,0),3,3,520*e,c);lampe((5,-3,2),(0,0,0),1.2,5,300*e);lampe((0,3,6),(0,0,0),6,2,420*e);lampe((0,-8,0),(0,0,0),5,2,90*e);bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=.55*e
def charge(d,site):
    TX=[]
    for i,t in enumerate(d['tex']):f=os.path.abspath(f'tx/h-{site}-{i}.png');open(f,'wb').write(base64.b64decode(t.split(',')[1]));TX.append(f)
    MA=[]
    for m in d['mat']:
        if m.get('t')=='gem':
            M=D.materials.new('g');M.use_nodes=True;n=M.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');prev=None;cc=(.62,.26,.9) if m['c'][1]<.8 else (.93,.95,1)
            for k,ior in((0,1.74),(1,1.77),(2,1.80)):
                g=n.nodes.new('ShaderNodeBsdfRefraction');g.inputs['Color'].default_value=(*[(.25+.75*cc[q])*1.5 if q==k else 0 for q in range(3)],1);g.inputs['IOR'].default_value=ior;g.inputs['Roughness'].default_value=0
                if prev is None:prev=g
                else:h=n.nodes.new('ShaderNodeAddShader');n.links.new(prev.outputs[0],h.inputs[0]);n.links.new(g.outputs[0],h.inputs[1]);prev=h
            gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=0;fr=n.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.77;mx=n.nodes.new('ShaderNodeMixShader');n.links.new(fr.outputs[0],mx.inputs[0]);n.links.new(prev.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0]);MA.append(M);continue
        M=mat('m',tuple(m['c']),max(.04,m['r']),m['m'],Coat_Weight=m['cc']*.6);s=pb(M).inputs
        if m['map'] is not None and not m['vc']:t=noeud(M,'ShaderNodeTexImage');t.image=D.images.load(TX[m['map']]);lien(M,t.outputs[0],s['Base Color'])
        elif m['vc']:a=noeud(M,'ShaderNodeVertexColor');a.layer_name='Col';lien(M,a.outputs[0],s['Base Color'])
        if m['m']<.5:s['Subsurface Weight'].default_value=.22;s['Subsurface Radius'].default_value=(.6,.25,.15);s['Subsurface Scale'].default_value=.06;bruit(M,30,.25,.01,5)
        if m['m']==.25 and site=='bijoux':s['Transmission Weight'].default_value=1;s['IOR'].default_value=2.2;s['Metallic'].default_value=0;s['Roughness'].default_value=0;s['Subsurface Weight'].default_value=0
        MA.append(M)
    ME=[]
    for g in d['geo']:
        v=np.array(g['v'],dtype=np.float32).reshape(-1,3);ix=np.array(g['i'],dtype=np.int32) if g['i'] else np.arange(len(v),dtype=np.int32);ix=ix[:len(ix)//3*3];me=D.meshes.new('g');me.from_pydata(v.tolist(),[],ix.reshape(-1,3).tolist())
        if g['u']:u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',np.array(g['u'],dtype=np.float32).reshape(-1,2)[ix].ravel())
        if g.get('c'):k=np.array(g['c'],dtype=np.float32).reshape(-1,3);a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[k,np.ones(len(k))].astype(np.float32).ravel())
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        if g['n']:
            try:me.normals_split_custom_set_from_vertices(np.array(g['n'],dtype=np.float32).reshape(-1,3).tolist())
            except Exception:pass
        me['r']=float(np.linalg.norm(v,axis=1).max());ME.append(me)
    return MA,ME
TI={}
def teint(x,o,j,MA):  # couleur propre à chaque exemplaire
    if not o.get('ic'):return
    k=o['m'][0]
    if k not in TI:M=MA[k].copy();n=noeud(M,'ShaderNodeObjectInfo');lien(M,n.outputs['Color'],pb(M).inputs['Base Color']);TI[k]=M
    x.material_slots[0].material=TI[k];x.color=(*o['ic'][j*3:j*3+3],1)
def pieces(o,MA,ME,saut):  # exemplaires d'un objet, avec leur place sans les « saut » premiers groupes
    m=Matrix.Identity(4)
    for a in o['loc'][saut:]:m=m@M4(a)
    l=[]
    for j in range(max(1,o['n'])):
        x=obj(ME[o['g']],None);x.data.materials.append(None) if not x.data.materials else None;x.material_slots[0].link='OBJECT';x.material_slots[0].material=MA[o['m'][-1 if len(o['m'])>1 else 0]];teint(x,o,j,MA);l.append((x,m@M4(o['i'][j*16:j*16+16]) if o['i'] else m))
    return l
def place(l,R_):
    for x,m in l:x.matrix_world=CV@R_@m
def vois(tous,l):
    s={id(x) for x,_ in l}
    for x,_ in tous:x.hide_render=id(x) not in s
if SITE in('bijoux','fleuriste','restaurant'):d=json.load(open(f'x/h-{SITE}.json'));MA,ME=charge(d,SITE)
if SITE=='bijoux':
    studio(1.0);bg.inputs[1].default_value=.17;lampe((-6,0,0),(0,0,0),.5,7,420);lampe((6,1,1),(0,0,0),.4,7,380);lampe((1.5,-7,-3),(0,0,0),4,.4,120);lampe((0,5,1),(0,0,0),7,3,260,(1,.92,.98));S.cycles.max_bounces=12;S.cycles.transmission_bounces=12;RE=[(.16,-.5,-.12),(.62,.4,-.16),(.06,-.35,.02)];J=[[],[],[]]
    for o in d['obj']:
        if o['ch'][0] in(5,6,7):J[o['ch'][0]-5]+=pieces(o,MA,ME,1)
    T=sum(J,[])
    for j in range(3):
        vois(T,J[j])
        for i in ([0,9] if ESS else range(36)):y=i/36*2*math.pi if j<2 else math.sin(i/36*2*math.pi)*.62;place(J[j],rx(RE[j][0])@rz(RE[j][2])@ry(RE[j][1]+y));rend(f'{j}-{i:02d}',620,620,3.05)
elif SITE=='fleuriste':
    studio(1.);G={6:24,2:25,4:26,1:27,3:28,5:29,0:30};info={};V=[]
    for o in d['obj']:
        if o['ch'][0]==3:V+=pieces(o,MA,ME,2)
    F=[]
    for f in range(7):x=obj(ME[G[f]],None);x.data.materials.append(MA[4]);F.append([(x,Matrix.Identity(4))]);info[f]=round(ME[G[f]]['r'],3)
    T=V+sum(F,[])
    for f in range(7):
        vois(T,F[f])
        for i in ([1,4] if ESS else range(7)):place(F[f],rx(math.pi/2-math.radians(i*20))@ry(f*.7));rend(f'f{f}-{i}',340,340,2*info[f]*1.06)
    vois(T,V)
    for i in ([0] if ESS else range(12)):place(V,rx(.85)@ry(i/12*2*math.pi));rend(f'v-{i:02d}',760,760,4.4)
    json.dump(info,open(OUT+'/info.json','w'))
elif SITE=='restaurant':
    studio(1.,(1,.92,.8));info={};G=[[] for _ in range(12)]
    for o in d['obj']:
        k=o['ch'][1]
        if k<2:G[k]+=pieces(o,MA,ME,1)
        else:G[k]+=pieces(o,MA,ME,2)
    T=sum(G,[]);vois(T,G[0]+G[1]);place(G[0]+G[1],rx(1.12));rend('plat',900,900,2.44)
    for i in range(10):
        l=G[i+2];r=max((m@Vector(v.co)).length for x,m in l for v in list(x.data.vertices)[::max(1,len(x.data.vertices)//400)]);info[i]=round(r,3);vois(T,l)
        for y in ([0] if ESS else range(12)):place(l,rx(1.12)@ry(y/12*2*math.pi));rend(f'i{i}-{y:02d}',300,300,2*r*1.04)
    json.dump(info,open(OUT+'/info.json','w'))
elif SITE=='boisson':
    d=json.load(open('x/orvane.json'));
    for m in d['mat']:m['vc']=False
    MA,ME=charge(d,'orvane');C3=[]
    for g in range(3):
        l=[]
        for o in d['can'][g]['can']:
            if not o['v0']:continue
            for j in range(max(1,o['n'])):x=obj(ME[o['g']],None);x.data.materials.append(None) if not x.data.materials else None;x.material_slots[0].link='OBJECT';M=MA[o['m'][0]];x.material_slots[0].material=M;m=M4(o['w']);l.append((x,m@M4(o['i'][j*16:j*16+16]) if o['i'] else m))
        C3.append(l)
    for m,M in zip(d['mat'],MA):
        s=pb(M).inputs
        if m['o']<.5:s['Transmission Weight'].default_value=1;s['IOR'].default_value=1.33;s['Roughness'].default_value=0
        if m['m']>.3 or m['o']<.5:s['Subsurface Weight'].default_value=0
    T=sum(C3,[]);studio(.95);L0=[o for o in D.objects if o.type=='LIGHT'];EL=math.atan(.5/.86);V_=rx(EL)@ry(.42)
    for g in range(3):vois(T,C3[g]);place(C3[g],V_);rend(f'c{g}',360,460,3.0)
    vois(T,[]);ca=grain(mat('carton',r=.85),(.20,.075,.028),(.28,.11,.045),ech=9,relief=.2,dist=.004);tx=mat('enc',(1,.62,.25),.6)
    for n,(a,b) in{6:(3,2),12:(4,3),24:(6,4)}.items():
        w,h=a*1.2+.16,b*1.2+.16
        for part in('dos','face'):
            g=vide();L=[]
            def boite_(sx,sy,sz,x,y,z):L.append(B(sx,sz,sy,x,-z,y-sy/2,ca,.01,g))
            if part=='dos':boite_(w,.05,h,0,-1.2,0);boite_(w+.05,.92,.05,0,-.71,-h/2);boite_(.05,.92,h,w/2,-.71,0)
            else:
                boite_(w+.05,.92,.05,0,-.71,h/2);boite_(.05,.92,h,-w/2,-.71,0);t=texte('ORVANE','BigShouldersDisplay',.8,tx,(0,-h/2-.03,-.71),(math.pi/2,0,0),.004,.002,g);large(t,min(w*.62,3));L.append(t)
            g.matrix_world=CV@V_@CV.inverted();rend(f'{part}{n}',900,900,{6:6.4,12:8.4,24:12}[n]);cache(g,False)
    for o in L0:D.objects.remove(o)
    bg.inputs[1].default_value=.06
    for x in(-5,5):lampe((x,5,1.5),(0,0,0),1.2,6,1500,(1,.55,.2))
    lampe((0,6,4.5),(0,0,0),6,1.2,900,(1,.6,.28));lampe((0,-8,1),(0,0,0),6,3,60,(1,.8,.65))
    vois(T,T)
    for o_,sp,z2,w,h,ech in(('l',1.55,0,1120,620,4.9*620/1120*1120/620),('p',.95,.7,560,860,3.6)):
        for i in ([4] if ESS else range(10)):
            u=i/9
            for k,g in enumerate((1,0,2)):place(C3[g],Matrix.Translation(((k-1)*sp,.1 if k==1 else 0,.5 if k==1 else -z2*1.5))@rz((k-1)*-.05)@ry((u-.5)*1.5+(k-1)*.3))
            rend(f'fin-{o_}-{i}',w,h,ech*1120/1120*1.0 if o_=='l' else ech*860/560*.75)
elif SITE=='barber':
    from PIL import Image as Im
    S.render.film_transparent=False;cam.data.type='PERSP';cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24;PH=[['chapeau','coupe'],['tondeuse','noir'],['degrade','produits'],['fauteuil','couloir'],['coupe','tondeuse']];BASE='/home/user/site-web/barber/img/'
    os.makedirs('tx',exist_ok=True)
    def photo(n,r):
        f=os.path.abspath(f'tx/bp-{n}-{r:.2f}.png');i=Im.open(BASE+n+'.webp').convert('RGB');a=i.width/i.height
        w,h=(int(i.height*r),i.height) if a>r else (i.width,int(i.width/r));x,y=(i.width-w)//2,(i.height-h)//2;i.crop((x,y,x+w,y+h)).resize((int(900*min(1,r)),int(900*min(1,r)/r))).save(f)
        M=mat('ph',(1,1,1),.25,Coat_Weight=.5);t=noeud(M,'ShaderNodeTexImage');t.image=D.images.load(f);lien(M,t.outputs[0],pb(M).inputs['Base Color']);lien(M,t.outputs[0],pb(M).inputs['Emission Color']);pb(M).inputs['Emission Strength'].default_value=.28;return M
    def plan(w,h,M,loc,rot):me=D.meshes.new('p');me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[k],'uv',c) for k,c in enumerate([(0,0),(1,0),(1,1),(0,1)])];return obj(me,M,loc,(0,0,rot))
    for o_,WW,HH in(('p',390,780),('l',1280,656)):
        for o in list(D.objects):
            if o is not cam:D.objects.remove(o)
        u=1/HH;P=max(WW*.62,HH*.75)*u;X=max(WW*.36,HH*.34)*u;Y=HH*.42*u;DD=max(WW*.52,HH*.62)*u;n=5;L=DD*(n+1);end=n*DD+P-P*min(X*2*HH/WW,Y*2)*.99
        mu=grain(mat('mur',r=.55,Coat_Weight=.25),(.010,.03,.22),(.016,.045,.30),ech=5,relief=.12,dist=.004);bl=mat('cad',(.75,.74,.72),.35,Coat_Weight=.6);ro=mat('ro',(.55,.012,.02),.4,Coat_Weight=.5);so=mat('sol',r=.12,Coat_Weight=.6);tc=noeud(so,'ShaderNodeTexCoord');ch=noeud(so,'ShaderNodeTexChecker');ch.inputs['Scale'].default_value=4/X/2;ch.inputs['Color1'].default_value=(.62,.61,.57,1);ch.inputs['Color2'].default_value=(.012,.014,.03,1);lien(so,tc.outputs['Object'],ch.inputs['Vector']);lien(so,ch.outputs[0],pb(so).inputs['Base Color'])
        B(X*2,L+DD,.05,0,L/2-DD,-Y-.05,so);B(X*2,L+DD,.05,0,L/2-DD,Y,mat('pl',(.006,.012,.07),.7))
        for s in(-1,1):
            B(.05,L+DD,Y*2,s*(X+.025),L/2-DD,-Y,mu);B(.012,L+DD,.012,s*(X-.006),L/2-DD,-Y*.72,bl)
            for k in range(int(L/.045)):B(.008,.022,Y*.27,s*(X-.004),-DD+k*.045,-Y,[ro,bl,mu][k%3] if k%3<2 else bl)
        for i in range(n):
            for s,q in zip((-1,1),PH[i]):lw,lh=DD*.76,Y*1.32;y=(i+.5)*DD;B(.03,lw+.044,lh+.044,s*(X-.015),y,Y*.1-lh/2-.022,bl,.004);plan(lw,lh,photo(q,lw/lh),(s*(X-.032),y,Y*.1),math.pi/2 if s>0 else -math.pi/2)
        for i in range(n+1):y=(i-.5)*DD;B(X*.5,DD*.3,.02,0,y,Y-.022,lum((1,.86,.66),9),.004);lampe((0,y,Y-.03),(0,y,-Y),X*.6,DD*.35,2.1*DD*DD,(1,.86,.68))
        plan(X*2,Y*2,photo('salle',X/Y),(0,n*DD,0),0)
        for i,t in enumerate(('Coupe','Barbe','Rasage')):large(texte(t,'OleoScript',.2,lum((1,.02,.015),4),(0,(i*1.35+1.05)*DD,Y*.62),ep=.004,bis=.003),X*.95)
        bg.inputs[0].default_value=(.02,.04,.14,1);bg.inputs[1].default_value=.6;cam.data.lens=12/(.5/P);cam.data.clip_start=.01;S.view_settings.exposure=.35
        for i in ([0,14,30] if ESS else range(40)):
            p=cl((i/39-.075)/.925);x=sm(p,.02,.94);w_=cl((p-.02)/.94);z=(x*.45+(1-(1-w_)**1.9)*.55)*end;l=1-sm(p,.6,.92);cam.location=(math.sin(z/DD*1.7)*sm(p,.05,.2)*.09*X*l,-P+z,0);cam.rotation_euler=(math.pi/2,0,math.sin(z/DD*1.7)*.03*l);w,h=(560,1120) if o_=='p' else (1120,574);f=os.path.abspath(f'{OUT}/{o_}-{i:03d}.png')
            if os.path.exists(f) and not ESS:continue
            k=.4 if ESS else 1;S.cycles.samples=16;S.render.resolution_x=int(w*k);S.render.resolution_y=int(h*k);S.render.filepath=f;bpy.ops.render.render(write_still=True);print('IMG',o_,i,flush=True)
