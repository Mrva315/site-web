// Ouverture au défilement : le visiteur fait avancer la scène avec la page, dans les deux sens.
// Les mouvements sont accrochés au défilement par le navigateur (ViewTimeline) ; à défaut, on règle les mêmes animations à la main.
window.OUVRE=o=>{
const S=document.getElementById('ouv');if(!S)return;if(location.hash=='#v'){S.remove();return}
const st=S.firstElementChild,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,tel=matchMedia('(pointer:coarse)').matches;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ln=(p,a,b)=>cl((p-a)/(b-a)),sm=(p,a,b)=>{const t=ln(p,a,b);return t*t*(3-2*t)},io=(p,a,b)=>{const t=ln(p,a,b);return t<.5?4*t**3:1-(-2*t+2)**3/2},mi=(a,b,t)=>a+(b-a)*t;
const E=(t,c,p,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;p?.append(e);return e},I=(src,p,c='')=>{const g=E('img',c,p);g.alt='';g.draggable=false;g.decoding='async';g.src=src;g.decode?.().catch(()=>{});return g};
let L=[],tl=null;const ot=()=>parseFloat(getComputedStyle(st).top)||0;
const A={S,st,calm,tel,cl,ln,sm,io,mi,E,I,W:0,H:0,PT:innerWidth<innerHeight,
// f : l'état d'un élément selon l'avancée (0 à 1), relevé en n points entre a et b
f(el,fn,n=1,a=0,b=1){const K=[],k=(p,q)=>K.push({...fn(q),offset:p});if(a>0)k(0,a);for(let i=0;i<=n;i++){const q=a+(b-a)*i/n;k(q,q)}if(b<1)k(1,b);
let x=null;if(tl)try{x=el.animate(K,{timeline:tl,rangeStart:'contain 0%',rangeEnd:'contain 100%',fill:'both',easing:'linear'})}catch{tl=null}
if(!x){x=el.animate(K,{duration:1000,fill:'both',easing:'linear'});x.pause();x.main=1}L.push(x);return x},
photo:n=>`img/e/${n}-${A.PT?'p':'l'}.webp`,
// Un panneau en biais qui découvre une photo sans la déplacer
volet(p,a,c=''){const v=E('div','o-v '+c,p),w=E('div','o-vw',v);return{v,w,joue(q,n,s,e){const D=Math.hypot(A.W,A.H)*1.12;v.style.cssText=`width:${D}px;height:${D}px;margin:${-D/2}px`;w.style.cssText=`width:${A.W}px;height:${A.H}px;margin:${-A.H/2}px ${-A.W/2}px`;A.f(v,t=>({transform:`rotate(${a}deg) translateX(${q(t)*D}px)`}),n,s,e);A.f(w,t=>({transform:`translateX(${-q(t)*D}px) rotate(${-a}deg)`}),n,s,e)}}},
va(p){const r=S.getBoundingClientRect();scrollTo({top:scrollY+r.top-ot()+p*(S.offsetHeight-st.offsetHeight),behavior:calm?'auto':'smooth'})},
p(){const r=S.getBoundingClientRect();return cl((ot()-r.top)/Math.max(1,S.offsetHeight-st.offsetHeight))}};
if(calm)S.classList.add('calme');
o.monte(A);
const T=[...st.querySelectorAll('.o-t')],h=st.querySelector('.o-h');
const pose=()=>{const w=st.clientWidth,k=st.clientHeight;if(!w||w==A.W&&k==A.H)return;A.W=w;A.H=k;L.forEach(x=>x.cancel());L=[];
tl=null;if(!calm&&window.ViewTimeline&&window.CSS?.px)try{tl=new ViewTimeline({subject:S,axis:'block',inset:[CSS.px(ot()),CSS.px(0)]})}catch{}
o.pose(A);for(const t of T){const a=+t.dataset.a,b=+t.dataset.b;A.f(t,p=>{const e=a<=0?1:sm(p,a,a+.045),s=b>=1?0:sm(p,b-.04,b);return{opacity:e*(1-s),transform:`translateY(${((1-e)*46-s*38).toFixed(1)}px)`}},60)}
if(h)A.f(h,p=>({opacity:1-ln(p,.012,.045)}),40);regle(1)};
let der=-1;const regle=force=>{const x=L.filter(x=>x.main);if(!x.length)return;const p=calm?o.fixe||0:A.p();if(!force&&Math.abs(p-der)<.00005)return;der=force||der<0?p:der+(p-der)*.22;for(const y of x)y.currentTime=Math.min(999.9,der*1000)};
pose();new ResizeObserver(pose).observe(st);
// La souris, ou le doigt posé sur l'image, regarde autour
let mx=0,my=0,X=0,Y=0,vu=true,run=false,bas=null;const pas=()=>{if(!vu){run=false;return}mx+=(X-mx)*.09;my+=(Y-my)*.09;if(o.bouge)o.bouge(mx,my,A);regle();requestAnimationFrame(pas)};
const va=()=>{if(vu&&!run&&!calm){run=true;requestAnimationFrame(pas)}};new IntersectionObserver(l=>{vu=l.at(-1).isIntersecting;va()}).observe(S);va();
st.addEventListener('pointermove',e=>{if(e.pointerType!='mouse'&&!bas)return;const r=st.getBoundingClientRect();X=cl((e.clientX-r.left)/r.width*2-1,-1,1);Y=cl((e.clientY-r.top)/r.height*2-1,-1,1);if(bas&&o.glisse){const d=e.clientX-bas.x;if(Math.abs(d)>3){scrollBy({top:-d*o.glisse,behavior:'instant'});bas.x=e.clientX}}},{passive:true});
st.addEventListener('pointerdown',e=>{if(e.target.closest('button,a'))return;bas={x:e.clientX};if(e.pointerType=='mouse'&&o.glisse)st.setPointerCapture(e.pointerId)});const fin=()=>{bas=null};for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{fin();if(e.pointerType!='mouse')X=Y=0});
document.documentElement.addEventListener('pointerleave',()=>{X=Y=0});window.OUV=A};
