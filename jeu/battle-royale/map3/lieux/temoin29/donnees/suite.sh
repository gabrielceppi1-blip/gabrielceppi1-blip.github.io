#!/bin/bash
# suite.sh : pose l'ancien lieu puis le neuf (deux fois) sur des copies, flotte.py sur chacun, compare les lignes ; puis l'accessibilite. Tout est efface a la fin.
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;D=$Q/temoin29;PY="nice -n 6 $S/blender/env/bin/python";export PYTHONDONTWRITEBYTECODE=1 NUMBA_NUM_THREADS=2 NUMBA_CACHE_DIR=$D/essai/nb
rm -rf $D/base $D/essai/pret3 $D/essai/data;mkdir -p $D/base $D/essai/data;cp -r $Q/temoin/donnees $Q/temoin/pret $D/base/;rm -f $D/base/donnees/avant_tf.npz $D/donnees/avant_tf.npz;for l in vertige terrain3 final;do ln -sfn $Q/$l $D/$l;done
cp -r $Q/final/avant_lieux/pret3 $D/essai/pret3;cd $D/base/donnees;$PY pose.py $D/essai/pret3 > $D/essai/pose0.log 2>&1;echo "ancien $?";tail -1 $D/essai/pose0.log|cut -c1-300;$PY $Q/final/flotte.py $D/essai/pret3 TÔLE-FROIDE > $D/essai/flotte0.log 2>&1
rm -rf $D/essai/pret3;cp -r $Q/final/avant_lieux/pret3 $D/essai/pret3;cp $Q/final/avant_lieux/data3/m2_plan.webp $Q/final/avant_lieux/fichiers.json $D/essai/data/ 2>/dev/null;cd $D/donnees
for i in 1 2;do [ $i = 2 ] && PP="nice -n 6 python3" || PP="$PY";$PP pose.py $D/essai/pret3 $D/essai/data > $D/essai/pose$i.log 2>&1;echo "pose $i : $?";tail -2 $D/essai/pose$i.log|cut -c1-420;done
$PY $Q/final/flotte.py $D/essai/pret3 TÔLE-FROIDE > $D/essai/flotte1.log 2>&1;echo "flotte $?";echo "--- ancien";tail -3 $D/essai/flotte0.log|cut -c1-300;echo "--- neuf";tail -3 $D/essai/flotte1.log|cut -c1-300;echo "--- lignes nouvelles";diff <(sort $D/essai/flotte0.log) <(sort $D/essai/flotte1.log)|grep '^>'|head -12|cut -c1-260
timeout 1200 $PY verifie_tf.py bots > $D/essai/verif.log 2>&1;echo "verif $?";grep -a "cases\|OUI\|NON\|bot\|abri" $D/essai/verif.log|cut -c1-260|head -30
rm -rf $D/essai/pret3 $D/base $D/essai/nb $D/vertige $D/terrain3 $D/final $D/donnees/avant_tf.npz;echo FIN
