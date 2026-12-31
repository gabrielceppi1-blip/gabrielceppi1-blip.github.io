#!/bin/bash
# base.sh : meme mesure avec l'ANCIEN port, pour comparer (dossier base/, efface a la fin)
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";D=$Q/port29;export PYTHONDONTWRITEBYTECODE=1
rm -rf $D/base;mkdir -p $D/base/essai;cp -r $Q/port/donnees $Q/port/pret $Q/port/pylib $D/base/;rm -f $D/base/donnees/avant_pr.npz;grep -rlI "equipes/port\b" $D/base/donnees|xargs sed -i -E 's#equipes/port\b#equipes/port29/base#g'
for l in vertige beton temoin batir;do ln -sfn $Q/$l $D/$l;done
cp -r $Q/final/avant_lieux/pret3 $D/base/essai/pret3;ls $D/base/donnees | wc -l;cd $D/base/donnees;$PY pose.py ../essai/pret3 > $D/base.log 2>&1;grep -a "relies\|PORT-ROUILLE" $D/base.log|cut -c1-300
$PY $Q/final/flotte.py ../essai/pret3 PORT-ROUILLE > $D/flotte_base.log 2>&1;cd $D;rm -rf base/essai/pret3
