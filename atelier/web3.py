# PNG calculés -> WebP du site, au fur et à mesure
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np,os,glob,json
from concurrent.futures import ProcessPoolExecutor
W='/home/user/site-web/'
def net(i,c=1.05,s=1.07):return ImageEnhance.Color(ImageEnhance.Contrast(i).enhance(c)).enhance(s).filter(ImageFilter.UnsharpMask(1.0,55,2))
def sv(a):
    f,o,q=a;os.makedirs(os.path.dirname(o),exist_ok=True)
    try:i=Image.open(f);i.load()
    except Exception:return
    net(i.convert('RGB')).save(o,quality=q,method=5)
J=[]
for d in('sport','barber','fleuriste','bijoux','soin','restaurant','montre','clavier','boisson'):
    for O in 'pl':
        n=72 if d=='boisson' else 50
        for f in glob.glob(f'rl/{d}-{O}/*.png'):J.append((f,f'{W}{d}/img/film/{O}/{os.path.basename(f)[:-4]}.webp',76))
        for f in glob.glob(f'rl/{d}-{O}-o/*.png'):J.append((f,f'{W}{d}/img/film/{O}/a{os.path.basename(f)[1:-4]}.webp',74))
        for f in glob.glob(f'rl/{d}-{O}-m/*.png'):J.append((f,f'{W}{d}/img/film/{O}/m{os.path.basename(f)[:-4]}.webp',72))
        for f in glob.glob(f'rl/{d}-{O}-v/*.png'):
            k=os.path.basename(f)[:-4]
            if d=='restaurant' or d=='sport' and k!='vide':continue
            J.append((f,f'{W}{d}/img/film/{O}/{"b" if d=="bijoux" else ""}{k}.webp',80))
J=[j for j in J if not os.path.exists(j[1]) or os.path.getmtime(j[1])<os.path.getmtime(j[0])]
if __name__=='__main__':
    print(len(J))
    with ProcessPoolExecutor(2) as e:list(e.map(sv,J))
    A={}
    for O in 'pl':
        g=f'rl/sport-{O}-v/'
        if os.path.exists(g+'axe.json'):
            A[O]={'axe':json.load(open(g+'axe.json')),'coupe':{}}
            for f in glob.glob(g+'*.png'):
                k=os.path.basename(f)[:-4]
                if k=='vide':continue
                i=Image.open(f).convert('RGBA');b=i.getchannel('A').point(lambda x:255 if x>3 else 0).getbbox();b=(max(0,b[0]-2),max(0,b[1]-2),min(i.width,b[2]+2),min(i.height,b[3]+2));r=i.crop(b);c=net(r.convert('RGB'));c.putalpha(r.getchannel('A'));c.save(f'{W}sport/img/film/{O}/{k}.webp',quality=84,alpha_quality=95,method=5);A[O]['coupe'][k]=[round(b[0]/i.width,5),round(b[1]/i.height,5),round((b[2]-b[0])/i.width,5),round((b[3]-b[1])/i.height,5)]
    if A:json.dump(A,open(W+'sport/img/film/axe.json','w'),separators=(',',':'))
    for O in 'pl':
        g=f'rl/restaurant-{O}-v/'
        if not os.path.exists(g+'g_jambon.png'):continue
        n=net(Image.open(g+'nu.png').convert('RGB'));o=f'{W}restaurant/img/film/{O}/';n.save(o+'nu.webp',quality=82,method=5);P=np.asarray(n).astype(float)
        for t in('mozza','tomate','basilic','olive','champignon','jambon'):
            i=net(Image.open(f'{g}g_{t}.png').convert('RGB'));Q=np.asarray(i).astype(float);k=(P*Q).sum(2)/np.maximum(1,(P*P).sum(2));res=np.abs(Q-k[...,None]*P).max(2);ob=((res>16)|(k<.33)|(k>1.15))&(np.abs(Q-P).max(2)>16)
            m=Image.fromarray((ob*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MedianFilter(5));zone=np.asarray(m.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(5))).astype(float)/255;mo=np.asarray(m.filter(ImageFilter.GaussianBlur(.8))).astype(float)/255
            om=np.asarray(Image.fromarray((np.clip(1-k,0,.75)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))).astype(float)/255*zone;om[om<.03]=0;al=mo+(1-mo)*om;x=np.zeros((*al.shape,4),'uint8');x[...,:3]=np.where(al[...,None]>0,Q*(mo/np.maximum(al,1e-4))[...,None],0).astype('uint8');x[...,3]=(al*255).astype('uint8');Image.fromarray(x).save(o+t+'.webp',quality=82,method=5)
