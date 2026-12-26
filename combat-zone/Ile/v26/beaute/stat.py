import sys,glob
import numpy as np
from PIL import Image
# stat.py files… : what the eye gets, in numbers (level only)
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB').resize((480,270),Image.LANCZOS),np.float32)/255;l=a@np.array([.3,.59,.11],np.float32);mx=a.max(2);mn=a.min(2);s=(mx-mn)/np.maximum(mx,.02)
    p=np.percentile(l,[1,5,25,50,75,95,99]);b=np.asarray(Image.fromarray((l*255).astype('uint8')).resize((30,17),Image.BOX),np.float32)/255
    print('%-34s'%'/'.join(f.split('/')[-2:]),' '.join('%.2f'%x for x in p),'| noir<.08 %4.1f%%'%(100*(l<.08).mean()),'sombre<.16 %4.1f%%'%(100*(l<.16).mean()),'sat %.2f'%s.mean(),'grain %.3f'%np.abs(np.diff(l,axis=1)).mean(),'grand %.3f'%b.std())
