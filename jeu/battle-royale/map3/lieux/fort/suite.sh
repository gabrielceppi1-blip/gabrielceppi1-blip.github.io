S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/fort; cd $D/donnees
./py.sh bat_fs.py > ../bat.log 2>&1; ./py.sh kit_fs.py > ../kit.log 2>&1
PYTHONDONTWRITEBYTECODE=1 $S/blender/env/bin/python verifie_fs.py $S/equipes/terrain3/pret pose > ../verif.log 2>&1
./py.sh rendu_fs.py ../planche.jpg 2 760 440 22 '92,-108,58>0,-4,2,46' '12,-97,s2.6>0,-60,3.5,62' '6,-50,s1.7>-2,-12,6,74' '-8.6,-.4,6.1>8,8,2.6,78' '-24.6,1.7,-2.1>-6,3.3,-2.3,72' '45,36,6.8>2,36,3.4,70' > ../rendu.log 2>&1; echo FIN >> ../rendu.log
