import sys,os
from PIL import Image
import numpy as np
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB').resize((640,360)),np.float32)/255; l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722]); s=a@np.array([.2126,.7152,.0722]); print(os.path.basename(f),'sous 0,05 : %.0f %%'%((l<.05).mean()*100),'| sous 0,012 : %.0f %%'%((l<.012).mean()*100),'| médiane linéaire %.3f'%np.median(l),'| clair écran %.2f'%s.mean())
