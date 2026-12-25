S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C; s=$1; shift
nice -n 10 $PY outils/vue_piece.py $s $C/rendus/g+.png "$@" && timeout 110 nice -n 10 flock $S/v16/blender.lock $PY outils/rendu.py sortie/vp.pkl 2>&1 | grep -E "FIN|rror" | grep -v CUEW
python3 -c "
from PIL import Image
a=Image.open('$C/rendus/g+.png').convert('RGB');b=Image.open('$C/rendus/gz.png').convert('RGB');w=Image.new('RGB',(1500,1520));w.paste(a,(0,0));w.paste(b,(300,760));w.save('$C/rendus/g.jpg',quality=86)"
