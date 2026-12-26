#!/bin/bash
# The whole of version 1.6: the finished 1.5 (v16/commun), then each builder's files and edits, in order. bash faire6.sh [names…]
S=/tmp/claude-0/s/676820219990/scratchpad; F=$S/v16/final; O=$F/${OUT:-Tout}; L=${@:-murs nature image boss50 persos hud fin100}
rm -rf $O.n; cp -r $S/v16/commun $O.n
for n in $L; do D=$S/v16/$n; [ "$n" = hud ] && cp $D/hud.js $O.n/
 [ -d $D/neuf ] && [ -n "$(ls $D/neuf)" ] && for f in $D/neuf/*; do b=$(basename $f); if [ -f $S/v16/commun/$b ]; then for a in $DEJA; do [ "${a#*:}" = "$b" ] && echo "DEUX FOIS $b : ${a%%:*} et $n"; done; DEJA="$DEJA $n:$b"; cmp -s $O.n/$b $S/v16/commun/$b || echo "ÉCRASE $b (déjà modifié) par $n"; fi; cp $f $O.n/; done
 C=$F/p/$n.py; [ -f $C ] || C=$D/crochets.py; [ -f $C ] && { (cd $D && python3 $C $O.n/) 2>$F/err_$n.txt && echo "ok $n" || { echo "RATÉ $n : $(tail -1 $F/err_$n.txt | cut -c1-300)"; MAL="$MAL $n"; }; }
done
[ -f $F/moi6.py ] && { python3 $F/moi6.py $O.n/ && echo "ok moi" || MAL="$MAL moi6"; }
[ -f $F/pose6.py ] && { python3 $F/pose6.py $O.n > $F/pose.log 2>&1 && echo "ok pose" || { MAL="$MAL pose6"; tail -1 $F/pose.log; }; }
for f in $O.n/*.js; do node --input-type=module --check < $f 2>&1 | head -4; done
rm -rf $O; mv $O.n $O; echo "assemblé : $(ls $O | wc -l) fichiers${MAL:+   !!!!! RATÉS :$MAL}"
