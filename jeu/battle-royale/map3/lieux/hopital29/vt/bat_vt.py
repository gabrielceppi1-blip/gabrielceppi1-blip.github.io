"""bat_vt.py : les batiments de VERTIGE, d'apres plan_vt.py.  py.sh bat_vt.py [vite] [noms] -> pret/entrepot_vt_<nom>.json/.bin"""
from lib_vt import *
import plan_vt as PV_
BAT,RDCF=PV_.BAT,PV_.RDCF;EP=.26;BATT={}
def batt(n,x,y,z,a): BATT.setdefault(n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=[round(x+.5*math.cos(math.radians(a)),3),round(y+.5*math.sin(math.radians(a)),3)],v='s'))   # d : le milieu de la porte ; [0,0] la mettait au milieu du batiment
dans=lambda P,x,y,m=0.:all((q[0]-p[0])*(y-p[1])-(q[1]-p[1])*(x-p[0])>m*math.dist(p,q) for p,q in zip(P,P[1:]+P[:1]))
def portee(P,x,m=.0):
    """south and north limits of a convex outline at x"""
    Y=[]
    for p,q in zip(P,P[1:]+P[:1]):
        if min(p[0],q[0])-1e-6<=x<=max(p[0],q[0])+1e-6 and abs(q[0]-p[0])>1e-6: Y.append(p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0]))
    return min(Y)+m,max(Y)-m
def reste(p,q,P):
    """parts of the edge p-q that are not on the outline P"""
    L=math.dist(p,q);n=max(2,round(L/.25));I=[];on=lambda x,y:any(float(PV_.dseg(np.array(x),np.array(y),a,b))<.05 for a,b in zip(P,P[1:]+P[:1]))
    for i in range(n):
        f=(i+.5)/n
        if P and on(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f): continue
        if I and abs(I[-1][1]-L*i/n)<1e-6: I[-1][1]=L*(i+1)/n
        else: I.append([L*i/n,L*(i+1)/n])
    return I
def garde_c(B,p,q,z,t,style,ep=.14,h=1.05):
    r,L=repere(p,q)
    if L<.2: return
    if style=='mur': B.boite(r,0,L,z,z+h-.08,-ep,0,CR['blanc'],"xXzZ");B.boite(r,-.03,L+.03,z+h-.08,z+h,-ep-.05,.05,BB,"xXyYzZ");B.bloc(r,0,L,z,z+h,-ep,0)
    else: garde(B,[(*r.p(0,0,-.08)[:2],z),(*r.p(L,0,-.08)[:2],z)],h,t,plinthe=False)
ST={ # rdc, etages, cadres, volets, balcons, toit, escalier (x du milieu, y du depart), secours (cote, place)
 'proue':dict(m0=CR['blanc'],m=lambda k,i:CR['blanc'] if k<7 else CR['bleu'],bande=CR['bleu'],t=BLEU,tv=VERT,volet=None,balc=lambda k,i,j,n:i in(1,9) and (j+k)%3==0,bs=2,bt=BLEU,mot=['fgfgf','fbffbf','G','G','G','G','G','G','G','fbffbf'],esc=(7.8,-1.6),sol=PQ_,ens=[0,1,2,4],usage='bureau',st=[ROUGE,BLEU]),
 'barre':dict(m0=BL,m=lambda k,i:CR['corail'] if i in(1,3) or (k%3==0) else CR['blanc'],bande=None,t=BL_,tv=ORANGE,volet=None,balc=lambda k,i,j,n:i==0 and (j+k//2)%2==0,bs=1,bt=None,mot=['bfbfbfbf','flf','flffflff','lfl'],esc=(-1.6,-.6),sec=(2,6.),sol=CA,ens=[8,10],usage='appart',st=[ORANGE]),
 'gradins':dict(sec=(1,10.5),m0=MQ,m=lambda k,i:CR['jaune'] if k<3 else CR['blanc'],bande=BB,t=SOMBRE,tv=SOMBRE,volet=None,balc=lambda k,i,j,n:i==0 and j%3==1 and k<3,bs=0,bt=SOMBRE,mot=['fbfbfbf','fgf','lfflffl','fgf'],esc=(9.2,-1.2),sol=PQ_,ens=[3,9,6],usage='appart',st=[VERT,ROUGE]),
 'loft':dict(m0=MQ,m=lambda k,i:MQ,bande=BB,t=VERT,tv=VERT,volet=None,balc=lambda *a:False,bs=0,bt=VERT,mot=['GGGG','GGfGGG','GGGG','GGGfGG'],esc=(5.2,3.),sec=(3,6.),sol=MS,ens=[5],usage='atelier',st=[OCRE],big=1),
 'rangee':dict(m0=CR['blanc'],m=lambda k,i:CR['jaune'],bande=None,t=BL_,tv=BLEU,volet=VERT,balc=lambda k,i,j,n:False,bs=0,bt=SOMBRE,sol=PQ_,ens=[0,2,5],usage='appart',st=[ROUGE,BLEU,VERT]),
 'angle':dict(m0=MC,m=lambda k,i:CR['menthe'],bande=CR['blanc'],t=BL_,tv=VERT,volet=VTENDRE,balc=lambda k,i,j,n:(i==2 and j%2==1) or i==3,bs=0,bt=SOMBRE,mot=['fffff','fbff','ffbf','b','fff'],esc=(-1.,-3.),sec=(0,14.5),sol=PQ_,ens=[7,1],usage='appart',st=[VERT,OCRE]),
 'hotel':dict(m0=CR['blanc'],m=lambda k,i:CR['rose'] if k<4 else CR['blanc'],bande=CR['blanc'],t=BL_,tv=BORDEAUX,volet=BLEU,balc=lambda k,i,j,n:i==2 and 0<j<5 and k in(1,3),bs=0,bt=SOMBRE,mot=['ffffff','fff','fbbbbf','fff'],esc=(-4.6,-2.6),sec=(0,16.),sol=PQ_,ens=['hotel'],usage='hotel',st=[BORDEAUX]),
 'residence':dict(m0=AG,m=lambda k,i:(CR['menthe'],CR['jaune'],CR['corail'])[(k+i)%3] if i in(1,3) else CR['blanc'],bande=None,t=GRIS,tv=ROUGE,volet=None,balc=lambda k,i,j,n:i==2 and j%2==0,bs=1,bt=VERT,mot=['flfflfl','fmf','bfbfbfb','fff'],esc=(-7.4,-.8),sec=(0,19.),sol=CA,ens=[11],usage='appart',st=[JAUNE]),
 'marche':dict(m0=CR['jaune'],m=lambda k,i:CR['jaune'],bande=BLEU,t=BLEU,tv=BLEU,volet=None,balc=lambda *a:False,bs=0,bt=BLEU,mot=[],esc=(9.4,-2.6),sec=(3,9.),sol=CA,ens=['toits',8],usage='magasin',st=[ORANGE])}
def polys(n):
    P=[tuple(map(float,p)) for p in BAT[n]['P']];nb=len(BAT[n]['Z'])-1;Q=[P]*nb
    if n=='gradins': R_=PV_.rc;Q=[P,P,P,R_(-8.,13,-8.5,8.5),R_(-3,13,-5.2,8.5),R_(4.2,13,-5.2,8.5)]
    return Q
def salles(B,n,k,P,z,zt,T,portes_,g,S):
    """inner walls and furniture of one level"""
    u=S['usage'] if k else ('magasin' if n not in('loft','residence') else 'atelier' if n=='loft' else 'appart');xs=[p[0] for p in P];X0,X1=min(xs),max(xs);cl=[];NG=[];q=random.Random(g*13+k*5+len(n));CL=CR[('blanc','jaune','blanc','menthe','rose')[(g+k)%5]] if u!='atelier' else BL
    cand=[x for x in np.arange(X0+4.6,X1-3.4,.4)];last=X0
    n_=[] if (u in('magasin','atelier') and n in('marche',)) else cand
    for x in n_:
        if x-last<(5.2 if u!='atelier' else 8.)+q.random()*1.2 or T[0]-.25<x<T[1]+1.1 and True: continue
        y0,y1=portee(P,x,EP-.02)
        if y1-y0<4: continue
        last=x;L=y1-y0;half=q.random()<.3 and u!='hotel';d=.9+q.random()*(L-3.2);O=[(d,d+1.5,z,z+2.25)]
        if L>9 and not half: d2=(d+L*.52)%(L-2.4)+.5;abs(d2-d)>2. and O.append((d2,d2+1.3,z,z+2.25))
        if half: a,b_=(y0,y0+L*.55) if q.random()<.5 else (y0+L*.45,y1);O=[];p_,q_=(x,a),(x,b_)
        else: p_,q_=(x,y0),(x,y1)
        mur_m(B,p_,q_,z,zt,CL,sorted(O),.14,g+k,CR['blanc'],lint=False);cl.append((x,p_[1],q_[1]));NG+=[(x-.07,y0+(o[0]+o[1])/2,1.25) for o in O]
    if k and u in('hotel','bureau') and len(cl)>1:       # a passage along the middle
        pass
    if not B.pres: return
    NG+=[(x,y,1.35) for x,y in portes_];occ=[]
    def libre(x,y,m):
        if not dans(P,x,y,EP+m*.55): return False
        if T[0]-1.0-m*.6<x<T[1]+1.0+m*.6 and T[2]-1.7-m*.6<y<T[3]+.3+m*.6: return False
        if any(math.hypot(x-a,y-b_)<c+m*.8 for a,b_,c in NG) or any(math.hypot(x-a,y-b_)<c+m+.45 for a,b_,c in occ): return False
        return not any(abs(x-c[0])<m*.75+.1 and c[1]-.4<y<c[2]+.4 for c in cl)
    def met(f,x,y,a,t): m=max(TAILLE[f]);occ.append((x,y,m*.8));f(B,x,y,z,a,t)
    MU={'appart':[lit,canape,cuisine,tab,meuble,tab,canape,meuble],'hotel':[lit,meuble,lit,tab,canape],'bureau':[bureau,meuble,bureau,tab,canape],'magasin':[gondole,comptoir,meuble,gondole,gondole,meuble],'atelier':[cartons,meuble,tab,cartons,bureau,meuble]}[u];nm=max(4,int(sum(abs(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1]) for i in range(len(P)))/2/(21 if k<4 else 34)));COU=(CIELP,ROUGE,JPALE,VTENDRE,ORANGE,BLEU,ROSE,VERT)
    E_=[(p,r_,s,'e') for p,r_,s in((p,q_,1) for p,q_ in zip(P,P[1:]+P[:1]))]+[((c[0],c[1]),(c[0],c[2]),s,'c') for c in cl for s in(1,-1)]
    i=0
    for essai in range(260):
        if len(occ)>=nm: break
        f=MU[(i+k)%len(MU)];w,d=TAILLE[f];t=COU[(i*3+k+g)%8]
        if f in(tab,gondole) or q.random()<.12:
            x,y=q.uniform(X0,X1),q.uniform(min(p[1] for p in P),max(p[1] for p in P))
            if libre(x,y,max(w,d)): met(f,x,y,(0 if f is gondole else q.uniform(-20,20))+(90 if q.random()<.4 else 0),t);i+=1
            continue
        a,b_,s,typ=q.choice(E_);L=math.dist(a,b_)
        if L<2*w+.4: continue
        c=q.uniform(w+.1,L-w-.1);e=((b_[0]-a[0])/L,(b_[1]-a[1])/L);nx,ny=(-e[1]*s,e[0]*s);off=(EP if typ=='e' else .1)+d+.05+(.0 if f is not bureau else .3);x,y=a[0]+e[0]*c+nx*off,a[1]+e[1]*c+ny*off
        if not dans(P,x,y,EP+d*.6) or any(math.hypot(x-u_,y-v_)<c_+w for u_,v_,c_ in NG) or any(math.hypot(x-u_,y-v_)<c_+w*.9+.2 for u_,v_,c_ in occ) or T[0]-1.-d<x<T[1]+1.+d and T[2]-1.8-d<y<T[3]+d or any(abs(x-c2[0])<(w if abs(e[0])>.5 else d)+.05 and c2[1]-.3<y<c2[2]+.3 and not(typ=='c' and c2[0]==a[0]) for c2 in cl): continue
        met(f,x,y,math.degrees(math.atan2(-ny,-nx))-90,t);i+=1
    for o in occ[:3]: u in('appart','hotel') and tapis(B,o[0],o[1],z+.004,q.uniform(0,90),COU[int(o[0]*3)%8])
    if k<3: B.lampes.append(((X0+T[0])/2,(P[0][1]+P[-1][1])/4,zt-.35,(1.9,1.6,1.15),8.,False))
PLUS=dict(proue=[17,13],barre=[9,19,14],gradins=[16,18],loft=[],rangee=[],angle=[12,15],hotel=[],residence=[19],marche=[6,3])
def vie(B,r,L,z,zt,k,i,n,O,g0,nb,PP):
    """what lives on a wall: rain pipe from roof to pavement, cooling boxes, cracks, streaks, invented tags, a line of washing"""
    if B.loin or L<4.5: return
    g=g0*3+k*7+i*5;libre=[];x=.3
    for o in O+[(L-.3,L,0,0)]: (o[0]-x>.75) and libre.append((x,o[0]));x=max(x,o[1])
    if PP[k] is PP[0] or PP[k]==PP[0]:
        x=.22 if (g0+i)%2 else L-.22
        if all(x+.1<o[0] or x-.1>o[1] for o in O): B.tube([r.p(x,(.12 if k==0 else z-.02),.13),r.p(x,zt+EP+.04,.13)],.055,PE,6 if B.pres else 4,(GRIS,VERT,SOMBRE)[(g0+i)%3]);k==0 and B.pres and B.tube([r.p(x,.14,.13),r.p(x+(.18 if x<1 else -.18),.03,.24)],.055,PE,6,SOMBRE);B.pres and B.boite(r,x-.09,x+.09,z+1.5,z+1.56,0,.19,PE,"xXyYZ",SOMBRE)
    for j,(a,b_) in enumerate(libre):
        w=b_-a;x=(a+b_)/2;h=(g+j*11)%9;hz=zt-z
        if k and w>1.15 and h in(0,3): clim(B,r.a(0,z),x,2.25 if h else .75)
        elif k and w>.8 and h in(1,6): en(B,r,'coul%d'%(j%2),x,zt-.72,min(1.15,w-.05),1.4,.013)
        elif w>1. and h in(2,7): en(B,r,'fis%d'%((g+j)%3),x,z+hz*.52,min(1.5,w-.05),min(1.95,w*1.3),.014)
        elif k==0 and w>2. and h in(4,5,8): t='tag%d'%((g0+i+j)%4);l=min(w-.2,2.5 if t!='tag3' else 1.2);en(B,r,t,x,z+1.25,l,l*CV[t][3]/CV[t][2],.016)
    if k in(2,4) and g%4==1 and B.pres and L>9 and n in('barre','residence','angle','rangee'):
        x=L*.5;B.tube([r.p(x-1.7,z+.62,.0),r.p(x-1.7,z+.62,.7)],.02,PE,4,GRIS);B.tube([r.p(x+1.7,z+.62,.0),r.p(x+1.7,z+.62,.7)],.02,PE,4,GRIS);B.tube([r.p(x-1.7,z+.62,.66),r.p(x+1.7,z+.62,.66)],.008,PE,4,BL_)
        for u,(c,w,h) in enumerate(((ROUGE,.5,.62),(BL_,.8,.75),(CIELP,.45,.5),(JPALE,.55,.7),(BL_,.4,.45))): X_=x-1.45+u*.66;q=[r.p(X_,z+.62-h,.665),r.p(X_+w*.8,z+.62-h,.665),r.p(X_+w*.8,z+.62,.66),r.p(X_,z+.62,.66)];quad(B,[tuple(e) for e in q],tuple(r.z),'ind_toile',c);quad(B,[tuple(e) for e in q[::-1]],tuple(-np.array(r.z)),'ind_toile',c)
def immeuble(n):
    S=ST[n];Z=BAT[n]['Z'];nb=len(Z)-1;PP=polys(n)
    def f(B):
        PRIS=set();RAB=[x for x in list(S['ens'])+PLUS.get(n,[])]
        xc,ys=S['esc'];RUN=3.;T=(xc-1.6,xc+1.6,ys,ys+RUN+1.45);sec=S.get('sec');P=PP[0]
        dalle_poly(B,P,0.,1.2,(),S['sol'] if n!='loft' else MS,BB,2.6);trottoir(B,P)
        for k in range(1,nb+1): dalle_poly(B,PP[k-1],Z[k],EP,[T],(S['sol'] if k%2 else (CA if S['sol']==PQ_ else PQ_)) if k<nb and len(PP[k])==len(PP[k-1]) and PP[k]==PP[k-1] else TO_ if k==nb else DL,CR['blanc'],2.6)
        for k in range(nb):
            z,zt=Z[k],Z[k+1]-EP;P=PP[k];pd=[]
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                L=math.dist(p,q);r0,_=repere(p,q);mo=(RDCF[n][i] if k==0 else S['mot'][i]);nbay=len(mo) if k==0 or P==PP[0] else max(1,round(L/3.6));w=L/nbay;rec=n=='gradins' and (k in(3,4,5) and i==3 or k==4 and i==0);mo='fbf' if rec else mo;O=[];X=[];ext=[]
                if sec and i==sec[0] and k: s=1 if (k-1)%2==0 else -1;a0_=PP[0][sec[0]];c=sec[1]-s*3.2;c-=(p[0]-a0_[0])*(q[0]-p[0])/L+(p[1]-a0_[1])*(q[1]-p[1])/L;ext=[(c-.62,c+.62,z,z+2.25)]
                if (n,k,i)==('proue',3,0): ext=[(2.9,5.1,z,z+2.35)]
                if (n,k,i)==('gradins',3,3) : ext=[]
                for j in range(nbay):
                    c=mo[j%len(mo)];x=(j+.5)*w;m=.0 if w<2.6 else (j*7+k*3+i)%3*.06-.06
                    if k==0:
                        q_={'d':(x-.72,x+.72,z,z+2.45),'D':(x-1.35,x+1.35,z,z+2.75),'v':(x-w*.42,x+w*.42,z+.06,z+3.0),'q':(x-w*.42,x+w*.42,z,z+3.0),'f':(x-.7,x+.7,z+1.,z+2.6),'G':(x-w*.4,x+w*.4,z+.95,z+3.3)}.get(c)
                    else:
                        h=2.35;big=S.get('big');q_={'f':(x-.62+m,x+.62+m,z+.95,z+h),'g':(x-1.1,x+1.1,z+.95,z+h),'b':(x-.8,x+.8,z,z+h),'l':(x-.45,x+.45,z+1.25,z+h),'G':(x-w*.42,x+w*.42,z+.9,z+(2.9 if big else h+.05))}.get(c)
                        if k and S['balc'](k,i,j,nbay) and not rec: q_=(x-.8,x+.8,z,z+h);c='b'
                    if q_ is None or any(q_[0]<e[1]+.15 and q_[1]>e[0]-.15 for e in ext): X.append((x,w,'m')) if not any(x-w/2<e[1] and x+w/2>e[0] for e in ext) else None;continue
                    O.append(q_);X.append((x,w,c,q_))
                m_=S['m0'] if k==0 else S['m'](k,i)
                if n=='rangee': return_=None
                r=mur6(B,p,q,z,zt,EP,m_,CR['blanc'],trous=sorted(O+ext));e_=((q[0]-p[0])/L,(q[1]-p[1])/L);pd+=[(p[0]+e_[0]*(o[0]+o[1])/2-e_[1]*.5,p[1]+e_[1]*(o[0]+o[1])/2+e_[0]*.5) for o in O+ext if o[2]<z+.3]
                B.boite(r,0,L,zt,Z[k+1]+.02,.0,.05 if S['bande'] in(None,) else .11,CR['blanc'] if S['bande'] is None or type(S['bande']) is int else S['bande'],"yYZ" if B.pres else "Z")
                if k==0: B.boite(r,0,L,-1.2,0,-.05,.04,BB,"YZ")
                fr=r.a(0,0,0)
                for e in X:
                    x,w,c=e[:3];g=int(x*3+k*7+i*5);
                    if c=='m':
                        if B.loin or w<1.6: continue
                        if k==0: (en(B,r,'a%d'%(g%12),x,1.75,1.25),en(B,r,'a%d'%((g+5)%12),x+1.35,1.7,1.15) if w>3.2 else None) if g%3 else (coffret(B,r,x-.4,1.45),descente(B,r,x+.8,zt-.05))
                        elif g%2: clim(B,r.a(0,z),x,1.3 if g%4==1 else 2.2)
                        else: B.boite(r,x-.55,x+.55,z+.95,z+2.35,-.0,.03,PE,"xXyYZ",S['tv']);descente(B,r.a(0,z),x+1.,zt-z-.05)
                        continue
                    o=e[3]
                    if c in 'dD': 
                        B.loin or [B.boite(r,*b_,-.02,.06,PE,"xXyYZ",S['tv']) for b_ in((o[0]-.12,o[0],0,o[3]+.12),(o[1],o[1]+.12,0,o[3]+.12),(o[0],o[1],o[3],o[3]+.12))];B.pres and (any(y[2] in 'vq' for y in X if abs(y[0]-x)<w*1.2) or B.boite(r,o[0]-.3,o[1]+.3,o[3]+.2,o[3]+.32,0,1.1,PE,"xXyYzZ",S['tv']),B.hublot(r,o[1]+.42,2.35))
                        if c=='d' and i%2==0 and B.pres and not any(b_ for b_ in BATT.get('entrepot_vt_'+n,[]) if 0): B.boite(r.a(o[0]+.03,0,-.12).ry(math.radians(-78)),0,1.3,.02,2.38,-.025,.025,PE,"xXyYzZ",S['tv'])
                    elif c in 'vq': vitrine(B,r,o,S['tv'],c=='q',EP,g)
                    elif c=='G':
                        w_=o[1]-o[0]
                        if g%3==0: fen(B,r,(o[0],(o[0]+o[1])/2,o[2],o[3]),S['t'],True,EP,g);fen(B,r,((o[0]+o[1])/2,o[1],o[2],o[3]),S['t'],False,EP,g)
                        else: fen(B,r,o,S['t'],g%5==1,EP,g,croise=max(1,round(w_/.9)-1))
                    else:
                        if c=='b':
                            if g%2 : fen(B,r,o,S['t'],True,EP,g)
                            elif B.pres or B.moyen: fen(B,r,(o[0],(o[0]+o[1])/2,o[2],o[3]),S['t'],False,EP,g,croise=0)
                            bt=S['bt'] or (ORANGE,JPALE,ROUGE,CIELP)[(k+int(x/w))%4];rec or balcon(B,r,x-1.3,x+1.3,z,S['bs'],bt,1.2,g);g%3==0 and B.pres and pots(B,*r.p(x-.7,0,.85)[:2],z,g,.95,math.degrees(math.atan2(e_[1],e_[0])),.8)
                        else: fen(B,r,o,S['t'],g%5<2,EP,g,S['volet'] if c=='f' and k and w>2.2 else None)
                        if B.pres and c in 'fg' and g%4==0: r_=r.a(0,0);pots(B,*r.p((o[0]+o[1])/2,0,.2)[:2],o[2]-.42,1,.8,math.degrees(math.atan2(e_[1],e_[0])),o[1]-o[0]-.1) if 0 else None
                sale2(B,r,L,z,zt,k*7+i,sorted(O+ext),k==0)
                vie(B,r,L,z,zt,k,i,n,sorted(O+ext),sum(map(ord,n)),nb,PP)
                # signs and awnings of the shops: one per group of windows
                if k==0:
                    j=0
                    while j<len(X):
                        if X[j][2] in 'vq' and L>4:
                            j1=j
                            while j1+1<len(X) and X[j1+1][2] in 'vqd' and j1-j<2: j1+=1
                            a_,b_=X[j][0]-X[j][1]*.42,X[j1][0]+X[j1][1]*.42;ky=next((q_ for q_ in RAB if q_ not in PRIS),None);PRIS.add(ky);ky=ky if ky is None or isinstance(ky,str) else 'e%d'%ky;w_=min(b_-a_,5.2);h0=3.42;B.loin or B.boite(r,a_,b_,h0-.36,h0+.36,.0,.14,PE,"xXyYZ",S['tv']);ky and en(B,r,ky,(a_+b_)/2,h0,w_-.3,min(.62,(w_-.3)*(.156 if ky in CV and CV[ky][3]>70 else .125)),.15);((j+i)%2==0 or ky is None) and store(B,r,a_,b_,h0-.38,S['st'][(j+i)//2%len(S['st'])],1.5,i);j=j1+1
                        else: j+=1
            if n=='rangee': pass
            volees(B,xc-.775,xc+.775,ys,ys+RUN,T[3],z,Z[k+1]-z,1.45,BB)
            for x_,s in((T[0],-1),(T[1],1)):
                if k==0 or (k+s)%3: a_,b_=((x_-.07,T[2]+.1),(x_-.07,T[3])) if s<0 else ((x_+.07,T[3]),(x_+.07,T[2]+.1));mur_m(B,b_,a_,z,zt,CR['blanc'] if k%2 else CR['jaune'],[],.14,k,lint=False)
                elif k: garde(B,[(x_,T[2],z),(x_,T[3],z)],1.05,S['tv'],plinthe=False)
            salles(B,n,k,P,z,zt,T,pd,sum(map(ord,n))%17+k*2,S);B.pres and k%2==0 and B.lampes.append((xc,ys-.8,zt-.3,(1.8,1.6,1.3),7.,False))
        # terraces and roof
        for k in range(1,nb+1):
            Q=PP[k-1];N=PP[k] if k<nb else [];
            if N==Q: continue
            for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
                r,L=repere(p,q)
                for a_,b_ in reste(p,q,N):
                    G_=[(a_,b_)]
                    if sec and k==nb and i==sec[0]: s=1 if (k-1)%2==0 else -1;a0_=PP[0][sec[0]];c=sec[1]-s*3.2;c-=(p[0]-a0_[0])*(q[0]-p[0])/L+(p[1]-a0_[1])*(q[1]-p[1])/L;G_=[(a_,c-.66),(c+.66,b_)]
                    if (n,k,i)==('gradins',3,3): G_=[(a_,6.6),(8.7,b_)]
                    for u,v in G_: garde_c(B,r.p(u,0,0)[:2],r.p(v,0,0)[:2],Z[k],S['tv'],'mur' if n!='gradins' or k==nb else 'fer')
        dessus(B,n,Z[nb],PP[nb-1],T,S);B.dedans.append((min(p[0] for p in PP[0]),min(p[1] for p in PP[0]),max(p[0] for p in PP[0]),max(p[1] for p in PP[0]),-.1,Z[1]-.3 if n=='gradins' else Z[nb]-.3))
        if n=='gradins':
            q=random.Random(3)
            for k,x0,x1,y0,y1 in((3,-12.3,-8.8,-7.6,7.8),(4,-7.4,-3.8,-7.6,7.8),(5,-2.4,3.5,-4.4,7.8)):
                for j in range(5): pots(B,q.uniform(x0+.4,x1-.4),y0+(y1-y0)*(j+.3+q.random()*.4)/5,Z[k],j,1.5 if j%2 else 1.1,q.choice((0,90,75)),1.3) if not(k==3 and 0<y0+(y1-y0)*(j+.5)/5<2.4) else None
        if sec:
            p,q=PP[0][sec[0]],PP[0][(sec[0]+1)%len(PP[0])];r,L=repere(p,q);o=r.p(sec[1],0,0);a=math.degrees(math.atan2(-r.x[0],r.x[1]))-90;pose(B,lambda b_:tour_esc(b_,list(Z),.03,5.,1.3,S['tv'] if S['tv']!=S['bt'] else GRIS),o[0],o[1],0.,a)
    return f
def dessus(B,n,z,P,T,S):
    """the roof: the house of the stairs, machines, chimneys, things to hide behind"""
    h=2.5;a,b_,c,d=T;o=.12;W_1=CR['blanc'] if n!='loft' else MQ
    for p,q,t in(((a-o,c-.0),(b_+o,c-.0),[(1.8,3.1,z,z+2.36)]),((b_+o,c),(b_+o,d+o),[]),((b_+o,d+o),(a-o,d+o),[(1.2,2.2,z+1.2,z+1.9)]),((a-o,d+o),(a-o,c),[])): mur_m(B,p,q,z,z+h+.1,W_1,t,.14,3)
    dalle_poly(B,PV_.rc(a-.35,b_+.35,c-.9,d+.35),z+h+.26,.16,(),TO_,BB,3.);nm='entrepot_vt_'+n;B.pres and not B.moyen and nm not in BATT and batt(nm,a-o+1.83,c-.07,z,0)
    q=random.Random(len(n)*5+int(z));occ=[((a+b_)/2,(c+d)/2-.6,3.2)];X=[p[0] for p in P];Y=[p[1] for p in P];K=['clim','cheminee','pots','clim','verriere','table','linge','citerne','caisses','clim','cheminee','antenne','pots','caisses'];i=len(n)
    for e in range(300):
        if len(occ)>13: break
        x,y=q.uniform(min(X),max(X)),q.uniform(min(Y),max(Y));k=K[i%len(K)];m={'verriere':1.9,'linge':2.,'citerne':1.5}.get(k,1.1)
        if not dans(P,x,y,m+.5) or any(math.hypot(x-u,y-v)<w+m+.7 for u,v,w in occ): continue
        occ.append((x,y,m));i+=1;g=q.choice((0,90,12,-20,75));r=sols(x,y,z,g)
        if k=='clim': bx(B,r,-.9,.9,-.55,.55,.12,1.3,PE,"xXyYZ",GRIS,True);bx(B,r,-.7,-.5,-.6,.6,0,.12,BB,"xyYX");bx(B,r,.5,.7,-.6,.6,0,.12,BB,"xyYX");B.pres and [B.tour((*r.p(u,0,0)[:2],z+1.3),[(.36,0),(.36,.10),(.3,.10),(.3,.02),(0,.02)],PE,10,SOMBRE) for u in(-.42,.42)];B.pres and [B.boite(r,-.86,.86,-.57,-.55,h_,h_+.03,PE,"yZz",SOMBRE) for h_ in np.arange(.25,1.2,.12)]
        elif k=='cheminee': bx(B,r,-.65,.65,-.35,.35,0,1.6,MQ,"xXyY",0,True);bx(B,r,-.75,.75,-.45,.45,1.6,1.74,BB,"xXyYzZ");B.loin or [B.tour((*r.p(u,0,0)[:2],z+1.74),[(.13,0),(.11,.42),(.0,.42)],PE,8,BRUN) for u in(-.35,.35)]
        elif k=='pots': pots(B,x,y,z,i,1.35,g,1.6)
        elif k=='verriere': bx(B,r,-1.5,1.5,-.9,.9,0,.5,BB,"xXyY",0,True);[quad(B,[r.p(-1.5,s*.9,.5),r.p(1.5,s*.9,.5),r.p(1.5,0,1.1),r.p(-1.5,0,1.1)],r.y*s*.6+r.z,VE) for s in(-1,1)];B.pres and [B.barre(r.p(u,s*.9,.5),r.p(u,0,1.1),(0,0,1),.05,.05,PE,S['tv']) for u in(-1.48,0,1.48) for s in(-1,1)]
        elif k=='table': B.pres and tab(B,x,y,z,g,ORANGE);B.tube([(x,y,z),(x,y,z+2.3)],.03,PE,6,GRIS);B.tour((x,y,z+1.9),[(1.35,0),(0,.45)],'ind_toile',8,(ROUGE,JPALE,BLEU)[i%3]);B.pres and B.tour((x,y,z+1.88),[(0,.45),(1.35,0)],'ind_toile',8,BL_)
        elif k=='linge':
            for u in(-1.7,1.7): B.tube([r.p(u,0,0),r.p(u,0,2.)],.03,PE,5,GRIS)
            if not B.loin: [quad(B,[r.p(u,s*.005,1.1-.1*(j%2)),r.p(u+.62,s*.005,1.1),r.p(u+.62,s*.005,1.95),r.p(u,s*.005,1.95)],r.y*s,'ind_toile',(BL_,CIELP,ROUGE,JPALE)[j%4]) for j,u in enumerate(np.arange(-1.6,1.1,.72)) for s in(-1,1)]
        elif k=='citerne': B.tour((x,y,z+.5),[(1.05,0),(1.05,1.5),(.5,1.8),(0,1.84)],PE,14,(CIELP,OCRE)[i%2]);[bx(B,r,u-.06,u+.06,v-.06,v+.06,0,.5,PE,"xXyY",SOMBRE) for u in(-.7,.7) for v in(-.7,.7)];B.bloc(r,-.8,.8,-.8,.8,0,2.2,"xXyYZ")
        elif k=='caisses': B.loin or cartons(B,x,y,z,g,0)
        else: B.tube([(x,y,z),(x,y,z+3.4)],.03,PE,5,GRIS);B.loin or [B.tube([(x-.5+j*.06,y,z+3.3-j*.28),(x+.5-j*.06,y,z+3.3-j*.28)],.012,PE,4,GRIS) for j in range(5)]
    if n in('marche','hotel'):       # big sign on the edge of the roof
        i=0 if n!='marche' else 2;p,q_=P[i],P[(i+1)%len(P)];r,L=repere(p,q_);w=9. if n!='marche' else 8.;ky={'barre':'halle','hotel':'hotel','marche':'toits'}[n];y=z+1.05+w*.094+.35;r=r.a(L/2,y,-.45);B.boite(r,-w/2-.1,w/2+.1,-w*.094-.1,w*.094+.1,-.12,0,PE,"xXyYzZ",SOMBRE);en(B,r,ky,0,0,w,dz=.01);[B.tube([r.p(u,-y+z,-.1),r.p(u,.4,-.12)],.05,PE,5,GRIS) for u in(-w*.4,0,w*.4)]
# ---------- la rangee : trois maisons, trois couleurs, trois hauteurs ----------
def rangee(B):
    Zs=BAT['rangee']['Z'];Y=6.5;MA=[(-17,-5.6,3,CR['jaune'],VERT,0),(-5.6,5.2,4,CR['bleu'],BL_,2),(5.2,17,3,CR['corail'],BLEU,5)];S=ST['rangee'];M=(RDCF['rangee'][0],RDCF['rangee'][2][::-1])
    for h,(x0,x1,nb,mc,tv,ky) in enumerate(MA):
        Z=Zs[:nb+1];P=PV_.rc(x0,x1,-Y,Y);xc=(x0+x1)/2+(1.6 if h!=1 else -1.4);ys=-1.6;T=(xc-1.6,xc+1.6,ys,ys+4.45);dalle_poly(B,P,0.,1.2,(),(PQ_,CA,PQ_)[h],BB,2.6);[dalle_poly(B,P,Z[k],EP,[T],TO_ if k==nb else (CA,PQ_)[(k+h)%2],CR['blanc'],2.6) for k in range(1,nb+1)]
        for k in range(nb):
            z,zt=Z[k],Z[k+1]-EP;L=x1-x0;w=L/3;pd=[]
            for i,(p,q) in enumerate((((x0,-Y),(x1,-Y)),((x1,Y),(x0,Y)))):
                O=[];X=[]
                for j in range(3):
                    x=(j+.5)*w;c=RDCF['rangee'][0][h*3+j] if i==0 else RDCF['rangee'][2][(2-h)*3+j]
                    if k: c='b' if (h==0 and j==1 or h==2 and i==1 and j!=1) else 'f'
                    o={'d':(x-.72,x+.72,z,z+2.4),'v':(x-w*.42,x+w*.42,z+.06,z+2.9),'q':(x-w*.42,x+w*.42,z,z+2.9),'f':(x-.6,x+.6,z+.95,z+2.3),'b':(x-.7,x+.7,z,z+2.3)}.get(c)
                    X.append((x,c,o));o and O.append(o)
                r=mur6(B,p,q,z,zt,EP,mc if k else MC,CR['blanc'],trous=O);pd+=[(float(r.p((o[0]+o[1])/2,0,-.5)[0]),float(r.p((o[0]+o[1])/2,0,-.5)[1])) for o in O if o[2]<z+.3];B.boite(r,0,L,zt,Z[k+1]+.02,0,.1,CR['blanc'],"xXyYZ" if B.pres else "Z");k==0 and B.boite(r,0,L,-1.2,0,-.05,.04,BB,"YZ");sale2(B,r,L,z,zt,k*7+i+h*3,O,k==0)
                for x,c,o in X:
                    g=int(x*3+k*7+i*5+h*11)
                    if c=='d': B.loin or [B.boite(r,*q_,-.02,.06,PE,"xXyYZ",tv) for q_ in((o[0]-.12,o[0],0,o[3]+.12),(o[1],o[1]+.12,0,o[3]+.12),(o[0],o[1],o[3],o[3]+.12))];B.pres and B.boite(r.a(o[0]+.03,0,-.12).ry(math.radians(-80)),0,1.3,.02,2.33,-.025,.025,PE,"xXyYzZ",tv)
                    elif c in 'vq': vitrine(B,r,o,tv,c=='q',EP,g)
                    elif c=='m': B.loin or en(B,r,'a%d'%(g%12),x,1.7,1.2)
                    else: fen(B,r,o,BL_,g%5<2 or c=='b' and g%2,EP,g,(VERT,CIELP,BLEU)[h] if c=='f' and k else None);c=='b' and balcon(B,r,x-1.1,x+1.1,z,0,SOMBRE,1.1,g)
                if k==0 and i==1: B.loin or B.boite(r,.3,L-.3,3.0,3.6,0,.13,PE,"xXyYZ",tv if tv!=BL_ else BLEU);en(B,r,'e%d'%ky,L/2,3.3,4.6,.56,.14);h!=1 and store(B,r,.4,L-.4,2.98,(ROUGE,0,VERT)[h],1.5,h)
            # side walls: common ones carry a passage, outer ones windows
            a_=x1;t=[(1.6,3.0,z,z+2.2)] if h<2 and (k%2==h%2) else [];top=max(Zs[nb],Zs[MA[h+1][2]]) if h<2 else 0
            if h==0: r=mur6(B,(x0,Y),(x0,-Y),z,zt,EP,mc if k else MC,CR['blanc'],trous=[(2.,3.2,z+.95,z+2.3)]+([(8.,9.44,z,z+2.4)] if k==0 else [(8.4,9.6,z+.95,z+2.3)]));fen(B,r,(2.,3.2,z+.95,z+2.3),BL_,k%2==0,EP,k,VERT if k else None);k and fen(B,r,(8.4,9.6,z+.95,z+2.3),BL_,k%2==1,EP,k,VERT);B.boite(r,0,2*Y,zt,Z[k+1]+.02,0,.1,CR['blanc'],"yYZ");pd.append((x0+.5,-2.2));B.loin or en(B,r,('a3','fis0','coul0','fis2')[k%4],5.6 if k else 5.0,z+1.75,1.2);k and clim(B,r.a(0,z),(5.7,4.4,6.8)[k%3],(1.,2.2)[k%2])
            if h==2: r=mur6(B,(x1,-Y),(x1,Y),z,zt,EP,mc if k else MC,CR['blanc'],trous=[(6.,7.2,z+.95,z+2.3)]);fen(B,r,(6.,7.2,z+.95,z+2.3),BL_,True,EP,k,BLEU if k else None);B.boite(r,0,2*Y,zt,Z[k+1]+.02,0,.1,CR['blanc'],"yYZ");B.loin or (en(B,r,'a%d'%(k*5+7) if k==0 else 'coul1',2.6,z+(1.7 if k==0 else 2.1),1.2),descente(B,r.a(0,z),10.2,zt-z),clim(B,r.a(0,z),9.4,1.6) if k else coffret(B,r,9.4,1.45))
            if h<2: k<min(nb,MA[h+1][2]) and mur6(B,(x1-.0,-Y+EP),(x1-.0,Y-EP),z,zt,.2,CR['blanc'],CR['jaune'],trous=t);pd+=[(x1-.1,-Y+EP+2.3)] if t else []
            if h==1 and k==3:
                for s,(p,q) in((1,((x1,-Y),(x1,Y))),(-1,((x0,Y),(x0,-Y)))): t=[(5.8,7.2,z,z+2.2)];r=mur6(B,p,q,z,zt,EP,mc,CR['blanc'],trous=t+[(9.6,10.8,z+.95,z+2.3)]);fen(B,r,(9.6,10.8,z+.95,z+2.3),BL_,s>0,EP,3,CIELP);pd.append((x1-.5 if s>0 else x0+.5,0.))
            if h and k: pd.append((x0+.2,-Y+EP+2.3))
            volees(B,xc-.775,xc+.775,ys,ys+3.,T[3],z,Z[k+1]-z,1.45,BB);[mur_m(B,(x_,T[3]),(x_,T[2]+.1),z,zt,CR['blanc'],[],.12,k,lint=False) for x_ in(T[0]-.06,)];garde(B,[(T[1],T[2],z),(T[1],T[3],z)],1.05,tv,plinthe=False) if k else None;salles(B,'rangee',k,P,z,zt,T,pd,h*5+k*2,S)
        z=Z[nb]
        for p,q in(((x0,-Y),(x1,-Y)),((x1,Y),(x0,Y)))+((((x0,Y),(x0,-Y)),) if h in(0,1) else ())+((((x1,-Y),(x1,Y)),) if h in(1,2) else ()): garde_c(B,p,q,z,tv,'mur')
        dessus(B,'maison%d'%h,z,P,T,dict(tv=tv))
    trottoir(B,PV_.rc(-17,17,-Y,Y));B.dedans.append((-17,-Y,17,Y,-.1,Zs[3]-.3))
exec(open(D+'donnees/bat2_vt.py',encoding='utf8').read())
F={**{'entrepot_vt_'+n:immeuble(n) for n in ST if n!='rangee'},'entrepot_vt_rangee':rangee,**F2}
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in N:
        n=n if n in F else 'entrepot_vt_'+n
        try: BATT.pop(n,None);P=Paquet();fab(P,n,F[n],5 if vite else 14);n in BATT and P.assets[n].update(battants=BATT[n][:1]);n in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);[q.pop('vieux',None) for q in P.assets.values()];ecrit(P,n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-1100:],flush=True)
