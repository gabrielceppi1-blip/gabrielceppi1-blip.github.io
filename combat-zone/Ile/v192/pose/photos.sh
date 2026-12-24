# bash photos.sh [id…] : the pictures of the places for the menus and the vote (images/carte_<id>.webp, 640 × 360), taken on the bench with the newest files. REFAIT=0: from the pictures the builders have already made.
cd /tmp/claude-0/s/676820219990/scratchpad/v192; mkdir -p pose/images; declare -A C=([cloitre]=puits [rotonde]=machine [serre]=nef [toits]=tour [chai]=cour [train]=toits [palace]=fontaine [theatre]=lustre)
for m in ${@:-cloitre rotonde serre toits chai train palace theatre}; do c=${CAM:-${C[$m]}}; [ "$REFAIT" != 0 ] && NODE_PATH=/opt/node22/lib/node_modules timeout 150 node $([ $m = train ] && echo cartes/banc_b2/banc.cjs || echo outils/banc/banc.cjs) $m cam=$c w=1280 h=720 $([ $m = train ] && echo dehors=0 avance=16) 2>&1 | tail -2 | cut -c1-200; python3 - $m $c <<'P'
import sys,os
from PIL import Image,ImageFilter
m,c=sys.argv[1:];V='/tmp/claude-0/s/676820219990/scratchpad/v192/';s=V+f'cartes/{m}/vues/{c}.jpg'
if not os.path.exists(s): print(m,'pas de vue',c);sys.exit()
im=Image.open(s).convert('RGB').resize((640,360),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8,60,2));o=V+f'pose/images/carte_{m}.webp';im.save(o,quality=80,method=6);print(m,c,os.path.getsize(o)//1000,'ko')
P
done
