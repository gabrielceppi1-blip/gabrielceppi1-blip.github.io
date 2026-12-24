"""The operator m_10 -> the common rest of the game (CORPS.md): bone by bone from its own bind pose; fingers as they hold the rifle in its own pose. Writes src/m10_repos.npz (P,N,U,F,W22, piece of each face)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]; I={n:i for i,n in enumerate(B)}
_d=np.load('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/sortie/bouge.npz'); _n=[str(x) for x in _d['walk_neutral/n']]; RP=np.array([_d['rest/p'][_n.index(b)] for b in B]); FT={s:{k:_d['rest/p'][_n.index(f'{s} Finger{k}')] for k in '0124'} for s in 'LR'}
def rot(a,b):
    a,b=unit(np.asarray(a,float)),unit(np.asarray(b,float)); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def axe(ax,t):
    ax=unit(np.asarray(ax,float)); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def basis(d,w): d=unit(np.asarray(d,float)); z=unit(np.cross(d,w)); return np.stack([d,np.cross(z,d),z],1)
if __name__=='__main__':
    g=G(S+'bases/m_10/scene.gltf'); N=g.j['nodes']; sk=g.j['skins'][0]; J=sk['joints']; IBM=g.acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float); nm=[N[i]['name'].split(':')[-1].rsplit('_',1)[0] if ':' in N[i]['name'] else 'root' for i in J]; K={n:i for i,n in enumerate(nm)}
    T4=np.diag([-1.,1,-1,1]); BG=np.array([T4@np.linalg.inv(m) for m in IBM]); PG=np.array([T4@g.M[i] for i in J])  # bind and pose, axes of the game
    X=BG[:,:3,3]; cx=X[K['Hips']][0]; 
    BG[:,0,3]-=cx; PG[:,0,3]-=0; X=BG[:,:3,3]
    G22={'Pelvis':'Hips','Spine':'Spine','Spine1':'Spine1','Neck':'Neck','Head':'Head'}
    for s,L in(('L','Left'),('R','Right')): G22.update({f'{s} Clavicle':L+'Shoulder',f'{s} UpperArm':L+'Arm',f'{s} Forearm':L+'ForeArm',f'{s} Hand':L+'Hand',f'{s} Thigh':L+'UpLeg',f'{s} Calf':L+'Leg',f'{s} Foot':L+'Foot',f'{s} Toe0':L+'ToeBase'})
    X22=np.array([X[K[G22[b]]] if b in G22 else X[K['Spine1']]*.5+X[K['Neck']]*.5 for b in B])
    for b in B: print('%-11s'%b,X22[I[b]].round(3),RP[I[b]].round(3))
    # where each of the 65 joints goes: M (4x4) acts on the bind pose
    M=np.tile(np.eye(4),(len(J),1,1)); CH={'Hips':'Spine','Spine':'Spine1','Spine1':'Neck','Neck':'Head'}
    def mat(R,x,y,Z=np.eye(3)): m=np.eye(4); m[:3,:3]=R@Z; m[:3,3]=y-m[:3,:3]@x; return m
    et=lambda d,k:np.eye(3)+(k-1)*np.outer(d,d)
    for b in('Pelvis','Spine','Spine1','Neck','Head'): x=X22[I[b]]; M[K[G22[b]]]=mat(np.eye(3),x,np.array([RP[I[b]][0],RP[I[b]][1],RP[I[b]][2]]))
    M[K['HeadTop_End']]=M[K['Head']]; H={}
    for s,L in(('L','Left'),('R','Right')):
        for a,b in(('Clavicle','UpperArm'),('UpperArm','Forearm'),('Forearm','Hand'),('Thigh','Calf'),('Calf','Foot')):
            i,j=I[f'{s} {a}'],I[f'{s} {b}']; d=X22[j]-X22[i]; e=RP[j]-RP[i]; M[K[G22[f'{s} {a}']]]=mat(rot(d,e),X22[i],RP[i],et(unit(d),np.linalg.norm(e)/np.linalg.norm(d)))
        i=I[f'{s} Foot']; d=(X22[I[f'{s} Toe0']]-X22[i])*[1,0,1]; e=(RP[I[f'{s} Toe0']]-RP[i])*[1,0,1]; M[K[L+'Foot']]=mat(rot(d,e),X22[i],RP[i]); m=M[K[L+'Foot']].copy(); M[K[L+'ToeBase']]=m; M[K[L+'Toe_End']]=m
        # the hand follows the forearm first (no turn), the turn is shared along the forearm afterwards
        h=K[L+'Hand']; R=M[K[L+'ForeArm']][:3,:3]; u,_,v=np.linalg.svd(R); R=u@v; M[h]=mat(R,X[h],RP[I[f'{s} Hand']])
        for n in nm:
            if n.startswith(L+'Hand') and n!=L+'Hand': k=K[n]; M[k]=M[h]@BG[h]@np.linalg.inv(PG[h])@PG[k]@np.linalg.inv(BG[k])
        fi=X[K[L+'HandMiddle1']]-X[h]; w=X[K[L+'HandIndex1']]-X[K[L+'HandPinky1']]; Rm=basis(FT[s]['2']-RP[I[f'{s} Hand']],FT[s]['1']-FT[s]['4'])@basis(fi,w).T; H[s]=Rm@R.T; a=math.degrees(math.acos((np.trace(H[s])-1)/2)); ax=unit(RP[I[f'{s} Hand']]-RP[I[f'{s} Forearm']]); print(s,'main / avant-bras: %.0f degres'%a,'longueur de la main',np.linalg.norm(fi).round(3),np.linalg.norm(FT[s]['2']-RP[I[f'{s} Hand']]).round(3),'poignet: direction des doigts contre l avant-bras %.0f'%math.degrees(math.acos(np.clip(unit(FT[s]['2']-RP[I[f'{s} Hand']])@ax,-1,1))))
    Ps=[];Ns=[];Us=[];Fs=[];Ws=[];Q=[]; at=0
    for k,p in enumerate([p for p in g.prims() if p['J'] is not None]):
        P=p['P']*TOUR-[cx,0,0]; Nn=p['N']*TOUR; W=p['W']/p['W'].sum(1,keepdims=True); A=np.einsum('nk,nkij->nij',W,M[p['J']]); Pn=np.einsum('nij,nj->ni',A[:,:3,:3],P)+A[:,:3,3]; Nn=unit(np.einsum('nij,nj->ni',np.linalg.inv(A[:,:3,:3]).transpose(0,2,1),Nn))
        w=np.zeros((len(P),22))
        inv={}
        for b,m in G22.items(): inv[K[m]]=I[b]
        for n in nm:
            if 'Hand' in n and K[n] not in inv: inv[K[n]]=I[('L' if n.startswith('Left') else 'R')+' Hand']
            elif 'Toe_End' in n: inv[K[n]]=I[('L' if n.startswith('Left') else 'R')+' Toe0']
        inv[K['HeadTop_End']]=I['Head']; inv[K['root']]=0
        for c in range(4): np.add.at(w,(np.arange(len(P)),np.array([inv[x] for x in p['J'][:,c]])),W[:,c])
        t=np.clip((Pn[:,1]-RP[2,1]-.03)/(RP[3,1]-RP[2,1]),0,1); t=t*t*(3-2*t); q=w[:,I['Spine1']].copy(); w[:,I['Spine1']]=q*(1-t); w[:,I['Spine2']]=q*t
        Ps.append(Pn);Ns.append(Nn);Us.append(p['U']);Fs.append(p['F']+at);Ws.append(w);Q.append(np.full(len(p['F']),k)); at+=len(P)
    P=np.vstack(Ps);N_=np.vstack(Ns);U=np.vstack(Us);F=np.vstack(Fs);W=np.vstack(Ws);Q=np.concatenate(Q)
    # the turn of the hands
    sys.path.insert(0,S+'corps/outils')
    np.savez(S+'femme/src/m10_repos0.npz',P=P,N=N_,U=U,F=F,W=W,Q=Q,HL=H['L'],HR=H['R']); print('ok',P.min(0).round(3),P.max(0).round(3),len(F))
