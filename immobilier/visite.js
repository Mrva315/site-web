// Visite pièce par pièce : on regarde autour, on s'approche d'un détail, on passe une porte, on fait tomber le soir
{
const $=s=>document.querySelector(s),S=$('#visite'),V=$('#vz'),calm=G.calm,cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const PI=[
{n:'Salon',i:'salon',d:.42,p:[[.17,.4,'La baie vitrée','Elle s\'efface entièrement : le salon continue dehors.'],[.645,.52,'La cheminée','Encastrée dans la pierre, face au canapé.'],[.84,.68,'La banquette','Du bois massif, et des rangements sur toute la longueur.']],v:[.515,.56,1,'Aller à la cuisine']},
{n:'Cuisine',i:'cuisine',d:.45,p:[[.5,.56,'L\'îlot','Un seul bloc clair, quatre places, et tout le monde reste ensemble.'],[.175,.42,'Le four','À hauteur des yeux, dans une colonne en chêne.'],[.86,.46,'Le coin évier','Sous la lumière, avec le plan de travail tout autour.']],v:[.06,.6,2,'Monter à la chambre']},
{n:'Chambre',i:'chambre',d:.4,p:[[.12,.55,'La tête de lit','Capitonnée, assez haute pour lire bien installé.'],[.92,.78,'Le fauteuil','Le coin lecture, dans la lumière du matin.']],v:[.47,.55,3,'Sortir dans le jardin']},
{n:'Jardin',i:'patio',d:.45,p:[[...(innerWidth<861?[.66,.94]:[.65,.76]),'La piscine','Au pied du salon, à deux pas des baies.'],[.6,.3,'L\'avancée du toit','De l\'ombre à midi, de la lumière le soir.'],[.19,.33,'Le palmier','Le jardin est planté, il n\'y a plus qu\'à arroser.']],v:[.475,.56,0,'Rentrer au salon']}];
const F=t=>`img/e/${t}`,fl='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
V.innerHTML=PI.map((r,k)=>`<div class="pi" data-k="${k}"><div class="ca"><img data-src="${F(r.i+'-l.webp')}" alt="${r.n} de la villa" draggable="false"><img class="so" data-src="${F(r.i+'-soir.webp')}" alt="" draggable="false">${r.p.map((q,j)=>`<button type="button" class="pt" data-j="${j}" style="left:${q[0]*100}%;top:${q[1]*100}%" aria-label="${q[2]}"><i></i></button>`).join('')}<button type="button" class="pr" style="left:${r.v[0]*100}%;top:${r.v[1]*100}%"><span>${r.v[3]}</span>${fl}</button></div></div>`).join('');
// Sur téléphone, on arrive face à la porte
const dep=i=>innerWidth<861&&PI[i].v[0]>.2?PI[i].v[0]:PI[i].d;
const E=[...V.children],ca=E.map(e=>e.firstChild),fi=$('#vfi');let k=0,W=0,H=0,w=0,h=0,tx=0,ty=0,x=0,y=0,z=1,tz=1,det=-1,vu=false,run=false,tire=null,anim=false,bouge=false;
const charge=i=>E[i].querySelectorAll('img[data-src]').forEach(m=>{m.src=m.dataset.src;m.removeAttribute('data-src');m.decode?.().catch(()=>{})});
const taille=()=>{W=V.clientWidth;H=V.clientHeight;const s=Math.max(W*1.14/1920,H*1.1/1200);w=1920*s;h=1200*s;for(const c of ca){c.style.width=w+'px';c.style.height=h+'px'}
// Aucun point sous les onglets et le curseur (sauf ceux placés plus bas qu'eux)
const m=.5+(S.querySelector('.vb').offsetTop-26-H/2)/h;E.forEach((e,i)=>e.querySelectorAll('.pt').forEach((b,j)=>{const v=PI[i].p[j][1];b.style.top=(v>.9?v:Math.min(v,m))*100+'%'}))};
// Position : un point de la photo (0 à 1) amené au centre de l'écran, sans jamais montrer le bord
const borne=()=>{const mx=Math.max(0,(w*tz-W)/2),my=Math.max(0,(h*tz-H)/2);tx=cl(tx,-mx,mx);ty=cl(ty,-my,my)};
const vise=(a,b,Z)=>{tz=Z;tx=(.5-a)*w*Z;ty=(.5-b)*h*Z;borne()};
const pose=()=>{ca[k].style.transform=`translate(-50%,-50%) translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0) scale(${z.toFixed(4)})`;ca[k].style.setProperty('--iz',(1/z).toFixed(3))};
let av=0;const tic=n=>{if(!vu){run=false;return}const dt=Math.min(.05,(n-av)/1000||.016);av=n;const f=calm?1:1-Math.exp(-dt*(tire?16:4.6));x+=(tx-x)*f;y+=(ty-y)*f;z+=(tz-z)*f;pose();if(Math.abs(tx-x)+Math.abs(ty-y)+Math.abs(tz-z)*400<.2&&!tire){run=false;return}requestAnimationFrame(tic)},va=()=>{if(!run&&vu){run=true;av=performance.now();requestAnimationFrame(tic)}};
const ferme=()=>{if(det<0)return;det=-1;S.classList.remove('de');E[k].querySelectorAll('.pt').forEach(b=>b.classList.remove('on'));vise(dep(k),.5,1);va()};
const detail=j=>{if(det==j)return ferme();det=j;const q=PI[k].p[j];E[k].querySelectorAll('.pt').forEach((b,i)=>b.classList.toggle('on',i==j));fi.innerHTML=`<b>${q[2]}</b><span>${q[3]}</span>`;S.classList.add('de');vise(q[0],q[1]+(W<861?.07/1.7:0),W<861?1.6:1.75);va();if(!calm)fi.animate([{transform:'translateY(24px)',opacity:0},{transform:'none',opacity:1}],{duration:450,easing:'cubic-bezier(.2,.8,.2,1)'})};
// Passer une porte : on avance dans la photo jusqu'à la pièce suivante
let suite=-1;// un onglet choisi pendant le passage est ouvert juste après
const aller=(n,porte)=>{if(anim){if(!porte)suite=n;return}if(n==k)return;S.classList.add('en');det=-1;S.classList.remove('de');const a=E[k],b=E[n],q=porte||[.5,.5];charge(n);charge((n+1)%4);E.forEach(e=>e.classList.toggle('ic',e==a||e==b));b.style.zIndex=2;a.style.zIndex=1;E[k].querySelectorAll('.pt').forEach(c=>c.classList.remove('on'));
const ox=W/2+x+(q[0]-.5)*w*z,oy=H/2+y+(q[1]-.5)*h*z;k=n;vise(dep(n),.5,1);x=tx;y=ty;z=1;pose();ong.va(n,0);maj();
if(calm){a.classList.remove('ic');return}anim=true;a.style.transformOrigin=`${ox}px ${oy}px`;a.animate([{transform:'none'},{transform:'scale(3.1)'}],{duration:1150,easing:'cubic-bezier(.6,0,.35,1)'});b.animate([{opacity:0,transform:'scale(.84)'},{opacity:0,transform:'scale(.86)',offset:.38},{opacity:1,offset:.78},{opacity:1,transform:'none'}],{duration:1250,easing:'cubic-bezier(.3,0,.2,1)'}).onfinish=()=>{a.classList.remove('ic');anim=false;const s=suite;suite=-1;if(s>=0)aller(s)}};
const maj=()=>{E.forEach((e,i)=>{e.inert=i!=k})};
const ong=G.onglets({cible:'#vpi',nom:'Choisir une pièce',liste:PI.map(p=>({t:p.n})),change:i=>aller(i)});
V.addEventListener('click',e=>{if(bouge)return;const b=e.target.closest('button');if(!b)return ferme();if(b.classList.contains('pr')){const q=PI[k].v;aller(q[2],q)}else detail(+b.dataset.j)});
V.addEventListener('pointerdown',e=>{bouge=false;if(e.pointerType=='mouse'&&det<0&&Math.abs(tz-z)<.02){tx=x;ty=y}/* la photo s'arrête : le point reste sous la souris */tire={x:e.clientX,y:e.clientY,tx,ty,id:e.pointerId,s:e.pointerType!='mouse'}});
addEventListener('pointermove',e=>{if(!tire||e.pointerId!=tire.id)return;const dx=e.clientX-tire.x,dy=e.clientY-tire.y;if(!bouge&&Math.abs(dx)<7)return;if(!bouge){bouge=true;V.setPointerCapture?.(e.pointerId);V.classList.add('ti')}tx=tire.tx+dx*1.25;ty=tire.ty+(tire.s?0:dy*1.1);borne();va()});
for(const n of['pointerup','pointercancel'])addEventListener(n,()=>{if(!tire)return;tire=null;V.classList.remove('ti');setTimeout(()=>bouge=false,0)});
if(matchMedia('(pointer:fine)').matches&&!calm)V.addEventListener('pointermove',e=>{if(tire||det>=0||anim)return;const r=V.getBoundingClientRect();tx=-((e.clientX-r.left)/W-.5)*(w-W)*.96;ty=-((e.clientY-r.top)/H-.5)*(h-H)*.96;va()});
S.addEventListener('keydown',e=>{if(e.key=='Escape')ferme()});
E.forEach((e,i)=>e.addEventListener('focusin',a=>{if(a.target.matches('.pt,.pr:focus-visible')&&a.target.matches(':focus-visible')&&det<0){const q=a.target.classList.contains('pr')?PI[i].v:PI[i].p[+a.target.dataset.j];vise(q[0],q[1],1);va()}}));
// La lumière du matin au soir
const cu=$('#vlu'),HE=v=>{const m=Math.round((8+v*13.5)*2)/2;return`${m|0} h${m%1?' 30':''}`},lum=()=>{const v=cu.value/100,s=cl((v-.35)/.65);S.style.setProperty('--so',(s*s*(3-2*s)).toFixed(3));S.style.setProperty('--or',(Math.exp(-Math.pow((v-.5)/.2,2))*.55).toFixed(3));$('#vhe').textContent=HE(v);cu.setAttribute('aria-valuetext',HE(v))};let main=false;cu.addEventListener('input',()=>{main=true;lum()});cu.addEventListener('pointerdown',()=>main=true);lum();
taille();vise(dep(0),.5,1);x=tx;y=ty;E[0].classList.add('ic');maj();pose();
new ResizeObserver(()=>{taille();det=-1;S.classList.remove('de');vise(dep(k),.5,1);x=tx;y=ty;z=1;pose()}).observe(V);
new IntersectionObserver(l=>{const o=l.at(-1).isIntersecting;if(o){charge(0);charge(1)}},{rootMargin:'120% 0px'}).observe(V);
let joue=false;new IntersectionObserver(l=>{vu=l.at(-1).isIntersecting;if(vu)va();if(l.at(-1).intersectionRatio>.6&&!joue&&!calm){joue=true;// à l'arrivée, le regard balaie la pièce et le jour baisse un instant
x=(w-W)/2;z=1.12;va();const t0=performance.now(),b=n=>{if(tire||main||document.activeElement==cu)return;const q=cl((n-t0-500)/2600);cu.value=100*Math.sin(q*Math.PI)*.95;lum();if(q<1)requestAnimationFrame(b);else{cu.value=0;lum()}};requestAnimationFrame(b)}},{threshold:[0,.61]}).observe(V);
}
