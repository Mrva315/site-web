// Le rideau de fer : on le lève en défilant, puis on allume, puis on s'installe
{let s,no,la,ri,ta,V=[],lz;OUVRE({monte(A){const{E,I,st}=A;const f=E('div','o-b');s=I(A.photo('salle'),f,'o-p');no=E('div','nuit',f);lz=E('i','lz',f);V=[['fauteuil',-68],['rasage',112]].map(([n,a])=>{const v=A.volet(f,a);v.i=I(A.photo(n),v.w,'o-p');E('i','ens',v.v);return v});ri=E('div','ri',f,'<div class="ta"><b>Massilia<br>Barber</b><i class="os"></i><i class="ba"></i></div><i class="ra"></i><i class="ra d"></i><i class="ca"></i>');ta=ri.firstChild;st.prepend(f);s.fetchPriority='high'},
pose(A){const{f,H,io,sm,ln,mi}=A;f(ta,p=>({transform:`translateY(${(-H*1.12*(.075+.925*io(p,.02,.3))).toFixed(1)}px)`}),50,0,.32);f(ri,p=>({opacity:1-ln(p,.31,.34)}),6,.3,.35);
f(no,p=>({opacity:[[.3,.8],[.312,.35],[.322,.7],[.336,.2],[.35,.5],[.37,0]].reduce((r,[a,o],i,l)=>p<=l[0][0]?.8:p>=a?(l[i+1]?mi(o,l[i+1][1],ln(p,a,l[i+1][0])):o):r,.8)}),70,.28,.4);
f(s,p=>({transform:`scale(${mi(1.02,1.42,sm(p,.2,.62)).toFixed(4)})`}),30);
[[.48,.62],[.72,.86]].forEach(([a,b],i)=>{V[i].joue(p=>1-io(p,a,b),40,a,b);f(V[i].i,p=>({transform:`scale(${mi(1.18,1.03,ln(p,a,b+.12))})`}),8)})},
bouge(x,y,A){lz.style.transform=`translate(${x*A.W*.4}px,${y*A.H*.35}px)`;ta.style.rotate=(x*.25)+'deg'}})}
