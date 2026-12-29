from forme_tmp import *
from PIL import Image,ImageDraw
G=ECARTS[:24,:24].copy();G[G>1e8]=np.nan
print('g',GRANDE_G,'lieux',len(LIEUX),'jouable km2',round(float(((rivage(gx,gy)>4)&(mont(gx,gy)>-30)).sum()*64/1e6),2),'plus proche',np.nanmin(G,1).round().astype(int).tolist())
im=Image.new('RGB',(1000,1000),(120,190,220));d=ImageDraw.Draw(im);p=lambda x,y:((x+1280)*1000/2560,(1280-y)*1000/2560)
d.polygon([p(*q) for q in COTEP],fill=(170,185,120));d.polygon([p(*q) for q in ILOTP],fill=(170,185,120));d.polygon([p(*q) for q in ARCP]+[p(1400,1400)],fill=(190,190,195))
for l in LIEUX: d.polygon([p(*q) for q in l.tour_de()],fill=(200,140,100) if not l.petit else (240,220,160),outline=(60,50,40));d.text(p(l.x-60,l.y+14),l.nom[:12],fill=(0,0,0))
im.save(ICI+'../travail/forme.png')
