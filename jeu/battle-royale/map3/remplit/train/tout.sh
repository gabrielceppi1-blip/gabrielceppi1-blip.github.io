E=/tmp/claude-0/s/676820219990/scratchpad/equipes;P=$E/../blender/env/bin/python;cd $E/train
export REMPLIT=1;python3 fait_neuf.py;cd ../voies;$P prep.py|tail -1|cut -c1-100;node --max-old-space-size=9000 voies_neuf.mjs > ../train/voies.log 2>&1;grep voirie ../train/voies.log|cut -c1-420;cd ../train;bash essai.sh complet > complet.log 2>&1;tail -1 complet.log
(cd ../voies;$P passage.py ../train/essai/pret | tail -4 | cut -c1-500);$P fin.py;$P terrain.py essai/pret/;cut -c1-1500 pose_train.json;grep "train :\|tyrolienne" complet.log | cut -c1-500
sed -i "s#sol_essai.npz#../serre/sol_neuf.npz#" dbg2.py compare.py;python3 dbg2.py | cut -c1-260;$P compare.py | tail -14
