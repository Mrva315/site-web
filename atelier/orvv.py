import sys
_,sortie,w,h,spp=sys.argv
from orv import *
import orv
_a=sys.argv;orv.reglage(int(_a[2]),int(_a[3]),int(_a[4]));os.makedirs(_a[1],exist_ok=True)
for i,n in enumerate((12,20,28)):
    f=os.path.abspath(f'{_a[1]}/o{i}.png')
    if os.path.exists(f):continue
    orv.etat(n/71,P_,1.);S.render.filepath=f;bpy.ops.render.render(write_still=True);print('IMG o',i,flush=True)
