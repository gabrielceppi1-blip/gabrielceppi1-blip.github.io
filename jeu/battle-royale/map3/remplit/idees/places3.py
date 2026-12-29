import json,math,numpy as np;from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';o=np.load(S+'remplit/idees/occupe.npy');H=np.load(S+'serre/sol_neuf.npz')['H'].astype('f4');EA=np.load(S+'voies/base.npz')['eau'];C=json.load(open(S+'remplit/idees/base/pret/m2_carte.json'));W=json.load(open(S+'remplit/idees/base/pret/m2_reseau.json'))['W']
h=lambda x,y:float(H[int(round(1280-y)),int(round(x+1280))]);e=lambda x,y:float(EA[int(round(1280-y)),int(round(x+1280))])
print('ilot relief (x -600..-470 pas 10, y -110..-240)')
for y in range(-110,-245,-10): print(y,' '.join('%4.1f'%h(x,y) if h(x,y)>.5 else '  ..' for x in range(-600,-465,10)))
print('voie ilot',[[round(a,1) for a in (p[0],-p[1])] for w in W if w['nom']=='ilot' for p in w['P'][::6]])
print('objets ilot',[(n,round(q[0]),round(q[1])) for n,l in C['inst'].items() for q in l if -600<q[0]<-470 and -245<q[1]<-110 and q[2]>-100 and not n.startswith(('buis','herb','roch','arbre','sapin','souche'))][:30])
R=[w for w in W if w['nom']=='RAIL'][0];Q=np.array(R['P'])*[1,-1];print('rail',len(Q),'l',R['l']);s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]
d=nd.distance_transform_edt(~o).astype('f4');best=[]
for k in range(0,len(Q)-1,2):   # lieux ou il y a de la place des le bord du rail
    t=Q[min(k+3,len(Q)-1)]-Q[k-3 if k>2 else 0];t/=np.hypot(*t)+1e-9;n=np.array([-t[1],t[0]])
    for c in(-1,1):
        v=[float(d[int(1280-(Q[k]+n*c*g)[1]),int((Q[k]+n*c*g)[0]+1280)]) for g in(8,14,20)];dz=abs(h(*(Q[k]+n*c*14))-R['h'][k]);best.append((min(v[0]*2,v[1],v[2]),round(dz,1),c,*Q[k].round().astype(int).tolist(),round(math.degrees(math.atan2(t[1],t[0])))))
vu=[]
for b in sorted(best,reverse=True):
    if all(math.hypot(b[3]-v[3],b[4]-v[4])>60 for v in vu) and b[1]<3: vu.append(b)
    if len(vu)>13: break
print('bord de rail',[tuple(round(float(a),1) for a in v) for v in vu])
r=np.array(C['riviere'],float);print('riviere pts',r[::1].shape,'largeur')
for k in range(0,len(r),14):
    x,y=r[k][:2];
    if abs(x)<1200 and abs(y)<1200:
        t=r[min(k+3,len(r)-1)][:2]-r[max(k-3,0)][:2];t/=np.hypot(*t);n=[-t[1],t[0]];f=lambda c:next((g for g in np.arange(0,60,.5) if e(x+n[0]*c*g,y+n[1]*c*g)<=h(x+n[0]*c*g,y+n[1]*c*g)),60);print((round(x),round(y)),'l',f(1)+f(-1),'eau',round(e(x,y),1),'fond',round(h(x,y),1),'cap',round(math.degrees(math.atan2(t[1],t[0]))),end=' ; ')
print()
P=[(p[0],-p[1],z,w['nom']) for w in W for p,z,f in zip(w['P'],w['h'],w['f']) if f!='0'];print('ponts');vu=[]
for p in P:
    if all(math.hypot(p[0]-v[0],p[1]-v[1])>30 for v in vu): vu.append(p);print((round(p[0]),round(p[1]),round(p[2],1),p[3],'sol',round(h(p[0],p[1]),1),'eau',round(e(p[0],p[1]),1)),end=' ')
print();N={}   # carrefours : noeuds ou 3 voies se touchent
E=[(w['nom'],(w['P'][i][0],-w['P'][i][1])) for w in W for i in(0,-1)]
for nm,p in E:
    q=np.array([[a[0],-a[1]] for w in W if w['nom']!=nm and w['nom']!='RAIL' for a in w['P']]);g=np.hypot(*(q-p).T).min()
    if g<8:
        i,j=int(1280-p[1]),int(p[0]+1280);z=d[i-28:i+29,j-28:j+29];k=np.unravel_index(z.argmax(),z.shape);N[(round(p[0]/20),round(p[1]/20))]=(round(float(z.max()),1),round(p[0]),round(p[1]),nm,int(j-28+k[1])-1280,1280-int(i-28+k[0]))
for v in sorted(N.values(),reverse=True)[:16]: print(v,end=' ')
print();c=[]   # plages : sol 0,7 a 2,5 m, eau pres
sea=(H<.5);ds=nd.distance_transform_edt(~sea);m=(H>.6)&(H<2.6)&(ds>2)&(ds<12)&(d>7);yy,xx=np.mgrid[0:2561,0:2561];m&=np.hypot(xx-1280-165,1280-yy-70)<800;z=np.where(m,d,0)
for _ in range(12):
    k=np.unravel_index(z.argmax(),z.shape)
    if z[k]<=0: break
    c.append((int(k[1])-1280,1280-int(k[0]),round(float(z[k])),round(float(H[k]),1)));z[max(0,k[0]-50):k[0]+50,max(0,k[1]-50):k[1]+50]=0
print('plages',c)
