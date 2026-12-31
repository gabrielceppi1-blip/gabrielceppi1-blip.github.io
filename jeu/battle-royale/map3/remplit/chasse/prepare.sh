#!/bin/bash
# prepare.sh : essai/ = la map posee (final/etat) en liens, sauf ce que chasse.py ecrit
cd $(dirname $0); F=${1:-../../final/etat}; rm -rf essai; mkdir -p essai/pret essai/data
for f in $F/pret/*.json $F/pret/*.bin $F/pret/*.gz; do ln -s $(realpath $f) essai/pret/; done
for f in $F/data/*.json $F/data/*.bin; do ln -s $(realpath $f) essai/data/; done
for f in pret/m2_carte.json pret/m2_jeu.json pret/m2_voies.json pret/m2_voies.bin.gz data/m2_placements.json; do rm essai/$f; cp $F/$f essai/$f; done
