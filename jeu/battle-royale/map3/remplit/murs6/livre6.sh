#!/bin/bash
# livre6.sh modele… : ces retailles de col/ dans nuit/collisions/retailles.json (sauvegarde une fois), essayees deux fois sur une copie neuve AVANT
set -e; cd $(dirname $0); N=$(realpath ../../nuit/collisions); PY=../../../blender/env/bin/python; rm -rf col_livre; mkdir col_livre; cp $N/{baies,a_oter,a_poser,ajouts,cols,retailles,fils_oter,cables_oter}.json $N/oter.py col_livre/
python3 - "$@" <<'P'
import json,sys
R=json.load(open('col/retailles.json'));f='col_livre/retailles.json';L=json.load(open(f));[L.__setitem__(n,R[n]) for n in sys.argv[1:]];json.dump(L,open(f,'w'),separators=(',',':'));print('retailles',len(L),'dont neuves',len(sys.argv)-1)
P
./essai.sh livre col_livre | tee livre6.log; python3 ../chasse4/reseau.py livre/pret | tee -a livre6.log; flock ../../calcul.lock timeout 110 $PY col_livre/oter.py livre/pret livre/data | tee -a livre6.log
for n in "$@"; do ! grep "laisses" livre6.log | grep -oE "laisses \[.*\] introuvables" | grep -q "'$n retaille'" || { echo "NON LIVRE : $n laisse"; exit 1; }; done
! grep "^solides" livre6.log | tail -1 | grep -qE "refait|complete" || { echo "NON LIVRE : 2e passage change encore"; exit 1; }
mkdir -p $N/sauve_avant_murs6; cp -n $N/*.json $N/oter.py $N/sauve_avant_murs6/; cp col_livre/retailles.json $N/retailles.json.tmp; mv $N/retailles.json.tmp $N/retailles.json; echo LIVRE $(TZ=Europe/Paris date +%H:%M)
