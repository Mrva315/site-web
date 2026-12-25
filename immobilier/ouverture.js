// Les volets : le gauche, puis le droit, et on passe par la fenêtre
{let j,n,ph,mur,vg,vd;OUVRE({monte(A){const{E,I,st}=A,f=E('div','o-l');ph=E('div','o-b',f);j=I('img/e/patio-l.webp',ph,'o-p');n=I('img/e/patio-soir.webp',ph,'o-p');j.fetchPriority='high';E('div','o-o',f);
mur=E('div','mur',f,'<i class="m1"></i><i class="m2"></i><i class="m3"></i><i class="m4"></i><i class="li"></i><i class="ap"></i><div class="vl g"><u></u><s></s></div><div class="vl d"><u></u><s></s></div>');[vg,vd]=mur.querySelectorAll('.vl');st.prepend(f)},
pose(A){const{f,W,H,PT,sm,io,mi}=A,w=PT?W*.66:Math.min(W*.4,H*.86),h=PT?H*.54:H*.7,x=(W-w)/2,y=PT?H*.1:H*.09,cx=W/2,cy=y+h/2;for(const[k,v]of Object.entries({w,h,x,y}))mur.style.setProperty('--'+k,v+'px');mur.style.transformOrigin=`${cx}px ${cy}px`;const Z=Math.max(W/w*1.12,Math.max(cy,H-cy)*2/h*1.12);
f(vg,p=>({transform:`rotateY(${(-4-158*io(p,.03,.24)).toFixed(2)}deg)`}),40,0,.26);f(vd,p=>({transform:`rotateY(${(4+158*io(p,.1,.32)).toFixed(2)}deg)`}),40,.08,.34);
f(mur,p=>({transform:`scale(${Math.pow(Z,io(p,.36,.58)).toFixed(4)})`,opacity:p>.6?0:1}),110);
f(ph,p=>({transform:`scale(${mi(1,1.12,sm(p,.3,1)).toFixed(4)})`}),20);f(n,p=>({opacity:sm(p,.64,.82)}),24,.62,.84)},
bouge(x,y,A){j.style.translate=n.style.translate=`${(-x*14).toFixed(1)}px ${(-y*8).toFixed(1)}px`;vg.style.rotate=`y ${(x*3).toFixed(2)}deg`;vd.style.rotate=`y ${(x*3).toFixed(2)}deg`}})}
