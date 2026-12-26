"""grille.py sortie.jpg colonnes largeur images… : une planche, noms dessus."""
import sys,os
from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);L=[f for f in sys.argv[4:] if os.path.exists(f)];l=w//c;h=l*9//16;P=Image.new('RGB',(w,h*((len(L)+c-1)//c)))
for i,f in enumerate(L): P.paste(Image.open(f).convert('RGB').resize((l,h),Image.LANCZOS),(i%c*l,i//c*h));ImageDraw.Draw(P).text((i%c*l+6,i//c*h+4),os.path.basename(f)[:-4],fill='white',stroke_width=2,stroke_fill='black')
P.save(o,quality=86)
