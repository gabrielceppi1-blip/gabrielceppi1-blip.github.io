#!/bin/bash
# passe.sh nom : repare d'apres tmp/, refait la copie essai/, relance tous les marcheurs dessus -> marche_nom.json, nom.log
cd $(dirname $0); A="-e $PWD/essai"; [ -d essai ] || A=""
{ PY=repare.py ./va.sh $A x 8; PY=repare.py ./va.sh $A reunit; ./essai.sh; mkdir -p tmp_avant; mv tmp/contacts.npy tmp/vu_* tmp/OB.json tmp_avant/; rm -f tmp/*; A="-e $PWD/essai"; ./va.sh $A prepare; ./va.sh $A tour 5; ./va.sh $A juge 8; ./va.sh $A traverse 3; ./va.sh $A liens; ./va.sh $A bilan; } > $1.log 2>&1; cp tmp/marche.json marche_$1.json; echo FINI >> $1.log
