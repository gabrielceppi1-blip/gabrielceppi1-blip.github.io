"""liste7.py <pret> : modeles poses (z > -100), points/m median (surface near), nombre de poses, surface, taille : classes par score poses x surface / points"""
import sys,os;A=sys.argv[1].rstrip('/')+'/';sys.path[:0]=[os.path.dirname(os.path.realpath(__file__))+'/../dessin4'];sys.argv=['x',A,'/x']
from uv import *
from PIL import Image
from collections import Counter
c=json.load(open(A+'m2_carte.json'));I=c['inst'];N=Counter()
print(type(I),str(I)[:200],file=sys.stderr)
for q in (I if isinstance(I,list) else [dict(n=n,l=l) for n,l in I.items()]):
    if isinstance(q,dict) and 'l' in q:
        for x in q['l']: N[q['n']]+=x[2]>-100
    else: n,x=(q[0],q[1:]) if isinstance(q,list) else (q.get('n') or q.get('a'),q.get('p'));N[n]+=x[2]>-100
pq=json.load(open(A+'m2_paquets.json'));J={};Z={};O=[]
def dim(f):
    if f not in Z:
        g=A+f;g=g if os.path.exists(g) else '/home/user/gabrielceppi1-blip.github.io/fichiers/photos/batiments/'+f;Z[f]=Image.open(g).size if os.path.exists(g) else None
    return Z[f]
for n,nb in N.items():
    if nb<1 or n not in pq: continue
    f=pq[n][0]
    if not os.path.exists(A+f+'.json'): continue
    if f not in J: J[f]=(json.load(open(A+f+'.json')),np.memmap(A+f+'.bin',np.uint8,'r'))
    j,B=J[f];a=j['assets'].get(n)
    if not a: continue
    AR=[];PM=[];ap=0;mats=set();lo=[];hi=[]
    for k in a['parts'].get('near',[]):
        if not k.get('i') or k['i']>600000: continue
        r=rangs(B,k);t=place(B,k)[r];ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;d=j['mats'].get(k['m']) or {};lo.append(t.reshape(-1,3).min(0));hi.append(t.reshape(-1,3).max(0));W=dim(d['couleur']) if d.get('couleur') else None
        if W and k.get('u') is not None: w=lire(B,k,'u')[r]*W;p=np.sqrt(np.abs(np.linalg.det(w[:,1:]-w[:,:1]))/2/np.maximum(ar,1e-9));mats.add(d['couleur'])
        else: p=np.zeros(len(ar));mats.add('-')
        AR.append(ar);PM.append(p)
    if not AR: continue
    ar,p=np.concatenate(AR),np.concatenate(PM);o=p.argsort();cs=ar[o].cumsum();T=np.max(hi,0)-np.min(lo,0);med=p[o][np.searchsorted(cs,cs[-1]/2)];O.append((nb*min(cs[-1],150)**.5/(max(med,4)),n,nb,med,p[o][np.searchsorted(cs,cs[-1]*.25)],cs[-1],T,f,len(ar),sorted(mats)))
for x in sorted(O,key=lambda x:-x[0]): print('%6.1f %-26s x%-4d %4.0f pts/m (q1 %4.0f) %6.1f m2 %5.1f x%5.1f x%5.1f %-9s %6d tri %s'%(*x[:6],*x[6],x[7],x[8],' '.join(x[9])[:70]))
