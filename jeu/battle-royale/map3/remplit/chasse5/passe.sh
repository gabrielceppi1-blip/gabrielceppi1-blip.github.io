#!/bin/bash
# passe.sh nom : col/ -> copie essai/ (sans le sous-marin : son dessin est recode apres oter, la 2e passe le raterait) puis toute la marche -> marche_nom.json
cd $(dirname $0); rm -rf col_essai; cp -r col col_essai; python3 - <<'P'
import json
for f in ('cols','ajouts','retailles'): d=json.load(open('col_essai/'+f+'.json'));d.pop('id_sousmarin_echoue',None);json.dump(d,open('col_essai/'+f+'.json','w'))
P
./essai.sh essai col_essai > $1.essai.log 2>&1; ./mesure.sh $1 $PWD/essai
