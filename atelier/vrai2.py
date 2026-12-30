import json,re
from PIL import Image
X='/tmp/claude-0/s/937174112847/scratchpad/px/'
D={'montre':[('poignet','1401847','Montre à mouvement visible portée au poignet',[[.36,.44,'Mouvement visible'],[.21,.55,'Boîte en acier'],[.54,.55,'Bracelet en cuir']]),('mouvement','34182730','Pont doré et engrenages en gros plan',[[.61,.36,'Rubis'],[.46,.17,'Vis bleutée'],[.49,.90,'Roue dentée'],[.60,.27,'Pont strié']]),('aiguilles','34182727','Aiguilles au-dessus du mouvement',[[.72,.27,'Aiguilles dorées'],[.20,.50,'Grande roue'],[.56,.92,'Index dorés']])],
'clavier':[('bureau','17350361','Bureau avec clavier orange et blanc, souris et écran',[[.50,.55,'Clavier compact'],[.28,.68,'Repose-poignets en bois'],[.81,.79,'Souris sans fil'],[.75,.15,'Grand écran']]),('touches','10133432','Clavier aux touches pastel et souris blanche',[[.83,.40,'Molette de volume'],[.45,.41,'Touches douces'],[.40,.60,'Coque inclinée']]),('tour','10684919','Intérieur éclairé d\'une tour de PC',[[.90,.42,'Ventilateurs'],[.52,.45,'Mémoire lumineuse'],[.67,.50,'Câbles gainés']])],
'soin':[('lavande','6815653','Pot de crème en verre brun entouré de lavande',[[.42,.22,'Crème onctueuse'],[.42,.60,'Verre brun'],[.73,.50,'Couvercle vissé'],[.62,.85,'Brins de lavande']]),('baume','7796229','Pot de baume jaune sur une toile de lin',[[.52,.28,'Couvercle en métal'],[.52,.48,'Baume doré'],[.15,.63,'Bouton de rose']]),('atelier','11423198','Pot de crème et pommes de pin vus du dessus',[[.75,.41,'Pot ouvert'],[.53,.41,'Pomme de pin'],[.63,.19,'Senteur de forêt']])],
'boisson':[('sanguine','15229883','Tranches d\'oranges sanguines',[[.28,.36,'Orange sanguine'],[.71,.38,'Zeste'],[.17,.88,'Pulpe rouge']]),('framboises','3098664','Deux mains pleines de framboises',[[.52,.54,'Framboises mûres'],[.16,.40,'Feuilles du framboisier']]),('verre','5946617','Verre glacé avec un quartier d\'orange',[[.27,.24,"Quartier d'orange"],[.42,.45,'Glaçons'],[.42,.60,'Servi bien frais']])]}
T={'soin':'<h2>De la matière, et du temps</h2><p>Un pot, une cuillère, une odeur. On s\'approche pour voir ce qu\'il y a dedans.</p>','boisson':'<h2>D\'abord, le fruit</h2><p>On regarde de près avant d\'ouvrir la canette.</p>'}
for d,L in D.items():
    V=[]
    for f,i,alt,n in L:
        j=Image.open(X+i+'.jpg').convert('RGB');w,h=j.size
        if h>2100:w,h=round(w*2100/h),2100;j=j.resize((w,h),Image.LANCZOS)
        j.save(f'{d}/img/{f}.webp',quality=80,method=6);j.resize((800,round(h*800/w)),Image.LANCZOS).save(f'{d}/img/{f}-800.webp',quality=76,method=6);V.append(dict(f=f,w=w,h=h,alt=alt,d=n))
    p=d+'/index.html';s=open(p).read()
    if 'id="vrai"' in s:continue
    if d in T:t=T[d]
    else:m=re.search(r'<div class="f3t bs" data-a="0"[^>]*>(<h1>.*?</p>)</div>\n?',s,re.S);t=m[1];s=s.replace(m[0],'')
    sec=f'<section class="vr" id="vrai" aria-label="Photos et détails"><div class="vs"><div class="vt on">{t}</div></div></section>\n<script>window.VRAI={json.dumps(V,ensure_ascii=False,separators=(",",":"))}</script><script type="module" src="../commun/vrai.js"></script>\n'
    a=s.index('<div id="piste">') if d=='soin' else s.index('<section id="film"') if d=='boisson' else s.index('<section class="f3');s=s[:a]+sec+s[a:];s=re.sub(r'<link rel="preload" as="fetch"[^>]*>','',s)
    if 'commun/vrai.css' not in s:s=s.replace('<style>','<link rel="stylesheet" href="../commun/vrai.css">\n<style>',1)
    open(p,'w').write(s)
