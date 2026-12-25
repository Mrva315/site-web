// La loupe du bijoutier : elle suit le défilement, et un peu la main
{let b1,b2,vo,U=[];OUVRE({monte(A){const{E,I,st}=A,f=E('div','o-l');b1=I('img/e/pierres-l.webp',f,'o-p');b1.fetchPriority='high';b2=I(A.photo('saphir'),f,'o-p');vo=E('i','vo',f);
U=[['pierres','saphir'],['saphir','mains']].map(([a,b],k)=>{const z=E('div','lz',f),m=E('div','lm',z),v=E('div','lv',m),c=E('div','lc',v),i=I(k?A.photo(a):'img/e/pierres-l.webp',c,'lg'),n=I(A.photo(b),v,'ln');E('i','lr',v);const an=E('i','la',m);return{z,m,v,c,i,n,an}});st.prepend(f)},
pose(A){const{f,W,H,PT,sm,io,ln,mi}=A,D=PT?W*.62:Math.min(H*.6,W*.36),M=PT?2.1:2.2;
const P=[PT?[[.46,.47],[.54,.47],[.5,.47]]:[[.3,.47],[.5,.4],[.72,.47]],PT?[[.72,.72],[.4,.62],[.5,.36]]:[[.76,.74],[.4,.72],[.44,.5]]],T=[[.02,.28,.3,.46],[.5,.72,.74,.9]];
const bw=PT?H*1.6:W,SX=p=>mi(.3,.725,sm(p,.02,.28)),ox=p=>PT?W*.5-SX(p)*bw:0;b1.style.cssText=PT?`width:${bw}px;height:${H}px;right:auto`:'';if(PT)f(b1,p=>({transform:`translateX(${ox(p).toFixed(1)}px)`}),60,0,.5);f(vo,p=>({opacity:sm(p,.46,.49)*(1-sm(p,.66,.72))}),60,.44,.74);
f(b2,p=>({opacity:p<.465?0:1}),200,.44,.49);
U.forEach((u,k)=>{const[a,b,c,d]=T[k],cx=p=>{const t=sm(p,a,b)*2,i=t<1?0:1,q=P[k];return[0,1].map(j=>mi(q[i][j],q[i+1][j],t-i)*(j?H:W))},S=Math.hypot(W,H)*1.15/D,s=p=>mi(1,S,io(p,c,d)**1.4)*(k?sm(p,.47,.52):1)||.001;
for(const e of[u.m]){e.style.width=e.style.height=D+'px'}for(const g of[u.i])g.style.cssText=`width:${(k?W:bw)*M}px;height:${H*M}px`;u.n.style.cssText=`width:${W}px;height:${H}px`;
f(u.m,p=>{const[x,y]=cx(p),e=io(p,c,d);return{transform:`translate(${(x-D/2).toFixed(1)}px,${(y-D/2).toFixed(1)}px) scale(${s(p).toFixed(4)})`,opacity:k&&p<.47?0:p>d+.012&&!k?0:1}},140);
f(u.c,p=>{const[x,y]=cx(p);return{transform:`translate(${(D/2-(x-(k?0:ox(p)))*M).toFixed(1)}px,${(D/2-y*M).toFixed(1)}px)`}},140);
f(u.n,p=>{const[x,y]=cx(p),q=s(p);return{transform:`translate(${(D/2-x/q).toFixed(2)}px,${(D/2-y/q).toFixed(2)}px) scale(${(1/q).toFixed(5)})`,opacity:sm(p,c+.03,c+.11)}},140)})},
bouge(x,y,A){const p=A.p();U.forEach((u,k)=>{const a=k?[.74,.86]:[.3,.42],q=1-A.sm(p,...a),dx=x*A.W*.13*q,dy=y*A.H*.13*q,M=A.PT?2.1:2.2;u.z.style.transform=`translate(${dx}px,${dy}px)`;u.i.style.transform=`translate(${-dx*M}px,${-dy*M}px)`})}})}
