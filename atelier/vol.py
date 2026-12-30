# Petites pièces photoréalistes qui traversent l'écran pendant le film
import sys
sys.argv=[sys.argv[0],'x','essai'] if len(sys.argv)<2 else sys.argv
src=open('pieces.py').read();a=src.index("OUT=f'rp/");exec(src[:a]);exec(src[a:src.index("if SITE in('bijoux','fleuriste'")])
OUT='rp/vol';os.makedirs(OUT,exist_ok=True);ESS=False;studio(1.1);bg.inputs[1].default_value=.22;S.cycles.max_bounces=10;S.cycles.transmission_bounces=10
G=None
def neuf():
    for o in list(D.objects):
        if o.type in('MESH','FONT','EMPTY','CURVE'):D.objects.remove(o)
    return vide()
def fini(n,g,rot,ech):g.rotation_euler=rot;rend(n,300,300,ech)
def roue(r,n,M,par,z=0):
    v=[]
    for i in range(n):
        for t,k in((0,.86),(.2,1),(.5,1),(.7,.86)):a=(i+t)/n*2*math.pi;v.append((math.cos(a)*r*k,math.sin(a)*r*k,z))
    m=len(v);v2=v+[(x*.7,y*.7,z) for x,y,_ in v];me=D.meshes.new('r');me.from_pydata(v2,[],[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]);o=obj(me,M,(0,0,0),(0,0,0),par);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.13;b=o.modifiers.new('b','BEVEL');b.width=.015
    for k in range(3):B(r*1.45,.1*r,.1,0,0,z-.1,M,.01,par,(0,0,k*1.05))
    rond([(0,-.12),(.17*r,-.12),(.17*r,.05),(0,.05)],M,(0,0,z),40,par)
or_=mat('or',(.80,.50,.16),.2,1);ac=mat('ac',(.6,.61,.63),.22,1)
for i,(M,n,rot) in enumerate(((or_,30,(1.1,.3,0)),(ac,22,(.6,-.5,.3)),(or_,16,(1.3,-.4,.2)))):g=neuf();roue(1,n,M,g);fini(f'montre-{i}',g,rot,2.3)
g=neuf();rond([(0,.5),(.16,.46),(.2,.3),(.13,.2),(.12,-.5),(0,-.52)],ac,par=g,seg=40);B(.42,.06,.08,0,0,.44,mat('n',(.02,.02,.02),.5),0,g);fini('montre-3',g,(1.0,.5,0),1.3)
# clavier : touches et interrupteur
def touche(c,g,l=1.):
    M=mat('t',c,.42,Specular_IOR_Level=.45);bruit(M,60,.1,.004,2);v=[]
    for z,s in((0,.5),(.62,.36)):v+=[(-s*l,-s,z),(s*l,-s,z),(s*l,s,z),(-s*l,s,z)]
    me=D.meshes.new('k');me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]);o=obj(me,M,(0,0,-.3),(0,0,0),g);b=o.modifiers.new('b','BEVEL');b.width=.07;b.segments=5;o.data.polygons.foreach_set('use_smooth',[True]*6)
for i,(c,r,t) in enumerate((((1,.16,.02),(.9,.4,.3),'F'),((.78,.76,.72),(.7,-.5,-.2),'A'),((.02,.02,.025),(1.1,.3,.5),'Ctrl'))):g=neuf();touche(c,g);texte(t,'Saira',.3 if len(t)<2 else .19,mat('e',(1,1,1) if i!=1 else (.03,.03,.03),.5),(0,0,.325),(0,0,0),.002,0,g);fini(f'clavier-{i}',g,r,1.6)
# bijoux : pierres taillées
def gemme(cc):
    M=D.materials.new('g');M.use_nodes=True;n=M.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');prev=None
    for k,ior in((0,2.),(1,2.05),(2,2.1)):
        g=n.nodes.new('ShaderNodeBsdfRefraction');g.inputs['Color'].default_value=(*[(.3+.7*cc[q])*1.4 if q==k else 0 for q in range(3)],1);g.inputs['IOR'].default_value=ior;g.inputs['Roughness'].default_value=0
        if prev is None:prev=g
        else:h=n.nodes.new('ShaderNodeAddShader');n.links.new(prev.outputs[0],h.inputs[0]);n.links.new(g.outputs[0],h.inputs[1]);prev=h
    gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=0;fr=n.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=2;mx=n.nodes.new('ShaderNodeMixShader');n.links.new(fr.outputs[0],mx.inputs[0]);n.links.new(prev.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],ou.inputs[0]);return M
for i,(c,r) in enumerate((((.95,.97,1),(.5,.2,0)),((.62,.26,.9),(.9,-.4,0)),((.95,.97,1),(1.3,.5,0)))):
    g=neuf();n=8;v=[(0,0,-.85)];
    for R_,z,o in((1,0,0),(1,.06,.5),(.62,.36,0)):v+=[(math.cos((k+o)*2*math.pi/n)*R_,math.sin((k+o)*2*math.pi/n)*R_,z) for k in range(n)]
    f=[(0,1+(k+1)%n,1+k) for k in range(n)]
    for a in range(2):
        for k in range(n):p,q=1+a*n+k,1+a*n+(k+1)%n;u,w=1+(a+1)*n+k,1+(a+1)*n+(k+1)%n;f+=[(p,q,u),(q,w,u)] if a==0 else [(p,q,w),(p,w,u)]
    f.append(tuple(1+2*n+k for k in range(n)));me=D.meshes.new('g');me.from_pydata(v,[],f);me.validate();obj(me,gemme(c),(0,0,.2),(0,0,0),g);fini(f'bijoux-{i}',g,r,2.3)
# fleurs : pétales
for i,(c,r) in enumerate((((.55,.01,.04),(.4,.5,0)),((.85,.30,.42),(1.1,-.3,.4)),((.55,.01,.04),(1.5,.6,1)))):
    g=neuf();v=[];n=24
    for a in range(n):
        for b in range(n):x=a/(n-1)*2-1;y=b/(n-1);w=math.sin(min(1,y*.9+.12)*math.pi*.62)**.8;v.append((x*w*.62,y*1.5-.75,.35*x*x*w+.32*(y-.35)**2+.05*math.sin(x*4+y*3)))
    me=D.meshes.new('p');me.from_pydata(v,[],[(a*n+b,(a+1)*n+b,(a+1)*n+b+1,a*n+b+1) for a in range(n-1) for b in range(n-1)]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));M=mat('pe',c,.5,Subsurface_Weight=.4,Subsurface_Scale=.08,Sheen_Weight=.4);bruit(M,22,.2,.01,5);o=obj(me,M,(0,0,0),(0,0,0),g);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.015;fini(f'fleuriste-{i}',g,r,1.9)
# barber : peigne, rasoir, ciseaux
bo=bois((.30,.12,.04),(.55,.26,.10),(1,9,1));g=neuf();B(2,.5,.09,0,.25,0,bo,.03,g);[B(.035,.55,.07,-.92+k*.0708,-.24,.01,bo,.01,g) for k in range(27)];fini('barber-0',g,(.7,.3,.5),2.4)
g=neuf();B(1.5,.34,.035,.45,.05,0,ac,.01,g);o=B(1.7,.26,.13,-.95,-.32,-.05,bo,.05,g);o.rotation_euler=(0,0,.5);rond([(0,-.1),(.07,-.1),(.07,.1),(0,.1)],or_,(-.28,-.02,0),24,g);fini('barber-1',g,(.8,-.3,-.4),3.1)
g=neuf()
for s in(-1,1):
    o=B(1.5,.13,.04,.62,s*.11,.02*s,ac,.01,g);o.rotation_euler=(0,0,s*.13);o=B(.8,.09,.05,-.45,-s*.1,.02*s,ac,.02,g);o.rotation_euler=(0,0,s*.22);bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.045,major_segments=48,minor_segments=14);t=bpy.context.object;t.data.materials.append(ac);t.parent=g;t.location=(-1.02,-s*.27,0);t.data.polygons.foreach_set('use_smooth',[True]*len(t.data.polygons))
rond([(0,-.05),(.06,-.05),(.06,.07),(0,.07)],or_,(0,0,0),24,g);fini('barber-2',g,(.6,.4,.7),2.9)
# sport : disques
for i,(c,r) in enumerate((((.50,.008,.005),(1.0,.5,0)),((.012,.045,.42),(.5,-.6,0)),((.75,.38,.008),(1.2,-.3,0)))):g=neuf();M=mat('go',c,.42);bruit(M,60,.2,.004,3);rond([(.16,.07),(.4,.07),(.43,.085),(.6,.085),(.62,.075),(.92,.085),(.975,.08),(1,.05),(1,-.05),(.975,-.08),(.16,-.07),(.16,.07)],M,par=g,seg=96);rond([(.06,.09),(.15,.09),(.165,.07),(.165,-.07),(.06,-.09),(.06,.09)],ac,par=g);fini(f'sport-{i}',g,r,2.25)
# restaurant : tomate, basilic, olive ; soin : pétale et goutte
to=mat('to',(.55,.012,.008),.1,Subsurface_Weight=.25,Coat_Weight=.7);ve=mat('ve',(.05,.17,.02),.4)
g=neuf();rond([(0,-.8),(.55,-.72),(.95,-.2),(1,.15),(.75,.62),(.3,.72),(0,.62)],to,par=g,seg=48);feuillage(0,0,.75,.05,8,ve,(.28,.45),5).parent=g;fini('restaurant-0',g,(.5,.3,0),2.4)
g=neuf();v=[];n=20
for a in range(n):
    for b in range(n):x=a/(n-1)*2-1;y=b/(n-1);w=math.sin(y*math.pi)**.75;v.append((x*w*.5,y*1.7-.85,-.3*abs(x)*w+.25*math.sin(y*3)+.06*math.cos(y*30)*abs(x)*w))
me=D.meshes.new('b');me.from_pydata(v,[],[(a*n+b,(a+1)*n+b,(a+1)*n+b+1,a*n+b+1) for a in range(n-1) for b in range(n-1)]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=obj(me,ve,(0,0,0),(0,0,0),g);o.modifiers.new('s','SOLIDIFY').thickness=.02;fini('restaurant-1',g,(.6,-.3,.4),2)
g=neuf();ol=mat('ol',(.012,.008,.016),.12,Coat_Weight=.8);bpy.ops.mesh.primitive_torus_add(major_radius=.55,minor_radius=.33,major_segments=64,minor_segments=28);t=bpy.context.object;t.data.materials.append(ol);t.parent=g;t.data.polygons.foreach_set('use_smooth',[True]*len(t.data.polygons));fini('restaurant-2',g,(.9,.3,0),2)
