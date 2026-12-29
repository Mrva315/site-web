// Cinq soins : chaque flacon glisse avec sa couleur et son mot géant
import{realite,cl,sm,io}from'../commun/realite.js';
const P=window.SOINS,C0=i=>.05+i*.225,roue=p=>{let c=0;for(let i=1;i<P.length;i++)c+=io(cl((p-C0(i-1)-.06)/.105));return c};window.SOIN_P=C0;let act=0,ong;
realite('#film',{n:50,ouv:14,noms:[[.02,.12,.72,.62,.5,.36,'Tube souple'],[.25,.34,.72,.40,.5,.30,'Couvercle doré'],[.47,.57,.72,.20,.5,.13,'Pompe dorée'],[.70,.80,.72,.45,.5,.30,'Flacon en verre'],[.92,1,.72,.25,.5,.18,'Bouchon doré']],foyer:[66,46],calme:P.map((_,i)=>C0(i)),tons:P.flatMap((s,i)=>[[C0(i)-(i?.045:.05),...s.tons],[C0(i)+.06,...s.tons]]),
monte(){ong=G.onglets({cible:'#fsoins',nom:'Les soins',liste:P.map(s=>({t:s.nom})),change:i=>window.allerSoin(i)})},
maj(e){const i=Math.round(roue(e.p));if(i!=act){act=i;ong.va(i,0)}e.S.querySelector('canvas').style.visibility=window.CHUTE_V>0?'hidden':''}});
