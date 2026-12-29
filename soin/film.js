// Cinq soins : chaque flacon glisse avec sa couleur et son mot géant
import{realite,cl,sm,io}from'../commun/realite.js';
const P=window.SOINS,C0=i=>.05+i*.225,roue=p=>{let c=0;for(let i=1;i<P.length;i++)c+=io(cl((p-C0(i-1)-.06)/.105));return c};window.SOIN_P=C0;let act=0,ong;
realite('#film',{n:50,opaque:1,lieu:1,foyer:[66,46],calme:P.map((_,i)=>C0(i)),tons:P.flatMap((s,i)=>[[C0(i)-(i?.045:.05),...s.tons],[C0(i)+.06,...s.tons]]),
monte(){ong=G.onglets({cible:'#fsoins',nom:'Les soins',liste:P.map(s=>({t:s.nom})),change:i=>window.allerSoin(i)})},
mot(m,e){const c=roue(e.p),i=Math.round(c),d=Math.abs(c-i);if(m.k!==i){m.k=i;m.textContent=P[i].mot;e.refaire()}m.style.opacity=1-sm(d,.08,.42);m.style.transform=`translateX(${((i-c)*34+e.mx*-1.4).toFixed(2)}vw)`},
maj(e){const i=Math.round(roue(e.p));if(i!=act){act=i;ong.va(i,0)}e.S.querySelector('canvas').style.visibility=window.CHUTE_V>0?'hidden':''}});
