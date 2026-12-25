"""loin.py <skin> : brings the two far levels to 2500 and 700 triangles when match4 could not (closed shapes with many small parts)"""
import sys,os,json; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
os.environ.setdefault('CORPS_OU','/tmp/claude-0/s/676820219990/scratchpad/v25/corps/jeu/')
from corps4 import *
import fast_simplification as fs
import corps4;corps4.NO=69;NO=69
from scipy.spatial import cKDTree
n=sys.argv[1];d,R=lit(n);PK=Paquet4();b=open(CO+f'sortie/corps_{n}.bin','rb').read();L=[];ch=0
class Brut(Paquet4): pass
for k,(a,f,r) in enumerate(R):
    but={2:2500,3:700}.get(k)
    if but and len(f)>but*1.12:
        P=a['p']/32767*2.5;q,e=fs.simplify(P.astype('f4'),f.astype('i4'),target_count=but,agg=9);i=cKDTree(P).query(q)[1];g=a[i].copy();g['p']=np.round(q/2.5*32767)
        x=np.cross(q[e[:,1]]-q[e[:,0]],q[e[:,2]]-q[e[:,0]]);N=np.zeros_like(q);[np.add.at(N,e[:,c],x) for c in range(3)];N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12);g['n'][:,:3]=np.round(N*127);a,f=g,e;ch=1
    if k<2:  # no triangle goes from one leg to the other (the thinning may weld two loose legs that touch)
        P=a['p']/32767*2.5;W=np.zeros((len(a),NO));[np.add.at(W,(np.arange(len(a)),a['b'][:,c]),a['w'][:,c]/255.) for c in range(4)];g=W[:,[J4[x] for x in('L Thigh','L Calf','L Foot','L Toe0','L Genou')]+[65,67]].sum(1)-W[:,[J4[x] for x in('R Thigh','R Calf','R Foot','R Toe0','R Genou')]+[66,68]].sum(1);s=g[f];pont=((np.abs(s).min(1)<.80)&(P[f][:,:,1].max(1)<.68))|((s.max(1)>.3)&(s.min(1)<-.3)&(P[f][:,:,1].max(1)<.80))
        pont&=(a['n'][f[:,0],3]==0)  # cloth only: boots, straps and pads are never cut
        if pont.any(): f=f[~pont];ch=1;print('ponts otes',k,int(pont.sum()))
    while len(PK.b)%4: PK.b+=b'\0'
    z={**{c:v for c,v in r.items() if c not in('v','nv','i','ni','big')},'v':len(PK.b),'nv':len(a),'i':0,'ni':int(f.size)};PK.b+=a.tobytes();z['i']=len(PK.b);big=len(a)>65535
    if big: z['big']=1
    PK.b+=np.asarray(f).astype('<u4' if big else '<u2').tobytes();L.append(z)
if ch: j=dict(d);j['lod']=L;open(CO+f'sortie/corps_{n}.bin','wb').write(bytes(PK.b));json.dump(j,open(CO+f'sortie/corps_{n}.json','w'),separators=(',',':'))
print('LOIN',n,[z['ni']//3 for z in L])
