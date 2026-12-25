// Des bandes qui se chargent d'un côté puis de l'autre, comme des disques sur une barre
{let b,G=[];OUVRE({monte(A){const{E,I,st}=A,f=E('div','o-l'),c=E('div','o-b',f);b=I(A.photo('barre'),c,'o-p');b.fetchPriority='high';G=['haltere','groupe'].map((n,k)=>Array.from({length:4},()=>{const v=E('div','bd',c),w=E('div','bw',v),i=I(A.photo(n),w,'o-p');return{v,w,i}}));st.prepend(f)},
pose(A){const{f,W:w0,H:h0,PT,io,sm,mi,ln}=A,W=w0*1.06,H=h0*1.06,an=[-14,76],T=[[.16,.42],[.54,.82]];
G.forEach((l,k)=>{const a=an[k]*Math.PI/180,DW=Math.abs(W*Math.cos(a))+Math.abs(H*Math.sin(a)),DH=Math.abs(W*Math.sin(a))+Math.abs(H*Math.cos(a)),n=l.length,h=DH/n;
l.forEach((o,j)=>{const y=(j+.5)*h-DH/2,s=j%2?1:-1,[t0,t1]=T[k],a0=t0+j*.045,b0=t1-(n-1-j)*.045,q=p=>1-io(p,a0,b0);o.v.style.cssText=`width:${DW}px;height:${h+1.5}px;margin:${-h/2}px ${-DW/2}px`;o.w.style.cssText=`width:${W}px;height:${H}px;margin:${-H/2}px ${-W/2}px`;
f(o.v,p=>({transform:`rotate(${an[k]}deg) translate(${(s*DW*1.02*q(p)).toFixed(1)}px,${y.toFixed(1)}px)`}),40,a0,b0);f(o.w,p=>({transform:`translate(${(-s*DW*1.02*q(p)).toFixed(1)}px,${(-y).toFixed(1)}px) rotate(${-an[k]}deg)`}),40,a0,b0);f(o.i,p=>({transform:`scale(${mi(1.16,1.02,sm(p,t0,t1+.12)).toFixed(4)})`}),20)})});
f(b,p=>({transform:`scale(${mi(1.02,1.2,sm(p,0,.45)).toFixed(4)})`}),12)},
bouge(x,y){G.flat().forEach((o,j)=>o.i.style.translate=`${((j%2?1:-1)*x*9).toFixed(1)}px 0`);b.style.translate=`${(-x*9).toFixed(1)}px ${(-y*6).toFixed(1)}px`}})}
