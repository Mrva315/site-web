// Trois petits outils à essayer : ce que fait le client d'un côté arrive aussitôt de l'autre. Rien n'est envoyé ni enregistré.
{
const $=q=>document.querySelector(q),Z=$('#saas'),C=$('#sacl'),P=$('#sapr'),calm=G.calm,dit=t=>$('#sad').textContent=t;
const F=[
{t:'Commandes',nom:'Les Fleurs de Margaux',po:'400 1em Gabriela',v:'--c:#a9d8c0;--ci:#10362a;--ca:#b81d56;--cs:#fff;--pan:#fff;--pin:#10362a;--li:#10362a26'},
{t:'Rendez-vous',nom:'Maison Aubry',po:'400 1em Kalnia',v:'--c:#f2b3ba;--ci:#1b1215;--ca:#c8202f;--cs:#fff;--pan:#fff;--pin:#1b1215;--li:#1b121526'},
{t:'Tables',nom:'La Table de Marceau',po:'italic 500 1em "Playfair Display"',v:'--c:#2e0a10;--ci:#fff;--ca:#ffc4b8;--cs:#2e0913;--pan:#47141d;--pin:#fff;--li:#ffffff3d'}];
const B={champetre:'Le Champêtre',vif:'Le Vif',soleil:'Le Plein soleil'},img=b=>`<img src="img/v/sa-${b}.webp" alt="" width="110" height="110" decoding="async">`;
const H=['9 h 30','11 h','12 h 30','14 h 30','16 h','17 h 30'];
let k=0,no=3,choix='champetre',mien=null,cmd=[{id:1,b:'vif',h:'11 h',e:1},{id:2,b:'soleil',h:'16 h',e:0}];
let rdv={'9 h 30':'Coupe et coiffage','14 h 30':'Brushing'},he='11 h',monh=null;
let tab=[[2,1],[2,0],[2,0],[6,0],[2,0],[4,2],[4,0]].map(([n,e],i)=>({i,n,e,moi:false})),nb=2;
const cli=[
()=>`<div class="sa-ch" role="group" aria-label="Choisir un bouquet">${Object.keys(B).map(b=>`<button type="button" data-k="b-${b}" data-f="b" data-v="${b}" aria-pressed="${b==choix}">${img(b)}${B[b]}</button>`).join('')}</div><button type="button" class="sa-a" data-k="go" data-f="cmd"${cmd.length>4?' disabled':''}>Commander</button><p class="sa-et">${mien?(c=>!c?'Bouquet remis. Merci !':c.e?`${B[c.b]} est prêt, vous pouvez passer.`:`${B[c.b]} est en préparation.`)(cmd.find(c=>c.id==mien)):cmd.length>4?'Boutique complète pour ce matin.':''}</p>`,
()=>`<div class="sa-he" role="group" aria-label="Choisir une heure">${H.map(h=>`<button type="button" data-k="h-${h}" data-f="h" data-v="${h}" aria-pressed="${h==he}"${rdv[h]?' disabled':''}>${h}</button>`).join('')}</div><button type="button" class="sa-a" data-k="go" data-f="rdv"${he&&!rdv[he]?'':' disabled'}>Prendre rendez-vous</button><p class="sa-et">${monh?(rdv[monh]?`C'est réservé, à ${monh}.`:'Rendez-vous annulé, choisissez une autre heure.'):H.every(h=>rdv[h])?'Plus de place aujourd\'hui.':''}</p>`,
()=>{const l=tab.some(t=>!t.e&&t.n>=nb),m=tab.find(t=>t.moi);return`<div class="sa-he" role="group" aria-label="Nombre de personnes">${[2,4,6].map(n=>`<button type="button" data-k="n-${n}" data-f="n" data-v="${n}" aria-pressed="${n==nb}">${n} personnes</button>`).join('')}</div><button type="button" class="sa-a" data-k="go" data-f="tab"${l?'':' disabled'}>Réserver pour 20 h</button><p class="sa-et">${m&&l?`Table de ${m.n} réservée à 20 h.`:l?'':`Complet pour ${nb} personnes. Libérez une table, la place revient ici.`}</p>`}];
const pro=[
()=>`<p class="sa-p">Touchez le bouton quand un bouquet avance.</p><ul class="sa-li">${cmd.map(c=>`<li data-id="${c.id}">${img(c.b)}<span><b>${B[c.b]}</b><small>${c.e?'Prêt':'À préparer'}, retrait à ${c.h}</small></span><button type="button" class="sa-b${c.e?' ok':''}" data-k="c-${c.id}" data-f="av" data-v="${c.id}" aria-label="${B[c.b]} : ${c.e?'remis au client':'marquer comme prêt'}">${c.e?'Remis':'C\'est prêt'}</button></li>`).join('')||'<li style="display:block;padding-top:26px">Tout est parti. La prochaine commande s\'affichera ici.</li>'}</ul>`,
()=>`<p class="sa-p">Une heure prise disparaît du site du salon.</p><ul class="sa-ag">${H.map(h=>`<li data-id="${h}"><time>${h}</time><div class="${rdv[h]?h==monh?'nv':'pl':'li'}">${rdv[h]?`<span>${rdv[h]}</span><button type="button" data-k="a-${h}" data-f="an" data-v="${h}" aria-label="Annuler le rendez-vous de ${h}">Annuler</button>`:'Libre'}</div></li>`).join('')}</ul>`,
()=>`<p class="sa-p">Touchez une table : réservée, installés, puis libre.</p><div class="sa-pl">${tab.map(t=>`<button type="button" class="${t.n==2?'ro':t.n==6?'gr':''}" style="${t.n==4?'grid-column:span 3':t.n==6?'grid-column:span 4':''}" data-id="${t.i}" data-k="t-${t.i}" data-f="ta" data-v="${t.i}" data-e="${t.e}"><b>${t.n} places</b><span>${['Libre','20 h','Installés'][t.e]}</span></button>`).join('')}</div>`];
const peint=()=>{const f=document.activeElement?.dataset?.k,av=new Map([...P.querySelectorAll('[data-id]')].map(e=>[e.dataset.id,e.getBoundingClientRect().top]));
C.innerHTML=`<p class="sa-no" style="font:${F[k].po.replace(/"/g,"'")};font-size:27px">${F[k].nom}</p>`+cli[k]();P.innerHTML=`<p class="sa-no" style="font:${F[k].po.replace(/"/g,"'")};font-size:27px">${[cmd.filter(c=>!c.e).length+(cmd.filter(c=>!c.e).length>1?' bouquets':' bouquet')+' à préparer','La journée du salon','La salle, ce soir'][k]}</p>`+pro[k]();
if(f){const e=Z.querySelector(`[data-k="${f}"]`);(e&&!e.disabled?e:C.querySelector('.sa-a:not(:disabled),[data-k]:not(:disabled)'))?.focus({preventScroll:true})}
if(!calm)P.querySelectorAll('li[data-id]').forEach(e=>{const y=av.get(e.dataset.id),d=y==null?0:y-e.getBoundingClientRect().top;if(Math.abs(d)>1)e.animate([{transform:`translateY(${d}px)`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.8,.2,1)'})})};
// L'étiquette part du bouton du client et se pose dans l'outil
const vole=(txt,id)=>{const a=C.querySelector('[data-k=go]')?.getBoundingClientRect(),e=[...P.querySelectorAll('[data-id]')].find(x=>x.dataset.id==id);if(calm||!a||!e)return;const b=e.getBoundingClientRect(),v=document.createElement('div');v.className='sa-vol';v.textContent=txt;v.setAttribute('aria-hidden',true);Z.append(v);const w=v.offsetWidth,h=v.offsetHeight,x0=a.left+a.width/2-w/2,y0=a.top+a.height/2-h/2,x1=b.left+Math.min(b.width/2,190)-w/2,y1=b.top+b.height/2-h/2;
e.animate([{opacity:0,transform:'scale(.96)'},{opacity:1,transform:'none'}],{duration:300,delay:430,fill:'backwards',easing:'cubic-bezier(.2,.8,.2,1)'});
v.animate([{transform:`translate(${x0}px,${y0}px)`,easing:'cubic-bezier(.5,0,.2,1)'},{transform:`translate(${x1}px,${y1}px)`,opacity:1,offset:.86},{transform:`translate(${x1}px,${y1}px) scale(.9)`,opacity:0}],{duration:600}).finished.finally(()=>v.remove())};
const A={
b:v=>{choix=v;peint()},h:v=>{he=v;peint()},n:v=>{nb=+v;peint()},
cmd:()=>{if(cmd.length>4)return;const c={id:no++,b:choix,h:['12 h','14 h','15 h','17 h','18 h'][no%5],e:0};mien=c.id;cmd.unshift(c);peint();vole(B[c.b],c.id);dit(`Commande reçue : ${B[c.b]}, à préparer pour ${c.h}.`)},
av:v=>{const c=cmd.find(c=>c.id==v);if(c.e)cmd=cmd.filter(x=>x!=c);else c.e=1;peint();dit(c.e&&cmd.includes(c)?`${B[c.b]} est prêt.`:`${B[c.b]} est remis.`)},
rdv:()=>{if(!he||rdv[he])return;monh=he;rdv[he]='Réservé en ligne';he=H.find(h=>!rdv[h])||null;peint();vole('Rendez-vous, '+monh,monh);dit(`Rendez-vous reçu à ${monh}.`)},
an:v=>{delete rdv[v];if(!he)he=v;peint();dit(`Rendez-vous de ${v} annulé, l'heure est de nouveau libre.`)},
tab:()=>{const t=tab.filter(t=>!t.e&&t.n>=nb).sort((a,b)=>a.n-b.n)[0];if(!t)return;tab.forEach(x=>x.moi=false);t.moi=true;t.e=1;peint();vole(nb+' personnes, 20 h',t.i);dit(`Réservation reçue : ${nb} personnes à 20 h.`)},
ta:v=>{const t=tab[v];t.e=(t.e+1)%3;if(t.e!=1)t.moi=false;peint();dit(`Table de ${t.n} : ${['libre','réservée à 20 h','clients installés'][t.e]}.`)}};
Z.addEventListener('click',e=>{const b=e.target.closest('[data-f]');if(b)A[b.dataset.f](b.dataset.v)});
const mode=i=>{k=i;Z.style.cssText=F[i].v;peint();dispatchEvent(new Event('scroll'))};
G.onglets({cible:'#sat',nom:'Outil à essayer',liste:F.map(f=>({t:f.t})),change:mode});mode(0);
window.SAAS={get c(){return F[k].v.match(/--c:(#\w+)/)[1]},get i(){return F[k].v.match(/--ci:(#\w+)/)[1]}};
// Ce que l'on coche ici est déjà coché dans le devis
document.querySelectorAll('.bes li button').forEach(b=>b.addEventListener('click',()=>b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!='true')));
}
