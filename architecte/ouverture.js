// Un brise-soleil : chaque lame est un vrai prisme à quatre faces, une photo par face.
// Une face tournée vers l'arrière est masquée exprès, et chaque face a sa perspective : même image sur tous les navigateurs
{let B,LA=[];OUVRE({monte(A){B=A.E('div','br');A.st.prepend(B)},
pose(A){const{W,H,PT,f,E,io,cl}=A,n=PT?5:9,w=W/n,ph=['plan','soir','sejour','terrasse'],T=[[.1,.34],[.4,.62],[.68,.9]],R={plan:PT?672/1204:1863/1164,terrasse:PT?672/1204:1609/1006};B.innerHTML='';LA=[];
for(let i=0;i<n;i++){const o=E('div','lo',B);o.style.cssText=`left:${i*w}px;width:${w}px;perspective-origin:${W/2-i*w}px 50%`;LA.push(o);
const an=p=>{let s=0;T.forEach(([a,b],k)=>{const r=(k==1?n-1-i:k==2?Math.abs(i-(n-1)/2)*2:i)/n*.42,d=b-a;s+=io(p,a+r*d,a+(r+.58)*d)});return s};
ph.forEach((q,j)=>{const g=E('div','fa',o),r=R[q]||(PT?855/1532:1.6),bw=Math.max(W,H*r),bh=bw/r;g.style.cssText=`background-image:url(${A.photo(q)});background-size:${bw}px ${bh}px;background-position:${-(bw-W)/2-i*w}px ${-(bh-H)/2}px`;f(g,p=>({transform:`translateZ(${-w/2}px) rotateY(${(90*(j-an(p))).toFixed(2)}deg) translateZ(${w/2}px)`,opacity:Math.abs(j-an(p))<.997?1:0}),120);const s=E('i','',g);f(s,p=>({opacity:cl(Math.abs(Math.sin((j-an(p))*Math.PI/2))*.85)}),100)})}},
bouge(x,y,A){const n=LA.length,c=(x+1)/2*n-.5;LA.forEach((o,i)=>{const d=i-c;o.style.transform=x||y?`rotateY(${(Math.sign(x||1)*13*Math.exp(-d*d/2.2)*Math.min(1,Math.abs(x)*4)).toFixed(2)}deg)`:''})}})}
