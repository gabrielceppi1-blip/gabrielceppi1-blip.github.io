#!/bin/bash
# chaine.sh [verif] : données neuves du moment (essai/depart_*) -> [verifie_fs] -> pose -> fichiers du lien, dans D/essai et D/jeu/sortie/lien. « verif » : refait aussi abris, coffres et bots.
S=/tmp/claude-0/s/676820219990/scratchpad; Q=$S/equipes; D=$Q/fort; cd $D; set -e; export PYTHONDONTWRITEBYTECODE=1
rm -rf essai/pret essai/data; cp -r essai/depart_pret essai/pret; cp -r essai/depart_data essai/data; rm -f donnees/avant_fs.npz
[ "$1" = verif ] && OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 4 $S/blender/env/bin/python donnees/verifie_fs.py $D/essai/pret pose > verif.log 2>&1
(cd donnees; python3 pose.py ../essai/pret ../essai/data) | tee pose.log
(cd donnees; python3 donnees3.py) > essai/donnees.log 2>&1 || { tail -5 essai/donnees.log; exit 1; }
python3 - <<'P'
import json,subprocess,sys,os,glob
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=Q+'fort/essai/';D=F+'data/';P=F+'pret/'
lis=lambda f:json.load(open(f));ecris=lambda f,o:json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
a=lis(D+'m2_placements.json');sh,et=a['shops'],a['inst'].get('shop_etal');subprocess.run([sys.executable,Q+'duel/donnees/applique.py',D],check=True,stdout=subprocess.DEVNULL);p=lis(D+'m2_placements.json');p['shops']=sh
if et is not None:p['inst']['shop_etal']=et
ecris(D+'m2_placements.json',p);c=lis(D+'m2_carte.json');c['horizon']=0;ecris(D+'m2_carte.json',c)
# les fichiers ajoutés par le chef (sols, arbres, montagnes) : mêmes que dans final/fichiers.json
L=lis(D+'fichiers.json');la={n for n,_,_ in L};fin=lis(Q+'final/fichiers.json');sup={n:f for n,f,_ in fin if n.startswith(('nat_','arb3_','m2_monts'))};o=[[n,f,os.path.getsize(f)] for n,f,_ in L if n not in sup]+[[n,f,os.path.getsize(f)] for n,f in sup.items()]
print('dans final et pas ici :',[n for n,_,_ in fin if n not in {q[0] for q in o}][:12]);print('neufs :',len([1 for q in o if q[0] not in {n for n,_,_ in fin}]),round(sum(q[2] for q in o if q[0] not in {n for n,_,_ in fin})/1e6,1),'Mo');ecris(F+'fichiers.json',o)
P
python3 donnees/lien_essai.py $D/essai/fichiers.json | cut -c1-200
