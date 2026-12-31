"""vue d'un lieu cuit : W mur, chiffre = hauteur relative (dalle comprise), # objet, + dalle epaisse >.25"""
from base import *
from plan_ch import LX
X=Map('essai/pret','essai/data');M=np.load('murs.npz')
for a in sys.argv[1:]:
    nom,cx,cy,Rx,Ry=a.split(',')[:5];cx,cy,Rx,Ry=map(float,(cx,cy,Rx,Ry));m=list(LX).index(nom);lx,ly,cap,R=LX[nom];mu,ap=M['m%d'%m],M['a%d'%m].astype(float);c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap))
    O=Image.new('L',(N,N));d=ImageDraw.Draw(O)
    for n,l in X.C['inst'].items():
        if n in X.DI and not n.startswith(('entrepot','dt_herbe')): [d.polygon([(x+R_,R_-y) for x,y in coins(X.DI,n,q)],fill=1,outline=1) for q in l if q[2]>-100]
    O=np.array(O)>0;z0=X.sol(cx,cy)-5;print('##',nom,'z0 %.1f'%z0,'x',cx-Rx,cx+Rx);print('     '+''.join('%-10d'%x for x in np.arange(cx-Rx,cx+Rx+1,20)))
    for y in np.arange(cy+Ry,cy-Ry-.1,-4):
        t=''
        for x in np.arange(cx-Rx,cx+Rx+.1,2):
            u,v=(x-lx)*c+(y-ly)*s,-(x-lx)*s+(y-ly)*c;i,j=int((R-v)*5),int((u+R)*5);w=mu[max(0,i-9):i+10,max(0,j-5):j+5]
            t+='=' if X.route(x,y)[0]<.5 else 'W' if w.size and w.mean()>.06 else '#' if O[int(R_-y-1.5):int(R_-y+2),int(x+R_-1):int(x+R_+1)].mean()>.3 else '0123456789ABCDEFGHIJ'[int(np.clip(X.sol(x,y)+(ap[i,j] if w.size else 0)-z0,0,19))]
        print('%5d'%y+t)
