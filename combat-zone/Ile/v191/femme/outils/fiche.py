"""vues/femme.jpg: the sheet for the player."""
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/vues/'; F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',s); S=Image.new('RGB',(2400,1960),(22,25,27)); d=ImageDraw.Draw(S)
def met(n,x,y,t): i=Image.open(D+n+'.jpg'); i=i.crop((0,20,i.width,i.height)); S.paste(i,(x,y)); w,h=i.size; d.rectangle([x,y+h,x+w-1,y+h+44],fill=(0,0,0)); f=F(25); assert d.textlength(t,font=f)<w-20,(t,d.textlength(t,font=f),w); d.text((x+14,y+h+7),t,font=f,fill=(255,226,138))
d.text((24,18),'LA FEMME  ·  même squelette et mêmes mouvements que l’homme, un visage et une carrure à elle',font=F(34),fill=(240,240,236))
met('p_visage',20,80,'Son visage, à un mètre'); met('p_louve',900,80,'Louve : elle est à tout le monde'); met('p_banquise',1480,80,'Banquise'); met('p_eclipse',1940,80,'Éclipse')
met('p_dos',20,1140,'De dos'); met('p_vise',480,1140,'En match : elle vise'); met('p_court',1120,1140,'Elle court'); met('p_bas',1760,1140,'Elle s’accroupit'); S.save(D+'femme.jpg',quality=90); print(S.size)
