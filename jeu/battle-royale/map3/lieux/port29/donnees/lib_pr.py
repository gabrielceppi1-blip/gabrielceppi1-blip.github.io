"""lib_pr.py : outils de PORT-ROUILLE au-dessus de lib_vt / kit_bf / kit31 : toles de marine, beton mouille, filets, murs a ouvertures, escaliers en zigzag, coques."""
from lib_vt import *
from lib_vt import _v,_m
SP='ind_signes_pr'
def _p(n,k,r='tf_peint',arm=None,ru=.85):
    m='ind_pr_'+n;MATV[m]=dict(couleur='pr_%s_col.webp'%n,relief=r+'_nor.webp',rugosite_metal=(arm or r+'_arm')+'.webp',rugosite=ru,metal=0.,verre=False);COTE[m]=k;return m
ROU,TUR,TU2,BLC,BL2,JAU,ORG,VRT,PON,MAR=[_p(n,k) for n,k in(('rouge',5.3),('turq',7.3),('turq2',5.1),('blanc',5.9),('blanc2',4.1),('jaune',4.7),('orange',6.7),('vert',2.9),('pont',3.1),('marine',4.3))];QUA=_p('quai',6.,'bf_banche','pr_quai_arm',1.);ALG=_p('algue',3.,'bf_banche');FIL_=_p('filet',1.5,'tf_chaux',None,1.)
MATV[SP]=dict(couleur='pr_signes_col.webp',rugosite=.8,metal=0.,verre=False);COTE[SP]=1.;base.SANS=tuple(base.SANS)+(SP,)
CP=dict(halvard=(0,0,1024,128),port=(0,128,1024,128),criee=(0,256,512,128),capi=(512,256,512,128),h4=(0,384,512,128),douane=(512,384,512,128),filets=(0,512,512,128),cale=(512,512,512,128),tirant=(0,640,64,256),mouil=(128,640,256,128),glace=(384,640,256,128),prix=(640,640,256,256),n1=(128,768,512,64),n2=(128,832,512,64),n3=(128,896,512,64),q1=(896,640,128,64),q2=(896,704,128,64),q3=(896,768,128,64),q4=(896,832,128,64),train=(640,896,384,64),r1=(0,960,256,64),r2=(256,960,256,64),raies=(512,960,512,64))
def es(B,r,k,x,y,w,h=None,dz=.014):
    a,b_,cw,ch=CP[k];h=h or w*ch/cw
    if B.loin and w*h<3 or B.moyen and w*h<.3: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+cw-1)/1024,(b_+ch-1)/1024;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SP,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def enseigne(B,r,k,x,y,w,ep=.07): h=w*CP[k][3]/CP[k][2];B.boite(r,x-w/2-.05,x+w/2+.05,y-h/2-.05,y+h/2+.05,.0,ep,PE,"xXyYZ",SOMBRE);es(B,r,k,x,y,w,dz=ep+.006)
def b3(B,x0,x1,y0,y1,z0,z1,m,f="xXyYZ",t=0,c=True,ch=0.): B.boite(SOL,x0,x1,y0,y1,z0,z1,m,f,t,ch=ch if B.pres else 0.);c and B.pres and B.bloc(SOL,x0,x1,y0,y1,z0,z1,"xXyYZ" if 'z' not in f else "xXyYzZ")
def tub(B,P,r,t=0,m=PE,n=8,col=False): B.tube([V3(*p) for p in P],r,m,n if B.pres else 5,t);col and B.pres and [B.bute_barre(V3(*p),V3(*q),max(.06,r)) for p,q in zip(P,P[1:])]
def murs4(B,X0,X1,Y0,Y1,z0,z1,T,me,mi=None,ep=.2,te=0,ti=0,tf=BL_,g=0,hab=True,sauf='',volet=None,croise=1,saleté=True,soc=None):
    """four walls; T[side]: openings (a, b, z0, z1) in the true x or y of the building. a sill above 40 cm: a window (a 5th value: 'v' empty hole, 'o' open leaves)"""
    out={}
    for i,(c,p,q) in enumerate((("s",(X0,Y0),(X1,Y0)),("e",(X1,Y0),(X1,Y1)),("n",(X1,Y1),(X0,Y1)),("w",(X0,Y1),(X0,Y0)))):
        if c in sauf: continue
        lg=math.dist(p,q);cv=dict(s=lambda a:a-X0,e=lambda a:a-Y0,n=lambda a:X1-a,w=lambda a:Y1-a)[c];t=sorted([(*sorted((cv(o[0]),cv(o[1]))),*o[2:]) for o in T.get(c,[])],key=lambda o:o[0]);r,_=repere(p,q);out[c]=r;mur(B,p,q,z0,z1,ep,me,mi or me,te,ti,trous=[o[:4] for o in t]) if t else mur(B,p,q,z0,z1,ep,me,mi or me,te,ti)
        for k,o in enumerate(t):
            if o[2]>z0+.4 and not(len(o)>4 and o[4]=='v'): fen(B,r,o[:4],tf,len(o)>4 and o[4]=='o' or (k+i+g)%5==0,ep,k+g,volet,croise)
            elif o[2]<=z0+.4 and not B.loin: [B.boite(r,u,u+.09,z0,o[3]+.09,-ep-.02,.04,PE,"xXyYZz",tf) for u in(o[0]-.09,o[1])];B.boite(r,o[0],o[1],o[3],o[3]+.09,-ep-.02,.04,PE,"yYZz",tf)
        if soc: B.loin or [B.boite(r,a,b_,z0-.02,z0+soc,0,.03,MB,"xXYZ") for a,b_ in _libres(lg,[o for o in t if o[2]<z0+soc])]
        if saleté and not B.loin: sale2(B,r,lg,z0,z1,g+i,[o[:4] for o in t])
        if hab and not B.loin: habille(B,r.a(0,z0,0),lg,[(o[0],o[1],o[2]-z0,o[3]-z0) for o in t],g+i*2,z1-z0-.2,False)
    return out
def _libres(L,t):
    o=[];x=0.
    for q in sorted(t):
        if q[0]-x>.1: o.append((x,q[0]))
        x=max(x,q[1])
    if L-x>.1: o.append((x,L))
    return o
def zig(B,x0,y0,z0,z1,n,L,w=1.35,t=JAUNE,ts=SOMBRE,fin=True,pal=1.25,mat=LM,ext=True):
    """n steel flights going back and forth along x: the first at y0, the next at y0+w+.12; landings at both ends. gives where one arrives"""
    h=(z1-z0)/n;y1=y0+w+.12
    for k in range(n):
        zk=z0+k*h;s=1 if k%2==0 else -1;y=y0 if s>0 else y1;B.escalier((x0 if s>0 else x0+L,y,zk),(s,0),L,h,w,t,ts,marche=.19 if B.pres else .5,gardes=(1,1),dessous=k==0 and z0<.5)
        if k<n-1 or fin:
            a,b_=(x0+L,x0+L+pal) if s>0 else (x0-pal,x0);B.tablier(a,y0-w/2,b_,y1+w/2,zk+h,mat,.12);e=b_-.04 if s>0 else a+.04
            if ext or k<n-1: garde(B,[(x0+L+.02 if s>0 else x0-.02,y0-w/2+.04,zk+h),(e,y0-w/2+.04,zk+h),(e,y1+w/2-.04,zk+h),(x0+L+.02 if s>0 else x0-.02,y1+w/2-.04,zk+h)] if k<n-1 else [(e,y0-w/2+.04,zk+h),(e,y1+w/2-.04,zk+h)],1.05,t,plinthe=False)
    return y1
def tour_z(B,x0,y0,z0,z1,n,L,w=1.35,t=JAUNE,pal=1.25):
    """the posts that carry an outside stair (none in front of the way out, on the y0 side)"""
    h=y0-w/2;b_=y0+w*1.5+.12
    for x,Y in((x0-pal-.05,(h,b_)),(x0-.05,(b_,)),(x0+L+.05,(h,b_)),(x0+L+pal+.05,(h,b_))):
        for y in Y: b3(B,x-.05,x+.05,y-.05,y+.05,z0-.3,z1,PE,"xXyY",t)
def treil(B,p,q,w,n,t,m=JAU,h=None):
    """a lattice girder between two points"""
    p,q=V3(*p),V3(*q);L=np.linalg.norm(q-p);e=(q-p)/L;s=np.cross(e,(0,0,1));s=N3(s) if np.linalg.norm(s)>.1 else V3(1,0,0);u=np.cross(s,e);h=h or w;C=[(a*w/2,b_*h/2) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))];f=lambda k,c:p+e*L*k+s*c[0]+u*c[1]
    [B.tube([f(0,c),f(1,c)],.09,m,6 if B.pres else 4,t) for c in C]
    if not B.loin:
        for i in range(n):
            for a,b_ in zip(C,C[1:]+C[:1]): B.tube([f(i/n,a),f((i+1)/n,b_)] if i%2 else [f(i/n,b_),f((i+1)/n,a)],.045,m,4,t);B.pres and B.tube([f((i+1)/n,a),f((i+1)/n,b_)],.035,m,4,t)
    B.pres and B.bute_barre(p,q,w*.8)
def coque_b(B,L,W,H,mb,mh,t=0,ta=BL_,pont=.62,zf=.30,ep=.06,trou=None):
    """a fishing hull, bow at +x, keel at z = 0: sections lofted, a band of another colour, the deck, a rail round it"""
    ns=14 if B.pres else 8 if B.moyen else 5;S_=[]
    for i in range(ns+1):
        f=i/ns;x=-L/2+L*f;b_=W/2*(1-max(0,(f-.45)/.55)**2.3)*(.80+.20*min(1,f/.25));sh=H*(1+.42*max(0,(f-.35)/.65)**2+.07*(1-min(1,f/.3)));k=.0 if f<.8 else (f-.8)/.2*.35*H;x2=x+(.10*L*max(0,(f-.6)/.4)**2);S_.append((x,x2,b_,sh,k))
    def ring(s): x,x2,b_,sh,k=s;return [(x,0.,k),(x+(x2-x)*.25,b_*.52,k+zf*.55),(x+(x2-x)*.5,b_*.86,H*.42+k*.4),(x+(x2-x)*.8,b_*.97,sh*.74),(x2,b_,sh)]
    R_=[ring(s) for s in S_]
    for sg_ in(1,-1):
        for i in range(ns):
            for j in range(4):
                if trou and sg_<0 and j==3 and trou[0]<(S_[i][0]+S_[i+1][0])/2<trou[1]: continue
                a,b_,c,d=[(p[0],p[1]*sg_,p[2]) for p in(R_[i][j],R_[i+1][j],R_[i+1][j+1],R_[i][j+1])];m_,t_=(mb,0) if j<2 else (mh,t) if j<3 else (PE,ta);quad(B,[a,b_,c,d],(0,sg_,-.25 if j<2 else 0),m_,t_)
                if j==3: quad(B,[(p[0],p[1]*sg_*.965,p[2]) for p in(R_[i][3],R_[i+1][3],R_[i+1][4],R_[i][4])],(0,-sg_,.1),PE,ta)
        [B.tube([V3(p[4][0],p[4][1]*sg_,p[4][2]) for p in K],.05,W_,6 if B.pres else 4,0) for K in(([R_] if not trou or sg_>0 else [[p for p,q in zip(R_,S_) if q[0]<=trou[0]+.4],[p for p,q in zip(R_,S_) if q[0]>=trou[1]-.4]])) if len(K)>1]
    s=R_[0];P=[(p[0],p[1],p[2]) for p in s]+[(p[0],-p[1],p[2]) for p in s[::-1][:-1]];[quad(B,[P[0],P[i],P[i+1],P[i+1]],(-1,0,0),mh,t) for i in range(1,len(P)-1)]
    zp=H*.74
    for i in range(ns): a,b_=S_[i],S_[i+1];q=lambda s,g:(s[0]+(s[1]-s[0])*.8,g*s[2]*.955,zp+(s[3]*.74-zp)*.9);quad(B,[q(a,-1),q(b_,-1),q(b_,1),q(a,1)],(0,0,1),W_,0,bute=True)
    if B.pres:
        for i in range(0,ns,1 if trou else 2):
            a,b_=R_[i],R_[min(i+(1 if trou else 2),ns)]
            for g in(1,-1): [B.bute([(p[0],p[1]*g,p[2]) for p in((a[j],b_[j],b_[j+1],a[j+1]) if g<0 else (a[j+1],b_[j+1],b_[j],a[j]))]) for j in(1,2,3) if not(trou and g<0 and j==3 and trou[0]<(S_[i][0]+S_[min(i+1,ns)][0])/2<trou[1])]
        B.bute([P[4],P[3],P[-3],P[-4]]) if len(P)>8 else None
    return zp
def bouee_(B,x,y,z,r=.22,t=ORANGE): B.tour((x,y,z),[(0,0),(r*.7,r*.25),(r,r),(r*.7,r*1.75),(.05,r*2.1),(.05,r*2.5)],PE,10 if B.pres else 6,t)
def anneau_corde(B,x,y,z=0.,r=.5,n=4,t=OCRE): [B.tube([V3(x+r_*math.cos(a),y+r_*math.sin(a),z+.05+i*.075) for a in np.linspace(0,2*math.pi,13 if B.pres else 7)],.045,'ind_toile',5 if B.pres else 3,t) for i in range(n if B.pres else 2) for r_ in(r-.05*(i%2),)]
def casier(B,x,y,z,a=0,t=OCRE):
    r=sols(x,y,z,a);B.boite(r,-.45,.45,-.3,.3,.03,.42,FIL_,"xXyYZ",0)
    if B.pres: [B.boite(r,u-.02,u+.02,-.32,.32,0,.45,W_,"xXyYZ") for u in(-.44,0,.44)];[B.boite(r,-.46,.46,v-.02,v+.02,w,w+.04,W_,"yYZ") for v in(-.31,.31) for w in(.0,.41)]
def caisse_p(B,x,y,z,a,n,t):
    r=sols(x,y,z,a)
    for i in range(n if B.pres else 1): h=.25 if B.pres else .25*n;d=.012*(i%3-1);B.boite(r,-.4+d,.4+d,-.26,.26,i*h+.01,i*h+h-.02,PE,"xXyYZ",t if (i*5+n)%4 else BL_);B.pres and [B.boite(r,-.42+d,.42+d,v,v+.03,i*h+h-.06,i*h+h-.02,PE,"yYZz",t) for v in(-.275,.245)]
def poissons(B,r,x0,x1,y0,y1,z,g=0,n=10,t=CIELP):
    if not B.pres: return
    q=random.Random(g)
    for i in range(n): x,y,a=q.uniform(x0+.12,x1-.12),q.uniform(y0+.06,y1-.06),q.uniform(-.5,.5)+(0 if q.random()<.6 else 3.14);l=q.uniform(.16,.26);s=r.a(x,y,z+.012+i*.0015).rz(a);B.face(s,[(-l,0),(-l*.3,-.05),(l*.6,-.04),(l,0),(l*.6,.045),(-l*.3,.05)],PE,q.choice((GRIS,CIELP,t,ROSE)));B.face(s,[(-l*1.35,-.05),(-l*.9,0),(-l*1.35,.05)],PE,GRIS)
