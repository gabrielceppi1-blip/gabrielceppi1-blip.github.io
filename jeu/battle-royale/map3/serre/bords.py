"""bords.py : le vrai bord de chaque lieu : dalles, trottoirs, rues du lieu, quais, et l'emprise de ses batiments. Agrandit les points de blocs.json"""
import json,gzip,math,numpy as np
from scipy.spatial import cKDTree
P='etat_31/pret/';Q=json.load(open('blocs_v32.json'));J=json.load(open(P+'m2_voies.json'));B=gzip.open(P+'m2_voies.bin.gz').read();C=json.load(open(P+'m2_carte.json'));LO=json.load(open(P+'m2_loin.json'))
L={b['nom']:b for b in Q['lieux']};plus={n:[] for n in L}
def vx(f): return (np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']))[:,[0,2]]*[1,-1]
ot={};EX={}
for f in J:
    n=f.get('lieu')
    if n=='ROUTES' or f['n'] in('marquage',): continue
    if n is None:
        if f['n']!='socle': continue
        p=vx(f);d=cKDTree(np.array(L['PORT-ROUILLE']['contour'])).query(p)[0]
        if d.min()>30: continue
        n='PORT-ROUILLE';a_,b_=np.array([-385.8,-378.]),np.array([-622.3,-490.8]);s_=np.clip(((p-a_)@(b_-a_))/((b_-a_)@(b_-a_)),0,1);p=p[np.hypot(*(p-a_-s_[:,None]*(b_-a_)).T)<18]
        if not len(p): continue
    elif n not in L: ot[n]=ot.get(n,0)+1;continue
    else: p=vx(f)
    plus[n].append(np.unique(np.round(p/3)*3,axis=0))
print('formes sans bloc',ot)
for b in C['bat']:
    n=b.get('lieu');f=LO.get(b['n'])
    if n not in L or not f: continue
    a=math.radians(b['tour']);mn,sz=f['mn'],f['sz'];u=np.linspace(mn[0],mn[0]+sz[0],8);v=np.linspace(mn[1],mn[1]+sz[1],8);U,V=np.meshgrid(u,v);plus[n].append(np.stack([b['x']+U.ravel()*math.cos(a)-V.ravel()*math.sin(a),b['y']+U.ravel()*math.sin(a)+V.ravel()*math.cos(a)],1))
for n,b in L.items():
    if not plus[n]: continue
    p=np.concatenate(plus[n]);c=np.array(b['pts']+b['contour']);d=cKDTree(c).query(p)[0]
    # dedans du contour ne compte pas
    from numpy import roll
    def dans(c,p):
        x,y=p.T;o=np.zeros(len(p),bool)
        for a_,b_ in zip(c,roll(c,-1,0)): k=(a_[1]>y)!=(b_[1]>y);o^=k&(x<(b_[0]-a_[0])*(y-a_[1])/np.where(b_[1]==a_[1],1e-9,b_[1]-a_[1])+a_[0])
        return o
    h=~dans(np.array(b['contour']),p)&(d>5);k=h&(d<70)
    if h.any(): print('%-16s deborde de %3.0f m, %d points ; ignores %d'%(n,d[h].max(),k.sum(),(h&~k).sum()))
    EX[n]=np.unique(np.round(p[k]/4)*4,axis=0).tolist();b['pts']=b['pts']+np.unique(np.round(p[k]/4)*4,axis=0).tolist()
json.dump(EX,open('bords.json','w'))
