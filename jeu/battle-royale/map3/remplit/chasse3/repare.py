"""repare.py i/n : d'apres les marcheurs (contacts, vu_*, trav_*), corrige le solide de chaque modele : ote ce qui est a plus de 30 cm de tout ce qui se voit pres d'un mur invisible, ajoute les faces debout qu'on traversait. -> tmp/ret_i.json ; repare.py reunit -> col/retailles.json. Se relance apres une nouvelle marche (les passes s'ajoutent)."""
from marche import *
ORIG=E+'final/etat/pret/';LOIN=.30;F_RT=C3+'col/retailles.json'
def base(n):      # le solide avant nos retailles
    f=ORIG+os.path.basename(KIT[n][0]);j=json.load(open(f)) if f not in _J else _J[f];_J[f]=j;c=j['assets'][n].get('col') or {'n':0,'p':0};return np.frombuffer(np.memmap(f[:-5]+'.bin',np.uint8,'r')[c['p']:c['p']+c['n']*36].tobytes(),'<f4').reshape(-1,3,3).astype(float) if c['n'] else np.zeros((0,3,3))
_J={}
def coupe2(t,TR,pr,o):
    """garde les morceaux de t proches du visible ; coupe le plus long cote en deux tant que c'est mele"""
    p=seme(t[None],.1)[0];p=np.concatenate([p,t,t.mean(0)[None]]);d=TR.query(p,distance_upper_bound=LOIN)[0]>=LOIN
    if pr is not None: d&=pr.query(p,distance_upper_bound=1.2)[0]<1.2
    if not d.any(): o.append(t);return
    if d.all(): return
    l=[np.linalg.norm(t[(k+1)%3]-t[k]) for k in range(3)];k=int(np.argmax(l))
    if l[k]<.3: (o.append(t) if d.mean()<.5 else None);return
    a,b,c=t[k],t[(k+1)%3],t[(k+2)%3];m=(a+b)/2;coupe2(np.array([a,m,c]),TR,pr,o);coupe2(np.array([m,b,c]),TR,pr,o)
def fait_(i,n):
    P=contacts();ok=np.any([np.load(g) for g in glob.glob(S_+'vu_*.npy')],0);OB=json.load(open(S_+'OB.json'));inv={};TRV={};RT=json.load(open(F_RT)) if os.path.exists(F_RT) else {};out={};bil=[]
    for c in P[~ok]:
        m,q=OB[int(c[4])]
        if m in KIT and not MURS.get(m) and not KIT[m][1]['assets'][m].get('vie'): inv.setdefault(m,[]).append(np.concatenate([local(np.array([[c[0],c[1],z]]),q)[0] for z in(c[2],(c[2]+c[3])/2,c[3])]))
    for r in sum([json.load(open(g)) for g in sorted(glob.glob(S_+'trav_*.json'))],[]): TRV.setdefault(r[1],[]).append(r)
    for n_ in sorted({*inv,*TRV})[i::n]:
        a=KIT[n_][1]['assets'][n_];v,M=vis(n_);cur=col(n_);b0=base(n_);rt=RT.get(n_) or {'taille':a.get('taille'),'n0':len(b0),'ote':[],'plus':[]};ga=np.setdiff1d(np.arange(len(b0)),rt['ote']);plus=[np.array(t,float).reshape(3,3) for t in rt['plus']]
        if len(ga)+len(plus)!=len(cur) or MURS.get(n_): bil.append((n_,'base differente',len(ga)+len(plus),len(cur)));continue
        ote=[];neuf=[];nplus=[]
        if n_ in inv and len(v):
            sv=[seme(v,.12)[0]];I=INST[n_]
            if len(I)==1:      # objets voisins (meubles poses a part)
                q=I[0];R=rayon(n_)
                for m,L_ in INST.items():
                    if m==n_ or m not in KIT or NATUR.match(m): continue
                    for w in L_:
                        if math.hypot(w[0]-q[0],w[1]-q[1])<R+min(rayon(m),25)*(w[4] if len(w)>4 and w[4] else 1): s=tourne(seme(vis(m)[0],.15)[0][:,None],w)[:,0];s,_=local(s,q);s=s[np.hypot(s[:,0],s[:,1])<R+1];sv.append(s)
            TR=cKDTree(np.concatenate(sv));t_=a.get('taille') or [0]*6;pr=None if max(t_[3]-t_[0],t_[4]-t_[1])<6 else cKDTree(np.concatenate(inv[n_]))
            p,k,_=seme(cur,.12);d=TR.query(p,distance_upper_bound=LOIN)[0]>=LOIN
            if pr is not None: d&=pr.query(p,distance_upper_bound=1.2)[0]<1.2
            for j in np.unique(k[d]):
                o=[];coupe2(cur[j],TR,pr,o)
                if len(o)==1 and o[0] is cur[j]: continue
                ote.append(j);neuf+=o
        for r in TRV.get(n_,[]):      # les vraies faces, dans les deux sens
            q=INST[n_][r[2]];c,s=local(np.array([r[3:6]],float),q);nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);l=np.linalg.norm(nn,axis=1)+1e-12;h=r[6]/2/s+.35;k=(l>.06)&(abs(nn[:,2]/l)<.5)&(np.hypot(*(np.clip(c[0,:2],v[...,:2].min(1),v[...,:2].max(1))-c[0,:2]).T)<h)&(v[...,2].min(1)<c[0,2]+r[7]/2)&(v[...,2].max(1)>c[0,2]-r[7]/2)&~np.array([bool(MOL.search(x)) for x in M]);k=np.where(k)[0]
            if len(k):
                p,g,_=seme(v[k],.15);d=cKDTree(seme(cur,.1)[0]).query(p,distance_upper_bound=.3)[0]>.29 if len(cur) else np.ones(len(p),bool);f=np.bincount(g[d],minlength=len(k))/np.bincount(g,minlength=len(k));nplus+=[tuple(np.round(x,2).ravel()) for x in v[k[f>=.4]]]
        nplus=[np.array(x).reshape(3,3) for x in dict.fromkeys(nplus)];nplus=sorted(nplus,key=lambda t:-np.linalg.norm(np.cross(t[1]-t[0],t[2]-t[0])))[:600]
        if not ote and not nplus: bil.append((n_,'rien a faire'));continue
        o=set(ote);g1=[j for j in range(len(ga)) if j not in o];p1=[plus[j] for j in range(len(plus)) if j+len(ga) not in o]+neuf+nplus+[t[::-1] for t in nplus]
        out[n_]={'taille':a.get('taille'),'n0':len(b0),'ote':sorted(set(range(len(b0)))-{int(ga[j]) for j in g1}),'plus':[np.round(t,3).ravel().tolist() for t in p1]};bil.append((n_,len(cur),'ote',len(ote),'morceaux',len(neuf),'ajoute',len(nplus)))
    json.dump(out,open(S_+f'ret_{i}.json','w'));print(i,len(out),'modeles',[b for b in bil if len(b)<6][:8],sorted((b for b in bil if len(b)>5),key=lambda b:-b[5]-b[7])[:4])
if __name__=='__main__':
    if len(sys.argv)>2: fait_(*map(int,sys.argv[2].split('/')))
    else:
        RT=json.load(open(F_RT)) if os.path.exists(F_RT) else {}
        for f in glob.glob(S_+'ret_*.json'): RT.update(json.load(open(f)));os.remove(f)
        json.dump(RT,open(F_RT,'w'),separators=(',',':'));print('retailles',len(RT),'modeles',round(os.path.getsize(F_RT)/1e6,1),'Mo')
