# chaleur.py <log> <map> <half x> <half y>: the deaths of all the matches laid on the top view
import sys,re,json,collections
from PIL import Image,ImageDraw
D=sys.path[0]+'/..';log,m,X,Y=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
P=[];
for l in open(log):
    if l.startswith('MORTS') and '; P ' in l: P+=json.loads(l.split('; P ',1)[1])
im=Image.open(f'{D}/vues/plan_{m}.png').convert('RGB');k=20*im.width/((2*X+2)*20);d=ImageDraw.Draw(im,'RGBA')
u=lambda x:(x+X+1)*k; v=lambda y:(Y+1-y)*k
for x,y in P: d.ellipse([u(x)-.8*k,v(y)-.8*k,u(x)+.8*k,v(y)+.8*k],fill=(230,30,30,22))
im.save(f'{D}/vues/morts_{m}.png',optimize=True)
C=collections.Counter((x//5,y//5) for x,y in P);t=C.most_common(1)
print(m,'morts',len(P),'case de 5 m la plus chargée %.1f %%'%(100*t[0][1]/len(P)) if P else '')
