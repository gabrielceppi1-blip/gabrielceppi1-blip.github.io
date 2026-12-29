#!/bin/bash
# vues.sh NOM "nom u v tu tv dz [z];…" : photos en jeu, places donnees dans le repere du quartier
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29; S=/tmp/claude-0/s/676820219990/scratchpad; cd $D
V=$(python3 - "$2" <<'P'
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/donnees')
from plan31 import W
o=[]
for q in sys.argv[1].split(';'):
    n,u,v,a,b,dz,*z=q.split();x,y=W(float(u),float(v));c,d=W(float(a),float(b));o.append('%s|%s||%.2f,%.2f|%.2f,%.2f,%s%s'%(n,'15.5',x,y,c,d,dz,'|'+z[0] if z else ''))
print(';'.join(o))
P
)
METIER=decor bash $S/v25/tour.sh 5 env EQUIPE=v26/temoin31 PORT=8813 VIDE= METIER=decor PHOTO=$D/jeu/sortie/$1 LARGE=1280 HAUT=720 HASH= VUES="$V" bash jeu/outils/essai.sh $1 vues
tail -14 jeu/sortie/$1.log | cut -c1-330; ls jeu/sortie/$1
