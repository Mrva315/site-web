# Image intermédiaire entre deux images calculées (mouvement suivi point par point, dans les deux sens)
import cv2,numpy as np
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def milieu(a,b):
    ga,gb=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,b)];f=D.calc(ga,gb,None);r=D.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    A=cv2.remap(a,X-f[...,0]*.5,Y-f[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);B=cv2.remap(b,X-r[...,0]*.5,Y-r[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    c=lambda p,q:np.linalg.norm(p+cv2.remap(q,X+p[...,0],Y+p[...,1],1),axis=2);wa,wb=np.exp(-c(f,r)/3),np.exp(-c(r,f)/3);wa=cv2.GaussianBlur(wa,(0,0),3)+1e-3;wb=cv2.GaussianBlur(wb,(0,0),3)+1e-3;err=float(np.abs(A-B).mean())
    return ((A*wa[...,None]+B*wb[...,None])/(wa+wb)[...,None]).clip(0,255).astype(np.uint8),err
if __name__=='__main__':
    T=[('sport',10),('sport',30),('barber',5),('fleuriste',14),('soin',9),('restaurant',12),('clavier',12),('boisson',14),('montre',15),('bijoux',12),('boisson',50),('immo',20)];o=np.zeros((4*270,3*480,3),np.uint8)
    for k,(s,i) in enumerate(T):
        d='r/immo-l' if s=='immo' else f'rl/{s}-l';m,e=milieu(*[cv2.imread(f'{d}/{j:03d}.png')[...,:3] for j in(i,i+1)]);print(s,i,round(e,1));o[k//3*270:k//3*270+270,k%3*480:k%3*480+480]=cv2.resize(m,(480,270),interpolation=cv2.INTER_AREA)
    cv2.imwrite('r/t/a.png',o)
