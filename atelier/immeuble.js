// Du terrain vide au salon : l'immeuble sort de terre, la caméra monte, la baie s'ouvre, on entre.
import{T,film,cl,sm,mi,al,ou,io,pas,suit,tel,calm,boite,M,toile,police}from'../commun/film3d.js';
film('#film',{fov:34,expo:1.08,halo:1.2,foyer:[50,58],calme:[.02,.36,.62,.95],fondStudio:0x6f7f98,
tons:[[0,'#ffffff','#a9c6ff','#0f1b2d','#1f4bff'],[.33,'#cfe0ff','#5f8dff','#0b1424','#0f2fb8'],[.37,'#a9c4ff','#3d68e6','#ffffff','#ffffff'],[.44,'#5b83ff','#132a86','#ffffff','#ffffff'],[.62,'#2a49c4','#0b1430','#ffffff','#ffffff'],[1,'#1a2a55','#0b1430','#ffffff','#ffffff']],
tourne(a,b,e){e.ry+=a},
async monte({scene,cam,lum,e,S}){const ph=S.querySelector('.f3p'),ET=9,CI=6,L=4.6,P=3.6;
const so=lum(9,10,12,2.6,0xffe2bd);lum(-8,6,4,.8,0xcfe0ff);scene.fog=new T.Fog(0xa9c6ff,30,74);
const bl=new T.MeshStandardMaterial({color:0xf4f6fa,roughness:.75}),bo=new T.MeshStandardMaterial({color:0xb27a48,roughness:.6}),nr=new T.MeshStandardMaterial({color:0x1b2436,roughness:.5,metalness:.4}),ver=new T.MeshPhysicalMaterial({color:0xbcd3ff,roughness:.05,metalness:0,transparent:true,opacity:.24,envMapIntensity:1.8,depthWrite:false});
// Des façades vitrées : les fenêtres s'allument quand la nuit tombe
const fac=(g,n,l)=>{const j=toile(512,256*l,(x,w,h)=>{x.fillStyle='#e9eef7';x.fillRect(0,0,w,h);for(let y=0;y<l;y++)for(let i=0;i<n;i++){x.fillStyle=al(i+y*9,g)>.5?'#6d8cc4':'#4c6aa6';x.fillRect((i+.1)*w/n,(y+.14)*h/l,w/n*.8,h/l*.74)}}),s=toile(512,256*l,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);for(let y=0;y<l;y++)for(let i=0;i<n;i++)if(al(i+y*9,g+3)>.42){x.fillStyle=al(i+y*5,g+6)>.5?'#ffce8a':'#ffb765';x.fillRect((i+.1)*w/n,(y+.14)*h/l,w/n*.8,h/l*.74)}});return new T.MeshStandardMaterial({map:j,emissiveMap:s,emissive:0xffffff,emissiveIntensity:0,roughness:.35})};
const FV=[0,1,2].map(i=>fac(i,7,1)),NV=fac(9,5,6);
// L'immeuble, étage par étage
const dal=boite(L+.6,P+.6,.13,.05);dal.rotateX(-Math.PI/2);const coe=new T.BoxGeometry(L,.87,P-.8),gc=new T.PlaneGeometry(L+.3,.34),mb=new T.BoxGeometry(.1,.87,.9),im=new T.Group;scene.add(im);const EE=[];
for(let i=0;i<=ET;i++){const g=new T.Group;g.add(M(dal,bl,0,0,0));if(i<ET){if(i!=CI)g.add(M(coe,FV[i%3],0,.5,-.4));g.add(M(gc,ver,0,.27,P/2+.2));for(const x of[-L/2,L/2])g.add(M(mb,bl,x,.5,P/2-.38));const d=((i*3)%5-2)*.7;if(i!=CI)g.add(M(new T.BoxGeometry(.9,.87,.05),bo,d,.5,P/2-.02))}else{g.add(M(new T.BoxGeometry(2.2,.5,1.6),bl,-.8,.3,-.5));g.add(M(new T.BoxGeometry(1.3,.05,1),new T.MeshStandardMaterial({color:0x2f6bff,roughness:.1,emissive:0x1f4bff,emissiveIntensity:.3}),1.2,.1,.4))}im.add(g);EE.push(g)}
// L'appartement où l'on entre
const ap=new T.Group;EE[CI].add(ap);ap.position.set(0,.065,0);const chaud=new T.MeshStandardMaterial({color:0xfff3e2,roughness:.9}),sol=new T.MeshStandardMaterial({map:toile(512,512,(x,w)=>{for(let i=0;i<16;i++){x.fillStyle=`hsl(28 ${36+al(i)*10}% ${46+al(i,1)*12}%)`;x.fillRect(0,i*w/16,w,w/16-1)}}),roughness:.55}),ti=c=>new T.MeshStandardMaterial({color:c,roughness:.9});
const B=(w,h,d,m,x,y,z,r=.03)=>{const o=M(boite(w,h,d,Math.min(r,w*.4,h*.4),2),m,x,y,z);ap.add(o);return o};
ap.add(M(new T.PlaneGeometry(L,P-.1),sol,0,.01,-.05,-Math.PI/2),M(new T.PlaneGeometry(L,P),chaud,0,.86,0,Math.PI/2),M(new T.PlaneGeometry(L,.87),chaud,0,.43,-P/2+.02),M(new T.PlaneGeometry(P,.87),bo,-L/2+.06,.43,0,0,Math.PI/2),M(new T.PlaneGeometry(P,.87),chaud,L/2-.06,.43,0,0,-Math.PI/2));
const can=ti(0xf1ece4),cou=ti(0x1f4bff);B(1.7,.13,.55,can,-.5,.13,-.95,.05);B(1.7,.26,.14,can,-.5,.27,-1.2,.06);B(.16,.22,.55,can,-1.4,.19,-.95,.06);B(.16,.22,.55,can,.4,.19,-.95,.06);B(.3,.17,.1,cou,-1.05,.28,-1.06,.04);B(.3,.17,.1,ti(0xffce8a),.02,.28,-1.06,.04);
ap.add(M(new T.CircleGeometry(.95,40),ti(0xdfe6f4),-.4,.016,-.45,-Math.PI/2));B(.7,.03,.36,bo,-.45,.15,-.4);for(const x of[-.72,-.18])B(.03,.13,.3,nr,x,.07,-.4,.01);
B(1.1,.62,.08,ti(0x1f4bff),-.5,.6,-P/2+.07,.01).scale.setScalar(.6);B(.9,.72,.24,bo,1.55,.37,-1.5);for(const y of[.25,.42,.6])B(.8,.02,.2,bl,1.55,y,-1.37,.008);
const lam=new T.Mesh(new T.SphereGeometry(.13,24,16),new T.MeshStandardMaterial({color:0xfff0d6,emissive:0xffc680,emissiveIntensity:1.6}));lam.position.set(.85,.52,-1.1);ap.add(lam);B(.02,.42,.02,nr,.85,.22,-1.1,.005);const po=new T.PointLight(0xffc88a,0,5,1.4);po.position.set(.3,.7,.1);ap.add(po);
// La baie coulissante
const PO=[-1,1].map(s=>{const g=new T.Group;g.add(M(new T.PlaneGeometry(L/2-.08,.82),ver));for(const[w,h,x,y]of[[.035,.84,-L/4+.05,0],[.035,.84,L/4-.05,0],[L/2-.06,.035,0,.41],[L/2-.06,.035,0,-.41]])g.add(M(new T.BoxGeometry(w,h,.04),nr,x,y,0));ap.add(g);g.position.set(s*L/4,.43,P/2-.82+(s>0?.05:0));return g});
// Le quartier et les arbres
const NI=46,vi=new T.InstancedMesh(new T.BoxGeometry(1,1,1),NV,NI),o=new T.Object3D,VI=Array.from({length:NI},(_,i)=>{const a=i/NI*6.283+al(i)*.12,r=13+al(i,1)*24;return{x:Math.cos(a)*r,z:Math.sin(a)*r-(Math.sin(a)>.2?0:4),w:2+al(i,2)*2.4,h:1.2+al(i,3)*5.4,d:al(i,4)}}).map(v=>v.z>7&&Math.abs(v.x)<13?{...v,x:v.x+(v.x<0?-14:14)}:v);scene.add(vi);
const NA=tel?60:110,ar=new T.InstancedMesh(new T.IcosahedronGeometry(.5,1),new T.MeshStandardMaterial({color:0x4f8a63,roughness:.95,flatShading:true}),NA);for(let i=0;i<NA;i++){const a=al(i,7)*6.283,r=4.6+al(i,8)*20,s=.6+al(i,9)*1.1;o.position.set(Math.cos(a)*r,s*.42,Math.sin(a)*r);o.scale.set(s,s*1.15,s);o.updateMatrix();ar.setMatrixAt(i,o.matrix)}scene.add(ar);
const te=new T.Mesh(new T.CircleGeometry(46,72),new T.MeshStandardMaterial({map:toile(1024,1024,(x,w)=>{const d=x.createRadialGradient(w/2,w/2,0,w/2,w/2,w/2);d.addColorStop(0,'#dfe8e0');d.addColorStop(1,'#c7d6ea');x.fillStyle=d;x.fillRect(0,0,w,w);x.strokeStyle='#f7f9ff';x.lineWidth=17;for(const k of[330,512+175]){x.beginPath();x.moveTo(k,0);x.lineTo(k,w);x.moveTo(0,k);x.lineTo(w,k);x.stroke()}x.strokeStyle='#1f4bff';x.lineWidth=2.5;x.setLineDash([9,7]);x.strokeRect(w/2-58,w/2-48,116,96)}),alphaMap:toile(256,256,(x,w)=>{const d=x.createRadialGradient(128,128,40,128,128,128);d.addColorStop(0,'#fff');d.addColorStop(1,'#000');x.fillStyle=d;x.fillRect(0,0,w,w)},{brut:1}),transparent:true,roughness:1}));te.rotation.x=-Math.PI/2;te.position.y=-.02;scene.add(te);
const oe=new T.Vector3,vis=new T.Vector3,yC=CI+.5;
return{maj(e,dt){const p=e.p,pc=e.pc,nu=sm(p,.3,.5);scene.fog.color.copy(e.bord);
EE.forEach((g,i)=>{const t=calm&&p>.1?1:ou(cl((p-.05-i*.022)/.09));g.visible=t>.001;g.position.y=i-(1-t)*1.6;g.scale.set(mi(.7,1,t),Math.max(.001,t),mi(.7,1,t))});
for(let i=0;i<NI;i++){const v=VI[i],t=ou(cl((p-.02-v.d*.14)/.14)),h=Math.max(.001,v.h*t);o.rotation.set(0,0,0);o.position.set(v.x,h/2-.02,v.z);o.scale.set(v.w,h,v.w);o.updateMatrix();vi.setMatrixAt(i,o.matrix)}vi.instanceMatrix.needsUpdate=true;
for(const m of[...FV,NV]){m.emissiveIntensity=nu*1.5;m.color.setScalar(1-nu*.62)}scene.environmentIntensity=mi(1,.38,nu);so.intensity=mi(2.8,.35,nu);po.intensity=nu*3.2;
const ouv=io(cl((p-.6)/.09));PO.forEach((g,i)=>g.position.x=(i?1:-1)*(L/4+ouv*(L/2-.5)));
const a=pas(p,[[0,-.35],[.3,.42],[.46,.62],[.6,0]])+e.ry*(1-sm(p,.5,.6))+e.mx*.06,k=pc?1:1.5,d=pas(p,[[0,21*k],[.3,17*k],[.46,11.5*k],[.6,pc?4.6:6],[.69,pc?3.3:3.9],[.84,1.05]]),y=pas(p,[[0,1.6],[.3,5],[.46,8.4],[.6,yC+.12],[.84,yC+.02]]),ly=pas(p,[[0,pc?4.2:5.2],[.3,4.6],[.46,5.6],[.6,yC-.02],[.84,yC-.06]]);
oe.set(Math.sin(a)*d,y-e.my*.15*(1-sm(p,.6,.7)),Math.cos(a)*d);cam.position.copy(oe);vis.set(e.mx*.05,ly,mi(0,-1.2,sm(p,.5,.7)));cam.lookAt(vis);
// La vraie photo prend le relais du dessin
const f=sm(p,.79,.86);ph.style.opacity=f;ph.style.transform=`scale(${(1.22-.22*sm(p,.79,1)).toFixed(4)}) translateX(${(-e.mx*.8).toFixed(2)}%)`}}}});
