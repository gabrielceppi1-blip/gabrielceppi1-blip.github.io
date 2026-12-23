#!/bin/bash
# bash dossier.sh name port : a working folder for version 1.7.1, on the sources and the data of the finished 1.7 (data: links, never write through them)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v171/$1; mkdir -p $D/neuf $D/f $D/vues $D/essais
[ -f $D/crochets.py ] || cat > $D/crochets.py <<'P'
# My corrections: corr_<name>.json = [[file, old text (exactly once), new text], …] on the sources of the 1.7.
import sys,json,glob,os
R=sys.argv[1];n=0
for j in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/corr_*.json'):
    for f,o,x in json.load(open(j,encoding='utf8')):
        p=R+f;s=open(p,encoding='utf8').read();k=s.count(o)
        assert k==1,(f,k,o[:120]);open(p,'w',encoding='utf8').write(s.replace(o,x));n+=1
print(n,'corrections')
P
for f in $S/plus17/*; do b=$(basename "$f"); [ -e "$D/f/$b" ] || ln -s "$f" "$D/f/$b"; done
echo "export DOSSIER=$D PORT=$2 BASE=$S/v171/Base; AT=$S/v17/outils/m2/at_libre.sh" > $D/moi.sh
. $D/moi.sh; bash $S/v15/outils/refaire.sh $D | tail -1; ls $D/f | wc -l
