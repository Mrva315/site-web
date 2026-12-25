// Le couloir du shop : la même pièce en volume sur ordinateur et sur téléphone, on y avance en faisant défiler
import{T,accueil,cl,sm,al,tel,calm,toile}from'../commun/accueil3d.js';
const PH=[['chapeau','coupe'],['tondeuse','noir'],['degrade','produits'],['fauteuil','couloir'],['coupe','tondeuse']],MO=['Coupe','Barbe','Rasage'];
accueil({cv:'#c3',hote:'#cs',section:'#cor',sansEntree:true,fov:50,dist:10,force:()=>window.COR.q,
async monte({scene,cam,e}){const ch=new T.TextureLoader,img=n=>new Promise(r=>ch.load(tel?`img/${n}-800.webp`:`img/${n}.webp`,t=>{t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;r(t)},undefined,()=>r(null)));
const plat=(o={})=>new T.MeshBasicMaterial({toneMapped:false,...o}),G=new T.Group;scene.add(G);
const mur=toile(1024,1024,(x,w,h)=>{x.fillStyle='#16308a';x.fillRect(0,0,w,h);const v=x.createLinearGradient(0,0,0,h);v.addColorStop(0,'#060c2699');v.addColorStop(.25,'#060c2600');v.addColorStop(.8,'#060c2600');v.addColorStop(1,'#060c2666');x.fillStyle=v;x.fillRect(0,0,w,h);const y=h*.87,c=['#d8232f','#fff','#0e1f63','#fff'];for(let i=0;i<40;i++){x.fillStyle=c[i%4];x.fillRect(i*w/40,y,w/40+1,h-y)}x.fillStyle='#fff';x.fillRect(0,y-10,w,10);const g=x.createLinearGradient(0,0,w,0);g.addColorStop(0,'#060c2680');g.addColorStop(.3,'#060c2600');g.addColorStop(.7,'#060c2600');g.addColorStop(1,'#060c2680');x.fillStyle=g;x.fillRect(0,0,w,h)});mur.anisotropy=8;
const dalle=toile(512,512,(x,w)=>{for(let j=0;j<2;j++)for(let i=0;i<2;i++){const n=(i+j)%2;x.fillStyle=n?'#11183a':'#f4f5f8';x.fillRect(i*w/2,j*w/2,w/2,w/2);for(let k=0;k<26;k++){x.strokeStyle=n?'#ffffff14':'#8a93b026';x.lineWidth=1+al(k,i+j*2)*2;x.beginPath();const a=i*w/2+al(k,3)*w/2,b=j*w/2+al(k,4)*w/2;x.moveTo(a,b);x.lineTo(Math.min((i+1)*w/2,a+al(k,5)*60),Math.min((j+1)*w/2,b+al(k,6)*60));x.stroke()}}});dalle.wrapS=dalle.wrapT=T.RepeatWrapping;dalle.anisotropy=8;
const halo=toile(256,256,(x,w)=>{const g=x.createRadialGradient(w/2,w/2,4,w/2,w/2,w/2);g.addColorStop(0,'#fff6dccc');g.addColorStop(.3,'#fff0c455');g.addColorStop(1,'#fff0c400');x.fillStyle=g;x.fillRect(0,0,w,w)});
await document.fonts?.load('700 90px "Oleo Script"','Coupe').catch(()=>{});
const mots=MO.map(m=>{const t=toile(1024,384,(x,w,h)=>{x.font='700 250px "Oleo Script",cursive';x.textAlign='center';x.textBaseline='middle';const l=x.measureText(m).width;if(l>w*.94)x.font=`700 ${250*w*.94/l}px "Oleo Script",cursive`;x.fillStyle='#d8232f';x.fillText(m,w/2,h/2+13);x.fillStyle='#fff';x.fillText(m,w/2,h/2)});return plat({map:t,transparent:true,depthWrite:false})});
const TX={};await Promise.all([...new Set(PH.flat()),'salle'].map(async n=>TX[n]=await img(n)));
// Une photo recadrée pour remplir son cadre sans se déformer
const couvre=(t,r)=>{const q=t.clone(),a=t.image.width/t.image.height;if(a>r){q.repeat.set(r/a,1);q.offset.x=(1-r/a)/2}else{q.repeat.set(1,a/r);q.offset.y=(1-a/r)/2}q.needsUpdate=true;return q};
let S=null,w=[];const bati=()=>{const W=e.W,H=e.H,u=1/H,P=Math.max(W*.62,H*.75)*u,X=Math.max(W*.36,H*.34)*u,Y=H*.42*u,D=Math.max(W*.52,H*.62)*u,n=PH.length,L=D*(n+1);G.traverse(m=>{m.geometry?.dispose()});G.clear();w=[];
const pose=(g,geo,mat,x,y,z,ry=0,rx=0)=>{const m=new T.Mesh(geo,mat);m.position.set(x,y,z);m.rotation.set(rx,ry,0);g.add(m);return m},piece=new T.Group,mm=plat({map:mur}),bl=plat({color:0xffffff}),om=plat({color:0xb9bfd6});
for(let i=-1;i<n;i++)[-1,1].forEach((d,k)=>{const z=-(i+.5)*D;pose(piece,new T.PlaneGeometry(D,Y*2),mm,d*X,0,z,-d*Math.PI/2);if(i<0)return;const lw=D*.76,lh=Y*1.32,y=Y*.1,b=.022;pose(piece,new T.BoxGeometry(.03,lh+b*2,lw+b*2),[bl,bl,om,om,om,om],d*(X-.015),y,z);const t=TX[PH[i][k]];if(t)pose(piece,new T.PlaneGeometry(lw,lh),plat({map:couvre(t,lw/lh),color:0xe9ebf5}),d*(X-.032),y,z,-d*Math.PI/2)});
pose(piece,new T.PlaneGeometry(X*2,L),plat({color:0x0b1338}),0,Y,-L/2+D,0,Math.PI/2);
for(let i=0;i<=n;i++){const z=D-(i+.5)*D;pose(piece,new T.BoxGeometry(X*.3,.02,D*.32),plat({color:0xfff6dc}),0,Y-.01,z);pose(piece,new T.PlaneGeometry(X*1.5,D*.95),plat({map:halo,transparent:true,depthWrite:false,blending:T.AdditiveBlending}),0,Y-.022,z,0,Math.PI/2)}
if(TX.salle)pose(piece,new T.PlaneGeometry(X*2,Y*2),plat({map:couvre(TX.salle,X/Y)}),0,0,-n*D);
G.add(piece);
// Le reflet dans le sol ciré : la pièce à l'envers, sous un carrelage translucide
const re=piece.clone();re.scale.y=-1;re.position.y=-Y*2;G.add(re);
const da=dalle.clone();da.repeat.set(4,L/(X*.5));da.needsUpdate=true;pose(G,new T.PlaneGeometry(X*2,L),plat({map:da,transparent:true,opacity:.84,depthWrite:false}),0,-Y,-L/2+D,0,-Math.PI/2).renderOrder=1;
mots.forEach((m,i)=>{const o=pose(G,new T.PlaneGeometry(X*1.75,X*.656),m,0,Y*.12,-(i*1.35+1.05)*D);o.renderOrder=3;w.push(o)});
cam.fov=2*Math.atan(.5/P)*57.29578;cam.near=.01;cam.far=40;cam.aspect=W/H;cam.updateProjectionMatrix();S={D,P,X,end:n*D+P-P*Math.min(X*2*H/W,Y*2)*.99}};
bati();
return{taille(){if(S)bati()},maj(e){const{D,P,X,end}=S,q0=window.COR.q||0,p=cl((q0-.075)/.925),x=sm(p,.02,.94),u=cl((p-.02)/.94),z=(x*.45+(1-Math.pow(1-u,1.9))*.55)*end,l=(1-sm(p,.6,.92))*(calm?0:1),v=Math.sin(z/D*1.7)*sm(p,.05,.2);
cam.position.set((e.mx*.12+v*.09)*X*l,(Math.sin(z/D*6.28)*.006-e.my*.02)*l,P-z);cam.rotation.set(0,(-e.mx*.05-v*.03)*l,0);
w.forEach((m,i)=>{const d=(i*1.35+1.05)*D-z,o=cl((D*.98-d)/(D*.28))*cl((d+P*.12)/(P*.22))*(i?1:sm(p,.08,.13));m.material.opacity=o;m.visible=o>.003})}}}});
