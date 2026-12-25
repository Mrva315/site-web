// On rentre dans le garage éteint, on allume, puis on longe les voitures
{let tr,g,no,fz,fx,CA=[];const V=[['rouge','La rouge vient d\'arriver','#ececea',2.9],['gris','La grise sort de révision.','#d9dcdc',2.55],['bleu','La bleue, c\'est la plus calme.','#dfe5ee',2.9],['noir','Et la noire est déjà réservée','#e9e4dc',1.12]];
OUVRE({fixe:.3,glisse:1.6,monte(A){const{E,I,st}=A;tr=E('div','tr');g=E('div','ga',tr);const i=I(A.photo('nuit'),g,'o-p');i.fetchPriority='high';no=E('div','no',g);fz=E('div','fz',no);fx=E('i','',fz);
CA=V.map(([n,t,c])=>{const p=E('div','sa',tr,`<i class="mu" style="background-color:${c}"></i><i class="so"></i><p>${t}</p>`),k=E('div','vo',p);I(`img/r-${n}.webp`,k);I(`img/r-${n}.webp`,k,'rf');return{p,k}});st.prepend(tr)},
pose(A){const{f,W,H,PT,sm,ln,mi,io}=A,cw=PT?W*1.12:W*.8;g.style.width=W+'px';const X=W+cw*(V.length-1)+(cw-W)/2,t=p=>X*mi(ln(p,.36,.97),sm(p,.36,.97),.6);
CA.forEach((c,i)=>{const x0=W+cw*i,w=Math.min(cw*(PT?.94:.74),H*(PT?.5:.52)*V[i][3]);c.p.style.cssText=`left:${x0}px;width:${cw+(i==V.length-1?W:1)}px;--cw:${cw}px`;c.k.style.width=w+'px';f(c.k,p=>({transform:`translateX(calc(-50% + ${((x0+cw/2-W/2-t(p))*.16).toFixed(1)}px))`}),40,.3,1)});
f(tr,p=>({transform:`translateX(${(-t(p)).toFixed(1)}px)`}),40,.34,1);
f(fx,p=>({transform:`translate(${((mi(.12,.74,sm(p,0,.22))-.5)*W).toFixed(1)}px,${((mi(.62,.5,sm(p,0,.22))-.5)*H).toFixed(1)}px)`}),20,0,.24);
f(no,p=>({opacity:p<.24?1:p<.25?mi(1,.4,ln(p,.24,.25)):p<.26?mi(.4,.9,ln(p,.25,.26)):p<.275?mi(.9,.25,ln(p,.26,.275)):p<.285?mi(.25,.6,ln(p,.275,.285)):mi(.6,0,ln(p,.285,.31))}),100,.23,.32)},
bouge(x,y,A){fz.style.transform=`translate(${(x*A.W*.16).toFixed(1)}px,${(y*A.H*.16).toFixed(1)}px)`}})}
