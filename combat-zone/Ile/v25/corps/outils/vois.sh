S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C
timeout 60 $PY outils/essai2.py $1 && flock $S/v16/blender.lock timeout 110 $PY outils/rendu.py sortie/e2.pkl 2>&1 | grep -E "IMG|FIN|Err|rror|line"
python3 -c "
from PIL import Image
o=lambda n:Image.open(f'$C/rendus/{n}.png').convert('RGB')
w=Image.new('RGB',(1500,1360));w.paste(o('e1'),(0,0));w.paste(o('e2'),(0,720));w.paste(o('e3'),(560,720));w.paste(o('e4'),(1030,720));w.save('$C/rendus/e_$1.jpg',quality=88)"
