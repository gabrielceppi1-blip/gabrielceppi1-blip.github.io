flock ../../calcul.lock timeout 58 env DATA=$1/data PRET=$1/pret CARTE=$1/pret SORT=$PWD/tmp_l ../../../blender/env/bin/python filtre4.py
