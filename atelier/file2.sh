cd "$(dirname "$0")"; P=../bv/bin/python
O(){ SITE=$1 ORI=$2 VAR=$3 $P rend.py objets r/$1$3$8-$2 $4 $5 $6 18 $7 2>&1 | grep --line-buffered -E "IMG|Error" >> log.txt; }
$P rend.py immo r/immo-p 1 560 1120 16 50 2>&1 | grep --line-buffered -E "IMG|Error" >> log.txt
for s in montre soin restaurant clavier; do O $s p "" 1 560 1120 50; done
$P rend.py immo r/immo-l 0 1120 630 16 50 2>&1 | grep --line-buffered -E "IMG|Error" >> log.txt
for s in montre soin restaurant clavier; do O $s l "" 0 1120 630 50; done
for v in p,1,560,1120 l,0,1120,630; do IFS=, read o q w h <<< $v
 for c in c0 c1; do O montre $o $c $q $w $h 1.0; done
 for c in bleu vert jaune; do O clavier $o $c $q $w $h 1.0; done
 for g in nu g_mozza g_tomate g_basilic g_olive g_champignon g_jambon; do O restaurant $o $g $q $w $h -1.0; done; done
O montre l "" 0 100 100 2.0,3.0,4.0 cartes; O soin l "" 0 100 100 2.0,3.0,4.0,5.0,6.0 cartes; O clavier l "" 0 100 100 2.0,3.0,4.0 cartes
echo FINI >> log.txt
