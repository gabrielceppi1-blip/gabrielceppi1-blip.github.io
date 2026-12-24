"""python3 cote.py sortie.jpg nom... : avant | apres, side by side"""
import sys
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/v191/eau/vues/'; AP=sys.argv[2]; W=900; L=[]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
for n in sys.argv[3:]:
    r=[]
    for d,t in(('avant','AVANT'),(AP,'APRÈS')):
        im=Image.open(D+d+'/'+n+'.jpg').convert('RGB'); im=im.resize((W,im.height*W//im.width),Image.LANCZOS); g=ImageDraw.Draw(im); g.text((18,14),t,font=f,fill=(255,255,255),stroke_width=3,stroke_fill=(0,0,0)); r.append(im)
    c=Image.new('RGB',(2*W+8,r[0].height),(12,12,12)); c.paste(r[0],(0,0)); c.paste(r[1],(W+8,0)); L.append(c)
o=Image.new('RGB',(L[0].width,sum(c.height+8 for c in L)-8),(12,12,12)); y=0
for c in L: o.paste(c,(0,y)); y+=c.height+8
o.save(sys.argv[1],quality=84); print(o.size)
