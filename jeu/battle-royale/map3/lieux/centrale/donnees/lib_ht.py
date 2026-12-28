"""lib_ht.py : outils de HAUTE-TENSION au-dessus de lib_pr : coques de tours, escaliers et paliers en rond, facades de plan quelconque, cage d'escalier, vantaux, transformateur, signes."""
from lib_pr import *
from lib_pr import _libres
MARINE_,TURQ=BLEU,18
TC,TBR,SH='ind_ht_tour','ind_ht_bande','ind_ht_signes'
for n_,c_ in((TC,'tour'),(TBR,'bande')): MATV[n_]=dict(couleur='ht_%s_col.webp'%c_,relief='bf_banche_nor.webp',rugosite_metal='bf_banche_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[n_]=6.
MATV[SH]=dict(couleur='ht_signes_col.webp',rugosite=.8,metal=0.,verre=False);COTE[SH]=1.;base.SANS=tuple(base.SANS)+(SH,)
CJ,CC,CB,CM,CW=['ind_ht_crepi_'+c for c in('jaune','corail','bleu','menthe','blanc')];CRS=CC
for c_ in('jaune','corail','bleu','menthe','blanc'): MATV['ind_ht_crepi_'+c_]=dict(couleur='ht_crepi_%s_col.webp'%c_,relief='bf_banche_nor.webp',rugosite_metal='bf_banche_arm.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_ht_crepi_'+c_]=4.2
CH=dict(nom=(0,0,1024,160),danger=(0,160,192,192),mort=(192,160,384,192),controle=(576,160,448,96),bureaux=(576,256,448,96),atelier=(0,352,512,96),cantine=(512,352,512,96),**{'n%d'%(i+1):(i*128,448,128,128) for i in range(3)},**{'t%d'%(i+1):(384+i*128,448,128,64) for i in range(5)},bois=(384,512,320,64),accueil=(704,512,320,64),**{'e%d'%i:(i*256,576,256,160) for i in range(4)},pup=(0,736,512,128),eau=(512,736,512,64),sortie=(512,800,256,64),volts=(768,800,256,64),raies=(0,864,512,64),grimper=(512,864,512,64),kw=(0,928,512,96),menu=(512,928,512,96))
def eh(B,r,k,x,y,w,h=None,dz=.014):
    a,b_,cw,ch=CH[k];h=h or w*ch/cw
    if B.loin and w*h<3 or B.moyen and w*h<.3: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+cw-1)/1024,(b_+ch-1)/1024;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SH,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def pan(B,r,k,x,y,w,ep=.07,t=SOMBRE): h=w*CH[k][3]/CH[k][2];B.boite(r,x-w/2-.05,x+w/2+.05,y-h/2-.05,y+h/2+.05,.0,ep,PE,"xXyYZ",t);eh(B,r,k,x,y,w,dz=ep+.006)
def trou_sol(B,X0,X1,Y0,Y1,z,T,m=W_,mb=None,ep=.24): plancher(B,X0,X1,Y0,Y1,z,ep,m,mb=mb or m,trous=T)
po_=lambda a,r,z:(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),z)
def coque(B,rf,n,Z,mo,mi=None,ep=.28,sauf=(),top=None,bute=True):
    """a shell of revolution, n sides, side k looks at 360 k / n; rf(z): radius; mo(j): matter of the ring j; sauf: {(k, j)} holes; top(angle): where it is cut"""
    f=(lambda z:rf(z)) if callable(rf) else (lambda z:rf);mm=mo if callable(mo) else (lambda j:mo);per=round(2*math.pi*f(Z[0])/COTE[mm(0)])*COTE[mm(0)]
    for k in range(n):
        a,b_=360*(k-.5)/n,360*(k+.5)/n
        for j,(z0,z1) in enumerate(zip(Z,Z[1:])):
            if (k,j) in sauf: continue
            q=[(a,z0),(b_,z0),(b_,z1),(a,z1)];q=[(g,min(z,top(g))) for g,z in q] if top else q
            if top and max(abs(q[3][1]-q[0][1]),abs(q[2][1]-q[1][1]))<.05: continue
            for s_,e,m in((1,0.,mm(j)),(-1,ep,mi or mm(j))):
                P=[po_(g,f(z)-e,z) for g,z in q];c=COTE[m];U=np.array([(g/360*per,-z) for g,z in q])/c;sl=(f(z0)-f(z1))/max(z1-z0,.1);N=np.array([(s_*math.cos(math.radians(g)),s_*math.sin(math.radians(g)),s_*sl) for g,_ in q]);N/=np.linalg.norm(N,axis=1)[:,None];X=[(0,1,2),(0,2,3)] if s_>0 else [(0,2,1),(0,3,2)];X=[x for x in X if np.linalg.norm(np.cross(np.subtract(P[x[1]],P[x[0]]),np.subtract(P[x[2]],P[x[0]])))>1e-4];B.tri(m,np.array(P),N,U,0,X)
                if bute and B.pres and (e==0 or z0<12 or ep>.4): B.bute(P if s_>0 else P[::-1])
            up=top or j==len(Z)-2 or (k,j+1) in sauf
            if up: P=[po_(q[3][0],f(q[3][1]),q[3][1]),po_(q[2][0],f(q[2][1]),q[2][1]),po_(q[2][0],f(q[2][1])-ep,q[2][1]),po_(q[3][0],f(q[3][1])-ep,q[3][1])];quad(B,P,(0,0,1),mi or mm(j),bute=B.pres)
            for kk,g,s_ in(((k-1)%n,a,-1),((k+1)%n,b_,1)):
                if (kk,j) in sauf: t_=math.radians(g);quad(B,[po_(g,f(z0),z0),po_(g,f(z0)-ep,z0),po_(g,f(z1)-ep,z1),po_(g,f(z1),z1)],(-math.sin(t_)*s_,math.cos(t_)*s_,0),mi or mm(j),bute=B.pres)
def pal_c(B,r0,r1,a0,a1,z,m=LM,mb=PE,ep=.12,t=0,bute=True):
    """a floor, part of a ring"""
    n=max(1,round(abs(a1-a0)/(15 if B.pres else 30)))
    for i in range(n):
        a,b_=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;Q=[po_(a,r0,z),po_(a,r1,z),po_(b_,r1,z),po_(b_,r0,z)] if r0>.05 else [po_(a,0,z),po_(a,r1,z),po_(b_,r1,z)];quad(B,Q,(0,0,1),m,t,bute=bute);g=math.radians((a+b_)/2)
        if ep:
            D=[(x,y,z-ep) for x,y,_ in Q];quad(B,D,(0,0,-1),mb,SOMBRE if mb==PE else 0,bute=bute);quad(B,[po_(a,r1,z-ep),po_(b_,r1,z-ep),po_(b_,r1,z),po_(a,r1,z)],(math.cos(g),math.sin(g),0),mb,SOMBRE if mb==PE else 0);r0>.05 and quad(B,[po_(a,r0,z-ep),po_(b_,r0,z-ep),po_(b_,r0,z),po_(a,r0,z)],(-math.cos(g),-math.sin(g),0),mb,SOMBRE if mb==PE else 0)
def garde_c(B,r,a0,a1,z,t=JAUNE,h=1.05): n=max(1,round(abs(a1-a0)/15));garde(B,[po_(a0+(a1-a0)*i/n,r,z) for i in range(n+1)],h,t,plinthe=False)
def esc_c(B,r1,w,a0,a1,z0,z1,t=JAUNE,ri=True,re=False,m=LM,mu=None):
    """a stair that follows a round wall: r1 outer radius (number or function of z)"""
    f=r1 if callable(r1) else (lambda z:r1);n=max(2,round((z1-z0)/(.19 if B.pres else .5)));A=lambda s:a0+(a1-a0)*s;H=lambda s:z0+(z1-z0)*s
    if not B.loin:
        for i in range(n):
            a,b_,z=A(i/n),A((i+1)/n),H((i+1)/n);R1=f(z);R0=R1-w;zp=H(i/n);quad(B,[po_(a,R0,z),po_(a,R1,z),po_(b_,R1,z),po_(b_,R0,z)],(0,0,1),m);e=np.array(po_(b_,1,0))-np.array(po_(a,1,0));quad(B,[po_(a,R0,zp-.06),po_(a,R1,zp-.06),po_(a,R1,z),po_(a,R0,z)],tuple(-e),PE,t);B.pres and quad(B,[po_(a,R0,z-.06),po_(a,R1,z-.06),po_(b_,R1,z-.06),po_(b_,R0,z-.06)],(0,0,-1),PE,SOMBRE)
    k=max(2,round(abs(a1-a0)/10))
    for i in range(k):
        s,u=i/k,(i+1)/k;P=[po_(A(s),f(H(s))-w,H(s)),po_(A(s),f(H(s)),H(s)),po_(A(u),f(H(u)),H(u)),po_(A(u),f(H(u))-w,H(u))];B.bute(P);B.bute(P[::-1])
        for d in(-w,0): B.loin or B.barre(V3(*po_(A(s),f(H(s))+d,H(s)-.1)),V3(*po_(A(u),f(H(u))+d,H(u)-.1)),(0,0,1),.06,.28,PE,t,False)
    if mu and not B.loin: [tub(B,[po_(A(i/k),f(H(i/k))-w*.6,H(i/k)-.16),po_(A(i/k),mu(H(i/k))-.2,H(i/k)-.16)],.05,t,PE,5) for i in range(0,k+1,2 if B.pres else 4)]
    for on,d in((ri,-w+.05),(re,-.05)): on and garde(B,[po_(A(i/k),f(H(i/k))+d,H(i/k)) for i in range(k+1)],1.0,t,plinthe=False)
def cage(B,sx,sy,Z,LL,w=1.35,t=JAUNE,ts=SOMBRE,toit=True,gd=True):
    """two flights per storey, always the same shaft; one comes out at x = sx, walking to -x. gives the hole to leave in each floor"""
    h_=(sx-.05,sx+LL+1.3,sy-w/2-.06,sy+w*1.5+.18)
    for k,(z0,z1) in enumerate(zip(Z,Z[1:])):
        zig(B,sx,sy,z0,z1,2,LL,w,t,ts,False,1.2)
        if gd: garde(B,[(h_[0],h_[2],z1),(h_[1],h_[2],z1),(h_[1],h_[3],z1),(h_[0],h_[3],z1)],1.05,t,plinthe=False);k==len(Z)-2 and garde(B,[(h_[0],h_[2],z1),(h_[0],sy+w/2,z1)],1.05,t,plinthe=False)
    return h_
def cage_murs(B,X0,X1,Y0,Y1,Z,H,cotes,porte,m=CW,t=BLEU,edicule=2.45,ms=CW):
    """a stair well closed on every side: full walls, one framed opening a storey; on the roof a closed hut. cotes: sides to build below the roof (the others are walls of the house); porte = (side, a, b) in the true x or y"""
    C_=dict(s=((X0,Y0),(X1,Y0)),e=((X1,Y0),(X1,Y1)),n=((X1,Y1),(X0,Y1)),w=((X0,Y1),(X0,Y0)))
    for k,z in enumerate(Z):
        haut=k==len(Z)-1;h=edicule if haut else H[k]
        for c in('snew' if haut else cotes):
            p,q=C_[c];T=[]
            if c==porte[0]: a,b_=sorted(abs(v-(p[0] if c in'sn' else p[1])) for v in porte[1:]);T=[(a,b_,z,z+2.3)]
            mur(B,p,q,z,z+h,.15,ms if haut else m,CW,trous=T);r,L=repere(p,q)
            for a,b_,z0,z1 in ([] if B.loin else T): [B.boite(r,u,u+.1,z0,z1+.1,-.19,.04,PE,"xXyYZz",t) for u in(a-.1,b_)];B.boite(r,a,b_,z1,z1+.1,-.19,.04,PE,"yYZz",t)
        if haut: trou_sol(B,X0-.2,X1+.2,Y0-.2,Y1+.2,z+h+.16,(),'ind_vt_toit',CW,.16)
        B.pres and lampe_(B,X0+.9 if porte[1]<(X0+X1)/2 else X1-.9,(Y0+Y1)/2,z+2.2,(1.7,1.6,1.4),6.)
def facades(B,P,z0,z1,DO,me,mi=CW,ep=.24,tf=BL_,lw=1.6,pas=3.1,hw=(.95,2.35),g=0,sans=(),volet=None,hab=True,soc=MB,ouv=5,haut=True):
    """walls along any outline (turning left); DO {edge: [(a, b, z0, z1)]} doors and holes, metres from the first corner; windows find their own place"""
    out=[]
    for i,p in enumerate(P):
        q=P[(i+1)%len(P)];L=math.dist(p,q);r,_=repere(p,q);D_=sorted(DO.get(i,[]));Wd=[]
        if i not in sans and L>2.4:
            n=max(1,int((L-.7)/pas));l=min(lw,L-1.)
            for k in range(n):
                c=L*(k+.5)/n
                if all(c+l/2+.35<d[0] or c-l/2-.35>d[1] for d in D_): Wd.append((c-l/2,c+l/2,z0+hw[0],min(z0+hw[1],z1-.35)))
        T=sorted(D_+Wd);mur(B,p,q,z0,z1,ep,me,mi,0,0,**(dict(trous=[t[:4] for t in T]) if T else {}));out.append(r)
        if B.loin: continue
        for k,t in enumerate(T):
            if t in Wd: fen(B,r,t,tf,(k+i+g)%ouv==0,ep,k+g,volet,1)
            elif t[3]-t[2]>1.9: [B.boite(r,u,u+.09,t[2],t[3]+.09,-ep-.02,.04,PE,"xXyYZz",tf) for u in(t[0]-.09,t[1])];B.boite(r,t[0],t[1],t[3],t[3]+.09,-ep-.02,.04,PE,"yYZz",tf)
        soc and [B.boite(r,a,b_,z0-.25,z0+.42,0,.035,soc,"xXYZ") for a,b_ in _libres(L,[t for t in T if t[2]<z0+.4])]
        sale2(B,r,L,z0,z1,g+i,[t[:4] for t in T],soc is None);hab and L>3 and habille(B,r.a(0,z0,0),L,[(t[0],t[1],t[2]-z0,t[3]-z0) for t in T],g+i*2,z1-z0-.2,False)
        if haut and B.pres: B.boite(r,-.02,L+.02,z1-.16,z1,0,.05,BB,"yYZ")
    return out
def rebord(B,P,z,h=.9,m=BB,ep=.22,t=0,sauf=()):
    """the parapet of a flat roof"""
    for i,p in enumerate(P):
        if i in sauf: continue
        q=P[(i+1)%len(P)];mur(B,p,q,z,z+h,ep,m,m);r,L=repere(p,q);B.loin or B.boite(r,-.05,L+.05,z+h,z+h+.07,-ep-.04,.04,PE,"xXyYzZ",t)
def ht_vantail(w,h,s,t=BLEU):
    """the leaf of a metal door, only the old paint of the game (a new matter would make it invisible in play)"""
    def f(B):
        l=w-.015;X=lambda a,b_:sorted((s*a,s*b_));B.boite(SOL,*X(.0,w-.004),-.03,.03,.01,h-.005,PE,"xXyYzZ",t)
        if not B.loin:
            for e in(-1,1): [B.boite(SOL,*X(a,b_),*sorted((e*.03,e*.042)),c,d,PE,"xXyYzZ",tt) for a,b_,c,d,tt in((.12,l-.1,1.25,h-.3,BL_),(.12,l-.1,.2,.95,CIELP),(.01,l,1.02,1.12,JAUNE))];B.boite(SOL,*X(l-.12,l-.07),*sorted((e*.04,e*.09)),.92,1.2,PE,"xXyYzZ",SOMBRE)
    return f
VANT={'ht_vantail_%d%s'%(round(w*100),c):ht_vantail(w,h,s) for w,h in((.75,2.3),(.8,2.3)) for c,s in(('g',1),('d',-1))}
def double(x,y,z,a,w,h,v):
    '''two leaves in the opening of width w whose middle is (x, y) (same way as FORT-SILENCE, whose doors open in play)'''
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a));n=round(w*50);return [dict(x=round(x-e*c*w/2,3),y=round(y-e*s*w/2,3),z=z,a=a,w=w/2,h=h,s=e,o=95,m='ht_vantail_%d%s'%(n,'g' if e>0 else 'd'),t='metal',d=[round(x,3),round(y,3)],v=v) for e in(1,-1)]
def isol(B,x,y,z,h=1.2,r=.16,t=BRUN,up=True):
    """a string of insulators"""
    n=6 if B.pres else 2;P=[]
    for i in range(n): u=h*i/n;P+=[(r*.45,u),(r,u+h/n*.25),(r*.45,u+h/n*.6)]
    B.tour((x,y,z),P+[(.05,h),(.05,h+.12)],PE,8 if B.pres else 5,t)
def transfo(B,x,y,z=0.,a=0,t=CIELP,k='t1'):
    """a big transformer on its concrete tray: tank, fins, drum of oil, three horns"""
    r=sols(x,y,z,a);bx(B,r,-2.9,2.9,-1.9,1.9,-.6,.28,MB,"xXyYZ",0,True);bx(B,r,-1.7,1.7,-.95,.95,.4,2.75,PE,"xXyYzZ",t,True);bx(B,r,-1.85,1.85,-1.1,1.1,2.72,2.86,PE,"xXyYzZ",BL_)
    if B.loin: bx(B,r,-1.5,1.5,-1.65,1.65,.6,2.5,PE,"xXyYZ",t)
    else:
        for s in(-1,1):
            for x0 in np.arange(-1.55,1.5,.26 if B.pres else .78): bx(B,r,x0,x0+(.07 if B.pres else .5),*sorted((s*.95,s*1.7)),.55,2.5,PE,"xXyYzZ",t)
            [B.tube([r.p(-1.6,s*1.4,h),r.p(1.5,s*1.4,h)],.07,PE,6,t) for h in(.62,2.42)]
    B.bloc(r,-1.6,1.55,-1.7,1.7,.4,2.6,"xXyYZ");B.tube([r.p(-1.9,.55,3.45),r.p(1.2,.55,3.45)],.38,PE,12 if B.pres else 6,BL_,True);B.loin or [bx(B,r,u,u+.1,.45,.65,2.8,3.1,PE,"xXyY",SOMBRE) for u in(-1.4,.7)]
    for u in(-1.1,0.,1.1): p=r.p(u,-.55,2.86);B.loin or isol(B,p[0],p[1],p[2],1.25,.2,(BRUN,ROUGE)[int(abs(x))%2]);p=r.p(u,.05,2.86);B.pres and isol(B,p[0],p[1],p[2],.6,.13,BL_)
    q=R(r.p(1.78,0,0),r.y,r.z);bx(B,r,1.7,2.05,-.5,.5,.6,2.,PE,"xXyYzZ",BL_);eh(B,R(r.p(2.05,0,1.3),r.y,r.z),'danger',0,.2,.5);eh(B,R(r.p(2.05,0,1.3),r.y,r.z),k,0,-.35,.6)
def lampe_(B,x,y,z,c=(1.8,1.45,1.),p=10.): B.lampes.append((x,y,z,c,p,False))
def neon(B,x,y,z,L=1.6,axe='x'):
    d=(L/2,.09) if axe=='x' else (.09,L/2);B.pres and B.boite(SOL,x-d[0],x+d[0],y-d[1],y+d[1],z-.09,z,PE,"xXyYz",BL_);lampe_(B,x,y,z-.2,(1.7,1.6,1.4),9.)
