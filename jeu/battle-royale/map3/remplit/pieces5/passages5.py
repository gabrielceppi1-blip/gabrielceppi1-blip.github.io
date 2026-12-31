"""passages5.py : inondation a pied (butin3, comme vie4/sols.py) des batiments ou l'on a pose du neuf, sur essai5/, contre vie4/sols (avant meubles) : du sol perdu loin de nos meubles = passage bouche. -> passages.json"""
import fcntl,json,sys,os,re,time;VR=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/calcul.lock','a');fcntl.flock(VR,fcntl.LOCK_EX)
I='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/pieces5/';NE=json.load(open(I+'c.json'))['neufs'];BN={(b[0],round(b[1],1),round(b[2],1)) for b,_,_ in NE};OB=[a for _,_,o in NE for a in o];OT=[a for _,l in json.load(open(I+'../vie4/poses.json')) for _,o in l for a in o]
s=open(I+'../vie4/sols.py').read();os.environ.update(VPR=I+'essai5/pret',VDA=I+'essai5/data');sys.argv=['x','0','1'];s=s[:s.index("S_='/tmp")];exec(s)
import glob,numpy as np;from scipy.spatial import cKDTree
A={}
for f in glob.glob(I+'../vie4/sols/*.npz'): z=np.load(f);A.update({k:z[k] for k in z.files})
T=cKDTree(np.array([a[1:3] for a in OT]));X=[];t=time.time();nb=0
for m,q,_ in json.load(open(I+'../vie4/liste.json')):
    if (m,round(q[0],1),round(q[1],1)) not in BN: continue
    if time.time()-t>45: print(nb,len(X),flush=True);fcntl.flock(VR,fcntl.LOCK_UN);time.sleep(1);fcntl.flock(VR,fcntl.LOCK_EX);t=time.time()
    nb+=1
    try: b=np.asarray(batiment(m,q),'f4').reshape(-1,3)
    except Exception as e: print('RATE',m,repr(e)[:90]);continue
    a=A.get('%s|%.2f|%.2f'%(m,q[0],q[1]))
    if a is None or not len(a): continue
    r=a if not len(b) else a[cKDTree(b).query(a,distance_upper_bound=.15)[0]>.15]
    if len(r): r=r[T.query(r[:,:2])[0]>1.1]
    if len(r)*.04>1.5: v=np.median(r,0);X.append([m,round(len(r)*.04,1),[round(float(x),1) for x in v],[[o[0],*[round(x,1) for x in o[1:4]]] for o in OB if np.hypot(o[1]-v[0],o[2]-v[1])<4 and abs(o[3]-v[2])<1.5]])
json.dump(X,open(I+'passages.json','w'));print('FINI',nb,'batiments',len(X),'passages');[print(*x) for x in X]
