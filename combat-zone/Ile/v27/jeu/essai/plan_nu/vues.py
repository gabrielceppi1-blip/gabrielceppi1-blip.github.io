from elements import *
def surface():
    ob=z.copy()
    for b in BAT:
        if b['n'] in SOLS or b['h']<1.6 or b['n'].startswith(('grue','mat_','stade_est','stade_ouest','guet')): continue
        m=masque(b['poly'].buffer(.3));ob[m]=np.maximum(ob[m],b['z']+b['h'])
    tr=np.zeros(z.shape,bool);ab=np.zeros(z.shape,bool)
    for a in ARBRES: j,i=int(round(a[1]))-Y0,int(round(a[0]))-X0;tr[j-2:j+3,i-2:i+3]=True
    for a in ABRIS: j,i=int(round(a[1]))-Y0,int(round(a[0]))-X0;ab[j-1:j+2,i-1:i+2]=True
    ob=np.where(tr,np.maximum(ob,z+8.5),ob);return np.where(ab,np.maximum(ob,z+1.4),ob),tr,ab
ob,tr,ab=surface();sec=terre&~masque(unary_union(LAC))
pasD=np.arange(4,900,4.);dirs=np.linspace(0,2*np.pi,72,endpoint=False)
occ=masque(unary_union([b['poly'] for b in BAT if b['n'] not in SOLS]))
def vue(x,y,ze,franc=0):
    X_=x+pasD[None]*np.cos(dirs)[:,None];Y_=y+pasD[None]*np.sin(dirs)[:,None];ok=(np.abs(X_)<768)&(np.abs(Y_)<688)
    j,i=np.clip(np.round(Y_)-Y0,0,H_-1).astype(int),np.clip(np.round(X_)-X0,0,W-1).astype(int)
    a=(ob[j,i]-ze)/pasD;a[:,pasD<franc]=-9;a=np.maximum.accumulate(a,1);a=np.c_[np.full(len(dirs),-9.),a[:,:-1]];vis=((z[j,i]+1.3-ze)/pasD>=a)&ok&terre[j,i]&(pen[j,i]<40);return (vis*pasD).max(1),vis
P_=[(x,y) for x in range(-740,750,32) for y in range(-620,630,32) if sec[y-Y0,x-X0] and not occ[y-Y0,x-X0] and pen[y-Y0,x-X0]<40]
V=[];ax=[]
for x,y in P_:
    d,_=vue(x,y,z[y-Y0,x-X0]+1.65);V.append(d)
    for k in np.argsort(-d)[:4]:
        if d[k]>300: ax.append((float(d[k]),x,y,float(dirs[k])))
V=np.array(V)
if __name__=='__main__':
    f=D+'outils/bosquets.json';L=json.load(open(f)) if os.path.exists(f) else [];n0=len(L)
    for d,x,y,a in sorted(ax,reverse=True):
        if len(L)-n0>=int(sys.argv[1]): break
        for k in(.5,.42,.58,.34,.66,.26,.74):
            u,v=x+d*k*math.cos(a),y+d*k*math.sin(a);j,i=int(round(v))-Y0,int(round(u))-X0
            if libre(u,v,35) and not bloque[j-4:j+5,i-4:i+5].any() and all(math.dist(b,(u,v))>38 for b in L): L.append((round(u),round(v)));break
    json.dump(L,open(f,'w'));print('points',len(P_),'>300m %',round((V>300).mean()*100,1),'points avec vue >400 %',round((V.max(1)>400).mean()*100),'bosquets',len(L))
