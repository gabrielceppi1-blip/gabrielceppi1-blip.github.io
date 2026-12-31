#!/bin/bash
# suite29.sh : bots et abris, pose deux fois sur une copie de la map nue, rien ne flotte
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/gare29/donnees
rm -rf ../essai/pret2 ../essai/data avant_gm.npz;cp -r ../../final/avant_lieux/pret3 ../essai/pret2;cp -r ../../final/avant_lieux/data3 ../essai/data;[ -f ../essai/data/fichiers.json ] || cp ../../final/fichiers.json ../essai/data/
$PY verifie_gm.py ../essai/pret2 pose > verif.log 2>&1;echo FIN >> verif.log
$PY pose.py ../essai/pret2 ../essai/data > ../pose.log 2>&1;$PY pose.py ../essai/pret2 ../essai/data >> ../pose.log 2>&1
$PY $Q/final/flotte.py ../essai/pret2 GARE-MINUIT > ../flotte.log 2>&1;echo FIN >> ../flotte.log
python3 - >> ../pose.log 2>&1 <<'E'
import glob,re,os,json
P='../essai/pret2/';s=set()
for f in glob.glob(P+'entrepot_gm_*.json'): s|=set(re.findall(r'\w+\.webp',open(f).read()))
l={q[0] for q in json.load(open('../essai/data/fichiers.json'))};im=[f for f in s if f.startswith('im_')]
print('IMAGES demandees',len(s),'absentes du dossier',[f for f in s if not os.path.exists(P+f)],'absentes de la liste',[f for f in s if f not in l],'; images du kit',len(im),round(sum(os.path.getsize(P+f) for f in im if os.path.exists(P+f))/1e6,2),'Mo')
E
