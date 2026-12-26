#!/bin/bash
# the corrected code around a world of paper, in node: bash logique/va.sh [file of cases]
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/reseau; rm -rf logique/Ile; mkdir -p logique/Ile; cp $S/v25/Final25/{reseau,echauffe,amis_voitures,attente,noms,lien}.js logique/Ile/; python3 fais_corr.py || exit 1; cp corr.json logique/c.json; [ -f sans_corr ] && echo '[]' > corr.json
python3 - <<'P'
import json
D='/tmp/claude-0/s/676820219990/scratchpad/v26/reseau/logique/'
for f,o,n in json.load(open(D+'c.json')):
    try:t=open(D+'Ile/'+f,encoding='utf8').read()
    except FileNotFoundError:continue
    assert t.count(o)==1,(f,o[:60]);open(D+'Ile/'+f,'w',encoding='utf8').write(t.replace(o,n))
P
for f in logique/Ile/*.js; do node --input-type=module --check < $f 2>&1 | head -5; done
sed 's#I=../Ile#I=Ile#' logique/fait.sh > logique/fait2.sh; bash logique/fait2.sh; cat > logique/lien.js < $S/v25/amis/logique/lien.js; cd logique; timeout 170 node ${1:-essai.mjs} > sortie.txt 2>&1; grep -v "^  ok" sortie.txt | head -60; grep -c "^  ok" sortie.txt
