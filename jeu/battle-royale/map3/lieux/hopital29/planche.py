"""planche.py vues.jpg : ../planche.jpg, left the player's video (never leaves this folder), right the same places now"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/';Z=Image.open(D+'joueur/drive29/zoom.jpg');V=Image.open(sys.argv[1]);n=8;W,H=760,430;cw,ch=Z.width/2,Z.height/4;vw,vh=V.width//2,525;O=Image.new('RGB',(2*W+30,n*(H+10)+10+475+10),(24,24,24));d=ImageDraw.Draw(O);f=ImageFont.load_default(26)
for i in range(n):
    a=Z.crop((int(i%2*cw)+4,int(i//2*ch)+4,int((i%2+1)*cw)-4,int((i//2+1)*ch)-4)).resize((W,H));b=V.crop((i%2*vw,i//2*vh,(i%2+1)*vw,(i//2+1)*vh)).resize((W,475)).crop((0,22,W,452));y=10+i*(H+10);O.paste(a,(10,y));O.paste(b,(20+W,y));[(d.rectangle((x,y+H-36,x+110,y+H),fill=(0,0,0)),d.text((x+10,y+H-33),t,fill=(255,230,60),font=f)) for x,t in((10,'AVANT'),(20+W,'APRES'))]
y=10+n*(H+10);[O.paste(V.crop((i%2*vw,i//2*vh,(i%2+1)*vw,(i//2+1)*vh)).resize((W,475)),(10+(W+10)*k,y)) for k,i in enumerate((8,11))];O.save(D+'equipes/hopital29/planche.jpg',quality=82)
