# bash fais.sh [avant] : bundles the bench: avant.mjs with the heads of the 1.9.1, apres.mjs with ours
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v192/bots; cd $D/banc
for v in ${1:-apres}; do rm -rf $v; mkdir $v; for f in ia humains cerveaux mouvement plaques armes_neuves neuves_a neuves_b neuves_c; do cp $S/v191/Tout/$f.js $v/; done; cp touche.js monde.js pas.js nage.js iles.js noms.js duels.js $v/
[ $v = avant ] && echo 'export const FACE=[];' > $v/ruses.js
[ $v = apres ] && { cp $D/neuf/*.js $v/ 2>/dev/null; python3 - $v <<'P'
import json,sys
v=sys.argv[1]
for f,o,n in json.load(open('../corr.json',encoding='utf8')):
    try: t=open(v+'/'+f,encoding='utf8').read()
    except FileNotFoundError: continue
    assert t.count(o)==1,(f,t.count(o),o[:80]); open(v+'/'+f,'w',encoding='utf8').write(t.replace(o,n))
P
}
NODE_PATH=$S/view/node_modules $S/web/npm/node_modules/.bin/esbuild $v/duels.js --bundle --format=esm --platform=node --outfile=$v.mjs --log-level=error; done; ls -la *.mjs | cut -c20-
