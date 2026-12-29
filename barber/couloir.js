// Le couloir du shop, image par image : on avance en faisant défiler, les vraies photos sont aux murs
import{realite}from'../commun/realite.js';
document.querySelector('#cs').classList.add('avec3d');window.E3P=1;
realite('#cor',{n:40,st:'#cs',toile:'#c3',dossier:'img/couloir/',prog:()=>window.COR.q,calme:[0,.35,.7,1]});
