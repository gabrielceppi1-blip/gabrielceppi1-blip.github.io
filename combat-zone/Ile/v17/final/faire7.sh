#!/bin/bash
# The whole of version 1.7: the finished 1.6 (v17/commun), then each piece's files and edits, in order. bash faire7.sh [names…]
S=/tmp/claude-0/s/676820219990/scratchpad; F=$S/v17/final; O=$F/${OUT:-Tout}; L=${@:-chasse tir carte2 film_br eau_quad vue3 packs}
rm -rf $O.n; cp -r $S/v17/commun $O.n; MAL=
for n in $L; do D=$S/v17/$n; [ -d $D ] || { echo "pas encore : $n"; continue; }
 [ -d $D/neuf ] && [ -n "$(ls $D/neuf)" ] && for f in $D/neuf/*; do [ -f "$f" ] || continue; b=$(basename $f); case $b in *.py|*.sh|*.md|*.txt) continue;; esac; if [ -f $S/v17/commun/$b ]; then for a in $DEJA; do [ "${a#*:}" = "$b" ] && echo "DEUX FOIS $b : ${a%%:*} et $n"; done; DEJA="$DEJA $n:$b"; cmp -s $O.n/$b $S/v17/commun/$b || echo "ÉCRASE $b (déjà modifié) par $n"; fi; cp $f $O.n/; done
 C=$F/p/$n.py; [ -f $C ] || C=$D/crochets.py; [ -f $C ] && { (cd $D && python3 $C $O.n/) > $F/sortie_$n.txt 2>&1; if [ $? = 0 ] && ! grep -q "REPRENDRE" $F/sortie_$n.txt; then echo "ok $n"; else echo "RATÉ $n : $(grep "REPRENDRE\|Error" $F/sortie_$n.txt | cut -c1-240 | head -4)"; MAL="$MAL $n"; fi; }
done
[ -f $F/moi7.py ] && { python3 $F/moi7.py $O.n/ > $F/sortie_moi.txt 2>&1 && ! grep -q REPRENDRE $F/sortie_moi.txt && echo "ok moi" || { MAL="$MAL moi7"; grep "REPRENDRE\|Error" $F/sortie_moi.txt | cut -c1-240; }; }
for f in $O.n/*.js; do node --input-type=module --check < $f 2>&1 | head -4; done
rm -rf $O; mv $O.n $O; echo "assemblé : $(ls $O | wc -l) fichiers${MAL:+   !!!!! RATÉS :$MAL}"
