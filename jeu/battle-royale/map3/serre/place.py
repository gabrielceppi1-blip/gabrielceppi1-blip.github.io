"""place.py : ou va chaque lieu quand on coupe le vide. Un lieu ne se deforme jamais : il glisse d'un bloc. Ecrit blocs.json"""
import json,numpy as np,math,sys
sys.path.insert(0,'../rue29/pylib')
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=S+'final/etat/pret/';N,R_=2561,1280
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));W=json.load(open(P+'m2_reseau.json'))['W']
F=float(sys.argv[1]) if len(sys.argv)>1 else .62
nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere')
ob=np.array([q[:2] for k,L in C['inst'].items() if not k.startswith(nat) for q in L]+[[b['x'],b['y']] for b in C['bat']],float);ba=np.r_[np.zeros(len(ob)-len(C['bat'])),np.ones(len(C['bat']))]
# --- blocs = contours + ce qui les touche (bateaux, jetee...)
def dense(c):
    c=np.array(c,float);o=[]
    for a,b in zip(c,np.roll(c,-1,0)): n=max(1,int(np.hypot(*(b-a))/5));o+= [a+(b-a)*i/n for i in range(n)]
    return np.array(o)
def dedans(c,p):
    c=np.array(c,float);x,y=p[:,0],p[:,1];o=np.zeros(len(p),bool)
    for a,b in zip(c,np.roll(c,-1,0)): k=(a[1]>y)!=(b[1]>y);o^=k&(x<(b[0]-a[0])*(y-a[1])/np.where(b[1]==a[1],1e-9,b[1]-a[1])+a[0])
    return o
B=[];pris=np.zeros(len(ob),bool)
for q in G['quartiers']+G['petits']: 
    k=dedans(q['contour'],ob);B.append(dict(nom=q['nom'],c=dense(q['contour']),k=k));pris|=k
B.append(dict(nom='ÎLOT',c=dense([[-730+78*math.cos(a/12*math.pi),-262+78*math.sin(a/12*math.pi)] for a in range(24)]),k=np.zeros(len(ob),bool)))
for t in range(4):      # ce qui est a moins de 16 m du bloc en fait partie
    for b in B:
        base=np.r_[b['c'],ob[b['k']]] if b['k'].any() else b['c'];d=cKDTree(base).query(ob)[0];k=(d<16)&~pris;b['k']|=k;pris|=k
EX=json.load(open('bords.json'))
for b in B: b['pts']=np.r_[b['c'],ob[b['k']],np.array(EX.get(b['nom'],[]),float).reshape(-1,2)];b['pts']=np.unique(np.round(b['pts']/4)*4,axis=0)
# --- le reste : petits groupes a la campagne
from scipy.sparse.csgraph import connected_components
r=np.flatnonzero(~pris);t=cKDTree(ob[r]);n,l=connected_components(t.sparse_distance_matrix(t,9))
wp=np.concatenate([np.array(w['P'])*[1,-1] for w in W if not w['rail']]);wt=cKDTree(wp);GR=[]
for i in range(n):
    k=r[l==i];p=ob[k];e=np.ptp(p,0).max()
    if (ba[k].any() or len(k)>=4) and e<90 and np.hypot(*(p.mean(0)-[120,50]))<1300: GR.append(dict(p=p,e=e,bat=bool(ba[k].any())))
print(len(B),'lieux',len(GR),'groupes ; plus grand',max(g['e'] for g in GR))
# --- largeur dure entre deux lieux : routes, rail, riviere
ri=np.array(C['riviere'])[:,:2];lac=dense(C['lacs'][0]['contour']);rail=np.array(W[0]['P'])*[1,-1]
wl=np.concatenate([np.full(len(w['P']),w['l']/2) for w in W if not w['rail']]);tr,tl,tv=cKDTree(rail),cKDTree(ri),wt
def dur(q): return (tl.query(q)[0]<20)|(tr.query(q)[0]<6)
m=len(B);X=np.zeros((m,2));PT=[b['pts'] for b in B];CE=np.array([p.mean(0) for p in PT]);PA=[]
for i in range(m):
    ti=cKDTree(PT[i])
    for j in range(i+1,m):
        d,k=ti.query(PT[j]);z=d.argmin();g=d[z]
        if g>420: continue
        a,b=PT[i][k[z]],PT[j][z];n_=max(2,int(g));L=a+(b-a)*np.linspace(0,1,n_)[:,None];h=dur(L).mean()*g;mou=g-h;PA.append((i,j,min(g,max(46,h+max(34,.30*mou))),g,h))
SOL=[(n_,m_) for n_,m_ in (('PORT-ROUILLE','ÎLOT'),)]
print(len(PA),'paires')
c0=np.array([120.,50.]);X=(CE-c0)*F+c0-CE
nom=[b['nom'] for b in B];RC=float(sys.argv[2]) if len(sys.argv)>2 else 790.;CC=np.array([165.,55.])
for it in range(620):
    w_=.03*max(0,1-it/320);X+=((CE-c0)*F+c0-CE-X)*w_
    D=np.zeros_like(X);nb=np.zeros(m);pire=0
    for i,j,g,_,_ in PA:
        a=PT[i]+X[i];b=PT[j]+X[j]
        if it%5 and np.hypot(*(a.mean(0)-b.mean(0)))>520: continue
        d2=((a[:,None]-b[None])**2).sum(-1) if len(a)*len(b)<9000 else ((a[::2,None]-b[None,::2])**2).sum(-1);z=d2.argmin();ia,ib=np.unravel_index(z,d2.shape);d=math.sqrt(d2[ia,ib]);s=1 if len(a)*len(b)<9000 else 2;v=(a[ia*s]-b[ib*s])
        cc=(CE[i]+X[i]-CE[j]-X[j]);u=v/(d+1e-9)*.6+cc/(np.hypot(*cc)+1e-9)*.4 if d>4 else cc/np.hypot(*cc)
        if d<g: D[i]+=u*(g-d)*.5;D[j]-=u*(g-d)*.5;nb[i]+=1;nb[j]+=1;pire=max(pire,g-d)
    X+=D/np.maximum(nb,1)[:,None]*.9
    if it<520:       # tout tient dans le cercle voulu
        for i in range(m):
            a=PT[i]+X[i]-CC;q=np.hypot(a[:,0],a[:,1]);z=q.argmax()
            if q[z]>RC: X[i]-=a[z]/q[z]*(q[z]-RC)*.5
    if it%60==0 or it==619: print(it,'manque',round(pire,1))
A=np.concatenate([p+X[i] for i,p in enumerate(PT)])
c=A.mean(0)
for k in range(20000): d=A-c;q=np.hypot(d[:,0],d[:,1]);z=q.argmax();c=c+d[z]/(k+2)
print('cercle',c.round(1),round(np.hypot(*(A-c).T).max(),1));av=np.concatenate(PT);print('avant',np.hypot(*(av-c0).T).max().round(1))
for i in range(m): print('  %-16s %6.0f %6.0f'%(nom[i],*X[i]),end='' if i%3<2 else '\n')
json.dump(dict(F=F,cercle=[*c.tolist(),float(np.hypot(*(A-c).T).max())],lieux=[dict(nom=nom[i],d=X[i].round(0).tolist(),pts=PT[i].tolist(),contour=B[i]['c'].tolist()) for i in range(m)],groupes=[g['p'].tolist() for g in GR]),open('blocs.json','w'))
from PIL import Image,ImageDraw
im=Image.new('RGB',(2200,1100),(60,90,55));d=ImageDraw.Draw(im)
for o,Y in((0,X*0),(1100,X)):
    f=lambda q:(o+(q[0]+980)/2,(1150-q[1])/2)
    for i,b in enumerate(B): d.polygon([f(p+Y[i]) for p in b['c']],fill=(200,120,70),outline=(255,255,255));d.text(f(CE[i]+Y[i]),nom[i],fill=(255,255,255))
q=json.load(open('blocs.json'))['cercle'];d.ellipse((1100+(q[0]-q[2]+980)/2,(1150-q[1]-q[2])/2,1100+(q[0]+q[2]+980)/2,(1150-q[1]+q[2])/2),outline=(255,255,0),width=3);im.save('blocs.png')
