#!/bin/bash
# mesure.sh DOSSIER : dessin.py images (chasse3) sur DOSSIER/pret, totaux
cd $(dirname $0); F=$(realpath $1); . ./commun.sh; export SORT=$PWD/m_$(basename $1); mkdir -p $SORT; for i in 0 1; do $L $PY ../dessin4/dessin4.py images $i/2 | tail -1; done
$PY - <<'Y'
import json,os
R=[x for i in(0,1) for x in json.load(open(os.environ['SORT']+f'/img_{i}.json'))[0]]
for g in('floue','etiree'): print(g,sum(x[1]==g for x in R),'pieces',round(sum(x[0] for x in R if x[1]==g)),'m2')
json.dump(R,open(os.environ['SORT']+'/images.json','w'))
Y
