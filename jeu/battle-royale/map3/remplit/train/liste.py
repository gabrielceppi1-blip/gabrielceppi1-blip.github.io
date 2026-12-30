"""liste.py : ce qui se trouve sur l'emprise de la nouvelle ligne (plate-forme + talus), l'ancienne voie, les villes frolees. -> liste.json"""
import json,math,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'remplit')
import outil,outil_leger as OL
from collections import Counter
from scipy.spatial import cKDTree
X=outil.Map(S+'final/etat/pret',S+'final/etat/data');C,PL=X.C,X.PL;f=json.load(open(S+'train/ligne.json'));L=np.array(f['voie']);n=len(L)
e=np.abs(OL.sol(*L.T[:2])-L[:,2]+.35);w=3.2+1.5*e;tu=np.zeros(n,bool)
for a,b in f['ponts']: w[a:b]=4.
for a,b in f['tunnels']: tu[a+6:b-6]=1
w[tu]=-99;T=cKDTree(L[:,:2]);ici=lambda x,y,r:(lambda d,k:(int(k),float(d-w[k]-r)))(*T.query((x,y)))
def coins(m,x,y,t,s=1):
    (a,b,_),(u,v,_2)=X.DI[m][:2];c,q=math.cos(math.radians(t))*s,math.sin(math.radians(t))*s;g=np.linspace(0,1,9);return[(x+p*c-r*q,y+p*q+r*c) for p in a+(u-a)*g for r in b+(v-b)*g]
O=json.load(open('objets.json'));bat=[];gros=[];pet=Counter();arb=Counter();det=[]
for K,D in((bat,O['bat']),(gros,O['gros'])):
    for b in D:
        if b[0].startswith(('gm_','entrepot_gm','entrepot_mt')): continue          # la gare centrale garde sa voie
        q=[(k,d) for k,d in(ici(*p,0) for p in coins(*b)) if d<0]
        if q: k,d=min(q,key=lambda v:v[1]);K.append([b[0],round(b[1]),round(b[2]),k,round(d,1)])
for m,l in C['inst'].items():
    if m.startswith(('gm_','mt_','feu_passage')): continue
    veg=m.startswith(('arbre','sapin','ca_buisson','buisson','rocher','souche','herbe'))
    for q in l:
        if q[2]<-100 or not veg and X.rayon(m)>4.5: continue
        k,d=ici(q[0],q[1],.6 if veg else min(2.,X.rayon(m)))
        if d<0: (arb if veg else pet)[m]+=1;veg or det.append([m,round(q[0]),round(q[1]),k])
autre={k:[[round(v) for v in q if isinstance(v,(int,float))][:2] for q in l if ici(*[v for v in q if isinstance(v,(int,float))][:2],1.)[1]<0] for k,l in dict(shops=PL['shops'],vehicules=PL['vehicules'],quads=PL['quads'],helis=PL['helis'],snipers=PL['snipers']).items()}
cof=[q if isinstance(q,dict) else list(q) for q in C['coffres']];xy=lambda q:(q['x'],q['y']) if isinstance(q,dict) else tuple([v for v in q if isinstance(v,(int,float))][:2]);autre['coffres']=[[round(v) for v in xy(q)] for q in cof if ici(*xy(q),1.)[1]<0]
autre['tyroliennes']=[t['n'] for t in PL['tyroliennes'] if min(ici(*t['de'][:2],3)[1],ici(*t['a'][:2],3)[1])<0]
bo=np.array([p[:2] for p in PL['bots']['points']]);d,k=T.query(bo);autre['points_bots']=int((d<w[k]+.5).sum())
z=np.load('base_train.npz');g=lambda N,p:z[N][np.round((p[:,0]+1280)/2).astype(int),np.round((p[:,1]+1280)/2).astype(int)]
V=z['V'];dv=T.query(V[:,:2])[0];loin=dv>4;su=lambda q:[(int(a),int(b)) for a,b in zip(np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])==1),np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])==-1))]
def dedans(c,p):
    c=np.array([q[:2] for q in c]);o=np.zeros(len(p),bool)
    for a,b in zip(c,np.roll(c,-1,0)): o^=((a[1]>p[:,1])!=(b[1]>p[:,1]))&(p[:,0]<(b[0]-a[0])*(p[:,1]-a[1])/((b[1]-a[1]) or 1e-9)+a[0])
    return o
vil=[]
for q in PL['quartiers']+PL['petits']:
    i=dedans(q['contour'],L[:,:2])&~tu
    if i.any(): vil.append([q['nom'],int(i.sum()),[int(np.flatnonzero(i)[0]),int(np.flatnonzero(i)[-1])],round(float(g('dB',L)[i].min()))])
hors=g('dR',L);rou=su((hors<7)&~tu);rou=[(a,b) for a,b in rou if b-a>30]
r=dict(batiments=bat,gros=gros,petits=dict(pet),petits_detail=det,arbres=dict(arb),autre=autre,ancienne_voie_quittee=su(loin),villes=vil,routes_longees=rou)
json.dump(r,open('liste.json','w'),ensure_ascii=False)
print('batiments',bat);print('gros',gros);print('petits',sum(pet.values()),pet.most_common(12));print('arbres',sum(arb.values()),dict(arb));print(autre);print('vieille voie quittee',r['ancienne_voie_quittee']);print('villes',vil);print('routes longees',rou)
