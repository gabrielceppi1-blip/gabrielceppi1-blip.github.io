"""teintes.py <json> [ecrit] : how far the colour of each level is from the near one; with « ecrit », neuf/teintes_niveaux.js."""
import json,sys,numpy as np
R=json.load(open(sys.argv[1]));lum=lambda c:c[0]*.2126+c[1]*.7152+c[2]*.0722
def srgb(x):x=np.clip(np.asarray(x,float),0,None);x=x/(1+x);return 255*np.where(x<=.0031308,12.92*x,1.055*x**(1/2.4)-.055)
NAN=[];T={};E={'moyen':[],'far':[],'loin':[]};M={};err=[r[0] for r in R if r[0].startswith('ERR')];AP={'moyen':[],'far':[],'loin':[]}
for n,out in R:
    for l,tot,P in out:
        nan=[p for p in P if any(x is None for x in p[2:])];NAN.extend((n,l,p[0]) for p in nan);P=[p for p in P if p not in nan];tot=[sum(p[2+i] for p in P) for i in range(7)]
        N=tot[6]
        if N<60:continue
        a=np.array(tot[:3])/N;b=np.array(tot[3:6])/N;d=np.abs(srgb(a)-srgb(b)).max();E[l].append((d,n));cor=np.zeros(3);L=[]
        for m,j,*s in P:
            k=s[6];
            if k<25:cor+=np.array(s[3:6]);continue
            g=np.clip(np.array(s[:3])/np.maximum(np.array(s[3:6]),1e-6),.6,1.6);cor+=np.array(s[3:6])*g;M.setdefault((l,m),[]).append((k,*g))
            if k/N>.004 and np.abs(g-1).max()>.04:L.append([j,*(round(100*x) for x in g)])
        AP[l].append((np.abs(srgb(a)-srgb(cor/N)).max(),n))
        if L:T.setdefault(n,{})[l[0]]=L
for l in E:
    if E[l]:
        v=[x[0] for x in E[l]];w=[x[0] for x in AP[l]];print(f"{l}: {len(v)} modèles, écart moyen {np.mean(v):.1f}, plus grand {max(v):.1f} ; une fois corrigé {np.mean(w):.1f}, {max(w):.1f} | pires :",', '.join(f'{n} {d:.0f}' for d,n in sorted(E[l],reverse=True)[:14]))
print('sans nombre',len(NAN),sorted(set(NAN))[:8]);print('erreurs',len(err),err[:2])
if len(sys.argv)<3 or sys.argv[2]!='ecrit':
    for k,v in sorted(M.items(),key=lambda q:-sum(x[0] for x in q[1]))[:34]:
        a=np.array(v);w=a[:,0];print(k,len(v),'poids',int(w.sum()),'gain',[round(float((a[:,i]*w).sum()/w.sum()),2) for i in(1,2,3)],'écart',round(float(np.sqrt(((a[:,2]-(a[:,2]*w).sum()/w.sum())**2*w).sum()/w.sum())),2))
else:
    p='/tmp/claude-0/s/676820219990/scratchpad/v26/fondu/neuf/teintes_niveaux.js';h=open(p).read().split('\n')[0];s=json.dumps(T,separators=(',',':'));open(p,'w').write(h+'\nexport const TEINTES='+s+';\n');print('écrit',len(s)//1024,'Ko',len(T),'modèles')
