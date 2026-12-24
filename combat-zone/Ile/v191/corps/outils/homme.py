"""The man of the menus, all his triangles: python homme.py soldat|soldat2|raid. Same rest pose and same bones as the bodies of the menus before him. Writes f/heros_<n>.json, f/perso_heros_<n>.bin and sortie/homme_<n>.npz (for match4.py)."""
import sys,os,json; O='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/'; sys.path.insert(0,O+'outils')
import numpy as np
from parts import *
_s=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/f/heros_soldat.json')); NB_=_s['os']; PB=_s['par']; H0=np.array(_s['tete']); I={n:i for i,n in enumerate(NB_)}
CACHE={'soldat':(), 'soldat2':(), 'raid':('jumelles',)}  # what one does not see
NU={'raid'}  # his face is bare (tete.py)
HAUT={'soldat':98,'soldat2':98}  # the goggles turned up on the helmet, in degrees
NEXT={'Hips':'Spine','Spine':'Spine1','Spine1':'Spine2','Spine2':'Neck','Neck':'Head'}
for s in('Left','Right'):
    NEXT.update({s+'Shoulder':s+'Arm',s+'Arm':s+'ForeArm',s+'ForeArm':s+'Hand',s+'Hand':s+'HandMiddle1',s+'UpLeg':s+'Leg',s+'Leg':s+'Foot',s+'Foot':s+'ToeBase'})
    for f in('Thumb','Index','Middle','Ring','Pinky'): NEXT.update({f'{s}Hand{f}1':f'{s}Hand{f}2',f'{s}Hand{f}2':f'{s}Hand{f}3'})
unit=lambda v:v/np.maximum(1e-12,np.linalg.norm(v,axis=-1,keepdims=True))
def rot(a,b):
    a,b=unit(np.asarray(a,float)),unit(np.asarray(b,float)); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def fait(nom,cache=None,haut=None,sorti=None):
    V,F0,F1,nm,PAR,Hd,part,_=lit(); V=V.copy(); nu=nom in NU; part=np.where((part==8)&nu,10,part)
    if nu: from tete import ajoute; V,F1,part=ajoute(V,F1,part)
    m={x:i for i,x in enumerate(nm)}; hd=np.zeros((len(NB_),3)); mp=np.zeros(len(nm),int); cache=CACHE[nom] if cache is None else cache
    for i,x in enumerate(NB_):
        if x in m: hd[i]=Hd[m[x]]; mp[m[x]]=i
    W=np.zeros((len(V),len(NB_)))
    for k in range(4): np.add.at(W,(np.arange(len(V)),mp[V[:,8+k].astype(int)]),V[:,12+k])
    W/=np.maximum(1e-9,W.sum(1,keepdims=True)); hd[I['Spine2']]=hd[I['Spine1']]*.45+hd[I['Neck']]*.55
    # The trunk bends as one piece: cloth, plate carrier and pouches take the same share of each vertebra at the same height, so that nothing comes through.
    T=[I[x] for x in('Hips','Spine','Spine1','Spine2')]; tr=W[:,T].sum(1); y=V[:,1]; C=np.array([hd[I['Hips']][1]-.03,hd[I['Spine']][1]+.045,hd[I['Spine1']][1]+.055,hd[I['Spine2']][1]+.02]); S=np.zeros((len(V),4)); j=np.clip(np.searchsorted(C,y)-1,0,2); u=np.clip((y-C[j])/(C[j+1]-C[j]),0,1); u=u*u*(3-2*u); S[np.arange(len(V)),j]=1-u; S[np.arange(len(V)),j+1]+=u; W[:,T]=S*tr[:,None]
    # The edges of the armholes give way a little when the arm goes forward.
    g1=np.where(part==1)[0]
    for s in('Left','Right'): dd=np.linalg.norm(V[g1,:3]-hd[I[s+'Arm']],axis=1); f=np.clip((.185-dd)/.105,0,1); f=f*f*(3-2*f)*.42; W[g1]*=(1-f)[:,None]; W[g1,I[s+'Shoulder']]+=f*.45; W[g1,I[s+'Arm']]+=f*.55
    # The cuffs stay with the forearm, the glove goes in.
    cu=np.where(part==0)[0]
    for s in('Left','Right'):
        h=[i for i,x in enumerate(NB_) if x.startswith(s+'Hand')]; w=W[np.ix_(cu,h)].sum(1); W[np.ix_(cu,h)]=0; W[cu,I[s+'ForeArm']]+=w
    # A helmet and what is on it are one block.
    k=np.isin(part,[4,5,7,9])|((part==8)&((V[:,1]>1.615) if nu else True)); W[k]=0; W[k,I['Head']]=1
    # Goggles up: around the hinge of the mount.
    g=HAUT.get(nom) if haut is None else haut
    if g and 'jumelles' not in cache:
        q=np.where(part==5)[0]; L=iles(V,F1); arm=[i for i in np.unique(L[q]) if V[L==i,1].min()>1.735]; fixe=np.isin(L[q],arm); Z=V[q,:3]; py,pz=1.757,-.158; a=np.radians(g); r=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]); t=q[~fixe]; print('  charnière',V[q[fixe],:3].min(0).round(3) if fixe.any() else None,V[q[fixe],:3].max(0).round(3) if fixe.any() else None)
        V[t,:3]=(V[t,:3]-[0,py,pz])@r.T+[0,py+.012,pz-.004]; V[t,3:6]=V[t,3:6]@r.T; print('  jumelles',V[t,:3].min(0).round(3),V[t,:3].max(0).round(3))
    # The rest pose of all the bodies of the menus; arms of a real man, these ones were short.
    n_=len(NB_); R=np.tile(np.eye(3),(n_,1,1)); X=hd.copy(); ST=np.tile(np.eye(3),(n_,1,1))
    for x,l in(('Arm',.272),('ForeArm',.238)):
        for s in('Left','Right'): i=I[s+x]; e=hd[I[NEXT[s+x]]]-hd[i]; q=np.linalg.norm(e); e/=q; ST[i]=np.eye(3)+(l/q-1)*np.outer(e,e)
    for i,x in enumerate(NB_):
        p=PB[i]
        if p>=0: X[i]=X[p]+R[p]@ST[p]@(hd[i]-hd[p])
        if x in NEXT and x not in('Hips','Spine','Spine1','Spine2','Neck'):
            j=I[NEXT[x]]; a=hd[j]-hd[i]; b=H0[j]-H0[i]
            if x.endswith('Hand'):
                def fr(h): f=unit(h[j]-h[i]); t=h[I[x+'Index1']]-h[I[x+'Pinky1']]; t=unit(t-f*(t@f)); return np.stack([f,t,np.cross(f,t)],1)
                R[i]=fr(H0)@fr(hd).T
            elif x.endswith('Foot'): R[i]=rot(a*[1,0,1],b*[1,0,1])
            else: R[i]=rot(R[p]@a,b)@R[p]
        elif p>=0: R[i]=R[p]
    A=R@ST; Q=np.einsum('nb,bij,nj->ni',W,A,V[:,:3])+W@(X-np.einsum('bij,bj->bi',A,hd)); M=unit(np.einsum('nb,bij,nj->ni',W,np.linalg.inv(A).transpose(0,2,1),V[:,3:6])); low=Q[:,1].min(); Q[:,1]-=low; X[:,1]-=low; mid=X[0,[0,2]].copy(); Q[:,[0,2]]-=mid; X[:,[0,2]]-=mid
    voir=~np.isin(part,[NOMS.index(c) for c in cache]+([6,10] if nu else [])); FF=[f[voir[f[:,0]]] for f in(F0,F1)]
    # How much each point takes of the shade of the outfit: 1 its cloth (the drawings too), a little less for the rest (the shade only), nothing for the skin and the eyes.
    ton=np.array([1,.86,.55,.45,.62,.30,.55,.45,0,0,0])[part]; ao=V[:,17].copy(); ao[part==6]=np.maximum(ao[part==6],.72)
    o=np.argsort(-W,axis=1,kind='stable')[:,:4]; w=np.take_along_axis(W,o,1); w/=w.sum(1,keepdims=True); G=[]; blob=bytearray()
    for f in FF:
        u,inv=np.unique(f,return_inverse=True); a=np.zeros(len(u),dtype=[('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('q','u1')]); a['p']=np.round(Q[u]/2.5*32767); a['n']=np.round(M[u]*127); a['t']=np.round(np.clip(V[u,6:8],0,1)*65535); a['o']=np.round(ao[u]*255); a['b']=o[u]; z=np.floor(w[u]*255).astype(int); z[:,0]+=255-z.sum(1); a['w']=z; a['c']=np.round(ton[u]*255); a['q']=part[u]
        while len(blob)%4: blob+=b'\0'
        g_={'v':len(blob),'nv':len(u)}; blob+=a.tobytes()
        while len(blob)%4: blob+=b'\0'
        big=len(u)>65535; g_.update(i=len(blob),ni=int(f.size),big=int(big)); blob+=np.asarray(inv).reshape(-1).astype('<u4' if big else '<u2').tobytes(); G.append(g_)
    sorti=sorti or nom; d={'pas':24,'g':G,'os':NB_,'par':PB,'tete':[[round(float(c),5) for c in p] for p in X],'relief':{'a':'homme','b':nom if nu else 'homme'}}
    for n,b in((f'perso_heros_{sorti}.bin',bytes(blob)),(f'heros_{sorti}.json',json.dumps(d).encode())): open(O+'f/'+n+'.x','wb').write(b); os.replace(O+'f/'+n+'.x',O+'f/'+n)
    np.savez(O+f'sortie/homme_{sorti}.npz',P=Q,N=M,T=V[:,6:8]*[.5,1]+np.stack([V[:,16]*.5,0*V[:,16]],1),W=W,part=part,F=np.vstack(FF),tete=X); print(sorti,'triangles',[len(f) for f in FF],'haut %.3f'%Q[:,1].max(),'%.1f Mo'%(len(blob)/1e6),{NB_[i]:X[i].round(3).tolist() for i in(0,1,2,3,4,5,8,9)})
if __name__=='__main__':
    for a in sys.argv[1:]: fait(a)
