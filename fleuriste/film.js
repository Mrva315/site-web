// La rose, filmée dans l'atelier : elle s'ouvre, puis chacun choisit sa couleur
import{realite,calm}from'../commun/realite.js';
const T=[['#2f7463','#0f2622','#ffffff','#ffb39a'],['#2f7463','#0f2622','#ffffff','#ffb39a'],['#2f7463','#0f2622','#ffffff','#ffb39a'],['#2f7463','#0f2622','#ffffff','#ffb39a']],PH=[0,1,2,3,4,5];
realite('#film',{n:50,mil:1,ouv:14,vol:["fleuriste-0", "fleuriste-1", "fleuriste-2"],calme:[.02,.36,.62,.95],tons:[[0,'#2f7463','#0f2622','#ffffff','#ffb39a'],[.5,'#2f7463','#14302a','#ffffff','#ffb39a'],[.58,'#7a4a2c','#2a1710','#ffffff','#ffffff'],[.72,'#7a4a2c','#2a1710','#ffffff','#ffffff'],[.86,'#2f7463','#0f2622','#ffffff','#ffb39a']],fins:['c0','c1','c2','c3',...[0,1,2,3].flatMap(c=>PH.map(n=>`c${c}${n}`))],
monte(e){let c=0,ferme=false,tour=0;e.vise='c0';const joue=async l=>{const t=++tour;e.vif=26;for(const k of l){for(let i=0;i<60&&!e.img(k);i++)await new Promise(r=>setTimeout(r,30));if(t!=tour)return;e.vise=k;e.reveille?.();await new Promise(r=>setTimeout(r,calm?0:120))}if(t==tour)setTimeout(()=>{if(t==tour)e.vif=0},300)};
G.onglets({cible:'#frose',nom:'La couleur',liste:['Rouge','Rose','Pêche','Ivoire'].map(t=>({t})),change:i=>{c=i;e.teinte=T[i];if(e.p>.84&&!calm){ferme=false;joue([...PH.slice(1).map(n=>`c${i}${n}`),'c'+i])}else{tour++;ferme=false;e.vise='c'+i}}});
// Toucher la rose la referme, puis la rouvre
const C=e.S.querySelector('canvas');C.style.cursor='pointer';C.addEventListener('click',()=>{if(e.p<.84)return;ferme=!ferme;const l=PH.map(n=>`c${c}${n}`);joue(ferme?[...l].reverse():[...l.slice(1),'c'+c])})}});
