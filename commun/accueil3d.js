// Accueil 3D : le même objet joue l'entrée animée, puis reste dans la page, où on le tourne.
import{T,cl,suit,tel,calm,studio,STUDIO}from'./film3d.js';
export*from'./film3d.js';
// Une lumière qui projette des ombres douces sur la scène
export const ombrer=(R,l,t=3,n=tel?1024:2048)=>{R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;l.castShadow=true;l.shadow.mapSize.set(n,n);const c=l.shadow.camera;c.left=c.bottom=-t;c.right=c.top=t;c.near=.5;c.far=30;l.shadow.bias=-.0006;l.shadow.normalBias=.02;l.shadow.radius=3;return l};
export const accueil=async o=>{if(document.getElementById('ouv'))await new Promise(r=>G.apres(r));const C=document.querySelector(o.cv),Ho=document.querySelector(o.hote),Se=document.querySelector(o.section||o.hote);let R;
try{R=new T.WebGLRenderer({canvas:C,antialias:!tel||devicePixelRatio<2,alpha:true,powerPreference:'high-performance'});R.debug.checkShaderErrors=false;R.toneMapping=T.NeutralToneMapping;R.toneMappingExposure=o.expo||1.05;R.setClearColor(0,0);
const scene=new T.Scene,cam=new T.PerspectiveCamera(o.fov||26,1,.05,90);let sts=null;if(!o.sansEntree){sts=studio(R,o.studio||STUDIO,o.fondStudio??0x6a6a70);scene.environment=new T.PMREMGenerator(R).fromScene(sts,.03).texture}
const lum=(x,y,z,i,c=0xffffff)=>{const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);scene.add(l);return l};
const e={p:0,t:0,dt:0,rx:0,ry:0,vx:0,vy:0,mx:0,my:0,W:1,H:1,pc:true,ent:null,tient:false,D:o.dist||10};
// Un point de l'écran, en pixels, vers le monde 3D
const demi=Math.tan(cam.fov*Math.PI/360);e.monde=(x,y,z=0)=>{const h=demi*(e.D-z);return new T.Vector3((x/e.W*2-1)*h*e.W/e.H,(1-y/e.H*2)*h,z)};e.px=n=>n/e.H*2*demi*e.D;
let tl='',PR=Math.min(devicePixelRatio||1,tel?1.7:1.75);const mesure=()=>{const N=document.getElementById('ent');const w=C.clientWidth||innerWidth,h=C.clientHeight||innerHeight;if(!w||!h)return;e.W=w;e.H=h;e.pc=w>860;const nt=w+'/'+h+'/'+PR;if(nt!=tl){tl=nt;R.setPixelRatio(PR);R.setSize(w,h,false)}cam.aspect=w/h;cam.position.set(0,0,e.D);cam.updateProjectionMatrix();s?.taille?.(e)};
let s=null;const N=document.getElementById('ent');if(N&&!calm&&!o.sansEntree&&window.ENTT!=null){N.append(C);C.classList.add('en');e.ent=Math.max(0,window.ENTT||0)}mesure();s=await o.monte({scene,cam,R,sts,lum,e,C});mesure();
const range=()=>{if(C.parentNode!=Ho){Ho.prepend(C);C.classList.remove('en');C.style.opacity=''}e.ent=null;mesure()};addEventListener('entree',range);if(!document.getElementById('ent'))range();
new ResizeObserver(mesure).observe(C);
const lit=o.prog||(()=>{const r=Se.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-Ho.offsetHeight))});
let px=0,py=0,dep=0,h0=0,sx=0,sy=0,vu=true,run=false,av=0,lent=0,nb=0;e.p=lit();
let essai=false,repos=9;C.addEventListener('pointerdown',v=>{essai=v.pointerType=='touch';e.tient=!essai;px=v.clientX;py=v.clientY;dep=0;h0=performance.now();if(v.pointerType=='mouse')C.setPointerCapture(v.pointerId)});
C.addEventListener('pointermove',v=>{if(v.pointerType=='mouse'){sx=v.clientX/innerWidth*2-1;sy=v.clientY/innerHeight*2-1}if(essai){const a=Math.abs(v.clientX-px),b=Math.abs(v.clientY-py);if(a+b<9)return;essai=false;dep=99;if(b>a*.9)return;e.tient=true;px=v.clientX;py=v.clientY;try{C.setPointerCapture(v.pointerId)}catch{}}if(!e.tient)return;repos=0;const dx=v.clientX-px,dy=v.clientY-py,k=4.4/Math.min(e.W,700);px=v.clientX;py=v.clientY;dep+=Math.abs(dx)+Math.abs(dy);e.ry+=dx*k;e.rx+=dy*k;const d=Math.max(.008,e.dt||.016);e.vx=dx*k/d;e.vy=dy*k/d;s.bouge?.(e)});
for(const n of['pointerup','pointercancel'])C.addEventListener(n,v=>{if(n=='pointercancel')e.vx=e.vy=0;const tap=essai;essai=false;if(!e.tient&&!tap)return;e.tient=false;if(n=='pointerup'&&dep<9&&performance.now()-h0<450){const r=C.getBoundingClientRect();s.tape?.(v.clientX-r.left,v.clientY-r.top,e)}});
const sous=()=>document.documentElement.classList.contains('i-on')&&!C.classList.contains('en');
const pas=n=>{if(!vu&&!C.classList.contains('en')){run=false;return}requestAnimationFrame(pas);if(sous()){av=n;return}const dt=e.dt=Math.min(.05,(n-av)/1000||.016);av=n;e.t+=calm?0:dt;if(C.classList.contains('en')){if(window.ENTT<0){C.style.opacity=0;return}C.style.opacity='';e.ent=window.ENTT||0}const b=o.force?.()??S0.p3??lit();e.p=calm||S0.p3!=null?b:e.p+(b-e.p)*suit(dt,9);if(!e.tient){e.vx*=Math.exp(-dt*2.4);e.vy*=Math.exp(-dt*3);if(!calm){e.ry+=e.vx*dt;e.rx+=e.vy*dt}repos+=dt;if(repos>1.6){const but=Math.round(e.rx/6.28318)*6.28318;e.rx+=(but-e.rx)*(calm?1:suit(dt,1.6))}}e.mx+=((calm?0:sx)-e.mx)*suit(dt,4);e.my+=((calm?0:sy)-e.my)*suit(dt,4);if(s.maj(e,dt)===false)return;R.render(scene,cam);
if(!calm&&nb++>30){lent=lent*.96+dt*.04;if(nb>100&&lent>.026&&PR<=.8&&R.shadowMap.enabled){scene.traverse(l=>{if(l.isLight)l.castShadow=false});R.shadowMap.enabled=false;nb=0;lent=0}else if(nb>100&&lent>.026&&PR>.8){PR=Math.max(.8,PR*.8);nb=0;lent=0;mesure()}}};
const S0=Se,reveille=()=>{if(!run){run=true;av=performance.now();requestAnimationFrame(pas)}};
new IntersectionObserver(l=>{vu=l.at(-1).isIntersecting;if(vu)reveille()},{rootMargin:'5% 0px'}).observe(Ho);
C.addEventListener('webglcontextlost',v=>{v.preventDefault();vu=false;Ho.classList.add('sans3d')});
await(R.compileAsync?.(scene,cam)??0);s.maj(Object.assign(e,{dt:.016}),.016);R.render(scene,cam);Ho.classList.add('avec3d');window.A3={e,s,R,scene,cam};reveille();
}catch(x){console.warn('3D indisponible',x);Ho.classList.add('sans3d')}window.E3P=1;dispatchEvent(new Event('trois'))};
