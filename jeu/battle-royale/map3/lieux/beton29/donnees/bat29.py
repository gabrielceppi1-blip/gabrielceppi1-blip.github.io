"""bat29.py (29 dec.) : les batiments neufs de BETON-FRAIS : hotel de ville (aile finie + beffroi), aile en travaux, petit immeuble, base vie, centrale a beton ; et le petit kit (cloture, portail, bois, pierre).
bash py.sh bat29.py [vite] [noms] -> pret/<nom>.json/.bin ; « kit » = bf_kit2. La grue (grue_bf_tour) n'a pas change."""
import sys
_a=sys.argv[:]
from bat_bf import *
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA,kit31 as _k31,base as _ba,kit_bf as _kb
PIE,BRI,ARD=FA.PIERRE,FA.ROUGE_B,FA.ARD;_bo,_tri=FA._bo,FA._tri;ENT,OCB,PLF='ind_im_enduit','ind_im_ocre','ind_im_plafond';ENS,SF='ind_signes_bm','ind_bf_horloge';TOI='ind_toile'
MATB.update(FA.MATN);MATB[ENS]=dict(couleur='bf_enseigne_col.webp',rugosite=.8,metal=0.,verre=False);MATB[SF]=dict(couleur='bf_horloge_col.webp',rugosite=.7,metal=0.,verre=False)
MATB['ind_vt_toit']=dict(couleur='bf_toit_col.webp',rugosite=.95,metal=0.,verre=False)
COTE.update({ENS:1.,SF:1.});COTE.setdefault('ind_vt_toit',3.);COTE.setdefault(ARD,1.);_ba.SANS=tuple(_ba.SANS)+(ENS,SF)
_co=_ba.couleurs;PROPRE={PIE:(.45,.3),BRI:(.6,.45),ENT:(.6,.3),OCB:(.6,.3)}
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*.85
    return K,C
_ba.couleurs=_coul
CR,BN,NO=FA.T_CREME,FA.T_BRUN,FA.T_NOIR
S_BR=dict(FA.STYLES['rouge'],bois=CR,linteau='cle',carreaux=2,corniche=PIE,bandeau=(),chaine=True)
S_PI=dict(FA.STYLES['pierre'],bois=BN,linteau='cle',carreaux=2,corniche=PIE,bandeau=(),chaine=False)
def ens(B,r,x,y,w,k,z=.12):
    h=w/8;_bo(B,r,x-w/2-.08,x+w/2+.08,y-h/2-.08,y+h/2+.08,0,z-.015,PIE,'xXyYZ');B.face(r,[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],ENS,0,uv=np.array([(.003,(k+1)/4-.004),(.997,(k+1)/4-.004),(.997,k/4+.004),(.003,k/4+.004)]))
def horloge(B,r,x,y,d,z=.06):
    n=20 if B.pres else 10;A=[2*math.pi*i/n for i in range(n)];P=[(x+math.cos(t)*d/2,y+math.sin(t)*d/2) for t in A];B.face(r,[(*p,z) for p in P],SF,0,uv=np.array([(.5+.465*math.cos(t),.5-.465*math.sin(t)) for t in A]))
    B.loin or B.tube([r.p(*p,z) for p in P+P[:1]],.10,PIE,6)
def seuil(B,r,x0,x1,z=.3):
    for d,h in((.62,z),(1.1,z/2)): _bo(B,r,x0-.35,x1+.35,-.6,h,-.02,d,PIE,'xXYZ');B.bloc(r,x0-.35,x1+.35,-.6,h,0,d,'xXyYZ')
def pan(B,p,q,z0,z1,m,mi=None):
    r,L=repere(p,q);R_=tuple(np.arange(z0,z1,1.6)) if B.pres else (z0,);B.nappe(r,0,L,z0,z1,m,0,rangs=R_);B.bloc(r,0,L,z0,z1,-.24,0);mi and B.nappe(r,0,L,z0,z1,mi,0,rangs=R_,dz=-.24,envers=True);return r,L
def fleche(B,cx,cy,N,m=ARD,bute=True):
    for (a,z),(b_,y) in zip(N,N[1:]):
        for dx,dy in((0,-1),(1,0),(0,1),(-1,0)):
            t=(-dy,dx);c=lambda s,h,k:np.array((cx+dx*h+t[0]*s*h,cy+dy*h+t[1]*s*h,k));P=[c(-1,a,z),c(1,a,z)]+([c(1,b_,y),c(-1,b_,y)] if b_>.02 else [c(0,0,y)]);_tri(B,P,m,0,(dx,dy,.6));bute and B.bute(P)
def chem(B,x,y,z0,z1,w=.55,d=.4):
    B.boite(SOL,x-w,x+w,y-d,y+d,z0,z1,BRI,'xXyY');B.boite(SOL,x-w-.09,x+w+.09,y-d-.09,y+d+.09,z1,z1+.18,PIE,'xXyYzZ');B.bloc(SOL,x-w,x+w,y-d,y+d,z0,z1);B.pres and [B.tour((x+u,y,z1+.18),[(.13,0),(.10,.5),(.13,.55),(0,.55)],BRI,8) for u in(-.28,.28)]
def lampe(B,x,y,z,f=1.,port=9.):
    if not B.loin: B.tube([(x,y,z),(x,y,z-.55)],.012,PE,4,NOIR);B.tour((x,y,z-.95),[(0,0),(.17,.06),(.22,.2),(.17,.34),(.06,.4)],'ind_lampe',10)
    B.lampes.append((x,y,z-.8,(2.3*f,1.95*f,1.45*f),port,False))
def colonne(B,x,y,z0,z1,ra=.22): B.tour((x,y,z0),[(ra*1.5,0),(ra*1.5,.22),(ra,.34),(ra*.9,z1-z0-.4),(ra*1.5,z1-z0-.22),(ra*1.5,z1-z0)],PIE,18 if B.pres else 6);B.bloc(SOL,x-ra,x+ra,y-ra,y+ra,z0,z1)
ZA=[.3,4.85,8.85,12.45]
# ---------- 1. l'hotel de ville : l'aile finie et le beffroi ----------
def mairie(B):
    X,Y=16.,8.5;z0,z1,z2,z3=ZA;H=(9.475,12.725,.1,6.5)
    dalle_poly(B,rect(-X+.1,X-.1,-Y+.1,Y-.1),z0,.9,(),PIE,BB);dalle_poly(B,rect(8.1,X-.1,-9.9,-Y+.1),z0,.9,(),PIE,BB)
    dalle_poly(B,rect(-X+.1,X-.1,-Y+.1,Y-.1),z1,.3,[H],PL,PLF);dalle_poly(B,rect(8.1,X-.1,-9.9,-Y+.1),z1,.3,(),PL,PLF);dalle_poly(B,rect(-X+.1,X-.1,-Y+.1,Y-.1),z2,.3,(),PLF,PLF);dalle_poly(B,rect(8.1,X-.1,-9.9,-Y+.1),z2,.3,(),PLF,PLF)
    U=[z1,z2,z3];g=dict(mi=OCB,ferme={0},clims=0,cor=False)
    # south front
    p,q=(-X,-Y),(8.,-Y);po=(10.6,13.4,z0,3.45);r,_=FA.facade(B,p,q,[z0,z1],S_PI,['fff..fff'],troue=[po],haut=2.35,soub=0,g=1,**g);seuil(B,r,*po[:2])
    bal=(10.95,13.05,z1,7.45);FA.facade(B,p,q,U,S_BR,['fmf..fmf','fmffffmf'],troue=[bal],bas=0,soub=0,haut=2.05,g=2,mi=ENT,ferme={0},clims=0,cor=True,coins=(1,0))
    for x in(4.5,19.5): FA.oriel(B,r,x,ZA,1,3,S_BR,w=2.6,d=.85,num=int(x))
    # balcony, gable, name
    if not B.loin:
        _bo(B,r,8.5,15.5,z1-.32,z1,-.02,1.35,PIE,'xXyYZ');[_bo(B,r,x-.14,x+.14,z1-.85,z1-.32,0,.95,PIE,'xXyZ') for x in(8.9,10.2,13.8,15.1)]
        for a,b_ in(((-7.4,-9.7),(-.6,-9.7)),((-7.4,-8.5),(-7.4,-9.7)),((-.6,-9.7),(-.6,-8.5))): k,l=repere(a,b_);FA.balustrade(B,k,0,l,z1)
        for w in(po,bal): [_bo(B,r,a,b_,w[2],w[3],-.02,.09,PIE) for a,b_ in((w[0]-.26,w[0]),(w[1],w[1]+.26))];FA.linteau(B,r,w,dict(S_PI))
    B.bloc(r,8.5,15.5,z1-.32,z1,0,1.35);k,l=repere((-7.3,-Y-.05),(-.7,-Y-.05));FA.pignon_facade(B,k,l,z3,S_BR,h=3.5);ens(B,r,12.,8.22,6.6,0)
    # north, west, east
    n_=(11.4,14.2,z0,3.2);r2,_=FA.facade(B,(X,Y),(-X,Y),[z0,z1],S_PI,['fff..fffff'],troue=[n_],haut=2.35,soub=0,g=3,**g);seuil(B,r2,*n_[:2]);FA.facade(B,(X,Y),(-X,Y),U,S_BR,['ffffffffff']*2,bas=0,soub=0,haut=2.05,g=4,tuyaux=(.5,31.5),mi=ENT,ferme={0},clims=0,coins=(0,1))
    r3,_=FA.facade(B,(-X,Y),(-X,-Y),[z0,z1],S_PI,['fffff'],haut=2.35,soub=0,g=5,**g);FA.facade(B,(-X,Y),(-X,-Y),U,S_BR,['fffff']*2,bas=0,soub=0,haut=2.05,g=6,mi=ENT,ferme={0},clims=0)
    e1,e2=(11.,12.6,z0,2.95),(11.,12.6,z1,7.45);FA.facade(B,(X,-Y),(X,Y),[z0,z1],S_BR,['....'],troue=[e1],soub=0,g=7,**g);FA.facade(B,(X,-Y),(X,Y),U,S_BR,['....','mmmm'],troue=[e2],bas=0,soub=0,g=8,**g)
    for rr,l in((r,24.),(r2,32.),(r3,17.)): B.loin or (_bo(B,rr,-.06,l+.06,z1-.3,z1+.05,-.02,.13,PIE,'xXyYZ'),_bo(B,rr,-.06,l+.06,z2-.12,z2+.1,-.02,.09,PIE,'xXyYZ'))
    FA.soubassement(B,r,24.,z0,.45,.08,PIE,[po[:2]]);FA.soubassement(B,r2,32.,z0,.45,.08,PIE,[n_[:2]]);FA.soubassement(B,r3,17.,z0,.45,.08,PIE)
    # slate roof, dormers, corner turret, chimneys
    FA.mansarde(B,(-X,X,-Y,Y),z3,h=3.4,rec=1.9,st=S_BR,luc=dict(N=5,W=2),g=3,t=CR);[FA.lucarne(B,(x,-Y-.02),(0,-1),z3+.62,st=S_BR,num=(int(x)+20,3),t=CR) for x in(-11.5,-8.6,.6,3.5)]
    FA.tourelle(B,-X,-Y,1.75,ZA,S_BR,n=8,fleche=3.6,depuis=1);[chem(B,x,y,z3+1.5,z3+5.2) for x,y in((-9.6,3.2),(1.6,3.2),(-9.6,-3.4))]
    # the belfry
    a,c,y0,y1=8.,16.,-10.,-2.;S4=[(a,y0),(c,y0),(c,y1),(a,y1)];d=(2.55,5.45,z0,3.75);zb,zt=16.7,22.
    k,l=repere(S4[0],S4[1]);FA.facade(B,S4[0],S4[1],[z0,z1],S_PI,['..'],troue=[d],soub=0,**g);FA.facade(B,S4[0],S4[1],[z1,z2,z3,zb],S_BR,['F','F','F'],bas=0,soub=0,haut=2.2,cor=False,mi=ENT,ferme={0},clims=0,g=9);seuil(B,k,d[0]-.6,d[1]+.6)
    for p_,q_ in(((c,y0),(c,-Y)),((a,-Y),(a,y0))): pan(B,p_,q_,-.6,z1,PIE,OCB);pan(B,p_,q_,z1,z3,BRI,ENT)
    for i in(1,2,3): pan(B,S4[i],S4[(i+1)%4],z3-.3 if i!=1 else z3-.3,zb,BRI)
    for i in range(4):
        rr,l=repere(S4[i],S4[(i+1)%4]);pan(B,S4[i],S4[(i+1)%4],zb,zt,PIE);horloge(B,rr,l/2,19.9,2.7)
        if B.loin: continue
        _bo(B,rr,-.08,l+.08,zb-.2,zb+.15,-.02,.16,PIE,'xXyYZ');FA.corniche(B,rr,l,zt-.75,PIE,h=.85,pas=.62);FA.chaine(B,rr,0.,1,z3+.3,zt-.8,PIE);FA.chaine(B,rr,l,-1,z3+.3,zt-.8,PIE)
        _bo(B,rr,l/2-1.25,l/2+1.25,zb+.45,zb+1.55,.0,.04,PE,'xXyYZ',NO);B.pres and [B.boite(rr,l/2-1.2,l/2+1.2,y,y+.05,.04,.14,PE,'xXyYZ',BN) for y in np.arange(zb+.52,zb+1.5,.16)]
    B.loin or [B.boite(SOL,12-4.75,12+4.75,-6-4.75,-6+4.75,zt+.08,zt+.22,PE,'xXyYzZ',CR)]
    fleche(B,12.,-6.,[(4.7,zt+.22),(3.2,zt+1.5),(1.15,zt+4.4)]);B.boite(SOL,10.95,13.05,-7.05,-4.95,zt+4.3,zt+4.6,PIE,'xXyYzZ');[B.boite(SOL,12+s*.85-.12,12+s*.85+.12,-6+t*.85-.12,-6+t*.85+.12,zt+4.6,zt+6.1,PIE,'xXyY') for s in(-1,1) for t in(-1,1)]
    B.loin or B.tour((12,-6,zt+4.75),[(.55,0),(.5,.12),(.36,.5),(.2,.75),(0,.8)],PE,12,BN);B.boite(SOL,10.9,13.1,-7.1,-4.9,zt+6.1,zt+6.3,PIE,'xXyYzZ');fleche(B,12.,-6.,[(1.25,zt+6.3),(.45,zt+7.6),(0,zt+10.2)],bute=False);B.loin or B.tour((12,-6,zt+10.),[(.05,0),(.12,.2),(.05,.32),(.02,1.5),(0,1.55)],PE,8,CR)
    # the porch: two columns and a pediment
    if not B.loin:
        for s in(-1,1): colonne(B,12+s*2.05,-11.35,z0,4.05,.24)
        _bo(B,k,1.5,6.5,4.05,4.5,-.02,1.75,PIE,'xXyYZ');K=repere((9.5,-11.75),(14.5,-11.75))[0];B.face(K,[(-.15,4.5,0),(5.15,4.5,0),(2.5,5.75,0)],PIE);[_tri(B,[K.p(2.5+s*2.75,4.45,.12),K.p(2.5,5.8,.12),K.p(2.5,5.8,-1.75),K.p(2.5+s*2.75,4.45,-1.75)],ARD,0,(s*.5,0,1)) for s in(-1,1)]
        [_bo(B,k,a_,b_,z0,3.75,-.02,.1,PIE) for a_,b_ in((d[0]-.28,d[0]),(d[1],d[1]+.28))];_bo(B,k,d[0]-.3,d[1]+.3,3.75,4.05,-.02,.12,PIE)
        _bo(B,k,1.4,6.6,-.6,.3,0,2.3,PIE,'xXYZ')
        for rr,x,y in((r,10.,2.5),(r,14.,2.5),(k,2.,2.7),(k,6.,2.7),(r2,10.8,2.4),(r2,14.8,2.4)): FA.lanterne_mur(B,rr,x,y)
        FA.coffret(B,r2,3.2,1.2);FA.grille(B,r2,25.6,.62);FA.grille(B,r3,8.5,.62)
    B.bloc(k,1.4,6.6,-.6,.3,0,2.3);B.bloc(k,1.4,6.6,-.6,.15,2.3,2.8);B.loin or _bo(B,k,1.2,6.8,-.6,.15,0,2.8,PIE,'xXYZ')
    # inside
    volees(B,10.2,12.,.1,4.9,6.5,z0,z1-z0,1.45,PIE);garde(B,[(11.15,.02,z1),(9.4,.02,z1),(9.4,6.58,z1),(12.8,6.58,z1),(12.8,.02,z1)],1.05,NO,plinthe=False)
    px=-1.2;mur_m(B,(px,-Y+.25),(px,Y-.25),z0,z1-.3,OCB,[(6.6,9.9,z0,3.5)],.2,3,lint=False);mur_m(B,(px,-Y+.25),(px,Y-.25),z1,z2-.3,ENT,[(2.6,4.4,z1,7.3),(12.,13.8,z1,7.3)],.2,4,lint=False)
    for x in(-13.,-10.,-7.,1.,6.4): [colonne(B,x,y,z0,z1-.3) for y in(-3.6,3.6)]
    [lampe(B,x,y,z1-.3) for x,y in((-11.5,0.),(-4.,0.),(3.7,0.),(12.,-6.))];[lampe(B,x,y,z2-.3) for x,y in((-11.5,0.),(-4.,0.),(3.7,0.),(12.,-6.))]
    for x0,x1,y,z in((-12.,-7.,5.7,z0),(-11.5,-7.5,5.,z1)): B.boite(SOL,x0,x1,y-.35,y+.35,z,z+1.05,PE,'xXyY',BN);B.boite(SOL,x0-.08,x1+.08,y-.45,y+.45,z+1.05,z+1.12,PIE,'xXyYzZ');B.bloc(SOL,x0,x1,y-.35,y+.35,z,z+1.1)
    # panelling, moulding under the ceiling, stone frames, carpet, benches
    if not B.loin:
        e=.24;W_=[((8.,-Y+e),(-X+e,-Y+e),[(10.6,13.4)],[(10.95,13.05)]),((-X+e,Y-e),(X-e,Y-e),[(17.5,20.4)],[]),((-X+e,-Y+e),(-X+e,Y-e),[],[]),((px,-Y+e),(px,Y-e),[(6.6,9.9)],[(2.6,4.4),(12.,13.8)]),((px-.2,Y-e),(px-.2,-Y+e),[(6.6,9.9)],[(2.7,4.5),(12.1,13.9)])]
        for p_,q_,T0,T1 in W_:
            w_,l=repere(p_,q_)
            for z,T,top in((z0,T0,z1-.3),(z1,T1,z2-.3)):
                E_=[0.,*[v for t in T for v in t],l]
                for a_,b_ in zip(E_[::2],E_[1::2]):
                    if b_-a_<.1: continue
                    _bo(B,w_,a_,b_,z,z+.66,0,.04,PE,'xXyYZ',BN);_bo(B,w_,a_,b_,z+.66,z+.73,0,.08,PE,'xXyYZ',BN);_bo(B,w_,a_,b_,z,z+.14,.04,.07,PE,'xXyYZ',BN)
                _bo(B,w_,0,l,top-.22,top,0,.10,PLF,'yZ');_bo(B,w_,0,l,top-.34,top-.27,0,.05,PLF,'yYZ')
        for w_,T in((repere((px,-Y+e),(px,Y-e))[0],[(6.6,9.9,z0,3.5),(2.6,4.4,z1,7.3),(12.,13.8,z1,7.3)]),(repere((px-.2,Y-e),(px-.2,-Y+e))[0],[(6.6,9.9,z0,3.5),(2.7,4.5,z1,7.3),(12.1,13.9,z1,7.3)])):
            for a_,b_,za,zh in T: [_bo(B,w_,u,v,za,zh,-.01,.09,PIE) for u,v in((a_-.24,a_),(b_,b_+.24))];_bo(B,w_,a_-.32,b_+.32,zh,zh+.26,-.01,.13,PIE)
        horloge(B,repere((px-.2,Y-e),(px-.2,-Y+e))[0],8.25,4.02,.62,.05);B.boite(SOL,-5.1,-2.9,-Y+.3,4.4,z0,z0+.014,TOI,'Z',FA.T_BORD)
        for x,y in((-1.75,-5.6),(-1.75,5.4),(-15.3,-4.2),(-15.3,3.)): B.boite(SOL,x-.2,x+.2,y-1.4,y+1.4,z0+.40,z0+.47,PL,'xXyYzZ',fil='y');[B.boite(SOL,x-.17,x+.17,y+u-.05,y+u+.05,z0,z0+.40,PL,'xXyY') for u in(-1.1,1.1)];B.bloc(SOL,x-.2,x+.2,y-1.4,y+1.4,z0+.3,z0+.47)
    if not B.loin: [B.boite(SOL,x-1.5,x+1.5,y-.2,y+.2,z1+.38,z1+.45,PL,'xXyYzZ',fil='x') or [B.boite(SOL,x+u-.05,x+u+.05,y-.17,y+.17,z1,z1+.38,PL,'xXyY') for u in(-1.2,1.2)] for x in(-11.6,-7.6) for y in(-5.4,-3.6,-1.8,0.)]
# ---------- 2. la meme facade, encore en chantier ----------
def baie(B,p,q,zb,zt,k,g=0):
    """b brick with its stone sills, waiting for its windows; f finished; n brick being laid; P wide opening; a blocks and a door; o rail; t tarpaulin; . nothing"""
    r,L=repere(p,q)
    if k=='f': FA.facade(B,p,q,[zb,zt],S_BR,['ff'],bas=0,soub=0,haut=2.05,cor=False,mi=BL,ferme={0},clims=0,coins=(0,0),g=g)
    elif k in'bPa':
        T=[(c*L-.62,c*L+.62,zb+.85,zb+2.75) for c in(.27,.73)] if k=='b' else [(L/2-1.6,L/2+1.6,zb,zb+3.1)] if k=='P' else [(L*.5-.7,L*.5+.7,zb,zb+2.4)]
        mur_m(B,p,q,zb,zt,BRI if k!='a' else BL,T,.24,g,lint=False)
        if not B.loin:
            for t in T: _bo(B,r,t[0]-.22,t[1]+.22,t[3],min(t[3]+.26,zt),-.26,.06,PIE,'xXyYzZ');t[2]>zb+.3 and _bo(B,r,t[0]-.14,t[1]+.14,t[2]-.13,t[2],-.28,.1,PIE,'xXyYzZ')
    elif k=='n': inacheve(B,p,q,zb,(zt-zb)*.72,BRI,.24,g,1 if g%2 else -1)
    elif k=='o': garde(B,[(*p,zb),(*q,zb)],1.05,JAUNE)
    elif k=='t': voile_b(B,p,q,zb+.1,zt-.02,g,TOI,t=CR if g%2 else JAUNE);garde(B,[(*p,zb),(*q,zb)],1.05,GRIS,bute=False)
def chantier(B):
    X,Y=12.,8.5;Z=ZA;H=(-4.525,-1.475,.6,6.8);CX,CY=(-11.6,-5.8,0.,5.8,11.6),(-8.,0.,8.);ep=.28
    dalle_poly(B,rect(-X,X+.3,-Y,Y),Z[0],.9);dalle_poly(B,rect(-X,X+.3,-Y,Y),Z[1],ep,[H]);dalle_poly(B,rect(-X,X+.3,-Y,Y),Z[2],ep,[H]);dalle_poly(B,rect(-X,.4,-Y,Y),Z[3],ep,[H])
    for k in range(3):
        for x in CX:
            for y in CY: h=k<2 or x<1;lame(B,x,y,Z[k],Z[k+1]-ep if h else Z[k]+(2.7 if x<7 else 1.1),0,not h,.45,.45)
    B.loin or [fers(B,x,y,Z[3],.9) for x in CX[:3] for y in CY]
    P={'S':('bPbn','fbnO','bnOO'),'N':('nbbP','tnbf','oont'),'E':('na','to','oo')}
    for k in range(3):
        zb,zt=Z[k],Z[k+1]-ep
        for i,c in enumerate(P['S'][k]): baie(B,(CX[i],-Y+.03),(CX[i+1],-Y+.03),zb,zt,c,i*2+k)
        for i,c in enumerate(P['N'][k]): baie(B,(CX[4-i],Y-.03),(CX[3-i],Y-.03),zb,zt if (k<2 or i>1) else zb+2.6,c,i*2+k+7)
        if k==0: baie(B,(X+.2,-8.),(X+.2,0.),zb,zt,'n',3);baie(B,(X+.2,0.),(X+.2,8.),zb,zt,'a',5)
        elif k==1: garde(B,[(X+.2,-8.4,zb),(X+.2,-3.8,zb)],1.05,JAUNE);garde(B,[(X+.2,-2.4,zb),(X+.2,8.4,zb)],1.05,JAUNE);voile_b(B,(X+.25,1.),(X+.25,8.2),zb+.1,zt,4,TOI,bute=False,t=CR)
        else: garde(B,[(X+.2,-8.4,zb),(X+.2,2.4,zb)],1.05,JAUNE);garde(B,[(X+.2,3.8,zb),(X+.2,8.4,zb)],1.05,JAUNE)
    garde(B,[(-X,-Y+.1,Z[3]),(.3,-Y+.1,Z[3]),(.3,Y-.1,Z[3]),(-X,Y-.1,Z[3])],1.05,JAUNE)
    for k in range(3): volees(B,-3.8,-2.2,.6,5.2,6.8,Z[k],Z[k+1]-Z[k]);B.pres and B.lampes.append((-3.,-2.,Z[k]+3.6,(1.7,1.5,1.2),8.,False))
    for k in(1,2,3): garde(B,[(-2.9,.52,Z[k]),(-4.6,.52,Z[k]),(-4.6,6.88,Z[k]),(-1.4,6.88,Z[k]),(-1.4,.52,Z[k])],1.05,JAUNE)
    echaf(B,0.,12.2,-10.,-8.62,[Z[1],Z[2]],Z[2]+2.1,GRIS,dehors=-1,z0=-.2);pose(B,lambda k:tour_esc(k,[0.,Z[1],Z[2]],0.),X+.32,0,0,-90)
    voile_b(B,(6.,-10.1),(12.2,-10.1),Z[1]+.1,Z[2]+1.9,2,TOI,bute=False,t=CR)
    [etai(B,x,y,Z[1],Z[2]-ep,JAUNE) for x in(7.4,9.) for y in(-6.,-3.,3.,6.)];r=repere((-X,-Y),(X,-Y))[0]
    [coin_(B,x,y,Z[0],a,2.2,w,.36) for x,y,a,w in((-2.9,-Y,-90,3.4),(X+.3,4.,0,1.8),(-8.7,Y,90,3.2))]
# ---------- 3. le petit immeuble : gros oeuvre fini, brique a mi-hauteur, charpente ----------
def brique(B):
    X,Y=12.,7.;Z=[.3,3.9,7.3];ep=.26;CX,CY=(-11.7,-5.85,0.,5.85,11.7),(-6.7,0.,6.7);H=(-10.725,-7.675,-3.2,3.);T_=6.
    dalle_poly(B,rect(-X,X,-Y,Y),Z[0],.9);dalle_poly(B,rect(-X,X,-Y,Y),Z[1],ep,[H])
    for k in(0,1):
        for x in CX:
            for y in CY: (x in(-11.7,11.7) or y or k==0) and lame(B,x,y,Z[k],Z[k+1]-(ep if k==0 else .3),0,False,.4,.4)
    S_={'S':'bPbb','N':'bbPb'}
    for i in range(4):
        baie(B,(CX[i],-Y+.03),(CX[i+1],-Y+.03),Z[0],Z[1]-ep,S_['S'][i],i);baie(B,(CX[4-i],Y-.03),(CX[3-i],Y-.03),Z[0],Z[1]-ep,S_['N'][i],i+5)
        for p,q,g in(((CX[i],-Y+.03),(CX[i+1],-Y+.03),i),((CX[4-i],Y-.03),(CX[3-i],Y-.03),i+4)):      # first floor: bricks half way up, window places left open
            r,L=repere(p,q);h=1.35+.2*(g%3);c=(L/2-.65,L/2+.65);[(B.nappe(r,a,b_,Z[1],Z[1]+t,BRI,0),B.nappe(r,a,b_,Z[1],Z[1]+t,BRI,0,dz=-.24,envers=True),B.boite(r,a,b_,Z[1]+t-.01,Z[1]+t,-.24,0,BRI,'xXY'),B.bloc(r,a,b_,Z[1],Z[1]+t,-.24,0)) for a,b_,t in((0,c[0],h),(c[0],c[1],.9),(c[1],L,h))];B.loin or _bo(B,r,c[0]-.1,c[1]+.1,Z[1]+.9,Z[1]+1.02,-.28,.08,PIE,'xXyYzZ')
    for s in(-1,1):
        p,q=((-X+.03,Y),(-X+.03,-Y)) if s<0 else ((X-.03,-Y),(X-.03,Y));m=lambda a,b_:tuple(p[i]+(q[i]-p[i])*a/14. for i in(0,1));baie(B,p,m(7,0),Z[0],Z[1]-ep,'b',2);baie(B,m(7,0),q,Z[0],Z[1]-ep,'a' if s>0 else 'b',3)
        r,L=repere(p,q)
        if s<0:
            pan(B,p,q,Z[1],Z[2],BRI,BL);[B.face(r,P_,mm) for P_,mm in(([(0,Z[2],0),(L,Z[2],0),(L/2,Z[2]+4.,0)],BRI),([(L,Z[2],-.24),(0,Z[2],-.24),(L/2,Z[2]+4.,-.24)],BL))];B.bute([r.p(0,Z[2],0),r.p(L,Z[2],0),r.p(L/2,Z[2]+4,0)]);B.loin or [_bo(B,r,L/2-.7,L/2+.7,Z[2]+.3,Z[2]+1.9,.0,.03,PE,'xXyYZ',NO),_bo(B,r,L/2-.95,L/2+.95,Z[2]+.12,Z[2]+.3,0,.12,PIE),_bo(B,r,L/2-.95,L/2+.95,Z[2]+1.9,Z[2]+2.15,0,.1,PIE)]
        else: inacheve(B,p,m(7,0),Z[1],3.,BRI,.24,5,-1);inacheve(B,m(7,0),q,Z[1],3.,BRI,.24,6,1)
    volees(B,-10.,-8.4,-3.2,1.6,3.,Z[0],Z[1]-Z[0]);garde(B,[(-9.1,-3.28,Z[1]),(-10.8,-3.28,Z[1]),(-10.8,3.08,Z[1]),(-7.6,3.08,Z[1]),(-7.6,-3.28,Z[1])],1.05,JAUNE)
    # the timber roof: trusses, purlins, slates on the west third
    he,hf=Z[2],Z[2]+4.;ba=lambda a,b_,w=.12,h=.2:B.barre(a,b_,(0,0,1),w,h,WC,0,False)
    for x in np.linspace(-X+.4,X-.1,9 if not B.loin else 4):
        for s in(-1,1): ba((x,s*(Y+.5),he-.28),(x,0,hf));B.moyen or B.loin or ba((x,0,he+1.),(x,s*3.4,he+2.0),.1,.14)
        ba((x,-Y,he),(x,Y,he));B.loin or ba((x,0,he),(x,0,hf),.12,.12)
    for s in(-1,1): [ba((-X,s*(Y+.4)*(1-f),he-.2+f*4.2+.12),(X+.3,s*(Y+.4)*(1-f),he-.2+f*4.2+.12),.1,.1) for f in((.04,.35,.66) if not B.loin else (.35,))]
    ba((-X,0,hf+.1),(X+.3,0,hf+.1),.14,.2)
    for s in(-1,1): Q=[np.array(v) for v in((-X-.3,s*(Y+.6),he-.12),(-3.4,s*(Y+.6),he-.12),(-3.4,0,hf+.3),(-X-.3,0,hf+.3))];_tri(B,Q,ARD,0,(0,s*.6,1));_tri(B,[v-np.array((0,0,.05)) for v in Q],WC,0,(0,-s*.6,-1));B.bute(Q)
    chem(B,-10.6,-2.2,he+1.5,hf+1.6);[coin_(B,x,y,Z[0],a,2.,w,.36) for x,y,a,w in((-2.9,-Y,-90,3.2),(-2.9,Y,90,3.2),(X,3.5,0,1.8))];echaf(B,.2,12.,Y+.12,Y+1.5,[Z[1]],Z[1]+2.,GRIS,dehors=1,z0=-.2)
    B.lampes+=[(0.,0.,3.2,(1.8,1.6,1.2),9.,False)] if B.pres else []
# ---------- 4. la base vie : quatre cabanes en ligne ----------
def base_vie29(B):
    for i in range(4):
        x=-11.4+7.6*i;pose(B,lambda k,i=i:cabine(k,'creme',JAUNE,True,2*i+(0 if i%3 else 2)),x,0,0,0)
        for s in(-1,1): Q=[(x-3.35,s*1.75,2.62),(x+3.35,s*1.75,2.62),(x+3.35,0,3.45),(x-3.35,0,3.45)];_tri(B,Q,'ind_zinc',0,(0,s*.5,1));_tri(B,[(a,b_,c-.05) for a,b_,c in Q],WC,0,(0,-s*.5,-1));B.bute([np.array(q) for q in Q]);B.loin or B.boite(SOL,x-3.35,x+3.35,s*1.75-.03,s*1.75+.03,2.5,2.66,PE,'xXyYzZ',JAUNE)
        for s in(-1,1): r=repere((x-s*3.,s*1.25) if 0 else (x+s*3.,-s*1.25),(x+s*3.,s*1.25))[0];B.face(r,[(0,2.6,0),(2.5,2.6,0),(1.25,3.4,0)],PE,CR)
        if B.pres: r=R((x,-1.25,0),(1,0,0),(0,0,1));FA.lanterne_mur(B,r,-2.5,1.8,.8,5.)
    B.tablier(-14.9,-2.75,14.9,-1.3,.16,WC,.14,SOMBRE);[coin_(B,x,-2.75,.16,-90,1.,2.,.2) for x in(-9.,0.,9.)];r=R((0.,-1.27,0),(1,0,0),(0,0,1));B.loin or ens(B,R((-11.4,-1.27,0),(1,0,0),(0,0,1)),1.,2.42,2.4,3,.08)
# ---------- 5. la centrale a beton ----------
def centrale(B):
    silo_=lambda k:_kb.silo(k)
    for x in(.6,4.2): pose(B,silo_,x,3.6,0,0)
    # the mixer on its frame: the lorry goes underneath (x -5.6)
    c=-5.6;zp=4.7;[(B.boite(SOL,c+s*2.5-.14,c+s*2.5+.14,y-.14,y+.14,-.4,zp,PE,'xXyY',JAUNE),B.bloc(SOL,c+s*2.5-.16,c+s*2.5+.16,y-.16,y+.16,-.4,zp)) for s in(-1,1) for y in(-2.3,2.3)]
    B.tablier(c-2.9,-2.7,c+2.9,2.7,zp,LM,.2,SOMBRE);garde(B,[(c+2.8,-1.2,zp),(c+2.8,-2.6,zp),(c-2.8,-2.6,zp),(c-2.8,2.6,zp),(c+2.8,2.6,zp),(c+2.8,.2,zp)],1.05,JAUNE)
    B.loin or [B.barre((c+s*2.5,-2.3,.3),(c+s*2.5,2.3,4.4),(1,0,0),.07,.07,PE,JAUNE) for s in(-1,1)]
    B.boite(SOL,c-1.5,c+1.5,-1.4,1.4,zp+.5,zp+2.1,PE,'xXyYzZ',CR);B.bloc(SOL,c-1.5,c+1.5,-1.4,1.4,zp,zp+2.1);fleche(B,c,0.,[(1.75,zp+2.16),(.0,zp+3.2)],'ind_zinc');B.boite(SOL,c-1.75,c+1.75,-1.75,1.75,zp+2.08,zp+2.16,PE,'xXyYzZ',CR);B.tour((c,0,zp-1.05),[(.3,0),(.42,.5),(.9,1.05)],PE,14,GRIS);B.loin or [B.boite(SOL,c+s*1.2-.08,c+s*1.2+.08,t*1.1-.08,t*1.1+.08,zp,zp+.5,PE,'xXyY',SOMBRE) for s in(-1,1) for t in(-1,1)]
    ens(B,repere((c-1.5,-1.4),(c+1.5,-1.4))[0],1.5,zp+1.3,2.7,2,.04)
    # screws from the silos to the mixer, the belt from the bins, the stairs
    B.loin or [B.tube([(x,3.6,1.7),(x-.9,2.6,3.2),(c+1.2,.5+.5*i,zp+2.)],.14,PE,8,GRIS) for i,x in enumerate((.6,4.2))]
    a,b_=np.array((7.4,-2.2,.9)),np.array((c+1.2,-.6,zp+2.6));B.barre(a,b_,(0,0,1),.8,.14,PE,SOMBRE,True);d=(b_-a)/np.linalg.norm(b_-a);n=np.cross(d,(0,0,1.));n/=np.linalg.norm(n);[B.barre(a+n*s*.42+V3(0,0,.12),b_+n*s*.42+V3(0,0,.12),(0,0,1),.05,.22,PE,JAUNE,False) for s in(-1,1)];B.loin or [B.tube([(*(a+(b_-a)*f+n*s*.4)[:2],-.2),tuple(a+(b_-a)*f+n*s*.4)],.05,PE,6,JAUNE) for f in(.3,.62) for s in(-1,1)]
    [B.barre((7.4+s*.9,-2.2+t*.9,2.),(7.4+s*.3,-2.2+t*.3,1.),(0,0,1),.05,.05,PE,JAUNE,False) for s in(-1,1) for t in(-1,1)];fleche(B,7.4,-2.2,[(.35,1.),(1.1,2.1)],PE);[B.boite(SOL,7.4+s*.95-.05,7.4+s*.95+.05,-2.2+t*.95-.05,-2.2+t*.95+.05,-.2,2.,PE,'xXyY',JAUNE) for s in(-1,1) for t in(-1,1)];B.bloc(SOL,6.4,8.4,-3.2,-1.2,0,2.1)
    B.escalier((c+2.8+6.2,-.5,0),(-1,0),6.2,zp,1.1,JAUNE,SOMBRE)
    # three bins of concrete: sand, gravel, sand
    for i in range(4): x=-1.6+4.1*i;B.boite(SOL,x-.15,x+.15,-6.,-3.6 if i<2 else -3.6,-.6,1.9,BB,'xXyYZ');B.bloc(SOL,x-.15,x+.15,-6.,-3.6,-.6,1.9)
    B.boite(SOL,-1.75,10.85,-6.15,-5.85,-.6,1.9,BB,'xXyYZ');B.bloc(SOL,-1.75,10.85,-6.15,-5.85,-.6,1.9)
    for i,(m,h) in enumerate(((SA_,1.5),(BB,1.15),(SA_,1.3))): butte_=lambda k,m=m,h=h,i=i:butte(k,1.85,1.5,h,m,i+2,raide_=1.5);pose(B,butte_,.45+4.1*i,-4.6,0,0)
# ---------- le petit kit ----------
def portail(B):
    for s in(-1,1):
        B.boite(SOL,s*4.75-.45,s*4.75+.45,-.45,.45,-.32,3.1,BRI,'xXyY');B.boite(SOL,s*4.75-.55,s*4.75+.55,-.55,.55,3.1,3.35,PIE,'xXyYzZ');B.boite(SOL,s*4.75-.52,s*4.75+.52,-.52,.52,-.32,.5,PIE,'xXyYZ');B.bloc(SOL,s*4.75-.5,s*4.75+.5,-.5,.5,-.32,3.35)
        [B.boite(SOL,s*4.75+u-.06,s*4.75+u+.06,v-.06,v+.06,3.35,6.4,PE,'xXyYZ',JAUNE) for u in(-.3,.3) for v in(-.2,.2)]
        # the open leaf, swung inwards
        x=s*4.2;B.loin or ([B.tube([(x,.5,z),(x,4.4,z)],.035,PE,6,JAUNE) for z in(.25,1.2,2.2)],[B.tube([(x,y,.25),(x,y,2.2)],.03 if y in(.5,4.4) else .014,PE,5,JAUNE) for y in(np.linspace(.5,4.4,14) if B.pres else (.5,4.4))]);B.bloc(SOL,x-.04,x+.04,.5,4.4,.2,2.2)
    [B.boite(SOL,-5.1,5.1,v-.06,v+.06,z,z+.12,PE,'xXyYzZ',JAUNE) for v in(-.2,.2) for z in(5.3,6.28)];n=12
    if not B.loin: [B.tube([(-5+10*i/n,v,5.36 if i%2 else 6.3),(-5+10*(i+1)/n,v,6.3 if i%2 else 5.36)],.03,PE,5,JAUNE) for i in range(n) for v in(-.2,.2)]
    ens(B,repere((-5,-.28),(5,-.28))[0],5.,5.86,6.4,1,.06)
def bois(B):
    for j in range(4):
        for i in range(5): B.boite(SOL,-2.1+.03*((i*7+j*3)%4),2.1-.03*((i*5+j)%4),-.6+.245*i,-.6+.245*i+.215,.14+.27*j,.14+.27*j+.215,WC,'xXyYZ',fil='x',dec=(i*.37+j*.7,i*.3+j*.21))
        B.loin or [B.boite(SOL,x-.05,x+.05,-.62,.62,.085+.27*j,.14+.27*j,WC,'xXyY',fil='y') for x in(-1.5,0,1.5)]
    B.loin or [B.boite(SOL,x-.06,x+.06,-.6,.6,-.15,.1,WC,'xXyY') for x in(-1.5,0,1.5)];B.bloc(SOL,-2.1,2.1,-.6,.62,0,1.2)
def pierre(B):
    k=random.Random(3)
    for j in range(2):
        for i in range(3):
            for m in range(2): x=-1.32+.9*i;y=-.62+.64*m;d=k.uniform(-.03,.03);B.boite(sols(x+.42,y+.3,0,k.uniform(-2,2)),-.42+d,.42,-.29,.29,.15+.58*j,.15+.56+.58*j,PIE,'xXyYZ',dec=(i*.7+j*.4,m*.5+j*.3))
    [B.boite(SOL,-1.4,1.4,y-.06,y+.06,-.15,.15,WC,'xXyYZ',fil='x') for y in(-.5,0,.5)];B.bloc(SOL,-1.35,1.4,-.62,.62,0,1.3)
class _Pied:
    """the hoarding of kit_bf, its concrete foot cut to 24 cm: the plateau is flat"""
    def __init__(s,nom=None): s.nom=nom
    def __call__(s,B):
        f,g_=B.boite,B.bloc;h=lambda v:-.24 if v==-1.3 else v
        B.boite=lambda r,a,b_,c,d,e,k,*q,**w:f(r,a,b_,c,d,h(e),k,*q,**w);B.bloc=lambda r,a,b_,c,d,e,k,*q,**w:g_(r,a,b_,c,d,h(e),k,*q,**w);palis(B,'creme',JAUNE,s.nom);B.boite,B.bloc=f,g_
def briques29(B):
    """two pallets of the bricks of the walls, strapped"""
    for i,(x,h) in enumerate(((-.72,1.2),(.72,1.0))):
        [B.boite(SOL,x-.62,x+.62,y-.06,y+.06,-.12,.15,WC,'xXyYZ',fil='x') for y in(-.48,0,.48)];B.boite(SOL,x-.6,x+.6,-.55,.55,.15,.15+h,BRI,'xXyYZ',dec=(i*.4,.3*i));B.bloc(SOL,x-.62,x+.62,-.56,.56,0,.15+h)
        B.loin or [B.boite(SOL,x+u-.02,x+u+.02,-.56,.56,.15,.16+h,PE,'xXyYZ',GRIS) for u in(-.3,.3)]
KIT2=dict(bf_briques29=briques29,bf_palis_c=_Pied(),bf_palis_cn=_Pied('nom'),bf_portail=portail,bf_bois=bois,bf_pierre=pierre)
def vue_sol(B):
    f=lambda P,z,m:B.face(SOL,[(x,y,z) for x,y in P],m) if 0 else quad(B,[(x,y,z) for x,y in P],(0,0,1),m)
    for x in range(-130,130,20):
        for y in range(-100,110,20): f([(x,y),(x+20,y),(x+20,y+20),(x,y+20)],.03,TR)
    for i,(w,ax) in enumerate(PB.ALLEES):
        for a,b_ in zip(ax,ax[1:]):
            L=math.dist(a,b_);d=((b_[0]-a[0])/L,(b_[1]-a[1])/L);n=(-d[1],d[0]);m=max(1,round(L/8))
            for k in range(m): p=[(a[0]+d[0]*L*t,a[1]+d[1]*L*t) for t in(k/m,(k+1)/m)];f([(p[0][0]-n[0]*w,p[0][1]-n[1]*w),(p[1][0]-n[0]*w,p[1][1]-n[1]*w),(p[1][0]+n[0]*w,p[1][1]+n[1]*w),(p[0][0]+n[0]*w,p[0][1]+n[1]*w)],.06+.004*i,SA_)
F29={'entrepot_bf_mairie':mairie,'entrepot_bf_chantier':chantier,'entrepot_bf_brique':brique,'entrepot_bf_base':base_vie29,'entrepot_bf_centrale':centrale,'vue_sol':vue_sol}
if __name__=='__main__':
    vite='vite' in _a;N=[a for a in _a[1:] if a!='vite'] or [*F29,'kit'];import traceback
    for n in N:
        try:
            P=Paquet()
            if n=='kit': [fab(P,k,f,5 if vite else 12) for k,f in KIT2.items()];ecrit(P,'bf_kit2')
            else: fab(P,n,F29[n],5 if vite else 14);ecrit(P,n)
            print('OK29',n,flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
