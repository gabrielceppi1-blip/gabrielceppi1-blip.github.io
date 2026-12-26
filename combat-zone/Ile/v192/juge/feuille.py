import sys,glob,os,json
from PIL import Image,ImageDraw
import numpy as np
i=sys.argv[1];D='/tmp/claude-0/s/676820219990/scratchpad/v192/juge/';L=sorted(glob.glob(D+f'f/{i}/*.jpg'));c=int(sys.argv[2]) if len(sys.argv)>2 else 3;l=(len(L)+c-1)//c;W,H=800,450;o=Image.new('RGB',(W*c,H*l));dr=ImageDraw.Draw(o)
for k,f in enumerate(L):
    im=Image.open(f).convert('RGB');o.paste(im.resize((W,H),Image.LANCZOS),(k%c*W,k//c*H));a=np.asarray(im.resize((480,270)),np.float32)/255;q=(a**2.2)@np.array([.2126,.7152,.0722],np.float32);s=(q<.05).mean()*100;dr.text((k%c*W+6,k//c*H+4),f'{os.path.basename(f)[:-4]}  {s:.0f} %',fill=(255,255,0));print(os.path.basename(f)[:-4],'sous .05 %.0f %%'%s,'sous .012 %.0f %%'%((q<.012).mean()*100),'moy %.2f'%a.mean())
o.save(D+f'{i}.jpg',quality=85)
