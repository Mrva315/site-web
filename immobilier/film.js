// Le chantier filmé du terrain vide au salon, puis les couleurs qui suivent la lumière du jour
import{realite,sm}from'../commun/realite.js';
realite('#film',{n:50,opaque:1,calme:[0,.3,.56,.96],tons:[[0,'#7fb0e0','#2a5590','#ffffff','#ffffff'],[.3,'#7fb0e0','#1f4a86','#ffffff','#ffffff'],[.46,'#8a6a5a','#2b2f4c','#ffffff','#ffe0c0'],[.66,'#3a2a24','#141a2c','#ffffff','#ffcf9a'],[1,'#5a4030','#1b1713','#ffffff','#ffcf9a']],zoom:e=>1.012,mot(m,e){m.style.opacity=1-sm(e.p,.05,.13);m.style.transform=`translateY(${(-sm(e.p,0,.13)*6).toFixed(2)}vh)`}});
