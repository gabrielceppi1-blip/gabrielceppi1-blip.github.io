# ---------- les formes de la gare ----------
RC=PG.rc
def verriere(B,l,f,z,y0,y1,n,t,clair=(1,),axe='y',bute=True):
    """a vault of glass and green tin with standing seams, boards underneath"""
    P=arc_(l,f,n);q=(lambda a,y,h:(a,y,h)) if axe=='y' else (lambda a,y,h:(y,a,h))
    for i,((a,h),(b_,k)) in enumerate(zip(P,P[1:])):
        v=i%3 in clair;N=q(-(k-h),0,b_-a);Q_=[q(a,y0,z+h),q(b_,y0,z+k),q(b_,y1,z+k),q(a,y1,z+h)];N_=np.array(N,float)/np.linalg.norm(N);quad(B,Q_,tuple(N_),VE if v else PEI,0 if v else VB,bute=bute);quad(B,[tuple(np.array(p,float)-N_*.03) for p in Q_],tuple(-N_),VE if v else PEI,0 if v else CB)
        if B.pres:
            m=max(2,round((y1-y0)/(1.3 if v else .65)))
            for j in range(m+1): y=y0+.02+(y1-y0-.04)*j/m;B.barre(q(a,y,z+h+.03),q(b_,y,z+k+.03),N,.03 if not v else .05,.07,PEI,VB,False)
    return P
def lampe(B,p,d=.3,port=7.):
    """a hanging lantern, p: where it hangs"""
    if B.pres: x,y,z=p;B.tube([(x,y,z),(x,y,z-d)],.014,PEI,5,FA.T_NOIR);B.tour((x,y,z-d-.42),[(0,0),(.12,0),(.18,.32),(.06,.42),(0,.42)],'ind_lampe',6);B.lampes.append((x,y,z-d-.5,(1.7,1.2,.7),port,False))
def marquise(B,r,x0,x1,y,prof=2.6,pend=True):
    """a canopy of green iron and glass: scrolls, tie rods, pointed valance, lanterns"""
    ya=y+prof*.17;A=lambda u,v,w:tuple(r.p(u,v,w));feuille(B,[A(x0,y+.05,prof),A(x1,y+.05,prof),A(x1,ya,.04),A(x0,ya,.04)],tuple(np.array(r.z)*.17+np.array([0,0,1.])),VE,0,True,VE)
    _bo(B,r,x0-.06,x1+.06,y-.16,y+.08,prof-.06,prof+.06,PEI,'xXyYzZ',VB);_bo(B,r,x0-.03,x1+.03,ya-.12,ya+.1,-.01,.1,PEI,'xXyYZ',VB)
    if B.loin: return
    n=max(2,round((x1-x0)/2.2))
    for k in range(n+1):
        x=x0+(x1-x0)*k/n;B.barre(A(x,y,prof),A(x,ya-.03,.05),(0,0,1),.06,.11,PEI,VB,False)
        if B.pres: B.tube([A(x,y-1.05,.04),A(x,y-.62,prof*.12),A(x,y-.24,prof*.34),A(x,y-.04,prof*.7)],.032,PEI,5,VB);B.tube([A(x,y-1.05,.05),A(x,ya-.1,.05)],.035,PEI,5,VB)
        if pend and k%2==0: B.tube([A(x,ya+1.35,.02),A(x,y+.1,prof*.86)],.014,PEI,4,FA.T_NOIR)
        if k<n and k%2==(n//2)%2: lampe(B,A(x+(x1-x0)/n/2,y-.02,prof*.55),.18)
    if B.pres:
        for j in range(1,n*2): B.barre(A(x0+(x1-x0)*j/n/2,y+.03,prof),A(x0+(x1-x0)*j/n/2,ya,.05),(0,0,1),.03,.05,PEI,VB,False) if j%2 else None
        m=round((x1-x0)/.36);z=prof+.065
        for j in range(m): a,b_=x0+(x1-x0)*j/m,x0+(x1-x0)*(j+1)/m;Q=[(a,y-.34,z),((a+b_)/2,y-.45,z),(b_,y-.34,z),(b_,y-.12,z),(a,y-.12,z)];B.face(r,Q,PEI,(VB,CB)[j%2]);B.face(r,[(u,v,z-.012) for u,v,_ in Q[::-1]],PEI,(VB,CB)[j%2])
def epi(B,x,y,z,h=1.):
    B.loin or B.tour((x,y,z),[(.1,0),(.15,.12*h),(.05,.26*h),(.09,.36*h),(.025,.46*h),(.02,h),(0,h+.02)],PEI,8,VB)
def crete(B,p,q,z):
    """iron lace along a ridge"""
    if not B.pres: return
    L=math.dist(p,q);n=max(2,round(L/.45));B.barre((*p,z+.04),(*q,z+.04),(0,0,1),.05,.05,PEI,VB);[B.tour((p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n,z+.05),[(.02,0),(.05,.12),(.015,.2),(0,.34)],PEI,5,VB) for i in range(n+1)]
def toit_m(B,Q,z,st,luc={},g=0,h=2.7,rec=1.2,h2=1.35,bord=.42):
    """a French roof: a steep slope with dormers, then a gentle one up to a ridge with iron lace"""
    toit_p(B,Q,z,h,rec,luc,st,g,bord);I=offset(Q,-rec);xs,ys=[p[0] for p in I],[p[1] for p in I];dx,dy=max(xs)-min(xs),max(ys)-min(ys);w=min(dx,dy)/2-.12;toit_p(B,I,z+h+.02,h2,w,{},st,g,.1);k=offset(I,-w);X=sorted({round(p[0],2) for p in k});Y=sorted({round(p[1],2) for p in k});zz=z+h+h2+.05
    a,b_=((X[0],(Y[0]+Y[-1])/2),(X[-1],(Y[0]+Y[-1])/2)) if dx>dy else (((X[0]+X[-1])/2,Y[0]),((X[0]+X[-1])/2,Y[-1]));crete(B,a,b_,zz);epi(B,*a,zz,1.3);epi(B,*b_,zz,1.3)
def terrasse(B,P,z,st,couverts,gap={}):
    """stone rail wherever no roof stands on the edge"""
    s={k:list(v) for k,v in gap.items()}
    for Q in couverts: [s.setdefault(k,[]).extend(v) for k,v in reste(P,Q).items()]
    bords(B,P,z,st,s,True)
def pavillon(B,z,R_,T,st,cote,h=3.1,fl=3.9,luc=1,yp=None):
    """a corner pavilion: one more storey in brick and stone round the stairs, arched windows, steep slate roof. cote: 'E' or 'W', the side of its door to the terrace"""
    x0,x1,y0,y1=R_;Q=RC(x0,x1,y0,y1);z1=z+h;yp=T[2]-1.15 if yp is None else yp
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);por='SENW'[i]==cote;n=max(1,round(L/2.9));O=[(L*(j+.5)/n-.6,L*(j+.5)/n+.6,z+.8,z+2.35) for j in range(n)];D=[]
        if por: u=abs(yp-p[1]);D=[(u-.72,u+.72,z,z+2.35)];O=[o for o in O if o[0]-.3>D[0][1] or o[1]+.3<D[0][0]]
        r=mur6(B,p,q,z,z1,EP,st['mur'],ENT,trous=sorted(O+D))
        for j,o in enumerate(O): (fen2(B,r,o,st,(j+i*3,4),(i+j)%2==0) if not B.loin else FA.vitre(B,r,*o,.02,(j,4)))
        if not B.loin: [_bo(B,r,*k,-.02,.08,PIB) for d in D for k in((d[0]-.22,d[0],z,d[3]),(d[1],d[1]+.22,z,d[3]),(d[0]-.3,d[1]+.3,d[3],d[3]+.24))];_bo(B,r,-.06,L+.06,z-.02,z+.18,-.02,.1,PIB) if not D else None;[FA.chaine(B,r,x,s,z+.2,z1-.5,PIB) for x,s in((0.,1),(L,-1))];D and FA.lanterne_mur(B,r,D[0][1]+.55,z+1.95)
        FA.corniche(B,r,L,z1-.55,PIB,h=.75,pas=.8)
    bx(B,SOL,x0+.1,x1-.1,y0+.1,y1-.1,z1-.05,z1,PLF,'z');B.bloc(SOL,x0,x1,y0,y1,z1-.05,z1+.15,'xXyYzZ');toit_m(B,Q,z1+.14,st,{i:luc for i in range(4)},int(z),fl,1.35,1.6,.5)
    chem(B,x0+1.7 if cote=='E' else x1-1.7,(y0+y1)/2,z1+2.6,3.3);garde(B,[(T[0],T[2]+1.2,z),(T[0],T[3],z),(T[1],T[3],z),(T[1],T[2],z)],1.05,VERT,plinthe=False)
    if B.pres: lampe(B,((x0+x1)/2,(T[2]+y0)/2,z1-.05),.35);cartons(B,x0+1.1 if cote=='E' else x1-1.1,y1-1.1,z,15,0)
def frise(B,r,L,y0,y1,st):
    """the band under the eaves: brick panels between stone posts, set forward so that it takes the light"""
    Y_=np.linspace(y0,y1-.12,3);n=max(2,round(L/1.7))
    for j in range(n):
        for a,b_ in zip(Y_,Y_[1:]): B.face(r,[(L*j/n,a,.035),(L*(j+1)/n,a,.035),(L*(j+1)/n,b_,.035),(L*j/n,b_,.035)],PEI,CB)
    B.loin or [_bo(B,r,max(0,L*j/n-.13),min(L,L*j/n+.13),y0,y1-.1,.0,.09,st['pierre'],'xXZ') for j in range(n+1)]
def oculus(B,r,x,y,d=.8):
    """a round vent: stone ring, green slats"""
    if B.loin: return
    n=16 if B.pres else 8;W=[2*math.pi*i/n for i in range(n)];c=lambda k,z:[(x+k*d/2*math.cos(w),y+k*d/2*math.sin(w),z) for w in W];O,I,J=c(1.36,.09),c(1.,.09),c(1.36,.0);K=c(1.02,.03)
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O[i],O[j],I[j]],PIB);B.face(r,[O[i],J[i],J[j],O[j]],PIB);B.face(r,[K[i],K[j],(x,y,.03)],PEI,VB)
    B.pres and [_bo(B,r,x-math.sqrt(max(.01,d*d/4-v*v))+.02,x+math.sqrt(max(.01,d*d/4-v*v))-.02,y+v-.012,y+v+.03,.03,.07,PEI,'yYZ',VB) for v in np.arange(-d/2+.08,d/2-.05,.1)]
def lucarne_c(B,x,s,yy,H,m,st,num,w=1.05,h=1.1):
    """a dormer that stops at the slates: nothing of it shows in the attic"""
    r=R((x,s*yy,0.),(-s,0,0),(0,0,1));z0=H(yy);q=w/2+.18;zs=z0+.28;zt=zs+h+.1;f=zt+.6;o=q+.14;ze=zt-.08;A=lambda u,v,d:r.p(u,v,-d);dep=lambda v:(v-z0)/m
    if not B.loin: [_bo(B,r,a,b_,z0-.02,zt,-.1,0,PEI,'xXZ',CB) for a,b_ in((-q,-w/2),(w/2,q))];_bo(B,r,-q,q,z0-.06,zs,-.03,.05,PEI,'xXYZ',CB);_bo(B,r,-w/2,w/2,zs+h,zt,-.1,0,PEI,'yZ',CB)
    FA.fenetre(B,r,(-w/2,w/2,zs,zs+h),dict(st,linteau=''),num,ep=.1);B.face(r,[(-q,zt,0),(q,zt,0),(0,f-.06,0)],PEI,CB)
    for g in(-1,1): _tri(B,[A(g*q,z0,0),A(g*q,zt,0),A(g*q,zt,dep(zt))],ARD,0,np.array(r.x)*g);_tri(B,[A(g*o,ze,-.16),A(0,f,-.16),A(0,f,dep(f)),A(g*o,ze,dep(ze))],ARD,0,np.array(r.x)*g*.6+np.array([0,0,1.]));B.pres and B.barre(A(g*o,ze-.02,-.14),A(0,f-.02,-.14),r.z,.05,.13,PEI,CB,False)
_mur_m0=mur_m
def lambris(B,r,x0,x1,z,h,d,s):
    """green panelling with its cream cap, on the front (s=1) or the back (s=-1) of a wall"""
    if x1-x0<.12: return
    a,b_=(d,d+.03) if s>0 else (d-.03,d);f='Z' if s>0 else 'z';_bo(B,r,x0,x1,z,z+h,a,b_,PEI,'xXY'+f,VB);_bo(B,r,x0,x1,z+h,z+h+.06,*((d,d+.05) if s>0 else (d-.05,d)),PEI,'xXyY'+f,CB)
    if B.pres:
        n=max(1,round((x1-x0)/.8));c,e=(d+.03,d+.045) if s>0 else (d-.045,d-.03)
        for i in range(n): u,v=x0+(x1-x0)*i/n+.07,x0+(x1-x0)*(i+1)/n-.07;v-u>.15 and h>.5 and _bo(B,r,u,v,z+.16,z+h-.09,c,e,PEI,'xXyY'+f,VB)
def mur_m(B,p,q,z0,z1,m,T=(),ep=.2,g=0,mi=None,lint=True):
    """an inner wall with its panelling and its green door frames"""
    _mur_m0(B,p,q,z0,z1,m,T,ep,g,mi,lint)
    if B.loin: return
    r,L=repere(p,q);x=0.
    for o in sorted(o for o in T if o[2]<z0+.3)+[(L,L,0,0)]: [lambris(B,r,x,min(L,o[0]-.09),z0,.92,0. if s>0 else -ep,s) for s in(1,-1)];x=o[1]+.09
    for o in T: [_bo(B,r,*k,-ep-.03,.03,PEI,'xXyYzZ',VB) for k in((o[0]-.09,o[0],o[2],o[3]),(o[1],o[1]+.09,o[2],o[3]),(o[0]-.09,o[1]+.09,o[3],o[3]+.1))]
def porte_p(B,r,o,g=1):
    """the stone frame of a plain door, and its lantern"""
    if B.loin: return
    [_bo(B,r,*k,-.02,.1,PIB) for k in((o[0]-.24,o[0],o[2],o[3]),(o[1],o[1]+.24,o[2],o[3]),(o[0]-.32,o[1]+.32,o[3],o[3]+.28))];g and FA.lanterne_mur(B,r,o[1]+.55,o[2]+1.95)
def comble(B,n,z,P,T,st,genou=1.2,h=3.5,luc=1,lant=False,che=None):
    """a real attic under a gable roof: brick gables with a window, knee walls, dormers, green barge boards. The stairs arrive inside"""
    x0,x1,y0,y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P);Y=(y1-y0)/2;g=z+genou;m=h/Y;H=lambda y:g+h-m*abs(y);o=.45;w=.62;yb,yt=z+.95,z+2.55
    for s,x in((-1,x0),(1,x1)):
        r,L=repere((x,s*y0) if s>0 else (x,y1),(x,s*y1) if s>0 else (x,y0));u=lambda a:a+Y      # a : -Y..Y le long du mur
        pcs=[[(-Y,z),(-w,z),(-w,H(w)),(-Y,g)],[(w,z),(Y,z),(Y,g),(w,H(w))],[(-w,z),(w,z),(w,yb),(-w,yb)],[(-w,yt),(w,yt),(w,H(w)),(0,H(0)),(-w,H(w))]]
        for Q in pcs: B.face(r,[(u(a),v,0) for a,v in Q],st['mur']);B.face(r,[(u(a),v,-EP) for a,v in Q[::-1]],ENT);B.bute([np.array(r.p(u(a),v,0)) for a,v in Q]);B.bute([np.array(r.p(u(a),v,-EP)) for a,v in Q])
        q=(u(-w),u(w),yb,yt)
        if B.loin: FA.vitre(B,r,*q,.02,(2,3))
        else: B.tableau(r,*q,EP,st['mur'],0,True);fen2(B,r,q,st,(3,3),s>0);[_bo(B,r,a,b_,yb,yt,-.01,.05,st['pierre'],'xXZ') for a,b_ in((q[0]-.16,q[0]),(q[1],q[1]+.16))]
        for e in(-1,1): B.barre(r.p(u(e*(Y+o)),H(Y+o)-.02,.42),r.p(u(0),H(0)-.02,.42),r.z,.26,.07,PEI,VB);B.loin or [B.barre(r.p(u(e*a),H(a)-.55,.02),r.p(u(e*a),H(a)-.12,.42),r.x,.07,.09,PEI,VB,False) for a in(Y-.3,Y*.5)]
        B.loin or (_bo(B,r,0,L,z-.12,z+.1,-.02,.09,st['pierre'],'xXyYZ'),epi(B,*r.p(u(0),0,.42)[:2],H(0)+.05,1.1))
    for i,(p,q) in(((0,((x0,y0),(x1,y0)))),(1,((x1,y1),(x0,y1)))):
        r=mur6(B,p,q,z,g,EP,st['mur'],ENT,trous=[]);L=x1-x0;_bo(B,r,-.05,L+.05,z-.12,z+.1,-.02,.09,st['pierre'],'xXyYZ') if not B.loin else None;s=-1 if i==0 else 1;frise(B,r,L,z+.12,g-.02,st);A=lambda x,y,d=0.:(x,s*y,H(y)+d)
        _tri(B,[A(x0-.45,Y+o),A(x1+.45,Y+o),A(x1+.45,0),A(x0-.45,0)],ARD,0,(0,s*m,1.));B.bute([np.array(v,float) for v in(A(x0-.45,Y+o),A(x1+.45,Y+o),A(x1+.45,0),A(x0-.45,0))]);_tri(B,[A(x0-.45,Y+o,-.16),A(x1+.45,Y+o,-.16),A(x1+.45,0,-.16),A(x0-.45,0,-.16)],PLF,0,(0,-s*m,-1.))
        B.barre(A(x0-.45,Y+o+.05,-.03),A(x1+.45,Y+o+.05,-.03),(0,0,1),.16,.14,PEI,VB);nl=luc if isinstance(luc,int) else luc[i]
        for j in range(nl): x=x0+L*(j+.5)/nl;lucarne_c(B,x,s,Y-.3,H,m,st,(j*3+i,3))
    crete(B,(x0-.4,0),(x1+.4,0),H(0));che and chem(B,che[0],che[1],z,H(che[1])-z+1.5)
    if lant:      # un lanternon vitre sur le faitage
        c=(x0+x1)/2;Q=RC(c-.8,c+.8,-.8,.8);zz=H(.8)-.1
        for p,q in zip(Q,Q[1:]+Q[:1]): r,L=repere(p,q);_bo(B,r,0,L,zz,zz+1.75,-.05,0,PEI,'Z',CB);FA.vitre(B,r,.15,L-.15,zz+.75,zz+1.6,.012,(1,3));B.loin or _bo(B,r,-.05,L+.05,zz+1.7,zz+1.85,-.02,.08,PEI,'xXyYZ',VB)
        toit_p(B,Q,zz+1.8,1.5,.72,{},st,0,.3);epi(B,c,0,zz+3.3,1.2)
    garde(B,[(T[0],T[2]+1.2,z),(T[0],T[3],z),(T[1],T[3],z),(T[1],T[2],z)],1.05,VERT,plinthe=False)
    if B.pres: [lampe(B,(x,0,H(0)-.2),.5) for x in((x0+x1)/2-1.5,)];cartons(B,x0+1.6,1.4,z,20,0);x1-T[1]>3 and cartons(B,x1-1.5,-1.2,z,70,0)
def sheds(B,x0,x1,y0,y1,z,n,st,h=2.6):
    """a saw-tooth roof: glass standing on one side, green tin on the other"""
    d=(x1-x0)/n
    for k in range(n):
        a,b_=x0+k*d,x0+(k+1)*d;lo,hi=z+.5,z+h
        for s,y in((-1,y0),(1,y1)): r,L=repere((a,y),(b_,y)) if s<0 else repere((b_,y),(a,y));Q=[(0,z,0),(d,z,0),(d,lo,0),(0,hi,0)] if s<0 else [(0,z,0),(d,z,0),(d,hi,0),(0,lo,0)];B.face(r,Q,st['mur']);B.bute([np.array(r.p(*q)) for q in Q]);t=[Q[3],Q[2]];B.loin or (B.barre(r.p(t[0][0],t[0][1]+.02,.02),r.p(t[1][0],t[1][1]+.02,.02),r.z,.2,.3,PIB),_bo(B,r,-.02,d+.02,z-.1,z+.12,-.02,.1,PIB))
        r,L=repere((a,y1),(a,y0));_bo(B,r,0,L,z,lo,-.2,0,st['mur'],'Z');_bo(B,r,0,L,hi-.12,hi+.06,-.1,.12,PEI,'xXyYzZ',VB);B.bloc(r,0,L,z,hi,-.1,0);m=max(3,round(L/1.1))
        for j in range(m): FA.vitre(B,r,L*j/m+.05,L*(j+1)/m-.05,lo+.05,hi-.14,-.02,(j+k*3,3));B.loin or _bo(B,r,L*j/m-.05,L*j/m+.05,lo,hi-.1,-.06,.05,PEI,'xXZ',VB)
        B.loin or [_bo(B,r,0,L,v,v+.07,-.05,.06,PEI,'yYZ',VB) for v in(lo,(lo+hi)/2)];Q=[(a-.12,y0,hi+.04),(b_,y0,lo+.02),(b_,y1,lo+.02),(a-.12,y1,hi+.04)];_tri(B,Q,PEI,VB,(1.,0,1.6));B.bute([np.array(q,float) for q in Q])
        if B.pres: [B.barre((a-.1,y,hi+.07),(b_,y,lo+.05),(0,0,1),.035,.06,PEI,VB,False) for y in np.arange(y0+.4,y1,.75)]
# ---------- le toit de chaque batiment ----------
def toit_aile(B,n,z,P,T,st):
    if n=='aile_o': pv,rq,c,l=(-14.,-6.,-6.,6.),(-1.6,14.,-6.,6.),'E',{0:4,2:4}
    else: k=13-26/3;pv,rq,c,l=(k,13.,-6.,6.),(-13.,.2,-6.,6.),'W',{0:3,2:3}
    pavillon(B,z,pv,T,st,c);toit_m(B,RC(*rq),z,st,l,3);terrasse(B,P,z,st,[RC(*pv),RC(*rq)]);chem(B,(rq[0]+rq[1])/2+2.,0.,z+3.4,2.2);pots(B,(-5. if n=='aile_o' else 3.3),4.6,z,1,1.2,90,1.4)
def toit_chem(B,n,z,P,T,st):
    Q=[RC(-12,-5.8,-5.5,5.5),RC(.2,12,-5.5,5.5)];toit_m(B,Q[0],z,st,{0:1,2:1,3:3},1);toit_m(B,Q[1],z,st,{2:3,1:2},2);terrasse(B,P,z,st,Q);edicule(B,n,z,T,st,fl=2.6);r,_=repere(P[0],P[1]);fronton(B,r,15.2,21.,z+.06,2.2,st,2.,.95);FA.vitre(B,r,17.6,18.6,z+.75,z+1.95,.03,(4,4));B.loin or [_bo(B,r,*q,-.01,.08,PIB) for q in((17.45,17.6,z+.7,z+2.),(18.6,18.75,z+.7,z+2.),(17.4,18.8,z+1.95,z+2.15),(17.35,18.85,z+.58,z+.75))];chem(B,-8.9,1.2,z+2.9,2.6);chem(B,6.1,1.2,z+2.9,2.6)
    r2,_=repere(P[0],P[1]);FA.oriel(B,r2,18.,BAT[n]['Z'],1,4,dict(st,bois=VB),w=2.9,d=.85,num=5,t=VB)
def toit_tri(B,n,z,P,T,st):
    Q=RC(-6,6,-9,.4);toit_m(B,Q,z,st,{1:2,3:2},4);terrasse(B,P,z,st,[Q]);edicule(B,n,z,T,st,fl=3.);r,_=repere(P[0],P[1]);fronton(B,r,3.2,8.8,z+.06,2.1,st,2.2,1.3,None);horloge(B,r,6.,z+1.6,1.7,.06);chem(B,3.,-4.2,z+3.2,2.4)
def toit_atel(B,n,z,P,T,st): sheds(B,-11.,3.4,-5.5,5.5,z,4,st);terrasse(B,P,z,dict(st),[RC(-11.,3.4,-5.5,5.5)]);edicule(B,n,z,T,st,fl=2.2);chem(B,9.6,3.9,z,4.2)
_cb=lambda **k:lambda B,n,z,P,T,st:comble(B,n,z,P,T,st,**k)
TOITS=dict(aile_o=toit_aile,aile_e=toit_aile,cheminots=toit_chem,tri=toit_tri,atelier=toit_atel,maison=_cb(genou=1.3,h=3.7,luc=(1,2),che=(-2.6,1.2)),lampes=_cb(genou=1.2,h=3.6,luc=1,lant=True),cantine=_cb(genou=1.2,h=3.9,luc=(3,2),che=(-5.4,1.3)),consigne=_cb(genou=1.2,h=3.4,luc=(2,1),che=(-3.4,1.2)));COMB=('maison','lampes','cantine','consigne')
ST['cheminots']['mot']=['fbffnf','fff','ffffff','fff'];MARQ=dict(aile_o=[(2,.5,19.4,2.4),(0,.6,27.4,1.15)],aile_e=[(2,9.2,17.,2.4),(0,.6,25.4,1.15)],consigne=[],tri=[(3,3.,15.,1.6)])
def immeuble(n):
    S=ST[n];Z=BAT[n]['Z'];nb=len(Z)-1;P=[tuple(map(float,p)) for p in BAT[n]['P']]
    def f(B):
        CUR[0]=n;st=FAS[n];xc,ys=S['esc'];T=(xc-1.6,xc+1.6,ys,ys+4.45);sec=S.get('sec');g0=sum(map(ord,n));dalle_poly(B,P,0.,1.2,(),S['sol'],BB,2.6);n.startswith('aile') or trottoir(B,P)
        for k in range(1,nb): dalle_poly(B,P,Z[k],EP,[T],PQ_ if S['sol']==CA else S['sol'],PLF,2.6)
        if n=='aile_o': dalle_poly(B,RC(-14,-6,-6,6),Z[nb],EP,[T],PQ_,PLF,2.6);dalle_poly(B,RC(-6,14,-6,6),Z[nb],EP,[],DL,PLF,2.6)
        elif n=='aile_e': k=13-26/3;dalle_poly(B,RC(k,13,-6,6),Z[nb],EP,[T],PQ_,PLF,2.6);dalle_poly(B,RC(-13,k,-6,6),Z[nb],EP,[],DL,PLF,2.6)
        else: dalle_poly(B,P,Z[nb],EP,[T],PQ_ if n in COMB else DL,PLF,2.6)
        for k in range(nb):
            z,zt=Z[k],Z[k+1]-EP;pd=[]
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                L=math.dist(p,q);mo=(RDCF[n][i] if k==0 else S['mot'][i]).replace('q','v');ext=[]
                if k: mo=''.join('b' if c!='n' and S['balc'](k,i,j,len(mo)) else c for j,c in enumerate(mo))
                if sec and i==sec[0] and k: s=1 if (k-1)%2==0 else -1;c=sec[1]-s*3.2;ext=[(c-.62,c+.62,z,z+2.25)]
                pd+=fac(B,p,q,z,zt,Z[k+1],mo,S,k,g0+i,ext) or []
                if not B.loin:      # le lambris vert au bas des murs de facade, dedans
                    w=L/len(mo);E=sorted([((j+.5)*w-d,(j+.5)*w+d) for j,c in enumerate(mo) for d in[{'d':.78,'b':.78,'D':min(1.6,w*.42)+.03}.get(c,0)] if d]+[e[:2] for e in ext]);r_=repere(p,q)[0];x=EP
                    for a,b_ in E+[(L-EP,L)]: lambris(B,r_,x,a,z,.40 if any(c in 'vG' for c in mo) else .72,-EP,-1);x=max(x,b_)
            volees(B,xc-.775,xc+.775,ys,ys+3.,T[3],z,Z[k+1]-z,1.45,BB)
            for x_,s in((T[0],-1),(T[1],1)):
                if k==0 or (k+s)%3: a_,b_=((x_-.07,T[2]+.1),(x_-.07,T[3])) if s<0 else ((x_+.07,T[3]),(x_+.07,T[2]+.1));mur_m(B,b_,a_,z,zt,(OCB,ENT)[k%2],[],.14,k,lint=False)
                elif k: garde(B,[(x_,T[2],z),(x_,T[3],z)],1.05,VERT,plinthe=False)
            salles(B,n,k,P,z,zt,T,pd,g0%17+k*2,S);B.pres and k%2==0 and B.lampes.append((xc,ys-.8,zt-.3,(1.8,1.6,1.3),7.,False))
        TOITS[n](B,n,Z[nb],P,T,st)
        for i,a,b_,d in MARQ.get(n,()): marquise(B,repere(P[i],P[(i+1)%4])[0],a,b_,3.22,d,pend=d>2)
        if n.startswith('aile') and not B.loin:      # le pavillon se lit du sol au toit : deux chaines de pierre
            for i,u in(((0,8.),(2,20.)) if n=='aile_o' else ((0,26-26/3),(2,26/3))): r,_=repere(P[i],P[(i+1)%4]);_bo(B,r,u-.24,u+.24,-.0,Z[nb],-.02,.12,PIB,'xXZ');_bo(B,r,u-.3,u+.3,-1.2,.7,-.02,.17,PIB)
        B.dedans.append((min(p[0] for p in P),min(p[1] for p in P),max(p[0] for p in P),max(p[1] for p in P),-.1,Z[nb]+(2. if n in COMB else -.3)))
        if n=='aile_o': B.dedans.append((-14,-6,-6,6,Z[nb]-.4,Z[nb]+3.))
        if n=='aile_e': B.dedans.append((13-26/3,-6,13,6,Z[nb]-.4,Z[nb]+3.))
        if sec: p,q=P[sec[0]],P[(sec[0]+1)%4];r,L=repere(p,q);o=r.p(sec[1],0,0);a=math.degrees(math.atan2(-r.x[0],r.x[1]))-90;pose(B,lambda b_:tour_esc(b_,list(Z)[:-1],.03,5.,1.3,VERT),o[0],o[1],0.,a)
    return f
SX=dict(cantine=.72)
def imm(n):
    g=immeuble(n)
    def f(B):
        g(B);P=BAT[n]['P'];z=BAT[n]['Z'][1]
        for i,k,w in SIGNE.get(n,()): r,L=repere(P[i],P[(i+1)%4]);plaque(B,r,k,L*SX.get(n,.5),z+.1,w*.86,VERT,.08)
    return f
# ---------- le grand hall : les deux facades ----------
def front_hall(B,_r,L,i,H,X,Y):
    """three doors under a canopy, three arched windows, stone pilasters, the glass half-moon of the vault, and in front of it a stone gable with the great clock"""
    st=S_GA;P=RC(-X,X,-Y,Y);C=[L/2+s*5.4 for s in(-1,0,1)];D=[(c-1.25,c+1.25,0,2.9) for c in C];F=[(c-1.15,c+1.15,4.75,7.15) for c in C];r=mur6(B,P[i],P[(i+1)%4],0,H,.4,PIR,ENT,trous=sorted(D+F));b=lambda x0,x1,y0,y1,z0,z1,f='xXyYZ',m=PIB,t=0:_bo(B,r,x0,x1,y0,y1,z0,z1,m,f,t);A=lambda *v:tuple(r.p(*v))
    b(0,L,-1.3,.0,-.05,.07,'xXYZ');x=0.
    for d in D+[(L+.28,0)]: b(x,d[0]-.28,0,.68,-.02,.08);x=d[1]+.28
    for u in(.5,L/2-2.7,L/2+2.7,L-.5): b(u-.4,u+.4,0,H-.4,0,.24,'xXZ');b(u-.5,u+.5,0,.8,0,.33);b(u-.5,u+.5,H-.85,H-.5,0,.34)
    for k,(c,d,f) in enumerate(zip(C,D,F)):
        if B.loin: b(c-1.25,c+1.25,0,2.9,.0,.02,'Z',PEI,VB);FA.vitre(B,r,*f,.02,(k,2));continue
        b(c-1.52,c-1.25,0,3.2,-.02,.13);b(c+1.25,c+1.52,0,3.2,-.02,.13);b(c-1.62,c+1.62,2.9,3.2,-.02,.17);B.face(r,[(c-1.25,2.3,-.2),(c+1.25,2.3,-.2),(c+1.25,2.9,-.2),(c-1.25,2.9,-.2)],VE);b(c-1.25,c+1.25,2.24,2.33,-.26,-.14,'yYzZ',PEI,VB)
        for u,s in((c-1.22,1),(c+1.22,-1)): c_,s_=math.cos(math.radians(80)),math.sin(math.radians(80));feuille_v(B,R(r.p(u,0,-.2),r.x*s*c_-r.z*s_,r.y),1.16,2.22,VB)
        fen2(B,r,f,dict(st,linteau='',carreaux=4),(k*2,2),False);b(c-1.42,c-1.15,4.6,7.3,-.02,.1);b(c+1.15,c+1.42,4.6,7.3,-.02,.1);b(c-1.5,c+1.5,4.5,4.72,-.02,.2);b(c-1.42,c+1.42,7.15,7.3,-.02,.1);W=arc_(1.2,.62,8)
        for (a,h),(a2,h2) in zip(W,W[1:]): B.face(r,[(c+a,7.3,.03),(c+a2,7.3,.03),(c+a2,7.3+h2,.03),(c+a,7.3+h,.03)],PEI,VB);B.barre(A(c+a*1.09,7.3+h+.09,.06),A(c+a2*1.09,7.3+h2+.09,.06),r.z,.24,.16,PIB)
        B.pres and [B.barre(A(c,7.32,.05),A(c+u,7.3+v,.05),r.z,.04,.04,PEI,CB,False) for u,v in W[1:-1:2]];b(c-.14,c+.14,7.78,8.2,0,.2)
    b(0,L,3.5,4.25,0,.15,'yYZ');sn(B,r,'gare',L/2,3.88,5.2,.65,.165);FA.corniche(B,r,L,H-.5,PIB,h=.8);W=arc_(X,4.2,14 if B.pres else 7);h0=H+.25
    for (a,h),(a2,h2) in zip(W,W[1:]):
        for s in(1,-1): Q=[A(L/2+a,h0,-.2),A(L/2+a2,h0,-.2),A(L/2+a2,max(h0,H+h2),-.2),A(L/2+a,max(h0,H+h),-.2)];quad(B,Q,tuple(np.array(r.z)*s),VE,bute=s>0)
        B.barre(A(L/2+a,H+h+.12,-.02),A(L/2+a2,H+h2+.12,-.02),r.z,.62,.5,PIB);B.loin or B.barre(A(L/2+a*1.035,H+h+.46,.02),A(L/2+a2*1.035,H+h2+.46,.02),r.z,.12,.66,PEI,VB)
    B.pres and ([B.barre(A(L/2+a,h0,-.16),A(L/2+a,H+h,-.16),r.z,.08,.1,PEI,VB) for a,h in W[1:-1]],B.barre(A(L/2-7.2,H+1.7,-.16),A(L/2+7.2,H+1.7,-.16),r.z,.08,.1,PEI,VB))
    c=L/2;rf=r.a(0,0,.34);fronton(B,rf,c-2.9,c+2.9,H+.3,1.75,st,.8,3.3);b(c-2.9,c+2.9,H+.3,H+.75,.3,.46);b(c-1.62,c+1.62,H+.8,H+3.45,.3,.42);horloge(B,r,c,H+2.12,2.35,.42);sn(B,R(r.p(c,H+2.12,-.5),-r.x,r.y),'horloge',0,0,2.2,None,.02);epi(B,*r.p(c,0,.2)[:2],H+5.55,1.5)
    for u in(.5,L-.5): b(u-.5,u+.5,H+.3,H+1.2,-.6,.3,'xXyYzZ');B.tour(A(u,H+1.2,-.15),[(.14,0),(.3,.12),(.4,.5),(.24,.85),(.08,.98),(.12,1.1),(0,1.3)],PIB,10 if B.pres else 6)
    marquise(B,r,1.05,L-1.05,3.3,3.2 if i==2 else 1.15,pend=i==2)
    if B.pres: [FA.lanterne_mur(B,r.a(0,0,.24),u,2.35) for u in(.5,L/2-2.7,L/2+2.7,L-.5)]
def coiffe(B,r,w,z,i):
    """one side of the pointed slate cap of the clock tower, with its dormer"""
    a,b_,t=r.p(-.6,z+3.95,.6),r.p(w+.6,z+3.95,.6),np.array([0,0,z+10.4]);_tri(B,[a,b_,t],ARD,0,np.array(r.z)+np.array([0,0,.5]));B.bute([np.array(a),np.array(b_),t]);B.loin or B.barre(np.array(a)+[0,0,.03],t,(0,0,1),.16,.08,PEI,VB);v=r.p(w/2,0,.12);FA.lucarne(B,(v[0],v[1]),(r.z[0],r.z[1]),z+4.75,w=.85,h=1.05,prof=1.25,st=S_GA,num=(i,3),t=CB)
    if i==0: B.dedans.append((-3.5,-3.5,3.5,3.5,z-.1,z+3.6))
def toit_poste(B,Z):
    z=Z[2]-.28;toit_p(B,RC(-4.5,4.5,-2.4,2.4),z+.02,1.8,2.15,{},S_AT,0,.85);bx(B,SOL,-5.3,5.3,-3.2,3.2,z-.04,z+.02,W_,'z');B.bloc(SOL,-5.2,5.2,-3.1,3.1,z-.04,z+.05,'xXyYzZ');chem(B,2.9,.7,z+.7,1.7);crete(B,(-2.3,0),(2.3,0),z+1.85);[epi(B,x,0,z+1.85,1.) for x in(-2.35,2.35)]
    B.loin or [B.barre((x,s*2.45,z-.75),(x,s*3.1,z-.05),(1,0,0),.07,.09,PEI,VB,False) for x in(-4.3,-1.5,1.5,4.3) for s in(-1,1)]
def fen_i(B,r,o,j):
    """a big workshop window: iron grid, arch in stone, sill ; a plain door gets its stone frame"""
    if o[2]<.5: return porte_p(B,r,o)
    if B.loin: return
    fen(B,r,o,VERT,False,.35,j,None,2);B.pres and [_bo(B,r,o[0]+.05,o[1]-.05,h,h+.05,-.25,-.16,PEI,'yYzZ',VB) for h in np.arange(o[2]+.75,o[3]-.3,.75)];FA.linteau(B,r,o,S_AT);_bo(B,r,o[0]-.12,o[1]+.12,o[2]-.16,o[2],-.02,.12,PIB)
def murs_depot(B,r,L,i):
    """what makes the long walls of the goods hall live: round vents, lanterns, boxes, the name of the hall"""
    if i==0:
        [oculus(B,r,x,4.3) for x in(3.2,9.2,15.1,26.5,32.7)];FA.lanterne_mur(B,r,22.2,2.35);FA.coffret(B,r,22.6,1.1,haut=4.9);FA.descente(B,r,6.75,.1,5.0,VB);FA.descente(B,r,29.05,.1,5.0,VB);plaque(B,r,'colis',20.7,4.3,2.9,VERT,.05);FA.grille(B,r,17.4,.3,.5,.4)
    if i==2: [oculus(B,r,x,4.35,.7) for x in(2.,13.8,26.3)];[FA.lanterne_mur(B,r,x,2.75) for x in(9.6,22.3 if False else 17.4,34.6)]
    if i in(1,3): [_bo(B,r,u,v,0,5.2,0,.16,PIB,'xXZ') for u,v in((0,.5),(L-.5,L))]
def toit_depot(B,X,Y,H):
    m=2.3/5.3;z=lambda y:H+2.42-m*y if y<=Y else H+.12-(y-Y)*.12;lanterneau(B,-9.,9.,0.,H+2.1,S_AT,1.8,1.);S_AT_=S_AT
    if B.loin: return
    for s in(-1,1):
        ye=Y+(2.6 if s>0 else .5);[B.barre((x,s*(Y+.5),z(Y)-.05),(x,0,H+2.44),(1,0,0),.3,.1,PEI,VB) for x in(-X-.4,X+.4)];B.barre((-X-.4,s*ye,z(ye)),(X+.4,s*ye,z(ye)),(0,0,1),.12,.16,PEI,VB)
        B.pres and [B.barre((x,s*a,z(a)+.035),(x,s*b_,z(b_)+.035),(0,0,1),.035,.07,PEI,VB,False) for x in np.arange(-X-.3,X+.4,.66) for a,b_ in((.0,1.6),(3.1,Y),(Y,ye))]
def ecrit(P,f): import batir as b;P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN})
