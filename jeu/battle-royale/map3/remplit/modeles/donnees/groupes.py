"""groupes.py cle… : morceaux d'un paquet regroupes par iles vues du dessus (au sol) : boite, triangles, noms, matieres"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles/donnees');from liste_rp import noeuds,R;import numpy as np,os
L='/tmp/claude-0/s/676820219990/scratchpad/equipes/libres/sk/'
for k in sys.argv[1:]:
    k,_,c=k.partition(':');c=float(c or .02)
    try: g,O=noeuds(k,R if os.path.exists(R+k) else L)
    except Exception as e: print('##',k,'RATE',str(e)[:80]);continue
    B=[(o,o['A'][...,:3].reshape(-1,3).min(0),o['A'][...,:3].reshape(-1,3).max(0)) for o in O if len(o['A'])];A=np.min([b[1] for b in B],0);Z=np.max([b[2] for b in B],0);e=c*max(Z-A);G=[]
    for o,a,b in B:
        t=[q for q in G if (a[:2]-e<=q[1][:2]).all() and (b[:2]+e>=q[0][:2]).all()]
        n=[a.copy(),b.copy(),[o]]
        for q in t: n[0]=np.minimum(n[0],q[0]);n[1]=np.maximum(n[1],q[1]);n[2]+=q[2];G=[z for z in G if z is not q]
        G.append(n)
    print('##',k,'taille',(Z-A).round(2).tolist(),len(O),'pieces',sum(len(o['A']) for o in O),'tri',len(G),'groupes; mats',[m.get('name','')[:14] for m in g['materials']][:10])
    if len(G)>1:
        for a,b,q in sorted(G,key=lambda q:-sum(len(o['A']) for o in q[2]))[:16]: print('  ',a.round(2).tolist(),b.round(2).tolist(),sum(len(o['A']) for o in q),sorted({o['nom'][:16] for o in q})[:3],sorted({o['mat'][:12] for o in q})[:3])
