#!/bin/bash
# tout_gf.sh [tout] : images -> modeles -> copie neuve des donnees du chef -> controle -> pose deux fois -> flotte -> sol pour les photos (jamais dans les dossiers du chef)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/fete29; cd $D/donnees; PY=$S/blender/env/bin/python
bash garde.sh $PY ../outils/peint_gf.py > ../essai/peint.log 2>&1; bash py.sh kit_gf.py > ../essai/kit.log 2>&1; [ "$1" = tout ] && bash py.sh bat_gf.py > ../essai/bat.log 2>&1
rm -rf ../essai/pret ../essai/data avant_gf.npz; cp -r ../../final/pret3 ../essai/pret; cp -r ../../final/data3 ../essai/data
bash garde.sh $PY -u verifie_gf.py ../essai/pret bots > ../verif.log 2>&1
bash garde.sh $PY pose.py ../essai/pret ../essai/data > ../pose.log 2>&1; cp ../essai/pret/m2_carte.json ../essai/carte1.json
bash garde.sh $PY pose.py ../essai/pret ../essai/data > ../pose2.log 2>&1
$PY -c "import json;a,b=[json.load(open('../essai/'+f))['inst'] for f in('carte1.json','pret/m2_carte.json')];print('DEUXIEME POSE',sum(map(len,a.values())),sum(map(len,b.values())),'differences',{n:(len(a.get(n,[])),len(b.get(n,[]))) for n in set(a)|set(b) if len(a.get(n,[]))!=len(b.get(n,[]))})" >> ../pose2.log 2>&1
bash garde.sh $PY ../../final/flotte.py ../essai/pret GRAND-FRISSON 175 > ../flotte.log 2>&1
bash py.sh planche_gf.py sol > ../essai/img.log 2>&1; echo FIN >> ../essai/img.log
