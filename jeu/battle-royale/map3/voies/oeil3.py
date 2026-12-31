import json,numpy as np
from PIL import Image,ImageDraw
g=np.load('rail_gare_avant.npy');o=np.array([w for w in json.load(open('neuf_avant_raccord.json')) if w['nom']=='RAIL'][0]['pts']);n=np.array([w for w in json.load(open('neuf.json')) if w['nom']=='RAIL'][0]['pts'])
I=Image.new('RGB',(1300,650),'white');d=ImageDraw.Draw(I)
for k,(cx,cy) in enumerate([(296,77),(555,-20)]):
    q=lambda p:[(325+650*k+(x-cx)*7,325-(y-cy)*7) for x,y in p if abs(x-cx)<46 and abs(y-cy)<46]
    for p,c,l in [(g,(0,160,0),7),(o,(220,60,40),5),(n,(20,40,220),2)]:
        s=q(p)
        if k==1 and len(s)>1 or k==0 and len(s)>1:
            for a,b in zip(s,s[1:]):
                if np.hypot(a[0]-b[0],a[1]-b[1])<40: d.line([a,b],fill=c,width=l)
I.save('raccord.png')
