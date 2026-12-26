import numpy as np,sys,glob,os,importlib.util
T,B=sys.argv[1:3];src=open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'evts.py')).read().split("for f in sorted")[0];exec(src)
VISE={'e352.mp4':[(198,309),(369,470)],'e1244.mp4':[(293,430)],'e609.mp4':[(165,309),(63,83)]}
allv=[];allh=[]
for f in sorted(glob.glob(T+'/f_e*.npy')):
 d=np.load(f);n=os.path.basename(f)[2:-4];t=son(B+'/'+n)*30
 # rafales : premier coup précédé de 0,3 s de silence
 g=[];
 for x in t:
  if g and x-g[-1][-1]<6.5:g[-1].append(x)
  else:g.append([x])
 for r in g:
  if len(r)<3:continue
  i=int(round(r[0]));k=int(round(r[-1]))
  if i<4 or k+16>=len(d):continue
  v=any(a<=i<=b for a,b in VISE.get(n,[]));q=d[i-3:k+16]
  allv.append((n,i,len(r),v,q,r))
def moy(L,c,m):return np.array([np.cumsum(x[4][:,c])[:m]-np.cumsum(x[4][:,c])[2] for x in L if len(x[4])>=m])
for nom,L in(('visée',[x for x in allv if x[3]]),('tout',allv)):
 print('##',nom,len(L),'rafales, balles',sum(x[2] for x in L),'pas médian %.0f ms'%(np.median(np.concatenate([np.diff(x[5]) for x in L]))*33.3))
 for c,s in((0,'dx°'),(1,'dy°'),(3,'roulis°'),(6,'arme dy px/944'),(5,'arme dx')):
  a=moy(L,c,13);print('  %-16s'%s,np.median(a,0),' |abs|',np.median(np.abs(a),0))
 a=np.array([x[4][:13,8] for x in L if len(x[4])>=13]);print('  flamme px   ',np.median(a,0))
 # secousse image à image pendant la rafale contre 0,5 s avant
 s1=[np.abs(np.diff(x[4][3:-15,1])).mean() for x in L if len(x[4])>22];print('  tremblement vertical image à image (°)',np.round(np.median(s1),3) if s1 else '')
 # après le dernier coup
 a=[np.cumsum(x[4][-15:,1]) for x in L];print('  retour après rafale dy°',np.median(a,0));a=[x[4][-15:,8] for x in L];print('  flamme après',np.median(a,0))
# une rafale en visée au complet
for x in [x for x in allv if x[3]][:4]:print(x[0],x[1],'n',x[2],'\n dy',np.cumsum(x[4][:,1])[:44],'\n arme',x[4][:36,6],'\n fl',x[4][:36,8].astype(int),'\n roul',x[4][:36,3])
