"""facade_ml.py : les dehors de MORTE-LUNE avec le kit batir/facade.py (lu par bat_ml.py AVANT autres_ml.py, et par lib_ml pour le manoir). Memes ouvertures qu'avant (GEN), nouveaux murs, croisees, soubassements, volets clos, toits fermes dessous."""
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees')
import facade as FA
MATM.update(FA.MATN);PO_B=base27.PO
TLM='ind_ml_tuile';MATM[TLM]=dict(FS_.MATB['ind_fs_tuile'],couleur='ml_tuile_col.webp');COTE[TLM]=COTE['ind_fs_tuile']
ENDUIT='ind_im_enduit';DLM='ind_ml_dalle';MATM[DLM]=dict(V_.MATV['ind_vt_dalle'],couleur='ml_dalle_col.webp');COTE[DLM]=COTE['ind_vt_dalle']
STM={FA.ROUGE_B:dict(FA.STYLES['rouge'],linteau='cle',bois=FA.T_CREME),FA.CHAMOIS_B:dict(FA.STYLES['chamois'],linteau='plat',bois=FA.T_CREME),PS:dict(FA.STYLES['pierre'],pierre=PS,bois=FA.T_VERT),ENDUIT:dict(FA.STYLES['blanc'],linteau='plat',chaine=True,bois=FA.T_CREME)}
def croisee(B,r,q,st,ouv,ep,num=(0,0),lin=True):
    """a French casement in the hole q: two leaves with small panes, sill, head. ouv: leaves turned inside, one passes and shoots through"""
    a0,a1,b0,b1=q;t=st['bois'];p=st['pierre'];m=(a0+a1)/2;w=a1-a0
    if B.loin: FA.vitre(B,r,a0,a1,b0,b1,.03,num);return
    bo=lambda o,x0,x1,y0,y1,z0,z1,f='xXyYzZ',c=t:B.boite(o,x0,x1,y0,y1,z0,z1,PE,f,c);z=-.17;e=.055
    if b0-num[1]*0>.01: FA._bo(B,r,a0-.11,a1+.11,b0-.12,b0,-.03,.085,p,'xXyYZ' if B.pres else 'YZ')
    if lin: FA.linteau(B,r,q,st) if B.pres else FA._bo(B,r,a0-.14,a1+.14,b1,b1+.26,-.02,.04,p,'YyZ')
    if B.moyen: FA.vitre(B,r,a0,a1,b0,b1,z+.02,num);bo(r,m-.05,m+.05,b0,b1,z,z+.06,'Z');bo(r,a0,a1,b0+(b1-b0)*.62,b0+(b1-b0)*.62+.05,z,z+.05,'Z');return
    for x0,x1,y0,y1 in((a0,a0+e,b0,b1),(a1-e,a1,b0,b1),(a0+e,a1-e,b1-e,b1),(a0+e,a1-e,b0,b0+.04)): bo(r,x0,x1,y0,y1,z-.04,z+.05)
    n=2 if w<1.7 else 4;l=(w-2*e)/n;h=[b0+.04+(b1-b0-.04-e)*k/3 for k in range(4)]
    for i in range(n):
        x0=a0+e+i*l;o=r.a(0,0,z);u0,u1=x0,x0+l
        if ouv: s=1 if i<n/2 else -1;g=math.radians(78+(i*11+int(a0*7))%16);o=r.a(x0 if s>0 else x0+l,0,z-.02).ry(s*g);u0,u1=sorted((0,s*l))
        c=.05;bo(o,u0,u0+c,h[0],h[3],-.022,.022,'xXzZ');bo(o,u1-c,u1,h[0],h[3],-.022,.022,'xXzZ')
        for k,y in enumerate(h): y0,y1=(y,y+.08) if k==0 else (y-c,y) if k==3 else (y-.013,y+.013);bo(o,u0+c,u1-c,y0,y1,-.022 if k in(0,3) else -.014,.022 if k in(0,3) else .014,'yYzZ')
        FA.vitre(B,o,u0+c,u1-c,h[0],h[3],0.,num,FA.CLAIR)
    ouv or B.bloc(r,a0,a1,b0,b1,z-.03,z+.03,'zZ')
def clos(B,r,x,y0,y1,p,t,w=1.24):
    """a blind bay: a stone frame and its closed louvred shutters (a room that nobody uses)"""
    a0,a1=x-w/2,x+w/2
    if B.loin: B.face(r,[(a0,y0,.02),(a1,y0,.02),(a1,y1,.02),(a0,y1,.02)],PE,t);return
    f='xXyYZ' if B.pres else 'xXYZ';FA._bo(B,r,a0-.12,a1+.12,y0-.13,y0,-.02,.10,p,f);FA._bo(B,r,a0-.16,a1+.16,y1,y1+.2,-.02,.07,p,f);B.pres and [FA._bo(B,r,*q,y0,y1,-.02,.05,p,'xXZ') for q in((a0-.15,a0),(a1,a1+.15))]
    for u0,u1 in((a0,x-.006),(x+.006,a1)):
        if not B.pres: B.boite(r,u0,u1,y0,y1,-.01,.03,PE,'xXyYZ',t);continue
        for q in((u0,u0+.07,y0,y1),(u1-.07,u1,y0,y1),(u0+.07,u1-.07,y0,y0+.1),(u0+.07,u1-.07,y1-.1,y1),(u0+.07,u1-.07,(y0+y1)/2-.05,(y0+y1)/2+.05)): B.boite(r,*q,-.01,.045,PE,'xXyYZ',t)
        B.face(r,[(u0+.06,y0+.08,.012),(u1-.06,y0+.08,.012),(u1-.06,y1-.08,.012),(u0+.06,y1-.08,.012)],PE,t)
        for c0,c1 in((y0+.1,(y0+y1)/2-.05),((y0+y1)/2+.05,y1-.1)):
            k=max(2,round((c1-c0)/.085))
            for i in range(k): v=c0+(c1-c0)*i/k;d=(c1-c0)/k;B.face(r,[(u0+.07,v,.040),(u1-.07,v,.040),(u1-.07,v+d,.014),(u0+.07,v+d,.014)],PE,t)
def rythme(L,T,bord=0.):
    """where the wall stays bare on more than 4 m: the middles of blind bays that keep the beat of the others"""
    X=[];x=bord
    for a,b_ in [(u[0],u[1]) for u in T]+[(L-bord,L)]:
        g=a-x;n=round(g/2.75)-1 if g>=4. else 0;X+=[x+g*(i+1)/(n+1) for i in range(n)];x=b_
    return X
def soubass(B,r,L,z0,sous,h,T,p,coin):
    """a cut stone base with its moulding, stopped at the doors"""
    X=[-.07*coin[0],*[v for u in T if u[2]<z0+h for v in(u[0]-.27,u[1]+.27)],L+.07*coin[1]]
    for a,b_ in zip(X[::2],X[1::2]):
        if b_-a>.06: FA._bo(B,r,a,b_,z0-sous,z0+h,-.02,.07,p,'xXYZ');B.pres and FA._bo(B,r,a-.03,b_+.03,z0+h-.02,z0+h+.07,-.02,.11,p,'xXyYZ')
def fac_kit(B,p,q,z0,z1,O,me=PS,mi=None,ep=.45,g=0,t=BL_,volet=None,coin=(1,1),band=True,sf=PS,rid=None,lam=None,socle=0.,sal=True,tp=None):
    """same call as lib_ml.fac, drawn with the kit"""
    st=STM[me];pi=st['pierre'];L=math.dist(p,q);T=[];mi=mi or me;ba=z0>2
    for x,k in O: w,b0,b1,ar=GEN[k];b1=min(b1,z1-z0-.5);T.append((x-w/2,x+w/2,z0+b0,z0+b1,k))
    T.sort();r=mur6(B,p,q,z0-socle,z1,ep,me,mi,trous=[u[:4] for u in T],bouts=('' if coin[0] else 'x')+('' if coin[1] else 'X'))
    for i,u in enumerate(T):
        k=u[4];w=u[1]-u[0];num=(g*31+i*3,1+ba);ar=GEN[k][3]
        if ar: base27.arc(B,r,u[0],u[1],u[3]-w*.46,u[3],ep,me,jamb=u[2],mv=pi,l=.2,n=7,dos=False);B.pres and FA._bo(B,r,(u[0]+u[1])/2-.13,(u[0]+u[1])/2+.13,u[3]-.02,u[3]+.34,0,.13,pi)
        if k in 'dD':
            c_=tp if tp is not None else BLEU;socle and FA._bo(B,r,u[0]-.02,u[1]+.02,z0-socle,z0+.006,-.03,.05,FA.PIERRE,'xXYZ')
            if B.loin: B.face(r,[(u[0],u[2],.03),(u[1],u[2],.03),(u[1],u[3],.03),(u[0],u[3],.03)],PE,c_);continue
            if not ar:
                for a,b_ in((u[0]-.24,u[0]),(u[1],u[1]+.24)): FA._bo(B,r,a,b_,u[2],u[3],-.02,.09,pi,'xXyYZ');B.pres and FA._bo(B,r,a-.03,b_+.03,u[2],u[2]+.3,-.02,.13,pi)
                FA._bo(B,r,u[0]-.28,u[1]+.28,u[3],u[3]+.24,-.02,.12,pi);FA._bo(B,r,u[0]-.4,u[1]+.4,u[3]+.24,u[3]+.33,-.02,.3,pi)
            if B.pres:
                n=2 if k=='D' else 1;l=w/n-.03
                for s in((1,-1) if n==2 else (1,)):
                    e=r.a(u[0] if s>0 else u[1],0,-ep*.75).ry(math.radians(100 if s>0 else -100));a_,b_=sorted((0,s*l));yh=u[3]-(.5 if n==2 else .04);B.boite(e,a_,b_,u[2]+.02,yh,-.03,.03,PE,"xXyYzZ",c_)
                    [B.boite(e,a_+(b_-a_)*c/4-.008,a_+(b_-a_)*c/4+.008,u[2]+.04,yh-.02,-.034,.034,PE,"zZ",SOMBRE) for c in(1,2,3)];[B.boite(e,*sorted((0,s*l*.82)),h,h+.06,-.045,.045,PE,"xXyYzZ",SOMBRE) for h in(u[2]+.35,yh-.4)]
                FA.applique(B,r,u[1]+.62,min(u[3]+.1,z1-.5))
        else:
            ouv=k in 'afsPBg';croisee(B,r,u[:4],st,ouv,ep,num,not ar)
            if k=='B': balustre(B,r,u[0]-.55,u[1]+.55,u[2])
            if volet is not None and w<1.45 and not B.loin and not ar:
                for s,x in((-1,u[0]-.04),(1,u[1]+.04)): a_,b_=sorted((x,x+s*.6));B.boite(r,a_,b_,u[2]-.02,u[3]+.02,.045,.085,PE,"xXyYzZ" if B.pres else 'xXZ',volet);B.pres and [B.face(r,[(a_+.06,y,.108),(b_-.06,y,.108),(b_-.06,y+.1,.087),(a_+.06,y+.1,.087)],PE,volet) for y in np.arange(u[2]+.08,u[3]-.12,.1)]
        rid is not None and k in 'PAaFfB' and rideaux(B,r,u[:4],rid,ep,z0)
    hb=min(1.95,z1-z0-.5-.8);X=rythme(L,T);[clos(B,r,x,z0+.8,z0+.8+hb,pi,volet if volet is not None else FA.T_VERT) for x in X]
    if socle: soubass(B,r,L,z0,socle,.5 if min([u[2]-z0 for u in T if u[2]>z0+.1] or [9])>.7 else .32,T,pi,coin)
    if ba is False and band is False: FA.bandeau(B,r,L,z1-.16,st,h=.2,s=.07,c=coin)
    if not B.loin:
        y0,y1=(z0+.57 if socle else z0+.1),z1-(.2 if band is False else .85)
        for on,x,s in((coin[0],0.,1),(coin[1],L,-1)):
            if on: FA.chaine(B,r,x,s,y0,y1,pi) if B.pres else FA._bo(B,r,*sorted((x-s*.03,x+s*.43)),y0,y1,-.02,.03,pi,'xXZ')
    if band=='c': FA.corniche(B,r,L,z1-.8,FA.PIERRE,h=.8,c=coin)
    elif band: FA.bandeau(B,r,L,z1-.3,st,h=.22,s=.09,c=coin)
    sal and FS_.sale(B,r,L,z0-socle if z0<2 else z0,z1-.35,g,T);return r
def toit_kit(B,x0,x1,y0,y1,he,hf,axe='x',deb=.3,debp=.25,m=None,ms=None,**k):
    """base27.toit2 closed on all sides at all distances, rafter ends under the eaves"""
    base27.toit2(B,x0,x1,y0,y1,he,hf,axe,deb,debp,m,ms,**k)
    if axe=='x': u0,u1,v0,v1=x0,x1,y0,y1;f=lambda u,v,z:V3(u,v,z)
    else: u0,u1,v0,v1=y0,y1,x0,x1;f=lambda u,v,z:V3(v,u,z)
    c=(v0+v1)/2;W=(v1-v0)/2;kk=(hf-he)/W;hb=he-deb*kk;U0,U1=u0-debp,u1+debp;Lp=(W+deb)*math.hypot(1,kk)
    for s_ in(-1,1):
        e=f(0,1,0)*-s_;up=N3(e*1.+V3(0,0,kk));x=f(1,0,0)*(1 if np.cross(f(1,0,0),up)[2]>0 else -1);r=R(f(U0 if x@f(1,0,0)>0 else U1,c+s_*(W+deb),hb),x,up);L=U1-U0
        if B.moyen: B.boite(r,0,L,-.02,.03,-.15,.03,PO_B,'xXyZz');[B.boite(r,*q,0,Lp,-.16,.04,PO_B,'xXZz') for q in((-.02,.08),(L-.08,L+.02))]
        if B.loin: B.nappe(r,0,L,0,Lp,PO_B,0,dz=-.03,envers=True);B.boite(r,0,L,-.02,.0,-.12,.03,PO_B,'xXyZz')
        if B.pres:
            n=round((u1-u0)/.62)
            for i in range(n+1): u=u0+.1+(u1-u0-.2)*i/n;B.barre(f(u,c+s_*(W-.05),he-.24),f(u,c+s_*(W+deb-.06),hb-.20),(0,0,1),.09,.12,PO_B,0,True)
def pignon_kit(B,p0,p1,z,h,ep=.5,m=None,mi=None,**k):
    base27.pignon(B,p0,p1,z,h,ep,m,mi,**k)
    if B.loin: r,L=repere(p0,p1);B.face(r,[(L,z,-ep),(0,z,-ep),(L/2,z+h,-ep)],mi or m)

def dehors(B,r,L,z0,z1,T,coin,socle,volet,g):
    """added to every outside wall of the manor (called by lib_ml.fac): base of cut stone, blind bays on the bare lengths, string course"""
    if L<3.: return
    [clos(B,r,x,z0+.8,min(z0+2.75,z1-.62),PS,CIELP if volet is None else volet) for x in rythme(L,T)]
    if socle>=2.: soubass(B,r,L,z0,socle,.5,T,FA.PIERRE,coin)
import lib_ml;lib_ml.DEHORS=dehors;V_.VE=FA.CLAIR;import manoir_ml;DL=V_.DL=manoir_ml.DL=DLM
