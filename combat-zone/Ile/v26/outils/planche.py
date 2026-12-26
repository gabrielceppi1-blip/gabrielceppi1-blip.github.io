"""python3 planche.py <out.jpg> <columns> <width of one> picture… : a contact sheet"""
import sys
from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);P=[Image.open(p).convert('RGB') for p in sys.argv[4:]];h=max(round(w*p.height/p.width) for p in P);S=Image.new('RGB',(c*(w+3),-(-len(P)//c)*(h+3)))
for i,p in enumerate(P):S.paste(p.resize((w,round(w*p.height/p.width)),Image.LANCZOS),(i%c*(w+3),i//c*(h+3)))
S.save(o,quality=88)
