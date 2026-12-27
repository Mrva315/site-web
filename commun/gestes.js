// Les neuf gestes, communs à toutes les pages. Tout passe par l'objet G.
window.G=(()=>{
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,E=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e},Q=x=>typeof x=='string'?document.querySelector(x):x;
const an=(e,k,o)=>calm?null:e.animate(k,o),mou='cubic-bezier(.65,0,.35,1)',net=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/œ/g,'oe').toLowerCase();
const LOU='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>';
// Mémoire du navigateur, sans erreur si elle est bloquée
const garde=(k,d)=>{let v=d;try{v=JSON.parse(localStorage.getItem('msk-'+k))??d}catch{}return{get v(){return v},set v(x){v=x;try{localStorage.setItem('msk-'+k,JSON.stringify(x))}catch{}}}};
let nid=0;const id=e=>e.id||(e.id='g-'+ ++nid);

// 1. Interrupteur
const inter=({cible,texte,on=false,change})=>{const b=E('button','g-int',`<span><i></i></span><span>${texte}</span>`);b.type='button';b.setAttribute('role','switch');const p=b.querySelector('i');
const met=(v,jeu)=>{b.setAttribute('aria-checked',v);if(jeu)an(p,[{transform:`translateX(${v?0:26}px) scaleX(1.3)`,transformOrigin:v?'0 50%':'100% 50%'},{transform:`translateX(${v?26:0}px) scaleX(.86)`,transformOrigin:v?'100% 50%':'0 50%',offset:.68},{transform:`translateX(${v?26:0}px)`,transformOrigin:v?'100% 50%':'0 50%'}],{duration:470,easing:'cubic-bezier(.3,.6,.3,1)'})};
met(on);b.onclick=()=>{const v=b.getAttribute('aria-checked')!='true';met(v,1);change?.(v)};Q(cible)?.append(b);b.met=v=>met(v);return b};

// Passage d'une page à l'autre : si le navigateur l'annule, la page s'ouvre normalement
for(const n of['pageswap','pagereveal'])addEventListener(n,e=>{const v=e.viewTransition;if(v)for(const p of[v.ready,v.finished,v.updateCallbackDone])p?.catch(()=>{})});
// 2. Maintenir pour confirmer
// Le doigt qui se relève après l'appui long ne doit rien ouvrir dessous
const avale=()=>{const stop=e=>{e.preventDefault();e.stopImmediatePropagation()},fin=()=>setTimeout(()=>{removeEventListener('click',stop,true);removeEventListener('pointerup',fin,true);removeEventListener('pointercancel',fin,true)},60);addEventListener('click',stop,true);addEventListener('pointerup',fin,true);addEventListener('pointercancel',fin,true)};
const tenir=({cible,texte,fait})=>{const b=E('button','g-ten',`<i></i><span>${texte}</span>`);b.type='button';const f=b.querySelector('i'),s=b.querySelector('span');let a=null,fini=false,att=0,t0=0,type='';
const nom=t=>{clearTimeout(att);s.textContent=t;if(t!=texte)att=setTimeout(()=>s.textContent=texte,3500)};
const ok=()=>{fini=true;b.classList.remove('pl');a?.cancel();a=null;an(b,[{scale:1},{scale:1.04},{scale:1}],{duration:320});nom(texte);fait()};
const vide=()=>{if(!a)return;const p=a.effect.getComputedTiming().progress||0;a.onfinish=null;a.cancel();a=null;b.classList.remove('pl');if(p)f.animate([{transform:`scaleX(${p})`},{transform:'scaleX(0)'}],{duration:250,easing:'ease-out'})};
b.addEventListener('pointerdown',e=>{if(e.button||b.disabled)return;fini=false;t0=performance.now();type=e.pointerType;vide();a=f.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{duration:900,fill:'forwards'});a.onfinish=()=>{ok();fini=false;avale()};setTimeout(()=>a&&b.classList.add('pl'),430)});
for(const n of['pointerup','pointerleave','pointercancel'])b.addEventListener(n,vide);b.addEventListener('contextmenu',e=>e.preventDefault());
b.addEventListener('click',e=>{if(fini){fini=false;return}if(e.detail==0||type!='mouse'){if(s.textContent=='Confirmer ?')ok(),fini=false;else nom('Confirmer ?')}else nom('Gardez appuyé')});
s.setAttribute('aria-live','polite');Q(cible)?.append(b);return b};

// 3 et 9. Une seule boucle pour les boutons magnétiques et l'inclinaison
const M=new Map,I=new Map,SEL='.cta,.g-lou,.g-bme,.g-ret,[data-aimant]';let sx=-999,sy=-999,run=false,bouge=false,vit=0,ly=scrollY,lt=0;
const wake=()=>{if(!run&&!calm){run=true;requestAnimationFrame(boucle)}};
const boucle=()=>{if(document.hidden){run=false;return}let vif=false;
if(bouge){bouge=false;let m=null,dm=60;for(const b of document.querySelectorAll(SEL)){if(b.classList.contains('oc')||!b.offsetParent&&getComputedStyle(b).position!='fixed')continue;const r=b.getBoundingClientRect(),o=M.get(b);if(r.bottom<-60||r.top>innerHeight+60)continue;const ox=o?.x||0,oy=o?.y||0,d=Math.hypot(Math.max(r.left-ox-sx,0,sx-r.right+ox),Math.max(r.top-oy-sy,0,sy-r.bottom+oy));if(d<dm){dm=d;m=[b,r,ox,oy]}}
for(const o of M.values())o.tx=o.ty=0;if(m){const[b,r,ox,oy]=m;let o=M.get(b);if(!o&&getComputedStyle(b).translate=='none')M.set(b,o={x:0,y:0,vx:0,vy:0,s:tx(b)});if(o){const dx=sx-r.left-r.width/2+ox,dy=sy-r.top-r.height/2+oy,k=8/Math.max(8,Math.hypot(dx,dy))*Math.min(1,Math.hypot(dx,dy)/40);o.tx=dx*k;o.ty=dy*k}}}
for(const[b,o]of M){o.vx=(o.vx+(o.tx-o.x)*.16)*.74;o.vy=(o.vy+(o.ty-o.y)*.16)*.74;o.x+=o.vx;o.y+=o.vy;const z=!o.tx&&!o.ty&&Math.abs(o.x)+Math.abs(o.y)+Math.abs(o.vx)+Math.abs(o.vy)<.1;b.style.translate=z?'':`${o.x.toFixed(1)}px ${o.y.toFixed(1)}px`;if(o.s?.isConnected)o.s.style.translate=z?'':`${(o.x*.45).toFixed(1)}px ${(o.y*.45).toFixed(1)}px`;if(z)M.delete(b);else if(Math.abs(o.tx-o.x)+Math.abs(o.ty-o.y)+Math.abs(o.vx)+Math.abs(o.vy)>.05)vif=true}
if(I.size){for(const[g,o]of I){const y=o.rail?g.scrollLeft:scrollY,d=y-o.p;o.p=y;const c=Math.max(-6,Math.min(6,d*(o.rail?.16:.05)*o.f));o.a+=(c-o.a)*(Math.abs(c)>Math.abs(o.a)?.22:.17);if(Math.abs(o.a)<.03&&!d){if(o.on){o.on=false;o.v.forEach(e=>e.style.rotate='')}continue}vif=true;o.on=true;o.v.forEach((e,i)=>e.style.rotate=(o.a*(o.rail||i%2?1:-1)).toFixed(2)+'deg')}}
if(vif||bouge)requestAnimationFrame(boucle);else run=false};
const tx=b=>{const k=b.querySelector(':scope>span,:scope>svg');if(k)return k;if(b.children.length||!b.textContent.trim())return null;const s=E('span','g-tx');s.append(...b.childNodes);b.append(s);return s};
if(!calm){addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;sx=e.clientX;sy=e.clientY;bouge=true;wake()},{passive:true});document.documentElement.addEventListener('pointerleave',()=>{sx=sy=-999;bouge=true;wake()});
addEventListener('pointerdown',e=>{const b=e.target.closest?.('button,a,[role=tab]');if(b&&!b.matches('.g-ten,.g-int')&&b.offsetHeight<90&&b.offsetWidth<420&&!b.closest('.ring'))b.animate([{scale:1},{scale:.96,offset:.35},{scale:1}],{duration:260,easing:'ease-out'})},{passive:true})}
// 9. Inclinaison : liste d'éléments, et éventuellement le rail qui les fait glisser
const incline=(sel,{rail,force=1}={})=>{if(calm)return;const g=rail?Q(rail):document.documentElement,L=()=>[...document.querySelectorAll(sel)];if(!g)return;const o={rail:!!rail,p:rail?g.scrollLeft:scrollY,a:0,f:force,v:[]},io=new IntersectionObserver(l=>{for(const x of l){if(x.isIntersecting)o.v.includes(x.target)||o.v.push(x.target);else{o.v=o.v.filter(e=>e!=x.target);x.target.style.rotate=''}}});
const lire=()=>{io.disconnect();o.v=[];L().forEach(e=>{if(e.style.rotate||getComputedStyle(e).rotate=='none')io.observe(e)})};lire();const cle=rail?g:{};I.set(cle,o);(rail?g:window).addEventListener('scroll',wake,{passive:true});return lire};

// 4. Onglets
const onglets=({cible,liste,actif=0,nom,panneau,change})=>{const z=Q(cible),r=E('div','g-ong'),d=E('div');z.replaceChildren(r);r.append(d);r.setAttribute('role','tablist');r.setAttribute('aria-label',nom);z.removeAttribute('role');const pa=E('i');d.append(pa);pa.setAttribute('aria-hidden',true);d.setAttribute('role','presentation');const p=Q(panneau);let k=actif;
if(p){id(p);p.setAttribute('role','tabpanel');p.setAttribute('aria-label',nom)}
const B=liste.map((o,i)=>{const b=E('button','',o.t);b.type='button';b.setAttribute('role','tab');if(p)b.setAttribute('aria-controls',p.id);d.append(b);b.onclick=()=>va(i,1);return b});
const cl=(a,b)=>{const W=d.offsetWidth,R=getComputedStyle(r).borderRadius;return`inset(4px ${W-b+4}px 4px ${a+4}px round ${R})`},bo=b=>[b.offsetLeft,b.offsetLeft+b.offsetWidth];
const peint=()=>{B.forEach((b,i)=>{b.setAttribute('aria-selected',i==k);b.tabIndex=i==k?0:-1;b.style.color=i==k&&liste[i].sur||''});pa.style.background=liste[k].fond||'';pa.style.clipPath=cl(...bo(B[k]))};
const va=(i,jeu)=>{if(i==k&&jeu)return;const a=bo(B[k]),b=bo(B[i]),s=i>k?1:-1;k=i;peint();if(jeu)an(pa,[{clipPath:cl(...a)},{clipPath:cl(Math.min(a[0],b[0]),Math.max(a[1],b[1])),offset:.45},{clipPath:cl(...b)}],{duration:380,easing:mou});r.scrollTo({left:B[i].offsetLeft-r.clientWidth/2+B[i].offsetWidth/2,behavior:calm?'auto':'smooth'});if(jeu===1){change?.(i,s);if(p)an(p,[{opacity:0,transform:`translateX(${s*30}px)`},{opacity:1,transform:'none'}],{duration:380,easing:'cubic-bezier(.2,.8,.2,1)'})}};
r.addEventListener('keydown',e=>{const n={ArrowRight:k+1,ArrowDown:k+1,ArrowLeft:k-1,ArrowUp:k-1,Home:0,End:B.length-1}[e.key];if(n==null)return;e.preventDefault();va((n+B.length)%B.length,1);B[k].focus({preventScroll:true})});
peint();new ResizeObserver(peint).observe(d);document.fonts?.ready.then(peint);return{va,B,get k(){return k}}};

// Ce qui peut attendre la fin de l'entrée animée (photos suivantes, 3D)
// Avec une ouverture au défilement, le gros travail attend une pause du visiteur, ou la fin de la scène, et passe un par un
let mvt=0,file=Promise.resolve();addEventListener('scroll',()=>mvt=performance.now(),{passive:true});
const calmeplat=()=>new Promise(r=>{const o=document.getElementById('ouv');if(!o||location.hash=='#v')return r();const v=()=>performance.now()-mvt>650||o.getBoundingClientRect().bottom<innerHeight*1.7?r():setTimeout(v,160);setTimeout(v,350)});
const apres=f=>{const g=()=>{file=file.then(calmeplat).then(()=>new Promise(r=>(window.requestIdleCallback||setTimeout)(()=>{f();setTimeout(r,120)},{timeout:900})))};if(document.getElementById('ent'))addEventListener('entree',g,{once:true});else if(document.readyState=='complete')g();else addEventListener('load',g,{once:true})};
window.APRES=apres;

// 5. Relais : dessin de chargement posé dans l'entrée, qui rejoint sa place dans la page
const relais=(hote,{svg,vers,cle,couleur})=>{if(calm)return{pr(){},va(){}};let vu=false;try{vu=sessionStorage.getItem('msk-r-'+cle)||sessionStorage.getItem('msk-zoom');sessionStorage.setItem('msk-r-'+cle,1);sessionStorage.removeItem('msk-zoom')}catch{}if(vu)return{pr(){},va(){}};
const e=E('div','g-rel',`<svg viewBox="0 0 100 100" aria-hidden="true">${svg}</svg>`);if(couleur)e.style.setProperty('--g-rel',couleur);hote.append(e);return{pr:v=>e.style.setProperty('--pr',v),va(){e.style.setProperty('--pr',1);const[x,y,s,r=0]=vers(innerWidth,innerHeight,e.offsetWidth);e.animate([{transform:'none',opacity:1},{opacity:1,offset:.55},{transform:`translate(${x}px,${y}px) scale(${s}) rotate(${r}deg)`,opacity:0}],{duration:700,easing:mou,fill:'forwards'}).onfinish=()=>e.remove()}}};

// 6. Bouton qui devient une barre. travail() renvoie le message final, ou lève une erreur
const barre=(b,{travail,msg,ok='C\'est noté',demo=true,avant})=>{b=Q(b);const t0=b.innerHTML;let oc=false;b.style.setProperty('--g-br',getComputedStyle(b).borderRadius);b.classList.add('g-bar');b.type='button';let m=msg&&Q(msg);if(!m){m=E('p','g-msg');b.after(m)}m.setAttribute('aria-live','polite');m.setAttribute('role','status');
const dit=h=>b.innerHTML=`<span class="g-la">${h}</span><i class="g-pr"></i>`;dit(t0);
b.addEventListener('click',async()=>{if(oc)return;if(avant&&!avant())return;oc=true;b.style.minWidth=b.offsetWidth+'px';b.style.setProperty('--g-br',getComputedStyle(b).borderRadius);b.setAttribute('aria-busy',true);m.textContent='';b.classList.add('oc');const p=b.querySelector('.g-pr'),a=demo?p.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{duration:900,easing:'ease-in-out',fill:'forwards'}):p.animate([{transform:'translateX(-30%) scaleX(.3)'},{transform:'translateX(100%) scaleX(.3)'}],{duration:1100,iterations:1/0,easing:'ease-in-out'});
let r,ko=false;try{const w=Promise.resolve(travail());r=(await Promise.all([w,new Promise(z=>setTimeout(z,demo?900:500))]))[0]}catch(x){ko=true;r=x?.message||x}
a.cancel();b.classList.remove('oc');b.style.minWidth='';b.removeAttribute('aria-busy');dit(ko?'Réessayer':`<svg class="g-co" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 5 5 9-11"/></svg>${ok}`);if(r instanceof Node)m.replaceChildren(r);else m.textContent=r||'';oc=!ko&&!demo;if(!ko&&demo)setTimeout(()=>{if(!oc)dit(t0)},3200)});
b.neuf=()=>{oc=false;dit(t0);m.textContent=''};return b};

// 7. Menu et 8. Recherche, rangés dans l'en-tête
const tete=({chercher,vide='salon',texte='Chercher',exemple})=>{const h=document.querySelector('header'),L=[...h.querySelectorAll('a[href^="#"]')],re=document.querySelector('a.ret');
const o=E('div','g-out'),lo=E('button','g-lou',LOU),me=E('button','g-bme','Menu');lo.type=me.type='button';lo.setAttribute('aria-label',texte);lo.setAttribute('aria-expanded',false);me.setAttribute('aria-expanded',false);o.append(lo,me);h.classList.add('g-tete');h.append(o);
const pan=E('nav','g-pan','<button type="button" class="fe">Fermer</button>');pan.setAttribute('aria-label','Menu');L.forEach(a=>{const n=E('a','',`<i></i><span></span>`);n.href=a.getAttribute('href');n.lastChild.textContent=a.textContent;pan.append(n)});document.body.append(pan);
let ouv=false;const cl=()=>{const b=me.getBoundingClientRect(),w=pan.offsetWidth,x=Math.max(8,Math.min(b.right-w,innerWidth-w-8));pan.style.left=x+'px';pan.style.top=b.top+'px';pan.style.transformOrigin=`${b.left+b.width/2-x}px ${b.height/2}px`;const R=getComputedStyle(pan).borderRadius;return[`inset(0 ${Math.max(0,x+w-b.right)}px ${pan.offsetHeight-b.height}px ${Math.max(0,b.left-x)}px round ${getComputedStyle(me).borderRadius})`,`inset(0 round ${R})`]};
const menu=v=>{if(v==ouv)return;ouv=v;me.setAttribute('aria-expanded',v);const[a,b]=cl();if(v){pan.classList.add('ou');an(pan,[{clipPath:a},{clipPath:b}],{duration:360,easing:mou});pan.querySelectorAll('a').forEach((e,i)=>an(e,[{opacity:0,transform:'translateY(-10px)'},{opacity:1,transform:'none'}],{duration:260,delay:90+i*35,fill:'backwards',easing:'ease-out'}));pan.querySelector('.fe').focus({preventScroll:true})}
else{const f=()=>{if(!ouv)pan.classList.remove('ou')},x=an(pan,[{clipPath:b},{clipPath:a}],{duration:360,easing:mou,fill:'forwards'});if(x)x.onfinish=()=>{f();x.cancel()};else f();if(pan.contains(document.activeElement))me.focus({preventScroll:true})}};
me.onclick=()=>menu(true);pan.querySelector('.fe').onclick=()=>menu(false);
const cote=(e,a)=>{const r=a.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,d=[[y,'0,-101%'],[r.height-y,'0,101%'],[x*.4,'-101%,0'],[(r.width-x)*.4,'101%,0']].sort((p,q)=>p[0]-q[0])[0][1];return`translate(${d})`};
pan.querySelectorAll('a').forEach(a=>{const i=a.firstChild;let der=null;const j=(de,v,fin)=>{der?.cancel();i.style.transform=v;der=an(i,[{transform:de},{transform:v}],{duration:260,easing:'cubic-bezier(.2,.8,.2,1)'})};a.addEventListener('pointerenter',e=>{if(e.pointerType!='mouse')return;a.classList.add('su');j(cote(e,a),'none')});a.addEventListener('pointerleave',e=>{if(e.pointerType!='mouse')return;a.classList.remove('su');j('none',cote(e,a))});a.addEventListener('focus',()=>{if(a.matches(':focus-visible')){a.classList.add('su');i.style.transform='none'}});a.addEventListener('blur',()=>{a.classList.remove('su');i.style.transform=''});a.addEventListener('click',()=>menu(false))});
// Recherche
const rec=E('div','g-rec',`<label>${LOU}<input type="text" inputmode="search" enterkeyhint="search" role="combobox" aria-expanded="false" aria-autocomplete="list" autocomplete="off" spellcheck="false" placeholder="${texte}" aria-label="${texte}"><button type="button" aria-label="Fermer la recherche">×</button></label><ul role="listbox" id="g-res" aria-label="Résultats"></ul><p class="g-lu" role="status"></p>`);document.body.append(rec);const inp=rec.querySelector('input'),ul=rec.querySelector('ul'),st=rec.querySelector('p'),la=rec.querySelector('label');inp.setAttribute('aria-controls','g-res');let ch=false,T=[],k=-1;
const place=()=>{const b=lo.getBoundingClientRect(),w=rec.offsetWidth,tel=innerWidth<=600,x=tel?8:Math.max(12,Math.min(b.right-w,innerWidth-w-12));rec.style.left=x+'px';rec.style.top=b.top-2+'px';return[`inset(2px ${Math.max(0,x+w-b.right)}px 2px ${Math.max(0,b.left-x)}px round 24px)`,'inset(0 round 24px)']};
const cherche=v=>{if(v==ch)return;ch=v;lo.setAttribute('aria-expanded',v);inp.setAttribute('aria-expanded',v);const[a,b]=place();if(v){menu(false);rec.classList.add('ou');inp.value='';T=[];ul.replaceChildren();an(la,[{clipPath:a},{clipPath:b}],{duration:420,easing:mou});inp.focus({preventScroll:true})}else{const foc=rec.contains(document.activeElement);ul.replaceChildren();const f=()=>{if(!ch)rec.classList.remove('ou')},x=an(la,[{clipPath:b},{clipPath:a}],{duration:300,easing:mou,fill:'forwards'});if(x)x.onfinish=()=>{f();x.cancel()};else f();if(foc)lo.focus({preventScroll:true})}};
const marque=n=>{k=n;[...ul.children].forEach((l,i)=>l.setAttribute('aria-selected',i==k));const l=ul.children[k];if(l&&T.length){inp.setAttribute('aria-activedescendant',l.id);l.scrollIntoView({block:'nearest'})}else inp.removeAttribute('aria-activedescendant')};
const lance=()=>{const q=net(inp.value.trim());if(!q){T=[];ul.replaceChildren();st.textContent='';return}const m=q.split(/\s+/);T=chercher().map(o=>{const t=net(o.t),x=net(o.t+' '+(o.s||'')+' '+(o.m||''));return{o,n:m.every(z=>x.includes(z))?(t.startsWith(q)?3:t.includes(q)?2:1):0}}).filter(x=>x.n).sort((a,b)=>b.n-a.n).slice(0,8).map(x=>x.o);
ul.replaceChildren(...(T.length?T.map((o,i)=>{const l=E('li');l.id='g-r'+i;l.setAttribute('role','option');l.append(Object.assign(E('b'),{textContent:o.t}));if(o.s)l.append(Object.assign(E('small'),{textContent:o.s}));l.onclick=()=>choisit(o);l.onpointermove=()=>k!=i&&marque(i);return l}):[Object.assign(E('li','ri'),{textContent:`Rien pour « ${inp.value.trim()} ». Essayez « ${exemple} ».`})]));if(T.length)marque(0);else k=-1;[...ul.children].forEach((l,i)=>an(l,[{opacity:0,transform:'translateY(-8px)'},{opacity:1,transform:'none'}],{duration:240,delay:i*35,fill:'backwards',easing:'ease-out'}));st.textContent=T.length?T.length+(T.length>1?' résultats':' résultat'):'Aucun résultat'};
const choisit=o=>{cherche(false);o.fait?.();setTimeout(()=>montre(typeof o.el=='function'?o.el():Q(o.el)),60)};
inp.oninput=lance;rec.querySelector('label button').onclick=()=>cherche(false);lo.onclick=()=>cherche(true);
inp.onkeydown=e=>{if(e.key=='ArrowDown'||e.key=='ArrowUp'){e.preventDefault();if(T.length)marque((k+(e.key=='ArrowDown'?1:-1)+T.length)%T.length)}else if(e.key=='Enter'){e.preventDefault();if(T[k])choisit(T[k])}};
addEventListener('keydown',e=>{if(e.key=='Escape'){if(ch)cherche(false);if(ouv)menu(false)}else if(e.key=='/'&&!e.ctrlKey&&!e.metaKey&&!e.target.closest?.('input,textarea,select,[contenteditable]')&&!document.querySelector('dialog[open]')&&!document.getElementById('ent')){e.preventDefault();cherche(true)}});
addEventListener('pointerdown',e=>{if(ch&&!rec.contains(e.target)&&!lo.contains(e.target))cherche(false);if(ouv&&!pan.contains(e.target)&&!me.contains(e.target))menu(false)});
document.addEventListener('focusin',e=>{if(ouv&&!pan.contains(e.target)&&e.target!=me)menu(false);if(ch&&!rec.contains(e.target)&&e.target!=lo)cherche(false)});addEventListener('resize',()=>{if(ouv)cl();if(ch)place()});addEventListener('scroll',()=>{if(ouv)cl();if(ch)place()},{passive:true});
// Le retour vers la présentation se fait par le lien du pied de page
re?.remove();document.querySelector('.ret2')?.insertAdjacentHTML('beforebegin','<a class="g-cta2" href="../index.html#devis">Un site comme celui-ci ?</a><br>')
return{menu,cherche}};
const montre=e=>{if(!e)return;e.scrollIntoView({block:e.offsetHeight>innerHeight*.8?'start':'center',behavior:calm?'auto':'smooth'});e.classList.remove('g-vu');void e.offsetWidth;e.classList.add('g-vu');setTimeout(()=>e.classList.remove('g-vu'),1900);if(!e.matches('a,button,input,[tabindex]')){e.tabIndex=-1}e.focus({preventScroll:true})};
return{calm,apres,garde,inter,tenir,incline,onglets,relais,barre,tete,montre,net,E}})();
