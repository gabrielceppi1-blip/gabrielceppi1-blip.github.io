#!/bin/bash
# suite29.sh : the whole chain after a change of the ground: ground, two poses on a COPY, floating objects, chests (6 min). To be run through ../../place.sh.
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/rue29/donnees;export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
python3 patch_lieu.py;rm -f avant_vt.npz;$PY fais_sol.py plan vue > ../sol.log 2>&1
rm -rf ../essai/pret2 ../essai/data;cp -r $Q/final/pret3 ../essai/pret2;mkdir ../essai/data;cp $Q/final/data3/m2_lieux.json $Q/final/data3/m2_plan.webp $Q/final/data3/m2_placements.json $Q/final/fichiers.json ../essai/data/
somme(){ (cd ../essai/pret2;for f in m2_carte.json m2_jeu.json m2_voies.json m2_loin.json m2_reseau.json;do md5sum $f;done;for f in m2_sol m2_voies m2_loin;do zcat $f.bin.gz|md5sum;done);}
$PY pose.py ../essai/pret2 ../essai/data > ../pose.log 2>&1;somme > ../essai/m1;$PY pose.py ../essai/pret2 ../essai/data >> ../pose.log 2>&1;somme > ../essai/m2
diff ../essai/m1 ../essai/m2 > ../deux_poses.log && echo "deux poses : identiques" >> ../deux_poses.log
$PY $Q/final/flotte.py ../essai/pret2 VERTIGE > ../flotte.log 2>&1
python3 - <<'P'
import json
D='../essai/data/m2_placements.json';p=json.load(open(D));g=json.load(open('../essai/pret2/m2_jeu.json'));p['bots']=g['bots'];p['quartiers']=[q for q in p['quartiers'] if q.get('nom')=='VERTIGE'];json.dump(p,open(D,'w'));print('quartiers',len(p['quartiers']))
B=g['bots'];n=len(B['points']);f=list(range(n))
def r(a):
    while f[a]!=a: f[a]=f[f[a]];a=f[a]
    return a
for a,b in B['liens']: f[r(a)]=r(b)
import sys;sys.argv=['x'];import plan_vt as PB,math,collections
k=[i for i,q in enumerate(B['points']) if math.hypot(q[0]-PB.O[0],q[1]-PB.O[1])<125];c=collections.Counter(r(i) for i in k);print('bots a moins de 125 m :',len(k),'groupes',c.most_common(4))
P
$PY $Q/final/butin_lieux.py ../essai/pret2 ../essai/data > ../butin.log 2>&1
rm -f avant_vt.npz;echo FIN
