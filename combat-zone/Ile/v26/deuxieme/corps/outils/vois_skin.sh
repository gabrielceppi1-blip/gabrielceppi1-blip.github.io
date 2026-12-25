S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C
nice -n 10 $PY outils/vue_skin.py "$@" && nice -n 10 flock $S/v16/blender.lock timeout 900 $PY outils/rendu.py sortie/vs.pkl 2>&1 | grep -E "FIN|rror" | grep -v CUEW
python3 -c "
import sys
from PIL import Image
L=sys.argv[1:];w=Image.new('RGB',(1900,900*len(L)))
for i,n in enumerate(L): w.paste(Image.open(f'$C/rendus/s_{n}_1.png').convert('RGB'),(0,900*i));w.paste(Image.open(f'$C/rendus/s_{n}_2.png').convert('RGB'),(1100,900*i))
w.save('$C/rendus/s.jpg',quality=87)" "$@"
