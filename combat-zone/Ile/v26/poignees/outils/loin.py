"""The weapons as seen in the hands of the others: new light shapes, island by island, so that no barrel nor stock is lost on the way. → data/plus_armes_loin26.*"""
import sys,os,json,glob;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/armes/outils')
import armurier as AM;from armurier import *
S='/tmp/claude-0/s/676820219990/scratchpad/';OU=[S+'v26/armes/data',S+'plus26',S+'ile/sortie/web',S+'ile/sortie'];P={}
for d in OU:
    for f in sorted(q for q in glob.glob(d+'/*.json') if __import__('re').match(r'^(armes2?|objets|plus_(armes_\w+|grenade))\.json$',os.path.basename(q)) and 'montures' not in q and 'loin26' not in q):
        n=os.path.basename(f)
        if n in P:continue
        J=json.load(open(f));b=n.replace('json','bin');q=next(o+'/'+b for o in OU if os.path.exists(o+'/'+b));P[n]=(J['assets'],open(q,'rb').read())
VEUT=dict(m4=1500,m4_crosse=420,sa=1500,lance6=3600,m60=3000,ballista=1700,vss=1300,vss_lunette=520,vss_crosse=260,ksr=1300,mg42=1500,pkm=1300,ksr_lunette=700,bl_lunette=700,svd_lunette=700,ballista_lunette=700,vks_lunette=700)
def lit(a):
    for A,B in reversed(list(P.values())):  # the last one read wins, as in the game
        if a in A:
            o=[]
            for p in A[a]['parts']['near']:
                q=np.frombuffer(B,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);n=np.frombuffer(B,np.int8,p['n']*4,p['r']).reshape(-1,4)[:,:3]/127.;u=np.frombuffer(B,np.float32,p['n']*2,p['u']).reshape(-1,2).copy();u[:,1]=1-u[:,1];x=np.frombuffer(B,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).astype(int);o.append((p['m'],q[x].astype(np.float32),n[x].astype(np.float32),u[x]))
            return o
    raise KeyError(a)
def iles(Q):
    k=np.round(Q*20000).astype(np.int64);_,i=np.unique(k,axis=0,return_inverse=True);i=i.reshape(-1,3);par=np.arange(i.max()+1)
    def f(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for a,b,c in i:
        a,b,c=f(a),f(b),f(c);par[b]=a;par[f(c)]=a
    r=np.array([f(t[0]) for t in i]);return [np.where(r==v)[0] for v in np.unique(r)]
for a,want in VEUT.items():
    try:L=lit(a)
    except KeyError:print('absente',a);continue
    I=[]
    for m,Q,N,U_ in L:
        T=Q.reshape(-1,3,3)
        for t in iles(Q):
            q=T[t];ar=float(np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1).sum()/2);d=float(np.ptp(q.reshape(-1,3),axis=0).max());s=np.repeat(t,3)*3+np.tile([0,1,2],len(t));I.append([m,Q[s],N[s],U_[s],ar,d])
    I=[i for i in I if i[5]>.016];tot=sum(i[4]**.75 for i in I);R={}
    for m,Q,N,U_,ar,d in I:
        n=len(Q)//3;w=max(10 if d<.04 else 16 if d<.10 else 44,int(want*ar**.75/tot));p,nn,u=(Q,N,U_) if n<=w else moins([(Q,N,U_,m)],w);R.setdefault(m,[]).append((p,nn,u))
    A=ASSETS['lo_'+a]={'near':[(m,*(np.concatenate([x[k] for x in l]) for k in range(3))) for m,l in R.items()]};print(a,len(I),'îles',sum(len(x[1])//3 for x in A['near']),'triangles')
AM.OUT=S+'v26/poignees/data';ecrit('plus_armes_loin26')
