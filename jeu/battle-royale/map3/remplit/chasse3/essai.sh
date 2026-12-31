#!/bin/bash
# essai.sh : essai/ = final/etat en liens, puis nos reparations (col/oter.py)
cd $(dirname $0); F=$(realpath ../../final/etat); rm -rf essai; mkdir -p essai/pret essai/data; ln -s $F/pret/* essai/pret/; ln -s $F/data/* essai/data/
flock ../../calcul.lock timeout 58 ../../../blender/env/bin/python col/oter.py essai/pret essai/data
