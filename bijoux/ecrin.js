// Les trois bijoux de la vitrine, photographiés sous tous les angles
import{piece,cl,sm,mi,io,suit,calm}from'../commun/piece.js';
const K=[1,1.02,1.15],X=[0,1,1],tx=document.querySelector('.vit .tx'),NB=36;let vu=0,seul=0;
piece({cv:'#c3',hote:'#vit',base:'img/tour/',avance:()=>{const r=document.querySelector('#plo').getBoundingClientRect();return -r.top/innerHeight},dessine(x,e,dt){e.bouge??=()=>window.BIJ.stop();const{W,H}=e,pc=e.pc||W>H,b=window.BIJ,at=Math.max(0,b.at),z=b.z||0,s=!pc;if(z>=1&&b.cache)return false;if(at!=vu){vu=at;e.ry=e.vx=0}
const zo=s?tx.offsetTop:0,bas=s?Math.min(W*.4,Math.max(zo,H*.3)*.4):Math.min(W*.2,H*.385),u=bas/1.32,cx=mi(s?W*.5:W*.68,W*.5,sm(z,.2,.9)),cy=s?zo*(at?.5:.55)+4:H*.5;let actif=false;
for(const i of[0,1,2]){const ac=i==at,but=ac?0:i<at?-1:1,d=but-X[i];X[i]=Math.abs(d)<.003?but:X[i]+d*(calm?1:suit(dt,ac?5:6));if(d)actif=true;if(Math.abs(X[i])>.96)continue;
const a=e.ry+e.p*1.6+(i?0:z*1.2),n=((Math.round(a/6.28318*NB)%NB)+NB)%NB,k=io(z),t=3.05*u*K[i]*(i?1:mi(1,Math.hypot(W,H)/bas*1.15,k*k)),g=e.img(`${i}-${String(n).padStart(2,'0')}`)||e.img(`${i}-00`);for(const q of[1,-1,2,-2])e.img(`${i}-${String((n+q+NB)%NB).padStart(2,'0')}`);if(!g)continue;x.globalAlpha=i?1:1-sm(z,.55,.98);x.drawImage(g,cx+X[i]*W*.9-t/2,cy+(i?0:t*.31*sm(z,0,.7))-t/2,t,t);x.globalAlpha=1}return actif}});
