# modeles.py: opens the models of the island: use {model: [[x,y,z,turn,size]…]}, morceaux(name) -> [(material, points, uv, triangles)]
import json,re,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';C=S+'v27/carte/';PR=C+os.environ.get('PRET','pret')+'/'
J=json.load(open(PR+'m2_carte.json'));PQ=json.load(open(PR+'m2_paquets.json'))
DIRS=[PR,S+'v27/lieux/modeles/',S+'v27/lieux2/modeles/',S+'v26/maisons/pret/',S+'v26/lieux/modeles/',S+'v26/saut/data/',S+'plus26/',S+'plus25/',S+'v15/donnees/beau/']
P={}
def pk(k):
    if k in P: return P[k]
    P[k]=None
    for d in DIRS:
        for f in (k,'plus_'+k,k.replace('plus_','')):
            if P[k] is None and os.path.exists(d+f+'.json') and os.path.exists(d+f+'.bin'): P[k]=(json.load(open(d+f+'.json')),open(d+f+'.bin','rb').read())
    return P[k]
use={n:list(L) for n,L in J['inst'].items()}
for e in J['etages']: use.setdefault(e['n'],[]).append([e['x'],e['y'],e['z'],e['tour'],1])
def fiche(n):
    p=pk(PQ[n][0]) if n in PQ else None
    return (p[0]['assets'][n],p[1]) if p and n in p[0]['assets'] else (None,None)
def morceaux(n,c='near'):
    a,b=fiche(n);o=[]
    if not a: return o
    for l in a['parts'].get(c,[]):
        q=np.frombuffer(b,dtype='<u2',count=l['n']*3,offset=l['p']).reshape(-1,3)/65535*np.array(l['sz'])+np.array(l['mn'])
        uv=np.frombuffer(b,dtype='<f4',count=l['n']*2,offset=l['u']).reshape(-1,2) if l['x']-l['u']>=l['n']*8 else None
        x=np.frombuffer(b,dtype='<u4' if l.get('w') else '<u2',count=l['i'],offset=l['x']).reshape(-1,3)
        o.append((l['m'],q,uv,x))
    return o
