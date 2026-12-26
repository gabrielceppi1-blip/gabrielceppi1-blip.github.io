# bash outils/ens.sh : folder ens/ = « classes » + mine, for the true page
D=/tmp/claude-0/s/676820219990/scratchpad/v191/etabli; E=$D/ens; mkdir -p $E/neuf $E/vues $E/log; rm -f $E/neuf/*; cp $D/../menus/neuf/* $E/neuf/ 2>/dev/null; cp $D/../classes/neuf/* $E/neuf/ 2>/dev/null; cp $D/neuf/* $E/neuf/; cp $D/crochets.py $E/; ln -sfn $D/f $E/f; ln -sfn /home/user/gabrielceppi1-blip.github.io/combat-zone/Essai $E/Essai; ln -sfn /home/user/gabrielceppi1-blip.github.io/combat-zone/Plan $E/Plan; ln -sfn $D/essais $E/essais
python3 - <<'P'
import json,os
D='/tmp/claude-0/s/676820219990/scratchpad/v191/';C=[]
for w in('menus','classes','etabli'):
    p=D+w+'/corr.json'
    if os.path.exists(p):
        L=json.load(open(p,encoding='utf8'));C+=L;print(w,len(L))
T={};O=[]
for f,o,n in C:
    p=D+'etabli/ens/neuf/'+f
    if os.path.exists(p): print('déjà entier',f);continue
    t=T.setdefault(f,open(D+'Base/'+f,encoding='utf8').read())
    if t.count(o)!=1: print('SAUTE',f,t.count(o),o[:70]);continue
    T[f]=t.replace(o,n);O.append([f,o,n])
json.dump(O,open(D+'etabli/ens/corr.json','w',encoding='utf8'),ensure_ascii=False)
P
