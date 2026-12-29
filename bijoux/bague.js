import{T,film,cl,sm,mi,al,ou,pas,suit,tel,calm,tour,tube,M,toile,V2}from'../commun/film3d.js';
import{PIE,TE,decor,eauDe,metal,petitDe,faireBague}from'./pierre.js';
film('#film',{halo:.9,tons:[[0,'#ffffff','#d9c0ec','#2b1236','#8b2f83'],[.16,'#ffffff','#d9c0ec','#2b1236','#8b2f83'],[.27,'#fff0e8','#e6a98c','#2b1236','#8b2f83'],[.44,'#fff0e8','#e6a98c','#2b1236','#8b2f83'],[.55,'#7b3a9c','#1c0a26','#ffffff','#ffffff'],[.79,'#7b3a9c','#1c0a26','#ffffff','#ffffff'],[.88,'#ffffff','#d9c0ec','#2b1236','#8b2f83']],arc:[[.34,'une pierre, quatre griffes, un anneau']],fov:26,expo:1.12,fondStudio:0x8d838f,calme:[.12,.34,.7,.95],studio:[[-4,3,3,2,5,11],[4,2,3,1.2,6,9],[0,7,1,6,2,11],[1.5,-1,7,.5,5,5],[-3,-3,5,2,2,3,0xffd9f4],[3,-4,-3,4,2,2,0xd9e0ff],[0,2,-7,9,3,3],[-6,-1,-2,2,5,4,0xfff0dd],[0,-7,0,5,5,1.4]],
monte({scene,cam,lum,e,S,R,sts}){
lum(-3,4,4,1.6);lum(4,2,-2,1.6,0xffe4f8);
const eau=eauDe(decor(R),PIE.am[0]),or=metal(),petit=petitDe(),{B,jonc,pave,grif,posePave,CH,G0,GM,by}=faireBague(or,petit,eau);scene.add(B);
// Poussières de lumière dans la pierre
const vis=new T.Vector3,cam0=new T.Vector3,inv=new T.Matrix4,cib=new T.Color(...PIE.am[0]),mc=new T.Color(TE.rose);let cb=0,tr=0,vr=0;
const LP=['am','sa','di','ru'];G.onglets({cible:'#fpierre',nom:'La pierre',liste:[{t:'Améthyste'},{t:'Saphir'},{t:'Diamant'},{t:'Rubis'}],change:i=>{window.DITB?.(0,i);e.teinte=[['#ffffff','#d9c0ec'],['#ffffff','#8fa9ea'],['#ffffff','#b9c9d8'],['#ffffff','#ea8f9c']][i].concat('#2b1236','#8b2f83');cib.setRGB(...PIE[LP[i]][0]);tr+=Math.PI*2}});
G.onglets({cible:'#fmetal',nom:'Le métal',liste:[{t:'Or rose'},{t:'Or jaune'},{t:'Or blanc'}],change:i=>{window.DITB?.(1,i);mc.setHex([TE.rose,TE.jaune,TE.blanc][i])}});
const FO=[new T.Color('#f3ecf8'),new T.Color('#2b1236')];
return{tape(){tr+=Math.PI*2},maj(e,dt){const p=e.p,pc=e.pc,q=suit(dt,4);eau.uniforms.co.value.lerp(cib,calm?1:q);or.color.lerp(mc,calm?1:q);vr+=(tr-vr)*(calm?1:suit(dt,2.4));
const ec=pas(p,[[.16,0],[.3,1],[.4,1],[.5,0]]),de=sm(p,.52,.66)*(1-sm(p,.76,.84)),dans=de>.93,a=calm?1:ou(cl(e.t/1.5));
const ry=e.ry+vr+e.mx*.35+pas(p,[[0,.55],[.16,-.5],[.4,.7],[.54,1.57],[.8,1.57],[1,2.6]])+(1-a)*-5;B.rotation.set(e.rx+.12-de*.12+e.my*.12,ry,pas(p,[[0,-.22],[.3,.1],[.52,0],[.84,0],[1,.3]]));
B.position.y=(1-a)*3.4+(calm?0:Math.sin(e.t*.8)*.03);G0.position.y=by+.38+ec*.66;G0.rotation.y=ec*1.4;CH.position.y=-.4+ec*.3;jonc.position.y=-ec*.12;grif.visible=ec<.02;if(ec!=B.ec){posePave(ec);B.ec=ec}
const ct=pc?0:cl((810-R.domElement.height/R.getPixelRatio())/170),dx=pc?pas(p,[[.16,0],[.28,-1.35],[.46,-1.35],[.54,0],[.84,0],[.94,-1.25]]):0,D=pc?pas(p,[[0,8.1],[.3,9.2],[.5,7.6]]):pas(p,[[0,12],[.3,15],[.46,15],[.54,11],[.84,11],[.94,14+ct*5]]),Y=pc?pas(p,[[0,.55],[.3,.95],[.5,.55]]):pas(p,[[0,-.35],[.3,-.15],[.46,-.15],[.54,-.35],[.84,-.35],[.94,-.6-ct*.84]]);
B.updateMatrixWorld(true);const gw=G0.getWorldPosition(vis);
cam.position.set(dx,mi(.25,.75,ec)*(1-de)+Y,D);const lx=dx,ly=Y;if(de>0){const k=1-Math.pow(1-de,2.2);cam.position.set(mi(dx,gw.x,k),mi(cam.position.y,gw.y+.06,k),mi(D,gw.z+.02,k))}cam.lookAt(mi(lx,gw.x,sm(de,0,.4)),mi(ly,gw.y,sm(de,0,.4)),de>0?-6*sm(de,.7,1)+gw.z*sm(de,0,.4)*(1-sm(de,.7,1)):0);if(dans)cam.rotation.z=(p-.7)*2+e.ry*.2;
jonc.visible=CH.visible=!dans;pave.forEach(m=>m.visible=!dans);eau.side=dans?T.BackSide:T.FrontSide;eau.uniforms.de.value=dans?1:0;
cam.updateMatrixWorld();GM.updateMatrixWorld(true);inv.copy(GM.matrixWorld).invert();eau.uniforms.oe.value.copy(cam.position).applyMatrix4(inv);eau.uniforms.w2l.value.setFromMatrix4(inv);
S.style.setProperty('--f3n',sm(p,.5,.62)*(1-sm(p,.8,.9)))}}}});
