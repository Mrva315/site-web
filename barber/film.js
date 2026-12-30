// Le vrai shop : le fauteuil tourne, s'allonge, puis chacun choisit le sien
import{realite}from'../commun/realite.js';
const T=[['#3458cf','#0b1230','#ffffff','#ffffff'],['#3458cf','#0b1230','#ffffff','#ffffff'],['#3458cf','#0b1230','#ffffff','#ffffff']];
realite('#film',{n:50,mil:1,ouv:14,vol:["barber-0", "barber-1", "barber-2"],nb:8,calme:[.02,.34,.56,.96],tons:[[0,'#3458cf','#0b1230','#ffffff','#d8232f'],[.18,'#3458cf','#0b1230','#ffffff','#d8232f'],[.28,'#a81f2a','#2c060b','#ffffff','#ffffff'],[.42,'#a81f2a','#2c060b','#ffffff','#ffffff'],[.52,'#3458cf','#0b1230','#ffffff','#ffffff'],[1,'#3458cf','#0b1230','#ffffff','#ffffff']],fins:['s0','s1','s2'],
monte(e){let k=1;e.vise='s1';const ong=G.onglets({cible:'#fsoin',nom:'Le soin',liste:[{t:'Coupe'},{t:'Barbe'},{t:'Rasage'}],actif:1,change:i=>{k=i;e.vise='s'+i;e.teinte=T[i]}});e.S.choix=i=>ong.va(i,1);
// Toucher un fauteuil le choisit
e.S.querySelector('canvas').addEventListener('click',v=>{if(e.p<.7)return;const x=v.clientX/e.W,i=e.pc?(x<.47?0:x<.68?1:2):x<.33?Math.max(0,k-1):x>.67?Math.min(2,k+1):k;if(i!=k)ong.va(i,1)})}});
