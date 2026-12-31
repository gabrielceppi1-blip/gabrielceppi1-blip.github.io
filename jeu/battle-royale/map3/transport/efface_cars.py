"""efface_cars.py : enleve marque, logos, numeros des trois cars (tv_cf_car*_col.webp, 512 x 512). Ecrit dans ../sans_marque/."""
import numpy as np
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/transport/'
# x0,y0,x1,y1 (repere 1536) et sens du remplissage : h = entre gauche et droite, v = entre haut et bas
Z=[(808,832,1006,884,'h'),(1312,836,1494,880,'h'),(1026,918,1276,962,'h'),(1122,1240,1184,1294,'h'),(924,1206,1386,1236,'h'),(10,868,176,908,'d'),(362,708,408,766,'h'),(1140,312,1322,337,'g'),(1340,376,1420,404,'d')]
PL=[(1072,818,1232,854),(306,614,462,638)]
r=np.random.default_rng(3)
for k in('','2','3'):
    a=np.asarray(Image.open(D+f'pret/tv_cf_car{k}_col.webp').convert('RGB')).astype(float).copy()
    for x0,y0,x1,y1,s in Z:
        x0,y0,x1,y1=[int(round(v/3)) for v in(x0,y0,x1,y1)]
        g=np.median(a[y0:y1,max(0,x0-4):max(1,x0)],1);d=np.median(a[y0:y1,x1:x1+4],1);t=np.linspace(0,1,x1-x0)[None,:,None]
        if s=='g': d=g
        if s=='d': g=d
        a[y0:y1,x0:x1]=g[:,None]*(1-t)+d[:,None]*t+r.normal(0,1.2,(y1-y0,x1-x0,1))
    for q in PL:
        x0,y0,x1,y1=[int(round(v/3)) for v in q];b=a[y0:y1,x0:x1];a[y0:y1,x0:x1]=np.percentile(b.reshape(-1,3),80,0)
    Image.fromarray(a.clip(0,255).astype('uint8')).save(D+f'sans_marque/tv_cf_car{k}_col.webp',quality=92)
I=[Image.open(D+f'sans_marque/tv_cf_car{k}_col.webp').convert('RGB').resize((900,900),3) for k in('','2','3')]
B=Image.new('RGB',(1800,900));B.paste(I[0],(0,0));B.paste(I[1],(900,0));B.save('/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/sorties/cars2.jpg',quality=90)
