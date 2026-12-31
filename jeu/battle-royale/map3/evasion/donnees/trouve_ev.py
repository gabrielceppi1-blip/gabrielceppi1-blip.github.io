"""trouve_ev.py : ou poser les 4 scenes (pentes, eau, routes, rail, lieux, scenes des autres)"""
import json,gzip,math,os,sys,numpy as np
from scipy import ndimage as nd
from PIL import Image,ImageDraw
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';T=E+'final/vite/tout32/';N,R=2561,1280
C=json.load(open(T+'pret/m2_carte.json'));G=json.load(open(T+'pret/m2_jeu.json'));PL=json.load(open(T+'data/m2_placements.json'))
b=np.frombuffer(gzip.open(T+'pret/m2_sol.bin.gz').read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);H=(np.cumsum(d,1)&65535)/65535*276-16
np.save(E+'evasion/essai/H.npy',H.astype('f4'));yy,xx=np.mgrid[0:N,0:N];X,Y=xx-R,R-yy
def lignes(L,r=0):
    m=Image.new('1',(N,N));g=ImageDraw.Draw(m)
    for P in L: g.line([(p[0]+R,R-p[1]) for p in P],fill=1,width=1)
    return np.array(m)
dist=lambda m:nd.distance_transform_edt(~m)
ro=dist(lignes([(q['pts'] if isinstance(q,dict) else q) for q in G['routes']]));ra=dist(lignes([G['rail']['voie']]+[v for k,v in G['rail'].items() if k!='voie' and isinstance(v,list) and v and isinstance(v[0],list) and len(v[0])>1 and not isinstance(v[0][0],list)]));ri=dist(lignes([C['riviere']]))
t=open(E+'reduit/applique.py').read();i=t.index('GARDE');print(t[max(0,i-200):i+1500])
m=Image.new('1',(N,N));g=ImageDraw.Draw(m);NO=[]
for q in PL['quartiers']+G['petits']+G['quartiers']:
    if q['nom'] in t or 'GÉANTES' in q['nom'] or 'LAC' in q['nom']: g.polygon([(x+R,R-y) for x,y in q['contour']],fill=1);NO.append(q['nom'])
    else: print('ote',q['nom'],q['centre'])
li=dist(np.array(m));SC=[(q['x'],q['y'],q['nom']) for f in('campagne','guerre') for q in json.load(open(E+f+'/donnees/places.json'))]+[(*q[:2],'q') for q in json.load(open(E+'quetes/reserve.json'))]+[(394,-78,'g'),(290,330,'lac'),(290,300,'lac'),(290,360,'lac')]
m=np.zeros((N,N),bool)
for q in SC: m[int(round(R-q[1])),int(round(q[0]+R))]=1
sc=dist(m);ce=np.hypot(X-120,Y-50);me=dist(H<0.);te=dist(H>=0.)
def penche(r): return nd.maximum_filter(H,2*r+1)-nd.minimum_filter(H,2*r+1)
np.savez_compressed(E+'evasion/essai/dist.npz',ro=ro.astype('f4'),ra=ra.astype('f4'),ri=ri.astype('f4'),li=li.astype('f4'),sc=sc.astype('f4'))
A=np.zeros((N,N),bool)
arb=np.zeros((N,N))
for k,v in C['inst'].items():
    if k.startswith(('arbre','sapin','pin')):
        for q in v:
            if abs(q[0])<1270 and abs(q[1])<1270: arb[int(R-q[1]),int(q[0]+R)]+=1
D15=nd.gaussian_filter(arb,12)*2*math.pi*144
def donne(nom,ok,note,k=10,e=70):
    I=np.argwhere(ok);s=note[ok];o=np.argsort(-s);out=[]
    for j in o:
        y,x=I[j]
        if all(math.hypot(x-a,y-b_)>e for a,b_ in out): out.append((x,y))
        if len(out)>=k: break
    print(nom)
    for x,y in out: print('  ',(int(x-R),int(R-y)),'z %.1f'%H[y,x],'route %.0f rail %.0f riv %.0f lieu %.0f scene %.0f mer %.0f centre %.0f arbres %.0f'%(ro[y,x],ra[y,x],ri[y,x],li[y,x],sc[y,x],me[y,x],ce[y,x],D15[y,x]),'pente12 %.1f pente20 %.1f'%(p12[y,x],p20[y,x]))
p12,p20=penche(12),penche(20);base=(ce<915)&(sc>75)&(li>62)&(ra>25)
donne('EPAVE',base&(ce<925)&(abs(H)<.25)&(ro>30)&(ri>60),-(p20)+0*li,14,60)
donne('CABANE',base&(ro>22)&(ri>25)&(H>3)&(p12<5),D15*1.-p12*3-np.maximum(ro-120,0)*.05,10,90)
donne('CAMP',base&(ri>16)&(ri<48)&(ro>14)&(H>1.5),-p12-ro*.01,10,60)
donne('BALLON',base&(ro>22)&(ro<110)&(H>6)&(ri>30),-p20*1.5-D15*.5,12,90)
