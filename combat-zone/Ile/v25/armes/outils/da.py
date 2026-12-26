from PIL import Image,ImageDraw,ImageFont
import glob
D='/tmp/claude-0/s/676820219990/scratchpad/v25/armes/vues/';N=['M4A1','AK-47','AUG A3','MP5','Vector','M870','M1014','M2010','L96A1','M249','Magnum 357','M9'];NEUF={'M4A1','AK-47','AUG A3','MP5','M870','M1014','M2010','L96A1','M249','Magnum 357'}
F=next(f for f in glob.glob('/usr/share/fonts/truetype/**/*Bold.ttf',recursive=True) if 'DejaVuSans-Bold' in f or 'LiberationSans-Bold' in f);f=lambda s:ImageFont.truetype(F,s)
T,H=78,270;s=Image.new('RGB',(1920,T+12*(H+6)),(30,34,38));d=ImageDraw.Draw(s)
for i,t in enumerate(['AVANT, à la hanche','APRÈS, à la hanche','AVANT, en visant','APRÈS, en visant']):d.text((i*480+240,T//2),t,font=f(28),fill=(255,214,120) if i%2 else (190,198,204),anchor='mm')
for k in range(12):
    y=T+k*(H+6)
    for c,(e,j) in enumerate([('avant',0),('apres',0),('avant',1),('apres',1)]):
        im=Image.open(f'{D}da_{e}/da_{k//4}.jpg');s.paste(im.crop((j*480,k%4*270,j*480+480,k%4*270+270)),(c*480,y))
    w=N[k]+(' (nouveau modèle)' if N[k] in NEUF else ' (nouvelle matière)');d.text((14,y+10),w,font=f(22),fill=(255,255,255),stroke_width=3,stroke_fill=(20,22,25))
    d.rectangle((958,y,961,y+H),fill=(30,34,38))
s.save('/tmp/claude-0/s/676820219990/scratchpad/v25/vues/.t.jpg',quality=90);__import__('os').rename('/tmp/claude-0/s/676820219990/scratchpad/v25/vues/.t.jpg','/tmp/claude-0/s/676820219990/scratchpad/v25/vues/armes_avant_apres.jpg');print(s.size)
