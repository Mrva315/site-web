// La barre dans la vraie salle : les disques glissent, la barre plie, puis chacun la charge
import{realite,cl,suit,calm}from'../commun/realite.js';
const P=[[25,'#d3170f','#fff'],[20,'#1b49c7','#fff'],[15,'#f1b90c','#161616'],[10,'#17803c','#fff'],[5,'#efefec','#161616']],EP=[.17,.145,.125,.1,.07],AUTO=[0,1,2],REF=.6,S5=G.garde('charge',null);
const aff=document.getElementById('fkg'),mes=document.getElementById('fms'),AXE=await fetch('img/film/axe.json').then(r=>r.json()).catch(()=>null);let mien=S5.v||[...AUTO],pile=[],xl=null,vb=0,cour=0;
const dit=()=>{const kg=20+mien.reduce((a,k)=>a+P[k][0]*2,0);aff.innerHTML=`<b>${kg}</b> kg sur la barre`};
const ajoute=k=>{if(mien.reduce((a,b)=>a+EP[b]+.008,0)+EP[k]>1.02){mes.textContent='La barre est pleine.';return}mien=[...mien,k];S5.v=mien;mes.textContent='';dit()};
document.getElementById('fdi').innerHTML=P.map((d,i)=>`<button type="button" style="--c:${d[1]};--t:${d[2]}" aria-label="Ajouter deux disques de ${d[0]} kg"><b>${d[0]}</b></button>`).join('');[...document.getElementById('fdi').children].forEach((b,i)=>b.onclick=()=>ajoute(i));
G.tenir({cible:'#fvi',texte:'Décharger la barre',fait:()=>{mien=[];S5.v=null;mes.textContent='';dit()}});dit();
const LISTE=['vide','tige','v0','v1',...P.flatMap((_,k)=>[`d${k}0`,`d${k}1`])];
realite('#film',{n:50,mil:1,ouv:14,vol:["sport-0", "sport-1", "sport-2"],nb:8,calme:[.02,.3,.55,.97],tons:[[0,'#34343a','#0c0c0d','#ffffff','#e3261b'],[.12,'#34343a','#0c0c0d','#ffffff','#e3261b'],[.22,'#8f150c','#1c0504','#ffffff','#ffffff'],[.42,'#8f150c','#1c0504','#ffffff','#ffffff'],[.52,'#3a3a40','#101012','#ffffff','#ffffff'],[1,'#3a3a40','#0c0c0d','#ffffff','#ffffff']],fins:LISTE,
monte(e){e.vise='vide';e.S.querySelector('canvas').addEventListener('click',()=>{if(e.p>.84&&mien.length)vb=.9})},
maj(e,dt){
// Chaque disque glisse jusqu'à sa place, celui qu'on retire repart
for(let i=0;i<Math.max(mien.length,pile.length);i++){if(pile[i]&&pile[i].k!==mien[i])pile[i].part=true;if(mien[i]!=null&&!pile[i])pile[i]={k:mien[i],x:calm||e.p<.8?0:3.2}}
let ch=.07;for(const q of pile){const l=EP[q.k];q.x+=((q.part?3.6:0)-q.x)*(calm?1:suit(dt,q.part?7:6.5));if(!q.part&&q.x<.002)q.x=0;q.b=ch+l/2;if(!q.part)ch+=l+.008}pile=pile.filter(q=>!q.part||q.x<3.3);xl=xl==null||calm?ch:xl+(ch-xl)*suit(dt,8);if(Math.abs(ch-xl)<.001)xl=ch;
cour+=((vb*40-cour*160)*dt);vb*=Math.exp(-dt*5);e.actif=e.p>.86&&(vb>.01||pile.some(q=>q.x||q.part));e.cle=e.p>.86?pile.map(q=>q.k+':'+q.x.toFixed(3)).join()+xl.toFixed(3)+(vb>.01?e.t:''):''},
calque(x,e,ox,oy,w,h){const A=AXE?.[e.pc?'l':'p'];if(!A||!pile)return;const pt=(j,u)=>{const[a,b]=A.axe[j],W=a[2]+b[2]*u;return[ox+(a[0]+b[0]*u)/W*w,oy+(a[1]+b[1]*u)/W*h,W]},sec=vb>.01?Math.sin(e.t*38)*vb*h*.004:0;
const pose=(n,j,u,ref=REF)=>{const i=e.img(n),c=A.coupe[n];if(!i||!c)return;const r=pt(j,ref),q=pt(j,u),s=r[2]/q[2];x.drawImage(i,q[0]+(ox+c[0]*w-r[0])*s,q[1]+(oy+c[1]*h-r[1])*s+sec,c[2]*w*s,c[3]*h*s)};
const tige=(a,b)=>{const i=e.img('tige'),c=A.coupe.tige;if(!i)return;x.save();x.beginPath();x.rect(Math.min(a,b),oy,Math.abs(b-a),h);x.clip();x.drawImage(i,ox+c[0]*w,oy+c[1]*h+sec,c[2]*w,c[3]*h);x.restore()};
const loin=A.axe[0][0][2]+A.axe[0][1][2]>A.axe[1][0][2]+A.axe[1][1][2]?0:1,pres=1-loin,L=[...pile].sort((a,b)=>(a.b+a.x)-(b.b+b.x));
pose('v'+loin,loin,xl+.06);[...L].reverse().forEach(q=>pose(`d${q.k}${loin}`,loin,q.b+q.x));const m=pt(loin,.06)[0],bout=pt(pres,1.6)[0];tige(m,bout);
L.forEach(q=>pose(`d${q.k}${pres}`,pres,q.b+q.x));const f=L.filter(q=>q.x<.6),u=f.length?Math.max(...f.map(q=>q.b+q.x+EP[q.k]/2+.006)):.06;tige(pt(pres,u)[0],bout);pose('v'+pres,pres,xl+.06);tige(pt(pres,xl+.1)[0],bout)}});
