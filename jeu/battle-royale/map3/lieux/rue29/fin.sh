S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes
bash suite29.sh > ../suite.out 2>&1
nice -n 6 $S/blender/env/bin/python $Q/final/flotte.py $Q/final/etat/pret VERTIGE > ../flotte_ligne.log 2>&1
python3 compare_flotte.py > ../compare.log 2>&1; echo TOUTFINI >> ../compare.log
