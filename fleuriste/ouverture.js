// On avance dans les fleurs : une seule caméra, chaque tête est posée à sa vraie distance
{let ci,bo,mo,ca,FL=[];const al=(i,k)=>{const s=Math.sin(i*127.1+k*311.7)*43758.5453;return s-Math.floor(s)},Q=['dahlia','peche','rose2','tournesol','rose','gerbera'];
OUVRE({monte(A){const{E,I,st,PT}=A,f=E('div','o-l'),c=E('div','o-b',f);ci=I(A.photo('cosmos'),c,'o-p');ci.fetchPriority='high';bo=I(A.photo('boutique'),c,'o-p');const v=E('div','pr',f);ca=E('div','cam',v);mo=E('div','cam',ca);const N=PT?20:30;
for(let i=N-1;i>=0;i--){const g=I(`img/${Q[i%6]}-${PT?'e':'d'}.webp`,mo,'fl');FL.push({g,i,N})}st.prepend(f)},
pose(A){const{f,W,H,PT,sm,ln,mi}=A,PF=4700,av=p=>PF*Math.pow(ln(p,0,.86),1.12);
f(mo,p=>({transform:`translateZ(${av(p).toFixed(1)}px)`}),50);
for(const{g,i,N}of FL){const z=-60-PF*.92*(i/N),a=i*2.39996+al(i,1)*.5,r=.42+al(i,2)*.34,x=Math.cos(a)*r*W*(PT?1.05:.78),y=Math.sin(a)*r*H*(PT?.82:.95)-(i<5?H*.05:0),s=(PT?210:300)*(.75+al(i,3)*.6),t=al(i,4)*360;g.style.width=s*1.3+'px';g.style.transform=`translate3d(${x-s*.65}px,${y-s*.65}px,${z}px) scale(.77) rotate(${t}deg) rotateX(${(al(i,5)-.5)*50}deg) rotateY(${(al(i,6)-.5)*50}deg)`;
f(g,p=>{const d=z+av(p);return{opacity:ln(d,-3000,-2100)*(1-ln(d,420,720))}},80)}
f(ci,p=>({transform:`scale(${mi(1.02,1.35,p)})`}),1);f(bo,p=>({opacity:sm(p,.6,.76),transform:`scale(${mi(.9,1.04,sm(p,.58,1)).toFixed(4)})`}),40,.55,1)},
bouge(x,y){ca.style.transform=`rotateY(${(-x*5).toFixed(2)}deg) rotateX(${(y*4).toFixed(2)}deg)`}})}
