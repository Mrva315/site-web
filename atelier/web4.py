# Pièces détachées -> WebP, et images d'entre-deux déduites là où le mouvement est faible
from web3 import *
import cv2,shutil,sys
from entre import milieu
def pc(a):
    f,o,q,op=a;i=Image.open(f).convert('RGBA');os.makedirs(os.path.dirname(o),exist_ok=True);r=net(i.convert('RGB'))
    if op:r.save(o,quality=q,method=5)
    else:r.putalpha(i.getchannel('A'));r.save(o,quality=q,alpha_quality=90,method=5)
def un(a):
    s,O=a;R=json.load(open('tri.json'))[f'{s}-{O}'];d=f'r/immo-{O}' if s=='immo' else f'rl/{s}-{O}';site={'immo':'immobilier'}.get(s,s);n=0
    for i,e in enumerate(R):
        o=f'{W}{site}/img/film/{O}/m{i:03d}.webp'
        if os.path.exists(o):continue
        if e>1.6:
            f=f'rl/{s}-{O}-m/{i:03d}.png'
            if not os.path.exists(f):continue
            im=Image.open(f).convert('RGB')
        else:m,_=milieu(*[cv2.imread(f'{d}/{j:03d}.png')[...,:3] for j in(i,i+1)]);im=Image.fromarray(m[...,::-1].copy())
        (ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.13)).enhance(1.16).filter(ImageFilter.UnsharpMask(1.0,55,2)) if s=='immo' else net(im)).save(o,quality=72,method=5);n+=1
    return s,O,n,sum(os.path.exists(f'{W}{site}/img/film/{O}/m{i:03d}.webp') for i in range(len(R))),len(R)
if __name__=='__main__':
    D={'bijoux':'bijoux/img/tour/','fleuriste':'fleuriste/img/bouquet/','restaurant':'restaurant/img/assiette/','boisson':'boisson/img/pack/','barber':'barber/img/couloir/'};J=[]
    for s,o in D.items():
        for f in glob.glob(f'rp/{s}/*.png'):
            t=f'{W}{o}{os.path.basename(f)[:-4]}.webp'
            if not os.path.exists(t) or os.path.getmtime(t)<os.path.getmtime(f):J.append((f,t,80,s=='barber'))
        if os.path.exists(f'rp/{s}/info.json'):os.makedirs(W+o,exist_ok=True);shutil.copy(f'rp/{s}/info.json',W+o+'info.json')
    with ProcessPoolExecutor(2) as e:list(e.map(pc,J))
    if len(sys.argv)>1:
        with ProcessPoolExecutor(3) as e:
            for r in e.map(un,[(s,O) for s in('sport','barber','fleuriste','bijoux','soin','restaurant','montre','clavier','boisson','immo') for O in 'pl']):print(*r)
