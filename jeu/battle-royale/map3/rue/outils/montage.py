"""montage.py AVANT APRES sortie : avant a gauche, apres a droite"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
R='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/';a,b,s=sys.argv[1:];W,H=960,540;im=Image.new('RGB',(W*2+8,(H+8)*4),(20,20,20));d=ImageDraw.Draw(im)
f=next((p for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',) if os.path.exists(p)),None);F=ImageFont.truetype(f,30) if f else ImageFont.load_default()
for i,n in enumerate(('rue1','rue2','rue3','ciel')):
    for j,(dd,t) in enumerate(((R+'jeu_avant/sortie/'+a,'AVANT'),(R+'jeu3/sortie/'+b,'APRÈS'))):
        p=dd+'/'+n+'.jpg'
        if os.path.exists(p): im.paste(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS),(j*(W+8),i*(H+8)))
        d.rectangle((j*(W+8)+W//2-75,i*(H+8)+H-52,j*(W+8)+W//2+75,i*(H+8)+H-10),fill=(15,15,15));d.text((j*(W+8)+W//2,i*(H+8)+H-31),t,font=F,fill=(255,255,255),anchor='mm' if f else None)
im.save(R+s,quality=88);print(im.size)
