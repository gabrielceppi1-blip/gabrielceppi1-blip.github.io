# is there a dark rim around the clouds? black-hat of the light (closing 9 px minus the picture), sky only
import sys,numpy as np
from PIL import Image,ImageFilter
for f in sys.argv[1:]:
    i=Image.open(f).convert('RGB');b=i.convert('L').filter(ImageFilter.GaussianBlur(1));c=b.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(13));h=np.asarray(c,float)-np.asarray(b,float);s=h[0:190,330:860];a=np.asarray(i,float)[0:190,330:860]
    print('%-44s'%f,'liseré moyen %.2f'%s.mean(),'99e %.1f'%np.percentile(s,99),'max %.0f'%s.max(),'ciel moyen',a.mean((0,1)).round(),'plus sombre 2%%: %.0f'%np.percentile(a.mean(2),2))
