#!/bin/bash
# essai.sh : pose sur une copie neuve, puis controle : flottants (final/flotte.py), bots, coffres, objets doubles
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;cd $E/remplit/batiments;P=$E/../blender/env/bin/python
rm -rf essai/essai2;mkdir -p essai/essai2/pret essai/essai2/data;for f in $E/final/etat/pret/*;do ln -s $f essai/essai2/pret/;done;rm essai/essai2/pret/m2_carte.json essai/essai2/pret/m2_reseau.json
cp essai/pret/*.json essai/essai2/pret/;cp essai/data/*.json essai/essai2/data/
flock $E/calcul.lock timeout 58 $P -c "import sys;sys.path[:0]=['$E/remplit','.'];from outil import Map;import pose_batiments as p;X=Map('essai/essai2/pret','essai/essai2/data');p.pose(X);print('refus',len(X.refus),X.refus[:3]);X.ecris()"
for c in "402,-60" "310,600" "38,248" "-110,-40" "VERTIGE" "GARE-MINUIT" "VENT-DEBOUT" "COUP-FRANC" "FORT-SILENCE" "GRAND-FRISSON" "PORT-ROUILLE" "MORTE-LUNE" "508,-14" "DERNIER-RANG" "BRAISE-NOIRE" $(cat essai/autres.txt 2>/dev/null);do MAX=0 flock $E/calcul.lock timeout 100 $P $E/final/flotte.py essai/essai2/pret "$c" 110 >/dev/null 2>&1;done
$P controle.py
