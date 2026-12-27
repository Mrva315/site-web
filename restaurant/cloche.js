import{T,film,cl,sm,mi,al,ou,pas,suit,tel,calm,tour,tube,boite,M,toile,ombre,photo,V2}from'../commun/film3d.js';
import{dresser}from'./ingredients.js';
import{ombrer}from'../commun/accueil3d.js';
film('#film',{zoomTel:0.86,zoomPc:0.92,fov:27,expo:1,calme:[.08,.32,.6,.95],fondStudio:['#f3e6dc','#c9b0a6','#5a3436','#2a1014','#8a5a50','#a87866'],studio:[[-5,3,3,1.4,7,11,0xffe9d6],[5,2,2,1.2,7,8,0xffd6bd],[0,8,1,7,3,9],[1.5,2,8,1.4,2,5],[0,3,-7,9,3,1.6,0xff9a70],[0,-6,2,6,3,.6]],
async monte({scene,cam,lum,e,R}){
ombrer(R,lum(-3.4,5.6,3,2.2,0xfff0e2),1.6);lum(4,3,-4,1.2,0xff9a6a);
const argent=new T.MeshPhysicalMaterial({color:0xe9e6e2,metalness:1,roughness:.07,envMapIntensity:1.25}),mat=new T.MeshPhysicalMaterial({color:0xcfcac4,metalness:1,roughness:.24}),porc=new T.MeshPhysicalMaterial({color:0xd8cfc4,envMapIntensity:.6,roughness:.22,clearcoat:.9,clearcoatRoughness:.08});
const SG=tel?72:140;
// La table : nappe sombre, dessous-de-plat martelé
const nap=M(new T.CircleGeometry(8,72),new T.MeshPhysicalMaterial({color:0x4a1020,roughness:.85,bumpMap:toile(256,256,(x,w)=>{for(let i=0;i<64;i++)for(let j=0;j<64;j++){x.fillStyle=(i+j)%2?'#999':'#666';x.fillRect(i*4,j*4,4,4)}},{brut:true,rep:[46,46]}),bumpScale:.8,envMapIntensity:.4,transparent:true,alphaMap:toile(256,256,x=>{const d=x.createRadialGradient(128,128,30,128,128,128);d.addColorStop(0,'#fff');d.addColorStop(.45,'#999');d.addColorStop(1,'#000');x.fillStyle=d;x.fillRect(0,0,256,256)},{brut:true})}),0,-.115,0,-Math.PI/2);scene.add(nap);const om=ombre(2.3,.75);om.position.y=-.108;scene.add(om);
const Tb=new T.Group;scene.add(Tb);
const mart=toile(512,512,(x,w)=>{x.fillStyle='#808080';x.fillRect(0,0,w,w);for(let i=0;i<900;i++){const X=al(i,1)*w,Y=al(i,2)*w,r=9+al(i,3)*9,d=x.createRadialGradient(X,Y,0,X,Y,r);d.addColorStop(0,'#5a5a5a');d.addColorStop(1,'#80808000');x.fillStyle=d;x.fillRect(X-r,Y-r,2*r,2*r)}},{brut:true,rep:[8,1]});
Tb.add(M(tour([[0,-.1],[1.42,-.1],[1.47,-.09],[1.48,-.075],[1.46,-.06],[1.4,-.055],[0,-.055]],SG),new T.MeshPhysicalMaterial({color:0xd8b48a,metalness:1,roughness:.24,bumpMap:mart,bumpScale:1.4})));
// L'assiette, et les quatre plats modelés ingrédient par ingrédient
const as=new T.Group;Tb.add(as);const noir=new T.MeshPhysicalMaterial({color:0x1b1b20,roughness:.5,clearcoat:.35}),fai=M(tour([[0,-.05],[.6,-.05],[.64,-.03],[.9,.02],[1.12,.085],[1.16,.1],[1.165,.112],[1.15,.118],[1.1,.108],[.92,.05],[.86,.035],[0,.03]],SG),porc);fai.receiveShadow=true;as.add(fai);
const PL=[];for(let i=0;i<4;i++){const g=dresser(i);g.scale.setScalar(.98);g.visible=false;as.add(g);PL.push(g);await new Promise(r=>setTimeout(r))}
// La cloche
const C=new T.Group;Tb.add(C);{const p=[];for(let i=0;i<=40;i++){const a=i/40*Math.PI/2;p.push([Math.sin(a)*1.24,Math.cos(a)*.98+.09])}const g=tour([...p,[1.29,.085],[1.305,.07],[1.29,.055],[1.23,.06]],SG);const dd=argent.clone();dd.side=2;C.add(M(g,dd),M(tour([[1.225,.13],[1.262,.135],[1.268,.15],[1.255,.165],[1.22,.17]],SG),mat),M(tour([[0,1.32],[.05,1.315],[.085,1.285],[.09,1.245],[.07,1.205],[.035,1.17],[.03,1.13],[.05,1.1],[.13,1.08],[.15,1.065],[0,1.065]],56),argent))}
// Les couverts
const couv=new T.Group;Tb.add(couv);{const ext=(f,d)=>{const s=new T.Shape;f(s);return new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.007,bevelThickness:.008,bevelSegments:4,curveSegments:20})};const man=s=>{s.moveTo(-.022,-.1);s.bezierCurveTo(-.025,-.5,-.052,-.8,-.045,-1.02);s.quadraticCurveTo(0,-1.09,.045,-1.02);s.bezierCurveTo(.052,-.8,.025,-.5,.022,-.1)};
const f=ext(s=>{man(s);s.bezierCurveTo(.03,.05,.1,.06,.1,.2);for(const x of[.1,.033,-.033,-.1]){s.lineTo(x,.52);s.lineTo(x-.024,.52);if(x>-.09)s.lineTo(x-.03,.24),s.lineTo(x-.038,.24)}s.lineTo(-.1,.2);s.bezierCurveTo(-.1,.06,-.03,.05,-.022,-.1)},.012),k=ext(s=>{man(s);s.lineTo(.03,0);s.bezierCurveTo(.075,.2,.07,.6,-.02,.8);s.lineTo(-.03,0)},.01);couv.add(M(f,argent,-1.82,-.09,.2,-Math.PI/2),M(k,argent,1.8,-.09,.2,-Math.PI/2))}
// La vapeur
const NV=tel?14:26,tv=toile(128,128,x=>{const d=x.createRadialGradient(64,64,0,64,64,64);d.addColorStop(0,'#ffffff');d.addColorStop(1,'#ffffff00');x.fillStyle=d;x.fillRect(0,0,128,128)}),VA=Array.from({length:NV},(_,i)=>{const s=new T.Sprite(new T.SpriteMaterial({map:tv,color:0xffe6da,transparent:true,opacity:0,depthWrite:false,rotation:al(i)*6}));scene.add(s);return s});
let mq=-1,k=0,tour0=0,chg=-1,main=0;const NOM=['Saumon croustillant','Jardin complet','Saumon et haricots verts','Salade de la nuit'];
const dit=i=>{const d=document.getElementById('fdit');if(d&&window.PLD)d.textContent=PLD[i]};dit(0);const ong=G.onglets({cible:'#fplat',nom:'Le plat du soir',liste:NOM.map(t=>({t})),change:i=>{dit(i);chg=calm?-1:chg<0?0:chg<.44?chg:.38*(1-cl((chg-.5)/.5));main=i;if(calm)k=i}});
return{tape(){if(e.p>.84)ong.va((main+1)%4,1);else e.vx+=9},maj(e,dt){const p=e.p,pc=e.pc,a=calm?1:ou(cl(e.t/1.3));let q=p<.36?0:p<.5?1:p<.64?2:3;
// La cloche se soulève, redescend, et le plat a changé
let lev=pas(p,[[.14,0],[.28,1],[.33,1],[.365,0],[.42,1],[.47,1],[.505,0],[.56,1],[.61,1],[.645,0],[.72,1]]);if(p>.84){if(chg>=0){chg+=dt/1.5;lev=chg<.4?1-sm(chg,0,.38):sm(chg,.5,1);if(chg>.44)k=main;if(chg>=1)chg=-1}q=k}else{chg=-1;if(p<.7)k=main=3;q=q}
if(p>.7&&p<=.84)q=k;if(p>.84&&ong.k!=main)ong.va(main,0);
PL.forEach((m,i)=>m.visible=i==q);fai.material=q==3?noir:porc;if(q!=mq){mq=q;dit(q)}C.position.set(lev*(pc?.95:.35),lev*2.05+(1-a)*3,-lev*1.15);C.rotation.set(-lev*.85,e.ry*.4,-lev*.45);if(!pc&&lev>.8)C.position.y+=(lev-.8)*5;
couv.children[0].position.z=.2+sm(p,.1,.2)*5;as.rotation.y=e.ry+p*7+e.mx*.2;const f=pc?pas(p,[[0,6.9],[.2,6.8],[.4,6.9],[.72,6.9],[.86,7.1]]):pas(p,[[0,12.5],[.2,12.6],[.72,12.6],[.86,13]]),el=cl(pas(p,[[0,.6],[.18,.72],[.34,.95],[.5,1.12],[.7,1.28],[.86,1.12]])+e.rx*.5-e.my*.05,.55,1.42),az=pas(p,[[0,-.35],[.3,.25],[.6,-.2],[.9,.15]])+e.mx*.12;
const X=pc?pas(p,[[.1,0],[.24,-1.05],[.7,-1.05],[.86,-1.15]]):0,Y=pc?mi(.42,.05,sm(p,.1,.5)):pas(p,[[0,-.5],[.3,-1.0],[.86,-1.2]]);cam.position.set(Math.sin(az)*Math.cos(el)*f,Math.sin(el)*f,Math.cos(az)*Math.cos(el)*f);cam.lookAt(0,0,0);cam.translateX(X);cam.translateY(Y);
const vp=sm(lev,.25,.8)*(calm?0:1);VA.forEach((s,i)=>{const t=(e.t*.16+al(i,1))%1,an=al(i,2)*6.28,r=al(i,3)*.65;s.position.set(Math.cos(an)*r+Math.sin(e.t*.8+i)*.12*t,.2+t*1.9,Math.sin(an)*r);s.scale.setScalar(.35+t*1.05);s.material.opacity=vp*Math.sin(t*Math.PI)*.085*(1-sm(p,.6,.72)*.6)})}}}});
