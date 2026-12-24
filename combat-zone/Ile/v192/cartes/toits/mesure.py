import sys
from PIL import Image
import numpy as np
D=sys.argv[1]+'/vues/'; t=[]
for n in sys.argv[2:]:
    a=np.asarray(Image.open(D+n+'.jpg').convert('RGB').resize((480,270)),np.float32)/255; l=(a**2.2)@np.array([.2126,.7152,.0722],np.float32); s=a.mean(2); t.append((l<.05).mean()); print(f'{n:9s} sous .05 : {(l<.05).mean()*100:4.0f} %   sous .02 : {(l<.02).mean()*100:4.0f} %   moyenne ecran {s.mean():.2f}')
print('moyenne', round(float(np.mean(t))*100,1),'%')
