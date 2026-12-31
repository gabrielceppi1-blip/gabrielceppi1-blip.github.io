#!/bin/bash
# chaine.sh [mat] [kit] [bat] [verif] [pose] [planche] : un seul calcul a la fois, dans l'ordre, 2 Go au plus chacun ; s'arrete a la premiere faute
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/centrale; cd $D/donnees; export PYTHONDONTWRITEBYTECODE=1; L="bash ../borne.sh"; PY="$L nice -n 5 $S/blender/env/bin/python"; B="$L bash $S/v27/lieux2/outils/py.sh"; A=" $* "; rm -f ../chaine.fin
fin(){ echo "$1" > ../chaine.fin; exit; }
[[ $A == *" mat "* ]] && { $PY matieres_ht.py > ../mat.log 2>&1 || fin "RATE mat"; }
[[ $A == *" kit "* ]] && { $B kit_ht.py > ../kit.log 2>&1 || fin "RATE kit"; }
[[ $A == *" bat "* ]] && { $B bat_ht.py $BATS > ../bat.log 2>&1 || fin "RATE bat"; }
[[ $A == *" verif "* ]] && { $PY sec.py tour_a tour_b tour_c turbines chaudiere controle bureaux atelier pompes chateau citerne_a citerne_b garde cantine poste halle galerie conduite_a conduite_b > ../sec.log 2>&1; $PY verifie_ht.py $S/equipes/final/pret3 pose > ../verif.log 2>&1 || fin "RATE verif"; }
[[ $A == *" pose "* ]] && { rm -rf $D/essai/pret3 $D/essai/data3; rm -f $D/donnees/avant_ht.npz; cp -r $S/equipes/final/pret3 $S/equipes/final/data3 $D/essai/; $PY pose.py $D/essai/pret3 $D/essai/data3 > ../pose.log 2>&1 || fin "RATE pose"; MAX=6 $PY $S/equipes/final/flotte.py $D/essai/pret3 HAUTE-TENSION > ../flotte.log 2>&1 || fin "RATE flotte"; }
[[ $A == *" planche "* ]] && { VUE=A $B planche_ht.py planche_a.jpg 1 1520 700 12 > ../planche.log 2>&1 || fin "RATE planche A"; VUE=B $B planche_ht.py planche_b.jpg 2 760 450 12 > ../planche_b.log 2>&1 || fin "RATE planche B"; $PY -c "
from PIL import Image
a,b=[Image.open('../planche_%s.jpg'%k).convert('RGB') for k in 'ab'];b=b.resize((a.width,round(b.height*a.width/b.width)));o=Image.new('RGB',(a.width,a.height+b.height));o.paste(a,(0,0));o.paste(b,(0,a.height));o.save('../planche.jpg',quality=86)"; }
fin "CHAINE FINIE"
