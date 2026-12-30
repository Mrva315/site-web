import re,glob,os,json
from PIL import Image
def r(s,a,b):
    assert a in s,a[:80];return s.replace(a,b,1)
B='/tmp/claude-0/s/937174112847/scratchpad/bl/rp/vol/';os.makedirs('commun/vol',exist_ok=True)
for f in glob.glob(B+'*.png'):Image.open(f).convert('RGBA').save('commun/vol/'+os.path.basename(f)[:-4]+'.webp',quality=84,alpha_quality=90,method=6)
p='commun/realite.js';s=open(p).read()
# plus de fondu : une seule image nette à la fois
a=s.index('let f=b==n?0:');b=s.index('for(const k of[n,b,n+2*sens');s=s[:a]+'f=0;if(b!=n&&p-I[n][0]>(I[b][0]-I[n][0])/2)n=b;'+s[b:]
a=s.index('let pause=false;if(e.im)');b=s.index('const kf=o.fins?',a);s=s[:a]+'const pause=false;'+s[b:]
s=r(s,"while(n<M-1&&I[n+1][0]<=p+1e-6)n++;while(n>0&&I[n][0]>p+1e-6)n--;","while(n<M-1&&I[n+1][0]<=p+1e-6)n++;while(n>0&&I[n][0]>p+1e-6)n--;const n0=n;")
# noms retirés, caméra plus vive et pièces qui volent
a=s.index('// Le nom de chaque détail');b=s.index('o.monte?.(e);e.refaire');s=s[:a]+"""// Mouvement de caméra ajouté au film, et petites pièces qui traversent l'écran
const VO=o.vol&&!calm?Array.from({length:o.nb||11},(_,i)=>{const g=new Image;g.src='../commun/vol/'+o.vol[i%o.vol.length]+'.webp';g.alt='';g.className='vo3';C.after(g);const h=k=>{const s=Math.sin(i*127.1+k*311.7)*43758.5453;return s-Math.floor(s)};return{g,a:i*2.4+h(1),r:.32+h(2)*.4,d:h(3),v:1.5+h(4)*.9,t:.6+h(5)*.8,s:h(6)>.5?1:-1}}):[];
let vt='';const camera=()=>{if(!o.vol&&!o.vie||calm)return;const p=e.p,w=sm(p,0,.12)*(1-sm(p,.76,.86)),c=w>.002?`translate3d(${(Math.sin(p*9.1)*2.6*w).toFixed(2)}%,${(Math.sin(p*7.3+1)*1.8*w).toFixed(2)}%,0) rotate(${(Math.sin(p*6.4)*1.5*w).toFixed(3)}deg) scale(${(1+w*(.1+.06*Math.sin(p*12.5))).toFixed(4)})`:'none';if(c!=vt){vt=c;C.style.transform=c}
const m=Math.min(e.W,e.H);for(const v of VO){const q=(p*v.v+v.d)%1,vis=w>.03&&p>0;if(!vis){if(v.on!==false){v.on=false;v.g.style.visibility='hidden'}continue}if(!v.on){v.on=true;v.g.style.visibility='visible'}const z=q*q*q,R=(v.r+z*1.15)*m*(e.pc?.95:.8),k=(.1+z*1.25)*v.t,op=Math.min(1,q*4)*(1-sm(q,.86,1))*w,X=e.W*(e.pc?.62:.5)+Math.cos(v.a)*R*(e.pc?1.25:.72),Y=e.H*(e.pc?.5:.36)+Math.sin(v.a)*R*1.05;v.g.style.transform=`translate3d(${X.toFixed(1)}px,${Y.toFixed(1)}px,0) translate(-50%,-50%) rotate(${(p*v.s*420+v.a*57).toFixed(1)}deg) scale(${k.toFixed(3)})`;v.g.style.opacity=op.toFixed(3)}};
"""+s[b:]
s=s.replace('nomme();','camera();');open(p,'w').write(s)
V={'sport':['sport-0','sport-1','sport-2'],'barber':['barber-0','barber-1','barber-2'],'fleuriste':['fleuriste-0','fleuriste-1','fleuriste-2'],'bijoux':['bijoux-0','bijoux-1','bijoux-2'],'restaurant':['restaurant-0','restaurant-1','restaurant-2','restaurant-1'],'montre':['montre-0','montre-1','montre-2','montre-3'],'soin':['fleuriste-1','fleuriste-0'],'clavier':['clavier-0','clavier-1','clavier-2']}
for d,v in V.items():
    p=d+'/film.js';s=open(p).read();s=re.sub(r"noms:\[\[.*?\]\],",'',s,count=1);s=r(s,'ouv:14,','ouv:14,vol:'+json.dumps(v)+(',nb:8,' if d in('sport','barber') else ','));open(p,'w').write(s)
p='immobilier/film.js';s=open(p).read();s=r(s,'n:50,','n:50,vie:1,');open(p,'w').write(s)
# la montre : plus d'étiquettes
p='montre/film.js';s=open(p).read();a=s.index('const st=e.S.querySelector');b=s.index("G.onglets",a);s=s[:a]+s[b:];a=s.index(',\nmaj(e){');s=s[:a]+'});\n';s=re.sub(r"// Point d'accroche.*?\nconst PT=.*?\n",'',s,flags=re.S);s=s.replace('let LG=[];','').replace(',sm,cl}','}');open(p,'w').write(s)
c=open('commun/film3d.css').read()
c+="\n/* Pièces en vol, titres plus grands */\n.vo3{position:absolute;left:0;top:0;width:min(46vmin,380px);aspect-ratio:1;z-index:2;pointer-events:none;visibility:hidden;will-change:transform,opacity}.f3s{contain:paint}\n@media(min-width:861px){.f3.reel .f3t h2{font-size:clamp(48px,6vw,96px)}}@media(max-width:860px) and (orientation:portrait){.f3.reel .f3t h2{font-size:clamp(38px,11.5vw,56px)}}\n";open('commun/film3d.css','w').write(c)
# photos : plus aucun nom, trois plans qui s'enchaînent
p='commun/vrai.js';s=open(p).read();s=re.sub(r"\$\{d\.d\.map\(.*?\.join\(''\)\}",'',s);a=s.index('o.n.forEach((n,j)=>');b=s.index('});if(tete)',a);s=s[:a]+s[b:];s=s.replace(",n:[...c.querySelectorAll('.vn')]",'').replace('PAS=.5,BASE=.75','PAS=.42,BASE=.6').replace("on s'approche de chaque détail, et son nom apparaît","on s'approche de chaque détail");open(p,'w').write(s)
c=open('commun/vrai.css').read();a=c.index('.vn{');b=c.index('.vs::after');c=c[:a]+c[b:];c=re.sub(r"\.vn b\{font-size:17px\}",'',c);c=re.sub(r"\n?\.vn\.bas.*",'',c);c=re.sub(r"\n?\.f3 \.vn.*",'',c);c=c.replace('.vn *,.vn::before,','').replace(', avec le nom de chaque détail','');open('commun/vrai.css','w').write(c)
p='immobilier/index.html';s=open(p).read();s=s.replace("Faites défiler : on s'approche, et chaque détail porte son nom.","De la terrasse à la cuisine, on entre en faisant défiler.");open(p,'w').write(s)
