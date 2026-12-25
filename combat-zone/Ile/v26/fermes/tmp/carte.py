import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/outils')
from monde import *
from PIL import Image,ImageDraw,ImageFont
pl,H,A=lire();I=pl['inst'];K=3
im=Image.open(S+'plus26/carte_2.webp').convert('RGB').resize((897*K,897*K));d=ImageDraw.Draw(im)
gy,gx=np.gradient(H);sl=np.hypot(gx,gy)
ov=np.zeros((897,897,4),np.uint8);ov[sl>.16]=(255,120,0,70);ov[sl>.3]=(255,0,0,110)
o=Image.fromarray(ov).resize(im.size,0);im.paste(o,(0,0),o)
P=lambda x,y:((x+448.5)*K,(448.5-y)*K)
for r in pl['routes']:d.line([P(*p[:2]) for p in r],fill=(255,255,0),width=5)
d.line([P(*p[:2]) for p in pl['rail']['voie']],fill=(0,0,0),width=4)
F=ImageFont.load_default(13)
for k,L in I.items():
    a=A.get(k)
    if k.startswith(('sapin','arbre')):
        for v in L:x,y=P(*v[:2]);d.ellipse([x-2,y-2,x+2,y+2],fill=(0,90,0))
        continue
    b=boite(a) if a else None
    if not b or (b[2]-b[0])*(b[3]-b[1])<16 or k.startswith(('buisson','rocher','dir_','voie')):continue
    for v in L:
        g=math.radians(v[3]);e=v[4];Q=[P(v[0]+(u*math.cos(g)-w*math.sin(g))*e,v[1]+(u*math.sin(g)+w*math.cos(g))*e) for u,w in((b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3]))]
        d.polygon(Q,outline=(0,0,255) if not k.endswith(('_11','_12','_13')) or 'val' in k else (255,0,255),width=2)
        if k.startswith(('maison','bouti')):d.text(P(v[0],v[1]),k[7:],fill=(255,255,255),font=F,stroke_width=2,stroke_fill=(0,0,0))
for x in range(-400,401,100):
    d.line([P(x,-448),P(x,448)],fill=(255,255,255),width=1);d.line([P(-448,x),P(448,x)],fill=(255,255,255),width=1);d.text(P(x,440),str(x),fill=(255,0,0),font=F);d.text(P(-446,x),str(x),fill=(255,0,0),font=F)
im.save('tmp/carte.png')
for i in range(2):
    for j in range(2):im.crop((i*1345,j*1345,i*1345+1345,j*1345+1345)).save(f'tmp/c{j}{i}.jpg',quality=80)
