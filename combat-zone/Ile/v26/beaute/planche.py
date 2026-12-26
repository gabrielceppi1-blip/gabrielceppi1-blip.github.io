import sys
from PIL import Image,ImageDraw
# planche.py out.jpg width a.jpg b.jpg … : two columns
o,w,*L=sys.argv[1:];w=int(w)//2;I=[Image.open(f).convert('RGB') if f!='-' else Image.new('RGB',(960,540)) for f in L];h=[round(w*i.height/i.width) for i in I];r=[max(h[k:k+2]) for k in range(0,len(I),2)];im=Image.new('RGB',(w*2,sum(r)));y=0
for k,i in enumerate(I):
    im.paste(i.resize((w,h[k]),Image.LANCZOS),(k%2*w,y))
    if k%2: y+=r[k//2]
im.save(o,quality=86)
