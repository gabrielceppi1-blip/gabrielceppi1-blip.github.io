"""dessin.py : defauts de dessin de la map posee (memes variables que marche.py, `prepare` deja fait).
  images i/n   images absentes, floues (moins de 60 points par metre) ou etirees (4 fois plus dans un sens) a hauteur d'homme
  clignote     deux grandes faces visibles de meme sens a moins de 2 cm (toute la map, routes comprises)
  pose         objets qui flottent de plus de 4 cm sans rien toucher, ou enfonces de plus du tiers
  reunit       -> dessin.json"""
import sys;sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/chasse3'];from marche import *;from PIL import Image
RAC=[PR,os.environ.get('IMG','')+'/'];COU=('near','pres','abri','in','meuble');_W={}
def image(q):
    if q not in _W: f=next((r+q for r in RAC if os.path.exists(r+q)),None);_W[q]=Image.open(f).size if f else None
    return _W[q]
def parts(n):      # comme vis(), avec les uv : (triangles, uv, matiere, rang de la piece et du triangle)
    f,j=KIT[n];B=oct_(f);P=j['assets'][n]['parts'];L=[(c,h,p) for c in COU for h,p in enumerate(P.get(c,[]))];o=[]
    for c,h,k in L:
        g=k['n'];l=taille_sommet(f,j,k);b=B[k['p']:k['p']+g*l].tobytes();q=np.frombuffer(b,'<f4').reshape(-1,3).astype(float) if l==12 else np.frombuffer(b,'<u2').reshape(-1,l//2)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn']);i=np.frombuffer(B[k['x']:k['x']+k['i']*(4 if k['w'] else 2)].tobytes(),'<u4' if k['w'] else '<u2').reshape(-1,3);u=None
        if k.get('u') is not None and (k['x']-k['u'])==g*8: u=np.frombuffer(B[k['u']:k['u']+g*8].tobytes(),'<f4').reshape(-1,2)[i].astype(float)
        o.append((q[i],u,k['m'],c,h))
    return o
def images(i,n):
    R=[];ab={}
    for m in sorted(m for m in INST if m in KIT and not NATUR.match(m))[i::n]:
        MA=KIT[m][1]['mats'];z0=(KIT[m][1]['assets'][m].get('taille') or [0]*6)[2]
        for t,u,ma,c,h in parts(m):
            d=MA.get(ma) or {};q=d.get('couleur')
            if not q: (ab.setdefault((ma,'sans image'),[]).append(m) if not re.search('verre|noir|lampe|lum|neon|glass|miroir|chrome',ma) else None);continue
            W=image(q)
            if not W: ab.setdefault((ma,q),[]).append(m);continue
            if u is None or not len(t) or MOL.search(ma): continue
            e1,e2=t[:,1]-t[:,0],t[:,2]-t[:,0];ar=np.linalg.norm(np.cross(e1,e2),axis=1)/2;k=(ar>.02)&(t[...,2].min(1)<max(z0,0)+3)
            if ar[k].sum()<1: continue
            e1,e2,ar,w=e1[k],e2[k],ar[k],u[k]*np.array(W);l=np.linalg.norm(e1,axis=1);x=e1/l[:,None];a=(e2*x).sum(1);b=2*ar/l;p,q_=w[:,1]-w[:,0],w[:,2]-w[:,0];gx=p/l[:,None];gy=(q_-gx*a[:,None])/b[:,None]      # points d'image par metre dans les deux sens du plan
            S=np.linalg.svd(np.stack([gx,gy],-1),compute_uv=False);uni=S[:,0]<1.;S=np.maximum(S,.01);fl=(np.sqrt(S.prod(1))<60)&~uni;et=(S[:,0]/S[:,1]>4)&(S[:,1]<120)&~uni
            for g,x_ in (('floue',fl),('etiree',et&~fl)):
                if ar[x_].sum()>1: R.append([round(float(ar[x_].sum()*len(INST[m])),1),g,m,ma,c,h,round(float(np.median(np.sqrt(S[x_].prod(1)))),1),round(float(np.median(S[x_,0]/S[x_,1])),1),round(float(ar[x_].sum()/ar.sum()),2),[*W],bool(np.ptp(u.reshape(-1,2),0).max()>1.05),INST[m][0][:3]])
    json.dump([R,[[*k,len(v),v[:4]] for k,v in ab.items()]],open(S_+f'img_{i}.json','w'));print(i,len(R),'pieces',len(ab),'images absentes')
@njit(parallel=True,cache=True)
def doubles(T,O,c,L):
    """par triangle : aire couverte par un autre (meme sens, a moins de 2 cm), le voisin, l'ecart (positif : le voisin est devant)"""
    n=len(T);ai=np.zeros(n,np.float32);qui=np.full(n,-1,np.int32);ec=np.zeros(n,np.float32);tot=np.zeros(n,np.float32)
    for t in prange(n):
        a,b,d=T[t,0],T[t,1],T[t,2];e1=b-a;e2=d-a;nx,ny,nz=e1[1]*e2[2]-e1[2]*e2[1],e1[2]*e2[0]-e1[0]*e2[2],e1[0]*e2[1]-e1[1]*e2[0];l=math.sqrt(nx*nx+ny*ny+nz*nz)
        if l<1e-6: continue
        nx,ny,nz=nx/l,ny/l,nz/l;m=max(3,min(14,int(math.sqrt(l/2)/.25)+1));k0=0;pas=l/2/(m*m)
        for i in range(m):
            for j in range(m-i):
                for h in range(2):
                    if h==1 and i+j>m-2: continue
                    u,v=(i+(1+h)/3)/m,(j+(1+h)/3)/m;x,y,z=a[0]+e1[0]*u+e2[0]*v,a[1]+e1[1]*u+e2[1]*v,a[2]+e1[2]*u+e2[2]*v;tot[t]+=pas;p,q=int((x-O0)/G),int((y-O0)/G)
                    if p<0 or q<0 or p>=N or q>=N: continue
                    for r in range(c[p*N+q],c[p*N+q+1]):
                        o=L[r]
                        if o==t: continue
                        A=T[o]
                        if abs((A[0,0]-x)*nx+(A[0,1]-y)*ny+(A[0,2]-z)*nz)>.03: continue
                        f1=A[1]-A[0];f2=A[2]-A[0];mx,my,mz=f1[1]*f2[2]-f1[2]*f2[1],f1[2]*f2[0]-f1[0]*f2[2],f1[0]*f2[1]-f1[1]*f2[0];w=math.sqrt(mx*mx+my*my+mz*mz)
                        if w<1e-9 or (mx*nx+my*ny+mz*nz)/w<.9995: continue
                        s=((A[0,0]-x)*mx+(A[0,1]-y)*my+(A[0,2]-z)*mz)/w
                        if abs(s)>.02: continue
                        gx,gy,gz=x-A[0,0],y-A[0,1],z-A[0,2];d00=f1[0]**2+f1[1]**2+f1[2]**2;d01=f1[0]*f2[0]+f1[1]*f2[1]+f1[2]*f2[2];d11=f2[0]**2+f2[1]**2+f2[2]**2;d20=gx*f1[0]+gy*f1[1]+gz*f1[2];d21=gx*f2[0]+gy*f2[1]+gz*f2[2];de=d00*d11-d01*d01
                        if de<1e-12: continue
                        V=(d11*d20-d01*d21)/de;W=(d00*d21-d01*d20)/de
                        if V<.004 or W<.004 or V+W>.996: continue
                        ai[t]+=pas;qui[t]=o;ec[t]=s;break
    return ai,qui,ec,tot
def clignote():
    T=[];O=[];RG=[];MM=[];OB=[]
    for n,I in INST.items():
        if n not in KIT or NATUR.match(n): continue
        t,M=vis(n);k=np.where(np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2>=float(os.environ.get('AIRE','.12')))[0]
        if not len(k): continue
        for q in I: OB.append((n,q[:3]));T.append(tourne(t[k],q).astype('f4'));O.append(np.full(len(k),len(OB)-1,'i4'));RG.append(k.astype('i4'))
    from voies_t import voies;v,M=voies(PR,('chaussee','bordure','dalle','platelage','maconnerie','passerelle','marquage'));OB.append(('ROUTE',[0,0,0]));T.append(v);O.append(np.full(len(v),len(OB)-1,'i4'));RG.append(np.arange(len(v),dtype='i4'));T=np.concatenate(T);O=np.concatenate(O);RG=np.concatenate(RG);c,L=range_(T);ai,qui,ec,tot=doubles(T,O,c,L)
    VM={};R={};pl={}
    for t in np.where(ai>.05)[0]:
        n,q=OB[O[t]];n2,_=OB[O[qui[t]]]
        for w in {n,n2}-{'ROUTE'}: VM.setdefault(w,None)
    for w in VM: VM[w]=vis(w)[1]
    nom=lambda t:(lambda n:'route:'+M[RG[t]] if n=='ROUTE' else str(VM[n][RG[t]]))(OB[O[t]][0]);ot=set()
    for t in np.where(ai>.05)[0]:
        u=qui[t];n,q=OB[O[t]];n2=OB[O[u]][0];a,b=nom(t),nom(u)
        if MOL.search(a) or MOL.search(b): continue
        e=R.setdefault((n,n2 if O[u]!=O[t] else '=',a,b),[0,0,9,None]);e[0]+=float(ai[t]);e[1]+=1;e[2]=min(e[2],abs(float(ec[t])));e[3]=e[3] or [round(float(x),1) for x in T[t].mean(0)]
        if O[u]==O[t] and ai[t]>=.97*tot[t] and ec[t]>-1e-4 and (n,int(RG[u])) not in ot: ot.add((n,int(RG[t])));pl.setdefault(n,set()).add(int(RG[t]))      # entierement cachee par une face du meme modele
    json.dump([[[round(v[0],2),*k,v[1],round(v[2],4),v[3]] for k,v in sorted(R.items(),key=lambda t:-t[1][0])],{k:sorted(v) for k,v in pl.items()}],open(S_+'clig.json','w'));print(len(T),'grandes faces ; couples',len(R),'de plus de 0,5 m2',sum(v[0]>.5 for v in R.values()),'; cachables',sum(map(len,pl.values())),'dans',len(pl),'modeles')
def pose():
    from mesure import forme,dessous;A=charge();OB=json.load(open(S_+'OB.json'));T,K,c,L,H,tr=A;ra={(o[0],round(o[1][0],2),round(o[1][1],2),round(o[1][2],2)):i for i,o in enumerate(OB) if len(o[1])>2};F=[];EN=[];XY=[(m,q,rayon(m)*(q[4] if len(q)>4 and q[4] else 1)) for m,I in INST.items() if m in KIT and not NATUR.match(m) for q in I];X=np.array([[q[0],q[1],r] for _,q,r in XY])
    for m,q,r in XY:
        f=forme(m)
        if f is None or KIT[m][1]['assets'][m].get('vie'): continue
        P=tourne(f[0],q);moi=ra.get((m,round(q[0],2),round(q[1],2),round(q[2],2)),-5);h=float(f[2][2]-f[1][2])*(q[4] if len(q)>4 and q[4] else 1);su,_=dessous(P.astype('f4'),moi,T,K,c,L,.35);u,v=P[:,0]+1280,1280-P[:,1];hs=H[np.round(v).astype(int),np.round(u).astype(int)];e=float((P[:,2]-np.maximum(np.where(hs<P[:,2]+3,hs,-1e9),su)).min())
        if h>.3 and max(np.ptp(f[0][:,:2],0))<9:
            b=float(np.median(hs-P[:,2]));
            if .33*h<b<h*1.5 and b>.15: EN.append([round(b/h,2),m,*[round(float(w),2) for w in q[:3]],round(b,2)])
        if e<=.04: continue
        s=tourne(seme(vis(m)[0],.2)[0][:,None],q)[:,0];s=s[np.random.default_rng(1).permutation(len(s))[:400]];pris=False      # touche-t-il quelque chose de visible ?
        for i in np.where((np.hypot(X[:,0]-q[0],X[:,1]-q[1])<X[:,2]+r+.1))[0]:
            if XY[i][1] is q: continue
            w,_=local(s,XY[i][1])
            if XY[i][0] not in _S: _S[XY[i][0]]=cKDTree(seme(vis(XY[i][0])[0],.12)[0])
            if _S[XY[i][0]].query(w,distance_upper_bound=.14)[0].min()<.14: pris=True;break
        if not pris: F.append([round(e,2),m,*[round(float(w),2) for w in q[:3]],round(h,2)])
    json.dump([sorted(F,reverse=True),sorted(EN,reverse=True)],open(S_+'pose.json','w'));import collections;print(len(XY),'objets ; flottent',len(F),F[:6],'enfonces',len(EN),collections.Counter(e[1] for e in EN).most_common(12))
_S={}
if __name__=='__main__':
    a=sys.argv[1];t0=time.time();globals()[a](*(map(int,sys.argv[2].split('/')) if len(sys.argv)>2 else ()));import resource;print(a,round(time.time()-t0),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo')
