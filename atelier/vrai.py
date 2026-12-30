import json,re
from PIL import Image
D={'immobilier':[('villa','Villa blanche à deux étages avec piscine',[[.52,.17,'Toit débordant en bois'],[.36,.49,'Grande baie vitrée'],[.33,.80,'Piscine de nage']]),('salon','Salon ouvert sur la cuisine',[[.24,.76,"Canapé d'angle"],[.86,.35,'Mur en bois'],[.50,.47,'Cuisine ouverte']]),('cuisine','Cuisine claire avec îlot central',[[.48,.31,'Suspensions noires'],[.50,.60,'Îlot central'],[.49,.76,'Tabourets en chêne']])],
'sport':[('barre','Une personne soulève une barre au sol',[[.29,.63,'Disque en fonte'],[.57,.44,'Barre olympique'],[.52,.63,'Appuis stables']]),('haltere','Main serrée sur une barre',[[.57,.44,'Prise ferme'],[.27,.79,'Chaussure à plat'],[.80,.28,'Disque chargé']]),('rack','Rangée d\'haltères',[[.38,.44,"Rangée d'haltères"],[.40,.10,'Poids lourds'],[.73,.42,'Espace libre']])],
'barber':[('salle','Salon de barbier en brique avec trois fauteuils',[[.50,.20,'Lampes industrielles'],[.42,.45,'Murs en brique'],[.52,.78,'Fauteuils anciens']]),('fauteuil','Fauteuil de barbier en cuir brun',[[.50,.12,'Appuie-tête'],[.51,.30,'Cuir capitonné'],[.52,.68,'Repose-jambes en acier']]),('produits','Coupe-chou, ciseaux, peigne et cire',[[.73,.24,'Coupe-chou'],[.58,.26,'Ciseaux'],[.38,.56,'Peigne en bois'],[.50,.73,'Cire coiffante']])],
'fleuriste':[('boutique','Devanture de fleuriste',[[.10,.55,'Ardoise du jour'],[.55,.52,'Bouquets du matin'],[.63,.80,'Roses prêtes à offrir']]),('nuit','Bouquet de roses et feuillages',[[.40,.69,'Rose de jardin'],[.17,.30,'Eucalyptus'],[.54,.76,'Baies roses'],[.62,.33,'Astrance']]),('dahlia','Dahlia rose et blanc',[[.52,.50,'Cœur encore fermé'],[.80,.38,'Pétales ourlés de violet']])],
'bijoux':[('amethyste','Bague en or rose avec une pierre rose',[[.45,.31,'Pierre centrale'],[.66,.29,'Entourage de petites pierres'],[.70,.64,'Anneau en or rose']]),('pierres','Quatre pierres bleues taillées',[[.28,.43,'Taille ronde'],[.47,.37,'Facettes du dessous'],[.66,.68,'Reflets bleus']]),('ecrin','Trois bagues dans un écrin',[[.17,.40,'Motif cœur'],[.50,.40,'Motif étoile'],[.80,.41,'Pierres en ligne'],[.40,.62,'Écrin en velours']])],
'restaurant':[('platp1','Saumon rôti, légumes et œufs dans un bol',[[.52,.40,'Saumon rôti'],[.28,.22,'Œuf mollet'],[.84,.42,'Maïs doux'],[.40,.84,'Chou rouge']]),('ribs','Travers de porc et accompagnements',[[.62,.66,'Travers laqué'],[.24,.38,'Sauce maison'],[.24,.62,'Tomates fraîches']]),('chef','Un chef dresse une assiette sous les lampes',[[.17,.40,'Lampe chauffante'],[.42,.68,'Dressage à la pince'],[.55,.88,'Assiette du soir']])]}
T={'immobilier':('Une villa, pièce par pièce','Faites défiler : on s\'approche, et chaque détail porte son nom.')}
for d,L in D.items():
    V=[]
    for f,alt,n in L:w,h=Image.open(f'{d}/img/{f}.webp').size;V.append(dict(f=f,w=w,h=h,alt=alt,d=n))
    p=d+'/index.html';s=open(p).read()
    if 'id="vrai"' in s:continue
    m=re.search(r'<article class="f3t tete"[^>]*>(.*?)</article>\n?',s,re.S)
    if m:t=m[1];s=s.replace(m[0],'')
    else:t=f'<h2>{T[d][0]}</h2><p>{T[d][1]}</p>'
    sec=f'<section class="vr" id="vrai" aria-label="Photos et détails"><div class="vs"><div class="vt on">{t}</div></div></section>\n<script>window.VRAI={json.dumps(V,ensure_ascii=False,separators=(",",":"))}</script><script type="module" src="../commun/vrai.js"></script>\n'
    a=s.index('<section class="f3');a=a-9 if s[a-9:a]=='<!--f3-->' else a;s=s[:a]+sec+s[a:]
    s=s.replace('<link rel="stylesheet" href="../commun/film3d.css">','<link rel="stylesheet" href="../commun/film3d.css"><link rel="stylesheet" href="../commun/vrai.css">',1);s=re.sub(r'<link rel="preload" as="fetch"[^>]*>','',s)
    assert 'vrai.css' in s,d;open(p,'w').write(s)
