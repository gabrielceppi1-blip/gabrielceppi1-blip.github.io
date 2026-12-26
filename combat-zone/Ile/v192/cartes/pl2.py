# pl2.py <id> <out> name…: two by two on a sheet, with the share of dark
import sys;from PIL import Image,ImageDraw;import numpy as np
V=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/';L=sys.argv[3:];o=Image.new('RGB',(1920,540*((len(L)+1)//2)));d=ImageDraw.Draw(o)
for k,n in enumerate(L):
    i=Image.open(V+'vues/'+n+'.jpg').convert('RGB').resize((960,540),Image.LANCZOS);a=np.asarray(i.resize((480,270)),np.float32)/255;l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722]);o.paste(i,(k%2*960,k//2*540));d.text((k%2*960+8,k//2*540+6),f'{n}  sous .05: {(l<.05).mean()*100:.0f} %  med {np.median(l):.3f}',fill=(255,255,0));print(n,f'{(l<.05).mean()*100:.0f} % med {np.median(l):.3f}')
o.save(V+f'tmp/{sys.argv[2]}.jpg',quality=86)
