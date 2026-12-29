import re
from PIL import Image
for k,d,L in(('w','montre',(0,16,49)),('z','soin',(0,25,49)),('k','clavier',('049','bleu','vert'))):
    for i,n in enumerate(L):
        f=n if isinstance(n,str) else f'{n:03d}';a=Image.open(f'{d}/img/film/l/{f}.webp').convert('RGB');h=a.height;w=int(h*1.6);x=(a.width-w)*(6 if d!='montre' else 5)//10;a.crop((x,0,x+w,h)).resize((1000,625)).save(f'img/v/{k}-{i}.webp',quality=80,method=6)
f='index.html';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70];s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r('architecte, immobilier, restaurant, coiffure, sport, fleuriste, bijoux, barbier, automobile, boisson','montre, immobilier, restaurant, soins, sport, fleuriste, bijoux, barbier, clavier, boisson')
# styles : trois photos plein cadre qui se relaient
a=s.index('/* Architecte : du plan');b=s.index('\n',s.index('.architecte .a3{'))+1;reste=s[a:b];s=s[:a]+"/* Montre, soin, clavier : trois photos plein cadre qui se relaient */\n.montre .om,.clavier .om{background:linear-gradient(90deg,#0c0c0dd0,transparent 62%)}.soin .om{background:linear-gradient(90deg,#fff9 10%,transparent 60%)}.montre .h,.clavier .h{color:#fff;width:40cqw}.soin .h{width:36cqw}\n"+s[b:]
r('.architecte .n,.immobilier .n,.automobile .n{background:#fff;color:#111}','.immobilier .n,.soin .n{background:#fff;color:#111}.montre .n,.clavier .n{background:#0d0d0c;color:#fff}')
r('/* Coiffure, bijoux, automobile :','/* Bijoux :')
i=s.index('.coiffure .sl{');s=s[:i]+s[s.index('\n',i)+1:]
i=s.index('.automobile .sl{');s=s[:i]+s[s.index('\n',i)+1:]
r('.sport .m,.automobile .m{','.sport .m{')
r("architecte:'architecte/',","montre:'montre/',");r("coiffure:'coiffure/',","soin:'soin/',");r("automobile:'concessionnaire/',","clavier:'clavier/',")
def ligne(k,n):
    global s
    i=s.index(f"\n['{k}',")+1;j=s.index('\n',i);s=s[:i]+n+s[j:]
ligne('architecte',"['montre','Montre','Delorme &amp; Vasseur','Regardez dedans','split','#0d0d0c','#ffffff','#ffe600','#111','500 1em Jost','--z:6.4cqw','La montre s\\'ouvre pièce par pièce, puis elle se referme.'],")
ligne('coiffure',"['soin','Soins','Maison Aubry','Une crème qui sent le jardin','split','#f2b3ba','#1b1215','#c8202f','#fff','400 1em Kalnia','--z:4.8cqw;--br:3cqw','Cinq flacons défilent, et toute la page prend leur couleur.'],")
ligne('automobile',"['clavier','Clavier et PC','Fontanel','Un clavier qui a du répondant','split','#ff6a24','#17181b','#17181b','#fff','italic 700 1em Saira','--tz:.92;--z:5cqw;--fs:125%;--ls:-.025em','Le clavier s\\'ouvre en couches, puis le bureau change de couleur.'],")
ph=lambda k:f"o=>[0,1,2].slice(0,o?1:3).map(i=>`<div class=\"sl\">${{im('{k}-'+i,'all')}}</div>`).reverse().join('')+'<i class=\"om\"></i>',"
for k,n,p in(('architecte','montre','w'),('coiffure','soin','z'),('automobile','clavier','k')):
    i=s.index(f"\n{k}:o=>")+1;j=s.index('\n',i);s=s[:i]+f"{n}:"+ph(p)+s[j:]
s=re.sub(r"const CO=\[\[.*?\]\],BI=","const BI=",s,count=1);s=re.sub(r",AU=\[\[.*?\]\];",";",s,count=1)
r("const REPOS={architecte:.44,","const REPOS={");r("${s[0]=='automobile'?'':`<span class=\"h\">${s[3]}</span>`}",'<span class="h">${s[3]}</span>')
r("const CAT={architecte:1,","const CAT={montre:0,");r("coiffure:1,sport","soin:0,sport");r("automobile:0,","clavier:0,")
r("/coiffure|bijoux|automobile|boisson/","/montre|soin|bijoux|clavier|boisson/");r("k.contains('coiffure')","k.contains('soin')")
r("architecte:'maison plan moderne épuré gris jaune blanc'","montre:'horloger horlogerie cadran luxe noir jaune gris élégant'");r("coiffure:'salon cheveux coupe rose doux violet orange'","soin:'cosmétique beauté crème produit rose doux violet miel'");r("automobile:'voiture garage concessionnaire orange bleu vert jaune dynamique'","clavier:'informatique ordinateur souris gaming orange bleu vert jaune dynamique'")
r("const TEINTE=['#e9e9e4',","const TEINTE=['#ece9d8',")
open(f,'w').write(s)
