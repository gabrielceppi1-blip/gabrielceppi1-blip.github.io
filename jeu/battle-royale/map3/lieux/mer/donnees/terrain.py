import sys,json,math,numpy as np,gzip
SC='/tmp/claude-0/s/676820219990/scratchpad/';D=SC+'equipes/mer/'
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read()
exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0])
N,R_=2561,1280
def charge(pret=SC+'equipes/final/pret3/'):
    C=json.load(open(pret+'m2_carte.json'));return lis_sol(pret+'m2_sol.bin.gz',C),C
if __name__=='__main__':
    (H,S),C=charge();h=lambda x,y:H[np.clip(np.round(R_-np.asarray(y)).astype(int),0,N-1),np.clip(np.round(R_+np.asarray(x)).astype(int),0,N-1)]
    print('carte',{k:(v if not isinstance(v,(list,dict)) else type(v).__name__) for k,v in C.items()})
    xs=list(range(-60,300,20));print('y\\x ',*['%5d'%x for x in xs])
    for y in range(-690,-1010,-10): print(y,*['%5.1f'%h(x,y) for x in xs])
    P=json.load(open(SC+'equipes/terrain3/donnees/plan3.json'))
    for r in P['routes']:
        q=[p for p in r['pts'] if -80<p[0]<320 and -930<p[1]<-680]
        if q: print('route',r['nom'],r['largeur'],[[round(v) for v in p] for p in q[::max(1,len(q)//7)]])
    q=[p for r in [P['rail']] for p in (r if isinstance(r[0],list) else []) if -80<p[0]<320 and -930<p[1]<-680];print('rail',len(q))
    print('autres',[(l['nom'],l['x'],l['y'],l['a'],l['b']) for l in P['lieux'] if math.hypot(l['x']-117,l['y']+803)<330])
    b=[(k['n'],round(k['x']),round(k['y']),k['z'],k['tour']) for k in C['bat'] if -60<k['x']<300 and -930<k['y']<-690];print('bat',b[:12])
    for k in range(12): print('S',k,[int(S[k][R_+int(-y),R_+x]) for x,y in((117,-780),(117,-830),(117,-860),(117,-880),(40,-860),(200,-870))],end=' ')
