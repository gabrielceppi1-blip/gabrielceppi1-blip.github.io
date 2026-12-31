# neuf_tf.py (29 dec.) : les batiments neufs de TOLE-FROIDE avec le kit du chef (batir). Trois couleurs : brique, pierre creme, vert d'eau (tole et fer). Execute par bat31.py (ne pas lancer seul).
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA,re as _re
PIB,PIR,_tri,_bo,PEI=FA.PIERRE,FA.ROUGE_B,FA._tri,FA._bo,FA.PEINT;ENT,SAU,PLF='ind_im_enduit','ind_im_sauge','ind_im_plafond';VE='ind_verre_wire glass';ZIN,FER,SG3='ind_tf_zinc','ind_tf_fer','ind_signes_tf3';mur=mur6;EPN=.30
MATS31[ZIN]=dict(couleur='tf_zinc_col.webp',relief='tf_zinc_nor.webp',rugosite_metal='tf_peint_arm.webp',rugosite=.8,metal=0.,verre=False);MATS31[FER]=dict(couleur='tf_fer_col.webp',relief='tf_peint_nor.webp',rugosite_metal='tf_peint_arm.webp',rugosite=.8,metal=0.,verre=False);MATS31[SG3]=dict(couleur='tf_lettres_col.webp',rugosite=.9,metal=0.,verre=False);MATS31.update(FA.MATN)
CAR='ind_tf_carreaux';MATS31[CAR]=dict(couleur='tf_carreaux_col.webp',relief='tf_carreaux_nor.webp',rugosite_metal='tf_peint_arm.webp',rugosite=.55,metal=0.,verre=False);COTE.update({CAR:2.8,ZIN:2.,FER:1.5,SG3:1.});base.SANS=tuple(base.SANS)+(SG3,)
PAL=np.array(json.loads(_re.sub(r'(?<![\d])\.','0.',_re.search(r'PAL=(\[\[.*?\]\])',open(D+'donnees/applique.py').read()).group(1))));_c=np.array([92,138,125])/255.;VB=int(np.argmin(np.abs(PAL-((_c+.055)/1.055)**2.4).sum(1)));WB,CB=FA.T_BLANC,FA.T_CREME
if not hasattr(R,'a'): R.a=lambda s,x,y,z:R(s.p(x,y,z),s.x,s.y,s.z)
repere=FA.repere;rc=lambda a,b,c,d:[(a,c),(b,c),(b,d),(a,d)];sols=lambda x,y,z,a=0:(lambda c,s:R((x,y,z),(c,s,0),(-s,c,0)))(math.cos(math.radians(a)),math.sin(math.radians(a)))
_co=base.couleurs;PROPRE={PIB:(.4,.25),PIR:(.4,.25),ENT:(.15,.1),SAU:(.15,.1),PLF:(.1,.1),ZIN:(.5,.4),CAR:(.1,.1),FER:(.5,.3)}      # plus de coulures sur nos murs
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*(.25 if q[1]==PLF else .55 if q[1] in(ENT,SAU) else .72)
    return K,C
base.couleurs=_coul
def bx(B,r,a,b,c,d,e,f_,m,f="xXyYzZ",t=0,m_=False): B.boite(r,a,b,c,d,e,f_,m,f,t);m_ and B.bloc(r,a,b,c,d,e,f_)
def b3(B,a,b,c,d,e,f_,m,f="xXyYZ",t=0,m_=True): bx(B,SOL,a,b,c,d,e,f_,m,f,t,m_)
def offset(Q,d):
    n=len(Q);o=[]
    for i in range(n):
        a,b,c=(np.array(Q[(i+k)%n],float) for k in(-1,0,1));u=(b-a)/np.linalg.norm(b-a);v=(c-b)/np.linalg.norm(c-b);n1,n2=np.array([u[1],-u[0]]),np.array([v[1],-v[0]]);m=(n1+n2)/(1+n1@n2);o.append(tuple(b+m*d))
    return o
_sf=open(D+'donnees/formes_sf.txt',encoding='utf8').read();_pr=open(D+'donnees/formes_pr.txt',encoding='utf8').read()
S_BR={**FA.STYLES['rouge'],'bandeau':(),'bois':WB,'linteau':'arc','carreaux':2,'corniche':PIB,'chaine':True};S_PI={**FA.STYLES['pierre'],'bandeau':(),'bois':VB,'linteau':'cle','carreaux':2,'corniche':PIB,'chaine':True};S_BL=S_PI;ARD=ZIN
def _prend(t,noms):
    for k in noms: d='def '+k+'('+t.split('\ndef '+k+'(')[1].split('\ndef ')[0].split('\n#')[0].split('\n_murs4=')[0];exec(d.replace("'ind_vt_toit'",'ZIN').replace('-EP-','-EPN-').replace('-EP+','-EPN+').replace('B.color','B.color'),globals())
_prend(_sf,('fen2','toit_p','chem','lanterneau','bords'));_prend(_pr,('oculus','arcade','porte','fac2'))
def F3(B,r,P,m,n,t=0):
    """a flat face of the frame r, turned towards n (also in the frame)"""
    A=[np.array(p,float) for p in P];B.face(r,P if np.cross(A[1]-A[0],A[2]-A[0])@np.array(n,float)>0 else P[::-1],m,t)
def sg3(B,r,k,x,y,w,h=None,dz=.02,part=None):
    a,b,cw,ch=dict(nomg=(0,0,1024,160),tole=(0,160,512,192),froide=(512,160,512,192),h7=(0,352,512,128),h12=(512,352,512,128),bureaux=(0,480,512,128),glaciere=(512,480,512,128),quai=(0,608,512,128))[k];h=h or w*ch/cw
    if B.loin and w*h<3.5: return
    u0,u1,v0,v1=(a+1)/1024,(a+cw-1)/1024,(b+1)/768,(b+ch-1)/768
    if part: u0,u1=u0+(u1-u0)*part[0],u0+(u1-u0)*part[1]
    B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SG3,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def panneau(B,r,k,x,y,w): B.loin or _bo(B,r,x-w/2-.05,x+w/2+.05,y-w/8-.05,y+w/8+.05,-.02,.08,FER,'xXyYzZ');sg3(B,r,k,x,y,w,dz=.095)
def baie(B,r,q,arc,m,mi,ep,nx,ny,num,ouv=0.):
    """a tall iron window with a curved head, seen from both sides. ouv: height left open at the bottom (one shoots through)"""
    a0,a1,b0,b1=q;c=(a0+a1)/2;h=(a1-a0)/2
    if B.loin: FA.vitre(B,r,a0,a1,b0,b1-arc*.4,.02,num);return
    n=8 if B.pres else 5;W=[math.pi*i/n for i in range(n+1)];E=lambda w,o=0.:(c-(h+o)*math.cos(w),b1-arc+(arc+o)*math.sin(w));z=-ep*.55;top=lambda x:b1-arc+arc*math.sqrt(max(0,1-((x-c)/h)**2))
    for i in range(n):
        A,C=E(W[i]),E(W[i+1]);F3(B,r,[(*A,0),(*C,0),(C[0],b1,0),(A[0],b1,0)],m,(0,0,1));k=((A[0]+C[0])/2-c,(A[1]+C[1])/2-b1+arc*.99,0);F3(B,r,[(*A,0),(*C,0),(*C,-ep),(*A,-ep)],PIB,(-k[0],-k[1]-.01,0))
        if B.pres: F3(B,r,[(*A,-ep),(*C,-ep),(C[0],b1,-ep),(A[0],b1,-ep)],mi or m,(0,0,-1))
        G,H=E(W[i],.24),E(W[i+1],.24);F3(B,r,[(*A,.07),(*C,.07),(*H,.07),(*G,.07)],PIB,(0,0,1));B.pres and F3(B,r,[(*G,.07),(*H,.07),(*H,-.02),(*G,-.02)],PIB,k)
        if B.pres:
            y=b0+ouv;B.face(r,[(A[0],y,z),(C[0],y,z),(*C[:2],z),(*A[:2],z)],VE)
    _bo(B,r,c-.13,c+.13,b1-.06,b1+.36,.0,.12,PIB,'xXyYZ');_bo(B,r,a0-.14,a1+.14,b0-.15,b0,-.03,.11,PIB,'xXyYZ');[_bo(B,r,*((x-.24,x) if s<0 else (x,x+.24)),b1-arc-.32,b1-arc,-.02,.09,PIB,'xXyZ') for x,s in((a0,-1),(a1,1))]
    if not B.pres: FA.vitre(B,r,a0,a1,b0,b1,z,num)
    kx=nx if B.pres else 2;ky=ny if B.pres else 2;f='xXzZ' if B.pres else 'xXZ';g='yYzZ' if B.pres else 'yYZ'
    for i in range(kx+1): x=a0+(a1-a0)*i/kx;x=min(max(x,a0+.035),a1-.035);gros=i in(0,kx) or(kx>3 and i==kx//2);_bo(B,r,x-(.035 if gros else .016),x+(.035 if gros else .016),b0,top(x),z-.03,z+.04,FER,f)
    for j in range(ky): y=b0+(b1-arc-b0)*j/max(1,ky-1);y+=.03 if j==0 else 0;gros=j in(0,ky-1);_bo(B,r,a0,a1,y-(.035 if gros else .016),y+(.035 if gros else .016),z-.03,z+.04,FER,g)
    B.bloc(r,a0,a1,b0+ouv,b1,z-.03,z+.03,'zZ')
def travees(L,n,w,b0,b1,D,coupe=(),mini=1.2,m=.45,sans=()):
    """regular windows, one a bay; above a door they start higher, under a high door they stop lower"""
    o=[];p=L/n
    for i in range(n):
        x=(i+.5)*p;a,c=x-w/2,x+w/2
        if any(a<v and c>u for u,v in sans): continue
        lo,hi=b0,b1;X=[d for d in D if a<d[1]+m and c>d[0]-m]
        for d in X:
            if d[2]<1.: lo=max(lo,d[3]+.85)
            else: hi=min(hi,d[2]-.75)
        for u,v,y0,y1 in coupe:
            if u<x<v and lo<y0: y1<hi and o.append((a,c,y1,hi,i));hi=min(hi,y0)
        if hi-lo>mini: o.append((a,c,lo,hi,i))
    return o
def plein(B,r,L,z0,zt,ep,T):
    """what stops people: the wall in strips between ALL the holes of a column (mur6 keeps only one: a window above a door closed the door)"""
    X=sorted({0.,L,*[v for h in T for v in h[:2]]})
    for a,b in zip(X,X[1:]):
        y=z0
        for y0,y1 in sorted((h[2],h[3]) for h in T if h[0]<(a+b)/2<h[1])+[(zt,zt)]:
            if y0-y>.02 and b-a>.01: B.bloc(r,a,b,y,y0,-ep,0.,'xXyYzZ')
            y=max(y,y1)
def mur_h(B,p,q,z0,zt,m,mi,D,F,g,pil,mp,arc=.55,ep=EPN,ouv=(),nx=4,haut_p=None,st=S_BR):
    """a hall wall: tall windows, brick piers with stone feet and heads, stone base; doors kept"""
    r,L=repere(p,q)
    if B.loin:
        B.nappe(r,0,L,z0-1.1,zt,m,0);[baie(B,r,f[:4],arc,m,mi,ep,1,1,(f[4]+g*3,1)) for f in F];[B.face(r,[(o[0],o[2],.02),(o[1],o[2],.02),(o[1],o[3],.02),(o[0],o[3],.02)],PEI,VB) for o in D];return r
    H_=sorted([f[:4] for f in F]+list(D));mur6(B,p,q,z0,zt,ep,m,mi,0,0,trous=H_,bute=False);plein(B,r,L,z0,zt,ep,H_);_bo(B,r,-.05,L+.05,z0-1.1,z0-.02,-.05,.06,PIB,'xXYZ');B.bloc(r,0,L,z0-1.1,z0,-ep,.05);x0=0.
    for o in sorted(o for o in D if o[2]<z0+.3)+[(L,L)]:
        u=o[0]-(.3 if o[0]<L else 0);a,b=x0-(.05 if x0==0 else 0),u+(.05 if o[0]==L else 0);u-x0>.1 and (_bo(B,r,a,b,z0-.02,z0+.72,-.02,.07,PIB,'xXZ'),_bo(B,r,a,b,z0+.72,z0+.82,-.02,.12,PIB,'xXyYZ'));x0=o[1]+.3
    for f in F: baie(B,r,f[:4],arc if f[3]-f[2]>1.4 else .3,m,mi,ep,nx,max(3,round((f[3]-f[2])/.62)),(f[4]+g*3,1),1.05 if any(abs((f[0]+f[1])/2-u)<1.2 for u in ouv) and f[2]<1.5 else 0.)
    [porte(B,r,o,st,zt,0,g) for o in D];h=haut_p or zt-.3
    for u in pil:
        if any(u+.36>o[0]-.34 and u-.36<o[1]+.34 for o in D): continue
        _bo(B,r,u-.30,u+.30,z0-.9,h,-.02,.18,mp,'xXYZ');_bo(B,r,u-.36,u+.36,z0-.9,z0+.95,-.02,.24,PIB,'xXYZ');_bo(B,r,u-.37,u+.37,h-.36,h-.04,-.02,.27,PIB,'xXyYZ')
    return r
def marquise(B,r,x0,x1,y,prof=2.4,h=.5,lampes=True):
    """an iron canopy: sea green tin and glass by turns, curved brackets, a cut border hanging in front"""
    L=x1-x0;n=max(1,round(L/1.55));nz=np.array(r.z)*.3+np.array([0,0,1.]);G=lambda u,f,d=0.:tuple(r.p(u,y+h*(1-f)+d,prof*f+.02))
    B.bute([np.array(G(x0,0)),np.array(G(x1,0)),np.array(G(x1,1)),np.array(G(x0,1))]);B.bute([np.array(G(x0,1,-.05)),np.array(G(x1,1,-.05)),np.array(G(x1,0,-.05)),np.array(G(x0,0,-.05))])
    if B.loin: _tri(B,[G(x0,1),G(x1,1),G(x1,0),G(x0,0)],ZIN,0,nz);return
    for i in range(n):
        a,b=x0+L*i/n,x0+L*(i+1)/n;P=[G(a,1),G(b,1),G(b,0),G(a,0)]
        if i%2 and i<n-1: _tri(B,P,VE,0,nz)
        else: _tri(B,P,ZIN,0,nz);_tri(B,[G(a,1,-.06),G(b,1,-.06),G(b,0,-.06),G(a,0,-.06)],PLF,0,-nz)
        if B.pres or i%2==0: B.barre(np.array(G(a,0,.0)),np.array(G(a,1,.0)),(0,0,1),.05,.09,FER,0,False)
    B.barre(np.array(G(x1,0)),np.array(G(x1,1)),(0,0,1),.05,.09,FER,0,False);_bo(B,r,x0-.04,x1+.04,y-.12,y+.07,prof-.02,prof+.06,FER,'xXyYzZ');_bo(B,r,x0,x1,y+h-.05,y+h+.12,0,.12,FER,'xXyYZ')
    if B.pres:
        k=max(2,round(L/.34));w=L/k
        for i in range(k): a=x0+i*w;P=[(a,y-.12,prof+.02),(a+.03,y-.24,prof+.02),(a+w/2,y-.33,prof+.02),(a+w-.03,y-.24,prof+.02),(a+w,y-.12,prof+.02)];B.face(r,P,FER);B.face(r,P[::-1],FER)
    m=max(1,round((L-.6)/3.4))
    for j in range(m+1):
        u=x0+.3+(L-.6)*j/m;_bo(B,r,u-.06,u+.06,y-1.15,y+h,0,.09,FER,'xXyZ');C=[r.p(u,y-1.05+(1.05)*math.sin(w),.06+prof*.82*(1-math.cos(w))) for w in np.linspace(0,math.pi/2,5 if B.pres else 3)];[B.barre(p_,q_,r.x,.055,.08,FER,0,False) for p_,q_ in zip(C,C[1:])];B.barre(r.p(u,y-.03,.05),r.p(u,y-.03,prof),r.x,.055,.09,FER,0,False)
    if lampes:
        for j in range(max(1,round(L/6.5))): u=x0+L*(j+.5)/max(1,round(L/6.5));v=r.p(u,y-.42,prof*.55);B.pres and (B.tube([tuple(r.p(u,y+.2,prof*.55)),tuple(v)],.014,PEI,5,FA.T_NOIR),B.tour(tuple(v),[(.24,-.05),(.2,.04),(.06,.16),(0,.17)],PEI,10,VB),B.tour(tuple(r.p(u,y-.5,prof*.55)),[(0,0),(.09,.02),(.08,.08)],'ind_lampe',6));B.lampes.append((v[0],v[1],v[2]-.25,(1.7,1.3,.8),9.,False))
def arc_(Y,h): Rr=(Y*Y+h*h)/(2*h);return Rr,h-Rr,math.asin(Y/Rr)
def voute(B,X,Y,ze,h,verres=(1,4,7),nb=9):
    """a barrel roof of sea green tin on iron arches, broad strips of glass, a white ceiling"""
    n=8 if B.loin else 12;S_=(2,5) if B.loin else (3,4,7,8);Rr,zc,w0=arc_(Y,h);zc+=ze;pt=lambda i,d=0.:((Rr+d)*math.sin(-w0+2*w0*i/n),zc+(Rr+d)*math.cos(-w0+2*w0*i/n));XS=np.linspace(-X,X,nb+1);pl=[];a=-X
    for k in verres: pl.append((a,XS[k]));a=XS[k+1]
    pl.append((a,X))
    for i in range(n):
        p,q=pt(i),pt(i+1);nn=(0,p[0]+q[0],p[1]+q[1]-2*zc);Q=lambda a,b,P,W_:[(a,*P),(b,*P),(b,*W_),(a,*W_)];B.bute([np.array(v,float) for v in Q(-X,X,p,q)])
        for a,b in(pl if i in S_ else [(-X,X)]): _tri(B,Q(a,b,p,q),ZIN,0,nn);B.loin or _tri(B,Q(a,b,pt(i,-.14),pt(i+1,-.14)),PLF,0,tuple(-v for v in nn))
        if i in S_:
            for k in verres:
                a,b=XS[k],XS[k+1];_tri(B,Q(a,b,pt(i,.03),pt(i+1,.03)),FA.PIECE if B.loin else VE,0,nn)
                if not B.loin: [B.barre(np.array((x,*pt(i,.03))),np.array((x,*pt(i+1,.03))),(1,0,0),.05,.10,FER,0,False) for x in np.linspace(a,b,5 if B.pres else 3)];[B.barre(np.array((a,*pt(j,.03))),np.array((b,*pt(j,.03))),(0,0,1),.07,.10,FER,0,False) for j in(i,i+1)]
    if B.loin: return
    for j,x in enumerate(XS[1:-1]):
        [B.barre(np.array((x,*pt(i,-.26))),np.array((x,*pt(i+1,-.26))),(1,0,0),.13,.22,FER,0,False) for i in range(n)]
        for s in(-1,1): b3(B,x-.17,x+.17,min(s*(Y-.5),s*Y),max(s*(Y-.5),s*Y),ze-1.0,ze-.05,PIB,'xXyYz',0,False)
        if j%2: B.barre(np.array((x,-Y+.4,ze-.05)),np.array((x,Y-.4,ze-.05)),(0,0,1),.07,.09,FER,0,False);B.pres and [B.tube([(x,y,ze-.05),(x,y,zc+math.sqrt(Rr**2-y*y)-.3)],.022,FER,5) for y in(-4.2,0,4.2)]
    [B.tube([(-X,s*(Y+.14),ze+.02),(X,s*(Y+.14),ze+.02)],.12,FER,7) for s in(-1,1)]
def pignon_arc(B,r,L,he,ze,h,m,mi,rw,num,ep=EPN,para=.5):
    """a round gable with its great fan window and its stone cap"""
    Rr,zc,w0=arc_(L/2,h);zc+=ze;c=L/2;n=16 if B.pres else 10 if B.moyen else 8;O=[(c+(Rr+para)*math.sin(-w0+2*w0*i/n),zc+(Rr+para)*math.cos(-w0+2*w0*i/n)) for i in range(n+1)];O[0]=(0.,O[0][1]);O[-1]=(L,O[-1][1]);W=[math.pi*i/n for i in range(n+1)];yb=ze+.25;E=lambda w,k=0.:(c-(rw+k)*math.cos(w),yb+(rw+k)*math.sin(w))
    for z,mm,s in((0,m,1),(-ep,mi or m,-1)):
        if B.loin and s<0: continue
        F3(B,r,[(0,he,z),(L,he,z),(c+rw,yb,z),(c-rw,yb,z)],mm,(0,0,s));F3(B,r,[(0,he,z),(c-rw,yb,z),(*O[0],z)],mm,(0,0,s));F3(B,r,[(L,he,z),(c+rw,yb,z),(*O[-1],z)],mm,(0,0,s))
        for i in range(n): F3(B,r,[(*E(W[i]),z),(*E(W[i+1]),z),(*O[i+1],z),(*O[i],z)],mm,(0,0,s))
    for i in range(n):
        B.bute([r.p(c,he,-ep/2),r.p(*O[i],-ep/2),r.p(*O[i+1],-ep/2)]);B.bute([r.p(c,he,-ep/2),r.p(*O[i+1],-ep/2),r.p(*O[i],-ep/2)])
        if B.loin: B.face(r,[(c,yb,.02),(*E(W[i+1]),.02),(*E(W[i]),.02)],FA.PIECE);continue
        B.barre(r.p(*O[i],-ep/2),r.p(*O[i+1],-ep/2),r.z,ep+.26,.2,PIB,0,False);A,C,G,H=E(W[i]),E(W[i+1]),E(W[i],.34),E(W[i+1],.34);F3(B,r,[(*A,.09),(*C,.09),(*H,.09),(*G,.09)],PIB,(0,0,1));k=((A[0]+C[0])/2-c,(A[1]+C[1])/2-yb,0);F3(B,r,[(*G,.09),(*H,.09),(*H,0),(*G,0)],PIB,k);F3(B,r,[(*A,.09),(*C,.09),(*C,-ep),(*A,-ep)],PIB,(-k[0],-k[1],0))
        B.face(r,[(c,yb,-.14),(*E(W[i+1]),-.14),(*E(W[i]),-.14)],VE if B.pres else FA.PIECE);[B.barre(r.p(*E(W[i],-rw*(1-f)),-.12),r.p(*E(W[i+1],-rw*(1-f)),-.12),r.z,.07,.07,FER,0,False) for f in((.36,.68,.985) if B.pres else(.985,))]
    if B.loin: return
    [B.barre(r.p(c,yb,-.12),r.p(*E(math.pi*j/8),-.12),r.z,.06,.07,FER,0,False) for j in range(1,8)];_bo(B,r,c-rw-.45,c+rw+.45,yb-.22,yb,-ep-.02,.16,PIB,'xXyYzZ');_bo(B,r,c-.2,c+.2,yb+rw-.05,yb+rw+.55,-.02,.17,PIB,'xXyYZ');_bo(B,r,c-1.5,c+1.5,O[n//2][1]-.1,O[n//2][1]+.42,-ep-.12,.13,PIB,'xXyYzZ')
def pilier(B,x,y,z0,z1,w=.55,m=PIR):
    """a corner pier that goes above the roof, stone cap and ball"""
    b3(B,x-w,x+w,y-w,y+w,z0,z1,m,"xXyY");b3(B,x-w-.12,x+w+.12,y-w-.12,y+w+.12,z1-.02,z1+.2,PIB,"xXyYzZ",0,False)
    if not B.loin: b3(B,x-w-.07,x+w+.07,y-w-.07,y+w+.07,z0,z0+1.9 if z0<1 else z0+.25,PIB,"xXyYZ",0,False);B.tour((x,y,z1+.2),[(.34,0),(.34,.1),(.15,.18),(.36,.46),(.36,.62),(.2,.86),(0,.93)],PIB,12)
def rang(B,L,z):
    """boxes and pallets, set square and in line: (name, x, y, angle)"""
    for n,x,y,a,*h in L: kt(B,n,x,y,z+(h[0] if h else 0),a)
COTES=lambda X,Y:(("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y)))
def hangar_a(B):
    """HALLE 7: brick, round roof, great fan windows at both ends"""
    X,Y,z0,he=14.,9.,.1,7.6;ze=he+.3;D=dict(s=[(5,9.4,z0,4.3),(10.5,12.7,4.1,6.4),(16.35,17.35,z0,2.25)],n=[(6,10,z0,4.3)],e=[(6,10.4,z0,4.3)],w=[(13.5,14.5,z0,2.25)]);r={}
    B.dedans.append((-X+.02,-Y+.02,X-.02,Y-.02,z0-.4,ze+4.4))
    for i,(c,p,q) in enumerate(COTES(X,Y)):
        L=2*X if c in'sn' else 2*Y;n=9 if c in'sn' else 6;F=travees(L,n,1.9,1.3,6.5,D[c],[(5.,16.5,3.3,5.15)] if c=='s' else ());r[c]=mur_h(B,p,q,z0,he,PIR,ENT,D[c],F,i,[L*k/n for k in range(1,n)],PIR,ouv=(4.5,) if c=='w' else ())
        if c in'sn': FA.corniche(B,r[c],L,he-.5,PIB,h=.6,pas=1.4 if B.pres else 9.);_bo(B,r[c],0,L,he,ze+.05,-EPN,.02,PIR,'YzZ')
        else: _bo(B,r[c],0,L,he-.32,he,-.02,.2,PIB,'yYZ');pignon_arc(B,r[c],L,he,ze,4.3,PIR,ENT,3.7,i*3)
    voute(B,X-.2,Y,ze,4.3);lanterneau(B,-X+3.,X-3.,0.,ze+4.2,S_BR,1.9,.8);[pilier(B,s*(X-.32),t*(Y-.32),-1.,he+1.25,.52) for s in(-1,1) for t in(-1,1)]
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.3);[B.boite(r[c],a,b_,-.35,z0,-.32,.55,PIB,"xXYZ") for c,a,b_ in(("s",5,9.4),("n",6,10),("e",6,10.4),("s",16.35,17.35),("w",13.5,14.5))];[B.bute([r[c].p(a,z0,.0),r[c].p(b_,z0,0),r[c].p(b_,-.05,.6),r[c].p(a,-.05,.6)][::-1]) for c,a,b_ in(("s",5,9.4),("n",6,10),("e",6,10.4))]
    for c,a,b_ in(("s",5,9.4),("n",6,10),("e",6,10.4)): w=(b_-a)/2+.1;B.vantail(r[c],a-w-.1,a-.1,.15,4.3,ZIN,0,SOMBRE,z=.26);B.vantail(r[c],b_+.1,b_+.1+(.9 if c=='s' else w),.15,4.3,ZIN,0,SOMBRE,z=.26);B.rail_porte(r[c],a-w-.2,b_+w*.9,4.42,z=.3)
    marquise(B,r['e'],3.9,12.5,4.75,2.6);marquise(B,r['n'],3.9,12.1,4.75,2.6);panneau(B,r['e'].a(0,0,.2),'h7',9.,he-.14,3.3);panneau(B,r['n'],'h7',20.2,3.75,2.6) if 0 else None;panneau(B,r['w'].a(0,0,.2),'h7',9.,he-.14,3.3)
    if B.pres: FA.coffret(B,r['n'],15.55,1.1,haut=6.8);FA.coffret(B,r['e'],14.95,1.1,haut=6.8);[FA.descente(B,r[c],u,z0,he-.5,VB) for c,u in(('n',.95),('n',27.05),('s',27.05),('s',.95))]
    m=4.1;B.tablier(-13.68,.6,2.2,8.68,m,LM);B.tablier(-3.5,-8.72,-1.3,.6,m,LM);[B.poteau(x,y,z0,m-.14,"x",.2,.16,VB) for x in(-13.4,-8.2,-3.,2.) for y in(.75,)];[B.poteau(x,-4.,z0,m-.14,"x",.16,.14,VB) for x in(-3.4,-1.4)]
    B.garde([(-13.6,.66,m),(-3.5,.66,m),(-3.5,-8.6,m)],1.08,VB);B.garde([(-1.3,-8.6,m),(-1.3,.66,m),(2.14,.66,m)],1.08,VB);B.garde([(2.14,2.1,m),(2.14,8.6,m)],1.08,VB);B.escalier((8.,1.4,z0),(-1,0),5.8,m-z0,1.2,VB,SOMBRE,gardes=(1,1))
    rang(B,[('tf_planches',-11.2,6.9,0),('tf_caisse_g',-5.2,7.6,0),('tf_caisse_p',-3.9,7.6,0),('tf_bidons_bleus',.9,7.4,0),('tf_caisse_g',-8.2,2.,0)],m)
    rack(B,-10.4,7.9,z0,180,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=VB);rack(B,-10.4,3.2,z0,0,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=VB);rang(B,[('tf_conteneur_orange_traversant',8.8,-5.2,0),('tf_planches',-10.6,-6.7,0),('tf_planches',-12.,-2.6,90),('tf_caisse_g',1.2,-3.4,0),('tf_caisse_p',2.5,-3.4,0),('tf_caisse_g',11.9,6.6,90),('tf_caisse_g',11.9,5.1,90),('tf_caisse_p',11.8,5.9,0,1.1),('tf_chariot',-1.6,-6.4,90),('tf_palette',4.6,-1.,0),('tf_palette',4.6,-1.,0,.144),('tf_bloc',9.8,2.,90)],z0);etabli(B,-1.6,8.1,z0,0,2.4);armoire_elec(B,1.4,8.25,z0,0)
    [B.lampe(x,y,ze-.05,5.9,VB,3.6,port=16.) for x in(-9.,.2,8.6) for y in(-4.6,4.6) if not(y>0 and x<5)];[B.lampe(x,5.,ze-.05,6.7,VB,2.6,port=11.) for x in(-9.,-2.)];[B.lampe(x,5.,3.95,3.4,VB,2.4,.24,10.) for x in(-9.,-3.)];z=z0+.006;[B.ligne(*q,z,.1,"jaune") for q in((-6.6,-8.4,-6.6,.4),(-6.6,.4,13.4,.4))];B.au_sol("fleche",-6.,-5.,1.,1.3,0,z)
def sheds(B,X,Y,ze,h,n,m,mi,ep=EPN):
    """a saw-tooth roof: slopes of sea green tin, upright glass to the east, stepped stone gables on both long sides"""
    w=2*X/n;yi=Y-ep
    for k in range(n):
        a,b=-X+k*w,-X+(k+1)*w;lo,hi=ze+.22,ze+h;Q=lambda d,y=yi:[(a,-y,lo+d),(b,-y,hi+d),(b,y,hi+d),(a,y,lo+d)];_tri(B,Q(0),ZIN,0,(-h,0,w));B.bute([np.array(v,float) for v in Q(0)][::-1]);B.bute([np.array(v,float) for v in Q(-.05)]);r=R((b-.02,0,0),(0,1,0),(0,0,1));B.bute([r.p(-yi,ze,0),r.p(yi,ze,0),r.p(yi,hi,0),r.p(-yi,hi,0)]);B.bute([r.p(-yi,ze,-.04),r.p(-yi,hi,-.04),r.p(yi,hi,-.04),r.p(yi,ze,-.04)])
        if B.loin: B.nappe(r,-yi,yi,ze,ze+.5,ZIN,0);[FA.vitre(B,r,-yi+2*yi*i/4,-yi+2*yi*(i+1)/4,ze+.5,hi,0,(k*4+i,2)) for i in range(4)]
        else:
            _tri(B,Q(-.13),PLF,0,(h,0,-w));_bo(B,r,-yi,yi,ze-.05,ze+.5,-.16,.05,FER,'yYzZ');_bo(B,r,-yi,yi,hi-.12,hi+.1,-.2,.14,ZIN,'yYzZ');nv=16 if B.pres else 8
            B.pres and B.face(r,[(-yi,ze+.5,-.05),(yi,ze+.5,-.05),(yi,hi-.1,-.05),(-yi,hi-.1,-.05)],VE);B.pres or [FA.vitre(B,r,-yi+2*yi*i/4,-yi+2*yi*(i+1)/4,ze+.5,hi-.1,-.05,(k*4+i,2)) for i in range(4)]
            [_bo(B,r,u-(.05 if i%4==0 else .02),u+(.05 if i%4==0 else .02),ze+.5,hi-.1,-.09,.0,FER,'xXzZ') for i,u in enumerate(np.linspace(-yi+.05,yi-.05,nv+1))];[_bo(B,r,-yi,yi,y-.022,y+.022,-.09,.0,FER,'yYzZ') for y in(ze+.5+(h-.6)*f for f in((.33,.67) if B.pres else(.5,)))]
            [B.barre(np.array((a+.1,y,lo-.24)),np.array((b-.1,y,hi-.26)),(0,1,0),.12,.2,FER,0,False) for y in(-5.1,-1.7,1.7,5.1)];b3(B,b-.22,b-.02,-yi,yi,ze-.32,ze-.05,FER,'xXyYz',0,False)
        for s in(-1,1):      # le pignon de la dent
            y=s*Y;r2=R((0,y,0),(-s,0,0),(0,0,1));u=lambda x:-s*x;P=[(a,ze-.32),(b,ze-.32),(b,hi+.4),(a,lo+.42)]
            F3(B,r2,[(u(x),v,0) for x,v in P],m,(0,0,1));B.bute([r2.p(u(x),v,-.02) for x,v in P]);B.bute([r2.p(u(x),v,-ep+.02) for x,v in P][::-1])
            if B.loin: continue
            F3(B,r2,[(u(x),v,-ep) for x,v in P],mi,(0,0,-1));F3(B,r2,[(u(b),lo+.3,0),(u(b),hi+.4,0),(u(b),hi+.4,-ep),(u(b),lo+.3,-ep)],m,(u(1),0,0));B.barre(r2.p(u(a),lo+.46,-ep/2),r2.p(u(b),hi+.44,-ep/2),r2.z,ep+.24,.17,PIB,0,True);x0,x1=sorted((u(b-.55),u(b+.12)));_bo(B,r2,x0,x1,hi+.36,hi+.62,-ep-.12,.12,PIB,'xXyYzZ');oculus(B,r2,u(a+w*.66),ze+h*.44,1.15,k*2+(s>0),VB)
    B.loin or B.tube([(-X-.12,-Y,ze+.12),(-X-.12,Y,ze+.12)],.12,FER,7)
def hangar_b(B):
    """HALLE 12, the cold hall: cream stone and brick piers under a saw-tooth roof, long canopies on both sides"""
    X,Y,z0,he=13.,8.,.1,6.2;ze=he;D=dict(s=[(3,7.4,z0,4.),(21.4,22.4,z0,2.25)],n=[(5.6,10,z0,4.),(23.4,24.4,z0,2.25)],e=[(5.6,10.4,z0,4.)],w=[(12.4,13.4,z0,2.25)]);r={};B.dedans.append((-X+.02,-Y+.02,X-.02,Y-.02,z0-.4,ze+2.8))
    for i,(c,p,q) in enumerate(COTES(X,Y)):
        L=2*X if c in'sn' else 2*Y;n=10 if c in'sn' else 5;DD=D[c];F=travees(L,n,1.7,1.25,3.75,DD);H=[(j[0],j[1],4.72,5.62,j[4]+20) for j in travees(L,n,1.7,4.72,5.62,[],mini=.5)] if c in'sn' else [];F=[f for f in F if f[2]<1.5] if c in'sn' else travees(L,n,1.7,1.25,5.2,DD,mini=.9)
        r[c]=mur_h(B,p,q,z0,he,PIB,SAU,DD,F+H,i+4,[L*k/n for k in(range(2,n,2) if c in'sn' else range(1,n))],PIR,arc=.45,ouv=(4.8,) if c=='w' else (),haut_p=he-.35)
        pil=(.36,L-.36)
        B.loin or [(_bo(B,r[c],u-.36,u+.36,z0-.9,he-.05,-.02,.16,PIR,'xXYZ'),_bo(B,r[c],u-.42,u+.42,z0-.9,z0+.95,-.02,.22,PIB,'xXYZ')) for u in pil];FA.corniche(B,r[c],L,he-.62,PIB,h=.5,pas=1.4 if B.pres else 9.)
    sheds(B,X,Y,ze,2.7,5,PIB,SAU)
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,CAR,1.3);[B.boite(r[c],a,b_,-.35,z0,-.2,.5,PIB,"xXYZ") for c,a,b_ in(("s",3,7.4),("n",5.6,10),("e",5.6,10.4),("s",21.4,22.4),("n",23.4,24.4),("w",12.4,13.4))]
    marquise(B,r['s'],.5,25.5,4.2,2.7,.45);marquise(B,r['n'],.5,25.5,4.2,2.7,.45);marquise(B,r['e'],4.,12.,4.35,2.4,.45)
    if B.pres:
        for c,a,b_ in(("s",3,7.4),("n",5.6,10),("e",5.6,10.4)): [B.boite(r[c],a,b_,3.42+k*.1,3.5+k*.1,-.10,-.04,ZIN,"yYzZ") for k in range(6)]
        FA.coffret(B,r['e'],3.2,1.05,haut=5.4) if 0 else None;[FA.descente(B,r[c],u,z0,4.1,VB) for c,u in(('n',.95),('s',25.05))]
    panneau(B,r['e'].a(0,0,2.44),'h12',8.,4.78,3.);panneau(B,r['w'],'h12',8.,5.45,2.2) if 0 else None
    m=2.76;B.tablier(-12.8,5.6,6.,7.7,m,LM);B.tablier(-12.7,-2.,-10.6,5.6,m,LM);[B.poteau(x,5.7,z0,m-.14,"x",.14,.12,VB) for x in(-10.5,-5.,.5,5.8)];B.poteau(-10.7,-1.9,z0,m-.14,"x",.14,.12,VB);B.garde([(-10.6,-2.,m),(-10.6,5.6,m),(-3.4,5.6,m)],1.05,VB);B.garde([(-.6,5.6,m),(6.,5.6,m)],1.05,VB);B.garde([(-12.7,-2.,m),(-10.6,-2.,m)],1.05,VB);B.escalier((9.8,6.7,z0),(-1,0),3.8,m-z0,1.2,VB,SOMBRE)
    rack(B,5.6,-1.,z0,0,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=VB);rack(B,5.6,.1,z0,180,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=VB)
    rang(B,[('tf_conteneur_bleu',-2.,4.2,0),('tf_conteneur_creme_ouvert',-6.4,-1.4,90),('tf_planches',10.9,-6.4,0),('tf_planches',-1.4,-4.6,90),('tf_caisse_g',1.4,-6.6,0),('tf_caisse_g',2.9,-6.6,0),('tf_caisse_p',2.1,-6.6,0,1.1),('tf_caisse_g',-11.9,-6.8,90),('tf_bidons_bleus',11.4,4.6,0),('tf_bloc',9.6,2.8,0),('tf_benne',-10.6,2.2,90)],z0)
    [B.lampe(x,y,ze-.1,5.,VB,3.4,port=14.) for x in(-7.8,-2.6,2.6,7.8) for y in(-3.4,2.6)];z=z0+.006;[B.ligne(*q,z,.1,"jaune") for q in((-3.8,-7.6,-3.8,1.8),(-3.8,1.8,12.6,1.8))]
def rotonde(B,cx,cy,ra,Z,D_,n=16):
    """a round corner tower of cream stone, a ring of windows on each floor, a sea green dome. D_: true for the sides one sees"""
    n=n if not B.loin else 8;P=[(cx+ra*math.cos(2*math.pi*(i-.5)/n),cy+ra*math.sin(2*math.pi*(i-.5)/n)) for i in range(n)]
    for i in range(n):
        p,q=P[i],P[(i+1)%n];mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2;r,L=repere(p,q);vu=D_(mx,my);z0=Z[0]-1.1 if vu else Z[-1]-.2;B.bute([np.array((*p,z0)),np.array((*q,z0)),np.array((*q,Z[-1]+1.)),np.array((*p,Z[-1]+1.))])
        T=[(L*.13,L*.87,Z[e]+.85,Z[e]+2.75-(.12 if e==0 else 0)) for e in range(len(Z)-1)] if vu else [];T=T+([(L*.24,L*.76,Z[-1]+.22,Z[-1]+.72)] if 0 else [])
        B.nappe(r,0,L,z0,Z[-1]+1.,PIB,0,'plat',[] if B.loin else T,rangs=(z0,Z[1]))
        for j,t in enumerate(T):
            FA.vitre(B,r,*t,.02 if B.loin else -.10,(70+i,j+1))
            if B.loin: continue
            B.tableau(r,*t,.14,PIB,0);_bo(B,r,t[0]-.02,t[1]+.02,t[2]-.12,t[2],-.02,.09,PIB,'yYZ');y=t[2]+(t[3]-t[2])*.68;_bo(B,r,t[0],t[1],y-.03,y+.03,-.1,-.04,FER,'yYZ');[_bo(B,r,u-w_,u+w_,t[2],t[3],-.1,-.04,FER,'xXZ') for u,w_ in((t[0]+.03,.03),(t[1]-.03,.03),((t[0]+t[1])/2,.014))]
        if B.loin: continue
        vu and (_bo(B,r,-.02,L+.02,z0,Z[0]+.66,-.02,.09,PIB,'YZ'),_bo(B,r,-.05,L+.05,Z[1]-.16,Z[1]+.2,-.02,.13,PIB,'yYZ'),_bo(B,r,-.04,L+.04,Z[-1]-.55,Z[-1]-.4,-.02,.08,PIB,'yYZ'));_bo(B,r,-.08,L+.08,Z[-1]-.12,Z[-1]+.12,-.02,.26,PIB,'yYZ');_bo(B,r,-.06,L+.06,Z[-1]+.92,Z[-1]+1.1,-.2,.18,PIB,'yYzZ')
        B.pres and vu and _bo(B,r,L*.2,L*.8,Z[1]+.36,Z[1]+.68,0,.03,PIB,'xXyYZ')
    k=ra+.1;B.tour((cx,cy,Z[-1]+1.08),[(k+.12,0),(k+.12,.1),(k*.985,.16),(k*.95,.75),(k*.84,1.3),(k*.66,1.8),(k*.42,2.15),(.42,2.32),(.42,2.4),(.36,2.44),(.36,2.95),(.5,3.0),(.34,3.25),(.06,3.6),(.05,4.7),(0,4.75)] if not B.loin else [(k+.1,0),(k*.95,.75),(k*.66,1.8),(.4,2.35),(0,4.)],ZIN,24 if B.pres else 14 if B.moyen else 8)
    if B.pres:
        for i in range(12): w=2*math.pi*i/12;C=[(cx+a*math.cos(w),cy+a*math.sin(w),Z[-1]+1.1+b_) for a,b_ in((k*.99,.16),(k*.96,.75),(k*.85,1.3),(k*.67,1.8),(k*.43,2.15))];B.tube(C,.045,FER,5)
def atelier(B):
    """BUREAUX: brick below, cream stone above, a round corner under a dome, a small roofed stair-head on the terrace"""
    X,Y,z0,z1,z2=8.,5.5,.1,3.5,6.9;D0=dict(s=[(4.,5.,z0,2.25),(10.,13.4,z0,2.9)],e=[(8.,9.,z0,2.25)],n=[(5.2,6.4,z0,2.3)],w=[]);D1=dict(s=[],e=[(5.,6.,z1,z1+2.2)],n=[],w=[]);r={};f={};B.dedans.append((-X,-Y,X,Y,-.2,z2-.1));AB=dict(s=[(13.5,16)],e=[(0,2.4)])
    for i,(c,p,q) in enumerate(COTES(X,Y)):
        r[c]=fac2(B,p,q,z0,z1-.02,z1+.1,S_BR,ENT,D0[c],[(z0+.85,1.55,1.15,2.65)],i,True,False,0,sans=AB.get(c,()));f[c]=fac2(B,p,q,z1+.0,z2,z2+.1,S_PI,SAU,D1[c],[(z1+.8,1.8,1.15,2.65)],i+4,False,True,0,sans=AB.get(c,()))
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,CAR,1.3);tr=(-3.8,.3,3.9,5.2);t2=(-6.2,-2.1,-5.2,-3.9);plancher(B,-X+.28,X-.28,-Y+.28,Y-.28,z1,.22,W_,0,PLF,0,trous=[tr],bords="");plancher(B,-X+.0,X-.0,-Y+.0,Y-.0,z2,.24,MS,0,PLF,0,trous=[t2],bords="")
    B.escalier((.4,4.55,z0),(-1,0),4.15,z1-z0,1.15,VB,SOMBRE,gardes=(1,0));B.garde([(.3,5.2,z1),(.3,3.9,z1),(-3.8,3.9,z1)],1.05,VB);B.escalier((-2.,-4.55,z1),(-1,0),4.15,z2-z1,1.15,VB,SOMBRE,gardes=(0,1))
    e=r["e"];B.tablier(X+.02,-1.1,X+1.6,1.4,z1,LM);[B.poteau(X+1.45,y,-.1,z1-.14,"x",.12,.1,VB) for y in(-1.,1.3)];B.escalier((X+.85,6.1,0.),(0,-1),4.7,z1,1.2,VB,SOMBRE);B.garde([(X+1.56,1.4,z1),(X+1.56,-1.06,z1),(X+.1,-1.06,z1)],1.05,VB)
    rotonde(B,X-.4,-Y+.4,1.95,[z0,z1,z2+.1],lambda x,y:x>X-.05 or y<-Y+.05);bords(B,rc(-X,X,-Y,Y),z2+.1,S_PI,{0:[(1.3,6.4),(13.7,16.1)],1:[(0,2.3)]},True,.95)
    # l'edicule de l'escalier : trois murs, un toit de tole a deux pentes
    a,b,c,d=-6.55,-1.75,-Y,-3.62;q,_=repere((a,c),(b,c));h=2.35
    if B.loin: b3(B,a,b,c,d,z2,z2+h,PIB,"xXyY",0,False)
    else:
        for p_,q_,T in(((a,c),(b,c),[(1.0,1.75,z2+.75,z2+1.85),(3.05,3.8,z2+.75,z2+1.85)]),((b,c),(b,d),[]),((b,d),(a,d),[(1.0,1.75,z2+.75,z2+1.85),(3.05,3.8,z2+.75,z2+1.85)])): rr=mur6(B,p_,q_,z2,z2+h,.2,PIB,ENT,0,0,trous=T);[baie(B,rr if rr is not None else repere(p_,q_)[0],t,.3,PIB,ENT,.2,2,3,(50,3)) for t in T]
        _bo(B,q,-.08,b-a+.08,z2+h-.2,z2+h+.02,-.02,.14,PIB,'xXyYZ')
    ym=(c+d)/2;k=.95
    for s,yy in((-1,c-.32),(1,d+.32)): Q=[(a-.35,yy,z2+h-.06),(b+.3,yy,z2+h-.06),(b+.3,ym,z2+h+k),(a-.35,ym,z2+h+k)];_tri(B,Q,ZIN,0,(0,s*k,1.));B.bute([np.array(v,float) for v in Q]);B.loin or(_tri(B,[(*v[:2],v[2]-.08) for v in Q],PLF,0,(0,-s*k,-1.)),B.barre(np.array((a-.35,yy,z2+h-.06)),np.array((a-.35,ym,z2+h+k)),(1,0,0),.1,.16,FER,0,False))
    for x,s in((b,1),(a,-1)): rr=R((x,ym,0),(0,s,0),(0,0,1));g=(d-c)/2;[F3(B,rr,[(-g,z2+h-.02,z),(g,z2+h-.02,z),(0,z2+h+k-.05,z)],PIB,(0,0,w)) for z,w in((0,1),(-.18,-1))]
    chem(B,-7.1,3.2,z2,2.7,a=90);chem(B,7.,4.6,z2,2.7);marquise(B,r['s'],9.4,13.9,3.02,1.9,.4) if 0 else None
    panneau(B,f['s'],'bureaux',8.5,z1+.36,3.) if 0 else panneau(B,f['s'].a(0,0,.14),'bureaux',11.1,z1+.02,2.9);[FA.descente(B,f['w'],u,0.,z2-.4,VB) for u in(.75,)];B.pres and(FA.coffret(B,r['w'],5.5,1.1,haut=3.2),FA.coffret(B,r['n'],9.35,1.1,haut=3.2))
    B.boite(SOL,3.4,5.,.4,1.8,z2,z2+1.2,PE,"xXyYZ",CREME,ch=.02);B.bloc(SOL,3.4,5.,.4,1.8,z2,z2+1.2);grille_aer(B,R((3.4,.4,z2),(1,0,0),(0,0,1)),.8,.6,1.3,.8);rang(B,[('tf_caisse_g',-4.6,2.6,0),('tf_caisse_p',-3.3,2.6,0),('tf_bloc',.4,-3.,0),('tf_palette',-5.6,.8,0)],z2)
    etabli(B,-5.7,-4.5,z0,180,2.4);etabli(B,3.,1.6,z0,0,2.4);etagere(B,-7.3,0.,z0,90,2.);casiers(B,6.6,4.8,z0,0,4,VB);table(B,-4.,-2.6,z1,90,1.7,.8);chaise(B,-3.1,-2.6,z1,-90);casiers(B,-7.2,3.4,z1,90,4,VB);etagere(B,4.4,-4.7,z1,180,2.);etagere(B,1.4,-4.7,z1,180,2.);rang(B,[('tf_caisse_g',-.4,.2,0),('tf_caisse_p',.9,.2,0),('tf_bidons_bleus',6.6,-3.7,0),('tf_bobine',-4.4,.6,0)],z0);rang(B,[('tf_caisse_g',5.4,2.8,0),('tf_caisse_p',4.1,2.8,0),('tf_caisse_g',0.,.4,90),('tf_palette',-5.6,1.2,0)],z1)
    [B.lampe(x,y,z_-.2,z_-.75,VB,2.6,.24,9.) for z_ in(z1,z2) for x in(-5.,0.,5.) for y in(-.9,)]
def cheminee_(B):
    """the ice tower, the landmark: brick, stone bands, the painted name, a louvred room under a pointed sea green roof"""
    b3(B,-2.7,2.7,-2.7,2.7,-1.,1.1,PIB,"xXyYZ",0,False);b3(B,-2.85,2.85,-2.85,2.85,1.1,1.35,PIB,"xXyYzZ",0,False);B.bloc(SOL,-2.75,2.75,-2.75,2.75,-1.,1.35);w=2.4;H=19.4;B.bloc(SOL,-w,w,-w,w,1.35,H+3.2);Q=rc(-w,w,-w,w)
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);T=[(L/2-.62,L/2+.62,a,b) for a,b in((2.5,5.1),(7.,9.6),(11.4,13.6))]
        B.nappe(r,0,L,1.1,H,PIR,0,'plat',[] if B.loin else T,rangs=(1.1,5.,10.));_bo(B,r,-.1,L+.1,14.75,18.6,-.02,.17,ENT,'xXyYZ');sg3(B,r,'tole',L/2,17.6,4.1,1.5,.19);sg3(B,r,'froide',L/2,15.75,4.5,1.5,.19)
        [baie(B,r,t,.55,PIR,None,.3,3,4,(i*3+j,2)) for j,t in enumerate(T)]
        if B.loin: continue
        [B.tableau(r,*t,.3,PIR,0) for t in T];[_bo(B,r,a,b,1.3,14.5,-.02,.14,PIR,'xXZ') for a,b in((-.14,.72),(L-.72,L+.14))];[_bo(B,r,-.2,L+.2,y,y+h,-.02,d,PIB,'xXyYZ') for y,h,d in((5.85,.3,.24),(10.4,.3,.24),(14.45,.34,.28),(18.55,.24,.26))];FA.corniche(B,r,L,H-.72,PIB,h=.78,pas=.8 if B.pres else 9.);B.pres and FA.coffret(B,r,1.25,2.2,haut=5.8) if i==0 else None
    w=2.8;Q=rc(-w,w,-w,w)
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);B.nappe(r,0,L,H,H+3.2,FER,0)
        if B.loin: continue
        [_bo(B,r,u-.13,u+.13,H,H+3.2,-.02,.13,FER,'xXZ') for u in(.13,L/2,L-.13)];_bo(B,r,-.1,L+.1,H-.02,H+.3,-.02,.18,PIB,'xXyYZ')
        for y in np.arange(H+.5,H+2.9,.27 if B.pres else .55): F3(B,r,[(.26,y,.11),(L-.26,y,.11),(L-.26,y+.2,.01),(.26,y+.2,.01)],ZIN,(0,.4,1.));F3(B,r,[(.26,y,.11),(L-.26,y,.11),(L-.26,y,.0),(.26,y,.0)],ZIN,(0,-1.,0))
    toit_p(B,Q,H+3.2,3.9,2.15,bord=.55);_tri(B,[(*p,H+3.17) for p in rc(-3.35,3.35,-3.35,3.35)],PLF,0,(0,0,-1.));_tri(B,[(*p,H+8.15) for p in rc(-.85,.85,-.85,.85)],PLF,0,(0,0,-1.));b3(B,-.62,.62,-.62,.62,H+7.1,H+8.2,FER,"xXyY",0,False);[_tri(B,[(*p,H+8.15),(*q,H+8.15),(0,0,H+10.)],ZIN,0,((p[0]+q[0])/2,(p[1]+q[1])/2,.6)) for p,q in zip(rc(-.85,.85,-.85,.85),rc(-.85,.85,-.85,.85)[1:]+rc(-.85,.85,-.85,.85)[:1])];B.tour((0,0,H+9.9),[(.09,0),(.16,.2),(.04,.36),(.03,1.8),(0,1.85)],FER,8)
def chateau(B):
    """the water tower: a round tank on four iron legs, the name around it"""
    z=9.;t=PIB;n=24 if B.pres else 16 if B.moyen else 10;L_=[(a*2.5,b*2.5) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];g=lambda k,h:(L_[k%4][0]*(1-.18*h/z),L_[k%4][1]*(1-.18*h/z),h)
    for k in range(4):
        x,y=L_[k];b3(B,x-.45,x+.45,y-.45,y+.45,-.8,.5,t,"xXyYZ");B.barre(np.array(g(k,.45)),np.array(g(k,z)),(1,0,0),.26,.26,FER,0,False);B.bute_barre(g(k,.4),g(k,z),.14)
        for h in(4.5,z-.1): B.barre(np.array(g(k,h)),np.array(g(k+1,h)),(0,0,1),.14,.2,FER,0,False)
        B.loin or [(B.barre(np.array(g(k,a)),np.array(g(k+1,b)),(0,0,1),.06,.06,FER,0,False),B.barre(np.array(g(k+1,a)),np.array(g(k,b)),(0,0,1),.06,.06,FER,0,False)) for a,b in((.8,4.4),(4.6,z-.2))]
    b3(B,-.8,.8,-.8,.8,-.6,1.15,PIR,"xXyYZ");b3(B,-.9,.9,-.9,.9,1.15,1.3,t,"xXyYzZ",0,False);B.tube([(0,0,1.2),(0,0,z)],.2,FER,10 if B.pres else 6)
    B.tour((0,0,z),[(0,-.75),(1.2,-.55),(2.2,-.05),(2.62,.5),(2.65,4.4)],ZIN,n);B.tour((0,0,z+4.4),[(2.6,-.05),(2.9,-.05),(2.9,.1),(1.7,.95),(.42,1.4),(.42,1.75),(.55,1.78),(0,2.3)],ZIN,n);B.bloc(SOL,-2.2,2.2,-2.2,2.2,z-.3,z+5.4)
    if B.loin: return
    [B.tour((0,0,z+h),[(2.66,0),(2.72,.02),(2.72,.12),(2.66,.14)],FER,n) for h in(.5,1.35,3.2,4.2)];B.tour((0,0,z+.42),[(2.6,0),(3.45,.0),(3.45,.1),(2.6,.1)],FER,n);W=np.linspace(0,2*math.pi,n+1);[B.tube([(3.4*math.cos(w),3.4*math.sin(w),z+.5+h) for w in W],.022,FER,5) for h in(.5,1.)];[B.tube([(3.4*math.cos(w),3.4*math.sin(w),z+.5),(3.4*math.cos(w),3.4*math.sin(w),z+1.5)],.02,FER,4) for w in W[:-1:2]]
    if B.pres: [B.tube([(x,-2.95,.3),(x,-2.95,z+1.4)],.025,FER,5) for x in(-.2,.2)];[B.tube([(-.2,-2.95,h),(.2,-2.95,h)],.014,FER,4) for h in np.arange(.5,z+.6,.34)]
    d=2*math.pi/24
    for w0 in(-math.pi/2,math.pi/2,0,math.pi):
        for j in range(5): w=w0+(j-2)*d;c=2.68*math.cos(d/2);x,y=(c+.02)*math.cos(w),(c+.02)*math.sin(w);sg3(B,R((x,y,z+2.28),(-math.sin(w),math.cos(w),0),(0,0,1)),'nomg',0,0,2*2.68*math.sin(d/2),.62,.05,part=(j/5,(j+1)/5))
def toit_quai(B,X0,X1,Y0,Y1,q):
    """the covered quay: two slopes of tin and glass on iron columns, a cut border, a white ceiling"""
    z=q+3.55;h=1.55;c=(Y0+Y1)/2;a=(Y1-Y0)/2+.6;nb=10;XS=np.linspace(X0-.3,X1+.3,nb+1)
    for s in(-1,1):
        P=lambda u,v,d=0.:[(u,c+s*a,z+d),(v,c+s*a,z+d),(v,c,z+h+d),(u,c,z+h+d)];n=(0,s*h,a);B.bute([np.array(v,float) for v in P(XS[0],XS[-1])]);B.bute([np.array(v,float) for v in P(XS[0],XS[-1],-.05)][::-1])
        if B.loin: _tri(B,P(XS[0],XS[-1]),ZIN,0,n);continue
        for i,(u,v) in enumerate(zip(XS,XS[1:])):
            if i%3==1: _tri(B,P(u,v),VE,0,n)
            else: _tri(B,P(u,v),ZIN,0,n);_tri(B,P(u,v,-.08),PLF,0,(0,-s*h,-a))
        [B.barre(np.array((x,c+s*a,z-.02)),np.array((x,c,z+h-.02)),(1,0,0),.06,.13,FER,0,False) for x in(XS if B.pres else XS[::2])];r=R((0,c+s*a,0),(-s,0,0),(0,0,1));x0,x1=sorted((-s*XS[0],-s*XS[-1]));_bo(B,r,x0,x1,z-.14,z+.06,-.06,.05,FER,'xXyYzZ')
        if B.pres:
            k=round((x1-x0)/.34);w=(x1-x0)/k
            for i in range(k): e=x0+i*w;F_=[(e,z-.14,0),(e+.03,z-.26,0),(e+w/2,z-.35,0),(e+w-.03,z-.26,0),(e+w,z-.14,0)];B.face(r,F_,FER);B.face(r,F_[::-1],FER)
    for x in np.linspace(X0+.3,X1-.3,4):
        for y in(Y0,Y1):
            B.bloc(SOL,x-.12,x+.12,y-.12,y+.12,q,z);B.loin or(B.tour((x,y,q),[(.24,0),(.24,.5),(.15,.6),(.11,.75),(.10,2.75),(.17,2.85),(.17,3.0)],FER,12 if B.pres else 7),b3(B,x-.1,x+.1,y-.1,y+.1,q+3.,z+.12,FER,'xXyY',0,False))
            if not B.loin: s=1 if y<c else -1;[B.barre(np.array((x,y,q+2.6)),np.array((x+g*1.0,y,z-.05)),(0,1,0),.07,.09,FER,0,False) for g in(-1,1) if X0-.3<x+g<X1+.3];B.barre(np.array((x,y,q+2.6)),np.array((x,y+s*1.2,z+.05)),(1,0,0),.07,.09,FER,0,False)
        B.loin or B.barre(np.array((x,Y0,z)),np.array((x,Y1,z)),(0,0,1),.08,.12,FER,0,False)
    for x,s in((XS[0],-1),(XS[-1],1)): r=R((x,c,0),(0,s,0),(0,0,1));[F3(B,r,[(-a,z,d),(a,z,d),(0,z+h,d)],ENT if 0 else ZIN,(0,0,w)) for d,w in((.0,1),(-.06,-1))];B.loin or(oculus(B,r,0,z+.62,.7,3,VB),[B.barre(r.p(g*a,z-.02,-.03),r.p(0,z+h+.02,-.03),r.z,.18,.14,FER,0,False) for g in(-1,1)])
    if not B.loin: r=R((X0,Y1+.12,q),(1,0,0),(0,0,1));_bo(B,r,-.05,X1-X0+.05,1.1,1.2,-.16,.16,PIB,'xXyYzZ')
    panneau(B,R(((X0+X1)/2,Y0-.68,z),(1,0,0),(0,0,1)),'quai',0,.05,3.2)
