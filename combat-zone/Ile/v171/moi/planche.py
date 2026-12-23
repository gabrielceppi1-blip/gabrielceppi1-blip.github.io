# python3 planche.py out.jpg cols w h img…  : contact sheet with the names
import sys
from PIL import Image,ImageDraw,ImageFont
o,c,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);L=sys.argv[5:];F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);s=Image.new('RGB',(c*(w+4),((len(L)+c-1)//c)*(h+4)),(10,11,12));d=ImageDraw.Draw(s)
for k,n in enumerate(L):
    x,y=k%c*(w+4),k//c*(h+4);s.paste(Image.open(n).convert('RGB').resize((w,h)),(x,y));d.text((x+5,y+4),n.split('/')[-1][:-4],font=F,fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
s.save(o,quality=84)
