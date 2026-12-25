# bash tout.sh <work folder> : before, table, corrections, after
T=$1; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python; N="node --no-warnings --experimental-loader ./charge.mjs plan_node.mjs"; C=../../../v25/code; cd "$(dirname "$0")"
rm -rf $T/code0; cp -r $C $T/code0; sed -i 's#^// The fence\.$#globalThis.ETAPE={n:things.length,seed,t:things.map(t=>[...t])};\n// The fence.#' $T/code0/cartes.js; $N $T/code0 $T/avant.json
$PY table.py $T/avant.json | cut -c1-${L:-700}; $PY corr.py $T/code1; sed -i 's#^if(K.graine!==undefined)seed=K.graine;$#globalThis.ETAPE={n:things.length,seed,t:things.map(t=>[...t])};if(K.graine!==undefined)seed=K.graine;#' $T/code1/cartes.js; $N $T/code1 $T/apres.json
$PY - $T <<'P'
import json,math,sys
T=sys.argv[1]+"/"; A,B=json.load(open(T+"avant.json")),json.load(open(T+"apres.json"))
for m in A:
    a,b=A[m]["etape"]["t"],B[m]["etape"]["t"]; mv=[(q[0],p[0],round(math.dist(p[1:3],q[1:3]),2)) for p,q in zip(a,b) if math.dist(p[1:3],q[1:3])>.06]; print(m,len(a),len(b),"moved",mv[:8])
P
