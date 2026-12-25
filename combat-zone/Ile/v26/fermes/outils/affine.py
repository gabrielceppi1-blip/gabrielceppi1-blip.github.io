"""affine.py <ensemble|house> x y [r] [regex of old houses that may go] : best place near x,y for a whole farm, its true outline."""
import sys
a_=sys.argv;sys.argv=['x','0,0,1,1',a_[5] if len(a_)>5 else ''];exec(open('/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/outils/cherche.py').read().split("if __name__")[0])
INV=json.load(open(S+'v26/maisons/inventaire_v26.json'));from PIL import Image
sol=np.asarray(Image.open(S+'plus26/sol_2.webp').convert('RGB').resize((N,N),Image.BOX)).astype(int)
nom=a_[1];cx,cy=float(a_[2]),float(a_[3]);r=float(a_[4]) if len(a_)>4 else 14
PORTAIL={'ferme_21':(0,-9),'ferme_22':(-4.5,-9.5),'ferme_23':(2,-8.5),'ferme_24':(0,-9),'ferme_25':(-2.5,-9),'ferme_26':(0,-9.4),'domaine_21':(0,-24.5)}
E_=INV['ensembles'].get(nom) or [dict(neuf=nom,x=0,y=0,tour=0)];U=[];W=[]
for p in E_:
    m=INV['maisons'][p['neuf']];t=m['taille'];q=m['pied'];b=[max(t[0],q[0]-1.2),max(t[1],q[1]-1.2),min(t[3],q[2]+1.2),min(t[4],q[3]+1.2)] if m['genre'] not in('cour','parc') else [t[0],t[1],t[3],t[4]]
    g=math.radians(p['tour'])
    for u in np.arange(b[0],b[2]+.5,1.):
        for w in np.arange(b[1],b[3]+.5,1.):U.append(p['x']+u*math.cos(g)-w*math.sin(g));W.append(p['y']+u*math.sin(g)+w*math.cos(g))
U,W=np.array(U),np.array(W);Q=np.unique(np.round(np.stack([U,W],1)),axis=0);U,W=Q[:,0],Q[:,1]
dur|=(H<13.9)&(np.hypot(X+257,Y-262)<45);dd=nd.distance_transform_edt(~dur)
RT=np.concatenate([np.array([p[:3] for p in r]) for r in pl['routes']]);pg=PORTAIL.get(nom,(0,-5));res=[]
if len(a_)>6:
    if a_[6]=='chemin':
        q_=sol[:,:,0]>175;q_&=(sol[:,:,1]<60)&(sol[:,:,2]<80)&(dr>5)&(dd>4);RT=np.array([[j-448.,448.-i,H[i,j]] for i,j in zip(*np.nonzero(q_&(nd.distance_transform_edt(q_)>.9)&(nd.uniform_filter(q_.astype(float),11)<.55)))])
    else:
        V_=[[float(k) for k in q.split(',')] for q in a_[6].split(';')];V_=[[a[0]+(b[0]-a[0])*k/20,a[1]+(b[1]-a[1])*k/20] for a,b in zip(V_,V_[1:] or V_) for k in range(21)];RT=np.array([[v[0],v[1],H[int(448-v[1]),int(v[0]+448)]] for v in V_])
ar=np.array([v[:2] for k in I if k.startswith(('sapin','arbre')) for v in I[k]])
chem=(sol[:,:,0]>175)&(sol[:,:,1]<60)&(sol[:,:,2]<80)&(dr>5)
for t in range(0,360,5):
    g=math.radians(t);c,s=math.cos(g),math.sin(g);DX=U*c-W*s;DY=U*s+W*c
    for x in np.arange(cx-r,cx+r+.1,1.):
        for y in np.arange(cy-r,cy+r+.1,1.):
            i=np.round(448-(y+DY)).astype(int);j=np.round(x+DX+448).astype(int)
            if i.min()<0 or j.min()<0 or i.max()>=N or j.max()>=N or (dr[i,j]<5.2).any() or (da[i,j]<7).any() or (dd[i,j]<1.6).any() or (H[i,j]<.8).any():continue
            h=H[i,j];z=(h.max()+h.min())/2;px,py=x+pg[0]*c-pg[1]*s,y+pg[0]*s+pg[1]*c;dx,dy=s,-c  # outwards by the gate
            q=RT-np.array([px,py,0]);d=np.hypot(q[:,0],q[:,1]);k=d.argmin();cosi=(q[k,0]*dx+q[k,1]*dy)/max(.1,d[k])
            ch=chem[i,j].sum();res.append(((h.max()-h.min())/2+.05*max(0,d[k]-9)+.8*(1-cosi)+abs(RT[k,2]-z)*.12+ch*.004+h.std()*.6,x,y,t,round(h.min(),2),round(h.max(),2),round(float(d[k]),1),round(float(cosi),2),round(float(RT[k,2]),1),int(ch)))
res.sort();pr=[]
for q in res:
    if all(math.hypot(q[1]-p[1],q[2]-p[2])>4 or min(abs(q[3]-p[3]),360-abs(q[3]-p[3]))>20 for p in pr):
        pr.append(q);g=math.radians(q[3]);S_={noms[k] for k in (vi[int(round(448-(q[2]+u*math.sin(g)+w*math.cos(g)))),int(round(q[1]+u*math.cos(g)-w*math.sin(g)+448))] for u,w in zip(U,W)) if k}
        print('note %.2f x %.0f y %.0f tour %d sol %.2f..%.2f portail-route %.1f m face %.2f route z %.1f chemin %d'%tuple(map(float,q)),*S_)
        if len(pr)>5:break
