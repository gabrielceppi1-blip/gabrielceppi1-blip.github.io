# hors/ens_m/Ile : the 1.9.1 + this workshop + all the others that are ready, to try everything together without a page. bash hors/ensemble.sh "pose manche trio bots atouts mur recherche"
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v192/pose/hors/ens_m; rm -rf $D; mkdir -p $D/Ile; cp $S/v191/Tout/*.js $D/Ile/; cp $S/v192/pose/hors/*.mjs $D/; rm -f $D/*_b.mjs; for d in ${1:-pose manche trio bots atouts mur recherche}; do cp $S/v192/$d/neuf/*.js $D/Ile/ 2>/dev/null; python3 - $S/v192/$d/corr.json $D/Ile/ <<'P'
import json,sys
for f,o,n in json.load(open(sys.argv[1],encoding='utf8')):
    t=open(sys.argv[2]+f,encoding='utf8').read()
    if t.count(o)!=1: print('RATE',sys.argv[1],f,o[:80]);continue
    open(sys.argv[2]+f,'w',encoding='utf8').write(t.replace(o,n))
P
done
