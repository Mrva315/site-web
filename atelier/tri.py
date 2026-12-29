# Quelles images intermédiaires peuvent être déduites, lesquelles doivent être calculées
import cv2,glob,json,sys
from entre import milieu
from concurrent.futures import ProcessPoolExecutor
def un(a):
    s,o=a;d=f'r/immo-{o}' if s=='immo' else f'rl/{s}-{o}';F=sorted(glob.glob(d+'/*.png'));r=[];p=None
    for f in F:
        i=cv2.resize(cv2.imread(f),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
        if p is not None:r.append(round(milieu(p,i)[1],2))
        p=i
    return s+'-'+o,r
if __name__=='__main__':
    S=[(s,o) for s in('sport','barber','fleuriste','bijoux','soin','restaurant','montre','clavier','boisson','immo') for o in 'pl']
    with ProcessPoolExecutor(4) as e:R=dict(e.map(un,S))
    json.dump(R,open('tri.json','w'));t=0
    for k,r in R.items():n=sum(x>1.6 for x in r);t+=n;print(k,n,len(r))
    print(t)
