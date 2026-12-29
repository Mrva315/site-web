from base import *
R=random.Random(4)
# ---- matières
trav=grain(mat('trav',r=.55),(.62,.55,.46),(.80,.74,.65),ech=1.1,relief=.12,dist=.03,etire=(1,1,5))
beton=grain(mat('beton',r=.85),(.36,.35,.33),(.52,.50,.47),ech=1.3,relief=.35,dist=.03)
bronze=mat('bronze',(.055,.043,.034),.35,.85);bois=grain(mat('bois',r=.5),(.26,.12,.05),(.48,.26,.12),ech=5,relief=.2,dist=.01,etire=(9,9,.5))
verre=mat('verre',(1,1,1),.0,0,Transmission_Weight=0);n=verre.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeMixShader');tr=n.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.82,.88,.88,1);gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.015;fr=n.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.75;n.links.new(fr.outputs[0],mx.inputs[0]);n.links.new(tr.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0])
blanc=mat('blanc',(.82,.79,.74),.8);plat=grain(mat('parquet',r=.35),(.30,.17,.085),(.45,.28,.15),ech=3,relief=.08,dist=.005,etire=(1,12,1),rug=(.25,.45))
lum=mat('lum',(1,.8,.55),.5,0,Emission_Color=(1,.66,.34),Emission_Strength=0);lin=grain(mat('lin',r=.95),(.66,.62,.55),(.78,.75,.69),ech=60,relief=.4,dist=.004);rid=mat('rideau',(.75,.71,.65),.9,0,Transmission_Weight=.15)
acier=mat('acier',(.5,.5,.5),.4,.9);jaune=mat('grue',(.85,.42,.02),.45);orange=mat('filet',(.75,.2,.03),.9);terre=grain(mat('terre',r=.95),(.20,.13,.08),(.40,.29,.19),ech=.35,relief=.9,dist=.25)
herbe=grain(mat('herbe',r=.9),(.055,.10,.025),(.13,.19,.05),ech=.8,relief=.9,dist=.2);bitume=grain(mat('bitume',r=.8),(.045,.045,.048),(.085,.085,.09),ech=9,relief=.25,dist=.01,rug=(.55,.9));trot=grain(mat('trottoir',r=.8),(.42,.40,.37),(.55,.53,.49),ech=2,relief=.1);peint=mat('peint',(.75,.75,.72),.7)
bleu=mat('bleu',(.012,.055,.55),.8);noir=mat('noir',(.02,.02,.022),.4)
feu=grain(mat('feuille',r=.55,Transmission_Weight=0),(.035,.075,.015),(.10,.17,.035),ech=.6,relief=0);tronc=grain(mat('tronc',r=.9),(.10,.07,.045),(.2,.15,.1),ech=6,relief=.6,dist=.03)
def brume(M,d0=70,d1=420,mx_=.8):
    n=M.node_tree;ou=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0];src=ou.inputs[0].links[0].from_socket;c=n.nodes.new('ShaderNodeCameraData');g=n.nodes.new('ShaderNodeMapRange');g.inputs[1].default_value=d0;g.inputs[2].default_value=d1;g.inputs[4].default_value=mx_;m=n.nodes.new('ShaderNodeMixShader');e=n.nodes.new('ShaderNodeEmission');n.links.new(c.outputs['View Distance'],g.inputs[0]);n.links.new(g.outputs[0],m.inputs[0]);n.links.new(src,m.inputs[1]);n.links.new(e.outputs[0],m.inputs[2]);n.links.new(m.outputs[0],ou.inputs[0]);BR.append(e)
BR=[]
# ---- terrain, rues
def plan(w,d,x,y,z,M):return obj(cube(w,d,.02),M,(x,y,z))
sol=plan(700,700,0,0,-.05,herbe);chantier=plan(44,34,0,2,-.02,terre)
for y in(-27,48):plan(700,11,0,y,.0,bitume);plan(700,3,0,y+7.2,.06,trot);plan(700,3,0,y-7.2,.06,trot)
for x in(-40,44):plan(11,700,x,0,.005,bitume)
for i in range(-40,41):plan(2.2,.16,i*6,-27,.025,peint)
parvis=plan(40,15,0,-12.5,.03,trot)
# ---- arbres : des milliers de feuilles sur des grappes
def arbre(g,H=8,ray=3,nf=15000):
    v=[];f=[];r=random.Random(g)
    gr=[(r.gauss(0,ray*.45),r.gauss(0,ray*.45),H*.62+r.gauss(0,ray*.36),r.uniform(.7,1.35)) for _ in range(20)]
    for i in range(nf):
        x,y,z,s=gr[i%20];d=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*s*r.random()**.35*1.15;p=Vector((x,y,z))+d;m=Euler((r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))).to_matrix();l=r.uniform(.075,.13);k=len(v)
        for q in((-.5,0,0),(0,-.9,.06),(.5,0,0),(0,.9,.06)):v.append(p+m@(Vector(q)*l))
        f.append((k,k+1,k+2,k+3))
    a=D.meshes.new('f');a.from_pydata(v,[],f);a.materials.append(feu)
    tv=[];tf=[]
    def br(p,q,r0,r1):
        k=len(tv);z=(Vector(q)-Vector(p)).to_track_quat('Z','Y').to_matrix()
        for P,rr in((p,r0),(q,r1)):
            for j in range(7):tv.append(Vector(P)+z@Vector((math.cos(j*.8976)*rr,math.sin(j*.8976)*rr,0)))
        for j in range(7):tf.append((k+j,k+(j+1)%7,k+7+(j+1)%7,k+7+j))
    br((0,0,-.1),(.1,.05,H*.42),.17,.11)
    for x,y,z,_ in gr[:11]:br((.1,.05,H*.4),(x*.8,y*.8,z),.075,.02)
    t=D.meshes.new('t');t.from_pydata(tv,[],tf);t.materials.append(tronc);return a,t
AR=[arbre(1),arbre(2,9.5,3.4),arbre(3,6.5,2.5,9000)]
def plante(i,x,y,s=1):
    a,t=AR[i%3]
    for me in(a,t):obj(me,None,(x,y,0),(0,0,x*7+y),None,(s,s,s))
for i in range(15):
    x=-98+i*14+R.uniform(-2,2)
    if abs(x+40)>8 and abs(x-44)>8:
        if x<-44 or x>20:plante(i,x,-17.8,R.uniform(.8,1.15))
        plante(i+1,x+5,39,R.uniform(.9,1.2))
for i in range(46):
    x,y=R.uniform(-150,150),R.uniform(52,130)
    plante(i,x,y,R.uniform(.8,1.4))
for x,y,s in((-24,2,1),(-27,14,1.2),(25,6,1.1),(29,-6,.8),(-22,-9,.7)):plante(int(x)&3,x,y,s)
# ---- quartier : immeubles voisins avec vraies fenêtres
fen=mat('fen',(.03,.04,.05),.06,0,Specular_IOR_Level=.9);fel=mat('fel',(.05,.04,.03),.2,0,Emission_Color=(1,.62,.3),Emission_Strength=0)
VO=[grain(mat('v%d'%i,r=.8),c,tuple(min(1,a*1.25) for a in c),ech=.5,relief=.1) for i,c in enumerate([(.30,.25,.20),(.36,.34,.31),(.24,.15,.105),(.42,.37,.30)])]
for _M in VO+[fen,fel,feu,herbe]:brume(_M)
def voisin(x,y,w,d,n,M,g):
    r=random.Random(g);
    for e in range(1,n+1):B(w+.5,d+.5,.22,x,y,e*3.2-.1,VO[(g+1)%4]) if g%3 else None
    if g%2:B(w*.6,d*.6,3.2,x,y,n*3.2+1,VO[(g+2)%4])
    B(w,d,n*3.2+1,x,y,0,M);v=[[],[]];f=[[],[]];lw=[.65,1.15,.85][g%3];lh=[1.9,1.6,2.2][g%3]
    def q(p):
        k=1 if r.random()<.3 else 0;b=len(v[k]);v[k]+=p;f[k].append((b,b+1,b+2,b+3))
    for e in range(n):
        z=1+e*3.2;nx=int(w/3)
        for i in range(nx):
            X=x-w/2+(i+.5)*w/nx
            for sg in(-1,1):Y=y+sg*(d/2+.03);q([(X-lw,Y,z),(X+lw,Y,z),(X+lw,Y,z+lh),(X-lw,Y,z+lh)][::sg])
        ny=int(d/3)
        for i in range(ny):
            Y=y-d/2+(i+.5)*d/ny
            for sg in(-1,1):X=x+sg*(w/2+.03);q([(X,Y-lw,z),(X,Y+lw,z),(X,Y+lw,z+lh),(X,Y-lw,z+lh)])
    for k in(0,1):me=D.meshes.new('v');me.from_pydata(v[k],[],f[k]);obj(me,[fen,fel][k])
g=0
for x,y,w,d,n in[(-70,20,22,16,7),(-66,58,26,14,9),(-34,72,20,16,6),(-4,74,24,14,8),(28,70,18,18,11),(66,62,24,16,7),(72,18,20,18,9),(74,-8,18,14,5),(-72,-6,20,12,5),(-105,40,24,18,12),(108,44,22,20,13),(-20,112,30,16,14),(24,120,26,18,17),(-70,118,24,18,15),(70,116,28,16,12),(-120,-10,20,18,8),(120,4,22,16,9),(-60,-58,26,14,5),(62,-60,24,16,6),(150,90,28,20,16),(-150,96,26,20,14)]:g+=1;voisin(x,y,w,d,n,VO[g%4],g)
# ---- l'immeuble
L,P,H,N,CI=20.,12.5,3.3,10,6;ET=[]
def bay(x,z,w,h,par,y,lib=False):
    g=vide(par,(x,y,z));f=.07;B(f,.12,h,-w/2+f/2,0,0,bronze,0,g);B(f,.12,h,w/2-f/2,0,0,bronze,0,g);B(w,.12,f,0,0,0,bronze,0,g);B(w,.12,f,0,0,h-f,bronze,0,g);B(w-.1,.012,h-.1,0,0,.05,verre,0,g);return g
for e in range(N):
    z=e*H;E=dict(z=z);r=random.Random(e+20)
    a=vide(None,(0,0,z));E['pot']=[B(.42,.42,H-.32,x,y,0,beton,0,a) for x in(-9,-3,3,9) for y in(-3.6,4.6)]+[B(6,2.4,H-.32,-2,4.75,0,beton,0,a)]
    E['dal']=[B(L,P,.32,0,0,z+H-.32,beton)];E['etais']=[B(.07,.07,H-.32,x*2.4-8.4,y,z,acier) for x in range(8) for y in(-5.4,-1.2,3)]
    E['nez']=[B(L+.7,.5,.62,0,-P/2-.05,z+H-.52,trav,.02),B(.5,P+.3,.62,-L/2-.1,.1,z+H-.52,trav,.02),B(.5,P+.3,.62,L/2+.1,.1,z+H-.52,trav,.02)]
    y0=-P/2+2.6;b=[];W=(L-.8)/6
    for i in range(6):
        if e==CI and i in(2,3):continue
        b.append(bay(-L/2+.4+W*(i+.5),z+.02,W-.02,H-.56,None,y0))
    E['vit']=b;co=[]
    for sg in(-1,1):
        X=sg*(L/2-.12)
        for k,(yy,ww) in enumerate([(-P/2+1.1,1.6),(.3,2.2),(4.9,2.4)]):co.append(B(.26,ww,H-.3,X,yy,z,trav,.01))
        for yy,ww in((-1.0-.12,2.0),(2.6,2.5)):
            gg=bay(0,z+.02,ww,H-.56,None,0);gg.rotation_euler[2]=math.pi/2;gg.location=(X,yy-.15,z+.02);co.append(gg)
    co.append(B(L-.5,.25,H-.32,0,P/2-.2,z,trav));E['cot']=co
    it=[B(L-.6,P-3.2,.03,0,1.3,z+.0,plat),B(L-.6,P-3.2,.03,0,1.3,z+H-.37,blanc)]
    if e!=CI:
        it+=[B(L-.8,.1,H-.4,0,2.4+r.uniform(-.8,.8),z,blanc)]+[B(.12,5,H-.4,x,-.6,z,blanc) for x in(-3.2,3.3)]
        for i in range(6):
            X=-L/2+.4+W*(i+.5)
            if r.random()<.55:
                for j in range(7):it.append(B(.09,.09,H-.62,X-W/2+.2+j*.11,y0+.3+(j%2)*.05,z+.03,rid))
            if r.random()<.6:it.append(B(r.uniform(1.2,2.2),.8,r.uniform(.5,.8),X,y0+r.uniform(1.2,2),z,lin,.06))
            if r.random()<.75:it.append(B(1.1,.5,.03,X,y0+1.6,z+H-.42,lum))
    E['int']=it
    ga=[B(L-.5,.018,1.0,0,-P/2+.12,z+.1,verre),B(L-.4,.06,.05,0,-P/2+.12,z+1.1,bronze)];E['gar']=ga;sc=[]
    X0=[-6.6,3.6,-1.4,6.4,-4.6,1.2,-7.6,5.2,-2.6,7][e]
    if e==CI:X0=-7.6
    for j in range(17):sc.append(B(.07,.2,H-.62,X0-1.2+j*.15,-P/2+.42,z+.05,bois))
    X1=X0+(11 if X0<0 else -11);X1=max(-8,min(8,X1))
    for j in range(13):sc.append(B(.07,.2,H-.62,X1-.9+j*.15,-P/2+.42,z+.05,bois))
    E['scr']=sc;pl=[]
    for x in(-9.1,9.1):
        if e and r.random()<.9:
            pl.append(B(1.1,.5,.5,x,-P/2+.7,z,trav,.02));o=obj(AR[2][0],None,(x,-P/2+.7,z-.35),(0,0,e),None,(.2,.18,.27));pl.append(o)
    E['pla']=pl;E['lat']=[]
    # échafaudage
    for x in range(9):E['lat']+=[B(.05,.05,H,-L/2-.3+x*2.575,-P/2-1.3,z,acier),B(.05,.05,H,-L/2-.3+x*2.575,-P/2-.5,z,acier)]
    E['lat']+=[B(L+.7,.8,.05,0,-P/2-.9,z+1.9,bois),B(L+.7,.04,.04,0,-P/2-1.3,z+2.9,acier),B(L+.7,.04,.04,0,-P/2-1.3,z+2.4,acier)]
    ET.append(E)
toit=[B(L+.9,.4,.9,0,-P/2-.1,N*H-.2,trav,.02),B(L+.9,.4,.9,0,P/2,N*H-.2,trav,.02),B(.4,P,.9,-L/2-.2,0,N*H-.2,trav,.02),B(.4,P,.9,L/2+.2,0,N*H-.2,trav,.02),B(8,5,2.6,1,2,N*H,trav,.02)]
# ---- l'appartement du sixième
z=CI*H;y0=-P/2+2.6;AP=vide(None,(0,0,z));I=lambda w,d,h,x,y,zz,M,b=0:B(w,d,h,x,y,zz,M,b,AP)
W=(L-.8)/6;PO=[bay(-W/2,0,W,H-.56,AP,y0+.02),bay(W/2,0,W,H-.56,AP,y0+.02)]
I(13,.12,H-.4,0,3.0,0,blanc);I(.12,7,H-.4,-6.3,-.4,0,blanc);I(.12,7,H-.4,6.3,-.4,0,blanc)
for j in range(34):I(.13,.05,H-.45,-6.2+j*.17,2.92,0,bois)
def canape(x,y,w,M):
    I(w,1.0,.2,x,y,.12,M,.05);n=3
    for i in range(n):I((w-.44)/n-.02,.82,.2,x-(w-.44)/2+(i+.5)*(w-.44)/n,y-.06,.32,M,.07);I((w-.44)/n-.04,.24,.5,x-(w-.44)/2+(i+.5)*(w-.44)/n,y+.34,.44,M,.09)
    for s in(-1,1):I(.22,1.0,.5,x+s*(w/2-.11),y,.12,M,.07)
canape(.2,1.7,3.4,lin)
for x,M,a in((-.9,bleu,.25),(1.25,bleu,-.2),(.75,bois,.1)):
    o=I(.5,.16,.46,x,1.72,.54,M if M!=bois else rid,.07);o.rotation_euler=(-.35,0,a)
I(4.6,3.2,.02,.2,.2,.03,grain(mat('tapis',r=1),(.60,.56,.50),(.72,.69,.63),ech=30,relief=.7,dist=.01));I(1.5,.8,.06,.2,.35,.36,bois,.02);I(1.3,.6,.32,.2,.35,.03,noir,.01)
for x,y,h,M in((-.1,.3,.22,trav),(.5,.45,.09,blanc)):I(.2,.2,h,x,y,.42,M,.05)
fa=vide(AP,(-2.9,.7,0));fa.rotation_euler[2]=-.75
for a in[(.85,.8,.18,0,0,.26,lin,.06),(.85,.2,.55,0,.36,.3,lin,.07),(.08,.8,.4,-.44,0,.1,bois,.02),(.08,.8,.4,.44,0,.1,bois,.02)]:B(*a[:6],a[6],a[7],fa)
I(3.2,.45,.5,4.2,2.6,.25,bois,.015);I(1.6,.05,1.1,4.2,2.9,1.1,bleu,.01);I(.03,.03,1.55,-1.95,2.2,0,noir);o=I(.42,.42,.36,-1.95,2.2,1.5,mat('abat',(.9,.8,.62),.9,0,Emission_Color=(1,.66,.34),Emission_Strength=2.2),.08)
o=obj(AR[2][0],None,(5.3,-1.6,z-.9),(0,0,1),None,(.36,.36,.42));B(.55,.55,.5,5.3,-1.6,z,trav,.05);AMB=[o]
for i in range(3):
    I(.9,.03,1.25,-4.9+i*1.0,2.88,.95,noir,.005);I(.8,.035,1.15,-4.9+i*1.0,2.87,1.0,[rid,bleu,trav][i],.003)
I(1.9,.9,.05,-4.0,-1.0,.7,bois,.015)
for x,y in((-4.8,-1.35),(-3.2,-1.35),(-4.8,-.65),(-3.2,-.65)):I(.06,.06,.7,x,y,0,noir)
for x,y,a in((-4.5,-1.75,0),(-3.5,-1.75,0),(-4.5,-.25,3.14),(-3.5,-.25,3.14)):
    c=vide(AP,(x,y,0));c.rotation_euler[2]=a;B(.46,.46,.06,0,0,.44,lin,.025,c);B(.46,.06,.42,0,-.2,.5,lin,.025,c);[B(.035,.035,.44,u,v,0,noir,0,c) for u in(-.18,.18) for v in(-.18,.18)]
s_=D.lights.new('susp','POINT');I(.02,.02,.9,-4,-1,H-1.35,noir);I(.5,.5,.24,-4,-1,H-1.6,mat('susp',(.95,.9,.8),.8,0,Emission_Color=(1,.7,.4),Emission_Strength=3),.11)
for i in range(9):I(.2,.03+R.random()*.02,.18+R.random()*.1,3.1+i*.05,2.6,.75,[bleu,rid,bois,trav,noir][i%5]).rotation_euler=(0,0,1.57)
I(.16,.16,.34,5.1,2.6,.75,trav,.06)
I(6,.12,.03,0,2.2,H-.42,lum);I(6,.12,.03,0,-.6,H-.42,lum)
pl=D.lights.new('int','AREA');pl.shape='RECTANGLE';pl.size=6;pl.size_y=3;pl.color=(1,.74,.48);lo=D.objects.new('int',pl);S.collection.objects.link(lo);lo.location=(0,.6,z+H-.5);lo.visible_camera=False
AL=D.lights.new('x','POINT')
# ---- grue
GR=vide(None,(15.5,9,0))
def treillis(w,l,par,ver=True):
    n=int(l/w)
    for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
        if ver:B(.11,.11,l,a*w/2,b*w/2,0,jaune,0,par)
        else:B(l,.1,.1,l/2,a*w/2,(b+1)*w/2,jaune,0,par)
    for i in range(n):
        for sg in(-1,1):
            q=w*1.41
            if ver:o=B(.05,.05,q,-w/2,sg*w/2,i*w,jaune,0,par);o.rotation_euler=(0,math.pi/4,0);o=B(.05,.05,q,sg*w/2,-w/2,i*w,jaune,0,par);o.rotation_euler=(-math.pi/4,0,0)
            else:o=B(.05,.05,q,i*w,sg*w/2,0,jaune,0,par);o.rotation_euler=(0,math.pi/4,0)
treillis(1.7,46,GR);FL=vide(GR,(0,0,46));treillis(1.3,34,FL,False);co=vide(FL);co.rotation_euler[2]=math.pi;treillis(1.3,11,co,False);B(3,1.6,1.8,-9,0,-1.2,beton,0,FL);B(1.4,1.4,1.9,1.4,-1.3,-1.4,peint,.05,FL);B(.15,.15,6,0,0,1.3,jaune,0,FL)
cab=B(.03,.03,1,22,0,0,noir,0,FL);cha=B(3,.5,.4,22,0,0,beton,0,FL)
for i in range(18):B(2.4,.06,2,-24+i*2.8,-15.6,0,mat('pal%d'%i,(.02,.09,.6) if i%2 else (.72,.72,.70),.6)) if 0 else None
PAL=[B(2.7,.06,2,-22.5+i*2.8,-15.2,0,bleu if i%3==0 else peint) for i in range(17)]
# ---- ciel et soleil
Wd=D.worlds.new('w');S.world=Wd;Wd.use_nodes=True;nt=Wd.node_tree;sky=nt.nodes.new('ShaderNodeTexSky');bg=nt.nodes['Background']
sky.sky_type='MULTIPLE_SCATTERING';sky.sun_size=math.radians(1.2);sky.sun_intensity=.6;sky.altitude=50
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.4);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.1;nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.6;ra=nt.nodes.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.52;ra.color_ramp.elements[1].position=.78;ra.color_ramp.elements[1].color=(.6,.6,.6,1);mxx=nt.nodes.new('ShaderNodeMix');mxx.data_type='RGBA'
nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],nz.inputs['Vector']);nt.links.new(nz.outputs[0],ra.inputs[0]);nt.links.new(ra.outputs[0],mxx.inputs[0]);nt.links.new(sky.outputs[0],mxx.inputs[6]);nt.links.new(mxx.outputs[2],bg.inputs[0])
nu=mxx.inputs[7]
cam=camera(35);cam.data.dof.use_dof=False
def etat(p,por):
    # chantier
    for e,E in enumerate(ET):
        t=.05+e*.031;g=cl((p-t)/.03);d=cl((p-t-.02)/.025);v=(p-t-.085)/.05;f=p-t-.13
        for o in E['pot']:o.scale.z=max(.001,g);o.hide_render=g<=0
        for o in E['dal']:o.scale.x=max(.001,d);o.location.x=-L/2*(1-d);o.hide_render=d<=0
        for o in E['etais']:o.hide_render=not(g>.5 and v<.4)
        for i,o in enumerate(E['vit']):cache(o,v>i/7)
        for i,o in enumerate(E['cot']):cache(o,v>.2+i*.09)
        for o in E['int']:o.hide_render=v<1
        for i,o in enumerate(E['nez']):o.hide_render=v<.6+i*.15
        for o in E['gar']:o.hide_render=f<.02
        for i,o in enumerate(E['scr']):o.hide_render=f<.02+i*.0012
        for o in E['pla']:o.hide_render=f<.06
        for o in E['lat']:o.hide_render=not(d>.6 and f<.035)
    for i,o in enumerate(toit):o.hide_render=p<.44+i*.006
    cache(AP,p>.37);lo.hide_render=p<.4;AMB[0].hide_render=p<.4
    fini=p>.475;parvis.hide_render=p<.44
    for i,o in enumerate(PAL):o.hide_render=p>.44+i*.002
    chantier.hide_render=p>.47;cache(GR,p<.46);a=.9+math.sin(p*46)*.75+p*2;FL.rotation_euler[2]=math.pi+a;l=12+8*math.sin(p*70);cab.scale.z=l;cab.location.z=-l;cha.location.z=-l-.4
    # lumière : matin, plein jour, heure dorée, crépuscule
    el=pas(p,[(0,14.),(.22,38.),(.42,16.),(.52,5.),(.64,1.6),(1,1.2)]);az=pas(p,[(0,-60.),(.42,28.),(.6,48.),(1,50.)]);sky.sun_elevation=math.radians(el);sky.sun_rotation=math.radians(180-az)
    k=pas(p,[(0,.12),(.2,.085),(.42,.115),(.54,.17),(.66,.2),(1,.24)]);bg.inputs[1].default_value=k;nu.default_value=pas(p,[(0,(9,7.5,6.6,1)),(.22,(11,11,11,1)),(.46,(9,6.6,4.8,1)),(.62,(3.6,2.1,1.6,1))]);mp.inputs['Location'].default_value=(p*1.6,p*.5,0);nz.inputs['Scale'].default_value=2.1
    nt_=sm(p,.4,.58);pb(lum).inputs['Emission Strength'].default_value=nt_*16;pb(fel).inputs['Emission Strength'].default_value=nt_*2.4;pl.energy=nt_*210
    for e in BR:e.inputs[0].default_value=(*pas(p,[(0,(.50,.60,.74)),(.24,(.50,.64,.84)),(.44,(.72,.62,.55)),(.56,(.60,.40,.30)),(.68,(.22,.17,.18))]),1);e.inputs[1].default_value=pas(p,[(0,.8),(.44,.75),(.6,.55),(.7,.3)])
    ouv=sm(p,.62,.73);PO[0].location.x=-W/2-ouv*(W-.1);PO[1].location.x=W/2+ouv*(W-.1)
    # caméra
    zc=CI*H+1.55
    if por:
        A=[(0,((-13,-61,3),(1,0,15),23)),(.2,((-18,-58,8),(0,0,15.5),23)),(.44,((13,-54,17),(0,0,15.5),23)),(.56,((5,-30,zc+3),(0,0,zc+.4),29)),(.64,((0,-13.2,zc+.1),(0,0,zc-.05),29)),(.78,((0,-5.2,zc),(.2,3,zc-.2),27)),(1,((-.7,-3.6,zc-.05),(.3,3,zc-.35),25))]
    else:
        A=[(0,((-20,-52,2.6),(3,0,13.5),30)),(.2,((-27,-48,8),(2,0,14),30)),(.44,((17,-46,17),(-1.5,0,16.5),30)),(.56,((7,-24,zc+2),(0,0,zc+.2),32)),(.64,((0,-11.6,zc+.1),(0,0,zc-.05),30)),(.78,((0,-4.6,zc),(.1,3,zc-.15),24)),(1,((-1.6,-3.0,zc-.05),(.7,3,zc-.42),22))]
    pos=pas(p,[(a,b[0]) for a,b in A]);vi=pas(p,[(a,b[1]) for a,b in A]);cam.data.lens=pas(p,[(a,float(b[2])) for a,b in A]);vise(cam,pos,vi)
    S.view_settings.exposure=pas(p,[(0,0.),(.5,.1),(.66,.35),(.8,.25),(1,.2)])
