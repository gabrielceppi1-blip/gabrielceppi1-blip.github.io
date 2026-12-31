# marques_vd.py : cocardes, lettres d'immatriculation, croix et marques effacees (lu par fab_vd.py)
from scipy import ndimage as _nd
def _bouche(T,M,g=4):
    """each spot takes the median colour of the ring around it"""
    l,n=_nd.label(_nd.binary_dilation(M,iterations=2));o=_nd.find_objects(l)
    for i,s in enumerate(o):
        y0,y1,x0,x1=max(0,s[0].start-g),s[0].stop+g,max(0,s[1].start-g),s[1].stop+g;R=T[y0:y1,x0:x1];m=l[y0:y1,x0:x1]==i+1;an=_nd.binary_dilation(m,iterations=g)&~_nd.binary_dilation(l[y0:y1,x0:x1]>0,iterations=1)
        if an.any(): R[m]=np.median(R[an],0)
    return n
def cocardes(T):
    r,g_,b_=T[...,0],T[...,1],T[...,2];m=_nd.binary_opening((b_>r+.10)&(b_>g_+.05)&(r<.45),iterations=1);l,n=_nd.label(m);M=np.zeros(m.shape,bool);yy,xx=np.mgrid[:m.shape[0],:m.shape[1]];k=0
    for i,s in enumerate(_nd.find_objects(l)):
        h,w=s[0].stop-s[0].start,s[1].stop-s[1].start
        if h<3 or w<3 or max(h,w)>1.7*min(h,w) or h>60 or (l[s]==i+1).mean()<.55: continue
        cy,cx=(s[0].start+s[0].stop)/2,(s[1].start+s[1].stop)/2;M|=np.hypot(yy-cy,xx-cx)<(h+w)/4*3.5+3;k+=1
    _bouche(T,M);return k
def lettres(T,mini,h0,h1,reg=(0,1,0,1),plein=.72):
    s=T.shape[0];L_=T@np.array([.3,.59,.11],'f4');bg=_nd.median_filter(L_[::2,::2],25).repeat(2,0).repeat(2,1)[:s,:s];C_=[];M=np.zeros(L_.shape,bool)
    for sg in(1,-1):
        l,n=_nd.label((L_-bg)*sg>.13)
        for i,o in enumerate(_nd.find_objects(l)):
            h,w=o[0].stop-o[0].start,o[1].stop-o[1].start;cy,cx=(o[0].start+o[0].stop)/2,(o[1].start+o[1].stop)/2
            if h0<=h<=h1 and 2<=w<=1.5*h and reg[0]*s<cx<reg[1]*s and reg[2]*s<cy<reg[3]*s and ((l[o]==i+1).mean()<plein or w<.35*h): C_.append((cx,cy,w,h,o,sg))
    k=0
    for c in C_:
        g=[q for q in C_ if q[5]==c[5] and abs(q[1]-c[1])<.25*c[3]+1 and abs(q[3]-c[3])<=.22*c[3]+1];ch=[c]
        while 1:
            a=[q for q in g if q not in ch and any(abs(q[0]-p[0])<2.3*c[3] for p in ch)]
            if not a: break
            ch+=a
        if len(ch)>=mini:
            x0,x1=min(q[4][1].start for q in ch)-3,max(q[4][1].stop for q in ch)+3;y0,y1=min(q[4][0].start for q in ch)-3,max(q[4][0].stop for q in ch)+3;M[max(0,y0):y1,max(0,x0):x1]=True;k+=1
    n=_bouche(T,M,5);return n
def _t(C,p,m): x,y,s=p[m];return C[y:y+s,x:x+s]
def _ligne(C,A,p): T=_t(C,p,'DefaultWhite');print('ligne cocardes',cocardes(T),'lettres',lettres(T,2,12,40,(.2,.6,.55,.85)),'nez',_nez(C))
def _nez(C):
    """code letters on both sides of the nose: the dark small shapes inside the picture of that part of the skin"""
    from PIL import ImageDraw
    s=C.shape[0];Z=np.load(D+'mod/n262.npz')['n0'];c=Z[...,:3].mean(1);n=np.cross(Z[:,1,:3]-Z[:,0,:3],Z[:,2,:3]-Z[:,0,:3]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;w=(c[:,0]>4.6)&(c[:,0]<9.6)&(c[:,2]>1.1)&(c[:,2]<2.75)&(abs(c[:,1])>.55)&(abs(n[:,1])>.45)&(Z[...,6].max(1)<.5)&(Z[...,7].max(1)<.5)
    im=Image.new('L',(s,s));d=ImageDraw.Draw(im);[d.polygon([(float(a)*s,float(b_)*s) for a,b_ in t],fill=255) for t in Z[w][...,6:8]];R=np.asarray(im)>0;L_=C@np.array([.3,.59,.11],'f4');q=np.median(L_[R]);l,k=_nd.label((L_<q*.62)&R);M=np.zeros(R.shape,bool);B_=[]
    for i,o in enumerate(_nd.find_objects(l)):
        h,w_=o[0].stop-o[0].start,o[1].stop-o[1].start;f=float((l[o]==i+1).mean())
        if 7<=h<=46 and 5<=w_<=46 and f<.70: M[o]|=l[o]==i+1;B_.append((o[1].start,o[0].start,w_,h,round(f,2)))
    M=_nd.binary_dilation(M,iterations=2);_bouche(C,M,6);return int(w.sum()),B_[:10]
def _ancien(C,A,p):
    T=_t(C,p,'DefaultWhite');sil=(T[...,2]-T[...,0]<.28)&(T.mean(2)>.42);d=_nd.binary_closing(np.pad(sil,12),iterations=9)[12:-12,12:-12]&~sil;d=_nd.binary_dilation(d,iterations=1)&(T[...,2]-T[...,0]>.12);M=T[sil];b0=np.median(M,0);T[d]=b0;print('ancien ailes',int(d.sum()),'lettres',lettres(T,4,5,26))
def _croix(C,A,p):
    T=_t(C,p,'DefaultWhite');s=T.shape[0]/512;rouge=(T[...,0]>.45)&(T[...,1]<.35)
    for cx,cy in((97,389),(459,467)):
        x,y,r=int(cx*s),int(cy*s),int(26*s);R=T[y-r:y+r,x-r:x+r];q=rouge[y-r:y+r,x-r:x+r];h=_nd.binary_closing(np.pad(q,14),iterations=11)[14:-14,14:-14]&~q;R[h]=np.median(R[q],0) if q.any() else R[h];print('croix',int(h.sum()))
def _citerne(C,A,p):
    from PIL import ImageDraw
    s=C.shape[0];Z=np.load(T_+'mod/citerne.npz');im=Image.new('L',(s,s));d=ImageDraw.Draw(im)
    for n in('n0','n1','n2'): [d.polygon([(float(a)*s,float(b_)*s) for a,b_ in t],fill=255) for t in Z[n][...,6:8]]
    u=_nd.binary_dilation(np.asarray(im)>0,iterations=3);l=(C@np.array([.3,.59,.11],'f4'))[...,None];sat=_nd.gaussian_filter(((C.max(2)-C.min(2))>.16).astype('f4'),1.2)[...,None];C[:]=C*(1-sat)+np.array([.075,.27,.17],'f4')*(.82+.35*l)*sat;C[~u]=.3;print('citerne utile',round(float(u.mean()),2))
SUR.update(ligne=_ligne,helico=lambda C,A,p:print('helico cocardes',[cocardes(_t(C,p,k)) for k in p if p[k][2]>=256][:4]),ancien=_ancien,avion2=_croix,citerne=_citerne)
