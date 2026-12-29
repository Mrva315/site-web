// Film 3D commun : studio de lumière, défilement, rotation au doigt. Chaque site apporte sa propre scène.
import*as T from'../boisson/vendor/three.module.min.js';
export{T};
export const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),sm=(p,a,b)=>{const t=cl((p-a)/(b-a));return t*t*(3-2*t)},mi=(a,b,t)=>a+(b-a)*t,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2,ou=x=>1-(1-x)**4,al=(i,k=0)=>{const s=Math.sin(i*127.1+k*311.7)*43758.5453;return s-Math.floor(s)},suit=(d,v)=>1-Math.exp(-d*v);
// Une valeur qui passe par des étapes : pas(p,[[0,a],[.3,b],…])
export const pas=(p,l)=>{if(p<=l[0][0])return l[0][1];for(let i=1;i<l.length;i++)if(p<=l[i][0]){const[a,x]=l[i-1],[b,y]=l[i],t=sm(p,a,b);return Array.isArray(x)?x.map((v,j)=>mi(v,y[j],t)):mi(x,y,t)}return l.at(-1)[1]};
export const tel=innerWidth<861||matchMedia('(pointer:coarse)').matches;
export const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
// Outils de forme
export const V2=a=>a.map(([x,y])=>new T.Vector2(x,y));
export const tour=(pts,seg=tel?48:80)=>new T.LatheGeometry(V2(pts),seg);
export const boite=(w,h,d,r=.05,s=tel?3:5)=>{const x=w/2-r,y=h/2-r,p=new T.Shape;p.moveTo(-x,-h/2);p.lineTo(x,-h/2);p.absarc(x,-y,r,-Math.PI/2,0);p.lineTo(w/2,y);p.absarc(x,y,r,0,Math.PI/2);p.lineTo(-x,h/2);p.absarc(-x,y,r,Math.PI/2,Math.PI);p.lineTo(-w/2,-y);p.absarc(-x,-y,r,Math.PI,Math.PI*1.5);const b=Math.min(r,d*.49),g=new T.ExtrudeGeometry(p,{depth:Math.max(.001,d-2*b),bevelEnabled:true,bevelSize:b,bevelOffset:-b,bevelThickness:b,bevelSegments:s,curveSegments:s+3});g.translate(0,0,-(d-2*b)/2);return g};
export const tube=(pts,r,n=60,m=12,f=false)=>new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p)),f),n,r,m,f);
export const M=(g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);return o};
export const toile=(w,h,f,o={})=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);if(!o.brut)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;if(o.rep){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...o.rep)}return t};
export const photo=u=>new Promise(r=>new T.TextureLoader().load(u,t=>{t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;r(t)},undefined,()=>r(null)));
export const police=(...l)=>Promise.race([Promise.all(l.map(f=>document.fonts.load(f,'Oeé'))),new Promise(r=>setTimeout(r,1500))]);
// Une ombre douce posée au sol
export const ombre=(r=1.5,o=.55,c='0,0,0')=>{const m=new T.Mesh(new T.PlaneGeometry(r*2,r*2),new T.MeshBasicMaterial({map:toile(256,256,(x)=>{const d=x.createRadialGradient(128,128,0,128,128,128);d.addColorStop(0,`rgba(${c},1)`);d.addColorStop(.35,`rgba(${c},.55)`);d.addColorStop(1,`rgba(${c},0)`);x.fillStyle=d;x.fillRect(0,0,256,256)}),transparent:true,opacity:o,depthWrite:false,toneMapped:false}));m.rotation.x=-Math.PI/2;return m};
export const studio=(R,boites,fond)=>{const s=new T.Scene;s.add(new T.Mesh(new T.SphereGeometry(20,24,12),new T.MeshBasicMaterial(Array.isArray(fond)?{side:1,map:toile(8,256,(x,w,h)=>{const d=x.createLinearGradient(0,0,0,h);fond.forEach((c,i)=>d.addColorStop(i/(fond.length-1),c));x.fillStyle=d;x.fillRect(0,0,w,h)})}:{color:fond,side:1})));for(const[x,y,z,w,h,p,c]of boites){const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c||0xffffff).multiplyScalar(p),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)}return s};
export const STUDIO=[[-5,1,2.4,1.4,9,13],[5,.5,1,1,9,10],[2.6,0,6,.5,7,6],[0,7,1,7,3,8],[0,8,-4,9,4,2.6],[-1,0,-7,8,7,1.1],[0,-6,2,6,3,.7],[-1.5,.5,8,4,5,.7]];

// Couleurs vivantes : à chaque étape, le fond, le texte, le mot géant, l'en-tête et les lumières passent ensemble à une autre couleur du site.
// tons : [avancée, centre, bord, texte, mot]. e.teinte=[centre,bord,texte,mot] remplace la dernière étape quand le visiteur choisit
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),aplat=t=>t.slice(-4).flatMap(hx),rgb=(v,i)=>`rgb(${v[i]|0} ${v[i+1]|0} ${v[i+2]|0})`;
const ambiance=(o,S,e,lum)=>{const L=o.tons.map(t=>[t[0],aplat(t)]),x=o.foyer||[58,44],H=document.documentElement,l1=lum(-5,1.5,-2,o.halo??2.4),l2=lum(5,-1,-1.5,(o.halo??2.4)*.7);let v=null,av='',tl=false,ch=null,cl0=null;e.centre=new T.Color;e.bord=new T.Color;
// Une phrase en arc, comme gravée au-dessus de l'objet
let A=null;if(o.arc){A=document.createElementNS('http://www.w3.org/2000/svg','svg');A.setAttribute('class','f3a');A.setAttribute('viewBox','0 0 2880 2880');A.setAttribute('aria-hidden','true');A.innerHTML='<defs><path id="f3ap" d="M0 1440A1440 1440 0 0 1 2880 1440"/></defs>'+o.arc.map(a=>`<text text-anchor="middle"><textPath href="#f3ap" startOffset="50%">${a[1]}</textPath></text>`).join('');S.querySelector('.f3s').append(A)}
return(p,dt)=>{let b=pas(p,L);if(e.teinte&&p>.8){if(ch!=e.teinte){ch=e.teinte;cl0=aplat(ch)}const k=sm(p,.82,.9);b=b.map((c,i)=>mi(c,cl0[i],k))}
if(!v||calm)v=[...b];else{const k=suit(dt,5),k2=suit(dt,16);v=v.map((c,i)=>c+(b[i]-c)*(i>5&&i<9?k2:k))}
const c=v.map(Math.round).join();if(c!=av){av=c;S.style.background=`radial-gradient(78% 72% at ${e.pc?x[0]:50}% ${e.pc?x[1]:40}%,${rgb(v,0)},${rgb(v,3)} 82%)`;S.style.setProperty('--f3e',rgb(v,6));S.style.setProperty('--f3w',rgb(v,9));S.style.setProperty('--f3v',rgb(v,3));H.style.setProperty('--fhb',rgb(v,3));H.style.setProperty('--fhe',rgb(v,6));e.centre.setRGB(v[0]/255,v[1]/255,v[2]/255,T.SRGBColorSpace);e.bord.setRGB(v[3]/255,v[4]/255,v[5]/255,T.SRGBColorSpace);l1.color.copy(e.centre).lerp(BLANC,.25);l2.color.setRGB(v[9]/255,v[10]/255,v[11]/255,T.SRGBColorSpace)}
const q=S.getBoundingClientRect(),d=q.top<30&&q.bottom>40;if(d!=tl){tl=d;H.classList.toggle('f3-ton',d)}
if(A)A.querySelectorAll('text').forEach((t,i)=>{const d=(o.arc[i][0]-p)*(o.arcK||170);t.setAttribute('transform',`rotate(${d.toFixed(2)} 1440 1440)`);t.style.opacity=cl(1.5-Math.abs(d)/9).toFixed(2)})}};
const BLANC=new T.Color(1,1,1);
export const film=async(sel,o)=>{const S=document.querySelector(sel);if(!S)return;const st=S.querySelector('.f3s'),C=S.querySelector('canvas'),L=[...S.querySelectorAll('.f3t')],mot=S.querySelector('.f3m');
const etapes=p=>L.forEach(l=>l.classList.toggle('on',p>=+l.dataset.a&&p<=+l.dataset.b));etapes(0);
let R;const secours=e=>{console.warn('3D indisponible',e);S.classList.add('plat')};
// Rien ne se charge avant la fin de l'entrée animée, ni trop loin de l'écran
await new Promise(r=>G.apres(r));await new Promise(r=>{const i=new IntersectionObserver(l=>{if(l.some(e=>e.isIntersecting)){i.disconnect();r()}},{rootMargin:'160% 0px'});i.observe(S)});
try{R=new T.WebGLRenderer({canvas:C,antialias:o.net||!tel||devicePixelRatio<2,alpha:true,powerPreference:'high-performance'});/* sans cette vérification, la page ne se fige plus à chaque nouvel objet */R.debug.checkShaderErrors=false;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=o.expo||1.1;R.setClearColor(0,0);if(o.ombres){R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap}
const scene=new T.Scene,cam=new T.PerspectiveCamera(o.fov||28,1,.02,90),sts=studio(R,o.studio||STUDIO,o.fondStudio??0x0d0d0e),env=new T.PMREMGenerator(R).fromScene(sts,.03).texture;scene.environment=env;
const lum=(x,y,z,i,c=0xffffff)=>{const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);scene.add(l);return l};
const e={p:0,t:0,dt:0,rx:0,ry:0,vx:0,mx:0,my:0,pc:true,A:1,tient:false,S,G};
const teindre=o.tons?ambiance(o,S,e,lum):null;
// Le portrait d'un objet, pour le montrer ailleurs dans la page
e.portrait=(ob,w=420,h=520,d=6,y=0,fov=28)=>{const sc=new T.Scene;sc.environment=env;const k=new T.DirectionalLight(0xffffff,2);k.position.set(-3,4,5);sc.add(k);const pa=ob.parent;sc.add(ob);const c=new T.PerspectiveCamera(fov,w/h,.05,50);c.position.set(0,y+d*.08,d);c.lookAt(0,y,0);if(window.POSES){sc.updateMatrixWorld(true);c.updateMatrixWorld();const L=[];ob.traverse(m=>m.isMesh&&L.push([m,m.matrixWorld.clone(),m.material.map]));window.POSES.push({L,cam:c.matrixWorld.clone(),fov,w,h})}R.setPixelRatio(1);R.setSize(w,h,false);R.render(sc,c);const u=C.toDataURL('image/webp',.9);if(pa)pa.add(ob);else sc.remove(ob);return u};
const s=await o.monte({scene,cam,R,env,sts,lum,e,S});
const PMIN=o.net?1.3:1;let tl='',dec=0,PR=Math.min(devicePixelRatio||1,o.net?2.25:tel?1.7:1.75),W=0,H=0;const mesure=()=>{W=st.clientWidth;H=st.clientHeight;dec=-1;const nt=W+'/'+H+'/'+PR;if(nt!=tl){tl=nt;R.setPixelRatio(PR);R.setSize(W,H,false)}cam.aspect=e.A=W/H;e.pc=e.A>.95;cam.zoom=cam.aspect<1?o.zoomTel||1:o.zoomPc||1;cam.updateProjectionMatrix();if(mot){mot.style.fontSize='';const r=document.createRange();r.selectNodeContents(mot);const k=r.getBoundingClientRect().width/(new DOMMatrix(getComputedStyle(mot).transform).a||1),m=W*.9;if(k>m)mot.style.fontSize=parseFloat(getComputedStyle(mot).fontSize)*m/k+'px'}};mesure();document.fonts?.ready.then(mesure);new ResizeObserver(mesure).observe(st);
e.refaire=mesure;const lit=()=>{const r=S.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-H))};
let vu=false,run=false,av=0,lent=0,nb=0,pp=lit(),sx=0,sy=0,px=0,py=0,dep=0,h0=0,axe=0;
// Au doigt : à l'horizontale on tourne l'objet, à la verticale la page défile
C.addEventListener('pointerdown',v=>{e.tient=true;px=v.clientX;py=v.clientY;dep=0;h0=performance.now();axe=v.pointerType=='mouse'?1:0;if(axe)C.setPointerCapture(v.pointerId)});
C.addEventListener('pointermove',v=>{if(v.pointerType=='mouse'){sx=v.clientX/innerWidth*2-1;sy=v.clientY/innerHeight*2-1}if(!e.tient)return;const dx=v.clientX-px,dy=v.clientY-py;px=v.clientX;py=v.clientY;dep+=Math.abs(dx)+Math.abs(dy);const a=dx/Math.min(W,700)*4.4;if(o.tourne)o.tourne(a,dy/H*3,e,s);else{e.ry+=a;if(axe)e.rx=cl(e.rx+dy/H*1.6,-.5,.6)}e.vx=a/Math.max(.008,e.dt||.016)});
const lache=v=>{if(!e.tient)return;e.tient=false;if(v.type=='pointerup'&&dep<9&&performance.now()-h0<450&&s.tape){const r=C.getBoundingClientRect(),y=new T.Raycaster;y.setFromCamera(new T.Vector2((v.clientX-r.left)/r.width*2-1,1-(v.clientY-r.top)/r.height*2),cam);s.tape(y,e);reveille()}};for(const n of['pointerup','pointercancel'])C.addEventListener(n,lache);
const tour1=n=>{if(!vu){run=false;return}requestAnimationFrame(tour1);const dt=e.dt=Math.min(.05,(n-av)/1000||.016);av=n;e.t+=calm?0:dt;let b=S.f3p??lit();if(calm)b=(o.calme||[.02,.3,.6,.95]).reduce((x,y)=>Math.abs(y-b)<Math.abs(x-b)?y:x);pp=calm||S.f3p!=null?b:pp+(b-pp)*suit(dt,9);e.p=pp;etapes(pp);
if(!e.tient){e.vx*=Math.exp(-dt*2.6);if(!calm){if(o.tourne)o.tourne(e.vx*dt,0,e,s);else e.ry+=e.vx*dt}e.rx*=Math.exp(-dt*1.6)}e.mx+=((calm?0:sx)-e.mx)*suit(dt,4);e.my+=((calm?0:sy)-e.my)*suit(dt,4);
// Sur téléphone, le mot et l'objet d'ouverture se tiennent au milieu de l'écran, puis remontent quand le texte arrive
if(!e.pc&&H>560){const y=H*.13*(1-sm(pp,.08,.2));if(y!=dec){dec=y;y?cam.setViewOffset(W,H,0,-y,W,H):cam.clearViewOffset();if(mot)mot.style.translate=`0 ${y.toFixed(1)}px`}}else if(dec){dec=0;cam.clearViewOffset();if(mot)mot.style.translate=''}
teindre?.(pp,dt);s.maj(e,dt);if(mot)o.mot?o.mot(mot,e):(mot.style.opacity=1-sm(pp,.12,.24),mot.style.transform=`scale(${1-pp*.3})`);R.render(scene,cam);
if(!calm&&nb++>30){lent=lent*.96+dt*.04;if(nb>100&&lent>.026&&PR>PMIN){PR=Math.max(PMIN,PR*.8);nb=0;lent=0;mesure()}}};
const reveille=()=>{if(vu&&!run){run=true;av=performance.now();requestAnimationFrame(tour1)}};
new IntersectionObserver(l=>{vu=l.at(-1).isIntersecting;reveille()},{rootMargin:'8% 0px'}).observe(st);
C.addEventListener('webglcontextlost',v=>{v.preventDefault();vu=false;secours('contexte perdu')});
await(R.compileAsync?.(scene,cam)??0);S.classList.add('pret');window.F3={S,e,s,R,scene,cam,T};return{e,s}}catch(x){secours(x)}};
