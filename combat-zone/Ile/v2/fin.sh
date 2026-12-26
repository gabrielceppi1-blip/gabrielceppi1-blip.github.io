S=/tmp/claude-0/s/676820219990/scratchpad; cd $S; LEGER=1 PLUS=$S/plusfin bash v18/outils/build18.sh v2/Final v2 | cut -c1-160
echo "== le vrai fichier"; timeout 900 node $S/v2/memoire/outils/carte.cjs $S/web/Ilev2.html tout 2>&1 | cut -c1-230
echo "== la version du lien"; timeout 900 node $S/v2/memoire/outils/carte.cjs "http://127.0.0.1:8719/legerv2/" tout 2>&1 | cut -c1-230
D=$S/v2/ensemble; ln -sfn $S/plusfin $D/f; sed -i "s#BASE=[^;]*;#BASE=$S/v2/Final;#" $D/moi.sh; (cd $D; . ./moi.sh; bash ../../v15/outils/refaire.sh $D | tail -1)
m(){ echo "robot_l.js={\"m\":\"$1\",\"carte\":\"$2\",\"sec\":$3,\"ms\":$4,\"seed\":$5}"; }
cd $D; A=('tour.js=[["mme",""],["conf",""],["melee",""],["rd",""],["h24",""],["inf",""],["tournoi",""],["duo",""]]'); for c in cloitre rotonde serre toits chai train palace theatre; do A+=("$(m esc $c 700 40000 21)"); done; A+=("$(m mme port 700 60000 22)" "$(m melee '' 700 60000 23)" "$(m solo '' 900 200000 24)" "$(m duo '' 900 200000 25)" "$(m trio '' 900 200000 26)" "$(m survie ligne 1200 200000 27)" "$(m survie valbrune 1200 200000 28)"); bash lance.sh fin1 "${A[@]}" >/dev/null
python3 -I - <<'P'
import json
for l in open('log/fin1.log',encoding='utf8'):
    l=l.rstrip()
    if l.startswith('{'):
        try:j=json.loads(l);print(j.get('m'),j.get('carte'),j.get('jeu'),'fini',j.get('fini'),'élim',j.get('elimines'),'morts',j.get('morts'),'ms',j.get('ms par image'),[k for k in j.get('notes',{}) if 'ERREUR' in k or 'sous' in k])
        except Exception: print(l[:300])
    elif 'ERREURS 0' in l or l.startswith('modes ') or l.startswith('=='): continue
    elif l: print(l[:170])
P
date -u +%H:%M:%S; echo FINI
