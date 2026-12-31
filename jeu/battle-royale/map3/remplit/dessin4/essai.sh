#!/bin/bash
# essai.sh : essai/ = final/etat en liens, puis nos reparations, deux fois (la 2e ne doit rien changer), puis la meme mesure que chasse3
cd $(dirname $0); . ./commun.sh; rm -rf essai; mkdir -p essai/pret essai/data; ln -s $F/pret/* essai/pret/; ln -s $F/data/* essai/data/
for i in 1 2; do for s in ${@:-uv.py}; do $L $PY $s essai/pret essai/data || echo RATE $s; done; date +%T; done
