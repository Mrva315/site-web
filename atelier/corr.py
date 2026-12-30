import re,json,glob
from PIL import Image
r_=lambda s,a,b:(s.replace(a,b,1) if a in s else (_ for _ in ()).throw(AssertionError(a[:70])))
# 1. lecteur : un seul fichier par film, reçu au fil de l'eau ; fondu continu entre deux images
p='commun/realite.js';s=open(p).read()
s=r_(s,"const decode=k=>{if(B.has(k))return;","let pq=0;const paquet=async s=>{const r=await fetch(`img/film/${dos}.bin`);if(!r.ok||!r.body)throw 0;const R=r.body.getReader();let u=new Uint8Array(4e6),n=0,T=null,z=0,i=0;for(;;){const{done,value:v}=await R.read();if(s!=serie){R.cancel();return}if(done)break;if(n+v.length>u.length){const w=new Uint8Array(Math.max(u.length*2,n+v.length));w.set(u);u=w}u.set(v,n);n+=v.length;if(!T&&n>=4){const l=new DataView(u.buffer).getUint32(0,true);if(n>=4+l){T=JSON.parse(new TextDecoder().decode(u.subarray(4,4+l)));z=4+l}}let neuf=false;while(T&&i<T.length&&n>=z+T[i][1]){F[T[i][0]]=Promise.resolve(new Blob([u.slice(z,z+T[i][1])],{type:'image/webp'}));z+=T[i][1];i++;neuf=true}if(neuf){sale=true;reveille()}}};\nconst decode=k=>{if(B.has(k)||pq&&rang[k]!=null&&!F[k])return;")
s=r_(s,"garde=-1;decode(I[0][1]);await lit","garde=-1;if(!o.dossier){pq=1;try{await paquet(s);for(const k of o.fins||[])if(s==serie)await lit(k);return}catch{if(s!=serie)return;pq=0}}decode(I[0][1]);await lit")
s=r_(s,":sm((p-I[n][0])/(I[b][0]-I[n][0]),.3,.7)",":cl((p-I[n][0])/(I[b][0]-I[n][0]))")
s=r_(s,"{rootMargin:'150% 0px'}","{rootMargin:'600% 0px'}")
open(p,'w').write(s)
# 2. photos : plus légères, sans découpe à chaque image
p='commun/vrai.js';s=open(p).read()
s=r_(s,"PAS=.62","PAS=.5,BASE=.75").replace("T+=1+d.d.length*PAS","T+=BASE+d.d.length*PAS")
s=re.sub(r'srcset="img/\$\{d\.f\}-800.*?sizes="[^"]*"','srcset="img/${d.f}-800.webp 800w,img/${d.f}-m.webp 1100w,img/${d.f}.webp ${d.w}w" sizes="(max-width:860px) 366px,100vw"',s)
s=r_(s,"""${i?' loading="lazy"':' fetchpriority="high"'}""","""${i?'':' fetchpriority="high"'}""")
s=re.sub(r"o\.c\.style\.clipPath=.*?:'none';","const m=i&&t<.45?(100-dx(cl(t/.42))*100).toFixed(2):'0';if(o.m!==m){o.m=m;o.c.style.transform=`translate3d(0,${m}%,0)`}",s)
s=s.replace("p<o.b+.55","p<o.b+.46").replace("(t-.45)/PAS","(t-.38)/PAS").replace("(i&&t<.45?(1-dx(cl(t/.45)))*.14:0)","0").replace("p<.4)","p<.3)").replace("(T+.6)","(T+.45)+.55")
s=s.replace("S.style.height=(T+.45)+.55*100","S.style.height=(T+1)*100")
s+="// Les photos suivantes sont décodées à l'avance, pour ne pas bloquer le défilement\nP.forEach(o=>o.z.firstElementChild.decode?.().catch(()=>{}));\n"
open(p,'w').write(s)
c=open('commun/vrai.css').read().replace("will-change:clip-path","will-change:transform;backface-visibility:hidden;contain:strict");open('commun/vrai.css','w').write(c)
# 3. moitié moins de détails nommés
for f in glob.glob('*/index.html'):
    s=open(f).read();m=re.search(r'window\.VRAI=(\[.*?\])</script>',s)
    if not m:continue
    V=json.loads(m[1]);d=f.split('/')[0]
    for i,v in enumerate(V):
        v['d']=v['d'][:2 if i==0 else 1];j=Image.open(f"{d}/img/{v['f']}.webp").convert('RGB');j.resize((1100,round(1100*j.height/j.width)),Image.LANCZOS).save(f"{d}/img/{v['f']}-m.webp",quality=76,method=6)
    s=s.replace(m[0],'window.VRAI='+json.dumps(V,ensure_ascii=False,separators=(',',':'))+'</script>');open(f,'w').write(s)
p='clavier/film.js';s=open(p).read();s=re.sub(r"noms:\[\[.*?\]\],","noms:[[.27,.32,.60,.33,.42,.22,'Touches'],[.34,.39,.70,.86,.5,.46,'Coque lumineuse']],",s,1);open(p,'w').write(s)
p='soin/film.js';s=open(p).read();s=re.sub(r"noms:\[\[.*?\]\],","noms:[[.25,.34,.72,.40,.5,.30,'Couvercle doré'],[.70,.80,.72,.45,.5,.30,'Flacon en verre']],",s,1);open(p,'w').write(s)
p='boisson/index.html';s=open(p).read();s=re.sub(r"noms:\[\[.*?\]\],","",s,1);open(p,'w').write(s)
p='montre/film.js';s=open(p).read();s=r_(s,"LG=NOMS.map(([t,s])=>{","LG=NOMS.map(([t,s],i)=>{").replace("st.append(d);return{d,s}","st.append(d);if(i%2)d.style.display='none';return{d,s}");open(p,'w').write(s)
c=open('commun/film3d.css').read().replace("*1.55)}","*1.2)}");open('commun/film3d.css','w').write(c)
