import re
from PIL import Image,ImageEnhance,ImageFilter
B='/tmp/claude-0/s/937174112847/scratchpad/bl/'
V={'montre':'rl/montre-l/047','immobilier':'r/immo-l/022','restaurant':'rl/restaurant-l/016','soin':'rl/soin-l/025','sport':'rl/sport-l/044','fleuriste':'rl/fleuriste-l/020','bijoux':'rl/bijoux-l-v/00','barbier':'rl/barber-l/044','clavier':'rl/clavier-l/049','boisson':'rl/boisson-l/013'}
for k,f in V.items():
    i=Image.open(B+f+'.png').convert('RGB');w=int(i.height*1.6);x=(i.width-w)*{'bijoux':10,'sport':7,'barbier':8,'fleuriste':7}.get(k,6)//10;i=i.crop((x,0,x+w,i.height)).resize((1008,630),Image.LANCZOS);i=ImageEnhance.Color(ImageEnhance.Contrast(i).enhance(1.05)).enhance(1.07).filter(ImageFilter.UnsharpMask(1,55,2));i.save(f'img/v/une-{k}.webp',quality=80,method=6);i.resize((640,400),Image.LANCZOS).save(f'img/v/une-{k}-s.webp',quality=76,method=6)
s=open('index.html').read();st=s.index('<style>')+7;en=s.index('</style>',st);css=s[st:en]
g=lambda a,b:css[css.index(a):css.index(b)]
neuf=g(':root{color-scheme','/* Aperçu vivant')
neuf=neuf.replace("header.hu{transition:background .9s ease,color .4s}\n",'').replace('.sce .cta:focus-visible{outline-color:var(--i)}','')
neuf+="""/* Accueil : une phrase, deux boutons, puis les sites */
.hero{background:var(--t);padding:clamp(44px,8vw,112px) var(--g) clamp(40px,6vw,84px)}
.hero h1{font-size:clamp(44px,7.4vw,112px);line-height:.98;max-width:9em}.hero p{font-size:clamp(19px,1.7vw,24px);line-height:1.45;max-width:34ch;margin:22px 0 30px}.bt{display:flex;flex-wrap:wrap;gap:12px}
.cta.cl{background:transparent;color:var(--k);box-shadow:inset 0 0 0 2px var(--k)}.cta.cl:hover{background:var(--k);color:#fff}
#sites{padding:clamp(56px,8vw,120px) var(--g);background:#fff}#sites .in{max-width:1400px;margin:auto}#sites h2{margin-bottom:clamp(26px,4vw,54px)}
#gr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(34px,4.4vw,68px) clamp(18px,2.6vw,40px)}
#gr a{display:block;color:inherit;text-decoration:none;border-radius:16px}#gr .im{display:block;aspect-ratio:16/10;border-radius:16px;overflow:hidden;background:var(--b)}#gr img{width:100%;height:100%;object-fit:cover;transition:transform .7s var(--e)}
#gr b{display:block;font:var(--f);font-stretch:var(--fs,100%);font-size:clamp(25px,2.6vw,38px);line-height:1.2;margin-top:16px}#gr small{display:block;font-size:17px;line-height:1.5;margin-top:3px}
@media(hover:hover){#gr a:hover img{transform:scale(1.035)}#gr a:hover b{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}}
"""
fa=g('/* Ce que je fais */','/* Les dix scènes */');neuf+=fa
fi=css[css.index('.fin{position:relative'):css.index('@media(max-width:860px){\n header{gap:16px')];neuf+=fi.replace('.fin ul{','.fin ul:empty{display:none}.fin ul{')
neuf+="""@media(max-width:860px){header{gap:16px;white-space:nowrap}header .w{font-size:18px;font-stretch:112%}header a{font-size:16px}.fais li{grid-template-columns:minmax(0,1fr);padding:20px 0;min-height:0}.fais .w{white-space:normal}}
@media(max-width:640px){#gr{grid-template-columns:minmax(0,1fr)}.bt .cta{flex:1 1 100%;justify-content:center}.cta:hover{padding:0 28px}}
"""
neuf+=css[css.index('/* Petit téléphone : le bouton'):css.index('/* Gestes : réglages')]
neuf+=":root{--g-acc:#111214;--g-encre:#111214;--g-doux:color-mix(in srgb,currentColor 10%,transparent)}#vid{margin-top:14px}#vid .g-ten{font-size:15px}.rc .cta{--g-barre:#fff}\n"
s=s[:st]+'\n'+neuf+s[en:]
# contenu
a=s.index('<section class="hero" id="haut">');b=s.index('<section class="fais"')
h1=re.search(r'<h1>.*?</h1>',s[a:b])[0]
s=s[:a]+f'<section class="hero" id="haut">{h1}<p>Création de sites vitrines pour les professionnels et les particuliers.</p><div class="bt"><a class="cta" href="#sites">Voir les sites</a><button type="button" class="cta cl" data-devis style="border:0">Faire mon devis</button></div></section>\n\n<section id="sites"><div class="in"><h2>Dix sites à visiter</h2><div id="gr"></div></div></section>\n\n'+s[b:]
s=s.replace('<div id="sites"></div>\n','').replace('<nav id="pts" aria-label="Aller à un site"></nav>\n','')
s=s.replace('<li tabindex="0" data-d="photo"><span class="w">De vraies photos</span><p>Pas d\'images fabriquées. Si vous avez vos propres photos, c\'est encore mieux.</p>','<li><span class="w">De belles images</span><p>Chaque scène est préparée comme une photo de magazine. Si vous avez vos propres photos, elles passent en premier.</p>')
s=re.sub(r'<li tabindex="0" data-d="\w+">','<li>',s)
s=s.replace('<a href="#haut">Les sites</a><a href="#fais">Ce que je fais</a><a href="#sites">Dix exemples</a>','<a href="#sites">Les sites</a><a href="#fais">Ce que je fais</a>')
# script
i=s.index("const $=i=>document.getElementById(i),calm");S0=s.index('const S=[',i);S1=s.index('];',S0)+2
liste=s[S0:S1];U=re.search(r"const U=\{.*?\};",s)[0];T=re.search(r"const TEINTE=\[.*?\]",s)[0]
D0=s.index('// Devis. TARIFS');D1=s.index("let wake=()=>{}");M=s[s.index('const MOTS='):s.index('G.tete(')];V0=s.index("G.tenir({cible:'#vid'");V1=s.index('// « Ce que je fais »');fin=s.index('\n}\n</script>',V1)
js="const $=i=>document.getElementById(i),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;\n"+U+"\n// clé, métier, enseigne, titre, forme, fond, encre, accent, encre sur accent, police, réglages, texte\n"+liste+"""
const vars=s=>`--b:${s[5]};--f:${s[9].replace(/"/g,"'")};${s[10]}`;
$('gr').innerHTML=S.map((s,i)=>`<a id="s-${s[0]}" href="${U[s[0]]}" style="${vars(s)}"><span class="im"><img src="img/v/une-${s[0]}.webp" srcset="img/v/une-${s[0]}-s.webp 640w,img/v/une-${s[0]}.webp 1008w" sizes="(max-width:640px) 92vw,44vw" width="1008" height="630" alt="" decoding="async"${i<2?'':' loading="lazy"'}></span><b>${s[2]}</b><small>${s[1]}. ${s[11]}</small></a>`).join('');
"""+T+";\n"+s[D0:D1]+M+"""G.tete({texte:'Métier, ambiance, couleur',exemple:'rose',chercher:()=>S.map(s=>({t:s[1],s:s[2].replace('&amp;','&'),m:MOTS[s[0]],fait:()=>$('s-'+s[0]).scrollIntoView({block:'center',behavior:calm?'auto':'smooth'})}))});
"""+s[V0:V1].rstrip()
s=s[:i]+js+s[fin:]
s=re.sub(r'<link rel="preload" as="image" href="barber/img/e/[^>]*>\n','',s)
s=s.replace("Un écran panoramique en trois dimensions fait tourner dix sites :","Dix sites d'exemple :").replace("Chaque site a sa scène en couleur, sur ordinateur et téléphone, avec un lien. Fond clair dont la teinte change avec chaque site.","Une page simple, une image et un lien par site.")
for k,t in {'restaurant':"Les garnitures s\\\\'envolent, puis chacun compose sa pizza.",'sport':'Les disques glissent sur la barre, puis elle se soulève.','fleuriste':"Une rose s\\\\'ouvre au fil de la page.",'bijoux':'La bague se démonte, et on entre dans la pierre.','barbier':"Le fauteuil tourne, puis chacun choisit le sien.",'boisson':"Trois ambiances du soir, puis la plongée dans la canette.",'immobilier':"Un immeuble sort de terre, puis on entre dans l\\\\'appartement."}.items():
    s=re.sub(r"(\n\['"+k+r"'.*?,')((?:[^'\\]|\\.)*)('\](?:,|;))",lambda m:m[1]+t.replace('\\\\','\\')+m[3],s,count=1)
open('index.html','w').write(s)
