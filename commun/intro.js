// Entrée filmée. La première photo s'affiche tout de suite ; tout bouge par animations du navigateur
// (position, taille, opacité), donc rien ne saccade pendant que la 3D se prépare derrière.
// o = {plans:[{i,d,c:[z0,z1,x0,x1,y0,y1],t:'zoom|fondu|volet|lames|iris',a,n,x,y,tr,dec,mot,txt:[…],ou,plus,svg}], acte:{ms,html,taille,paint}, lq, police, tape}
window.INTRO=o=>{
if(location.hash)return;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,PT=innerWidth<innerHeight,tel=matchMedia('(pointer:coarse)').matches,E=(t,c,p,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;p?.append(e);return e};
const N=E('div','i-film');N.id='ent';document.body.prepend(N);window.INTRO.v=1;
if(calm){N.style.background=`${o.fond||'#111'} url(${o.lq?.[PT?0:1]}) 50%/cover`;N.animate([{opacity:1},{opacity:0}],{duration:600,fill:'forwards'}).onfinish=()=>{N.remove();o.sortie?.();dispatchEvent(new Event('entree'))};return}
const Sc=E('div','i-sc',N);Sc.setAttribute('aria-hidden','true');N.style.background=o.fond||'#111';
const src=n=>n.includes('/')?n:`img/e/${n}-${PT?'p':'l'}.webp`,anims=[],add=(e,k,s,d,ease='linear')=>{const a=e.animate(k,{duration:d*1000,delay:s*1000,easing:ease,fill:'both'});anims.push(a);return a};
const P=o.plans;let T=0;P.forEach((p,i)=>{p.tr=i?p.tr||.95:0;p.s=T;T+=p.d});const A=o.acte?T:1e9,FIN=o.acte?A+o.acte.ms/1000:T,SO=.75;
const doux='cubic-bezier(.22,.75,.2,1)',vif='cubic-bezier(.7,0,.2,1)',R=[];
P.forEach((p,i)=>{const s=p.s,suiv=P[i+1],bout=suiv?suiv.s+suiv.tr:o.acte?A+1:FIN+SO,dur=bout-s,[z0,z1,x0=0,x1=0,y0=0,y1=0]=p.c||[1,1.1],e=p.e=E('div','i-p',Sc);e.style.zIndex=i+1;p.img=[];p.r=[];
// Le contenu d'un plan : la photo, un mot derrière le sujet, puis le sujet découpé
const contenu=()=>{const r=E('div','i-r');p.r.push([r,1]);const cam=E('div','i-c',r),k=(z,q=1)=>`translate3d(${(z?x1:x0)*q}%,${(z?y1:y0)*q}%,0) scale(${1+((z?z1:z0)-1)*q})`;
const im=(n,c)=>{const g=E('img','i-i'+(c||''),cam);g.alt='';g.draggable=false;g.decoding='async';if(i<2)g.fetchPriority='high';g.src=src(n);p.img.push(g);return g};
const f=im(p.i);if(p.pos)f.style.objectPosition=p.pos;if(!i&&o.lq)f.style.background=`url(${o.lq[PT?0:1]}) 50%/cover`;add(cam,[{transform:k(0)},{transform:k(1)}],s,dur);
if(p.mot){const m=E('b','i-m',cam,`<span>${p.mot}</span>`);m.style.top=(PT?p.my?.[0]:p.my?.[1])??'30%';if(p.mc)m.style.color=p.mc;add(m.firstChild,[{transform:'translateY(55%)',opacity:0},{transform:'none',opacity:1}],s+.35,.9,doux);p.m=m}
if(p.dec){const g=im(p.i+'-d',' i-d'),u=p.sz||1.06;add(g,[{transform:'none'},{transform:`scale(${u}) translateY(${p.sy||0}%)`}],s,dur)}
if(p.plus)E('div','i-plus',cam,p.plus);return r};
if(p.t=='lames'&&i){const n=(PT?p.n?.[0]:p.n?.[1])||5;for(let j=0;j<n;j++){const l=E('div','i-l',e);l.style.cssText=`left:${j*100/n}%;width:calc(${100/n}% + 1px)`;const w=E('div','i-lw',l);w.style.cssText=`left:${-j*100}%;width:${n*100}%`;w.append(contenu());add(l,[{transform:`translateY(${j%2?-101:101}%)`},{transform:'none'}],s+j*.05,p.tr-.05*(n-1)+.05,vif)}}
else if(p.t=='volet'&&i){const v=E('div','i-v',e),w=E('div','i-vw',v),a=p.a||0;w.append(contenu());add(v,[{transform:`translate(-50%,-50%) rotate(${a}deg) translateX(100%)`},{transform:`translate(-50%,-50%) rotate(${a}deg) translateX(0%)`}],s,p.tr,vif);add(w,[{transform:`translateX(-100%) rotate(${-a}deg)`},{transform:`translateX(0%) rotate(${-a}deg)`}],s,p.tr,vif)}
else if(p.t=='iris'&&i){const v=E('div','i-o',e),w=E('div','i-ow',v),K=[],Q=[],x=(PT?p.x?.[0]:p.x?.[1])??.5,y=(PT?p.y?.[0]:p.y?.[1])??.5;v.style.left=x*100+'%';v.style.top=y*100+'%';w.append(contenu());w.style.setProperty('--ix',x);w.style.setProperty('--iy',y);for(let j=0;j<=40;j++){const q=j/40,m=.03+.97*(q<.5?4*q**3:1-(-2*q+2)**3/2);K.push({transform:`translate(-50%,-50%) scale(${m})`});Q.push({transform:`scale(${1/m})`})}add(v,K,s,p.tr);add(w,Q,s,p.tr);add(e,[{opacity:0},{opacity:1}],s,.12)}
else{const z=E('div','i-z',e);z.append(contenu());if(i){add(e,p.t=='zoom'?[{opacity:0},{opacity:0,offset:.22},{opacity:1,offset:.8},{opacity:1}]:[{opacity:0},{opacity:1}],s,p.tr,'ease-in-out');if(p.t=='zoom')add(z,[{transform:'scale(.86)'},{transform:'none'}],s,p.tr+.3,doux)}}
if(suiv?.t=='zoom'){const ox=(PT?suiv.x?.[0]:suiv.x?.[1])??.5,oy=(PT?suiv.y?.[0]:suiv.y?.[1])??.5;e.style.transformOrigin=`${ox*100}% ${oy*100}%`;add(e,[{transform:'none'},{transform:'scale(1.9)'}],suiv.s-.25,suiv.tr+.25,'cubic-bezier(.55,0,.6,1)')}
if(p.svg){const g=E('div','i-svg',e,p.svg);g.querySelectorAll('path,line,rect,circle').forEach((l,j)=>{l.setAttribute('pathLength',1);add(l,[{strokeDashoffset:1},{strokeDashoffset:0}],s+.35+j*.09,.8,'ease-in-out')});p.r.push([g,1.8])}
// Les phrases, ligne par ligne
if(p.txt){const fx=p.tx?s+p.tx:null,b=E('div','i-t '+(p.ou||''),Sc);b.style.zIndex=60;p.txt.forEach((l,j)=>{const m=E('span','i-tl',b),n=E('span','',m,l),x=fx??(suiv||o.acte?(suiv?suiv.s:A)-.15:FIN-.1);add(n,[{transform:'translateY(118%)',opacity:0},{opacity:1,offset:.02},{transform:'none',opacity:1}],s+(i?.5:.25)+j*.12,.85,doux);add(m,[{transform:'none',opacity:1},{transform:'translateY(-26%)',opacity:0}],x-.32+j*.05,.4,'ease-in')});p.b=b;const v=E('i','i-ro '+(p.ou||''),e);v.style.zIndex=9}
});
// Le dernier acte : la vraie scène 3D du site, déjà prête
let Ac=null,api=null;if(o.acte){Ac=E('div','i-a',N,o.acte.html);const q=s=>Ac.querySelector(s);api={N,W:0,H:0,$:q,$$:s=>[...Ac.querySelectorAll(s)]};add(Ac,[{opacity:0},{opacity:1}],A,.7,'ease-in-out');if(!o.acte.monte)window.ENTT=-1;o.acte.monte?.(Ac,(e,k,s,d,z)=>add(e,k,A+s,d,z),{A,PT,doux,vif,E})}
const aide=E('span','i-h',N,tel?'Glissez pour regarder autour':'Bougez pour regarder, maintenez pour ralentir');aide.setAttribute('aria-hidden','true');add(aide,[{opacity:0},{opacity:1,offset:.12},{opacity:1,offset:.85},{opacity:0}],1,4);
const passer=E('button','i-x',N,'Passer');passer.type='button';
const ba=E('i','i-ba',N);add(ba,[{transform:'scaleX(0)'},{transform:'scaleX(1)'}],0,FIN);
const maitre=add(N,[{outlineColor:'#0000'},{outlineColor:'#0000'}],0,FIN+SO);
window.pause=1/0;let vit=1,fini=false,mx=0,my=0,tx=0,ty=0,tient=false,x0=0,y0=0,h0=0,bx=0,by=0,av=performance.now(),i0=-1,tl='';
const vitesse=v=>{if(v==vit)return;vit=v;for(const a of anims)a.updatePlaybackRate(v)};
const fin=()=>{if(fini)return;fini=true;window.pause=Date.now()+3500;o.fin?.();document.documentElement.classList.remove('i-on','i-so','i-fin');N.remove();dispatchEvent(new Event('entree'))};
const sortir=()=>{if(sortir.v||fini)return;sortir.v=1;document.documentElement.classList.add('i-so','i-fin');N.style.pointerEvents='none';o.sortie?.();dispatchEvent(new Event('sortie'));N.animate([{opacity:1},{opacity:0}],{duration:550,easing:'ease-in-out',fill:'forwards'}).onfinish=fin};
passer.onclick=sortir;const cle=e=>{if(['Escape','Enter',' ','ArrowDown'].includes(e.key)&&!fini){e.preventDefault();sortir()}};addEventListener('keydown',cle);addEventListener('entree',()=>removeEventListener('keydown',cle),{once:true});
let molette=0;N.addEventListener('wheel',e=>{e.preventDefault();molette+=Math.abs(e.deltaY);if(molette>160)sortir()},{passive:false});N.addEventListener('touchmove',e=>e.preventDefault(),{passive:false});
N.addEventListener('pointerdown',e=>{if(e.target==passer)return;tient=true;x0=e.clientX;y0=e.clientY;bx=tx;by=ty;h0=performance.now();N.classList.add('tient')});
N.addEventListener('pointermove',e=>{if(e.pointerType=='mouse'&&!tient){tx=e.clientX/innerWidth*2-1;ty=e.clientY/innerHeight*2-1}else if(tient){const l=v=>Math.max(-1.3,Math.min(1.3,v));tx=l(bx-(e.clientX-x0)/innerWidth*3);ty=l(by-(e.clientY-y0)/innerHeight*3)}});
const lache=e=>{if(!tient)return;tient=false;N.classList.remove('tient');if(performance.now()-h0<260&&Math.hypot(e.clientX-x0,e.clientY-y0)<9)o.tape?.({x:e.clientX,y:e.clientY,p:P[i0],N,Sc,E})};for(const n of['pointerup','pointercancel'])addEventListener(n,lache);
document.documentElement.classList.add('i-on');
const pret=p=>p.img.every(g=>g.complete&&(g.naturalWidth||1));P.forEach(p=>p.img.forEach(g=>g.decode?.().catch(()=>{})));Ac?.querySelectorAll('img').forEach(g=>g.decode?.().catch(()=>{}));document.fonts?.load(o.police||'20px serif','Oeé');
// Mots derrière le sujet : ils prennent la largeur de l'écran
const mesure=()=>{const n=innerWidth+'x'+innerHeight+(document.fonts?.check(o.police||'20px serif')?1:0);if(n==tl)return;tl=n;for(const p of P)if(p.m){const s=p.m.firstChild;p.m.style.fontSize='100px';p.m.style.fontSize=Math.min(innerWidth*(p.ml||.88)/s.offsetWidth*100,innerHeight*.5)+'px'}if(api){api.W=N.clientWidth;api.H=N.clientHeight;o.acte.taille?.(api)}};
const pas=n=>{if(fini)return;requestAnimationFrame(pas);const dt=Math.min(.05,(n-av)/1000);av=n;const t=(maitre.currentTime||0)/1000;if(t>=FIN&&(!o.acte||t>=FIN))return o.acte?.paint?fin():sortir();
// Si le plan suivant n'est pas encore arrivé, on ralentit la caméra au lieu de montrer un vide
let i=P.findLastIndex?P.findLastIndex(p=>t>=p.s):P.length-1-[...P].reverse().findIndex(p=>t>=p.s);const s=P[i+1],loin=s?s.s-t:(o.acte?A:FIN)-t,att=s?!pret(s):(o.acte&&!o.acte.monte||o.attend)&&!window.E3P;N.dataset.i=i;if(t>(o.acte?.paint?A-.6:FIN-1.6))document.documentElement.classList.add('i-so');
vitesse(loin<.25&&loin>0&&att&&t<A?.04:tient&&performance.now()-h0>260&&t<A?.3:1);
if(i!=i0){i0=i;P.forEach((p,j)=>{p.e.style.visibility=j<i-1||j>i+1?'hidden':''});if(i>1)P[i-2]?.e.remove()}if(o.acte&&t>A+1.05&&!Sc.vide){Sc.vide=1;Sc.style.visibility='hidden';N.style.background='none'}
mx+=(tx-mx)*Math.min(1,dt*4);my+=(ty-my)*Math.min(1,dt*4);const kx=PT?5.5:2.4,ky=PT?1.6:1.8;for(const j of[i,i+1])for(const[r,k]of P[j]?.r||[])r.style.transform=`translate3d(${(-mx*kx*k).toFixed(3)}%,${(-my*ky*k).toFixed(3)}%,0)`;
mesure();if(o.acte?.paint&&t>=A-.05){window.ENTT=Math.max(0,t-A);try{o.acte.paint(Math.max(0,t-A),api)}catch(x){console.warn(x)}}o.pas?.(t,N,mx,my)};
mesure();if(o.acte?.paint)try{o.acte.paint(0,api)}catch{}requestAnimationFrame(pas);window.FILM={maitre,anims,P,FIN,A,vitesse,va(t){for(const a of anims){a.pause();a.currentTime=t*1000}}}};
