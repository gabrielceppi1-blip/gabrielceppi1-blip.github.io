# bash lance_partie.sh <avant|apres> <parties> : whole matches without a browser, log/partie_<which>.txt
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v192/bots; V=$D/vrai_$1; mkdir -p $V; cp $S/v191/cerveaux/vrai/{monde.js,nage.js,package.json} $V/; cp $D/vrai/partie.mjs $V/; ln -sfn $S/view/node_modules $V/node_modules
for f in armes_neuves iles neuves_a neuves_b neuves_c noms pas ia humains cerveaux plaques mouvement; do cp $S/v191/Tout/$f.js $V/; done; echo "export const cible=()=>({hit:()=>null});" > $V/touche.js
[ $1 = avant ] || { cp $D/neuf/*.js $V/; cd $V; python3 -c "
import json
for f,o,n in json.load(open('../corr.json',encoding='utf8')):
    try: t=open(f,encoding='utf8').read()
    except FileNotFoundError: continue
    assert t.count(o)==1,(f,o[:80]); open(f,'w',encoding='utf8').write(t.replace(o,n))
"; }
cd $V; nice -n 10 node partie.mjs $2 760 > ../log/partie_$1${3:-}.txt 2>&1; tail -3 ../log/partie_$1${3:-}.txt | cut -c1-600
