import sys,os,json,math,glob
S='../chasse4/tmp_v37b';W=os.getcwd()+'/';sys.path[:0]=[W+'../chasse3'];os.environ.update(SORT=S,PRET=W+'../../final/etat/pret',CARTE=W+'../../final/etat/pret',DATA=W+'../../final/etat/data')
from marche import *
A=charge();tr=A[5].reshape(2561,2561);H=A[4]
Z=[np.load(g) for g in sorted(glob.glob(S_+'tour_*.npz'))];n=0
vi=[]
for z in Z:
    s,a=np.where(z['ch'][:,:,0]>90)
    for i,k in zip(s,a): vi.append((*z['D'][i],*z['ch'][i,k,1:]))
vi=np.array(vi);print(len(vi),'chutes');L=[(q,m) for m,I in INST.items() for q in I]
XY=np.array([q[:2] for q,_ in L]);zz=np.array([q[2] for q,_ in L])
nb,lab=amas(vi[:,4:7],4.)
for c in range(nb):
    p=vi[lab==c];m=p[:,4:7].mean(0);b=int(1280-m[1]),int(m[0]+1280);d=np.hypot(*(XY-m[:2]).T);o=np.argsort(d-np.array([min(rayon(m_) if m_ in KIT else 0,20) for _,m_ in L]))[:7]
    print(len(p),'chute',m.round(1),'departs',np.unique(p[:,3]),p[0,:3].round(1),'sol',round(float(H[b]),1),'trous 5x5',int(tr[b[0]-2:b[0]+3,b[1]-2:b[1]+3].sum()),[(L[i][1],round(float(d[i]),1),round(float(zz[i]),1)) for i in o])
