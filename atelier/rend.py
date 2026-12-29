import sys,time,os,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_,mod,sortie,por,w,h,spp,liste=sys.argv
m=importlib.import_module(mod);por=por=='1';m.reglage(int(w),int(h),int(spp));os.makedirs(sortie,exist_ok=True)
ps=[(i,float(x)) for i,x in enumerate([y for y in liste.split(',') if y])] if ',' in liste or '.' in liste or liste.startswith('-') else [(i,i/(int(liste)-1)) for i in range(int(liste))]
for i,p in ps:
    f=f'{sortie}/{i:03d}.png'
    if os.path.exists(f) and '/t' not in sortie:continue
    t=time.time();m.etat(p,por);m.S.render.filepath=os.path.abspath(f);m.bpy.ops.render.render(write_still=True);print('IMG',i,p,round(time.time()-t,1),flush=True)
