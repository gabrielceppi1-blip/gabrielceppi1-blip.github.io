import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
import numpy as np
from parts import *
from PIL import Image,ImageDraw
V,F0,F1,NM,PAR,Hd,part,info=lit(); C=[(90,200,90),(60,60,70),(230,160,60),(170,100,60),(80,120,220),(200,60,200),(60,200,200),(230,230,80),(240,170,150),(255,255,255)]
for pg,F in(('a',F0),('b',F1)):
    im=Image.new('RGB',(1024,1024),(20,20,20)); d=ImageDraw.Draw(im)
    for f in F: d.polygon([tuple(V[i,6:8]*1024) for i in f],fill=C[part[f[0]]])
    im.save(f'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/vues/uv10_{pg}.png')
print(NOMS,[(NOMS[p],int((part[F0[:,0]]==p).sum()),int((part[F1[:,0]]==p).sum())) for p in range(10)]); print(V[:,17].min(),V[:,17].max(),V[part==8,:3].min(0),V[part==8,:3].max(0),V[part==9,:3].min(0),V[part==9,:3].max(0))
