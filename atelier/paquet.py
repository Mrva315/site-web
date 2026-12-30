# Réunit les images d'un film en un seul fichier, dans l'ordre d'affinage. python paquet.py [qualité téléphone]
import glob,json,struct,os,io,re
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def un(a):
    d,o,ouv,mil=a;n=72 if d=='boisson' else 50;I=[f'a{i:02d}' for i in range(ouv)]
    for i in range(n):
        I.append(f'{i:03d}')
        if mil and i<n-1:I.append(f'm{i:03d}')
    O=[];
    for p in(8,4,2,1):O+=[k for k in I[::p] if k not in O]
    O.remove(I[-1]);O.insert(6,I[-1]);B=[]
    for k in O:
        i=Image.open(f'{d}/img/film/{o}/{k}.webp').convert('RGB');b=io.BytesIO();i.save(b,'WEBP',quality=62 if o=='p' else 66,method=4);B.append(b.getvalue())
    t=json.dumps([[k,len(b)] for k,b in zip(O,B)],separators=(',',':')).encode();open(f'{d}/img/film/{o}.bin','wb').write(struct.pack('<I',len(t))+t+b''.join(B));return d,o,len(I),sum(map(len,B))//1000
if __name__=='__main__':
    J=[]
    for d in('immobilier','sport','barber','fleuriste','bijoux','restaurant','montre','soin','clavier','boisson'):
        s=open(d+('/index.html' if d=='boisson' else '/film.js')).read();v=int((re.search(r'ouv:(\d+)',s) or [0,0])[1]);m=bool(re.search(r'mil:1',s));J+=[(d,o,v,m) for o in 'pl']
    with ProcessPoolExecutor(4) as e:
        for r in e.map(un,J):print(*r)
