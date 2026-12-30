#!/bin/bash
# livre.sh : livre/ essaye deux fois sur une copie neuve (rien laisse, 2e passage : rien ne change), puis sauvegarde et copie dans nuit/collisions
set -e; cd $(dirname $0); N=$(realpath ../../nuit/collisions); PY=../../../blender/env/bin/python
rm -rf col_livre; cp -r col col_livre; cp $N/{baies,a_oter,a_poser,ajouts}.json $N/oter.py col_livre/; cp livre/*.json col_livre/
rm -rf essai; ./essai.sh essai col_livre | tee livre.log; python3 reseau.py essai/pret | tee -a livre.log
flock ../../calcul.lock timeout 58 $PY col_livre/oter.py essai/pret essai/data | tee -a livre.log; python3 reseau.py essai/pret | tee -a livre.log
[ $(grep -c "laisses \[\] introuvables \[\]" livre.log) = 2 ] && [ $(grep -c "retires 0 sur" livre.log) = 1 ] && ! grep "^solides" livre.log | tail -1 | grep -qE "refait|complete" || { echo NON LIVRE; exit 1; }
mkdir -p $N/sauve_avant_chasse4; cp -n $N/*.json $N/oter.py $N/sauve_avant_chasse4/
for f in cols retailles; do cp livre/$f.json $N/$f.json.tmp; mv $N/$f.json.tmp $N/$f.json; done; echo LIVRE; du -sh essai | cut -f1; rm -rf essai
