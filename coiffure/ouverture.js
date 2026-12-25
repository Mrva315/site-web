// Quatre couleurs sur la même tête : la teinte descend des racines aux pointes
{let F=[],C=[],pe,cam,bt;const N=['Violet','Cuivre','Blond','Brun'],X=['#8f7fc0','#c4622d','#e6c077','#4a2c22'],T=[[.1,.3],[.38,.58],[.66,.86]],AR=[0,.34,.62,.94];
OUVRE({monte(A){const{E,I,st}=A,f=E('div','o-l');['#cfc4ea','#f6cfb2','#f3e2b6','#dcc6bd'].forEach(c=>{const e=E('i','te',f);e.style.background=c;F.push(e)});pe=E('div','pe',f);cam=E('div','pc',pe);
C=[0,1,2,3].map(i=>{if(!i){const g=I('img/e/teinte-0.webp',cam);g.fetchPriority='high';return{g}}const m=E('div','ms',cam),g=I(`img/e/teinte-${i}.webp`,m);return{m,g}});
bt=E('div','nu',null,N.map((n,i)=>`<button type="button" style="--c:${X[i]}"><i></i>${n}</button>`).join(''));[...bt.children].forEach((b,i)=>b.onclick=()=>A.va(AR[i]));st.prepend(f);st.append(bt)},
pose(A){const{f,W,H,PT,sm,mi,ln}=A,r=1100/1742,h=PT?Math.min(H*1.04,W*2/r):H*1.22,w=h*r;pe.style.cssText=`width:${w}px;height:${h}px;left:${PT?W*.55-w*.62:W-w+18}px;top:${PT?H*.2:H*.05}px`;
f(cam,p=>({transform:`translateY(${mi(PT?9:16,0,sm(p,0,.9)).toFixed(2)}%) scale(${mi(PT?1.3:1.38,1,sm(p,0,.95)).toFixed(4)})`}),30);
F.forEach((e,i)=>i&&f(e,p=>({opacity:sm(p,T[i-1][0]+.02,T[i-1][1]-.02)}),40));
C.forEach((c,i)=>{if(!i)return;const[a,b]=T[i-1],q=p=>1-ln(p,a,b);f(c.m,p=>({transform:`translateY(${(-100*q(p)).toFixed(3)}%)`}),1,a,b);f(c.g,p=>({transform:`translateY(${(116*q(p)).toFixed(3)}%)`}),1,a,b)})},
bouge(x,y,A){pe.style.transform=`translate(${(x*14).toFixed(1)}px,${(y*6).toFixed(1)}px) rotate(${(x*1.1).toFixed(2)}deg)`;const p=A.p(),k=p<.2?0:p<.48?1:p<.76?2:3;[...bt.children].forEach((b,i)=>b.setAttribute('aria-pressed',i==k))}})}
