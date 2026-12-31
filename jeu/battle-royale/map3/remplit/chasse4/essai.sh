#!/bin/bash
# essai.sh nom [reparations] : nom/ = final/etat en liens, puis oter.py du dossier de reparations (col)
cd $(dirname $0); F=$(realpath ../../final/etat); rm -rf $1; mkdir -p $1/pret $1/data; ln -s $F/pret/* $1/pret/; ln -s $F/data/* $1/data/
flock ../../calcul.lock timeout 58 ../../../blender/env/bin/python ${2:-col}/oter.py $1/pret $1/data
