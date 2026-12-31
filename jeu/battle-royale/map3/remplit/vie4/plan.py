"""plan.py regex niveau sortie.png : un etage vu de dessus (murs noirs, portes bleu, interdits rose, pieces vides orange, atteint vert pale, nos objets rouge)"""
from meuble import *
from PIL import Image
m,q,li=next(b for b in json.load(open('liste.json')) if re.search(sys.argv[1],b[0]));B=Bat(m,q);V=B.niveaux();V=sorted([v for v in V if v[1].sum()*CEL*CEL>40],key=lambda v:v[0]);L,M,F=V[int(sys.argv[2])]
N=Niveau(B,L,M,F,None);at=atteint(B,L,'%s|%.2f|%.2f'%(m,q[0],q[1]));I=np.full((*M.shape,3),255,'u1');I[at]=(215,240,215);I[N.X]=(250,205,220);I[N.ob<1.75]=(170,170,170)
for z,a,l,pa in pieces(B,N,L,M,F,at):
    if not l: I[z&~N.X]=(255,170,60);I[z&N.X]=(255,120,90);print(round(a,1),'m2 large',round(2*nd.distance_transform_edt(np.pad(z,1)).max()*CEL,1),'atteint',round(pa,2),'centre',np.argwhere(z).mean(0).round())
I[N.D]=(60,90,255);I[B.mur(L,1.45)]=0
for f in glob.glob('t_*.json'):
    for n,b,g,o in json.load(open(f))[0]:
        if n==m and abs(b[0]-q[0])<.1:
            for a in o:
                u=loc(np.array(a[1:4]),q)
                if abs(u[2]-L)<2.2: i,j=((u[:2]-B.o[:2])/CEL).astype(int);I[max(i-2,0):i+3,max(j-2,0):j+3]=(220,0,0)
k=max(1,1100//max(I.shape));Image.fromarray(I.transpose(1,0,2)[::-1]).resize((I.shape[0]*k,I.shape[1]*k),0).save(sys.argv[3]);print([round(v[0],1) for v in V],I.shape)
