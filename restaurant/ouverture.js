// La carte du restaurant, qu'on feuillette en défilant
{let ta,li,F=[],fi,in_;OUVRE({monte(A){const{E,I,st}=A,f=E('div','o-l');const t=E('div','o-b',f);ta=I(A.photo('table'),t,'o-p');ta.fetchPriority='high';E('i','os',f);in_=E('div','sc',f);li=E('div','lv',in_);
const pg=(k,h)=>`<div class="fo ${k}">${h}<i></i></div>`,im=s=>`<img src="img/${s}.webp" alt="" decoding="async">`;
li.innerHTML=pg('fd','<h2>Pour finir</h2>'+im('gateau')+'<p>Le gâteau du jour.<br>Souvent framboise, on ne va pas se mentir.</p>')+[
[pg('cv','<b>La Table<br>de Marceau</b><small>Bordeaux</small>'),pg('ve gd','<p>Pensez à reposer la carte,<br>on n\'en a que douze.</p>')],
[pg('dr','<h2>Bonsoir</h2>'+im('chef')+'<p>En cuisine, c\'est Marceau.<br>Il est là tous les soirs, sauf le lundi.</p>'),pg('ve ple',im('mains'))],
[pg('dr','<h2>Ce soir</h2>'+im('saumon')+'<p>Saumon croustillant, petits légumes,<br>jus au vinaigre.</p>'),pg('ve ple',im('table'))]].map(([a,b])=>`<div class="fe">${a}${b}</div>`).join('');F=[...li.querySelectorAll('.fe')];st.prepend(f)},
pose(A){const{f,W,H,PT,io,sm,mi,ln}=A,h=PT?Math.min(H*.72,W*.82*1.42):H*.76,w=h/1.42;li.style.cssText=`width:${w}px;height:${h}px;left:${W/2-w/2}px;top:${(H-h)/2+(PT?H*.01:H*.035)}px`;
const T=[[.08,.28],[.36,.54],[.62,.8]];F.forEach((e,i)=>f(e,p=>({transform:`rotateY(${(-179.5*io(p,...T[i])).toFixed(2)}deg) translateZ(${((3-i)*2.4).toFixed(1)}px)`}),60));
// Chaque face se montre ou se cache au milieu du mouvement, et la pile se réordonne : juste sur tous les navigateurs
F.forEach((e,i)=>{const m=(T[i][0]+T[i][1])/2,q=p=>ln(p,m-.002,m+.002);f(e,p=>({zIndex:Math.round(mi(10-i,10+i,q(p)))}),1,m-.002,m+.002);f(e.children[0],p=>({opacity:1-q(p)}),1,m-.002,m+.002);f(e.children[1],p=>({opacity:q(p)}),1,m-.002,m+.002)});
f(li,p=>{const o=PT?0:io(p,.08,.28)*w*.5,z=mi(1,PT?1.06:1.08,sm(p,.1,.9));return{transform:`translateX(${o.toFixed(1)}px) rotateX(${mi(PT?14:22,4,sm(p,0,.3)).toFixed(2)}deg) rotateZ(${mi(-4,0,sm(p,0,.26)).toFixed(2)}deg) scale(${z.toFixed(4)})`}},50);
f(ta,p=>({transform:`scale(${mi(1.12,1.02,p)})`}),1)},
bouge(x,y){in_.style.transform=`rotateY(${(x*5).toFixed(2)}deg) rotateX(${(-y*3).toFixed(2)}deg)`}})}
