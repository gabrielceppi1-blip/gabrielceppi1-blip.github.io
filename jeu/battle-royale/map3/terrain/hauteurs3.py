"""hauteurs3.py : toutes les hauteurs des routes et du rail d'un seul coup (jamais plus de 8,6 % pour une route, 2,6 % pour le rail), puis la terre vient a elles.
profil_rail(H,co) : premier profil du rail et place du tunnel. conforme(H,Z) : appele par relief3.py suite -> lignes pour voies3.mjs"""
import numpy as np,math,json
from plan3 import *
from scipy import ndimage as nd,sparse as sp
from scipy.sparse.linalg import splu
s01=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def lit(H,x,y): return nd.map_coordinates(H,[np.atleast_1d(R-np.asarray(y,float)),np.atleast_1d(np.asarray(x,float)+R)],order=1,mode="nearest")
RA=np.array(RAIL);NR=len(RA);SR=np.r_[0,np.cumsum(np.hypot(*np.diff(RA[:,:2],axis=0).T))];DR_=float(SR[-1]+np.hypot(*(RA[0,:2]-RA[-1,:2])))/NR
def _gare(): u,v=NOM['GARE-MINUIT'].loc(RA[:,0],RA[:,1]);return (np.abs(u)<150)&(np.abs(v+28)<20)
def _vert(): return NOM['VERTIGE'].net(RA[:,0],RA[:,1])<4
class Prob:
    """moindres carres avec bornes (ADMM) : z colle a la terre, reste lisse, et respecte pentes, carrefours, passages"""
    def __init__(s): s.n=0;s.Q=[];s.q=[];s.A=[];s.lo=[];s.hi=[]
    def var(s,n): a=s.n;s.n+=n;return np.arange(a,a+n)
    def vise(s,i,g,w): s.Q+=[(j,((j,1.),),w_,g_) for j,g_,w_ in zip(np.atleast_1d(i),np.broadcast_to(g,np.shape(np.atleast_1d(i))),np.broadcast_to(w,np.shape(np.atleast_1d(i))))]
    def lisse(s,i,ds,L,ferme=False):
        m=len(i);r=range(m) if ferme else range(1,m-1)
        for k in r: s.Q.append((None,((i[k-1],1.),(i[k],-2.),(i[(k+1)%m],1.)),(L/ds)**4,0.))
    def borne(s,co,lo,hi): s.A.append(co);s.lo.append(lo);s.hi.append(hi)
    def resout(s,z0,tours=900,rho=60.):
        f=lambda L:sp.csr_matrix(([c for r in L for _,c in r],([i for i,r in enumerate(L) for _ in r],[j for r in L for j,_ in r])),(len(L),s.n))
        M=f([r[1] for r in s.Q]);w=np.array([r[2] for r in s.Q]);b=np.array([r[3] for r in s.Q]);A=f(s.A);lo,hi=np.array(s.lo),np.array(s.hi);e=(hi-lo)<1e-9;ro=np.where(e,rho*30,rho);K=(M.T@sp.diags(w)@M+A.T@sp.diags(ro)@A).tocsc();lu=splu(K);q=M.T@(w*b);z=z0.copy();t=np.clip(A@z,lo,hi);u=np.zeros(len(lo))
        for _ in range(tours): z=lu.solve(q+A.T@(ro*(t-u)));a=A@z;t=np.clip(a+u,lo,hi);u+=a-t
        v=np.maximum(np.maximum(lo-a,a-hi),0);print('  hauteurs : %d points, ecart restant %.2f m au pire'%(s.n,v.max()));return z
def profil_rail(H,co):
    g=nd.gaussian_filter1d(lit(nd.gaussian_filter(H,9),RA[:,0],RA[:,1]),3,mode='wrap');P=Prob();i=P.var(NR);G=_gare();V=_vert();w=np.where(G,40,np.where(V,.5,.12));P.vise(i,np.where(G,20.1,np.where(V,21.5,g+1)),w);P.lisse(i,DR_,34,True)
    for k in range(NR): P.borne(((i[(k+1)%NR],1.),(i[k],-1.)),-.026*DR_,.026*DR_)
    z=P.resout(g);d=nd.gaussian_filter1d(g-z,4,mode='wrap');t=np.zeros(NR,bool);m=int(np.where((SR>900)&(SR<3300),d,-99).argmax());n=int(62/DR_);t[max(0,m-n):m+n+1]=True;return z,t
NIV_=6.4
def conforme(H,Z):
    MOU,nivr,e,mo,dr=(Z[k] for k in('MOU','nivr','e','mo','dr'));H0=nd.gaussian_filter(H,2.5);zr0,tun=profil_rail(H,Z['co']);gr=lit(nd.gaussian_filter(H,5),RA[:,0],RA[:,1]);er=lit(e,RA[:,0],RA[:,1]);G=_gare();V=_vert()
    eau=nd.maximum_filter1d((er<16).astype(int),5,mode='wrap')>0;via=(eau|V|((zr0-gr>5.)&~G))&~tun&~G
    # morceaux trop courts : on les oublie ; trous trop courts : on les bouche
    f=lambda m,n:nd.binary_closing(np.tile(m,3),np.ones(n))[NR:2*NR];o=lambda m,n:nd.binary_opening(np.tile(m,3),np.ones(n))[NR:2*NR];via=(o(f(via,15),11)|eau|V)&~tun&~G
    # ---- routes : points tous les 3 m ----
    RT=[];t=NOM['TÔLE-FROIDE']
    for r in ROUTES:
        p=np.array(r['pts'])[:,:2];s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];n=max(3,int(s[-1]/3)|1);q=np.linspace(0,s[-1],n);RT.append(dict(r=r,p=np.c_[np.interp(q,s,p[:,0]),np.interp(q,s,p[:,1])],ds=q[1],n=n,q=q,auto=r['nom']=='autoroute'))
    P=Prob();ir=P.var(NR);P.vise(ir,np.where(G,20.1,np.where(via,np.where(V,gr+9.5,gr+8),np.where(tun,zr0,gr+.6))),np.where(G,60,np.where(tun,.6,np.where(via,.10,.25))));P.lisse(ir,DR_,34,True);z0=[zr0]
    for k in range(NR): P.borne(((ir[(k+1)%NR],1.),(ir[k],-1.)),-.026*DR_,.026*DR_)
    for k in np.nonzero(eau&(er<3))[0]: P.borne(((ir[k],1.),),float(lit(nivr,*RA[k,:2])[0])+7.,1e4)
    pont=[];XR=[];fixe=[]
    for w in RT:
        p,n,ds=w['p'],w['n'],w['ds'];w['i']=i=P.var(n);g=lit(H0,p[:,0],p[:,1]);w['g']=g;z0.append(g);m=lit(MOU,p[:,0],p[:,1]);auto=w['auto'];b=np.zeros(n,bool);gm=.046 if auto else .076
        if auto: _p=entre('VERTIGE','BONNE-AFFAIRE');a_,b_=sorted((int(np.hypot(p[:,0]-_p[0],p[:,1]-_p[1]).argmin()),int(np.hypot(p[:,0]+455,p[:,1]+88).argmin())));b[a_+4:b_-3]=True;g=g+np.where(b,7.,0)
        P.vise(i,g,np.where(b,.15,np.where(m<-2,1.1,.5)));P.lisse(i,ds,30 if auto else 13)
        if w['r']['nom']=='tole':
            u,v=t.loc(p[:,0],p[:,1]);k=np.nonzero((np.abs(u)<51)&(np.abs(v)<9))[0];h=np.interp(u[k],[a[0] for a in VOIES_TOLE],np.array(H_TOLE)+t.z-7.2);P.vise(i[k],h,400.);fixe=set(k.tolist())
        for k in range(n-1): 
            q_=.115 if w['r']['nom']=='tole' and k in fixe else gm;P.borne(((i[k+1],1.),(i[k],-1.)),-q_*ds,q_*ds)
        ee=lit(e,p[:,0],p[:,1]);w['eau']=ee<5;nv=lit(nivr,p[:,0],p[:,1])
        for k in np.nonzero(ee<3)[0]: P.borne(((i[k],1.),),nv[k]+(3.3 if w['r']['genre']!='chemin' else 2.3),1e4)
        w['pont']=b|(ee<7)
        # le rail
        d=np.hypot(p[:,None,0]-RA[None,:,0],p[:,None,1]-RA[None,:,1]);mi=d.min(1)
        for k in range(1,n-1):
            if mi[k]<4 and mi[k]<=mi[k-1] and mi[k]<mi[k+1]: XR.append((w,k,int(d[k].argmin())))
    # carrefours : meme hauteur partout ou deux routes se touchent
    for a in range(len(RT)):
        for b in range(a):
            A,B=RT[a],RT[b];
            if min(A['p'][:,0].max()-B['p'][:,0].min(),B['p'][:,0].max()-A['p'][:,0].min(),A['p'][:,1].max()-B['p'][:,1].min(),B['p'][:,1].max()-A['p'][:,1].min())<-8: continue
            d=np.hypot(A['p'][:,None,0]-B['p'][None,:,0],A['p'][:,None,1]-B['p'][None,:,1]);j=d.argmin(1);m=d.min(1);la=(A['r']['largeur']+B['r']['largeur'])/2
            for k in np.nonzero(m<la*.62)[0]:
                P.borne(((A['i'][k],1.),(B['i'][j[k]],-1.)),0.,0.)
    dit=[]
    for w,k,j in XR:
        i=w['i'][k]
        if via[j]: P.borne(((ir[j],1.),(i,-1.)),NIV_,1e4);m='dessous'
        elif tun[j]: P.borne(((i,1.),(ir[j],-1.)),11.,1e4);m='sur le tunnel'
        else: P.borne(((i,1.),(ir[j],-1.)),.33,.33);m='a niveau';[P.borne(((w['i'][min(w['n']-1,max(0,k+q))],1.),(ir[j],-1.)),.31,.35) for q in(-1,1)]
        dit.append((w['r']['nom'],int(w['p'][k,0]),int(w['p'][k,1]),m))
    z=P.resout(np.concatenate(z0),1500);zr=z[ir];print('croisements du rail',dit)
    # ---- la terre vient aux voies : trois passes larges, puis juste au bord ----
    n_=N*N;ID=np.full((N,N),-1,'i4');VAL=[];POI=[];LAR=[];c=0
    def pose(p,h,ok,l):
        nonlocal c
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];q=np.arange(0,s[-1],.5);x=np.interp(q,s,p[:,0]);y=np.interp(q,s,p[:,1]);k=np.minimum(np.searchsorted(s,q),len(p)-1);i=np.round(R-y).astype(int);j=np.round(x+R).astype(int);m=(i>=0)&(i<N)&(j>=0)&(j<N)&ok[k];ID[i[m],j[m]]=c+np.nonzero(m)[0];VAL.append(np.interp(q,s,h));LAR.append(np.full(len(q),l));c+=len(q)
    fer=lambda a:np.r_[a,a[:1]]
    for w in sorted(RT,key=lambda w:w['r']['largeur']): w['z']=z[w['i']];pose(w['p'],w['z'],~w['pont'],w['r']['largeur']/2)
    sol=~via&~tun;pose(np.r_[RA[:,:2],RA[:1,:2]],fer(zr)-.25,fer(sol),1.9)
    VAL=np.concatenate(VAL);LAR=np.concatenate(LAR);D_,(A_,B_)=nd.distance_transform_edt(ID<0,return_indices=True);D_=D_.astype('f4');I=ID[A_,B_];del A_,B_;zv=VAL[I].astype('f4');l=LAR[I].astype('f4');del I;li=ID>=0;av=np.abs((zv-H)[li]);lieu=s01(-16,8,MOU)
    bord_eau=s01(0,14,e)
    for si in(42,17,7):
        dz=np.where(D_<3,zv-H,0).astype('f4');w=(D_<3).astype('f4');c_=nd.gaussian_filter(dz,si,truncate=2.5)/(nd.gaussian_filter(w,si,truncate=2.5)+.012*(17/si)**1.0);H+=c_*(1-s01(si*.35,si*2.1,D_))*(.25+.75*lieu if si>10 else 1)*bord_eau
    dz=zv-H;la=l+7+np.minimum(20,np.abs(dz)*3.);w=1-s01(0,1,(D_-l-2.2)/(la-l-2.2));H+=dz*w*np.where(D_<l+4,1,bord_eau);print('terre deplacee pour les voies : %.1f m en moyenne, %.0f m au pire (99 %% : %.0f)'%(av.mean(),av.max(),np.quantile(av,.99)),flush=True)
    # sous le viaduc la terre laisse passer ; sur le tunnel elle couvre
    m=np.full((N,N),-1,'i4');s=np.linspace(0,NR,NR*8,endpoint=False).astype(int);t_=(np.linspace(0,NR,NR*8,endpoint=False)%1);x=RA[s,0]*(1-t_)+RA[(s+1)%NR,0]*t_;y=RA[s,1]*(1-t_)+RA[(s+1)%NR,1]*t_;m[np.round(R-y).astype(int),np.round(x+R).astype(int)]=s;d,(A_,B_)=nd.distance_transform_edt(m<0,return_indices=True);I=m[A_,B_];del A_,B_
    k=min(5,NR);bo=nd.distance_transform_edt(np.tile(via,3))[NR:2*NR]*DR_;ga=np.where(via,np.interp(bo,[0,14,34],[1.8,4.4,5.6]),-99)[I];tr=np.maximum(H-(zr[I]-ga),0)*(ga>0);H-=(tr*(1-s01(5,34,d))).astype('f4');cv=np.where(tun,11.5,-99)[I];H+=(np.maximum(zr[I]+cv-H,0)*(cv>0)*(1-s01(9,40,d))).astype('f4')
    cote=[];nz=np.r_[zr]
    for o_ in(16,-16): 
        v=np.gradient(RA[:,:2],axis=0);v/=np.hypot(*v.T)[:,None];cote.append(lit(H,RA[:,0]-v[:,1]*o_,RA[:,1]+v[:,0]*o_))
    prof=np.minimum(*cote)-zr;print('rail : %d m au sol (remblai %d m, tranchee %d m, la plus profonde %.1f m), %d m de viaduc, %d m de tunnel ; pente max %.1f %%'%(sol.sum()*DR_,((prof<-1.5)&sol).sum()*DR_,((prof>1.5)&sol).sum()*DR_,prof[sol].max(),via.sum()*DR_,tun.sum()*DR_,100*np.abs(np.diff(zr)).max()/DR_))
    L=[dict(genre='rail',nom='RAIL',pts=[[float(a),float(b),round(float(h),3)] for (a,b),h in zip(fer(RA[:,:2].T.T.tolist()) if False else np.r_[RA[:,:2],RA[:1,:2]],fer(zr))],pente=.03,vide=4.4)]
    k=int(np.nonzero(tun)[0][0]),int(np.nonzero(tun)[0][-1]);L[0]['tunnels']=[[RA[k[0],:2].tolist(),RA[k[1],:2].tolist()]]
    k=np.nonzero(eau&(er<4))[0];k=k[np.argmin(np.hypot(RA[k,0]-300,RA[k,1]-560))];L[0]['acier']=[float(RA[k,0]),float(RA[k,1])]
    l=NOM['LE PONT CASSÉ'];r=np.random.default_rng(5);C_=[]
    for u0,u1,dh in((-78,-46,0),(-41,-17,.25),(-9,9,-.35),(22,50,.1)):
        q=[l.monde(u,17+.0032*u*u) for u in np.linspace(u0,u1,7)];h=l.z+7.4+dh+.012*u0;C_.append([[round(float(a),2),round(float(b),2),round(h+(.35*dh*j),2)] for j,(a,b) in enumerate(q)])
    L[0]['casses']=C_
    # lignes electriques : un pylone tous les 95 m environ, pousse vers l'endroit libre le plus proche
    dv,da,co=Z['dv'],Z['da'],Z['co'];L[0]['lignes']=[];ps=np.hypot(*np.gradient(nd.gaussian_filter(H,3)));ok=(dv>7)&(da>10)&(MOU>4)&(e>7)&(co>14)&(ps<.42);PY=[]
    for ch in(['HAUTE-TENSION','LE PONT CASSÉ','SANG-FROID','VERTIGE','DERNIER-RANG','LE TRANSFO','PORT-ROUILLE'],['HAUTE-TENSION','LE BASSIN',"BOTTE-D'OR",'LES TUYAUX','LA CROIX','VENT-DEBOUT','CLAIR-ALLÉE'],['HAUTE-TENSION','FORT-SILENCE','LA CITERNE','LA CLAIRIÈRE','GARDE-À-VOUS','LA BERGERIE','COUP-FRANC']):
        q=np.array([[NOM[n].x,NOM[n].y] for n in ch if n in NOM]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];LI_=[]
        for u in np.linspace(0,s[-1],int(s[-1]/95)+1):
            x,y=np.interp(u,s,q[:,0]),np.interp(u,s,q[:,1]);i,j=int(R-y),int(x+R);m=64;a_,b_=max(0,i-m),max(0,j-m);w_=ok[a_:i+m,b_:j+m];I_=np.argwhere(w_)
            if not len(I_): continue
            d_=np.hypot(I_[:,0]+a_-i,I_[:,1]+b_-j);k_=d_.argmin();xx,yy=float(I_[k_,1]+b_-R),float(R-I_[k_,0]-a_)
            if any(math.hypot(xx-a,yy-b)<52 for a,b in PY): continue
            PY.append((xx,yy));LI_.append([xx,yy,round(float(H[int(R-yy)-3:int(R-yy)+4,int(xx+R)-3:int(xx+R)+4].mean()),2)])
        L[0]['lignes'].append(LI_)
    print('pylones',[len(q) for q in L[0]['lignes']]);po=NOM['PORT-ROUILLE'];c_=po.monde(-131,-(po.b+9));d_=po.monde(131,-(po.b+9));n_=np.array(po.monde(0,-1))-np.array(po.monde(0,0));L[0]['quai']=[list(map(float,c_)),list(map(float,d_)),po.z,[float(n_[0]),float(n_[1])]]
    for w in RT:
        v=dict(genre=w['r']['genre'],nom=w['r']['nom'],l=w['r']['largeur'],pts=[[round(float(x),2),round(float(y),2),round(float(h),2)] for (x,y),h in zip(w['p'][::2],w['z'][::2])],pente=.10,vide=3.4 if w['auto'] else 4.2);L.append(v)
    s=np.concatenate([np.abs(np.diff(w['z']))/w['ds'] for w in RT if w['r']['nom']!='tole']);print('pentes voulues : pire %.1f %%'%(100*s.max()));np.save(ICI+'../travail/rail_z.npy',np.c_[RA[:,:2],zr,via,tun]);return L
