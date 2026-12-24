"""vue_piece.py h|f out.png piece… : the pieces on the body, front, side, back (plain colours) — to judge shapes"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,numpy as np,pickle
C=mh.C;s=sys.argv[1];out=sys.argv[2];L=sys.argv[3:];b=np.load(C+f'sortie/base_{s}.npz');V=b['V'][:mh.NB]
ax=lambda P:np.stack([P[:,0],-P[:,2],P[:,1]],1).astype('f4')
COL={0:(.20,.24,.15),1:(.30,.24,.14),2:(.16,.18,.13),3:(.035,.035,.035),4:(.10,.10,.10),5:(.25,.20,.12),6:(.12,.10,.08),7:(.4,.4,.35)}
R=[dict(nom='corps',P=ax(V),F=[mh.BF[i] for i in mh.BODY],UV=np.zeros((4*len(mh.BODY),2)),mat=dict(genre='uni',col=(.42,.28,.20)))]
for n in L:
    d=np.load(C+f'garde/{n}_{s}.npz');F=d['F'];P=ax(d['P']);z=d['zone'] if 'zone' in d else np.zeros(len(P),int)+(1 if n=='pantalon' else 0);zf=z[F[:,0]]
    for q in np.unique(zf): f=F[zf==q];R.append(dict(nom=n,P=P,F=[list(x) for x in f],UV=np.zeros((f.size,2)),mat=dict(genre='uni',col=COL[int(q)]),lisse=False))
J=[dict(out=out,w=1500,h=760,sujets=[(R,-1.0,0,0),(R,0,0,-1.15),(R,1.0,0,2.6)],de=(0,-12,1.3),vise=(0,0,.94),champ=9.2,samples=10)]
if '+' in out: J.append(dict(out=out.replace('+','z'),w=900,h=760,sujets=[(R,0,0,-.45)],de=(0,-2.6,1.62),vise=(0,0,1.42),champ=20,samples=10))
pickle.dump(J,open(C+'sortie/vp.pkl','wb'))
