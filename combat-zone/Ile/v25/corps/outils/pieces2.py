"""pieces2.py h|f [names] : the pieces of the three skins (Braise, the crocodile soldier, the hermits). All shapes are ours. Same format as pieces.py."""
import sys; s=sys.argv[1];QUI2=sys.argv[2:];sys.argv=['pieces.py',s,'__rien__']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils/pieces.py').read())
faire2=lambda n:not QUI2 or n in QUI2
RG=np.random.default_rng(11);PI=np.pi;zc=J['spine_02'][2];hanche,genou,chev=J['thigh_l'][1],J['calf_l'][1],J['foot_l'][1];taille_=J['spine_01'][1]
def onde(x,g=0): x=np.asarray(x,float);return .5*np.sin(x*2.1+g)+.3*np.sin(x*4.7+g*1.7)+.2*np.sin(x*9.3+g*.6)
def quads(nv,nu,ferme=False):
    m=nu if ferme else nu-1;return np.array([[i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j] for i in range(nv-1) for j in range(m)])
def deux(X,Y,ferme=False):
    """a closed shell between two nets (nv,nu,3): their open edges are sewn"""
    nv,nu=X.shape[:2];n=nv*nu;q=quads(nv,nu,ferme);F=[q,q[:,::-1]+n];a=np.arange(nu);b=(nv-1)*nu+a;m=nu if ferme else nu-1
    for r,sg in((a,1),(b,-1)): f=np.array([[r[j],r[j]+n,r[(j+1)%nu]+n,r[(j+1)%nu]] for j in range(m)]);F.append(f[:,::sg])
    if not ferme:
        for c,sg in((0,-1),(nu-1,1)): r=np.arange(nv)*nu+c;f=np.array([[r[i],r[i]+n,r[i+1]+n,r[i+1]] for i in range(nv-1)]);F.append(f[:,::sg])
    return np.vstack([X.reshape(-1,3),Y.reshape(-1,3)]),tri(np.vstack(F))
def norm_net(X,vers):
    u=np.gradient(X,axis=1);v=np.gradient(X,axis=0);N=n1(np.cross(u,v));return N*np.sign((N*(X-vers)).sum(-1,keepdims=True)+1e-12)
def drap(X,e,axe_pt,ferme=False): N=norm_net(X,axe_pt);return deux(X+N*e/2,X-N*e/2,ferme)
def plaq(T,fa,ft,nu,nv,ep,h0,bo=.16,rel=None):
    """a plate that follows the body: (u,v) -> angle and height; thick in the middle, thin at its rim, rel adds ridges"""
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));a,t=fa(u,v),ft(u,v);d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));e=ep*np.clip(d/bo,0,1)**.45;e=e+(rel(u,v)*np.clip(d/bo,0,1) if rel else 0);return deux(T.pt(t,a,h0+e),T.pt(t,a,h0-.002))
def WJ(P,mou=.10,suit=.55):
    """weights of what hangs from the belt: hips above, then the leg that is near, softly in the middle"""
    g=sm(P[:,0],-mou,mou);b=1-sm(P[:,1],hanche-.30*K,hanche+.02);c=(1-sm(P[:,1],genou-.16,genou+.12))*suit;W=np.zeros((len(P),len(A.OS)));i=A.OS.index;W[:,i('pelvis')]=1-b
    for x,k in(('l',g),('r',1-g)): W[:,i(f'thigh_{x}')]=b*k*(1-c);W[:,i(f'calf_{x}')]=b*k*c
    return W
def jupe(a0,a1,yh,yb,ev=(.13,.10),plis=(9,.012),nu=60,nv=26,e=.007,ferme=False,ourlet=.0,g=0,h0=.014,fente=0.):
    """cloth that falls from the belt: from the angle a0 to a1, from the height yh to yb (number or f(angle)), flaring ev (sideways, front and back)"""
    a=np.linspace(a0,a1,nu,endpoint=not ferme);v=np.linspace(0,1,nv);r0=TO.r(np.full(nu,Yt(yh)),a)+h0;X=np.zeros((nv,nu,3));yb_=yb(a) if callable(yb) else np.full(nu,float(yb));yb_=yb_+ourlet*onde(a*7,g)
    for i,t in enumerate(v):
        f=t**.8;aa=a+fente*t*np.linspace(0,1,nu)**6*-np.sign(a1);r=r0+plis[1]*onde(a*plis[0]*.33,g)*min(1,t*2.2)+plis[1]*.7*np.sin(a*plis[0]+g)*f;X[i]=np.stack([(r+ev[0]*f)*np.sin(aa),yh+(yb_-yh)*t,zc*(1-t)+(r+ev[1]*f)*np.cos(aa)],1)
    return drap(X,e,np.array([0,0,zc])*1.+np.stack([X[...,0]*0,X[...,1],X[...,2]*0],-1),ferme)
def meches(o,L,r0,W,zone,k=7,plat=.55,dur=0):
    """a lock of hair: a tube that thins at both ends"""
    m=len(L);t=np.linspace(0,1,m);r=r0*np.clip(np.sin(np.clip(t*.93+.07,0,1)*PI)**.5,.12,1)*(1-t*.35);P,F=tube(L,r,k);o.met(P,F,W(P) if callable(W) else np.repeat(W,k,0) if len(W)==m else W,zone,dur)
def lisser(C_,m,s_=.5): return courbe(C_,m)
def tresse(o,L,r0,Wf,zone,tours=3.2,dur=0):
    """three strands plaited along L"""
    L=np.asarray(L,float);m=len(L);T=n1(np.gradient(L,axis=0));u=n1(np.cross(T,[.2,.1,1.]));v=np.cross(T,u);s_=np.linspace(0,1,m)*2*PI*tours;r=r0*np.clip(1.12-np.linspace(0,1,m)*.55,.3,1)
    for k in range(3): f=s_+k*2*PI/3;P=L+(np.sin(f)*r*.85)[:,None]*u+(np.sin(2*f)*r*.42)[:,None]*v;Q,F=tube(P,r*.70,8);o.met(Q,F,Wf(Q),zone,dur)
def Wtete(y0,y1,bas='spine_03',fin_=.55):
    """head above y1, sharing with the chest below y0"""
    def f(P): t=1-sm(P[:,1],y0,y1);W=np.zeros((len(P),len(A.OS)));W[:,A.OS.index('head')]=1-t*fin_;W[:,A.OS.index(bas)]=t*fin_;return W
    return f
TH=lambda P:WT(len(P))
_cf=ch['F'] if ch['F'].shape[1]==3 else np.vstack([ch['F'][:,[0,1,2]],ch['F'][:,[0,2,3]]]);bvS=BVHTree.FromPolygons([tuple(p) for p in ch['P']],_cf.tolist())
def hors(X,m_=.012):
    """pushes what would sink into the shirt out of it"""
    Y=X.reshape(-1,3).copy()
    for i,p in enumerate(Y):
        r=bvS.find_nearest(Vector(p));q,n=np.array(r[0]),np.array(r[1])
        if n@(q-[0,q[1],zc])<0 and abs(n[1])<.7: n=-n
        d=(p-q)@n
        if d<m_: Y[i]=p+n*(m_-d)
    return Y.reshape(X.shape)
def sangle_ronde(bas_,haut_a,haut_y,h=.036,mg=.012):
    """a strap all the way round: low on the right hip, high on the left shoulder"""
    a=np.linspace(-1.35,2*PI-1.35,72);k=(1+np.cos(a-haut_a-0*a))/2;y=bas_+(haut_y-bas_)*k**.85;L=TO.pt(Yt(y),(a+PI)%(2*PI)-PI,h);L=hors(L,mg);L=g1(L,1.2,axis=0,mode='wrap');return hors(L,mg)
# ================================================== BRAISE ==================================================
def fourche(o,h=.0215): # our own mark: three slanted splinters
    for x,ro,hh in((-.026,.35,.050),(0,0,.072),(.026,-.35,.050)): B,G=boite(.013,hh,.006,.0025,2,(1,4,1),trap=.85,bombe=.002);P=TO.pose(B+[x,0,0],Yt(yc+.045*K),0,h,ro);o.met(P,G,A.rigide(len(P),{'spine_03':1.}),6,6)
def Wbuste(P): y=P[:,1];t=sm(y,J['spine_02'][1]-.03,J['spine_03'][1]+.05);q=sm(y,J['pelvis'][1]+.02,J['spine_02'][1]);W=np.zeros((len(P),len(A.OS)));W[:,A.OS.index('spine_03')]=t;W[:,A.OS.index('spine_02')]=(1-t)*q;W[:,A.OS.index('spine_01')]=(1-t)*(1-q);return W
hc,hw=yc+.335*K*.60,J['pelvis'][1]+.05
if faire2('plastron_braise'):
    o=Piece()
    if not fem: # two heavy breast plates, a spine of bone-like ridges, ribs that sweep back: one matter, no stripes
        for sg in(-1,1):
            P,F=plaq(TO,lambda u,v:sg*(.03+u*(1.18-.30*v)),lambda u,v:Yt(hc-.030*u**2-(hc-yc+.055)*v-.045*(1-u)**2*v),18,14,.017,.004,rel=lambda u,v:.003*np.exp(-((u-.42)/.30)**2-((v-.55)/.35)**2)+.0055*np.exp(-((v-.62+.42*u)/.035)**2)-.004*np.exp(-((v-.84+.25*u)/.045)**2));o.met(P,F,Wbuste(P),0,2)
            for i in range(4): y0=yc-.045-i*.062*K;P,F=plaq(TO,lambda u,v:sg*(.10+u*1.55),lambda u,v:Yt(y0-(v-.5)*.070*K*(1-.45*u)+.055*u**1.4-.020*(1-u)),20,7,.0105,.003+.0018*(3-i),rel=lambda u,v:.004*np.exp(-((v-.5)/.20)**2));o.met(P,F,Wbuste(P),0 if i<3 else 5,2)
            P,F=plaq(TO,lambda u,v:sg*(PI-.05-u*(1.05-.35*v)),lambda u,v:Yt(hc+.01-.03*u-(hc-yc+.13)*v),16,14,.014,.004,rel=lambda u,v:.007*np.exp(-((u-.45)/.25)**2-((v-.35)/.30)**2));o.met(P,F,Wbuste(P),0,2)
        for i in range(6): B,G=boite(.050-.003*i,.050*K,.018-.0012*i,.007,3,(3,3,1),bombe=.006,trap=.35);P=TO.pose(B*[1,-1,1],Yt(yc-.040-i*.047*K),0,.012);o.met(P,G,Wbuste(P),5,2)
        for i in range(8): B,G=boite(.042,.046*K,.020,.007,3,(2,3,1),bombe=.005,trap=.55);P=TO.pose(B,Yt(hc-.02-i*.052*K),PI,.013);o.met(P,G,Wbuste(P),1,4)
        P,F=plaq(TO,lambda u,v:(u-.5)*(1.62-1.50*v**1.15),lambda u,v:Yt(hc+.012-(hc-yc+.045)*v-.020*np.cos((u-.5)*PI)*(1-v)*.6),24,16,.0125,.0175,bo=.10,rel=lambda u,v:.009*np.exp(-((u-.5)/.05)**2)+.004*np.exp(-((abs(u-.5)-.27)/.03)**2));o.met(P,F,Wbuste(P),5,2)
        fourche(o,.0400)
    else: # one tall plate that ends in a point, blades that wrap the ribs like closed wings, high collar plates
        P,F=plaq(TO,lambda u,v:(u-.5)*(1.50-1.02*v**1.3),lambda u,v:Yt(hc-.012-(hc-hw-.03)*v-.030*np.cos((u-.5)*PI)*(v>.0)*v),25,24,.013,.004,bo=.12,rel=lambda u,v:.008*np.exp(-((u-.5)/.045)**2)+.0045*np.exp(-((abs(u-.5)-.20-.10*v)/.035)**2));o.met(P,F,Wbuste(P),0,2)
        for sg in(-1,1):
            for i in range(5): y0=hc-.050-i*.058*K;P,F=plaq(TO,lambda u,v:sg*(.62-.055*i+u*(1.95+.05*i)),lambda u,v:Yt(y0-(v-.5)*.076*K*(1-.55*u)-.085*u**1.2*(1-u*.35)+.012*np.sin(u*PI)),24,7,.0085,.003+.0021*(4-i),rel=lambda u,v:.0035*np.exp(-((v-.30)/.16)**2));o.met(P,F,Wbuste(P),0 if i<4 else 5,2)
        for i in range(7): B,G=boite(.034,.044*K,.015,.006,3,(2,3,1),bombe=.004,trap=.6);P=TO.pose(B,Yt(hc-.02-i*.050*K),PI,.017);o.met(P,G,Wbuste(P),1,4)
        fourche(o,.0265)
    o.fin('plastron_braise',s)
if faire2('manteau_braise'): # the coat: open in front, split in the back, burnt hem
    o=Piece();yb=(genou*.62 if fem else genou*.98)
    for sg in(-1,1): P,F=jupe(sg*.80,sg*(PI-.035),taille_-.010,lambda a:yb+.10*np.exp(-((abs(a)-.80)/.35)**2),ev=(.15,.17) if fem else (.12,.12),plis=(8,.016),nu=46,nv=30,ourlet=.020,g=sg*1.3,h0=.016,fente=.16);o.met(P,F,WJ(P),0,0)
    a=np.linspace(.72,2*PI-.72,60);a=np.where(a>PI,a-2*PI,a);a=np.r_[np.linspace(.74,PI,30),np.linspace(-PI,-.74,30)];L=TO.pt(np.full(60,Yt(taille_-.012)),a,.020);P,F=bande(L,n1((L-[0,taille_,zc])*[1,0,1]),.040*K,.006);o.met(P,F,A.rigide(len(P),{'pelvis':.8,'spine_01':.2}),1,1);o.fin('manteau_braise',s)
if faire2('cornes_f2'): # hers: they leave the temples, run back along the skull and turn up at the end
    o=Piece()
    for sg in(-1,1):
        b=CA.pt(sg*.98,.62,-.006);n=n1(b-CA.c);L=courbe([b-n*.010,b+n*.030+[0,.012,-.010],b+[sg*.052,.030,-.085],b+[sg*.058,-.010,-.165],b+[sg*.050,.000,-.225],b+[sg*.062,.055,-.262]],40);pointe(o,L,.0205,WT(40*12),0,4,k=12,strie=.10);P,F=tube(np.array([b-n*.004,b+n*.010]),[.028,.0235],14);o.met(P,F,WT(len(P)),1,2);b2=CA.pt(sg*.40,.80,-.004);n2=n1(b2-CA.c);pointe(o,courbe([b2-n2*.008,b2+n2*.022,b2+n2*.030+[sg*.006,.018,-.026]],16),.0095,WT(16*9),0,4,k=9,strie=.08)
    o.fin('cornes_f2',s)
def coiffe(o,f,h,g=26,zone=0,na=80,ne=18,h_=.0085):
    a=np.linspace(-PI,PI,na,endpoint=False);rim=f(a);L=[]
    for q in np.linspace(0,1,ne): e=rim+(PI/2-.02-rim)*q;L.append(CA.pt(a,e,.0015+h_*min(1,q*5)*h(a,q)+.0018*np.sin(a*g+e*4)*min(1,q*4)))
    P=np.concatenate(L+[L[-1].mean(0)[None]]);F=np.vstack([tri(quads(ne,na,True)),[[ne*na,(ne-1)*na+j,(ne-1)*na+(j+1)%na] for j in range(na)]]);o.met(P,F,WT(len(P)),zone,0)
rim_f=lambda a:.36-.30*sm(abs((np.asarray(a)+PI)%(2*PI)-PI),.60,1.05)-.44*sm(abs((np.asarray(a)+PI)%(2*PI)-PI),1.75,2.5)
def Wtresse(P): t=1-sm(P[:,1],J['neck_01'][1]-.10,J['neck_01'][1]+.04);W=np.zeros((len(P),len(A.OS)));W[:,A.OS.index('head')]=1-t;W[:,A.OS.index('spine_03')]=t;return W
if faire2('cheveux_braise'): # swept back, a crest on top, a long plait on the back
    o=Piece();coiffe(o,rim_f,lambda a,q:1+1.5*np.exp(-(((a+PI/2)%PI-PI/2)/.35)**2)*(q>.35))
    for i in range(9):
        for d in(-.022,.0,.022): e=.55+i*.20;aa=0 if e<PI/2 else PI;ee=e if e<PI/2 else PI-e;b=CA.pt(np.array([aa]),np.array([ee]),.002)[0]+[d,0,0];n=n1(b-CA.c);meches(o,courbe([b,b+n*.020+[d*.2,0,-.012],b+n*.022+[d*.5,-.002,-.045]],8),.0085,TH,0,k=6)
    for sg in(-1,1): # two long locks on each side of the face
        for k_,(a_,e_,dx) in enumerate(((.74,.40,0.),(.90,.30,.012),(1.04,.22,.020))): b=CA.pt(np.array([sg*a_]),np.array([e_]),.002)[0];n=n1(b-CA.c);m1=CA.pt(np.array([sg*(a_+.10)]),np.array([-.06]),.012)[0];m2=CA.pt(np.array([sg*(a_+.06)]),np.array([-.55]),.017)[0];y_=J['neck_01'][1];z_=J['neck_01'][2];meches(o,courbe([b-n*.003,b+n*.010,m1,m2,[sg*(.088+dx),y_+.000,z_+.095-.02*k_],[sg*(.100+dx),y_-.070-.012*k_,z_+.128-.03*k_]],20),.0105,Wtresse,0,k=7)
    b=CA.pt(np.array([PI]),np.array([.05]),.012)[0];L=courbe([b+[0,.02,0],b+[0,-.03,-.028],[0,J['neck_01'][1]-.05,zc-.165*K],[.012,J['spine_03'][1]+.06,zc-.198*K],[.0,J['spine_02'][1]+.02,zc-.198*K]],54);tresse(o,L,.0200,Wtresse,0,5.5);P,F=tube(L[-7:]+[0,-.006,0],[.012,.0125,.012,.0125,.012,.0125,.011],10);o.met(P,F,Wtresse(P),1,4)
    P,F=tube(L[2:5],[.021,.022,.021],12);o.met(P,F,Wtresse(P),1,4);o.fin('cheveux_braise',s)
if faire2('epaule_braise'): # hers: a great shoulder of three curved blades on the left, a small one on the right
    o=Piece()
    for x,sg,nb,ta in(('l',1,3,1.),('r',-1,2,.72)):
        a,b=J[f'upperarm_{x}'],J[f'lowerarm_{x}'];q=ch['P'][(tr(ch['W'],[f'upperarm_{x}',f'clavicle_{x}'])>.6)&(abs(ch['P'][:,0])>abs(a[0])*.80)];T=Tour(q,a-n1(b-a)*.03,b,(sg*.8,.6,0),h=.013,m=26,lisse=(2,3))
        for i in range(nb): P,F=plaq(T,lambda u,v:(u-.5)*(2.5-.35*i)*ta,lambda u,v:.030+i*.050*K+(v*.095-.030*np.cos((u-.5)*PI)*(1-v)*2)*K*ta+.030*(1-np.cos((u-.5)*PI)),18,9,.010,.017-.0045*i,rel=lambda u,v:.012*ta*np.exp(-((u-.5)/.05)**2)*(1-v)+.004*np.exp(-((v-.85)/.10)**2));o.met(P,F,A.rigide(len(P),{f'upperarm_{x}':.70+.12*i,f'clavicle_{x}':.30-.12*i}),0,2)
        if sg>0:
            for k_,lg in((-.42,.055),(.0,.085),(.42,.055)): p=T.pt(np.array([.040]),np.array([k_]),.030)[0];n=n1(p-(T.a+T.d*.04));pointe(o,courbe([p-n*.012,p+n*lg*.5,p+n*lg+[0,lg*.35,-lg*.25]],12),.0120,A.rigide(12*8,{f'upperarm_{x}':.70,f'clavicle_{x}':.30}),1,4,k=8)
    o.fin('epaule_braise',s)
if faire2('queue_braise'):
    o=Piece();y=J['pelvis'][1]+.015;b=TO.pt(np.array([Yt(y)]),np.array([np.pi]),-.004)[0];L=courbe([b+[0,0,.012],b+[0,-.04,-.100],b+[.02,-.15,-.215],b+[.11,-.26,-.300],b+[.23,-.30,-.315],b+[.34,-.23,-.300],b+[.385,-.11,-.290],b+[.35,-.01,-.290]],64);t=np.linspace(0,1,64)
    P,F=tube(L,.0235*(1-t)**.6+.0055+.0012*np.sin(t*np.pi*40)*(1-t),12);o.met(P,F,A.rigide(len(P),{'pelvis':1.}),0,5);d=n1(L[-1]-L[-4]);u=n1(np.cross(d,[1,.2,0]));v=np.cross(d,u);B,G=boite(.062,.085,.014,.006,3,(4,5,1),bombe=.003,trap=.98);o.met(L[-1]+B[:,:1]*u+(B[:,1:2]+.034)*d+(B[:,2:]-.007)*v,G,A.rigide(len(B),{'pelvis':1.}),1,4);o.fin('queue_braise',s)
# ================================================== CROCODILE ==================================================
def section(z,yc_,w,ht_,hb,n=28,p=.80): a=np.linspace(0,2*PI,n,endpoint=False);c,s_=np.cos(a),np.sin(a);return np.stack([np.sign(c)*abs(c)**p*w,yc_+np.where(s_>0,np.sign(s_)*abs(s_)**p*ht_,s_*hb),np.full(n,z)],1)
def loft(S,n): m=len(S);P=np.concatenate(S+[S[0].mean(0)[None],S[-1].mean(0)[None]]);F=np.vstack([tri(quads(m,n,True)),[[m*n,(j+1)%n,j] for j in range(n)],[[m*n+1,(m-1)*n+j,(m-1)*n+(j+1)%n] for j in range(n)]]);return P,F
def bosse(o,c,r,W,zone,dur,k=10,ax=None):
    u=np.linspace(0,PI,k);v=np.linspace(0,2*PI,k+4,endpoint=False);P=np.array([[np.sin(a)*np.cos(b),np.cos(a),np.sin(a)*np.sin(b)] for a in u for b in v])*r
    if ax is not None: P=P@ax
    o.met(P+c,tri(quads(k,k+4,True)),W(len(P)) if callable(W) else W,zone,dur)
OYy=OY[1];lx=.93 if fem else 1.;KT=OYy-1.703
if faire2('tete_croc'):
    o=Piece();n=30;zz=lambda z:.02+(z-.02)*(lx if z>.02 else 1.);G_=np.array([[-.098,1.690,.030,.030,.045],[-.080,1.698,.074,.062,.085],[-.045,1.704,.102,.086,.110],[.010,1.706,.114,.098,.098],[.060,1.705,.113,.092,.066],[.100,1.700,.100,.072,.048],[.140,1.692,.080,.052,.038],[.185,1.683,.064,.040,.032],[.235,1.675,.055,.034,.029],[.280,1.670,.054,.035,.028],[.310,1.668,.050,.037,.026],[.330,1.665,.038,.028,.020],[.341,1.662,.018,.014,.010]]);u=np.linspace(0,len(G_)-1,46);G2=np.stack([g1(np.interp(u,range(len(G_)),G_[:,i]),1.3,mode='nearest') for i in range(5)],1);w_=.90 if fem else 1.
    P,F=loft([section(zz(g[0]),g[1]+KT,g[2]*(w_ if g[0]>.1 else .97),g[3]*(.94 if fem else 1),g[4],n) for g in G2],n)
    X=abs(P[:,0]);P[:,1]+=.010*np.exp(-((X-.050)/.018)**2)*sm(P[:,2],.09,.13)*(1-sm(P[:,2],.20,.30))*(P[:,1]>1.69+KT) # two ridges down the muzzle
    o.met(P,F,WT(len(P)),0,5)
    # the lower jaw, a little open, and the throat
    Q_=np.array([[-.060,1.622,.060,.030,.036],[.000,1.622,.088,.026,.034],[.060,1.622,.090,.020,.030],[.110,1.618,.078,.015,.026],[.160,1.611,.061,.012,.023],[.215,1.603,.050,.011,.021],[.265,1.596,.046,.011,.020],[.300,1.592,.036,.010,.016],[.314,1.590,.016,.006,.008]]);u=np.linspace(0,len(Q_)-1,34);Q2=np.stack([g1(np.interp(u,range(len(Q_)),Q_[:,i]),1.2,mode='nearest') for i in range(5)],1);P,F=loft([section(zz(g[0]),g[1]+KT,g[2]*(w_ if g[0]>.1 else .97),g[3],g[4],n) for g in Q2],n);o.met(P,F,WT(len(P)),2,5)
    Pl=np.array([[x*wx,1.6235+KT-.095*(zz(z)-.02)+.004,zz(z)] for z,wx in zip(np.linspace(.02,.30,12),np.interp(np.linspace(.02,.30,12),Q_[:,0],Q_[:,2])*.80) for x in(-1,-.5,0,.5,1)]).reshape(12,5,3);Pl[:,2,1]+=.006;P,F=deux(Pl,Pl-[0,.010,0]);o.met(P,F,WT(len(P)),3,0)   # tongue and gums
    r_=np.random.default_rng(5)
    for sg in(-1,1):
        for j,z in enumerate(np.linspace(.075,.322,15)):
            wu=np.interp(z,G_[:,0],G_[:,2])*w_*.93;hb=np.interp(z,G_[:,0],G_[:,4]);yy=np.interp(z,G_[:,0],G_[:,1])+KT;lg=(.013+.013*r_.random())*(1.5 if j in(4,11) else 1);b=np.array([sg*wu,yy-hb*.50,zz(z)]);pointe(o,courbe([b+[0,.008,0],b+[sg*.002,-lg*.6,.001],b+[-sg*.002,-lg-.006,.002]],7),.0048,WT(7*6),1,4,k=6)
            if j%2==0 and z<.30: wl=np.interp(z,Q_[:,0],Q_[:,2])*w_*.94;yl=np.interp(z,Q_[:,0],Q_[:,1])+KT;lg=.011+.014*r_.random();b=np.array([sg*wl,yl+.002,zz(z+.008)]);pointe(o,courbe([b-[0,.008,0],b+[sg*.002,lg*.6,.001],b+[-sg*.001,lg+.006,.001]],7),.0046,WT(7*6),1,4,k=6)
        # eyes on their mounds: yellow globe, black slit, heavy lids
        c=np.array([sg*.068*(.95 if fem else 1),1.757+KT,.070]);d=n1(np.array([sg*.78,.10,.62]));up=np.array([0,1.,0]);la=n1(np.cross(up,d));up=np.cross(d,la);AX=np.stack([la,up,d]);bosse(o,c,np.array([.034,.030,.034]),WT,0,5,12);e=c+d*.0165;bosse(o,e,.0215,WT,4,6,12);bosse(o,e+d*.0135,np.array([.0030,.0145,.0090]),WT,3,6,10,ax=AX)
        for hh,ro in((.0145,-.35),(-.0150,.30)): t=np.linspace(-1.25,1.25,14);L=e+np.array([la*np.sin(q)*.0245+up*(hh*np.cos(q*.9)*1.12)+d*(np.cos(q)*.0235-.004) for q in t]);P,F=tube(L,.0060*np.cos(t*.95).clip(.3,1)**.5,8);o.met(P,F,WT(len(P)),0,5)
        bosse(o,np.array([sg*.018,1.700+KT,zz(.314)]),np.array([.013,.010,.015]),WT,0,5,8);bosse(o,np.array([sg*.019,1.7075+KT,zz(.318)]),np.array([.0055,.0035,.007]),WT,3,3,8)
    # neck of the beast, down into the collar
    ny=J['neck_01'][1];S_=[];
    for t in np.linspace(0,1,9): y=ny-.035+t*(1.665+KT-ny+.035);zz_=np.interp(t,[0,1],[J['neck_01'][2]-.004,.000]);a=np.linspace(0,2*PI,n,endpoint=False);S_.append(np.stack([np.cos(a)*(.096-.010*np.sin(t*PI)+.006*t)*(1-.34*sm(np.array(t),.55,1.)),np.full(n,y),zz_+np.sin(a)*(.088+.008*t)*(1-.34*sm(np.array(t),.55,1.))],1))
    P,F=loft(S_,n);W=np.zeros((len(P),len(A.OS)));t=sm(P[:,1],ny-.01,ny+.08);W[:,A.OS.index('head')]=t;W[:,A.OS.index('neck_01')]=1-t;o.met(P,F,W,0,5)
    # plates standing on skull and neck
    lig=[(.020,.020),(-.020,.024),(-.056,.026)] if not fem else [(.060,.030),(.030,.046),(-.004,.056),(-.040,.054),(-.074,.044)]
    for z,h_ in lig:
        for x in((-.026,.026) if not fem else (0,)): y=np.interp(z,G_[:,0],G_[:,1]+G_[:,3])+KT;b=np.array([x,y-.014,z]);B,G=boite(.012 if fem else .020,h_*1.6,.034,.005,2,(1,3,2),trap=.4);B=B-[0,0,.017];B[:,1]+=h_*.6;B[:,2]=B[:,2]*(1-.62*np.clip(B[:,1]/(h_*1.4),0,1))-.30*np.clip(B[:,1],0,1);o.met(b+B,G,WT(len(B)),0,5)
    o.fin('tete_croc',s)
if faire2('queue_croc'):
    o=Piece();y=J['pelvis'][1]+.010;b=TO.pt(np.array([Yt(y)]),np.array([PI]),-.045)[0];l_=.80 if fem else 1.;L=courbe([b+[0,.0,.02],b+[0,-.05,-.110],b+[.02,-.17*l_,-.235],b+[.09,-.28*l_,-.340],b+[.21,-.335*l_,-.420],b+[.35,-.31*l_,-.460],b+[.47,-.22*l_,-.460],b+[.55,-.11*l_,-.430]],60);t=np.linspace(0,1,60);r=(.078 if not fem else .066)*(1-t)**.72+.006;P,F=tube(L,r,14);o.met(P,F,A.rigide(len(P),{'pelvis':1.}),0,5);T=n1(np.gradient(L,axis=0))
    for i in range(4,57,3 if not fem else 4):
        up=n1(np.array([0,1,-.25])-T[i]*(np.array([0,1,-.25])@T[i]));la=np.cross(up,T[i]);h_=.040*(1-t[i])**.35*(1.15 if fem else 1);
        for x in((-1,1) if t[i]<.55 and not fem else (0,)): c=L[i]+up*r[i]*.86*(1 if x==0 else .90)+la*x*r[i]*.52;B,G=boite(.011,h_*1.5,.040*(1-t[i]*.5),.004,2,(1,3,2),trap=.35);B=B-[0,0,.02*(1-t[i]*.5)];B[:,1]+=h_*.45;B[:,2]=B[:,2]*(1-.70*np.clip(B[:,1]/(h_*1.2),0,1));o.met(c+B[:,:1]*la+B[:,1:2]*n1(up+la*x*.35)+B[:,2:]*T[i],G,A.rigide(len(B),{'pelvis':1.}),1,5)
    o.fin('queue_croc',s)
if faire2('dos_croc'): # the plates of the back come through the torn jacket
    o=Piece()
    for i in range(8):
        y=hc+.015-i*.052*K
        for x in(-.115,.115): h_=.036-.0018*i;B,G=boite(.012,.044,h_,.0045,2,(1,3,2),trap=.0);B[:,1]*=1-.62*np.clip(B[:,2]/h_,0,1);P=TO.pose(B,Yt(y),PI+x,.002);o.met(P,G,Wbuste(P),0,5)
    o.fin('dos_croc',s)
if faire2('veste_dechiree'): # a field jacket worn open to rags: collar turned down, skirts in strips
    o=Piece();r_=np.random.default_rng(3)
    bords=np.r_[np.linspace(.42,PI,12)];ye=hanche-.10*K
    for sg in(-1,1):
        for i in range(len(bords)-1): P,F=jupe(sg*bords[i],sg*(bords[i+1]-.02),taille_-.005,ye-.11*r_.random()-(.10 if fem else .0),ev=(.040,.045),plis=(9,.008),nu=8,nv=12,e=.005,ourlet=.012,g=i*1.7,h0=.018+.003*(i%2));o.met(P,F,WJ(P),0,0)
    a=np.linspace(-PI+.0,PI,61);L=TO.pt(np.full(61,Yt(taille_+.0)),a,.017);P,F=bande(L,n1((L-[0,taille_,zc])*[1,0,1]),.030*K,.006);o.met(P,F,A.rigide(len(P),{'spine_01':.7,'pelvis':.3}),0,0)
    for sg in(-1,1):  # the two halves of the collar and the edge of the opening
        a=np.linspace(.30,PI,22)*sg;t=np.full(22,.030)+.020*np.linspace(1,0,22);X=np.stack([NK.pt(t-.050*v,a,.014+.030*v) for v in np.linspace(0,1,6)]);P,F=drap(X,.006,NK.a);o.met(P,F,A.w(P,16),0,0)
        L=TO.pt(np.linspace(Yt(hc+.01),Yt(taille_),16),np.linspace(.30,.40,16)*sg,.014);P,F=bande(L,n1((L-[0,1.2,zc])*[1,0,1]),.040*K,.006);o.met(P,F,Wbuste(P),0,0)
    o.fin('veste_dechiree',s)
if faire2('cartouchiere'): # a bandolier from the left shoulder to the right hip, its cartridges are ours
    o=Piece();L=sangle_ronde(taille_+.045,1.62,hc+.050,.022,.018);N=n1((L-[0,1.2,zc])*[1,0,1]);k=np.clip((L[:,1]-(hc+.02))/.05,0,1)[:,None];N=n1(N*(1-k)+np.array([0,1.,0])*k);P,F=bande(L,N,.054*K,.007);o.met(P,F,A.w(P,24)*.35+Wbuste(P)*.65,1,1);T=n1(np.gradient(L,axis=0));dl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];av=(L[:,2]>zc+.05)&(L[:,1]<hc-.005);u0,u1=dl[av][0]+.02,dl[av][-1]-.015
    for u in np.arange(u0,u1,.0255): I=lambda Z:np.array([np.interp(u,dl,Z[:,q]) for q in range(3)]);p,nn,tt=I(L),n1(I(N)),n1(I(T));b=n1(np.cross(nn,tt));c=p+nn*.014;b=b*np.sign(b[1]+1e-9)*-1;P,F=tube(np.array([c-b*.030,c+b*.012,c+b*.020,c+b*.031]),[.0078,.0078,.0062,.0030],8);w=A.w(p[None],24)*.35+Wbuste(p[None])*.65;o.met(P,F,np.repeat(w,len(P),0),4,4)
    o.fin('cartouchiere',s)
if faire2('griffes'):
    o=Piece()
    for x in 'lr':
        for q in('index','middle','ring','pinky','thumb'):
            p0,p1=J[f'{q}_02_{x}'],J[f'{q}_03_{x}'];d=n1(p1-p0);e=A.B[(A.WB[:,A.OS.index(f'{q}_03_{x}')]>.5)];b=e[np.argsort((e-p1)@d)[-6:]].mean(0);m=n1(J[f'middle_01_{x}']-J[f'hand_{x}']);la=n1(J[f'index_01_{x}']-J[f'pinky_01_{x}']);do=np.cross(m,la);do=do*np.sign(do[0]*(1 if x=='l' else -1)+1e-9);pointe(o,courbe([b-d*.008+do*.003,b+d*.008+do*.003,b+d*.019-do*.003],8),.0056,A.rigide(8*7,{f'{q}_03_{x}':1.}),0,4,k=7)
    o.fin('griffes',s)
if faire2('echarpe'): # hers: a long scarf, one end thrown behind
    o=Piece();a=np.linspace(-PI,PI,61);rg=np.random.default_rng(4)
    for i in range(4): t=-.012+i*.018+.010*np.sin(a*2+i*2.1);L=NK.pt(t,a,.030+.006*np.sin(a*3+i*1.7)+.004*(i%2));P,F=bande(L,n1(L-(NK.a+t[:,None]*NK.d)),.034,.010);o.met(P,F,A.w(P,16),0,0)
    v=np.linspace(0,1,24);X=np.stack([np.stack([.045+(q-.5)*.115*(1-.25*v)+.012*np.sin(v*7),J['neck_01'][1]-.01-v*.50*K,zc-.125*K-.050*np.sin(v*2.6)-.010*np.cos(q*9+v*5)],1) for q in np.linspace(0,1,8)],1);P,F=drap(X,.007,np.array([0,1.2,zc+.2]));o.met(P,F,Wtresse(P),0,0);o.fin('echarpe',s)
# ================================================== HERMITS ==================================================
if faire2('robe'): # his: to the ankles, wide, heavy folds; hers: knee high in front, long behind, over a second skirt
    o=Piece()
    if not fem: P,F=jupe(-PI,PI,taille_+.010,lambda a:chev+.075+.0*a,ev=(.165,.165),plis=(11,.013),nu=104,nv=34,e=.009,ferme=True,ourlet=.016,g=.7,h0=.018);o.met(P,F,WJ(P,.15,.86),0,0)
    else:
        P,F=jupe(-PI,PI,taille_-.005,lambda a:chev+.10,ev=(.135,.140),plis=(12,.011),nu=96,nv=30,e=.007,ferme=True,ourlet=.012,g=.7,h0=.012);o.met(P,F,WJ(P,.15,.86),1,0)
        P,F=jupe(-PI,PI,taille_+.010,lambda a:genou-.05+.20*np.exp(-(a/.85)**2)-.14*sm(abs(a),1.8,3.0),ev=(.162,.172),plis=(9,.014),nu=96,nv=26,e=.009,ferme=True,ourlet=.022,g=2.1,h0=.022);o.met(P,F,WJ(P,.15,.86),0,0)
    o.fin('robe',s)
if faire2('manches'): # wide sleeves that hang below the wrist
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        a,b=J[f'lowerarm_{x}'],J[f'hand_{x}'];d=n1(b-a);l=np.linalg.norm(b-a);u=n1(np.cross(d,[0,0,1.]));bas_=n1(np.array([0,-1.,-.35])-d*(np.array([0,-1.,-.35])@d));co=np.cross(d,bas_);n=26;an=np.linspace(0,2*PI,n,endpoint=False);X=[]
        for t in np.linspace(0,1,14): r=.047*K+.040*min(1,t*3.2)**.6*K*.62+.020*t+.004*np.sin(an*5+t*6)*min(1,t*4);X.append(a+d*(-.05+t*(l*.98+.04))+(np.cos(an)*(r+.050*K*t**1.5*(np.cos(an)>0)*np.cos(an)))[:,None]*bas_+(np.sin(an)*r)[:,None]*co)
        X=np.stack(X);P,F=drap(X,.007,(a+b)/2,True);W=np.zeros((len(P),len(A.OS)));t=sm((P-a)@d,-.04,.05);W[:,A.OS.index(f'lowerarm_{x}')]=t;W[:,A.OS.index(f'upperarm_{x}')]=1-t;o.met(P,F,W,0,0)
    o.fin('manches',s)
if faire2('capuche_basse'): # the hood lies on his shoulders
    o=Piece();a=np.linspace(-PI,PI,64,endpoint=False);X=[]
    for q in np.linspace(0,1,12): f=q*PI*1.15;h=.030+.062*np.sin(f)*(1+.5*np.cos(a/2)**0*(abs(a)>1.6)*sm(abs(a),1.4,2.6));t=.050-.115*q-.030*np.cos(a)*.6+.016*np.sin(a*5+q*4)*np.sin(f);X.append(NK.pt(t,a,h+.008*np.sin(a*7+q*3)*np.sin(f)))
    X=np.stack(X);P,F=drap(X,.010,NK.a+[0,.02,0],True);W=A.w(P,16);W2=A.rigide(len(P),{'spine_03':.8,'neck_01':.2});o.met(P,F,W*.35+W2*.65,0,0)
    v=np.linspace(0,1,14);X=np.stack([np.stack([np.sin(q)*.150*K*np.cos(v*1.25)**.6,J['neck_01'][1]+.010-v*.215*K,zc-.115*K-.060*np.sin(v*PI)**.8*np.cos(q)],1) for q in np.linspace(-1.35,1.35,20)],1);P,F=drap(X,.012,np.array([0,1.35*K,zc+.1]));o.met(P,F,A.rigide(len(P),{'spine_03':1.}),0,0);o.fin('capuche_basse',s)
if faire2('capuche_haute'): # hers is up: the face stays free, the skull is under the cloth
    o=Piece();na=60;a=np.linspace(-PI,PI,na,endpoint=False);aa=abs((a+PI)%(2*PI)-PI);rim=.50-.80*sm(aa,.55,1.10)-.52*sm(aa,1.15,1.9);X=[]
    for q in np.linspace(0,1,18): e=rim+(PI/2-.02-rim)*q;X.append(CA.pt(a,e,.017+.010*np.sin(min(1,q*3)*PI/2)+.034*sm(aa,1.3,2.7)*(1-q)**.7+.0035*np.sin(a*9+q*5)))
    X=np.stack(X);P,F=drap(X,.008,CA.c,True);o.met(P,F,WT(len(P)),0,0);L=np.stack([CA.pt(np.array([q]),np.array([float(np.interp(abs(q),aa[na//2:],rim[na//2:]))]),.024)[0] for q in np.linspace(-1.75,1.75,40)]);P,F=tube(L,.0085,8);o.met(P,F,WT(len(P)),0,0)
    X=[]
    for q in np.linspace(0,1,9): t=.118-.175*q-.030*np.cos(a);X.append(NK.pt(t,a,.030+.052*q**1.2+.010*np.sin(a*6+q*3)*q+.026*sm(aa,1.3,2.6)*(1-q)))
    X=hors(np.stack(X),.016);P,F=drap(X,.009,NK.a,True);W=A.w(P,16);t=sm(P[:,1],J['neck_01'][1]+.03,J['neck_01'][1]+.12)[:,None];o.met(P,F,W*(1-t)+WT(len(P))*t,0,0);o.fin('capuche_haute',s)
if faire2('chale'): # a crossed shawl with a fringe
    o=Piece();r_=np.random.default_rng(8);a=np.linspace(-PI,PI,90,endpoint=False);aa=abs(a);X=[]
    long_=.215*K+.15*K*sm(aa,2.2,3.1)+.11*K*np.exp(-((a-.25)/.45)**2)-.03*K*np.exp(-((aa-1.57)/.45)**2)
    n0=NK.pt(np.full(90,.004),a,.022);co=TO.pt(np.full(90,Yt(hc-.01)),a,.030);epm=J['upperarm_l'][1]+.050
    for q in np.linspace(0,1,20):
        if q<.45: u=q/.45;p=n0*(1-u)+co*u;p[:,1]=n0[:,1]*(1-u)**1.0+(co[:,1]*(1-sm(aa,.9,1.4)*(1-sm(aa,1.75,2.25)))+epm*sm(aa,.9,1.4)*(1-sm(aa,1.75,2.25)))*u+.030*np.sin(u*PI)
        else: u=(q-.45)/.55;y=(hc-.01)*(1-sm(aa,.9,1.4)*(1-sm(aa,1.75,2.25)))+epm*sm(aa,.9,1.4)*(1-sm(aa,1.75,2.25))-long_*u;p=TO.pt(Yt(np.minimum(y,hc)),a,.030+.014*u+.006*np.sin(a*10+q*4)*u);p[:,1]=y
        X.append(p)
    X=hors(np.stack(X),.013);X=g1(np.concatenate([X[:,-6:],X,X[:,:6]],1),1.1,axis=1)[:,6:-6];X=hors(g1(X,1.0,axis=0,mode='nearest'),.013);P,F=drap(X,.009,np.array([0,1.1,zc]),True);o.met(P,F,A.w(P,24)*.6+Wbuste(P)*.4,0,0)
    for j in range(0,90,1): p=X[-1,j];d=np.array([r_.uniform(-.005,.005),-.036-.012*r_.random(),0]);P,F=tube(np.array([p+[0,.004,0],p+d*.5,p+d]),[.0026,.0024,.0012],4);w=A.w(p[None],24)*.6+Wbuste(p[None])*.4;o.met(P,F,np.repeat(w,len(P),0),1,0)
    o.fin('chale',s)
if faire2('corde'):
    o=Piece();a=np.linspace(0,2*PI,150);y=taille_+.004
    for k in range(3): f=a*17+k*2*PI/3;t=Yt(y)+.0065*np.sin(f)+.006*np.sin(a);L=TO.pt(t,(a+PI)%(2*PI)-PI,.034+.0065*np.cos(f));P,F=tube(L,.0068,6);o.met(P,F,A.rigide(len(P),{'pelvis':.75,'spine_01':.25}),0,1)
    b=TO.pt(np.array([Yt(y)]),np.array([.22]),.044)[0];bosse(o,b,np.array([.024,.020,.018]),lambda n:A.rigide(n,{'pelvis':1.}),0,1,8)
    for dx,l in((-.012,.40),(.020,.31)):
        Lp=courbe([b,b+[dx*.6,-.08,.012],b+[dx*1.5,-l*.6*K,.040],b+[dx*2,-l*K,.050]],36);v=np.linspace(0,1,36)
        for k in range(2): f=v*34+k*PI;P,F=tube(Lp+np.stack([np.cos(f),v*0,np.sin(f)],1)*.0052,.0062,6);o.met(P,F,WJ(P),0,1)
        bosse(o,Lp[-4],np.array([.013,.016,.013]),lambda n,p=Lp[-4]:np.repeat(WJ(p[None]),n,0),0,1,8)
        for q in range(7): an=q*.9;P,F=tube(np.array([Lp[-1],Lp[-1]+[.006*np.cos(an),-.025,.006*np.sin(an)],Lp[-1]+[.011*np.cos(an),-.052,.011*np.sin(an)]]),[.0030,.0030,.0012],4);o.met(P,F,WJ(P),0,1)
    o.fin('corde',s)
if faire2('barbe'): # long, in locks, down to the middle of the chest
    o=Piece();r_=np.random.default_rng(6);W=Wtete(J['spine_03'][1]+.06,J['neck_01'][1]+.02,'spine_03',.50);men=np.array([0,OY[1]-.100,OY[2]-.012]);bas=np.array([0,J['spine_03'][1]+.105,TO.pt(np.array([Yt(J['spine_03'][1]+.10)]),AF,.052)[0][2]])
    def dep(u): # along the jaw, from one ear to the other
        p=np.array([np.sin(u*1.42)*.078,OY[1]-.098+.058*abs(u)**2.2,OY[2]-.080+np.cos(u*1.42)*.066]);q,nn=peau(p,.002);return q,nn
    for c,(nb,lar,ep,rr) in enumerate(((21,1.0,.0,.0112),(19,.88,.011,.0108),(16,.70,.021,.0102),(10,.45,.029,.0098))):
        for i in range(nb):
            u=(i/(nb-1)*2-1)*lar;p,nn=dep(u);l=1-.62*abs(u)**1.5-.05*r_.random();fin_=np.array([bas[0]+u*.085+.012*r_.normal(),men[1]+(bas[1]-men[1])*l,men[2]+(bas[2]-men[2])*l+ep+.004]);m1=p*.62+fin_*.38+nn*.022+[u*.018,0,.012];m2=p*.26+fin_*.74+[u*.022+.012*np.sin(i*2.3),0,.016];meches(o,courbe([p-nn*.006,p+nn*.010,m1,m2,fin_+[.006*np.sin(i),0,0],fin_+[-u*.030,-.030,.004]],22),rr,W,0,k=7)
    for sg in(-1,1): # moustache
        for k in range(7): p,nn=peau(np.array([sg*(.002+.0035*k),OY[1]-.049-.0025*k,OY[2]+.030]),.003);meches(o,courbe([p-nn*.003,p+nn*.004+[sg*.018,-.008-.002*k,-.002],p+[sg*.036,-.028-.004*k,-.012],p+[sg*(.046+.003*k),-.075-.010*k,-.010]],14),.0058,TH,0,k=6)
        pass
    o.fin('barbe',s)
if faire2('cheveux_ermite'): # bald on top, long at the sides and back, on the shoulders
    o=Piece();r_=np.random.default_rng(9)
    coiffe(o,lambda a:.60-.62*sm(abs((np.asarray(a)+PI)%(2*PI)-PI),1.15,1.45)-.30*sm(abs((np.asarray(a)+PI)%(2*PI)-PI),1.7,2.4)+.0,lambda a,q:1.*(q<.62)*(abs((a+PI)%(2*PI)-PI)>1.2),h_=.007)
    for c in range(2):
        for a0 in np.r_[np.linspace(1.28,2*PI-1.28,44 if c==0 else 36)]:
            a_=(a0+PI)%(2*PI)-PI;q=abs(a_);e=.62-.22*sm(q,1.3,2.0)-.05*c+.06*r_.random();b=CA.pt(np.array([a_]),np.array([e]),.002)[0];n=n1(b-CA.c);m=CA.pt(np.array([a_]),np.array([e-.55]),.014+.006*c)[0];z=J['neck_01'][1]-.030-.055*r_.random()-.03*sm(q,2.0,3.0);f=np.array([np.sin(a_)*.118,z,zc*0+J['neck_01'][2]+np.cos(a_)*.112]);meches(o,courbe([b-n*.004,b+n*.008,m,(m+f)/2+n1((f-CA.c)*[1,0,1])*.014,f,f+n1((f-CA.c)*[1,0,1])*.014-[0,.022,0]],18),.0100,Wtresse,0,k=6)
    def cote(a0,e0,a1,e1,m=9,h=.006): # a lock that follows the skull from the parting to the side
        d=lambda a,e:np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]);u,v=d(a0,e0),d(a1,e1);w=np.arccos(np.clip(u@v,-1,1));T=np.array([(np.sin((1-t)*w)*u+np.sin(t*w)*v)/np.sin(w) for t in np.linspace(0,1,m)]);return CA.pt(np.arctan2(T[:,0],T[:,2]),np.arcsin(np.clip(T[:,1],-1,1)),h*np.sin(np.linspace(.12,1,m)*PI*.62))
    for sg in(-1,1):
        for i in range(15):
            q=i/14;e0=.57+q*1.75;back=e0>PI/2;L=cote(sg*(PI-.03) if back else sg*.03,PI-e0 if back else e0,sg*(1.22+.95*q),.16-.05*q+.05*r_.random(),h=.0075+.003*r_.random());meches(o,lisser(L,16),.0118,TH,0,k=6)
    o.fin('cheveux_ermite',s)
if faire2('tresse_ermite'): # hers: a long grey plait over the left shoulder, locks at the temples
    o=Piece();b=np.array([.062,J['neck_01'][1]+.045,J['neck_01'][2]+.040]);L=courbe([b,b+[.020,-.035,.050],[.090,J['neck_01'][1]-.075,TO.pt(np.array([Yt(hc)]),np.array([.55]),.050)[0][2]+.012],[.088,yc-.01,TO.pt(np.array([Yt(yc)]),np.array([.50]),.056)[0][2]],[.078,J['spine_02'][1]+.005,TO.pt(np.array([Yt(J['spine_02'][1])]),np.array([.45]),.052)[0][2]]],58);L[12:]=hors(L,.046)[12:];L=g1(L,1.6,axis=0,mode='nearest');tresse(o,L,.0190,Wtresse,0,6.);P,F=tube(L[-6:-2],[.0145,.016,.016,.0145],10);o.met(P,F,Wtresse(P),1,1)
    for k in range(5): e=L[-2]+[.004*np.sin(k*1.4),0,.004*np.cos(k*1.4)];meches(o,courbe([e,e+[.006*np.sin(k*1.3),-.030,.004*np.cos(k)],e+[.010*np.sin(k*1.3),-.062,.0]],8),.0065,Wtresse,0,k=6)
    for sg in(-1,1):
        for k in range(4): p=CA.pt(np.array([sg*(.42+.16*k)]),np.array([.62-.13*k]),.003)[0];n=n1(p-CA.c);meches(o,courbe([p-n*.003,p+n*.006+[sg*.010,-.030,0],p+n*.005+[sg*.014,-.085+.012*k,-.006]],10),.0085,TH,0,k=6)
    o.fin('tresse_ermite',s)
if faire2('baton'): # on the back, from the right hip to above the left shoulder
    o=Piece();r_=np.random.default_rng(12);D3=lambda n:A.rigide(n,{'spine_03':.8,'spine_02':.2});dz=zc-(.205 if not fem else .185)*K;haut_=np.array([.30*K,1.995*K,dz+.01]);bas_=np.array([-.27*K,.62*K,dz-.02]);v=np.linspace(0,1,44);L=bas_+(haut_-bas_)*v[:,None]+np.stack([.010*onde(v*9,1.),v*0,.008*onde(v*8,3.)],1);r=.0155+.0035*onde(v*16,2.)+.004*(v>.86);d=n1(haut_-bas_);la=n1(np.cross(d,[0,0,1.]))
    if not fem: # a fork at the top; a little brass bell and a strip of cloth hang from it
        P,F=tube(L,r,10);o.met(P,F,D3(len(P)),0,4)
        for sg_,lg in((1,.125),(-1,.085)): P,F=tube(courbe([L[-1]-d*.03,L[-1]+d*.020+la*sg_*.016,L[-1]+d*lg*.6+la*sg_*.050,L[-1]+d*lg+la*sg_*.058],14),np.linspace(.0145,.0065,14),8);o.met(P,F,D3(len(P)),0,4)
        c=L[-1]+d*.055+la*.050;P,F=tube(np.array([c,c+[0,-.030,0],c+[0,-.055,0]]),.0018,5);o.met(P,F,D3(len(P)),1,1);P,F=tube(np.array([c+[0,-.052,0],c+[0,-.058,0],c+[0,-.075,0],c+[0,-.092,0],c+[0,-.096,0]]),[.006,.013,.017,.022,.0245],12);o.met(P,F,D3(len(P)),4,4)
        v=np.linspace(0,1,14);e=L[int(.93*43)];X=np.stack([np.stack([e[0]-.020-.030*v+(q-.5)*.030*(1-.3*v),e[1]-.02-.19*v,e[2]-.022-.012*np.sin(v*6)+.004*q],1) for q in np.linspace(0,1,5)],1);P,F=drap(X,.004,e+np.array([0,-.1,.3]));o.met(P,F,D3(len(P)),2,0)
    else: # a crook, and a small lantern hanging from it
        t=np.linspace(0,PI*1.25,26);Cx=L[-1]+la*-.085;K_=np.stack([Cx+la*.085*np.cos(q)+d*.110*np.sin(q) for q in t]);P,F=tube(np.vstack([L,K_[1:]]),np.r_[r,np.linspace(.0165,.0095,25)],10);o.met(P,F,D3(len(P)),0,4);c=K_[17]+[0,-.105,0]
        P,F=tube(np.array([K_[17],K_[17]+[.002,-.03,0],c+[0,.045,0]]),.0024,5);o.met(P,F,D3(len(P)),4,4)
        for y,rr,hh in((.040,.034,.012),(-.040,.034,.012)): B,G=boite(rr*2,hh,rr*2,.004,2,(2,1,2));o.met(c+B+[0,y,-rr],G,D3(len(B)),4,4)
        for i in(-1,1):
            for j in(-1,1): P,F=tube(np.array([c+[i*.027,-.036,j*.027],c+[i*.027,.036,j*.027]]),.0030,5);o.met(P,F,D3(len(P)),4,4)
        bosse(o,c,np.array([.020,.028,.020]),D3,6,6,9)
    for k in(.30,.52): c=L[int(k*43)];P,F=tube(np.stack([c+d*.010*np.sin(q*2)+la*.026*np.cos(q)+np.array([0,0,1.])*.026*np.sin(q) for q in np.linspace(0,2*PI*2,30)]),.0052,5);o.met(P,F,D3(len(P)),1,1)
    Ls=sangle_ronde(taille_+.055,1.62,hc+.045,.030 if not fem else .046,.014 if not fem else .027);P,F=bande(Ls,n1((Ls-[0,1.2,zc])*[1,0,1]),.030*K,.006);o.met(P,F,Wbuste(P),1,1);o.fin('baton',s)
if faire2('besaces'): # on the belt: his bed roll and gourd, her bundles of herbs and pouch
    o=Piece();P1=lambda n:A.rigide(n,{'pelvis':.8,'spine_01':.2});y=taille_-.02
    if not fem:
        c=np.array([0,y+.035,zc-.225*K]);x=np.linspace(-.21,.21,20);P,F=tube(np.stack([x,c[1]+x*0,c[2]+.010*np.cos(x*8)],1),.066+.0025*np.sin(np.arange(20)*1.9),14);o.met(P,F,P1(len(P)),1,0)
        for k in range(3): t=np.linspace(0,4*PI,34);rr=.060-.016*k-.006*t/(4*PI);[o.met(*(lambda PF:(PF[0],PF[1]))(tube(np.stack([np.full(34,sg*.213),c[1]+rr*np.sin(t),c[2]+.0+rr*np.cos(t)],1),.0050,5)),P1(34*5),0,0) for sg in(-1,1)] if k==0 else None
        for q in(-.12,.12): t=np.linspace(0,2*PI,26);P,F=bande(np.stack([np.full(26,q),c[1]+.069*np.sin(t),c[2]+.069*np.cos(t)],1),np.stack([t*0,np.sin(t),np.cos(t)],1),.022,.005);o.met(P,F,P1(len(P)),2,1)
        b=TO.pt(np.array([Yt(y-.07)]),np.array([-1.25]),.075)[0];bosse(o,b+[0,-.035,0],np.array([.048,.052,.044]),P1,3,4,12);bosse(o,b+[0,.030,0],np.array([.028,.030,.026]),P1,3,4,10);P,F=tube(np.array([b+[0,.05,0],b+[0,.075,0]]),[.011,.012],8);o.met(P,F,P1(len(P)),2,1)
    else:
        r_=np.random.default_rng(2)
        for a0,zn in((-.95,4),(-1.45,5),(1.55,4)):
            b=TO.pt(np.array([Yt(y-.005)]),np.array([a0]),.050)[0]
            for k in range(11): d=np.array([r_.normal()*.022,-.13-.05*r_.random(),r_.normal()*.022]);P,F=tube(np.array([b+[0,.028,0],b,b+d*.6,b+d]),[.0035,.0042,.0034,.0062],5);o.met(P,F,P1(len(P)),zn,0)
            t=np.linspace(0,2*PI*2,24);P,F=tube(np.stack([b[0]+.017*np.cos(t),b[1]+.002+.006*t/12,b[2]+.017*np.sin(t)],1),.0036,5);o.met(P,F,P1(len(P)),2,1)
        poche(o,TO,Yt(y-.045),.95,.040,.105,.125,.050,P1,zone=3,rabat=.42,bombe=.012,sangle=False)
    o.fin('besaces',s)
