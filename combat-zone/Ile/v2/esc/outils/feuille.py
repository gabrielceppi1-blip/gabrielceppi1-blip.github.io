"""python3 feuille.py <id> [w]: the views of the bench, each with the workshop's picture under it when there is one → vues/f_<id>.jpg"""
import sys,os,json,glob
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/676820219990/scratchpad/';i=sys.argv[1];w=int(sys.argv[2]) if len(sys.argv)>2 else 640;h=w*9//16
fin={os.path.splitext(os.path.basename(f))[0]:f for f in glob.glob(S+f'v192/cartes/{i}/vues/finales/*.jpg')}
L=[]
for q in json.load(open(S+f'v2/esc/log/l_{i}.json')):
    f=S+f'v2/esc/vues/{i}/{q["n"]}.jpg'
    if not os.path.exists(f): continue
    L.append((q['n'],f))
    if q['n'].startswith('c_'):
        for k,g in fin.items():
            if q['n'][2:] in k: L.append(('atelier '+k,g))
c=3;o=Image.new('RGB',(w*c,h*((len(L)+c-1)//c)));d=ImageDraw.Draw(o)
for k,(n,f) in enumerate(L):
    x,y=k%c*w,k//c*h;o.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(x,y));d.rectangle((x,y,x+9*len(n)+8,y+14),fill=(0,0,0));d.text((x+4,y+2),n,fill=(255,230,120))
o.save(S+f'v2/esc/vues/f_{i}.jpg',quality=86);print(i,len(L),o.size)
