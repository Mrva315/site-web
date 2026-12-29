# Les vrais lieux : chaque objet du site est photographié dans un décor construit pour son métier
import objets as O
from objets import *
P_=OR=='p';R=random.Random(9);MJ=[]
S.render.film_transparent=False
def col(h):  # couleur web -> lumière
    return tuple((lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
POL={}
def texte(t,f,taille,M,loc,rot=(math.pi/2,0,0),ep=.04,bis=.006,par=None,al='CENTER',creux=0):
    if f not in POL:POL[f]=D.fonts.load(os.path.abspath(f'fonts/{f}.ttf'))
    c=D.curves.new('t','FONT');c.body=t;c.font=POL[f];c.size=taille;c.align_x=al;c.align_y='CENTER';c.extrude=ep;c.bevel_depth=bis;c.bevel_resolution=2
    if creux:c.fill_mode='NONE' if hasattr(c,'fill_mode') else c.fill_mode;c.extrude=0;c.bevel_depth=creux
    c.materials.append(M);o=D.objects.new('t',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
def large(o,l):  # largeur voulue
    C.view_layer.update();w=o.dimensions.x;k=l/max(w,.01);o.scale=(k,k,k);return o
def lampe(pos,cible,w,h,e,c=(1,1,1),vue=False):
    l=D.lights.new('s','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=D.objects.new('s',l);S.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(cible)-Vector(pos)).to_track_quat('-Z','Y').to_euler();o.visible_camera=vue;return o
def lum(c,e):return mat('l',(0,0,0),.5,0,Emission_Color=tuple(c),Emission_Strength=e)
def brique(c1,c2,joint,ech=1.,rel=.7):
    M=mat('br',r=.85);tc=noeud(M,'ShaderNodeTexCoord');mp=noeud(M,'ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.pi/2,0,0);b=noeud(M,'ShaderNodeTexBrick');b.inputs['Color1'].default_value=(*c1,1);b.inputs['Color2'].default_value=(*c2,1);b.inputs['Mortar'].default_value=(*joint,1);b.inputs['Scale'].default_value=ech;b.inputs['Mortar Size'].default_value=.012;b.inputs['Mortar Smooth'].default_value=.3;b.inputs['Brick Width'].default_value=.42;b.inputs['Row Height'].default_value=.14
    lien(M,tc.outputs['Object'],mp.inputs[0]);lien(M,mp.outputs[0],b.inputs['Vector']);n=noeud(M,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=9;lien(M,tc.outputs['Object'],n.inputs['Vector']);mx=noeud(M,'ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.65;ra=noeud(M,'ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.3;ra.color_ramp.elements[0].color=(.35,.3,.28,1);ra.color_ramp.elements[1].position=.65;lien(M,n.outputs[0],ra.inputs[0]);lien(M,b.outputs[0],mx.inputs[6]);lien(M,ra.outputs[0],mx.inputs[7]);lien(M,mx.outputs[2],pb(M).inputs['Base Color'])
    b1=noeud(M,'ShaderNodeBump');b1.invert=True;b1.inputs['Strength'].default_value=rel;b1.inputs['Distance'].default_value=.03;lien(M,b.outputs[1],b1.inputs['Height']);b2=noeud(M,'ShaderNodeBump');b2.inputs['Strength'].default_value=.4;b2.inputs['Distance'].default_value=.015;lien(M,n.outputs[0],b2.inputs['Height']);lien(M,b1.outputs[0],b2.inputs['Normal']);lien(M,b2.outputs[0],pb(M).inputs['Normal']);return M
def bois(c1,c2,ax=(1,9,9),r=(.35,.55)):return grain(mat('bo',r=.45),c1,c2,ech=2.2,det=10,relief=.22,dist=.012,etire=ax,rug=r)
def rond(prof,M,loc=(0,0,0),seg=48,par=None,rot=(0,0,0)):
    v=[];f=[];n=len(prof)
    for r,z in prof:
        for j in range(seg):a=j*2*math.pi/seg;v.append((math.cos(a)*r,math.sin(a)*r,z))
    for i in range(n-1):
        for j in range(seg):f.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    me=D.meshes.new('r');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));return obj(me,M,loc,rot,par)
def vitre(t=(.95,.97,.97),k=.6):
    M=D.materials.new('vi');M.use_nodes=True;n=M.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeMixShader');tr=n.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*t,1);gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;fr=n.nodes.new('ShaderNodeMath');fr.operation='POWER';fr.inputs[1].default_value=3.;n.links.new(lw.outputs[1],fr.inputs[0]);n.links.new(fr.outputs[0],mx.inputs[0]);n.links.new(tr.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0]);return M
LAITON=mat('laiton',(.72,.47,.18),.24,1);NOIR=mat('noir',(.012,.012,.014),.45);ACIER=mat('acier',(.55,.56,.58),.3,1);BLANC=mat('blanc',(.75,.73,.69),.7)
def feuillage(cx,cy,cz,ray,n,M,l=(.1,.2),g=1):
    r=random.Random(g);v=[];f=[]
    for i in range(n):
        d=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*ray*r.random()**.4;p=Vector((cx,cy,cz))+d;m=Euler((r.uniform(-.9,.9),r.uniform(-.9,.9),r.uniform(0,6))).to_matrix();L=r.uniform(*l);k=len(v)
        for q in((-.3,0,.02),(0,-1,-.1),(.3,0,.02),(0,1,-.12)):v.append(p+m@(Vector(q)*L))
        f.append((k,k+1,k+2));f.append((k,k+2,k+3))
    me=D.meshes.new('f');me.from_pydata(v,[],f);return obj(me,M)
def suspension(x,y,z,c=(1,.62,.3),e=60,h=6,k=1.,abat=NOIR):
    rond([(.02,.55*k),(.1*k,.5*k),(.42*k,.0),(.44*k,-.02),(.42*k,-.01),(.09*k,.47*k)],abat,(x,y,z));B(.02,.02,h,x,y,z+.55*k,NOIR);a=lum(c,e);rond([(0,.17*k),(.1*k,.12*k),(.13*k,.02*k),(.08*k,-.08*k),(0,-.11*k)],a,(x,y,z+.06),20);l=D.lights.new('p','POINT');l.energy=e*2.2*k;l.color=c;l.shadow_soft_size=.15;o=D.objects.new('p',l);S.collection.objects.link(o);o.location=(x,y,z-.2*k);return a,l
# On retire ce qui faisait studio : panneaux, ombres peintes, sols de couleur
for o in list(D.objects):
    if o.type=='LIGHT':D.objects.remove(o)
CACHE=[i for i,o in enumerate(d['obj']) if 'ombre' in MA[o['m']] or d['mat'][o['m']]['t']=='MeshBasicMaterial' and SITE in('sport','barber') or SITE=='sport' and i==17 or SITE=='barber' and i==114]
for l_ in list(bg.inputs[0].links):W.node_tree.links.remove(l_)
def ciel(c,e):
    global CIE;CIE=e;bg.inputs[0].default_value=(*c,1);bg.inputs[1].default_value=e
def _tons():
    import re as r_
    s=open({'sport':'/home/user/site-web/sport/barre.js','fleuriste':'/home/user/site-web/fleuriste/rose.js','bijoux':'/home/user/site-web/bijoux/bague.js','barber':'/home/user/site-web/barber/fauteuil.js'}.get(SITE,'/home/user/site-web/'+SITE+'/film.js')).read() if SITE!='x' else ''
    return s
EXPO=[0.]
def fermer(ob,sub=0):
    for x in ob:x.modifiers.new('s','SUBSURF').render_levels=sub

def d_sport():
    z=-1.0;sol_=grain(mat('caout',r=.8),(.012,.012,.013),(.03,.03,.032),ech=60,relief=.35,dist=.006,rug=(.45,.8));B(60,60,.1,0,0,z-.1,sol_);B(9,4.6,.03,0,.1,z,bois((.10,.05,.025),(.2,.11,.055),(1,12,1)));B(2.0,4.6,.045,-3.1,.1,z,sol_);B(2.0,4.6,.045,3.1,.1,z,sol_)
    for i in range(-14,15):B(.02,30,.004,i*1.2,-8,z-.001,NOIR);B(30,.02,.004,0,i*1.2-6,z-.001,NOIR)
    be=grain(mat('mur',r=.8),(.05,.05,.052),(.11,.11,.112),ech=.6,relief=.4,dist=.05);B(60,.3,16,0,9,z,be);B(.3,60,16,-15,0,z,be);B(.3,60,16,15,0,z,be);B(60,60,.3,0,0,z+9,NOIR)
    ro=lum((1,.008,.004),3);bl=lum((1,.96,.9),9);nm=texte('CHARGEZ','Anton',2.4,ro,(0,8.7,z+(6.2 if P_ else 3.3)),ep=.05);large(nm,5.6 if P_ else 7.2)
    for y in(2,5.2,8):B(16,.09,.06,0,y,z+7.6,bl)
    for x in(-9,9):B(.06,18,.06,x,0,z+6.2,ro)
    for sx in(-1,1):  # cages à squat
        for X in(0,2.4):
            for Y in(4.4,6.4):B(.16,.16,5,sx*(4.4+X),Y,z,NOIR,.02)
        for Y in(4.4,6.4):B(2.56,.14,.14,sx*5.6,Y,z+4.9,NOIR,.02)
        B(3.4,.07,.07,sx*5.6,4.2,z+2.6,ACIER)
        for s2 in(-1,1):
            for k,c in enumerate([(.55,.02,.015),(.02,.05,.4),(.015,.015,.016)]):o=rond([(0,-.05),(.62-.06*k,-.05),(.65-.06*k,0),(.62-.06*k,.05),(0,.05)],mat('dq',c,.5),(sx*5.6+s2*(1.35+k*.12),4.2,z+2.6),48);o.rotation_euler=(0,math.pi/2,0)
    for sx in(-11.2,0,11.2):  # haltères alignés
        for h in range(2 if not P_ or sx else 4):
            B(6.4,.5,.06,sx,7.9,z+.35+h*.75,NOIR);
            for i in range(9):
                X=sx-2.8+i*.7
                for q in(-.2,.2):o=rond([(0,-.09),(.2,-.09),(.22,0),(.2,.09),(0,.09)],NOIR,(X,7.75+q,z+.65+h*.75),6);o.rotation_euler=(math.pi/2,0,0)
                B(.05,.4,.05,X,7.75,z+.63+h*.75,ACIER)
    B(1.2,.45,.12,-6.3,1.8,z+.75,mat('cuirr',(.35,.012,.01),.4),.04);B(.1,.4,.75,-6.7,1.8,z,NOIR);B(.1,.4,.75,-5.9,1.8,z,NOIR)
    # les disques : gomme teintée, lettres en relief, moyeu d'acier
    global EP;KG=[(25,(.50,.008,.005),(.8,.78,.75)),(20,(.012,.045,.42),(.8,.78,.75)),(15,(.75,.38,.008),(.02,.02,.02)),(10,(.01,.16,.035),(.8,.78,.75)),(5,(.72,.71,.67),(.02,.02,.02))];EP=[.17,.145,.125,.1,.07];global DISQ,COTE;COTE=[vide(),vide()];DISQ={}
    for k,(kg,c,t) in enumerate(KG):
        M=mat('gomme',c,.46,0,Specular_IOR_Level=.45);bruit(M,130,.22,.004,3);MT=mat('let',t,.5);e=EP[k]
        for j in(0,1):
            g=vide(COTE[j]);u=vide(g);u.rotation_euler=(0,math.pi/2,0);q=e/2;rond([(.16,q-.015),(.40,q-.015),(.43,q),(.6,q),(.62,q-.008),(.9,q-.008),(.92,q),(.975,q-.004),(1,q-.03),(1,-q+.03),(.975,-q+.004),(.92,-q),(.9,-q+.008),(.62,-q+.008),(.6,-q),(.43,-q),(.40,-q+.015),(.16,-q+.015)],M,(0,0,0),128,u);rond([(.063,q+.008),(.14,q+.008),(.165,q-.006),(.165,-q+.006),(.14,-q-.008),(.063,-q-.008)],ACIER,(0,0,0),64,u)
            for f in(1,-1):
                fa=vide(u);fa.rotation_euler=(0 if f>0 else math.pi,0,0)
                for w,a0 in(('O FITNESS',0),('O FITNESS',math.pi)):
                    for i,ch in enumerate(w):
                        if ch==' ':continue
                        a=a0+(i-4)*.175;texte(ch,'Anton',.29,MT,(math.sin(a)*.75,math.cos(a)*.75,q-.006),(0,0,-a),.004,.003,fa)
                for s_ in(-1,1):texte(str(kg),'Anton',.42,MT,(s_*.70,.0,q-.004),(0,0,0),.004,.003,fa)
            DISQ[k,j]=g
    K=lampe((-4,-3,6),(0,0,0),3,1.2,420,(1,.95,.9));F_=lampe((4.6,3.5,2.6),(0,0,0),.7,3,380,(1,.12,.06));G_=lampe((0,4,5.4),(0,0,0),7,.6,500);H_=lampe((0,-8,1.5),(0,0,0),5,1,45);ciel((.012,.012,.014),1)
    def m(p,f):
        k=pas(p,[(0,.45),(.12,.6),(.26,1),(.5,1.15),(.68,1.15),(.82,.7),(1,.9)]);r=pas(p,[(0,.5),(.2,2.6),(.42,2.6),(.52,.5),(.7,.6),(.8,1.6),(1,1)]);K.data.energy=430*k;G_.data.energy=560*k;F_.data.energy=420*r;pb(ro).inputs['Emission Strength'].default_value=1.2+1.3*r;pb(bl).inputs['Emission Strength'].default_value=3+9*k*pas(p,[(0,.3),(.42,.35),(.54,1.6),(.7,1.6),(.82,.6)])
        if VAR in('',) :
            ch=.07
            for i,t0 in enumerate((.13,.225,.32)):
                t=cl((p-t0)/.085);x=0 if p>=t0+.085 else 3.6*(1-t)**3;
                for j in(0,1):g=DISQ[i,j];g.location=((-1,1)[j]*(ch+EP[i]/2+x),0,0);g.rotation_euler=(x*2.2,0,0);cache(g,x<3.4)
                ch+=EP[i]+.008
    def place():
        for j,(a,s_) in enumerate(((4,-1),(10,1))):COTE[j].matrix_world=OB[a][0].matrix_world@(Matrix.Translation((s_*.03,0,0))@Matrix.Rotation(s_*-math.pi/2,4,'Z')).inverted()@Matrix.Rotation(math.pi/2,4,'X').inverted()@Matrix.Identity(4) if False else CV@d_w(a)@(Matrix.Translation((s_*.03,0,0))@Matrix.Rotation(s_*-math.pi/2,4,'Z')).inverted()
    MJ.append(m);MJ.append(lambda p,f:place())
    for k in DISQ:cache(DISQ[k],False)
    return .15,3.2
def d_barber():
    z=0.;ca=mat('car',r=.16,Coat_Weight=.4);tc=noeud(ca,'ShaderNodeTexCoord');ch=noeud(ca,'ShaderNodeTexChecker');ch.inputs['Scale'].default_value=1.7;ch.inputs['Color1'].default_value=(.62,.60,.55,1);ch.inputs['Color2'].default_value=(.012,.016,.035,1);mp=noeud(ca,'ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,.785);lien(ca,tc.outputs['Object'],mp.inputs[0]);lien(ca,mp.outputs[0],ch.inputs['Vector']);lien(ca,ch.outputs[0],pb(ca).inputs['Base Color']);bruit(ca,3,.05,.01)
    B(30,30,.1,0,0,z-.1,ca);br=brique((.32,.09,.05),(.2,.055,.035),(.32,.28,.24));B(30,.3,9,0,3.4,z,br);B(.3,30,9,-7.5,0,z,br);B(.3,30,9,7.5,0,z,br);B(30,30,.2,0,0,z+5.4,mat('pl',(.02,.03,.08),.6))
    bo=bois((.09,.035,.015),(.2,.085,.035));bl=mat('bleu',(.012,.035,.2),.35,Coat_Weight=.6);B(30,.12,1.05,0,3.2,z,bl);B(12,.75,.09,0,2.85,z+.86,bo,.02);B(12,.6,.85,0,2.95,z,bl)
    mi_=mat('miroir',(.9,.92,.93),.02,1);am=lum((1,.72,.42),26)
    for x in(-5.9,-3.2,3.2,5.9):
        B(1.72,.1,2.12,x,3.18,z+1.24,bo,.03);B(1.5,.02,1.9,x,3.12,z+1.35,mi_)
        for s in(-1,1):
            for k in range(5):rond([(0,.07),(.05,.05),(.07,0),(.05,-.05),(0,-.07)],am,(x+s*.98,3.05,z+1.45+k*.42),16)
        for k in range(8):
            c=[(.35,.16,.03),(.02,.12,.22),(.5,.05,.03),(.55,.5,.4),(.03,.2,.09)][R.randrange(5)];h=R.uniform(.14,.3);X=x-.65+k*.18+R.uniform(-.03,.03);rond([(0,0),(.05,0),(.055,.02),(.055,h*.7),(.02,h*.85),(.02,h),(0,h)],mat('fl',c,.08,Transmission_Weight=.4),(X,2.72+R.uniform(-.1,.1),z+.95),18)
    en=texte('Massilia','OleoScript',1.,lum((1,.02,.015),5),(0,3.0,z+(2.9 if P_ else 1.98)),ep=.02);large(en,1.9 if P_ else 2.7)
    for x in(-3,3):  # enseigne tournante
        pass
    po=mat('pole',r=.25,Coat_Weight=1);tc=noeud(po,'ShaderNodeTexCoord');sx_=noeud(po,'ShaderNodeSeparateXYZ');lien(po,tc.outputs['Object'],sx_.inputs[0]);at=noeud(po,'ShaderNodeMath');at.operation='ARCTAN2';lien(po,sx_.outputs[1],at.inputs[0]);lien(po,sx_.outputs[0],at.inputs[1]);m1=noeud(po,'ShaderNodeMath');m1.operation='MULTIPLY_ADD';lien(po,at.outputs[0],m1.inputs[0]);m1.inputs[1].default_value=.159;m2=noeud(po,'ShaderNodeMath');m2.operation='MULTIPLY_ADD';lien(po,sx_.outputs[2],m2.inputs[0]);m2.inputs[1].default_value=1.1;lien(po,m1.outputs[0],m2.inputs[2]);fr=noeud(po,'ShaderNodeMath');fr.operation='FRACT';lien(po,m2.outputs[0],fr.inputs[0]);ra=noeud(po,'ShaderNodeValToRGB');ra.color_ramp.interpolation='CONSTANT';e=ra.color_ramp.elements;e[0].color=(.75,.73,.7,1);e[1].position=.25;e[1].color=(.55,.012,.012,1);n=e.new(.5);n.color=(.75,.73,.7,1);n=e.new(.75);n.color=(.012,.03,.3,1);lien(po,fr.outputs[0],ra.inputs[0]);lien(po,ra.outputs[0],pb(po).inputs['Base Color']);PO=[]
    for x in(-1.45,1.45) if P_ else (-4.55,4.55):
        rond([(0,0),(.13,0),(.13,1.3),(0,1.3)],po,(x,2.95,z+2.3) if not P_ else (x,3.0,z+1.75),40);[rond([(0,-.12),(.1,-.1),(.16,0),(.16,.05),(0,.06)],LAITON,(x,2.95 if not P_ else 3.,(z+2.3 if not P_ else z+1.75)+k),32,rot=(0 if k==0 else math.pi,0,0)) for k in(0,1.3)]
    for x in(-2.2,2.2):suspension(x,1.2,z+3.75,e=34,k=.9,abat=bl)
    K=lampe((-3.6,-3.4,4.6),(0,0,.9),2.4,1.6,330,(1,.88,.74));F_=lampe((6.4,-1.6,3.),(0,0,1),.9,2.6,240,(.45,.62,1));G_=lampe((0,2.4,3.6),(0,0,1),4,.5,190,(1,.8,.6));ciel((.02,.03,.07),1)
    def m(p,f):
        r=pas(p,[(0,0),(.18,0),(.28,1),(.42,1),(.52,0)]);j=pas(p,[(.42,0),(.52,1),(.63,1),(.76,0)]);F_.data.color=(mi(.4,1,r),mi(.55,.1,r)*mi(1,1.6,j),mi(1,.08,r));F_.data.energy=260+520*r;K.data.energy=330+300*j;K.data.color=(1,mi(.86,.97,j),mi(.7,.95,j))
    MJ.append(m);return .2,2.6
def d_fleuriste():
    z=-4.3;ta=bois((.16,.09,.045),(.34,.21,.11),(1,14,1));B(16,4.4,.22,0,.6,z-.22,ta,.03);B(60,60,.1,0,0,z-4.2,grain(mat('s',r=.7),(.18,.17,.16),(.28,.27,.25),ech=.7,relief=.2))
    ve=vitre((.82,.95,.9));rond([(0,0),(.36,0),(.42,.05),(.4,.6),(.26,1.15),(.24,1.5),(.3,1.72),(.27,1.7),(.21,1.5),(.23,1.15),(.36,.6),(.37,.1),(0,.09)],ve,(.02,0,z),64);ea=vitre((.80,.93,.88));rond([(0,.1),(.355,.1),(.35,.6),(.24,1.05),(0,1.05)],ea,(.02,0,z),64)
    fe=[grain(mat('fe%d'%i,r=.5),a,b,ech=3,relief=0) for i,(a,b) in enumerate([((.02,.07,.02),(.07,.18,.05)),((.05,.11,.04),(.14,.26,.09)),((.03,.09,.06),(.09,.2,.13))])]
    mu=grain(mat('mu',r=.85),(.20,.30,.25),(.27,.38,.32),ech=.7,relief=.15);B(40,.2,22,0,11,z-4,mu);B(.2,40,22,-13,0,z-4,mu)
    # verrière
    ci=lum((.95,1,.98),3.2);B(9.5,.05,11,4.5,10.8,z+.6,ci)
    for i in range(6):B(.14,.2,11,-.25+i*1.9,10.6,z+.6,NOIR)
    for k in range(6):B(9.7,.2,.12,4.5,10.6,z+.6+k*2.2,NOIR)
    for h in(1.2,3.6,6.):
        B(8.4,1.1,.12,-7.2,9.6,z+h,ta)
        for i in range(9):
            X=-11+i*.95;t=R.uniform(.24,.38);rond([(0,0),(t*.75,0),(t,.6),(t*.9,.6),(0,.5)],mat('pot',[(.45,.17,.09),(.5,.48,.43),(.08,.14,.12)][i%3],.75),(X,9.4,z+h+.12),24);feuillage(X,9.4,z+h+1.05,.55,130,fe[i%3],(.14,.3),i+int(h*10))
    fl=[(.62,.04,.12),(.8,.32,.4),(.85,.55,.18),(.8,.78,.7),(.4,.16,.5)]
    for n,(x,y,s) in enumerate([(-5.2,3.6,1.),(-3.4,5.4,1.1),(5.4,4.6,1.05),(3.6,6.6,1.),(7.6,6.4,1.2),(-7.4,5.4,1.1)] if not P_ else [(-2.6,4.2,.9),(2.7,4.4,.95),(-4.2,6.5,1.),(4.4,7,1.1),(0.4,8,1.)]):
        rond([(0,0),(.55,0),(.72,1.35),(.66,1.35),(.5,.1),(0,.1)],mat('seau',(.42,.44,.44),.35,.9),(x,y,z-.1),36);feuillage(x,y,z+1.9,.85*s,260,fe[n%3],(.16,.34),n+50);M=mat('co%d'%n,fl[n%5],.6,Subsurface_Weight=.2)
        for q in range(26):
            a=q*2.4;r=.92*s*(q/26)**.5;X,Y,Z=x+math.cos(a)*r,y+math.sin(a)*r,z+2.55+R.uniform(-.25,.3)-r*.35;feuillage(X,Y,Z,.17,46,M,(.09,.17),q+n*40)
    for x,y in((-1.8,.9),(1.7,-.5),(2.6,1.2)):feuillage(x,y,z+.03,.02,3,fe[0],(.25,.4),int(x*9))
    M=mat('pe',(.45,.008,.03),.6,Subsurface_Weight=.2)
    for i in range(9):feuillage(R.uniform(-2.6,2.4),R.uniform(-1.2,1.6),z+.05,.02,1,M,(.16,.26),i+7)
    CI_=lampe((6.5,4.5,4),(0,0,0),5,7,900,(1,1,.97));K=lampe((-5,-4,4),(0,0,-.2),2.6,2.6,260,(1,.9,.8));H_=lampe((-3.5,4.5,2.5),(0,0,.2),2,3,260,(1,.7,.5));ciel((.55,.68,.62),.35)
    def m(p,f):
        j=pas(p,[(0,.18),(.16,.25),(.3,1),(.46,1),(.58,.75),(.72,.7),(.88,.3)]);c=pas(p,[(0,(.4,.6,.75)),(.28,(1,1,.96)),(.46,(1,1,.94)),(.58,(1,.66,.36)),(.72,(1,.62,.34)),(.88,(.5,.55,.85))]);CI_.data.energy=1000*j;CI_.data.color=c;pb(ci).inputs['Emission Color'].default_value=(*c,1);pb(ci).inputs['Emission Strength'].default_value=.6+2.6*j;bg.inputs[1].default_value=.07+.4*j;K.data.energy=330+60*(1-j);H_.data.energy=180+220*(1-j)
    MJ.append(m);return .1,1.5
def d_bijoux():
    so=mat('soie',(.45,.33,.62),.32,0,Sheen_Weight=.5,Coat_Weight=.15);N_=170;v=[];f=[]  # drap de soie plissé, du mur à la table
    for i in range(N_):
        for j in range(N_):
            x=(i/(N_-1)-.5)*26;t=j/(N_-1)*17
            if t<7:y,z=7-t*0-0,0;y=6.4;z=9-t*1.35
            elif t<9.2:a=(t-7)/2.2*math.pi/2;y=6.4-(1-math.cos(a))*1.6-0*a;z=-.45-math.sin(a)*1.6
            else:y=4.8-(t-9.2)*1.5;z=-2.05
            pl=math.sin(x*1.25+math.sin(t*.35)*1.6+math.sin(x*.31)*2)*.34+math.sin(x*3.1+t*.4)*.09+math.sin(x*.7-t*.6)*.16
            if t<8:y-=pl
            else:z+=pl*.55*(1 if y>1.4 else .3+.5*abs(x)/13)
            v.append((x,y,z))
    f=[(i*N_+j,(i+1)*N_+j,(i+1)*N_+j+1,i*N_+j+1) for i in range(N_-1) for j in range(N_-1)];me=D.meshes.new('d');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));dr=obj(me,so);fermer([dr],1)
    ma=grain(mat('marbre',r=.12,Coat_Weight=.5),(.62,.58,.56),(.86,.84,.82),ech=.9,det=14,relief=0,etire=(1,3,1));rond([(0,-2.4),(1.55,-2.4),(1.6,-2.36),(1.6,-1.86),(1.56,-1.82),(0,-1.82)],ma,(0,0,0),96);rond([(1.6,-2.),(1.62,-1.99),(1.62,-1.93),(1.6,-1.92)],LAITON,(0,0,0),96)
    pe=mat('perle',(.85,.8,.76),.18,0,Coat_Weight=1,Sheen_Weight=.3)
    for i in range(16):a=2.6+i*.13;rond([(0,.09),(.05,.075),(.08,.04),(.09,0),(.08,-.04),(.05,-.075),(0,-.09)],pe,(math.cos(a)*(1.25-i*.012),math.sin(a)*1.25,-1.73),20)
    for i in range(5):
        x=[-4.4,-3.,3.4,4.8,5.9][i];rond([(0,.12),(.08,.09),(.12,0),(.08,-.09),(0,-.12)],lum((1,.78,.5),16),(x,4.6,2.6+R.uniform(-1,2.5)),16)
    K=lampe((-4,-3.5,4.5),(0,0,0),2.2,3,420,(1,.97,.95));F_=lampe((4.6,-1.5,2.4),(0,0,.2),.8,4,300);G_=lampe((0,3.2,5.2),(0,0,0),4,1,420,(1,.9,.96));H_=lampe((0,-6,-.4),(0,0,0),3,.4,60);ciel((.5,.45,.6),.3)
    def m(p,f):
        c=pas(p,[(0,(.44,.30,.60)),(.16,(.44,.30,.60)),(.28,(.72,.36,.24)),(.44,(.72,.36,.24)),(.55,(.10,.02,.16)),(.79,(.10,.02,.16)),(.9,(.44,.30,.60))]);
        if VAR in('sa','di','ru'):c={'sa':(.10,.20,.62),'di':(.55,.60,.66),'ru':(.60,.10,.14)}[VAR]
        pb(so).inputs['Base Color'].default_value=(*c,1)
    MJ.append(m);return -.1,2.2
def d_restaurant():
    z=-.24;ta=bois((.07,.032,.014),(.19,.095,.042),(9,1,1),(.3,.55))
    for i in range(9):B(2.2,26,.4,-8.9+i*2.23,2,z-.42+R.uniform(-.006,.006),ta,.03)
    br=brique((.30,.10,.055),(.18,.06,.035),(.22,.18,.15),.62);B(60,.5,22,0,11.5,-9,br)
    # le four à bois : voûte, braises et flammes
    ar=vide(None,(0,10.6,.4) if not P_ else (0,10.6,.9));n=15
    for i in range(n):a=math.pi*i/(n-1);o=B(.62,.9,.85,-math.cos(a)*2.75,0,math.sin(a)*2.75,brique((.4,.15,.08),(.26,.09,.05),(.2,.17,.14),.9),.05,ar);o.rotation_euler=(0,a-math.pi/2,0)
    rond([(0,0),(2.45,0)],lum((.02,.006,.003),.3),(0,.35,.0),48,ar,(math.pi/2,0,0));FL=lum((1,.32,.05),22);BR_=lum((1,.12,.015),9)
    for i in range(46):
        x=R.uniform(-1.7,1.7);h=(1.7-abs(x)*.55)*R.uniform(.5,1);o=rond([(0,0),(.14,.06),(.17,.25),(.11,.6),(.04,.88),(0,1)],FL,(x,-.05+R.uniform(-.12,.2),.12),12,ar);o.scale=(1,1,h);o.rotation_euler=(R.uniform(-.1,.1),R.uniform(-.25,.25),0)
    for i in range(16):o=B(R.uniform(.7,1.4),.2,.2,R.uniform(-1.5,1.5),-.1,.02+R.random()*.2,BR_ if i%3 else NOIR,.05,ar);o.rotation_euler=(0,R.uniform(-.4,.4),R.uniform(-.5,.5))
    ne=texte('Marceau','PlayfairDisplay',1.4,lum((1,.42,.28),7),(0,11,6.2) if not P_ else (0,11,8.4),ep=.03);large(ne,5.5 if P_ else 8)
    to=mat('to',(.5,.012,.008),.12,0,Subsurface_Weight=.25,Coat_Weight=.6);vb=mat('vb',(.06,.16,.03),.5)
    for x,y,s in((-3.6,1.8,.42),(-4.3,1.1,.36),(-3.9,2.7,.38),(3.9,2.6,.4),(4.6,1.9,.34)):
        rond([(0,-.8*s),(.55*s,-.72*s),(.95*s,-.2*s),(s,.15*s),(.75*s,.62*s),(.3*s,.72*s),(0,.62*s)],to,(x,y,z+.8*s),36);feuillage(x,y,z+1.52*s,.05,7,vb,(.14,.24),int(x*7))
    vv=mat('vv',(.02,.08,.03),.03,0,Transmission_Weight=.7,Coat_Weight=1);rond([(0,0),(.42,0),(.45,.05),(.45,1.75),(.2,2.3),(.17,3.1),(.2,3.12),(.2,3.25),(0,3.25)],vv,(5.4,4.4,z),40);rond([(0,0),(.44,0),(.05,.08),(.05,1.),(.4,1.25),(.5,1.8),(.4,2.3),(.38,2.3),(.47,1.8),(.36,1.3),(0,1.1)],vitre(),(-5.6,4,z),48);rond([(0,1.12),(.34,1.3),(.46,1.7),(0,1.7)],mat('vin',(.16,.004,.012),.02,0,Coat_Weight=1),(-5.6,4,z),40)
    for i in range(6):feuillage(R.choice([-1,1])*R.uniform(3.1,4.2),R.uniform(-1.6,.2),z+.05,.04,2,vb,(.2,.34),i)
    fa=mat('far',(.8,.76,.68),.95);
    for i in range(240):a=R.uniform(0,6.28);r=R.uniform(2.9,4.6);s=R.uniform(.008,.03);B(s,s,s*.5,math.cos(a)*r,math.sin(a)*r,z-.005,fa)
    K=lampe((-4.5,-1.5,6.5),(0,0,0),2,2,520,(1,.84,.64));F_=lampe((0,7.5,3.6),(0,0,.4),5,2,900,(1,.42,.14));G_=lampe((5,-1,4),(0,0,0),1.4,3,200,(1,.72,.5));H_=lampe((0,-7,4),(0,0,0),4,2,110,(1,.93,.86));ciel((.05,.025,.02),1)
    def m(p,f):fl=1+.12*math.sin(p*190)+.07*math.sin(p*71);F_.data.energy=560*fl;pb(FL).inputs['Emission Strength'].default_value=20*fl
    MJ.append(m);return .25,2.6
def d_montre():
    z=-3.2;ta=bois((.05,.022,.010),(.15,.07,.032),(1,10,1),(.28,.5));B(30,9,.3,0,2,z-.3,ta,.03);tapis=grain(mat('tap',r=.75),(.02,.03,.025),(.035,.05,.042),ech=70,relief=.3,dist=.004);B(6.4,4.4,.05,0,-.2,z,tapis,.02)
    dv=vide();B(40,.2,12,0,-2.2,-12.0,ta,0,dv)
    for i in range(-5,6):
        B(2.7,.08,1.15,i*2.9,-2.2-.12,-1.75,ta,.02,dv);o=rond([(0,-.0),(.05,0),(.05,.08),(.1,.12),(.09,.18),(0,.19)],LAITON,(i*2.9,-2.2-.16,-1.15),24,dv,(math.pi/2,0,0));B(2.7,.08,6,i*2.9,-2.2-.12,-8,ta,.02,dv)
    dv.location.z=z
    mu=grain(mat('mu',r=.85),(.055,.052,.047),(.09,.085,.078),ech=.8,relief=.3);B(50,.2,24,0,9,z-2,mu)
    for h in range(3):
        B(18,1.1,.1,0,8.3,z+2.6+h*2.9,ta)
        for i in range(7):
            x=-8+i*2.7+R.uniform(-.4,.4);t=R.uniform(.55,.95);zz=z+2.7+h*2.9
            if (i+h)%2:o=rond([(0,-.2),(t,-.2),(t*1.04,0),(t,.12),(t*.92,.12),(t*.9,.05),(0,.05)],LAITON if i%3 else NOIR,(x,8.0,zz+t),48);o.rotation_euler=(math.pi/2,0,0);o=rond([(0,0),(t*.9,0)],mat('cd',(.78,.75,.66),.5),(x,7.93,zz+t),48);o.rotation_euler=(math.pi/2,0,0);B(.05,.03,t*.7,x,7.88,zz+t,NOIR);o=B(.04,.03,t*.5,x,7.88,zz+t,NOIR);o.rotation_euler=(0,R.uniform(0,6),0)
            else:
                for k in range(4):B(.22+R.random()*.1,.8,R.uniform(1,1.6),x-.6+k*.34,8.2,zz,mat('li',[(.2,.05,.03),(.35,.27,.1),(.04,.08,.07),(.5,.45,.36)][R.randrange(4)],.7),.01)
    def roue(x,y,r,n,M):
        v=[];
        for i in range(n):
            for t,k in((0,.88),(.2,1),(.5,1),(.7,.88)):a=(i+t)/n*2*math.pi;v.append((math.cos(a)*r*k,math.sin(a)*r*k,0))
        m=len(v);v2=v+[(a*.72/ (1),b*.72,0) for a,b,_ in v];f=[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)];me=D.meshes.new('r');me.from_pydata(v2,[],f);o=obj(me,M,(x,y,z+.07));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.04
        for k in range(3):B(r*1.5,.06*r,.03,x,y,z+.065,M,0,None,(0,0,k*1.05))
    for x,y,r in((-2.3,-.9,.42),(-1.7,-.35,.26),(2.2,-.7,.36),(2.75,-1.1,.22),(-2.8,.3,.3)):roue(x,y,r,28,LAITON)
    for x,a in((1.5,.5),(1.75,.42)):o=B(.07,2.2,.07,x,-.4,z+.06,ACIER,.02);o.rotation_euler=(0,0,a)
    for i in range(3):o=rond([(0,-1),(.07,-1),(.09,-.9),(.09,.1),(.03,.2),(.02,1.),(0,1)],[LAITON,ACIER,NOIR][i],(-3.6+i*.32,.5,z+.13),20);o.rotation_euler=(math.pi/2,0,.12*i)
    la=vide(None,(-4.6,2.4,z)) if not P_ else vide(None,(-2.7,3.,z));B(.1,.1,3.6,0,0,0,LAITON,0,la);rond([(0,0),(.7,0),(.7,.12),(0,.14)],LAITON,(0,0,0),40,la);rond([(.12,.9),(.85,0),(.88,0),(.15,.93)],mat('abj',(.75,.55,.02),.35,Coat_Weight=.6),(.5,-.3,3.3),40,la);AM=lum((1,.7,.4),40);rond([(0,.2),(.16,.1),(.2,-.05),(0,-.2)],AM,(.5,-.3,3.55),20,la);lp=lampe(tuple(Vector(la.location)+Vector((.5,-.3,3.2))),(0,-.4,z),.7,.7,260,(1,.72,.42))
    K=lampe((-4.4,-4,4.4),(0,0,0),2.6,4.2,420,(1,.97,.93));F_=lampe((5,-2.6,2),(0,0,0),1.1,5,280,(.88,.94,1));G_=lampe((0,2.4,6),(0,0,0),5,1.5,340);H_=lampe((1,-8,.4),(0,0,0),.4,4,60);ciel((.05,.05,.05),1)
    def m(p,f):
        j=pas(p,[(.18,0),(.24,1),(.42,1),(.47,0)]);g=pas(p,[(.42,0),(.48,1),(.64,1),(.72,0)]);G_.data.color=(1,mi(1,.82,j),mi(1,.12,j));G_.data.energy=340+500*j+350*g;F_.data.color=(mi(.88,1,j),mi(.94,.85,j),mi(1,.2,j));pb(mu).inputs['Emission Color'].default_value=(1,.70,.0,1) if j>g else (.9,.9,.85,1);pb(mu).inputs['Emission Strength'].default_value=.35*j+.28*g
    MJ.append(m);return .15,1.6
def d_soin():
    pe=grain(mat('peinture',r=.8),(.7,.3,.35),(.75,.35,.4),ech=1.2,relief=.18,dist=.02);RP=[n for n in pe.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp.elements;v=[];f=[];N_=40;prof=[(-60,-1.26)]+[(1.2+math.sin(i/12*math.pi/2)*2.6,-1.26+(1-math.cos(i/12*math.pi/2))*2.6) for i in range(13)]+[(3.8,16)]
    for x in(-22,22):
        for y,zz in prof:v.append((x,y,zz))
    n=len(prof);f=[(i,n+i,n+i+1,i+1) for i in range(n-1)];me=D.meshes.new('cy');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));obj(me,pe)
    import objets as o_
    s=open('/home/user/site-web/soin/index.html').read();import re as r_;PR=json.loads(r_.sub(r'(nom|quoi|mot|tons):',r'"\1":',r_.search(r'window.SOINS=(\[.*?\]);',s,r_.S)[1]));LT=[];ml=mat('mot',(.8,.2,.2),.55)
    for i,q in enumerate(PR):t=texte(q['mot'],'Kalnia',1.,ml,(0,2.6,0),ep=.09,bis=.015);large(t,4.5 if not P_ else 2.75);LT.append(t)
    # socles : ils arrivent avec le flacon et repartent avec lui
    PO=[];BZ=[-1.05,-.52,-1.0,-.95,-1.05]
    for i in range(5):g=vide();rond([(0,-3),(1.28,-3),(1.32,-2.96),(1.32,-.04),(1.28,0),(0,0)],pe,(0,0,0),96,g);rond([(0,-3),(1.95,-3),(1.99,-2.96),(1.99,-.4),(1.95,-.36),(0,-.36)],pe,(.55,.5,0),96,g);PO.append(g)
    # ombres de feuillage projetées par la fenêtre
    fe=mat('ombre_f',(.02,.05,.02),.6)
    for q in range(4):
        cx,cy,cz=-4.6-q*.45,-3.4+q*.5,4.6-q*.5
        for j in range(15):o=B(.03,1.5,.004,cx+math.cos(j*.42+q)*.55,cy+math.sin(j*.42+q)*.55,cz,fe);o.rotation_euler=(.5+j*.03,.2,j*.42+q)
    l=D.lights.new('so','SUN');l.energy=3.4;l.angle=.03;l.color=(1,.93,.82);SO=D.objects.new('so',l);S.collection.objects.link(SO);SO.rotation_euler=(-Vector((-5,-4,5))).to_track_quat('-Z','Y').to_euler();lampe((4.5,-4,3.5),(0,0,0),2.4,4,170);lampe((-4,-4.5,1),(0,0,0),1.2,4,120);ciel((1,1,1),.42);C0=lambda i:.05+i*.225;io_=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
    def m(p,f):
        c=sum(io_(cl((p-C0(i-1)-.06)/.105)) for i in range(1,5));i0=int(min(4,c));t=c-i0;K=lambda i,k:col(PR[min(4,i)]['tons'][k]);a=tuple(mi(x,y,t) for x,y in zip(K(i0,0),K(i0+1,0)));a=tuple(x*.86 for x in a);RP[0].color=(*[x*.88 for x in a],1);RP[1].color=(*a,1);w=tuple(mi(x,y,t) for x,y in zip(K(i0,3),K(i0+1,3)));pb(ml).inputs['Base Color'].default_value=(*w,1)
        for i,g in enumerate(PO):
            d_=i-c;k=6.4 if not P_ else 3.6;g.location=(d_*k,0,BZ[i]-.05);cache(g,abs(d_)<1.02);X=(d_*(9 if not P_ else 5));LT[i].location=(X+(0 if not P_ else 0),2.4,(1.35 if not P_ else 1.55));LT[i].hide_render=abs(d_)>1.02
    MJ.append(m);return .05,3.2
def d_clavier():
    ta=bois((.06,.028,.013),(.17,.085,.04),(1,12,1),(.3,.5));TB=B(40,9,.3,0,1.2,-.3,ta,.03);mu=grain(mat('mu',r=.9),(.03,.032,.04),(.05,.052,.062),ech=1,relief=.25);B(60,.2,26,0,9.5,-8,mu)
    dv=vide();B(40,.2,12,0,-3.0,-12.0,ta,0,dv)
    for i in range(-5,6):
        B(2.7,.08,1.15,i*2.9,-3.0-.12,-1.75,ta,.02,dv);o=rond([(0,-.0),(.05,0),(.05,.08),(.1,.12),(.09,.18),(0,.19)],LAITON,(i*2.9,-3.0-.16,-1.15),24,dv,(math.pi/2,0,0));B(2.7,.08,6,i*2.9,-3.0-.12,-8,ta,.02,dv)
    NE=lum((1,.2,.04),9);NE2=lum((1,.2,.04),5)
    for i in range(11):B(.5,.4,9,-13+i*.62,9.2,-1.4,NOIR,.03)
    B(.07,.07,9.4,-6.1,9.1,-1.6,NE);B(.07,.07,9.4,-13.4,9.1,-1.6,NE);B(12,.08,.08,5.5,9.1,6.6,NE2)
    nm=texte('Fontanel','Saira',1.6,NE,(4.6,9.1,4.6) if not P_ else (0,9.1,5.6),ep=.03);large(nm,8.6 if not P_ else 5.4)
    # fenêtre sur la ville, la nuit
    for x in((9.4,14.4) if not P_ else (3.4,8.4)):B(4.6,.1,6,x,9.35,-1.4,mat('nuit',(.004,.006,.014),.1),0)
    for i in range(90):x=R.uniform(7.3,16.5) if not P_ else R.uniform(1.4,10);s=R.uniform(.03,.1);B(s,.02,s,x,9.25,R.uniform(-1.2,3.2),lum([(1,.7,.35),(.6,.8,1),(1,.35,.15)][i%3],R.uniform(4,16)))
    EC=lum((.2,.3,.7),1);tc=noeud(EC,'ShaderNodeTexCoord');nz=noeud(EC,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.55;nz.inputs['Detail'].default_value=1.5;nz.inputs['Distortion'].default_value=2.2;lien(EC,tc.outputs['Object'],nz.inputs['Vector']);RE=noeud(EC,'ShaderNodeValToRGB');RE.color_ramp.elements[0].position=.36;RE.color_ramp.elements[1].position=.68;lien(EC,nz.outputs[0],RE.inputs[0]);lien(EC,RE.outputs[0],pb(EC).inputs['Emission Color']);ec=vide();B(5.2,.12,2.7,0,0,0,NOIR,.05,ec);B(5.0,.02,2.5,0,-.07,.1,EC,0,ec);B(.2,.2,1.2,0,.2,-1.,NOIR,0,ec);TX_=large(texte('Fontanel','Saira',.7,lum((1,1,1),2.2),(0,-.1,1.35),ep=.002,bis=0,par=ec),3.1);la=vide()
    po=vide();rond([(0,0),(.42,0),(.52,.8),(.47,.8),(0,.7)],mat('pot',(.5,.48,.44),.7),(0,0,0),32,po);f_=feuillage(0,0,1.35,.75,170,grain(mat('fe',r=.5),(.02,.07,.02),(.07,.18,.05),ech=3,relief=0),(.2,.42),3);f_.parent=po
    K=lampe((-4.5,-4,5.5),(0,0,0),2.6,2.6,400,(1,.96,.92));F_=lampe((5.4,1.5,2.6),(0,0,0),1.2,4.4,520,(1,.3,.08));G_=lampe((-5.4,2.6,2.4),(0,0,0),1,4,380,(1,.3,.08));T_=lampe((0,3,6),(0,0,0),7,1.4,330);ciel((.015,.017,.024),1)
    CT=[(0,(1,.22,.04)),(.14,(1,.22,.04)),(.2,(.75,.8,1)),(.4,(.75,.8,1)),(.47,(.05,.14,1)),(.6,(.05,.85,.14)),(.7,(.05,.85,.14)),(.8,(1,.22,.04))]
    def m(p,f):
        c=pas(p,CT)
        if VAR in CK:c={'bleu':(.05,.14,1),'vert':(.05,.85,.14),'jaune':(1,.62,.03)}[VAR]
        for M in(NE,NE2):pb(M).inputs['Emission Color'].default_value=(*c,1)
        RE.color_ramp.elements[0].color=(c[0]*.03+.004,c[1]*.03+.004,c[2]*.03+.008,1);RE.color_ramp.elements[1].color=(*[x*.8+.03 for x in c],1);F_.data.color=G_.data.color=c;z=pas(p,[(0,-1.95),(.38,-1.95),(.47,-1.47),(.72,-1.47),(.82,-.60)]);TB.location.z=z-.3;dv.location.z=z;cache(TX_,p>.8);ec.location=(-1.1 if not P_ else -.6,3.6,z+(1.5));po.location=(-5.2 if not P_ else -2.1,2.6,z);v=p>.8 or p<.4;cache(ec,v);cache(po,v);cache(TX_,p>.8)
    MJ.append(m);return .1,2.6
FC=[None]
def d_w(i):return M4(FC[0]['o'][i]['w'])
FO,FS=globals()['d_'+SITE]()
# Matières propres aux nouveaux sites
for i,m_ in enumerate(d['mat']):
    M=MA[i]
    if m_['t']=='gem':
        n=M.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');ad=n.nodes.new('ShaderNodeAddShader');cc=[(.62,.26,.9),(.05,.14,.85),(.93,.95,1),(.8,.02,.06)][{'sa':1,'di':2,'ru':3}.get(VAR,0)]
        # dispersion : le rouge, le vert et le bleu ne sortent pas au même endroit
        prev=None
        for k,ior in((0,1.74),(1,1.77),(2,1.80)):
            g=n.nodes.new('ShaderNodeBsdfRefraction');g.inputs['Color'].default_value=(*[(.25+.75*cc[q])*1.5 if q==k else 0 for q in range(3)],1);g.inputs['IOR'].default_value=ior;g.inputs['Roughness'].default_value=0
            if prev is None:prev=g
            else:h=n.nodes.new('ShaderNodeAddShader');n.links.new(prev.outputs[0],h.inputs[0]);n.links.new(g.outputs[0],h.inputs[1]);prev=h
        gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=0;fr=n.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.77;mx=n.nodes.new('ShaderNodeMixShader');n.links.new(fr.outputs[0],mx.inputs[0]);n.links.new(prev.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0])
S.cycles.max_bounces=12;S.cycles.transmission_bounces=12
if SITE=='fleuriste':
    for x in OB[0]:
        x.modifiers.new('s','SUBSURF').render_levels=1;M=MA[d['obj'][0]['m']];b=pb(M).inputs;b['Subsurface Weight'].default_value=.22;b['Subsurface Radius'].default_value=(.6,.2,.15);b['Subsurface Scale'].default_value=.06;b['Sheen Weight'].default_value=.35;b['Roughness'].default_value=.5;bruit(M,34,.22,.01,5)
if SITE=='barber':
    for i,m_ in enumerate(d['mat']):
        if m_['m']<.4 and m_['t']=='MeshPhysicalMaterial':
            if m_['bump'] is None:bruit(MA[i],60,.25,.006,vor=True)
            pb(MA[i]).inputs['Coat Weight'].default_value=.25
if SITE=='bijoux':
    for i in(1,2):
        b=pb(MA[d['obj'][i]['m']]).inputs;b['Transmission Weight'].default_value=1;b['IOR'].default_value=2.2;b['Metallic'].default_value=0;b['Roughness'].default_value=0
# Ouverture : la caméra traverse le lieu avant d'arriver sur l'objet (lacet, hauteur, recul)
OUV={'sport':(-34,2.2,1.05),'barber':(30,.9,1.12),'fleuriste':(-26,.9,1.5),'bijoux':(-20,1.0,1.4),'soin':(-20,.8,1.35),'restaurant':(38,-.4,1.35),'montre':(-24,.7,1.7),'clavier':(32,1.6,1.4)}
def etat(p,por):
    if p>=5:
        t=p-5;etat_(0.,por);u=1-(1-(1-t)**2)**1.0;u=(1-t)**1.7;a,h,r_=OUV[SITE];L=cam.matrix_world.copy();P0=L.translation.copy();av=-(L.to_3x3()@Vector((0,0,1)));dist=P0.length;cib=P0+av*dist
        Q=cib+Matrix.Rotation(math.radians(a*u),3,'Z')@((P0-cib)*mi(1,r_,u))+Vector((0,0,h*u*(1 if SITE!='restaurant' else 1)));q0=L.to_quaternion();b=(cib-P0).to_track_quat('-Z','Y');n=(cib-Q).to_track_quat('-Z','Y');cam.matrix_world=Matrix.Translation(Q)@(n@b.inverted()@q0).to_matrix().to_4x4();cam.data.dof.focus_distance=max(.5,(cib-Q).length*.95);return
    etat_(p,por)
ex0=O.special
def etat_(p,por):
    if p<0 or p>=2:O.etat(p,por)
    else:ex0(None,p)
    S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=FO;bg.inputs[1].default_value=CIE;q=1 if p<0 else min(1,p);S.render.film_transparent=False
    FC[0]=d['img'][round(q*(N-1))]
    for m in MJ:m(q,None)
    MZ={'sport':-.25,'soin':-.45}.get(SITE,-99)
    if cam.location.z<MZ:  # sur téléphone, l'appareil reste au-dessus du sol
        dz=MZ-cam.location.z;cam.location.z=MZ;cam.data.shift_y-=dz*cam.data.lens/(abs(cam.location.y)*24)
    cam.data.dof.aperture_fstop=FS*(24/36)*.12
    for i in CACHE:
        for x in OB[i]:x.hide_render=True
    if SITE=='bijoux' and .5<q<.85:cam.data.clip_start=.01
