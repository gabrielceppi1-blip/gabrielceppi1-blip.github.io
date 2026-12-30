#!/bin/bash
# copie.sh : essai/ = la map posee en liens, avec les reparations de collisions/oter.py ; seuls les fichiers qu'on ecrit sont copies
cd "$(dirname "$0")"; F=$(realpath ../../final/etat); rm -rf essai; mkdir -p essai/pret essai/data
for f in $F/pret/*.bin; do b=${f%.bin}; ln -s $f $b.json essai/pret/; done
for n in m2_paquets.json m2_sol.bin.gz; do ln -s $F/pret/$n essai/pret/; done; cp $F/pret/{m2_carte,m2_jeu}.json essai/pret/
cp $F/data/m2_placements.json $F/data/m2_murs.json essai/data/; ln -s $F/data/m2_murs.bin essai/data/
