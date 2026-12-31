E=/tmp/claude-0/s/676820219990/scratchpad/equipes; cd $E/remplit/geantes3; R="flock -w 100 $E/calcul.lock timeout 58 $E/../blender/env/bin/python"
$R essai.py neuf 2>&1 | grep -E 'objets|groupe|coupes|nappes|pied|entree|refus|Error|^muret' | cut -c1-90; md5sum essai/pret/m2_carte.json | cut -c1-8; $R controle_g3.py 2>&1 | tail -15 | cut -c1-170; $R fin.py | cut -c1-600; echo; echo FINI
