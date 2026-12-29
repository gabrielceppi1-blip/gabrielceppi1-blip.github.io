#!/bin/bash
# vues.sh NOM [plan] "nom|heure|temps|u,v|u2,v2,dz[|z local des pieds];…" : photos en jeu de la gare, places en repere local (u, v), port 8826. Plan : vues (defaut)
[ -n "$ESSAI" ] || { echo "essais en jeu arretes (ordre du joueur, 28 dec., 11 h 05) : ESSAI=1 pour les relancer a la fin, sur la map entiere"; exit; }
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/gare; N=$1; V=$2; cd $D; mkdir -p jeu/sortie/$N
V=$(python3 - "$V" <<'P'
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/gare/donnees');import plan_gm as PB
o=[]
for v in sys.argv[1].split(';'):
    q=v.split('|');a=[float(t) for t in q[3].split(',')];b=[float(t) for t in q[4].split(',')];q[3]='%.2f,%.2f'%PB.W(*a);q[4]='%.2f,%.2f,%g'%(*PB.W(*b[:2]),b[2] if len(b)>2 else 1.5)
    if len(q)>5: q[5]='%.2f'%(19.76+float(q[5]))
    o.append('|'.join(q))
print(';'.join(o))
P
)
METIER=decor bash $S/v25/tour.sh 6 env EQUIPE=v26/gare PORT=8826 VIDE= METIER=decor PHOTO=$D/jeu/sortie/$N LARGE=${L:-1280} HAUT=${H:-720} HASH= VUES="$V" bash jeu/outils/essai.sh $N vues; echo VU >> jeu/sortie/$N.log
