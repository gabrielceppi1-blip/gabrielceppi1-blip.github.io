"""fabrique.py : fabrique UNE FOIS les trois reliefs (soulevement + erosion par l'eau + eboulement) et les trois sentiers -> relief.npz. relief.py ne fait que les poser."""
import sys,time;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/montagnes')
from lit import *
import math,heapq
from numba import njit
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,zoom,map_coordinates as mc,gaussian_filter1d as g1
from PIL import Image,ImageDraw
t0=time.time()
@njit
def erode(R,M,U,KE,SC,CAP,D,dx,m,nit,dt,but,ic,jc,seed):
    """R relief au-dessus du sol, M zone ; bords a 0. Chaque tour : soulevement, eau (implicite), pente limite, fluage"""
    n,k=R.shape;ba=R[ic,jc];A=np.zeros((n,k));np.random.seed(seed);rq=.75+.5*np.random.random((n,k,8));di=(-1,-1,-1,0,0,1,1,1);dj=(-1,0,1,-1,1,-1,0,1);g=1.
    ri=np.zeros((n,k),np.int32);rj=np.zeros((n,k),np.int32);rd=np.zeros((n,k))
    for it in range(nit):
        for i in range(n):
            for j in range(k):
                if M[i,j]: R[i,j]=min(max(R[i,j],CAP[i,j]),R[i,j]+U[i,j]*g*dt)
        for i in range(1,n-1):
            for j in range(1,k-1):
                b=0.;ri[i,j]=i;rj[i,j]=j;rd[i,j]=dx
                if not M[i,j]: continue
                for q in range(8):
                    a,c=i+di[q],j+dj[q];d=dx*(1.41421 if di[q]*dj[q] else 1.);s=(R[i,j]-R[a,c])/d*rq[i,j,q]
                    if s>b: b=s;ri[i,j]=a;rj[i,j]=c;rd[i,j]=d
        o=np.argsort(R.ravel());A[:]=dx*dx
        for q in o[::-1]:
            i,j=q//k,q%k
            if M[i,j] and (ri[i,j]!=i or rj[i,j]!=j): A[ri[i,j],rj[i,j]]+=A[i,j]
        for q in o:
            i,j=q//k,q%k
            if not M[i,j]: continue
            a,c=ri[i,j],rj[i,j]
            if a==i and c==j: continue
            F=KE[i,j]*dt*max(0.,A[i,j]**m-55.**m)*1.5/rd[i,j];z=(R[i,j]+F*R[a,c])/(1+F);v=R[a,c]+SC[i,j]*rd[i,j]
            R[i,j]=z if z<v else v
        Q=R.copy()
        for i in range(1,n-1):
            for j in range(1,k-1):
                if M[i,j]: R[i,j]=Q[i,j]+D*dt/dx/dx*(Q[i-1,j]+Q[i+1,j]+Q[i,j-1]+Q[i,j+1]-4*Q[i,j])
        if it%5==4:
            p=R[max(0,ic-4):ic+5,max(0,jc-4):jc+5].max();g*=min(1.25,max(.8,((but-ba)/max(p-ba,1.))**.5))
    return R,A,g
@njit
def talus(Z,M,SC,nit):
    """la terre trop raide coule vers le bas (rien ne se perd) jusqu'a la pente SC"""
    n,k=Z.shape
    for it in range(nit):
        Q=Z.copy()
        for i in range(1,n-1):
            for j in range(1,k-1):
                if not M[i,j]: continue
                for a,b,l in((0,1,1.),(1,0,1.),(1,1,1.41421),(1,-1,1.41421)):
                    u,v=i+a,j+b
                    if not M[u,v]: continue
                    e=Q[i,j]-Q[u,v];x=abs(e)-.5*(SC[i,j]+SC[u,v])*l
                    if x>0:
                        x=.12*x if e>0 else -.12*x;Z[i,j]-=x;Z[u,v]+=x
    return Z
@njit
def chemin(H,ok,cout,dx,gm,src,but,vire):
    """le moins fatigant des sentiers : 16 directions, pente au-dela de gm tres chere, devers cher, chaque virage coute (donc de vrais grands lacets)"""
    n,k=H.shape;MV=[(a,b) for a in range(-2,3) for b in range(-2,3) if (a or b) and math.gcd(abs(a),abs(b))==1];nm=len(MV);T=np.full(n*k*nm,1e18);PI=np.full(n*k*nm,-1,np.int64);h=[(0.,0)];h.clear();fin=-1
    for q in src:
        for m in range(nm): T[q*nm+m]=0;heapq.heappush(h,(0.,int(q)*nm+m))
    while h:
        t,e0=heapq.heappop(h);q,m0=e0//nm,e0%nm;i,j=q//k,q%k
        if t>T[e0]: continue
        if q==but: fin=e0;break
        a0,b0=MV[m0];l0=math.sqrt(a0*a0+b0*b0)
        for m in range(nm):
            a,b=MV[m];u,v=i+a,j+b
            if u<1 or v<1 or u>=n-1 or v>=k-1 or not ok[u,v]: continue
            r=math.sqrt(a*a+b*b);l=dx*r;p=abs(H[u,v]-H[i,j])/l;e=max(0.,p-gm)/gm;gx=(H[i,j+1]-H[i,j-1])/(2*dx);gy=(H[i+1,j]-H[i-1,j])/(2*dx);dv=abs(gx*a-gy*b)*dx/l;w=(1-(a*a0+b*b0)/(r*l0))/2
            c=t+l*(1+.5*(p/gm)**2+90*e*e+.5*dv*dv+cout[u,v])+vire*w;e1=(u*k+v)*nm+m
            if c<T[e1]: T[e1]=c;PI[e1]=e0;heapq.heappush(h,(c,e1))
    o=[fin]
    while PI[o[-1]]>=0: o.append(PI[o[-1]])
    return [q//nm for q in o[::-1]],T[fin]
def tente(M,FX,co):
    """toile tendue (equation de la chaleur au repos) : 0 au pied, FX (>=0) sur les cretes, conduction irreguliere"""
    from scipy.sparse import coo_matrix;from scipy.sparse.linalg import spsolve
    li=M&(FX<0);id_=np.full(M.shape,-1);id_[li]=np.arange(li.sum());V=np.where(FX>=0,FX,0.);I,J=np.nonzero(li);b=np.zeros(len(I));di=np.zeros(len(I));l,c,v=[],[],[];q=id_[I,J]
    for a,e in((0,1),(1,0),(0,-1),(-1,0)):
        w=.5*(co[I,J]+co[I+a,J+e]);u=id_[I+a,J+e];di+=w;k=u>=0;l.append(q[k]);c.append(u[k]);v.append(-w[k]);b+=np.where(k,0,w*V[I+a,J+e])
    l.append(q);c.append(q);v.append(di);o=V.copy();o[li]=spsolve(coo_matrix((np.concatenate(v),(np.concatenate(l),np.concatenate(c)))).tocsc(),b);return o*M
def bruit(sh,l,dx,seed,oct=4):
    r=np.random.default_rng(seed);o=np.zeros(sh);a=1.
    for i in range(oct):
        s=l/dx/2**i
        if s<.6: break
        f=gf(r.standard_normal(sh),s/2.5);o+=a*f/f.std();a*=.5
    return o/o.std()
def poly(P,a,d,n,k,dx):
    I=Image.new('L',(k,n));ImageDraw.Draw(I).polygon([((x-a)/dx,(d-y)/dx) for x,y in P],fill=1);return np.array(I)>0
MONTS=dict(
 grande=dict(cadre=(596,908,-668,-324),dx=2.,but=110,pl=22,pro=45,p=.85,bos=2.4,tal=1.6,cb=3.2,tord=1.3,foot=14,nit=70,som=(714,-490),plat=6.,P=[(606,-345),(640,-330),(690,-352),(760,-400),(806,-418),(850,-452),(884,-505),(880,-580),(835,-632),(760,-655),(690,-650),(640,-625),(612,-580),(604,-470)],
   cretes=[[(714,-490,1.),(731,-505,.86),(752,-520,.72),(776,-540,.84),(796,-556,.74),(822,-572,.42),(846,-580,.2)],[(714,-490,1.),(697,-505,.83),(676,-520,.58),(660,-548,.42),(648,-576,.2)],[(714,-490,1.),(706,-468,.82),(693,-442,.56),(672,-416,.36),(650,-396,.2),(634,-372,.09)],[(776,-540,.84),(792,-512,.55),(806,-484,.33),(812,-462,.16)],[(776,-540,.84),(766,-572,.52),(752,-604,.27),(744,-628,.1)]],SC=(1.35,.5),KE=.02,D=.05,m=.45,gm=.205,src=lambda x,y:(x<640)&(y>-500)),
 douce=dict(cadre=(-584,-396,344,508),dx=1.5,but=67.5,pl=37,pro=25,p=.62,bos=.7,tal=.95,cb=.8,tord=.8,foot=7,nit=40,som=(-507,417),plat=15.5,P=[(-572,520),(-572,430),(-590,350),(-500,350),(-396,350),(-396,430),(-440,480),(-500,508)],
   cretes=[[(-507,417,1.),(-484,416,.86),(-460,410,.6),(-440,402,.38)],[(-507,417,1.),(-502,440,.72),(-494,458,.42)],[(-507,417,1.),(-526,404,.75),(-542,392,.4)]],SC=(1.15,.3),KE=.014,D=.3,m=.42,gm=.19,src=lambda x,y:(x>-452)&(y<405)),
 chalet=dict(cadre=(800,1040,288,396),dx=1.5,but=95,pl=62,pro=22,p=.75,bos=1.2,tal=1.5,via=(922,361),cb=1.2,tord=.6,foot=8,nit=45,som=(893,341),plat=9.5,P=[(806,392),(806,300),(850,296),(930,290),(1000,296),(1036,330),(1010,372),(950,392),(880,396)],
   cretes=[[(893,341,1.),(918,339,1.02),(944,336,1.1),(972,336,1.3)],[(893,341,1.),(876,344,.72),(858,346,.4),(838,350,.05)],[(918,339,1.02),(926,326,.45)]],SC=(1.35,.4),KE=.016,D=.08,m=.42,gm=.2,src=lambda x,y:(y>330)&(x<850)))
def main(seuls=None):
    HF,K,bs,W=charge();EA=np.load(E+'voies/base.npz')['eau'];C=json.load(open(E+'final/etat/pret/m2_carte.json'));V=np.ones((N,N),bool)
    I=Image.new('L',(N,N));d_=ImageDraw.Draw(I);drb=np.full((N,N),1e3,'f4')
    for w in W:
        J=np.ones((N,N),bool);p=np.array(w['P'])
        if not ((p[:,0]>560)&(p[:,0]<960)|(p[:,0]>-640)&(p[:,0]<-360)).any(): continue
        i,j=np.round(p[:,1]+R_).astype(int),np.round(p[:,0]+R_).astype(int);J[i.clip(0,N-1),j.clip(0,N-1)]=0;x0,x1,y0,y1=max(0,j.min()-60),j.max()+60,max(0,i.min()-60),i.max()+60;s=np.s_[y0:y1,x0:x1];drb[s]=np.minimum(drb[s],edt(J[s])-w['l']/2)
    old=dict(np.load('relief.npz')) if seuls else {};o=dict(old)
    for n,q in MONTS.items():
        if seuls and n not in seuls: continue
        a,b,c,d=q['cadre'];dx=q['dx'];s=np.s_[1280-d:1280-c+1,a+1280:b+1281];H=HF[s];mk=(drb[s]>14.5)&(edt(~bs)[s]>10.5)&(edt(~(EA>HF+.02))[s]>13);nn,kk=int((d-c)/dx)+1,int((b-a)/dx)+1;yy,xx=np.mgrid[0:nn,0:kk];X=a+xx*dx;Y=d-yy*dx;sd={'grande':11,'douce':23,'chalet':37}[n]
        wx,wy=bruit((nn,kk),42,dx,sd)*5,bruit((nn,kk),42,dx,sd+1)*5;P=poly(q['P'],a,d,nn,kk,dx);P=mc(P.astype(float),[yy+wy/dx,xx+wx/dx],order=1)>.5
        M=P&(mc(mk.astype(float),[yy*dx,xx*dx],order=1,mode='nearest')>.99);M[[0,-1]]=0;M[:,[0,-1]]=0
        B=mc(H,[yy*dx,xx*dx],order=1,mode='nearest');FX=np.full((nn,kk),-1.);bc=bruit((nn,kk),13,dx,sd+13)      # les lignes de crete (tordues, bosses et cols) tiennent le relief ; entre elles et le pied, une toile tendue
        for L in q['cretes']:
            for (x0,y0,h0),(x1,y1,h1) in zip(L,L[1:]):
                for t in np.linspace(0,1,int(np.hypot(x1-x0,y1-y0)*2)):
                    u,v=x0+(x1-x0)*t,y0+(y1-y0)*t;i,j=int(round((d-v)/dx)),int(round((u-a)/dx))
                    if not(0<i<nn-1 and 0<j<kk-1): continue
                    k=min(1,np.hypot(u-q['som'][0],v-q['som'][1])/25);i,j=int(round((d-v+wy[i,j]*k*q['tord'])/dx)),int(round((u-a+wx[i,j]*k*q['tord'])/dx))
                    if 0<i<nn-1 and 0<j<kk-1 and M[i,j]: FX[i,j]=max(FX[i,j],q['pl']+(q['but']-q['pl'])*(h0+(h1-h0)*t)+k*q['cb']*bc[i,j]-B[i,j],.5)
        FX[(np.hypot(X-q['som'][0],Y-q['som'][1])<q['plat'])&M]=0;m0=(FX==0);FX=np.where(m0,q['but']-B,FX);co_=np.exp(.55*bruit((nn,kk),15,dx,sd+14));R=tente(M,FX,co_);top=max(q['but']-float(B[int((d-q['som'][1])/dx),int((q['som'][0]-a)/dx)]),1.);R=top*(R/top).clip(0)**q['p'];d1=edt(M)*dx;R*=1-.75*np.exp(-d1/q['foot'])
        KE=q['KE']*(1+.35*bruit((nn,kk),22,dx,sd+3)).clip(.35,1.9);SC=(q['SC'][0]+q['SC'][1]*bruit((nn,kk),14,dx,sd+4)*.6).clip(q['SC'][0]*.55,q['SC'][0]*1.6)
        ds_=np.hypot(X-q['som'][0],Y-q['som'][1])-q['plat'];KE*=.3+.7*(ds_/q['pro']).clip(0,1)
        if n=='douce': KE*=1-.7/(1+np.exp(-(X+.5*Y+300)/6))
        ic,jc=int((d-q['som'][1])/dx),int((q['som'][0]-a)/dx);R0=R.copy();R=B+R+(bruit((nn,kk),17,dx,sd+15,3)*q['bos']+np.random.default_rng(sd).random((nn,kk))*.3)*M*(d1/10).clip(0,1);R,A,g=erode(R,M,R*0,KE,SC,R*0+999,q['D'],dx,q['m'],q['nit'],1.,q['but'],ic,jc,sd)
        R=np.maximum(R-B,0)*M;print(n,'creuse moyen %.1f max %.1f'%((R0-R)[M].mean(),(R0-R)[M].max()));R=gf(R,.45)
        yy1,xx1=np.mgrid[0:d-c+1,0:b-a+1];R1=mc(R,[yy1/dx,xx1/dx],order=3,mode='nearest').clip(0);A1=mc(np.log(A),[yy1/dx,xx1/dx],order=1,mode='nearest');sl=np.hypot(*np.gradient(gf(H+R1,1.5)))
        raide=((sl-.62)/.4).clip(0,1)*(R1/6).clip(0,1);r=np.random.default_rng(sd+9);b1=bruit(R1.shape,7,1,sd+6,3);z=H+R1;st=2.6+.0*z;R1=R1+raide*(.38*(1-abs(b1))+.55*np.sin(2*np.pi*(z+1.6*bruit(R1.shape,26,1,sd+7,2))/6.5));R1=R1.clip(0)*(edt(mk)/6).clip(0,1)
        x,y=q['som'];X1,Y1=a+xx1,d-yy1;Z=H+R1;w=np.s_[max(0,d-y-14):d-y+15,x-a-14:x-a+15]            # le replat du sommet, contour irregulier
        if n!='douce': k=np.unravel_index(gf(Z,2)[w].argmax(),Z[w].shape);x,y=int(X1[w][k]),int(Y1[w][k])
        if n=='chalet': x,y=893,341
        if n=='douce': x,y=-507,417
        dd=np.hypot(X1-x+wx.mean()+2.2*bruit(R1.shape,18,1,sd+8,2),(Y1-y)*(1. if n!='chalet' else 1.05)+2.2*bruit(R1.shape,18,1,sd+10,2));ps=q['plat'];hs=float(np.percentile(Z[dd<ps],65));t=((dd-ps)/(5. if n!='douce' else 9.)).clip(0,1);t=t*t*(3-2*t);Z=Z*t+(1-t)*(hs+.12*bruit(R1.shape,9,1,sd+12,2));SL=(q['tal']+.35*bruit(R1.shape,12,1,sd+20,3)).clip(q['tal']*.6,q['tal']*1.5)
        if n=='douce': gg=gf(((X1>-497)&(Y1>386-.12*(X1+500))&(Y1<437-.42*(X1+497))).astype(float),2.5);SL=SL*(1-gg)+.30*gg
        ZZ=talus(Z.copy(),(edt(mk)>0)&(R1>.02),SL,900);w1=(edt(mk)/5).clip(0,1);Z=Z*(1-w1)+ZZ*w1;R1=(Z-H).clip(0);Z=H+R1;hs=float(np.median(Z[dd<ps*.7]))
        o[n+'_R']=R1.astype('f4');o[n+'_A']=A1.astype('f4');o[n+'_c']=np.array([a,b,c,d]);o[n+'_s']=np.array([x,y,hs]);print(n,'sommet',x,y,round(hs,1),'plaine',round(float(np.median(H[(R1>.05)&(R1<2)])),1),'relief max',R1.max().round(1),'g',round(g,2),round(time.time()-t0,1),'s')
        # sentier
        hp=gf(Z,2.2)[::2,::2];ok=(np.hypot(X1-165,Y1-70)<818)[::2,::2]&((drb[s]>15.6)&(edt(~bs)[s]>4.6))[::2,::2];co=np.zeros(hp.shape)
        for nm,l in C['inst'].items():
            for v in l:
                if a<v[0]<b and c<v[1]<d and v[2]>-100: i,j=int((d-v[1])/2),int((v[0]-a)/2);co[max(0,i-1):i+2,max(0,j-1):j+2]+=1.5
        lim=(M*1.);lim=mc(d1,[yy1[::2,::2]/dx,xx1[::2,::2]/dx],order=1);sr=ok&(lim<3)&q['src'](X1[::2,::2],Y1[::2,::2])&((drb[s]<24)|(edt(~bs)[s]<14))[::2,::2];src=np.flatnonzero(sr.ravel()).astype('i8');bu=((d-y)//2)*hp.shape[1]+(x-a)//2
        VI=q.get('via');p0=[]
        if VI: p0,_=chemin(hp,ok,co,2.,q['gm'],src,int(np.where(ok,np.hypot(X1[::2,::2]-VI[0],Y1[::2,::2]-VI[1]),1e9).argmin()),34.);src=np.array(p0[-1:],'i8')
        p,ct=chemin(hp,ok,co,2.,q['gm'],src,bu,{'grande':36.,'douce':14.,'chalet':34.}[n]);p=np.array(list(p0[:-1])+list(p));px,py=a+(p%hp.shape[1])*2.,d-(p//hp.shape[1])*2.;t=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(py)))];u=np.linspace(0,t[-1],int(t[-1])+1);LI={'grande':2.2,'douce':5.,'chalet':2.4}[n];px,py=g1(np.interp(u,t,px),LI,mode='nearest'),g1(np.interp(u,t,py),LI,mode='nearest');o[n+'_P']=np.stack([px,py],1).astype('f4');print('   sentier',len(u),'m cout',round(ct),'de',px[0].round(),py[0].round())
    np.savez_compressed('relief.npz',**o)
if __name__=='__main__': main(sys.argv[1:])
