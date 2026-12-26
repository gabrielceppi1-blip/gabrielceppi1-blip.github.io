# luire.py <pictures…> : how light each picture is, and a sheet of them all (vues/planche.jpg)
import sys
from PIL import Image
import numpy as np
L=[]
for f in sys.argv[1:]:
    i=Image.open(f).convert('RGB');a=np.asarray(i,float)@[.2126,.7152,.0722];print(f.split('/')[-1],i.size,'moyenne %.0f, part sous 20 : %.1f %%, sous 40 : %.0f %%, brûlé : %.1f %%'%(a.mean(),(a<20).mean()*100,(a<40).mean()*100,(a>250).mean()*100));L.append(i.resize((960,540)))
n=2;S=Image.new('RGB',(960*n,540*((len(L)+1)//n)))
for k,i in enumerate(L):S.paste(i,(960*(k%n),540*(k//n)))
S.save(sys.path[0]+'/../vues/planche.jpg',quality=86)
