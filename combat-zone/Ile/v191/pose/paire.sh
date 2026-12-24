# bash paire.sh : vues/avant_apres_poses.jpg
cd /tmp/claude-0/s/676820219990/scratchpad/v191/pose; J(){ python3 - "$1" <<'P'
import json,sys
t=open('essais/b_vie.js',encoding='utf8').read();i=t.index("const {PP,T,D,cam}=cz_,");j=t.index("const va=(v,s,y=0)");s=t[i:j].replace("const {PP,T,D,cam}=cz_,ang=","var ang=")
print(json.dumps({"vie":s.replace('const SPEED','var SPEED'),"f":sys.argv[1]}))
P
}
for x in ../Base:p_avant IleB:p_apres; do SRC=${x%%:*} NODE_PATH=/opt/node22/lib/node_modules timeout 115 node banc/corps.cjs essais/b_paire.js "$(J ${x##*:}.jpg)" 2>&1 | grep -v "GPU stall\|ombres" | cut -c1-500; done
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
v='vues/';a,b=Image.open(v+'p_avant.jpg'),Image.open(v+'p_apres.jpg');h=a.height//2;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);s=Image.new('RGB',(a.width,a.height*2+4*30),(18,20,22));d=ImageDraw.Draw(s);y=0
for r in(0,1):
    for n,i,c in(('AVANT (1.9)',a,(255,120,100)),('APRÈS (1.9.1)',b,(130,230,130))): d.text((8,y+2),n,font=f,fill=c);s.paste(i.crop((0,r*h,a.width,(r+1)*h)),(0,y+30));y+=30+h
s.save(v+'avant_apres_poses.jpg',quality=90);print(s.size)
P
