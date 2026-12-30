#!/bin/bash
# tour.sh : map neuve -> corrections (2 passes) -> controle avant / apres
cd $(dirname $0); PY=../../../blender/env/bin/python; export T=300; rm -f corrections.json; ./prepare.sh $1
m() { ./go.sh mesure.py $1 | tail -2|head -1; ./go.sh regles.py $1 | grep == | cut -d: -f1 | tr '\n' ' '; ./go.sh plus.py $1 | cut -c1-14 | head -2; }
m avant; ./go.sh liste.py avant | head -1; $PY chasse.py essai/pret essai/data; m apres; cp apres_fautes.json apres1_fautes.json; ./go.sh liste.py apres --ajoute > liste2.txt 2>&1; head -1 liste2.txt; ./prepare.sh $1; $PY chasse.py essai/pret essai/data; $PY chasse.py essai/pret essai/data; m apres
