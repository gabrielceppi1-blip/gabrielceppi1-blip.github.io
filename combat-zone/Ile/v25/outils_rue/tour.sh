#!/bin/bash
# tour.sh <suffixe> A|B … : several quarters in one page (true pictures, vues.json), results in vues/<A|B><suffixe>/, states in log/
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue/monts;s=$1;shift
for q in "$@"; do case $q in
 A) bash passe.sh A$s ${VA:-marche,marche_dedans,station,rive,acier} lieux=95:-18:62,-170:70:62,276:-145:70 x=95 y=-18 r=64 tex=1 ombre=1024 lisse=1;;
 B) bash passe.sh B$s ${VB:-port,port_quai,anse,blanche,camp} lieux=112:-275:66,-40:-298:58,-28:340:58,-303:-236:58 x=112 y=-275 r=64 tex=1 ombre=1024 lisse=1;;
 C) bash passe.sh C$s ${VC:-dedans,fleurs,station,rive} lieux=190:45:50,95:-18:62,-170:70:62 x=95 y=-18 r=64 tex=1 ombre=1024 lisse=1 $PLUS;;
esac; done; echo TOUT > log/tour.fini
