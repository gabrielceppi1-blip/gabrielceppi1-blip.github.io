"""controle.py : nos objets seuls (absents de connus.json) : flottants releves par flotte.py, liens de bots, coffres"""
import json,glob,math,collections,numpy as np
from scipy.spatial import cKDTree
con={(n,*p) for n,l in json.load(open('connus.json')).items() for p in l};C=json.load(open('essai/essai2/pret/m2_carte.json'));D=json.load(open('essai/essai2/data/m2_placements.json'))
nous=lambda n,q:(n,round(q[0],1),round(q[1],1)) not in con
O=[(n,q) for n,l in C['inst'].items() for q in l if q[2]>-100 and nous(n,q)];vu=set();G=collections.defaultdict(collections.Counter)
for f in glob.glob('essai/essai2/flotte_*.json'):
    for o in json.load(open(f)):
        k=(o[0],o[1],*o[2][:3])
        if nous(o[1],o[2]) and k not in vu and not o[1].startswith(('nu_cadre_','nu_horloge')):
            vu.add(k);G[o[0]][o[1]]+=1
            if sum(G[o[0]].values())<=6: print('  ',o[0],o[1],o[2][:4],[round(x,2) for x in o[3:5]])
f='a_sauter.json';A={tuple(a) for a in json.load(open(f))} if __import__('os').path.exists(f) else set();A|={(k[1],round(k[2],1),round(k[3],1)) for k in vu if k[0]!='ENFONCE' and k[4]>-100};json.dump(sorted(A),open(f,'w'));print('a sauter',len(A))
print(len(O),'objets a nous ;',{g:(sum(c.values()),dict(c.most_common(8))) for g,c in G.items()})
P=np.array([p[:3] for p in D['bots']['points']]);L=np.array(D['bots']['liens'],int)[:,:2];a,b=P[L[:,0]],P[L[:,1]];T=cKDTree(((a+b)/2)[:,:2]);R=np.hypot(*(a-b)[:,:2].T).max()/2;sur=collections.Counter()
for n,q in O:
    if n=='dt_tapis_b': continue
    k=T.query_ball_point(q[:2],R+.5)
    if not k: continue
    d=b[k]-a[k];t=np.clip(((np.array(q[:2])-a[k][:,:2])*d[:,:2]).sum(1)/np.maximum((d[:,:2]**2).sum(1),1e-9),0,1);c=a[k]+d*t[:,None]
    if ((np.hypot(c[:,0]-q[0],c[:,1]-q[1])<.4)&(np.abs(c[:,2]-q[2])<1.)).any(): sur[n]+=1
F_=[c[:3] for c in C['coffres']]+[c[:3] for c in D['coffres_fixes']]+[c[:3] for b_ in D['butin_m'].values() for c in b_['coffres']];TF=cKDTree(np.array(F_));print('sur un lien de bot',sum(sur.values()),dict(sur),'; a moins de 90 cm d un coffre',sum(TF.query(q[:3])[0]<.9 for n,q in O))
