"""planche.py <folder> <kind> <out> d1 d2 … : these pictures side by side, cut around the house"""
import sys,json
from PIL import Image
D,k,o,*L=sys.argv[1:];J={(q['k'],q['d']):q for q in json.load(open(D+'/liste.json'))};W=[]
for d in map(int,L):
    im=Image.open(f'{D}/{k}_{d:03d}.jpg');b=J[(k,d)]['b'];m=(b[2]-b[0])*.12;im=im.crop((int(b[0]-m),int(b[1]-m),int(b[2]+m),int(b[3]+m)));W.append(im.resize((380,int(380*im.size[1]/im.size[0])),Image.LANCZOS))
h=max(i.size[1] for i in W);n=min(4,len(W));r=-(-len(W)//n);s=Image.new('RGB',(380*n,h*r))
for i,im in enumerate(W):s.paste(im,((i%n)*380,(i//n)*h))
s.save(o,quality=88);print(s.size)
