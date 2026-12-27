import{T,film,cl,sm,mi,al,ou,pas,suit,tel,calm,tour,tube,boite,M,toile}from'../commun/film3d.js';
film('#film',{zoomTel:0.92,zoomPc:1,fov:26,expo:1.1,calme:[.08,.3,.62,.95],fondStudio:['#ffffff','#f3e2e0','#a78388','#6d4c55','#d9bfc0'],studio:[[-5,2,3,1.4,9,11],[5,2,2,1,8,9],[0,8,1,8,3,9],[1,0,8,.7,6,4],[0,2,-7,9,3,2],[0,-6,2,7,3,.8]],
async monte({scene,cam,lum,e}){
lum(-3,4,4,2.4);lum(4,2,-3,2.6,0xffe2d8);lum(1,0,5,.6);
const or=new T.MeshPhysicalMaterial({color:0xe6ad72,metalness:1,roughness:.16,envMapIntensity:1.2}),lame=new T.MeshPhysicalMaterial({color:0xdfe0e4,metalness:1,roughness:.12,envMapIntensity:1.25});
// Une paire de ciseaux de coiffeur : deux lames creuses, deux anneaux, le repose-doigt
const branche=(s)=>{const g=new T.Group,sh=new T.Shape;sh.moveTo(-.018,-.1);sh.lineTo(.05,-.12);sh.bezierCurveTo(.075,.2,.07,.9,.006,1.72);sh.quadraticCurveTo(-.004,1.74,-.01,1.72);sh.lineTo(-.03,.1);const l=new T.ExtrudeGeometry(sh,{depth:.022,bevelEnabled:true,bevelSize:.012,bevelThickness:.011,bevelSegments:4,curveSegments:32});g.add(M(l,lame));
g.add(M(tube([[.012,-.06,.011],[-.03,-.3,.011],[-.085,-.62,.011],[-.1,-.86,.011]],.034,60,16),or));const an=new T.TorusGeometry(.17,.034,20,72);an.scale(.86,1.12,1);g.add(M(an,or,-.2,-1.05,.011,0,0,-.22));if(s>0)g.add(M(tube([[-.2,-1.24,.011],[-.22,-1.38,.011],[-.33,-1.47,.011]],.021,24,12),or),M(new T.SphereGeometry(.024,16,12),or,-.33,-1.47,.011));if(s<0)g.scale.x=-1;return g};
const Z=new T.Group,A=branche(1),B=branche(-1);B.position.z=-.03;Z.add(A,B,M(tour([[0,.05],[.035,.048],[.052,.035],[.055,0],[0,0]],40),or,0,0,.03,Math.PI/2),M(new T.BoxGeometry(.07,.01,.012),lame,0,0,.081,0,0,.6));scene.add(Z);
// La mèche : des centaines de cheveux qui ondulent, coupés net à la bonne hauteur
const N=tel?420:900,SE=tel?26:36,LH=4.6,pos=[],nor=[],dat=[],ind=[];for(let i=0;i<N;i++){const r=Math.sqrt(al(i,1)),a=al(i,2)*6.283,bx=Math.cos(a)*r*.62,bz=Math.sin(a)*r*.2,fr=1.5+al(i,3)*.35,am=.045+al(i,4)*.06,ph=al(i,5)*.9+bx*1.4,ep=.0062+al(i,6)*.004,to=al(i,7);for(let j=0;j<=SE;j++){const v=j/SE,y=2.3-v*LH*(1-al(i,8)*.07),x=bx*(1-.12*v)+Math.sin(y*fr*1.9+ph)*am*(.4+v),z=bz*(1-.2*v)+Math.cos(y*fr*1.7+ph*1.3)*am*.8*(.4+v);for(let k=0;k<3;k++){const b=k*2.0944+to*6;pos.push(x+Math.cos(b)*ep,y,z+Math.sin(b)*ep);nor.push(Math.cos(b),0,Math.sin(b));dat.push(to,v,al(i,9))}if(j<SE){const o=(pos.length/3)-3;for(let k=0;k<3;k++){const k2=(k+1)%3;ind.push(o+k,o+3+k,o+k2,o+k2,o+3+k,o+3+k2)}}}}
const gm=new T.BufferGeometry;gm.setAttribute('position',new T.Float32BufferAttribute(pos,3));gm.setAttribute('normal',new T.Float32BufferAttribute(nor,3));gm.setAttribute('dat',new T.Float32BufferAttribute(dat,3));gm.setIndex(ind);
const U={t:{value:0},c1:{value:new T.Color('#5a2c14')},c2:{value:new T.Color('#c98a4e')},souf:{value:0},cy:{value:-9}};
const VS=`attribute vec3 dat;uniform float t;uniform float souf;uniform float sens;uniform float cy;uniform float chute;varying vec3 vD;varying vec3 vT;varying vec3 vV;varying float vY;varying float vO;
float cou(float x){return cy+x*.10;}
void main(){vec3 p=position;vD=dat;float bord=cou(p.x)+(dat.z-.5)*.035;vY=(p.y-bord)*sens;float k=smoothstep(2.3,-2.3,p.y);float w=sin(t*1.1+p.y*1.3+dat.x*2.)*.05*k+souf*k*k*(.8+dat.x*.7);p.x+=w;p.z+=cos(t*.9+p.y*1.1+dat.z*3.)*.03*k;vO=1.;
if(sens<0.){float c=max(0.,chute-dat.z*.35);p.y-=c*c*3.4;p.x+=(position.x*1.6+(dat.x-.5)*1.2)*c*.6;p.z+=(dat.z-.4)*c*.9;vO=1.-smoothstep(1.,1.7,c);}
vT=normalize(normalMatrix*vec3(cos(p.y*3.+dat.x)*.16,1.,sin(p.y*2.6)*.12));vec4 m=modelViewMatrix*vec4(p,1.);vV=normalize(-m.xyz);gl_Position=projectionMatrix*m;}`;
const FS=`uniform vec3 c1;uniform vec3 c2;varying vec3 vD;varying vec3 vT;varying vec3 vV;varying float vY;varying float vO;
float br(vec3 L,float e,float d){vec3 h=normalize(L+vV);float s=dot(normalize(vT)+vec3(0.,0.,d),h);return pow(max(0.,sqrt(max(0.,1.-s*s))),e);}
void main(){if(vY<0.||vO<.02)discard;vec3 L=normalize(vec3(-.5,.75,.8)),M=normalize(vec3(.8,.35,-.35));vec3 b=mix(c1,c2,smoothstep(.1,1.,vD.x)*.75);float df=.42+.58*sqrt(max(0.,1.-pow(dot(normalize(vT),L),2.)));vec3 c=b*df*(.55+.7*vD.z);c+=c2*br(L,38.,.12)*.55+vec3(1.,.93,.85)*br(L,150.,-.05)*.35+c2*br(M,18.,.0)*.5;gl_FragColor=vec4(c,vO);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
const mat=s=>new T.ShaderMaterial({uniforms:{...U,sens:{value:s},chute:{value:0}},vertexShader:VS,fragmentShader:FS,transparent:s<0}),haut=new T.Mesh(gm,mat(1)),bas=new T.Mesh(gm,mat(-1));haut.frustumCulled=bas.frustumCulled=false;const H=new T.Group;H.add(haut,bas,M(tour([[0,.1],[.6,.1],[.66,.06],[.67,0],[.66,-.06],[.6,-.1],[0,-.1]]),or,0,2.32,0));H.children[2].scale.z=.42;scene.add(H);
const CO=[['Châtain','#4a2210','#c07c42'],['Blond','#a8763a','#f5d79a'],['Cuivré','#7a1f08','#ee7a35'],['Lilas','#5d3f8f','#d9bff5'],['Noir','#0a090c','#4d5063']],c1=new T.Color(CO[0][1]),c2=U.c2.value.clone();G.onglets({cible:'#fcoul',nom:'La couleur',liste:CO.map(c=>({t:c[0]})),change:i=>{c1.set(CO[i][1]);c2.set(CO[i][2]);clic=0}});
let main=-1,cy=0,ct=0,clic=-1,n=0;const NIV=[-1.25,-.55,innerHeight<760&&innerWidth<innerHeight?-.2:.15,-1.75];
G.barre(document.getElementById('fcoupe'),{ok:'Coupé',travail:()=>{if(main<0){main=0;n++}const m=n%4==3?'Et ça repousse : les cheveux sont revenus.':'';return new Promise(r=>setTimeout(r,1500,m))}});
return{tape(){if(e.p>.84&&main<0){main=0;n++}},maj(e,dt){const p=e.p,pc=e.pc,q=suit(dt,3);U.t.value=e.t;U.c1.value.lerp(c1,calm?1:q);U.c2.value.lerp(c2,calm?1:q);
const so=Math.sin(e.t*.5)*.05+cl(-e.vx*.05,-.6,.6)+(clic>=0?Math.sin(cl((clic+=dt)/1.4)*Math.PI)*.7:0);if(clic>1.4)clic=-1;U.souf.value+=((calm?0:so)-U.souf.value)*suit(dt,4);
// Les ciseaux arrivent, s'ouvrent, coupent
let ap,ou1,ch;if(p>.84){const c=NIV[n%4];if(main>=0){main+=dt/1.5;const m=main;ap=m<.35?sm(m,0,.35):1-sm(m,.75,1);ou1=m<.3?1:1-sm(m,.36,.5);const v=n%4==3?-3:c;if(m>.46&&cy!=v){cy=v;ct=0;bas.material.uniforms.chute.value=0}if(m>=1)main=-1}else{ap=0;ou1=.6+Math.sin(e.t*1.6)*.25}ct+=dt;U.cy.value=cy;ch=ct*1.25}
else{main=-1;n=0;cy=-1.25;ct=9;const c=pas(p,[[.16,0],[.36,1],[.6,1],[.7,0]]);ap=c;ou1=p<.44?pas(p,[[0,.55],[.2,1],[.38,1]]):1-sm(p,.44,.5);U.cy.value=p<.485?-3:-1.25;ch=sm(p,.485,.6)*2.45}
bas.material.uniforms.chute.value=calm?(U.cy.value>-3?9:0):ch;bas.visible=U.cy.value>-3&&ch<2.4;
const a=calm?1:ou(cl(e.t/1.4)),lig=p>.84&&main>=0?NIV[n%4]:-1.25,x0=pc?2.1:1.35;const an=ou1*.42;A.rotation.z=an*.5;B.rotation.z=-an*.5;
const lib=p>.84;const ax=lib?ap:ap;Z.position.set(mi(pas(p,[[0,0],[.16,x0*.9]]),1.05,ax),mi(pas(p,[[0,-.1],[.16,-.4],[.7,-.5]]),lig+.105,ax)+(1-a)*4,mi(.95,.2,ax));Z.rotation.set(mi(.1,0,ax)+e.rx*(1-ax),mi(e.ry+e.mx*.3+Math.sin(e.t*.5)*.15+(1-a)*7+(p<.2?pas(p,[[0,.35],[.16,-.4]]):-.4),0,ax),mi(pas(p,[[0,.55],[.16,.5]]),Math.PI/2+.1,ax));Z.scale.setScalar(pc?1:.86);
H.position.y=mi(5.4,0,sm(p,.06,.24));H.rotation.y=lib?e.ry*.6:0;H.visible=p>.05;
const X=pc?pas(p,[[.1,0],[.24,-.8],[.7,-.8],[.9,-.85]]):0,D=pc?pas(p,[[0,9.6],[.2,8.6],[.42,7.4],[.52,7.4],[.75,9],[.9,9.6]]):pas(p,[[0,12.5],[.2,12.5],[.42,10],[.52,10.5],[.75,13],[.9,14.5]]),Y=pc?pas(p,[[0,0],[.42,-.8],[.55,-1],[.75,0]]):pas(p,[[0,-.6],[.42,-1.7],[.55,-1.9],[.75,-1.1],[.9,-1.6-cl((900-innerHeight)/260)*.85]]);cam.position.set(X+e.mx*.3,Y-e.my*.2+.25,D);cam.lookAt(X,Y,0)}}}});
