import json,os,shutil,numpy as np
from PIL import Image
m=json.load(open('rue/unity/materiaux.json'));o='web/tex';os.makedirs(o,exist_ok=True);big=('plaster','brick','trim','Route','covered','concrete_p','plank','floor_t','painted','grey_p','plastered','facade')
use=set()
for n,v in m.items():
    for k in('couleur','relief','rugosite_metal','transparence'):
        if k in v:use.add((v[k],k))
tot=0
for f,k in sorted(use):
    d=f'{o}/{f.rsplit(".",1)[0]}.webp'
    if os.path.exists(d):continue
    i=Image.open('rue/unity/Textures/'+f);i=i.convert('RGBA' if i.mode in('RGBA','LA','P') and k in('couleur','transparence') else 'RGB')
    s=1024 if any(b in f for b in big) else 512
    if k!='couleur' and not 'Route' in f:s=min(s,512) if k=='rugosite_metal' else s
    r=s/min(i.size) if min(i.size)>s else 1;i=i.resize((round(i.size[0]*r),round(i.size[1]*r)),Image.LANCZOS);i.save(d,quality=80 if k!='relief' else 84);tot+=os.path.getsize(d)
print(len(use),tot/1e6,{n:v for n,v in m.items() if 'transparence' in v})
