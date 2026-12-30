# Réunit les images d'un film en un seul fichier, dans l'ordre d'affinage. python paquet.py [qualité téléphone]
import glob,json,struct,os,io,re
from PIL import Image,ImageFilter,ImageEnhance,ImageChops
GR=('barber','fleuriste','bijoux','montre','soin','clavier')
def eclat(i):  # halo doux autour des lumières et couleurs plus profondes
    k=i.resize((i.width//4,i.height//4),Image.BILINEAR).point(lambda v:max(0,(v-150))*2.2).filter(ImageFilter.GaussianBlur(9)).resize(i.size,Image.BILINEAR).point(lambda v:v*.42)
    return ImageEnhance.Color(ImageEnhance.Contrast(ImageChops.screen(i,k)).enhance(1.08)).enhance(1.12)
from concurrent.futures import ProcessPoolExecutor
def un(a):
    d,o,ouv,mil=a;n=72 if d=='boisson' else 50;I=[f'a{i:02d}' for i in range(ouv)]
    for i in range(n):
        I.append(f'{i:03d}')
        if mil and i<n-1 and os.path.exists(f'{d}/img/film/{o}/m{i:03d}.webp'):I.append(f'm{i:03d}')
    O=[];
    for p in(8,4,2,1):O+=[k for k in I[::p] if k not in O]
    O.remove(I[-1]);O.insert(6,I[-1]);B=[]
    for k in O:
        i=Image.open(f'{d}/img/film/{o}/{k}.webp').convert('RGB');i=eclat(i) if d in GR else i;b=io.BytesIO();i.save(b,'WEBP',quality=62 if o=='p' else 66,method=4);B.append(b.getvalue())
    t=json.dumps([[k,len(b)] for k,b in zip(O,B)],separators=(',',':')).encode();open(f'{d}/img/film/{o}.bin','wb').write(struct.pack('<I',len(t))+t+b''.join(B));return d,o,len(I),sum(map(len,B))//1000
if __name__=='__main__':
    B='/tmp/claude-0/s/937174112847/scratchpad/bl/rl/';J=[]
    from pathlib import Path
    import sys;sys.path.insert(0,B[:-3]);from web3 import net
    if 'fins' in sys.argv:
        for d in GR:
            for o in 'pl':
                for f in Path(B+f'{d}-{o}-v').glob('*.png'):eclat(net(Image.open(f).convert('RGB'))).save(f"{d}/img/film/{o}/{'b' if d=='bijoux' else ''}{f.stem}.webp",quality=80,method=5)
    for d in('immobilier','sport','barber','fleuriste','bijoux','restaurant','montre','soin','clavier','boisson'):
        s=open(d+('/index.html' if d=='boisson' else '/film.js')).read();v=int((re.search(r'ouv:(\d+)',s) or [0,0])[1]);m=bool(re.search(r'mil:1',s));J+=[(d,o,v,m) for o in 'pl']
    with ProcessPoolExecutor(4) as e:
        for r in e.map(un,J):print(*r)
