R='<a class="ret" href="../index.html" aria-label="Revenir au site de présentation"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12H5M11 5l-7 7 7 7"/></svg><span>Novatech Digital</span></a>'
def page(d,titre,desc,polices,ic,bg,css,nom,liens,corps,pied,script,mod):
    f=f'https://fonts.googleapis.com/css2?{polices}&display=swap'
    open(f'{d}/index.html','w').write(f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<meta name="description" content="{desc} Site de démonstration.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="{bg}">
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Crect%20width%3D%2264%22%20height%3D%2264%22%20rx%3D%2216%22%20fill%3D%22%23{ic[0]}%22/%3E%3Ctext%20x%3D%2232%22%20y%3D%2246%22%20font-family%3D%22Arial%2Csans-serif%22%20font-weight%3D%22900%22%20font-size%3D%2240%22%20text-anchor%3D%22middle%22%20fill%3D%22%23{ic[1]}%22%3E{ic[2]}%3C/text%3E%3C/svg%3E">
<meta property="og:type" content="website"><meta property="og:title" content="{titre}"><meta property="og:description" content="{desc} Site de démonstration."><meta property="og:image" content="https://novatechdigital.fr/{d}/img/partage.jpg"><meta property="og:url" content="https://novatechdigital.fr/{d}/"><meta property="og:locale" content="fr_FR">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{f}">
<link rel="modulepreload" href="../commun/realite.js"><link rel="preload" as="fetch" crossorigin href="img/film/p/000.webp" media="(max-aspect-ratio:95/100)"><link rel="preload" as="fetch" crossorigin href="img/film/l/000.webp" media="(min-aspect-ratio:95/100)">
<link rel="stylesheet" href="../commun/gestes.css"><link rel="stylesheet" href="../commun/film3d.css"><link rel="stylesheet" href="../commun/vitrine.css">
<style>
{css}
</style>
</head>
<body>
<script src="../commun/gestes.js"></script>

<header>{R}<b>{nom}</b>{''.join(f'<a href="#{a}">{t}</a>' for a,t in liens)}</header>
<main>
{corps}
</main>
<footer class="band" id="contact"><div class="in">{pied}<br><a class="ret2" href="../index.html">Revenir au site de présentation</a></small></div></footer>

<script>
{{
{script}
}}
</script>
<script type="module" src="{mod}"></script>
</body>
</html>
''')
K3='#film .f3k{opacity:0;visibility:hidden;transition:opacity .4s,visibility 0s .4s}#film .f3t.fi.on~.f3k{opacity:1;visibility:visible;transition-delay:0s}'
# ---------- montre
page('montre','Delorme &amp; Vasseur, montres mécaniques','Delorme &amp; Vasseur : une montre en trois dimensions qui s\'ouvre pièce par pièce, trois cadrans au choix.','family=Jost:wght@400;500;600;700',('ffe600','141413','V'),'#0d0d0c',
''':root{color-scheme:light;--fo:#fff;--k:#141413;--fk:#141413;--ft:#fff;--g:max(5vw,18px);--hd:66px;--e:cubic-bezier(.2,.8,.2,1);--po:Jost;--ti:500 1em Jost,Arial,sans-serif;--g-acc:#ffe600;--g-sur:#141413;--g-encre:#141413;--g-fond:#fff;--g-doux:#14141314;--g-ray:0px;--g-pan:0px;--g-pol:Jost,sans-serif}
#film{--f3b:#0d0d0c;--f3e:#fff;--f3w:#ffe600;--f3v:#0d0d0c;--f3h:680vh;--f3t:25vw;--f3tt:26vw;--f3bas:135px}@media(max-width:860px){#film .f3t.fi.fi{bottom:148px}}
'''+K3+'''
@media(min-width:861px){#film .f3k{bottom:22%}#film .f3t{top:40%;width:26vw}#film .f3t.bs{top:auto;bottom:7%;translate:none}}
.lg{position:absolute;left:0;top:0;z-index:3;height:0;opacity:0;pointer-events:none;border-top:1.5px solid var(--f3e)}.lg::before{content:"";position:absolute;top:-4px;width:7px;height:7px;border-radius:50%;background:var(--f3e)}.lg.dr::before{left:-3px}.lg.ga::before{right:-3px}
.lg span{position:absolute;bottom:4px;white-space:nowrap;font-size:18px;font-weight:600;line-height:1.2;color:var(--f3e)}.lg.dr span{right:0}.lg.ga span{left:0}@media(max-width:860px){.lg span{font-size:15px}}
#relief{position:relative;height:92svh;min-height:520px;background:#0d0d0c;color:#fff;overflow:clip;display:grid;align-items:end;padding:0 var(--g) 9vh}#relief canvas{position:absolute;inset:0;width:100%;height:100%}#relief div{position:relative;max-width:min(100%,720px)}#relief h2{text-shadow:0 0 34px #0d0d0c,0 0 12px #0d0d0c}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:46px}.trio button{padding:0;border:0;background:none;text-align:left}.trio .f{display:block;background:var(--v);overflow:hidden}.trio img{width:100%;aspect-ratio:46/56;object-fit:contain;transition:scale .8s var(--e),rotate .8s var(--e)}.trio button:hover img{scale:1.07;rotate:-3deg}.trio b{display:block;margin-top:14px;font-size:22px;font-weight:600}.trio span span{display:block}
#fiche{background:#d8d8d4}#fiche .in{display:grid;grid-template-columns:1fr 1.4fr;gap:40px 7vw}#fiche dl div{display:grid;grid-template-columns:1fr 1.5fr;gap:18px;padding:18px 0;border-top:2px solid #141413}#fiche dt{font-weight:600}
@media(max-width:860px){.trio{grid-template-columns:repeat(3,72vw);overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:calc(var(--g)*-1);padding-inline:var(--g);scroll-padding-inline:var(--g);scrollbar-width:none}.trio button{scroll-snap-align:start}#fiche .in{grid-template-columns:minmax(0,1fr)}}''','Delorme &amp; Vasseur',[('film','La montre'),('cadrans','Cadrans'),('fiche','Fiche'),('contact','Atelier')],
'''<section class="f3" id="film" aria-label="Une montre s'ouvre pièce par pièce"><div class="f3s"><b class="f3m" aria-hidden="true">Vasseur</b><canvas role="img" aria-label="Une montre mécanique qui s'ouvre pièce par pièce, puis se referme"></canvas>
<div class="f3t bs" data-a="0" data-b=".1"><h1>Regardez dedans</h1><p>Une montre mécanique, dessinée et montée à Nantes.</p></div>
<div class="f3t bs" data-a=".44" data-b=".64"><h2>Rien n'est caché</h2><p>Du verre au fond, chaque couche a son rôle. Les rouages, eux, ne s'arrêtent jamais.</p></div>
<div class="f3t mi fi" data-a=".86" data-b="1"><h2>Et elle se referme</h2><p>Plus rien ne dépasse. Changez le cadran, elle change d'humeur.</p></div>
<div class="f3k ga"><div id="fcad"></div></div></div></section>
<section id="relief" aria-label="Le cadran de près"><canvas id="rc" aria-hidden="true"></canvas><div><h2>Un relief qui ne se voit qu'à la lumière</h2></div></section>
<section class="band" id="cadrans"><div class="in"><h2>Trois cadrans, un seul mouvement</h2><p class="lead">Touchez une montre pour la voir porter ce cadran.</p><div class="trio"><button type="button" data-c="0" style="--v:#ffe600"><span class="f"><img src="img/carte-0.webp" loading="lazy" data-montre="0" alt="Montre au cadran jaune"></span><b>Jaune</b><span>Celui qu'on repère de loin.</span></button><button type="button" data-c="1" style="--v:#d8d8d4"><span class="f"><img src="img/carte-1.webp" loading="lazy" data-montre="1" alt="Montre au cadran gris"></span><b>Gris</b><span>La couleur du béton au soleil.</span></button><button type="button" data-c="2" style="--v:#33332f"><span class="f"><img src="img/carte-2.webp" loading="lazy" data-montre="2" alt="Montre au cadran noir"></span><b>Noir</b><span>Les index prennent toute la place.</span></button></div></div></section>
<section class="band" id="fiche"><div class="in"><h2>Ce qu'il y a dedans</h2><div><dl><div><dt>Mouvement</dt><dd>Mécanique, remontage à la couronne</dd></div><div><dt>Boîte</dt><dd>Acier brossé, lunette striée</dd></div><div><dt>Cadran</dt><dd>Pointes de diamant, index rapportés</dd></div><div><dt>Verre</dt><dd>Bombé, traité contre les reflets</dd></div><div><dt>Bracelet</dt><dd>Cuir noir, couture jaune</dd></div></dl><div class="kb"><button class="cta" id="rdv" style="background:#141413;color:#fff">Venir l'essayer</button></div></div></div></section>''',
'''<h2>Passez à l'atelier</h2><div><h3>Atelier</h3><p>8, quai des Tanneurs<br>44000 Nantes</p></div><div><h3>Horaires</h3><p>Du lundi au vendredi<br>de 9 h à 18 h</p></div><small>Site de démonstration : l'atelier, l'adresse et les montres sont fictifs.''',
r'''const $=q=>document.querySelector(q),calm=G.calm;
// Le relief du cadran : quatre facettes par pointe, éclairées par le doigt, la souris ou le défilement
const S=$('#relief'),C=$('#rc'),x=C.getContext('2d');let W,H,c,vu=false,lx=.3,ly=.4,tx=.3,ty=.4,main=0,run=false;
const taille=()=>{const r=Math.min(1.5,devicePixelRatio||1);W=C.width=S.clientWidth*r;H=C.height=S.clientHeight*r;c=Math.max(30*r,W/38);peint()};
const peint=()=>{x.fillStyle='#0d0d0c';x.fillRect(0,0,W,H);const h=c/2;for(let j=0;j*c<H;j++)for(let i=0;i*c<W;i++){const X=i*c,Y=j*c,dx=lx*W-X-h,dy=ly*H-Y-h,d=Math.hypot(dx,dy)||1,f=Math.exp(-(d*d)/(W*H*.075)),a=dx/d,b=dy/d;for(const[n,m,x1,y1,x2,y2]of[[0,-1,0,0,c,0],[1,0,c,0,c,c],[0,1,0,c,c,c],[-1,0,0,0,0,c]]){const l=.05+f*(.32+.68*Math.max(0,a*n+b*m));x.fillStyle=`rgb(${255*l|0} ${230*l|0} ${26*l|0})`;x.beginPath();x.moveTo(X+h,Y+h);x.lineTo(X+x1,Y+y1);x.lineTo(X+x2,Y+y2);x.fill()}}};
const pas=()=>{if(performance.now()-main>1600){const r=S.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight-r.top)/(innerHeight+r.height)));tx=.08+p*.9;ty=.28+Math.sin(p*5)*.2}lx+=(tx-lx)*.12;ly+=(ty-ly)*.12;peint();if(vu&&Math.abs(tx-lx)+Math.abs(ty-ly)>.001)requestAnimationFrame(pas);else run=false};
const va=()=>{if(vu&&!run&&!calm){run=true;requestAnimationFrame(pas)}};S.addEventListener('pointermove',e=>{const r=S.getBoundingClientRect();tx=(e.clientX-r.left)/r.width;ty=(e.clientY-r.top)/r.height;main=performance.now();va()},{passive:true});addEventListener('scroll',va,{passive:true});new IntersectionObserver(l=>{vu=l.at(-1).isIntersecting;va()}).observe(S);new ResizeObserver(taille).observe(S);taille();
const voir=i=>{document.querySelectorAll('#fcad [role=tab]')[i]?.click();const f=$('#film');scrollTo({top:f.offsetTop+(f.offsetHeight-innerHeight)*.97,behavior:calm?'auto':'smooth'})};
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>voir(+b.dataset.c));
G.barre('#rdv',{travail:()=>'C\'est noté. Démonstration : rien n\'est envoyé.'});
G.tete({texte:'Un cadran, une pièce',exemple:'jaune',chercher:()=>[...['Jaune','Gris','Noir'].map((t,i)=>({t:'Cadran '+t.toLowerCase(),s:'Voir la montre',m:'couleur montre',fait:()=>voir(i)})),{t:'Mouvement',s:'La fiche',m:'mecanique rouages verre boite bracelet cuir acier',el:'#fiche'},{t:'Atelier',s:'Adresse et horaires',m:'contact nantes',el:'#contact'}]});''','film.js')
# ---------- soin
P=[('Rose','Crème pour les mains','ROSE','Une crème qui sent le jardin','Pétales de rose et beurre de karité. Elle pénètre vite, on peut toucher son téléphone tout de suite.',['#f7c3ca','#c4596a','#2a0a10','#c8202f']),
('Miel','Baume pour les pointes','MIEL','Un baume qui fond','Une noisette au creux de la main, sur les longueurs encore humides.',['#f6c25a','#a8580e','#2b1204','#fff3d6']),
('Lilas','Lait pour le corps','LILAS','Un lait qui calme','Lavande et amande douce, le soir, quand la journée a été longue.',['#cdbfe8','#6b4bb0','#ffffff','#f3ecff']),
('Cerise','Huile pour le visage','CERISE','Une huile de matin pressé','Trois gouttes, du menton vers le front. La peau garde un reflet.',['#d8303f','#560810','#ffffff','#ffb7bd']),
('Nuit','Shampoing doux','NUIT','Un shampoing sans bruit','Il mousse peu, il lave bien. On le sent encore sur l\'oreiller.',['#5a4688','#1b1215','#ffffff','#f2b3ba'])]
import json
js='[' + ','.join('{nom:%s,quoi:%s,mot:%s,tons:%s}'%(json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False),json.dumps(c.capitalize(),ensure_ascii=False),json.dumps(t)) for a,b,c,_,_,t in P)+']'
cap=''.join(f'<div class="f3t mi" data-a="{max(0,.05+i*.225-.05):.3f}" data-b="{1 if i==4 else .05+i*.225+.095:.3f}"><{"h1" if i==0 else "h2"}>{h}</{"h1" if i==0 else "h2"}><p>{p}</p></div>\n' for i,(_,_,_,h,p,_) in enumerate(P))
cards=''.join(f'<li style="--v:{t[0]}"><div class="f"><img src="img/carte-{i}.webp" data-soin="{i}" alt="{a}, {b.lower()}"></div><b>{a}</b><span>{b}</span><button type="button" class="aj" data-i="{i}" aria-pressed="false">Ajouter</button></li>' for i,(a,b,_,_,_,t) in enumerate(P))
page('soin','Maison Aubry, soins','Maison Aubry : cinq soins, cinq couleurs, une routine à composer.','family=Kalnia:wght@400;500&family=Figtree:wght@400;600;700',('f2b3ba','1b1215','A'),'#c4596a',
''':root{color-scheme:light;--fo:#fff;--k:#1b1215;--fk:#1b1215;--ft:#fff;--g:max(5vw,18px);--hd:66px;--e:cubic-bezier(.2,.8,.2,1);--po:Figtree;--ti:400 1em Kalnia,Georgia,serif;--tl:-.015em;--g-acc:#c8202f;--g-sur:#fff;--g-encre:#1b1215;--g-fond:#fff;--g-doux:#1b12151a;--g-ray:24px;--g-pan:26px;--g-pol:Figtree,sans-serif}
#piste{position:relative;overflow-x:clip}#film{--f3b:#c4596a;--f3e:#2a0a10;--f3w:#c8202f;--f3h:760vh;--f3t:18vw;--f3tt:33vw;--f3bas:140px}@media(max-width:860px){#film .f3t.f3t.f3t{bottom:140px}}
#film .f3m{place-items:start end;padding:calc(var(--hd) + 3vh) 5vw 0 0}@media(max-width:860px){#film .f3m{place-items:start center;padding:12svh 0 0}}
#film .f3k .g-ong{background:color-mix(in srgb,var(--f3e) 14%,transparent);color:var(--f3e);--g-acc:var(--f3e);--g-sur:var(--f3v)}@media(min-width:861px){#film .f3k{bottom:13%}#film .f3t{top:44%;width:30vw}}@media(max-width:860px){#film .f3k .g-ong button{padding:0 14px}}
#chute{position:absolute;left:0;top:0;z-index:12;pointer-events:none;visibility:hidden;will-change:transform;max-width:none;width:10px}
#cinq{list-style:none;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin-top:46px}#cinq li{display:flex;flex-direction:column;align-items:flex-start}#cinq .f{width:100%;border-radius:26px;background:linear-gradient(var(--v),color-mix(in srgb,var(--v) 62%,#fff))}#cinq img{width:100%;aspect-ratio:44/56;object-fit:contain;transition:translate .6s var(--e),rotate .6s var(--e)}#cinq li:hover img{translate:0 -8px;rotate:2deg}#cinq b{margin-top:14px;font:400 26px/1.2 Kalnia,Georgia,serif}#cinq span{flex:1;font-size:16px;line-height:1.4}
.aj{min-height:46px;margin-top:12px;padding:0 20px;border:2px solid #1b1215;border-radius:99px;background:none;font-weight:600;transition:background .2s,color .2s}.aj[aria-pressed=true]{background:#1b1215;color:#fff}
#routine{background:#f2b3ba;--g-acc:#c8202f}#routine .in{display:grid;grid-template-columns:1fr 1.2fr;gap:36px 7vw;align-items:start}#lr{counter-reset:r}#lr li{counter-increment:r;display:grid;grid-template-columns:2.2em 1fr auto;gap:10px;align-items:baseline;padding:16px 0;border-top:2px solid #1b1215}#lr li::before{content:counter(r);font:400 26px Kalnia,Georgia,serif}#lr b{font:400 26px/1.2 Kalnia,Georgia,serif}#lr .v{grid-template-columns:1fr}#lr .v::before{content:none}
@media(max-width:860px){#cinq{grid-template-columns:repeat(2,minmax(0,1fr));gap:30px 14px}#cinq li:last-child{grid-column:1/-1}#cinq li:last-child img{aspect-ratio:7/6}#routine .in{grid-template-columns:minmax(0,1fr)}}''','Maison Aubry',[('film','Les soins'),('gamme','La gamme'),('routine','Ma routine'),('contact','Contact')],
f'''<div id="piste"><section class="f3" id="film" aria-label="Cinq soins, cinq couleurs"><div class="f3s"><b class="f3m" aria-hidden="true">Rose</b><canvas role="img" aria-label="Cinq flacons qui défilent, chacun avec sa couleur"></canvas>
{cap}<div class="f3k ga"><div id="fsoins"></div></div></div></section>
<section class="band" id="gamme"><div class="in"><h2>Cinq soins, et c'est tout</h2><p class="lead">On n'en fera pas quarante. Prenez ceux qui vous servent.</p><ul id="cinq">{cards}</ul></div></section><img id="chute" alt="" aria-hidden="true"></div>
<section class="band" id="routine"><div class="in"><div><h2>Votre routine</h2><p class="lead">Ajoutez un soin, il trouve sa place dans la journée.</p></div><div><ul id="lr" aria-live="polite"></ul><div class="kb"><button class="cta" id="env">Garder ma routine</button><div id="vid"></div></div></div></div></section>''',
'''<h2>Une question de peau ?</h2><div><h3>Nous écrire</h3><p><a href="mailto:bonjour@maison-aubry.example">bonjour@maison-aubry.example</a></p></div><div><h3>Boutique</h3><p>14, rue des Écheveaux<br>59000 Lille</p></div><small>Site de démonstration : la marque et les produits sont fictifs.''',
'window.SOINS='+js+r''';
const $=q=>document.querySelector(q),calm=G.calm,P=SOINS,f=$('#film');
window.allerSoin=i=>scrollTo({top:f.offsetTop+(f.offsetHeight-innerHeight)*((window.SOIN_P?.(i)??.05+i*.225)+.01),behavior:calm?'auto':'smooth'});
// Ma routine : du matin au soir
const M=['Le matin, avant de sortir','Après la douche','Le soir, avant de dormir','Le matin, sur peau propre','Sous la douche'],O=[4,3,0,1,2],r=G.garde('routine',[]),B=[...document.querySelectorAll('.aj')];
const peint=()=>{B.forEach((b,i)=>{const o=r.v.includes(i);b.setAttribute('aria-pressed',o);b.textContent=o?'Ajouté':'Ajouter';b.setAttribute('aria-label',P[i].nom+(o?', retirer de ma routine':', ajouter à ma routine'))});$('#lr').replaceChildren(...(r.v.length?O.filter(i=>r.v.includes(i)).map(i=>{const l=document.createElement('li'),b=document.createElement('b'),s=document.createElement('span');b.textContent=P[i].nom;s.textContent=M[i];l.append(b,s);return l}):[Object.assign(document.createElement('li'),{className:'v',textContent:'Rien pour l\'instant. Touchez « Ajouter » sous un soin.'})]));$('#env').disabled=!r.v.length;$('#env').style.opacity=r.v.length?1:.5};
B.forEach((b,i)=>b.onclick=()=>{r.v=r.v.includes(i)?r.v.filter(x=>x!=i):[...r.v,i];peint()});peint();
G.barre('#env',{travail:()=>'C\'est noté. Démonstration : rien n\'est envoyé.'});G.tenir({cible:'#vid',texte:'Tout retirer',fait:()=>{r.v=[];peint()}});
// Le dernier flacon quitte la scène et tombe dans sa fiche
const ch=$('#chute'),ca=$('[data-soin="4"]'),pi=$('#piste');let att=false;
const tombe=()=>{att=false;if(calm||!ca.src||!f.classList.contains('pret'))return;if(ch.src!=ca.src)ch.src=ca.src;const st=f.querySelector('.f3s'),H=st.clientHeight,W=st.clientWidth,p0=pi.getBoundingClientRect().top,fin=f.offsetHeight-H,q=ca.getBoundingClientRect(),cy=q.top-p0+q.height/2,but=Math.max(fin+120,cy-H*.56),v=Math.min(1,Math.max(0,(-p0-fin)/(but-fin)));window.CHUTE_V=v;if(v<=0||v>=1){ch.style.visibility='hidden';ca.style.visibility='';return}
const pc=W/H>.95,vis=2*Math.tan(.2269)*(pc?8.6:14.2),h0=3.69/vis*H,x0=W*(pc?.5+1.55/(vis*W/H):.5),y0=fin+H*(pc?.5+.02:.5-1.13/vis),h1=Math.min(q.height,q.width*56/44),k=v*v*(3-2*v),b=1-(1-v)**2,h=h0+(h1-h0)*k,w=h*44/56,x=x0+(q.left+q.width/2-x0)*k,y=y0+(cy-y0)*b;
ch.style.visibility='visible';ca.style.visibility='hidden';ch.style.width=w+'px';ch.style.height=h+'px';ch.style.transform=`translate(${(x-w/2).toFixed(1)}px,${(y-h/2).toFixed(1)}px) rotate(${(Math.sin(v*Math.PI)*-16).toFixed(2)}deg)`};
addEventListener('scroll',()=>{if(!att){att=true;requestAnimationFrame(tombe)}},{passive:true});addEventListener('resize',tombe);
G.tete({texte:'Un soin, une envie',exemple:'miel',chercher:()=>P.map((s,i)=>({t:s.nom,s:s.quoi,m:'soin creme huile shampoing baume lait '+M[i],fait:()=>allerSoin(i),el:()=>null}))});''','film.js')
# ---------- clavier
page('clavier','Fontanel, claviers, souris et PC','Fontanel : un clavier, une souris et un PC en trois dimensions, à la couleur de votre bureau.','family=Saira:ital,wdth,wght@0,125,400;0,125,600;1,125,700&family=Saira:wght@400;600',('ff6a24','17181b','F'),'#a83a08',
''':root{color-scheme:light;--fo:#fff;--k:#17181b;--fk:#17181b;--ft:#fff;--g:max(5vw,18px);--hd:66px;--e:cubic-bezier(.2,.8,.2,1);--po:Saira;--ti:italic 700 1em Saira,Arial,sans-serif;--tl:-.03em;--c:#ff6a24;--i:#17181b;--g-acc:var(--c);--g-sur:var(--i);--g-encre:#17181b;--g-fond:#fff;--g-doux:#17181b14;--g-ray:4px;--g-pan:4px;--g-pol:Saira,sans-serif}
h1,h2,.gd,header b,.f3m{font-stretch:125%}
#film{--f3b:#a83a08;--f3e:#fff;--f3w:#17181b;--f3h:780vh;--f3t:27vw;--f3tt:33vw;--f3bas:135px}#film .f3s::after{height:34%}#film:has(.f3t:nth-of-type(3).on) .f3s::after{height:64%;background:linear-gradient(transparent,var(--f3v) 80%)}@media(max-width:860px){#film .f3t.fi.fi{bottom:148px}}
'''+K3+'''
@media(min-width:861px){#film .f3k{bottom:24%}#film .f3t{top:40%;width:27vw}#film .f3t.bs{top:auto;bottom:8%;translate:none}}
#bande{background:var(--c);color:var(--i);padding:clamp(60px,8vw,110px) 0;overflow:clip;transition:background .5s,color .5s}#bande .gd{display:flex;gap:.5em;width:max-content;font-size:clamp(76px,15vw,230px);line-height:1;white-space:nowrap}
@media(prefers-reduced-motion:no-preference){@supports(animation-timeline:view()){#bande .gd{animation:defi linear both;animation-timeline:view()}#bande .gd:last-child{animation-direction:reverse}}}@keyframes defi{from{transform:translateX(6vw)}to{transform:translateX(-62vw)}}
.obj{display:grid;gap:clamp(20px,3vw,40px);margin-top:50px}.obj article{display:grid;grid-template-columns:1.35fr 1fr;gap:0 5vw;align-items:center;background:#eef0f3;overflow:hidden}.obj article:nth-child(2) .f{order:2}.obj .f{background:color-mix(in srgb,var(--c) 34%,#eef0f3);transition:background .5s;align-self:stretch;display:grid;place-items:center;overflow:hidden}.obj img{width:100%;aspect-ratio:76/56;object-fit:contain;transition:scale .8s var(--e),rotate .8s var(--e)}.obj article:hover img{scale:1.06;rotate:-2deg}.obj .t{padding:34px clamp(20px,3vw,40px)}.obj h3{font:italic 700 clamp(28px,3vw,42px)/1.05 Saira,Arial,sans-serif;font-stretch:125%;letter-spacing:-.03em}.obj p{margin:12px 0 20px;max-width:36ch}
.aj{min-height:48px;padding:0 20px;border:2px solid #17181b;background:none;font-weight:600;transition:background .2s,color .2s}.aj[aria-pressed=true]{background:#17181b;color:#fff}
#bureau{background:#17181b;color:#fff;--g-doux:#ffffff24}#bureau .in{display:grid;grid-template-columns:1fr 1.2fr;gap:36px 7vw}#lb li{display:flex;justify-content:space-between;gap:20px;padding:18px 0;border-top:2px solid #fff}#bureau h3{margin:26px 0 12px}
@media(max-width:860px){.obj article,#bureau .in{grid-template-columns:minmax(0,1fr)}.obj article:nth-child(2) .f{order:0}#bureau .g-ong button{padding:0 14px}}''','Fontanel',[('film','Le clavier'),('objets','La gamme'),('bureau','Mon bureau'),('contact','Contact')],
'''<section class="f3" id="film" aria-label="Un clavier, une souris et un PC en trois dimensions"><div class="f3s"><b class="f3m" aria-hidden="true">Frappe</b><canvas role="img" aria-label="Un clavier qui s'ouvre, un champ d'interrupteurs qui change de couleur, puis un bureau complet"></canvas>
<div class="f3t bs" data-a="0" data-b=".12"><h1>Un clavier qui a du répondant</h1><p>Claviers, souris et PC, assemblés à Lyon.</p></div>
<div class="f3t mi" data-a=".25" data-b=".39"><h2>Couche par couche</h2><p>Les touches, les interrupteurs, la plaque, la carte, la coque. Tout se démonte, tout se remplace.</p></div>
<div class="f3t bs" data-a=".5" data-b=".7"><h2>Trois frappes, trois couleurs</h2><p>Bleu pour le clic, vert pour le silence, jaune pour la vitesse.</p></div>
<div class="f3t mi fi" data-a=".86" data-b="1"><h2>Tout le bureau s'accorde</h2><p>Choisissez une couleur, la souris et la tour suivent.</p></div>
<div class="f3k ga"><div id="fcou"></div></div></div></section>
<section id="bande" aria-hidden="true"><div class="gd"><span>Taper</span><span>Viser</span><span>Jouer</span><span>Écrire</span></div><div class="gd"><span>Monter</span><span>Coder</span><span>Gagner</span><span>Rejouer</span></div></section>
<section class="band" id="objets"><div class="in"><h2>Trois objets, un seul geste</h2><div class="obj"><article><div class="f"><img src="img/carte-0.webp" loading="lazy" data-obj="clavier" alt="Clavier compact aux touches claires et orange"></div><div class="t"><h3>Le clavier</h3><p>Compact, avec les flèches. Les lettres sont en français et la molette règle le son.</p><button type="button" class="aj" data-n="Clavier">Ajouter au bureau</button></div></article><article><div class="f"><img src="img/carte-1.webp" loading="lazy" data-obj="souris" alt="Souris blanche à molette lumineuse"></div><div class="t"><h3>La souris</h3><p>Ronde sous la paume, légère au bout des doigts. Elle va aux deux mains.</p><button type="button" class="aj" data-n="Souris">Ajouter au bureau</button></div></article><article><div class="f"><img src="img/carte-2.webp" loading="lazy" data-obj="tour" alt="Tour de PC vitrée à trois ventilateurs"></div><div class="t"><h3>La tour</h3><p>Une vitre, trois ventilateurs qui chuchotent et de la place pour la suite.</p><button type="button" class="aj" data-n="Tour">Ajouter au bureau</button></div></article></div></div></section>
<section class="band" id="bureau"><div class="in"><div><h2>Mon bureau</h2><p class="lead">Choisissez les objets et la frappe. La couleur vient du film, plus haut.</p></div><div><ul id="lb" aria-live="polite"></ul><h3>La frappe</h3><div id="fr"></div><div class="kb"><button class="cta" id="env">Demander ce bureau</button><div id="vid"></div></div></div></div></section>''',
'''<h2>Venez taper dessus</h2><div><h3>Atelier</h3><p>88, avenue des Pistons<br>69007 Lyon</p></div><div><h3>Horaires</h3><p>Du lundi au samedi<br>de 9 h à 19 h</p></div><small>Site de démonstration : la marque, l'adresse et les produits sont fictifs.''',
r'''const $=q=>document.querySelector(q),B=[...document.querySelectorAll('.aj')],r=G.garde('bureau',['Clavier']);let fr='Clic';
const peint=()=>{B.forEach(b=>{const o=r.v.includes(b.dataset.n);b.setAttribute('aria-pressed',o);b.textContent=o?'Dans mon bureau':'Ajouter au bureau'});$('#lb').replaceChildren(...(r.v.length?['Clavier','Souris','Tour'].filter(n=>r.v.includes(n)).map(n=>{const l=document.createElement('li'),b=document.createElement('b'),s=document.createElement('span');b.textContent=n;s.textContent=n=='Clavier'?'Frappe '+fr.toLowerCase():n=='Souris'?'Deux mains':'Vitrée';l.append(b,s);return l}):[Object.assign(document.createElement('li'),{textContent:'Votre bureau est vide.'})]));$('#env').disabled=!r.v.length;$('#env').style.opacity=r.v.length?1:.5};
B.forEach(b=>b.onclick=()=>{const n=b.dataset.n;r.v=r.v.includes(n)?r.v.filter(x=>x!=n):[...r.v,n];peint()});const FR=['Clic','Silence','Vitesse'];G.onglets({cible:'#fr',nom:'La frappe',liste:FR.map(t=>({t})),change:i=>{fr=FR[i];peint()}});peint();
G.barre('#env',{travail:()=>'C\'est noté. Démonstration : rien n\'est envoyé.'});G.tenir({cible:'#vid',texte:'Vider le bureau',fait:()=>{r.v=[];peint()}});
// La couleur choisie dans le film gagne toute la page
const CO=[['#ff6a24','#17181b'],['#1c3fd0','#ffffff'],['#2fae3c','#17181b'],['#ffc61a','#17181b']];document.addEventListener('click',e=>{const t=e.target.closest('#fcou [role=tab]');if(t)met([...t.parentNode.querySelectorAll('[role=tab]')].indexOf(t))});const met=i=>{const s=document.documentElement.style;s.setProperty('--c',CO[i][0]);s.setProperty('--i',CO[i][1])};
const f=$('#film');G.tete({texte:'Un objet, une couleur',exemple:'souris',chercher:()=>[...['Clavier','Souris','Tour'].map((t,i)=>({t,s:'La gamme',m:'pc ordinateur objet',el:()=>document.querySelectorAll('.obj article')[i]})),...['Orange','Bleu','Vert','Jaune'].map((t,i)=>({t:'Bureau '+t.toLowerCase(),s:'Changer la couleur',m:'couleur',fait:()=>{document.querySelectorAll('#fcou [role=tab]')[i]?.click();met(i);scrollTo({top:f.offsetTop+(f.offsetHeight-innerHeight)*.97,behavior:G.calm?'auto':'smooth'})}}))]});''','film.js')
