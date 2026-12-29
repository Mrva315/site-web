# Vues finales au choix : disques, couleurs, pierres, fauteuils, garnitures. python var.py sortie w h spp [seulement]
import sys,time
_,sortie,w,h,spp=sys.argv[:5];seul=sys.argv[5].split(',') if len(sys.argv)>5 else None
import lieux as L,objets as O
from lieux import *
sortie,w,h,spp=sys.argv[1:5];seul=sys.argv[5].split(',') if len(sys.argv)>5 else None
O.reglage(int(w),int(h),int(spp));os.makedirs(sortie,exist_ok=True)
def rend(nom,apres=None,p=1.,v='',png=False):
    f=os.path.abspath(f'{sortie}/{nom}.png')
    if seul and nom not in seul or os.path.exists(f) and not seul:return
    t=time.time();O.VAR=v;L.VAR=v;L.etat(p,P_)
    if apres:apres()
    S.render.filepath=f;bpy.ops.render.render(write_still=True);print('IMG',nom,round(time.time()-t,1),flush=True)
D_=d['img'][-1]
if SITE=='sport':
    ref=.6;tous=[o for o in D.objects if o.type in('MESH','FONT','CURVE')]
    def famille(g):
        l=[g] if g.type!='EMPTY' else []
        for c in g.children:l+=famille(c)
        return l
    def montre(l,deco=False):
        for k in DISQ:cache(DISQ[k],False)
        for i in range(4,16):
            if i in(7,8,9,13,14,15):
                for x in OB[i]:x.hide_render=x not in l
        for o in tous:o.visible_camera=deco or o in l
        S.render.film_transparent=not deco
    def disque(k,j):
        def f():
            g=DISQ[k,j];montre(famille(g));g.location=((-1,1)[j]*ref,0,0);g.rotation_euler=(0,0,0);cache(g,True)
        return f
    def verrou(j):
        def f():
            l=[OB[i][0] for i in((7,8,9),(13,14,15))[j]];montre(l);C.view_layer.update();ax=COTE[j].matrix_world.to_3x3()@Vector(((-1,1)[j],0,0));ch=.07+sum(L.EP[:3])+.024+.06
            for x in l:x.matrix_world=Matrix.Translation(ax*(ref-ch))@x.matrix_world
        return f
    rend('vide',lambda:montre([],True))
    rend('tige',lambda:montre([OB[i][0] for i in(0,1,2,3,4,5,6,10,11,12)]))
    for j in(0,1):
        for k in range(5):rend(f'd{k}{j}',disque(k,j))
        rend(f'v{j}',verrou(j))
    L.etat(1.,P_);C.view_layer.update();out=[]
    dg=C.evaluated_depsgraph_get();Pm=cam.calc_matrix_camera(dg,x=int(w),y=int(h))@cam.matrix_world.inverted()
    for j in(0,1):
        a,b=[Pm@(COTE[j].matrix_world@Vector(((-1,1)[j]*x,0,0))).to_4d() for x in(0,1)];q=lambda v:((v.x+v.w)/2,(v.w-v.y)/2,v.w);a,b=q(a),q(b);out.append([[round(x,5) for x in a],[round(y-x,5) for x,y in zip(a,b)]])
    json.dump(out,open(f'{sortie}/axe.json','w'));print(out)
elif SITE=='fleuriste':
    CO=[('#4a0009','#c40a1e'),('#a81f50','#f57ba2'),('#e0662c','#ffd3a6'),('#d9c078','#fffaf0')];NP,NU,NV=(32,12,13) if P_ else (42,18,20)
    import re as _re
    def al(i,k):x=math.sin(i*127.1+k*311.7)*43758.5453;return x-math.floor(x)
    def teinte(c):
        a,b=map(lambda h:np.array(col(h)),CO[c]);o=[]
        for i in range(NP):
            t=i/(NP-1)
            for v in range(NV+1):
                for u in range(NU+1):x=v/NV;U=abs(u/NU*2-1);m=cl(.12+x*.72+U*U*.18+(al(i,9)-.5)*.14);s=mi(.42,1,sm(x,.05,.75))*mi(.78,1,t);o.append((*((a*(1-m)+b*m)*s),1))
        OB[0][0].data.color_attributes['Col'].data.foreach_set('color',np.array(o,dtype=np.float32).ravel());OB[0][0].data.update()
    def ferme(k):
        r=d['img'][k];inv=M4(D_['o'][2]['w'])@M4(r['o'][2]['w']).inverted();o=[]
        for a,b in zip(D_['o'],r['o']):
            o.append(dict(b,w=[x for c in (inv@M4(b['w'])).transposed() for x in c]) if b else None)
        return dict(D_,o=o)
    PH=[2,9,14,17,20,25]
    for c in range(4):
        rend(f'c{c}',lambda:teinte(c))
        for n,k in enumerate(PH):
            d['img'][-1]=ferme(k);rend(f'c{c}{n}',lambda:teinte(c));d['img'][-1]=D_
elif SITE=='bijoux':
    PIE=[(.62,.26,.9),(.05,.14,.85),(.93,.95,1),(.8,.02,.06)];TE=['#e9b48c','#f2c25e','#e8e9ee'];SO=[(.44,.30,.60),(.10,.20,.62),(.55,.60,.66),(.60,.10,.14)];G=MA[d['obj'][14]['m']];rf=[n for n in G.node_tree.nodes if n.type=='BSDF_REFRACTION']
    def pose(i,j):
        for q,n in enumerate(rf):n.inputs['Color'].default_value=(*[(.25+.75*PIE[i][q])*1.5 if q==z else 0 for z in range(3)],1)
        pb(MA[0]).inputs['Base Color'].default_value=(*col(TE[j]),1);pb([m for m in D.materials if m.name.startswith('soie')][0]).inputs['Base Color'].default_value=(*SO[i],1)
    for i in range(4):
        for j in range(3):rend(f'{i}{j}',lambda:pose(i,j))
elif SITE=='barber':
    T_=[(1,1,1),(.45,.62,1),(1,.25,.2)];ch=[range(0,38),range(38,76),range(76,114)];sp=lampe((0,-2.6,4.2),(0,0,.8),.7,.7,0)
    def fau(i):
        def f():
            X=(i-1)*(1.12 if P_ else 1.42)
            for k in range(3):
                for q in ch[k]:
                    for x in OB[q]:x.matrix_world=Matrix.Translation((0,-.55 if k==i else .25,0))@x.matrix_world
            if P_:cam.location.x+=X*.92
            sp.location.x=X;sp.rotation_euler=(Vector((X,-.5,.8))-sp.location).to_track_quat('-Z','Y').to_euler();sp.data.energy=260;sp.data.color=T_[i]
        return f
    for i in range(3):rend(f's{i}',fau(i))
elif SITE=='montre':
    for c in('c0','c1'):rend(c,None,1.,c)
elif SITE=='clavier':
    for c in('bleu','vert','jaune'):rend(c,None,1.,c)
elif SITE=='restaurant':
    for g in('nu','g_mozza','g_tomate','g_basilic','g_olive','g_champignon','g_jambon'):rend(g,None,-1.,g)
