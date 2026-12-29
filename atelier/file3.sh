cd "$(dirname "$0")"; P=../bv/bin/python; mkdir -p rl
for v in ${1:-p,1,560,1120 l,0,1120,630}; do IFS=, read o q w h <<< $v
 for s in sport barber fleuriste bijoux soin restaurant montre clavier; do
  SITE=$s ORI=$o $P rend.py lieux rl/$s-$o $q $w $h 11 50 2>&1 | grep --line-buffered -E "IMG|Error:" >> log3.txt
  SITE=$s ORI=$o $P var.py rl/$s-$o-v $w $h 18 2>&1 | grep --line-buffered -E "IMG|Error:" >> log3.txt
  done
 ORI=$o $P rend.py orv rl/boisson-$o $q $w $h 11 72 2>&1 | grep --line-buffered -E "IMG|Error:" >> log3.txt
 ORI=$o $P orvv.py rl/boisson-$o-v $w $h 18 2>&1 | grep --line-buffered -E "IMG|Error:" >> log3.txt
 done; echo FINI >> log3.txt
