import re
D={'sport':('#formules','Découvrir les formules','Trois coins, une seule salle',"La fonte, le sac, le tapis. On passe de l'un à l'autre, un coach n'est jamais loin."),
'barber':('#contact','Passer au shop',"L'enseigne tourne, on est là","Pas besoin d'appeler. Si elle tourne, un fauteuil se libère."),
'fleuriste':('#bq','Choisir un bouquet','Tout commence en vrac',"Dahlias, gerberas, tournesols. On pioche dans les seaux, puis on serre les tiges."),
'bijoux':('#collection','Voir la collection','Trois pièces, à tourner dans la main','Une bague, un bracelet, un pendentif. Faites-les pivoter, regardez dessous.')}
R={}
for d,(l,c,h2,p2) in D.items():
    f=d+'/index.html';s=open(f).read()
    a=s.index('<section class="f3" id="film"');b=s.index('</section>',a)+10
    if s[a-9:a]=='<!--f3-->':a-=9;b+=10
    film=s[a:b];s=s[:a]+s[b:].lstrip('\n')
    m=re.search(r'<h1>(.*?)</h1>(\s*(?:<div>)?)<p>(.*?)</p>',s,re.S);h,mid,p=m.groups();print(d,h,'|',p)
    s=s[:m.start()]+f'<h2>{h2}</h2>{mid}<p>{p2}</p>'+s[m.end():]
    k=film.index('<div class="f3t');film=film[:k]+f'<article class="f3t tete" data-a="0" data-b=".11"><h1>{h}</h1><p>{p}</p><a class="cta" href="{l}">{c}</a></article>\n'+film[k:]
    film=film.replace(' en trois dimensions','').replace(', en trois dimensions','')
    if d=='fleuriste':
        a=s.index('<header>',s.index('id="gs"'));b=s.index('</header>',a)+9;he=s[a:b];s=s[:a]+s[b:];i=s.index('<section id="gat"');s=s[:i]+he+'\n'+film+'\n'+s[i:];s=s.replace('#gs header{','header{')
    else:i=s.index('<main>')+6;s=s[:i]+'\n'+film+s[i:]
    pre='<link rel="modulepreload" href="../commun/realite.js"><link rel="preload" as="fetch" crossorigin href="img/film/p/000.webp" media="(max-aspect-ratio:95/100)"><link rel="preload" as="fetch" crossorigin href="img/film/l/000.webp" media="(min-aspect-ratio:95/100)">'
    s=re.sub(r'(<link rel="modulepreload"[^>]*>\n?)+',pre+'\n',s,count=1) if 'modulepreload' in s else s.replace('<style>',pre+'\n<style>',1)
    # les règles écrites pour le grand titre d'origine suivent le nouveau sous-titre
    s=s.replace('#stg h1','#stg h2').replace('.vit h1','.vit h2').replace('.tx>h1','.tx>h2').replace('.gt h1','.gt h2').replace('.gt>h1','.gt>h2').replace('.hero h1','.hero h2')
    open(f,'w').write(s)
s=open('fleuriste/bouquet.js').read();s=s.replace("'#gs header'","'body>header'");open('fleuriste/bouquet.js','w').write(s)
