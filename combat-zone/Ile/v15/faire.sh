#!/bin/bash
# The whole v1.5 put together again from nothing: base + every builder + the last joins. bash faire.sh [names…]
S=/tmp/claude-0/s/676820219990/scratchpad/v15; F=$S/final; L="${@:-reseau salon bus ville ile grenade voix}"; O=${OUT:-Ile}; rm -rf $F/$O; cp -r $F/base $F/$O
for n in $L; do for f in $(ls $S/$n/neuf | grep -v "__pycache__\|\.swp"); do cp -r $S/$n/neuf/$f $F/$O/; done
 C=$S/$n/crochets.py; [ -f $F/p/$n.py ] && C=$F/p/$n.py; if (cd $S/$n && python3 $C $F/$O/); then echo "ok $n"; else echo "ÉCHEC $n"; exit 1; fi; done
[ -f $F/moi.py ] && { python3 $F/moi.py $F/$O/ || { echo "ÉCHEC moi"; exit 1; }; }
[ -f $F/$O/piste.js ] && cp $S/heros/neuf/heros.js $F/$O/heros.js
rm -rf $F/$O/__pycache__; for f in $F/$O/*.js; do node --input-type=module --check < $f 2>&1 | head -4; done; echo "assemblé : $(ls $F/$O | wc -l) fichiers"
