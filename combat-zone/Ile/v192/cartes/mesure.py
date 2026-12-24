# mesure.py picture…: how dark? share of the picture under 0.05 linear (wanted: less than 8 %), under 12 % of brightness, mean
import sys,numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB').resize((480,270)),np.float32)/255;l=((a**2.2)*[.2126,.7152,.0722]).sum(2);s=a@np.array([.2126,.7152,.0722]);print(f.split('/')[-1],'sous 0,05 :',round(float((l<.05).mean())*100,1),'% ; sous 12 % :',round(float((s<.12).mean())*100,1),'% ; moyenne',round(float(s.mean()),2))
