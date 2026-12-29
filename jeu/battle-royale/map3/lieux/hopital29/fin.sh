cd /tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/donnees;bash py.sh bat_sf.py maternite admin pont > ../batf.log 2>&1;grep -v "^FAIT" ../batf.log | tail -c 400
bash ../../place.sh bash suite2.sh v;/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python talus.py ../essai/pret2 | tail -3 | cut -c1-260;grep -a "points\|SANG-FROID pose\|Error" ../pose.log | cut -c1-230;grep -a "^FLOTTE\|^VIDE\|sf_ambulance\|sf_places\|Error" ../flotte.log | cut -c1-260;grep -a "^COFFRES\|^BOTS\|^ATTEINT" ../verif.log | cut -c1-160
NOMS=rien MEUB=maternite,admin L=960 H=600 bash tout_vue.sh ../essai/f4.jpg "27,-27,1.7>44,-10,6,72" "-13,-62,1.7>4,-42,3,75" "58,-14,1.7>74,-3,3.5,72" "-62,-14,1.7>-59,8,6,74";python3 - <<'P'
from PIL import Image
a=Image.open('../planche.jpg');b=Image.open('../essai/f4.jpg').crop((0,0,960,600));a.paste(b,(0,1200));a.save('../planche.jpg',quality=88)
P
echo TOUT_FINI
