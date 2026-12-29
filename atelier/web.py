from PIL import Image,ImageFilter,ImageEnhance
import numpy as np,os,glob
from concurrent.futures import ProcessPoolExecutor
W='/home/user/site-web/'
D={'immo':'immobilier','montre':'montre','soin':'soin','restaurant':'restaurant','clavier':'clavier'}
def sv(a):
    f,o,q=a;os.makedirs(os.path.dirname(o),exist_ok=True);i=Image.open(f);i=i.convert('RGB') if 'immo' in f else i.convert('RGBA')
    if i.mode=='RGBA':
        r,g,b,al=i.split();c=Image.merge('RGB',(r,g,b)).filter(ImageFilter.UnsharpMask(1.0,60,2));i=Image.merge('RGBA',(*c.split(),al))
    else:i=ImageEnhance.Color(ImageEnhance.Contrast(i).enhance(1.13)).enhance(1.16).filter(ImageFilter.UnsharpMask(1.0,55,2))
    i.save(o,quality=q,alpha_quality=85,method=5)
J=[]
for k,d in D.items():
    for O in 'pl':
        for f in glob.glob(f'r/{k}-{O}/*.png'):J.append((f,f'{W}{d}/img/film/{O}/{os.path.basename(f)[:-4]}.webp',74 if k=='immo' else 80))
        if k=='montre':J+=[(f'r/montrec{n}-{O}/000.png',f'{W}{d}/img/film/{O}/c{n}.webp',82) for n in(0,1)]
        if k=='clavier':J+=[(f'r/clavier{c}-{O}/000.png',f'{W}{d}/img/film/{O}/{c}.webp',82) for c in('bleu','vert','jaune')]
    for f in glob.glob(f'r/{k}cartes-l/*.png'):J.append((f,f'{W}{d}/img/carte-{int(os.path.basename(f)[:-4])}.webp',84))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:list(e.map(sv,J))
    for O in 'pl':  # pizza : chaque garniture sur son calque, avec son ombre
        n=Image.open(f'r/restaurantnu-{O}/000.png').convert('RGBA');o=f'{W}restaurant/img/film/{O}/';n.save(o+'nu.webp',quality=82,method=5);A=np.asarray(n).astype(float)
        for g in('mozza','tomate','basilic','olive','champignon','jambon'):
            i=Image.open(f'r/restaurantg_{g}-{O}/000.png').convert('RGBA');B=np.asarray(i).astype(float);P=A[...,:3];Q=B[...,:3];k=(P*Q).sum(2)/np.maximum(1,(P*P).sum(2));res=np.abs(Q-k[...,None]*P).max(2);obj_=(((res>15)|(k<.33)|(k>1.12))&(np.abs(Q-P).max(2)>14)&(B[...,3]>200))
            m=Image.fromarray((obj_*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MedianFilter(5));zone=np.asarray(m.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(5))).astype(float)/255;mo=np.asarray(m.filter(ImageFilter.GaussianBlur(.8))).astype(float)/255
            om=np.asarray(Image.fromarray((np.clip(1-k,0,.75)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))).astype(float)/255*zone;om[om<.03]=0;al=mo+(1-mo)*om;x=np.asarray(i).copy();x[...,:3]=np.where(al[...,None]>0,Q*(mo/np.maximum(al,1e-4))[...,None],0).astype('uint8');x[...,3]=(al*255).astype('uint8');Image.fromarray(x).save(o+g+'.webp',quality=82,method=5)
