"""neufs_vt.py [noms] : les sept batiments neufs de VERTIGE (29 dec.), faits avec batir/facade.py, a la place des anciens (memes noms, memes places) -> pret/entrepot_vt_<nom>. Repere local de plan_vt.BAT : x, y ; S = cote y mini."""
import sys,os,math,random
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/rue29/donnees')
from lib_vt import *
import plan_vt as PB
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees')
import facade as FA
ROUILLE_=globals().get('BRUN',SOMBRE);rect=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
MATV.update({'ind_ru_brique':dict(couleur='vt_ru_brique_col.webp',relief='tf_brique_nor.webp',rugosite_metal='tf_brique_arm.webp',rugosite=.95,metal=0.,verre=False)});COTE['ind_ru_brique']=COTE['ind_tf_brique']
_t=open(D+'donnees/batis_ru.py',encoding='utf8').read();exec('def escalier(B,xa'+_t.split('def escalier(B,xa')[1].split('ROUILLE_=globals')[0].replace("'ind_ru_brique'","CAGE[0]").replace("c=CR['blanc']","c=ENDUIT"))
CAGE=[FA.ROUGE_B];ENDUIT='ind_im_enduit';PLAF='ind_im_plafond';CR=dict(CR,menthe='ind_im_sauge',jaune='ind_im_ocre',blanc='ind_im_enduit',bleu='ind_im_bleu');ST=FA.STYLES;S_=lambda n,**k:{**ST[n],**k}
def cotes(R_): x0,x1,y0,y1=R_;P=rect(*R_);return {'S':(P[0],P[1]),'E':(P[1],P[2]),'N':(P[2],P[3]),'W':(P[3],P[0])}
def coque(B,R_,Z,st,F,ouverts=(),mi=None,g=0,**k):
    """the four fronts. F: {side: (plan, options)}; gives {side: (frame, holes)}"""
    o={}
    for i,(c,(p,q)) in enumerate(cotes(R_).items()): pl,op=F[c];o[c]=FA.facade(B,p,q,Z,op.pop('st',st) if 'st' in op else st,pl,g=g*4+i,mi=mi if ouverts else None,ferme=set(ouverts) if ouverts else True,**{**k,**op})
    return o
def toiture(B,R_,z,st,trou=(),n=3,g=0,h=.75):
    """felt, low wall, and the few things of a roof"""
    FA.toit(B,rect(*R_),z,st,h);x0,x1,y0,y1=R_;dalle_poly(B,rect(x0+.2,x1-.2,y0+.2,y1-.2),z+.02,.24,list(trou),m=TO_,mb=PLAF)
    if B.loin: return
    q=random.Random(g)
    for i in range(n):
        x,y=x0+(x1-x0)*(i+.5)/n+q.uniform(-.6,.6),(y0+y1)/2+(1 if i%2 else -1)*(y1-y0)*.24
        if any(t[0]-1.4<x<t[1]+1.4 and t[2]-1.4<y<t[3]+1.4 for t in trou): continue
        if i%3==0:       # a brick stack with its pots
            bx(B,SOL,x-.55,x+.55,y-.32,y+.32,z,z+1.7,st['mur'],'xXyY',0,True);bx(B,SOL,x-.63,x+.63,y-.40,y+.40,z+1.7,z+1.82,st['pierre'],'xXyYzZ');B.pres and [B.tour((x+u,y,z+1.82),[(.13,0),(.11,.42),(.14,.45),(.10,.46)],PE,8,BRUN_) for u in(-.3,.3)]
        elif i%3==1:     # an air box on its feet
            bx(B,SOL,x-.8,x+.8,y-.5,y+.5,z+.18,z+1.15,PE,'xXyYzZ',GRIS,True);B.pres and (B.tour((x,y,z+1.15),[(.42,0),(.42,.05),(.36,.06)],PE,14,SOMBRE),FA.grille(B,R((x,y-.5,z+.3),(1,0,0),(0,0,1)),0,0,1.3,.65,GRIS))
        else: B.tour((x,y,z),[(.16,0),(.16,.9),(.30,.95),(.30,1.05),(0,1.22)],PE,10,GRIS)
BRUN_=FA.T_BRUN
def combles(B,R_,Z,st,luc,g=0,h=3.,rec=1.35,chem=2):
    """the roof of slate with its dormers, two stacks"""
    I=FA.mansarde(B,R_,Z[-1],h,rec,{**st,'bois':FA.T_CREME},luc,g);x0,x1,y0,y1=R_;z=Z[-1]+h
    if B.loin: return
    for k in range(chem):
        x=x0+(x1-x0)*(k+.5)/chem;y=(y0+y1)/2;bx(B,SOL,x-.5,x+.5,y-.3,y+.3,z-.1,z+1.5,st['mur'],'xXyY',0,True);bx(B,SOL,x-.58,x+.58,y-.38,y+.38,z+1.5,z+1.62,st['pierre'],'xXyYzZ');B.pres and [B.tour((x+u,y,z+1.62),[(.13,0),(.11,.42),(.14,.45),(.10,.46)],PE,8,BRUN_) for u in(-.28,.28)]
def toit_pente(B,R_,z,h,axe='x',deb=.45,m=FA.ARD,t=FA.T_CREME,cotes=(1,1)):
    """two slopes of slate, the ridge along axe, with a real edge"""
    x0,x1,y0,y1=R_;q=lambda a,b_,c:(a,b_,c) if axe=='x' else (b_,a,c);(a0,a1),(b0,b1)=((x0,x1),(y0,y1)) if axe=='x' else ((y0,y1),(x0,x1));c=(b0+b1)/2;p=h/(c-b0);e=deb
    for s in(-1,1):
        u=c+s*(c-b0+e);n=q(0,s*p,1);P=[q(a0-e*cotes[0],u,z-p*e),q(a1+e*cotes[1],u,z-p*e),q(a1+e*cotes[1],c,z+h),q(a0-e*cotes[0],c,z+h)];FA._tri(B,P,m,0,n);B.bute([np.array(v) for v in P])
        if not B.loin: FA._tri(B,[(v[0],v[1],v[2]-.14) for v in P],PE,t,tuple(-k for k in n));B.barre(np.array(P[0])-(0,0,.07),np.array(P[1])-(0,0,.07),(0,0,1),.06,.16,PE,t,True);[B.barre(np.array(P[i])-(0,0,.07),np.array(P[j])-(0,0,.07),(0,0,1),.06,.16,PE,t,True) for i,j in((0,3),(1,2))]
    B.barre(np.array(q(a0-e*cotes[0],c,z+h+.02)),np.array(q(a1+e*cotes[1],c,z+h+.02)),(0,0,1),.22,.10,PE,FA.T_ACIER,True)
def lampe(B,x,y,z,f=1.9,port=11.,bas=True):
    """a round ceiling lamp and the halo it leaves"""
    if B.pres: B.tour((x,y,z-.10),[(0,0),(.15,.0),(.17,.05)],'ind_lampe',12);B.tour((x,y,z-.06),[(.19,0),(.21,.03),(.21,.06)],PE,12,SOMBRE)
    B.lampes.append((x,y,z-.35,(1.*f,.83*f,.58*f),port,bas))
def plinthe(B,x0,x1,y0,y1,z,T=(),t=SOMBRE):
    """a dark skirting along the four walls of a room, cut at the doors (T: boxes x0,x1,y0,y1)"""
    if not B.pres: return
    for (a,b_),(c,d) in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
        L=math.dist((a,b_),(c,d));u=((c-a)/L,(d-b_)/L);n=(-u[1],u[0]);K=[0.,L]
        for t_ in T:
            P=[(x-a)*u[0]+(y-b_)*u[1] for x in t_[:2] for y in t_[2:]];Q=[(x-a)*n[0]+(y-b_)*n[1] for x in t_[:2] for y in t_[2:]]
            if min(Q)<.1 and max(Q)>-.1: K+=[max(0,min(P)),min(L,max(P))]
        K=[0.]+sorted(K[2:])+[L];r=R((a+u[0]*L,b_+u[1]*L,z),(-u[0],-u[1],0),(0,0,1))
        for i in range(0,len(K)-1,2):
            if K[i+1]-K[i]>.05: B.boite(r,L-K[i+1],L-K[i],0,.13,.0,.022,PE,'YZ',t)
def huisserie(B,p,q,a0,a1,z,h=2.12,ep=.14,t=SOMBRE):
    """the frame of an inside door, both faces"""
    if not B.pres: return
    r,L=repere(p,q)
    for x0,x1,y0,y1 in((a0-.09,a0,0,h+.09),(a1,a1+.09,0,h+.09),(a0,a1,h,h+.09)): B.boite(r,x0,x1,z+y0,z+y1,-ep-.02,.02,PE,'xXyYzZ',t)
def etage(B,R_,k,Z,sol,trou=(),haut=False,ep=.24):
    """floor k: its slab (and the ceiling above when haut)"""
    x0,x1,y0,y1=R_;i=(x0+ep,x1-ep,y0+ep,y1-ep);dalle_poly(B,rect(*i),Z[k]+(.03 if k==0 else 0),.22,list(trou) if k else [],m=sol,mb=PLAF)
    if haut: dalle_poly(B,rect(*i),Z[k+1],.22,list(trou),m=BB,mb=PLAF)
    return i
def mur_net_(B,p,q,z0,z1,m,T=(),ep=.14):
    """an inside wall, clean, cut fine enough for the light of the lamps to lie smoothly"""
    r,L=repere(p,q);K=dict(rangs=tuple(np.arange(z0,z1,.8)),pas=1.)
    B.nappe(r,0,L,z0,z1,m,0,'plat',T,**K);B.nappe(r,0,L,z0,z1,m,0,'plat',T,dz=-ep,envers=True,**K);[B.tableau(r,*t_,ep,m,0,False) for t_ in T]
    X=sorted({0.,L,*[v for t_ in T for v in t_[:2]]})
    for a,b_ in zip(X,X[1:]):
        t_=next((t_ for t_ in T if t_[0]<(a+b_)/2<t_[1]),None);B.bloc(r,a,b_,t_[3] if t_ else z0,z1,-ep,0,'xXyYzZ')
def cloison(B,p,q,z0,z1,m,portes=(),g=0):
    mur_net_(B,p,q,z0,z1,m,[(a,a+1.15,z0,z0+2.15) for a in portes],.14);[huisserie(B,p,q,a,a+1.15,z0,2.15) for a in portes]
# ---------------------------------------------------------------- 1. loft : l'angle de la rue de l'ouest (la photo du joueur)
def loft(B):
    R_=(-9,9,-12,12);Z=[.10,4.4,7.7,10.9,14.1,17.3];st=S_('rouge');x0,x1,y0,y1=R_;ouv=(0,1)
    # east front, on the street: two shops one can enter, the door of the flats in the middle
    Lb=24.;b1,b2=(.35,9.6),(14.4,23.65);pd=12.
    pb=lambda a,b_,f:(lambda xi0,xi1,dl:(xi0+dl/2+.05+(xi1-xi0-dl-.1)*f))(a+.34,b_-.34,1.25)
    trE=[(b1[0]+.05,b1[1]-.05,Z[0],Z[0]+4.0),(b2[0]+.05,b2[1]-.05,Z[0],Z[0]+4.0),(pd-.575,pd+.575,Z[0],Z[0]+2.9)]
    F=dict(E=(['.........','fffffffff']+['fffffffff']*3,dict(troue=trE,fer=(3,5),tuyaux=(.2,23.8))),S=(['fffff']*2+['fwfff']+['fffff']*2,{}),W=(['ffmmmfff','ffffffff','ffffffff','fffwffff','ffffffff'],dict(cor=False,troue=[(9.4,10.55,Z[0],Z[0]+2.3)])),N=(['ffwff']+['fffff']*4,dict(cor=False)))
    o=coque(B,R_,Z,st,F,ouv,ENDUIT,1);r=o['E'][0]
    FA.boutique(B,r,*b1,Z[0],4.0,st,k=0,t=FA.T_VERT,porte=.75,sto=(FA.T_ROUGE,FA.T_CREME),ouverte=True);FA.boutique(B,r,*b2,Z[0],4.0,st,k=1,t=FA.T_BLEU,porte=.25,sto=(FA.T_BLEU,FA.T_CREME),ouverte=True);FA.porte_immeuble(B,r,pd,Z[0],st,FA.T_VERT)
    FA.tourelle(B,9.,-12.,2.5,Z,{**st,'bois':FA.T_CREME},8,3.6,60,1);FA.oriel(B,o['S'][0],7.2,Z,1,4,st,3.,.8,31);FA.oriel(B,r,21.,Z,1,4,st,2.7,.75,37);[FA.lanterne_mur(B,r,x,3.0) for x in(11.1,12.9)];B.loin or FA.reservoir(B,4.6,6.6,Z[-1])
    w=o['W'][0];FA.coffret(B,w,7.6);FA.applique(B,w,9.98,2.9);FA.grille(B,w,12.2,3.2);s=o['S'][0];FA.coffret(B,s,3.75,1.2);n=o['N'][0]
    CAGE[0]=st['mur'];xa,ya,run=-8.7,-2.2,3.1;tr=(xa,xa+3.1,ya,ya+1.35+run+1.3)
    if B.loin: toiture(B,R_,Z[-1],st,(),4,1);return
    if not B.pres: bx(B,SOL,tr[0],tr[1],tr[2],tr[3],Z[-1],Z[-1]+2.6,st['mur'],'xXyYZ');toiture(B,R_,Z[-1],st,(tr,),4,1);return
    toiture(B,R_,Z[-1],st,(tr,),4,1);B.couche='in';escalier(B,xa,ya,Z[:-1],Z[-1],run,GRIS,(0,1));B.couche='near'
    i=etage(B,R_,0,Z,DL);etage(B,R_,1,Z,PQ_,(tr,),True);X0,X1,Y0,Y1=i;B.dedans.append((X0,Y0,X1,Y1,Z[0]-.1,Z[2]))
    # ground floor: two shops, the hall of the flats between them, a back room
    cloison(B,(X1,-2.3),(X0,-2.3),Z[0],Z[1]-.22,CR['menthe'],(11.6,),1);cloison(B,(X0,2.3),(X1,2.3),Z[0],Z[1]-.22,CR['jaune'],(5.2,),2) if 0 else cloison(B,(-5.4,3.6),(X1,3.6),Z[0],Z[1]-.22,CR['jaune'],(1.4,),2)
    [lampe(B,x,y,Z[1]-.22) for x,y in((-3,-7.2),(4.5,-7.2),(4.5,7.8),(-3,7.8),(3,.6),(-4.4,.6))]
    # first floor: a corridor and four rooms
    zz=Z[1];h=Z[2]-.22;cloison(B,(-5.6,-2.4),(X1,-2.4),zz,h,ENDUIT,(2.,9.),3);cloison(B,(X1,1.2),(-5.6,1.2),zz,h,ENDUIT,(3.,10.4),4);cloison(B,(1.6,Y0),(1.6,-2.4),zz,h,ENDUIT,(4.4,),5);cloison(B,(1.6,1.2),(1.6,Y1),zz,h,ENDUIT,(6.,),6)
    [lampe(B,x,y,h) for x,y in((-3.4,-7),(5.2,-7),(-3.4,6.5),(5.2,6.5),(-1,-.6),(5,-.6))];plinthe(B,X0,X1,Y0,Y1,zz)
# ---------------------------------------------------------------- 2. hotel : six etages, coin de rue
def hotel(B):
    R_=(-11,11,-7.5,7.5);Z=[.10,4.6,7.8,11.,14.2,17.4];st=S_('chamois',corniche=FA.PIERRE);ouv=(0,1);E_=['......','ffffff','ffffff','ffffff','ffffff','ffffff']
    pd=7.5;trE=[(pd-1.0,pd+1.0,Z[0],Z[0]+3.05),(.9,5.4,Z[0]+.8,Z[0]+3.4),(9.6,14.1,Z[0]+.8,Z[0]+3.4)]
    F=dict(E=(['.....','fffff','fffff','fffff','fffff'],dict(troue=trE,tuyaux=(.2,14.8),clims=.08)),S=(['ffffff','ffffff','ffffff','ffffff','fwffff'],{}),N=(['ffmfff','ffffff','ffffff','ffffff','ffffff'],dict(troue=[(8.0,9.15,Z[0],Z[0]+2.3)])),W=(['fwff']+['ffff']*4,dict(cor=False)))
    o=coque(B,R_,Z,st,F,ouv,ENDUIT,2);r=o['E'][0]
    for x0,x1,y0,y1 in trE[1:]:
        FA.vitre(B,r,x0,x1,y0,y1,-.16,(3,0),FA.CLAIR);B.bloc(r,x0,x1,y0,y1,-.18,-.14,'zZ')
        if not B.loin: [FA._bo(B,r,a,b_,c,d,-.20,-.08,PE,'xXyYZ',FA.T_VERT) for a,b_,c,d in((x0,x1,y0,y0+.09),(x0,x1,y1-.09,y1),(x0,x0+.09,y0,y1),(x1-.09,x1,y0,y1),*[(x0+(x1-x0)*k/3-.03,x0+(x1-x0)*k/3+.03,y0,y1) for k in(1,2)],(x0,x1,y1-.75,y1-.69))];FA._bo(B,r,x0-.12,x1+.12,y0-.16,y0,-.03,.10,st['pierre'],'xXyYZ');FA.store(B,r,x0-.1,x1+.1,y1+.25,FA.T_VERT,None,.9,.6)
    # the canopy of the hotel, with its name
    if not B.loin:
        FA._bo(B,r,pd-2.2,pd+2.2,Z[0]+3.25,Z[0]+3.75,0,1.7,PE,'xXyYzZ',FA.T_VERT);FA._bo(B,r,pd-2.3,pd+2.3,Z[0]+3.75,Z[0]+3.83,0,1.8,PE,'xXyYzZ',FA.T_CREME);FA.enseigne(B,r,10,pd-2.1,pd+2.1,Z[0]+3.27,Z[0]+3.73,1.71);[B.barre(r.p(pd+s*2.,Z[0]+5.2,.02),r.p(pd+s*2.,Z[0]+3.8,1.55),r.x,.03,.03,PE,SOMBRE,False) for s in(-1,1)]
        if B.pres: [FA._bo(B,r,a,b_,Z[0],Z[0]+3.05,-.10,.06,PE,'xXyYzZ',FA.T_VERT) for a,b_ in((pd-1.08,pd-.96),(pd+.96,pd+1.08))]
    [FA.lanterne_mur(B,r,x,3.1) for x in(pd-2.7,pd+2.7)];n=o['N'][0];FA.applique(B,n,8.58,2.95);FA.coffret(B,n,6.3);w=o['W'][0];FA.grille(B,w,5.6,3.1);CAGE[0]=st['mur'];xa,ya,run=-10.7,-1.2,3.1;tr=(xa,xa+3.1,ya,ya+1.35+run+1.3)
    if not B.pres: B.loin or bx(B,SOL,tr[0],tr[1],tr[2],tr[3],Z[-1],Z[-1]+2.6,st['mur'],'xXyYZ');combles(B,R_,Z,st,dict(E=3,S=5,N=5,W=3),2);return
    combles(B,R_,Z,st,dict(E=3,S=5,N=5,W=3),2);dalle_poly(B,rect(R_[0]+.24,R_[1]-.24,R_[2]+.24,R_[3]-.24),Z[-1],.2,(),m=BB,mb=PLAF);B.couche='in';escalier(B,xa,ya,Z[:-1],Z[-1],run,GRIS,(0,1));B.couche='near';X0,X1,Y0,Y1=etage(B,R_,0,Z,CA);etage(B,R_,1,Z,PQ_,(tr,),True);B.dedans.append((X0,Y0,X1,Y1,Z[0]-.1,Z[2]))
    h0=Z[1]-.22;cloison(B,(-1.2,Y0),(-1.2,-1.6),Z[0],h0,CR['menthe'],(2.2,),1);cloison(B,(X0,-1.6),(-1.2,-1.6),Z[0],h0,CR['menthe'],(6.4,),2);[lampe(B,x,y,h0) for x,y in((3,-4),(3,3.6),(8.2,0),(-4.2,2.6),(-5,-4.4))]
    comptoir(B,2.2,5.2,Z[0]+.03,0,FA.T_BRUN,4.2);z=Z[1];h=Z[2]-.22;cloison(B,(-7.4,-1.3),(X1,-1.3),z,h,ENDUIT,(2.4,8.2,14.),3);cloison(B,(X1,1.1),(-7.4,1.1),z,h,ENDUIT,(2.4,8.2,14.),4)
    for x in(-1.6,4.4): cloison(B,(x,Y0),(x,-1.3),z,h,ENDUIT,(),5);cloison(B,(x,1.1),(x,Y1),z,h,ENDUIT,(),6)
    [lampe(B,x,y,h) for x in(-4.6,1.4,7.6) for y in(-4.4,-.1,4.3)];plinthe(B,X0,X1,Y0,Y1,z)
# ---------------------------------------------------------------- 3. rangee : trois maisons sur la place
def rangee(B):
    H=[(-17,-5.6,S_('chamois'),[.10,4.3,7.5,10.7,13.9],3,FA.T_BORD),(-5.6,5.8,S_('rouge'),[.10,4.3,7.6,10.8,14.,17.2],2,FA.T_VERT),(5.8,17,S_('blanc'),[.10,4.3,7.5,10.7,13.9],7,FA.T_BLEU)]
    for j,(x0,x1,st,Z,k,t) in enumerate(H):
        L=x1-x0;tr=[(.35,L-.35,Z[0],Z[0]+3.95)];N_=['....']+['ffff']*(len(Z)-2);R_=(x0,x1,-6.5,6.5);ouv=(0,)
        for c,(p,q) in cotes(R_).items():
            if c=='N': r,_=FA.facade(B,p,q,Z,st,N_,g=20+j,mi=ENDUIT,ferme={0},troue=[(.4,L-.4,Z[0],Z[0]+3.95)],tuyaux=(.18,),coins=(0,0) if j==1 else (1,0) if j==2 else (0,1));FA.boutique(B,r,.3,L-.3,Z[0],3.95,st,k=k,t=t,porte=(.85,.5,.15)[j],sto=((FA.T_BORD,FA.T_CREME),None,(FA.T_BLEU,FA.T_CREME))[j],ouverte=True)
            elif c=='S': rs,_=FA.facade(B,p,q,Z,st,['fmmf']+['ffff']*(len(Z)-2),g=24+j,mi=ENDUIT,ferme={0},troue=[(L/2-.6,L/2+.6,Z[0],Z[0]+2.3)],cor=False,coins=(0,0),clims=.2);FA.applique(B,rs,L/2,2.95);FA.coffret(B,rs,L/2+1.5) if j!=1 else FA.grille(B,rs,L/2-1.6,2.6)
            else:
                nu=(c=='E' and j<2) or (c=='W' and j>0)
                if nu:
                    z=Z[-1] if j==1 else None;ra,La=FA.repere(p,q);z0=H[0 if c=='W' else 2][3][-1] if j==1 else Z[-1]
                    if j==1: B.nappe(ra,0,La,z0,Z[-1]+.75,st['mur'],0)
                    B.loin or B.nappe(ra,.24,La-.24,Z[0],Z[1],ENDUIT,0,dz=-.13,envers=True)
                else: FA.facade(B,p,q,Z,st,['fwff']+['ffff']*(len(Z)-2),g=28+j,mi=ENDUIT,ferme={0},cor=False,coins=(0,0))
        r_,L_=FA.repere((x1,6.5),(x0,6.5))
        if j==0: FA.pignon_facade(B,r_,L_,Z[-1],st,3.,4);toiture(B,R_,Z[-1],st,(),1,30+j,.75)
        elif j==1: combles(B,R_,Z,st,dict(N=3,S=3),30,2.9,1.2,1);FA.oriel(B,r_,L_/2,Z,1,4,st,3.4,.8,33)
        else: FA.pignon_facade(B,r_,L_,Z[-1],st,3.4,0);toit_pente(B,R_,Z[-1],3.4,'y',.35)
        if not B.loin: [FA.lanterne_mur(B,r_,u,3.35,.8) for u in(.18,L_-.18)]
        if not B.loin: i=etage(B,(x0,x1,-6.5,6.5),0,Z,(PQ_,CA,DL)[j],(),True,.13);B.dedans.append((i[0],i[2],i[1],i[3],Z[0]-.1,Z[1]))
        if B.pres: cloison(B,(x0+.13,-2.6),(x1-.13,-2.6),Z[0],Z[1]-.22,(CR['jaune'],CR['menthe'],ENDUIT)[j],((7.6,),(2.,),(4.6,))[j],j);[lampe(B,x0+L*f,y,Z[1]-.22) for f in(.28,.72) for y in(2.4,-4.6)];comptoir(B,x0+L*(.3,.7,.7)[j],-.8,Z[0]+.03,0,t,3.)
# ---------------------------------------------------------------- 4. barre : deux hauts immeubles, plein sud sur la place
def barre(B):
    K=1.15
    for j,(x0,x1,st,n) in enumerate(((-15,0,S_('brun',bandeau=(1,5)),5),(0,15,S_('blanc',linteau='cle',carreaux=2),6))):
        Z=[K,K+4.3]+[K+4.3+3.15*(i+1) for i in range(n-1)];L=15.;R_=(x0,x1,-6.5,6.5)
        for c,(p,q) in cotes(R_).items():
            if c=='S':
                tr=[(.4,6.4,Z[0],Z[0]+4.),(8.6,14.6,Z[0],Z[0]+4.),(6.92,8.08,Z[0],Z[0]+2.9)];r,_=FA.facade(B,p,q,Z,st,['.....']+['fffff']*(n-1),g=40+j,troue=tr,fer=(1,2) if j==0 else None,coins=(1,0) if j==0 else (0,1),tuyaux=(.2,) if j==0 else (14.8,))
                FA.boutique(B,r,.3,6.5,Z[0],4.,st,k=(4,8)[j],t=(FA.T_BORD,FA.T_VERT)[j],porte=.8,sto=((FA.T_BORD,FA.T_CREME),(FA.T_VERT,FA.T_CREME))[j],num=(41+j*7,0));FA.boutique(B,r,8.5,14.7,Z[0],4.,st,k=(6,13)[j],t=(FA.T_BLEU,FA.T_BRUN)[j],porte=.2,num=(53+j*7,0));FA.porte_immeuble(B,r,7.5,Z[0],st,(FA.T_NOIR,FA.T_VERT)[j]);j==1 and [FA.oriel(B,r,x,Z,1,5,st,2.9,.8,40+i,FA.T_VERT) for i,x in enumerate((3.4,11.6))];B.loin or [FA.lanterne_mur(B,r,x,Z[0]+2.7) for x in(6.65,8.35)]
            elif c=='N': r,_=FA.facade(B,p,q,Z,st,['ff.ff']+['fffff']*(n-1),g=44+j,troue=[(6.92,8.08,Z[0],Z[0]+2.9)],coins=(0,1) if j==0 else (1,0),clims=.2);FA.porte_immeuble(B,r,7.5,Z[0],st,FA.T_VERT);B.loin or (bx(B,SOL,(x0+x1)/2-1.,(x0+x1)/2+1.,6.5,8.3,-.5,K,st['pierre'],'xXYZ'),B.bloc(SOL,(x0+x1)/2-1.,(x0+x1)/2+1.,6.5,8.3,-.5,K),marches(B,((x0+x1)/2+1.,7.5,-.05),(1,0),0,0,1,BB) if 0 else None)
            elif (c=='E' and j==0) or (c=='W' and j==1):
                if j==1: ra,La=FA.repere(p,q);B.nappe(ra,0,La,K+4.3+3.15*4,Z[-1]+.75,st['mur'],0)
            else: FA.facade(B,p,q,Z,st,['fwff']+['ffff']*(n-1),g=48+j)
        if j==0: combles(B,(x0,x1-.02,-6.5,6.5),Z,st,dict(S=4,N=4,W=3),50)
        else: toiture(B,R_,Z[-1],st,(),3,51);B.loin or FA.reservoir(B,10.,2.6,Z[-1],1.7,2.9,2.8)
    # the terrace on the square: stone wall, two wide flights, a stone rail
    y0,y1=-12.5,-6.5;p=FA.PIERRE;r,L=FA.repere((-15,y0),(15,y0));E=[(3.,8.),(22.,27.)]
    bx(B,SOL,-15,15,y0,y1+.1,-.5,K-.02,p,'xXy');dalle_poly(B,rect(-15,15,y0,y1+.1),K,.2,(),m=DL,mb=BB);B.bloc(SOL,-15,15,y0,y1,-.5,K-.05)
    if not B.loin: FA._bo(B,r,-.06,L+.06,K-.22,K-.04,-.02,.10,p,'xXyYZ');FA._bo(B,r,-.06,L+.06,-.4,.30,-.02,.08,p,'xXYZ')
    n=7
    for a,b_ in E:
        for i in range(n): h=K*(n-i)/(n+1);FA._bo(B,r,a,b_,-.4,h,.34*i,.34*(i+1),p,'YZ')
        B.bute([r.p(a,K,0),r.p(b_,K,0),r.p(b_,0.,.34*(n+.6)),r.p(a,0.,.34*(n+.6))])
        for u in(a-.42,b_): FA._bo(B,r,u,u+.42,-.4,K+.12,-.1,.34*n*.62,p,'xXYZ');B.bloc(r,u,u+.42,-.4,K+.12,-.1,.34*n*.62);B.pres and B.tour(r.p(u+.21,K+.12,.34*n*.62-.3),[(.12,0),(.2,.1),(.24,.34),(.27,.36),(.22,.4),(0,.36)],p,10)
    X=[0.]+[v for e in E for v in(e[0]-.42,e[1]+.42)]+[L]
    for a,b_ in zip(X[::2],X[1::2]): FA.balustrade(B,R(r.p(0,0,-.2),r.x,r.y,r.z),a,b_,K)
    if not B.loin: [FA.balustrade(B,FA.repere(*s_)[0],0,5.6 if s_[0][0]>0 else 5.6,K) for s_ in(((14.8,y0+.2),(14.8,y1)),((-14.8,y1),(-14.8,y0+.2)))]
# ---------------------------------------------------------------- 5. residence
def residence(B):
    R_=(-13,13,-6,6);Z=[.10,4.2,7.4,10.6,13.8,17.];st=S_('pierre',mur=FA.ROUGE_B,bois=FA.T_BLANC,corniche=FA.T_CREME,bandeau=(1,4));L=26.
    tr=[(12.42,13.58,Z[0],Z[0]+2.9)];F=dict(S=(['ffff.ffff']+['fffffffff']*4,dict(troue=tr,tuyaux=(.75,25.25),soub=0)),N=(['ffff.ffff']+['fffffffff']*4,dict(troue=tr,fer=(3,5),soub=0)),E=(['ffff']*5,{}),W=(['fwff']+['ffff']*4,{}))
    o=coque(B,R_,Z,st,F,(),None,6)
    for c in'SN': r=o[c][0];FA.soubassement(B,r,L,Z[0],.7,.06,st['pierre'],[(12.1,13.9)]);FA.porte_immeuble(B,r,13.,Z[0],st,FA.T_BLEU)
    r=o['S'][0];[FA.oriel(B,r,x,Z,1,4,st,3.2,.85,80+i,FA.T_CREME) for i,x in enumerate((4.35,21.65))];r2,_=FA.repere((-4.4,-6),(4.4,-6));combles(B,R_,Z,st,dict(S=0,N=7,E=2,W=2),60);FA.pignon_facade(B,r2,8.8,Z[-1]-.05,st,3.3,0)
    for x in(-10.,-6.6,6.6,10.): P_x=(x,-6.);FA.lucarne(B,P_x,(0,-1),Z[-1]+.62,st=st,num=(int(x)+90,3))
    if not B.loin: [FA.lanterne_mur(B,r,x,2.9) for x in(11.9,14.1)]
# ---------------------------------------------------------------- 6. marche : une grande halle simple, brique, socle de beton, toit de tole
def halle_(B,R_,h,hf,st,F,num,tt,g,porteF,sol=DL,socle=1.05):
    x0,x1,y0,y1=R_;Z=[.10,h];L_=dict(S=x1-x0,N=x1-x0,E=y1-y0,W=y1-y0);o={}
    for i,(c,(p,q)) in enumerate(cotes(R_).items()):
        tr=F[c];r,_=FA.facade(B,p,q,Z,st,['.'],g=g+i,mi='ind_im_enduit',ferme={0},troue=tr,cor=False,ep=.3);o[c]=r;FA.soubassement(B,r,L_[c],.10,socle,.09,'ind_beton_use',[(a,b_) for a,b_,c0,_ in tr if c0<socle])
        for a,b_,c0,c1 in tr:
            if c0>socle:      # a big steel window with small panes
                nx=max(2,round((b_-a)/.6));ny=max(2,round((c1-c0)/.55))
                FA.vitre(B,r,a,b_,c0,c1,-.17,(g*3+i,0),FA.CLAIR);B.bloc(r,a,b_,c0,c1,-.19,-.15,'zZ')
                if not B.loin: FA._bo(B,r,a-.12,b_+.12,c0-.14,c0,-.03,.09,st['pierre'],'xXyYZ');FA._bo(B,r,a-.18,b_+.18,c1,c1+.28,-.03,.05,st['pierre'],'xXyYZ');[FA._bo(B,r,a+(b_-a)*k/nx-.02,a+(b_-a)*k/nx+.02,c0,c1,-.20,-.14,PE,'xXzZ',FA.T_VERT) for k in range(nx+1)];[FA._bo(B,r,a,b_,c0+(c1-c0)*k/ny-.02,c0+(c1-c0)*k/ny+.02,-.20,-.14,PE,'yYzZ',FA.T_VERT) for k in range(ny+1)]
            elif not B.loin:  # a big door: steel lintel and corner irons
                FA._bo(B,r,a-.3,b_+.3,c1,c1+.36,-.32,.06,PE,'xXyYzZ',FA.T_VERT if b_-a>2 else FA.T_ACIER);[FA._bo(B,r,u,v,c0,c1,-.31,.03,PE,'xXzZ',FA.T_ACIER) for u,v in((a-.06,a),(b_,b_+.06))]
                b_-a<2 and FA.applique(B,r,(a+b_)/2,c1+.75)
    # a wide painted beam under the roof, all round, above the windows
    yh=max(q[3] for F_l in F.values() for q in F_l)+.34
    if not B.loin: [FA._bo(B,o[c],-.05,L_[c]+.05,yh,h+.02,-.02,.05,PE,'xXyYZ',tt) for c in o];B.pres and [FA._bo(B,o[c],-.07,L_[c]+.07,yh-.05,yh+.05,-.02,.09,PE,'xXyYZ',FA.T_CREME) for c in o]
    # the roof: two slopes of corrugated iron with a wide edge; gables in the same iron
    yc=(y0+y1)/2;d=.7;e=.9;pz=(hf-h)/(yc-y0);OND='ind_ondulee';zb=h-pz*d
    for s in(-1,1):
        ya=yc+s*(yc-y0+d);v=N3(V3(0,s*pz,1));lon=math.hypot(yc-y0+d,hf-zb);rr=R((x0-d if s<0 else x1+d,ya,zb),(1 if s<0 else -1,0,0),N3(V3(0,-s*(yc-y0+d),hf-zb)));B.nappe(rr,0,x1-x0+2*d,0,lon,OND,tt,'onde',rangs=(0,2.5,5.));B.nappe(rr,0,x1-x0+2*d,0,lon,OND,GRIS,'plat',dz=-.05,envers=True,rangs=(0,3.));B.boite(rr,0,x1-x0+2*d,-.02,.05,-.18,.03,PE,'yzZ',tt);B.bute([rr.p(0,0),rr.p(x1-x0+2*d,0),rr.p(x1-x0+2*d,lon),rr.p(0,lon)])
        if B.pres: B.tube([(x0-d,ya+s*.08,zb-.03),(x1+d,ya+s*.08,zb-.03)],.075,PE,8,GRIS)
    bx(B,SOL,x0-d-.02,x1+d+.02,yc-.22,yc+.22,hf-.05,hf+.05,PE,'xXyYZ',tt)
    for x,s in((x0,-1),(x1,1)):
        T_=[(x,y0,h),(x,y1,h),(x,yc,hf)] if s>0 else [(x,y1,h),(x,y0,h),(x,yc,hf)];U=[(q[1],-q[2]) for q in T_];rg=R((x,yc,h),(0,s,0),(0,0,1));w_=(y1-y0)/2;n=12 if not B.loin else 1
        for k in range(n):
            a,b_=-w_+2*w_*k/n,-w_+2*w_*(k+1)/n;H_=lambda u:(hf-h)*(1-abs(u)/w_)
            pts=[(a,0,.02),(b_,0,.02),(b_,H_(b_),.02),(a,H_(a),.02)];pts=[q for j_,q in enumerate(pts) if j_<2 or q[1]>.01];len(pts)>2 and (B.face(rg,pts,OND,tt),B.face(rg,[(u,v,-.28) for u,v,_ in pts[::-1]],OND,GRIS))
        if B.pres or B.moyen: FA._bo(B,rg,-w_-.05,w_+.05,-.16,.04,-.02,.08,PE,'xXyYZ',FA.T_ACIER)
        num and FA_numero(B,rg,num,0,(hf-h)*.36,min(2.2,(hf-h)*.5),.05)
    if not B.loin:
        dalle_poly(B,rect(x0+.3,x1-.3,y0+.3,y1-.3),.13,.2,(),m=sol,mb=BB);n=max(2,round((x1-x0)/5.5))
        for k in range(1,n):
            x=x0+(x1-x0)*k/n;ip=B.ipe if B.pres else (lambda *a,**q:B.barre(a[0],a[1],a[2],.14,.24,PE,q.get('t',0),False))
            ip((x,y0+.3,h-.1),(x,yc,hf-.25),(0,0,1),t=FA.T_VERT);ip((x,y1-.3,h-.1),(x,yc,hf-.25),(0,0,1),t=FA.T_VERT);B.barre((x,y0+.3,h-.1),(x,y1-.3,h-.1),(0,0,1),.10,.10,PE,FA.T_VERT,False);[B.barre((x,yy,h-.1),(x,yy,h-.1+(hf-h)*(1-abs(yy-yc)/(yc-y0))-.2),(1,0,0),.07,.07,PE,FA.T_VERT,False) for yy in(yc,yc-(yc-y0)/2,yc+(yc-y0)/2)]
            for yy in(y0+.42,y1-.42): bx(B,SOL,x-.14,x+.14,yy-.12,yy+.12,.1,h,PE,'xXyY',FA.T_VERT,True)
        B.dedans.append((x0,y0,x1,y1,0.,h));[lampe_halle(B,x0+(x1-x0)*(k+.5)/n,yy,h-.35) for k in range(n) for yy in((y0+yc)/2,(y1+yc)/2)]
    return o
def lampe_halle(B,x,y,z):
    if B.pres: B.tour((x,y,z-.02),[(.27,0),(.25,.06),(.09,.24),(.06,.36),(0,.36)],PE,12,FA.T_VERT);B.tour((x,y,z),[(0,0),(.17,.0),(.2,.03)],'ind_lampe',10);B.tube([(x,y,z+.33),(x,y,z+1.6)],.012,PE,4,SOMBRE)
    B.lampes.append((x,y,z-.2,(2.2,1.9,1.4),13.,True))
CH={c:i for i,c in enumerate('0123456789VKR-')}
def FA_numero(B,r,s,x,y,h,z):
    """a big painted number (atlas im_chiffres: 14 cells)"""
    if B.loin: return
    w=h*.62;X=x-w*len(s)/2
    for i,c in enumerate(s): k=CH[c];u0,u1=(k%7)/7,(k%7+1)/7;v0,v1=k//7*.5,k//7*.5+.5;B.face(r,[(X+i*w,y-h/2+h/2,z),(X+(i+1)*w,y-h/2+h/2,z),(X+(i+1)*w,y+h,z),(X+i*w,y+h,z)],'ind_signes_ch',0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
base.SANS=tuple(base.SANS)+('ind_signes_ch',);COTE['ind_signes_ch']=1.;MATV['ind_signes_ch']=dict(couleur='im_chiffres_col.webp',rugosite=.9,metal=0.,verre=False)
def marche(B):
    st=S_('rouge',bandeau=(),chaine=False);g_=lambda a,b_:(a,b_,.10,4.0);v=lambda a,b_:(a,b_,2.2,4.6)
    o=halle_(B,(-12,12,-8.5,8.5),5.6,9.4,st,dict(N=[v(1.2,4.2),g_(5.6,9.6),v(10.9,13.4),g_(14.6,18.6),v(20.,22.8)],S=[v(1.2,4.6),v(6.,9.4),(11.4,12.6,.10,2.4),v(14.4,17.8),v(19.2,22.6)],E=[v(1.4,4.6),g_(6.4,10.6),v(12.4,15.6)],W=[v(1.4,4.6),(7.9,9.1,.10,2.4),v(12.4,15.6)]),None,ROUGE,60,'E',CA)
    if not B.loin: r=o['N'];FA._bo(B,r,8.6,15.4,4.45,5.35,-.02,.14,PE,'xXyYZ',FA.T_VERT);FA.enseigne(B,r,7,8.8,15.2,4.5,5.3,.15);FA.coffret(B,o['S'],10.5);FA.coffret(B,o['W'],6.6)
def parking(B):
    st=S_('blanc',mur='ind_beton_use',bandeau=(),chaine=False);g_=lambda a,b_:(a,b_,.10,4.4);v=lambda a,b_:(a,b_,3.,5.)
    o=halle_(B,(-19,19,-12.5,12.5),6.2,11.2,st,dict(W=[v(1.5,5.5),g_(9.6,15.4),v(19.5,23.5)],E=[v(1.5,5.5),g_(9.6,15.4),v(19.5,23.5)],S=[v(2,7),v(9.5,14.5),(18.4,19.6,.10,2.4),v(23.5,28.5),v(31,36)],N=[v(2,7),(9.4,10.6,.10,2.4),v(13,18),v(20,25),(27.4,28.6,.10,2.4),v(31,36)]),'V-14',VERT,64,'E','ind_beton')
    if B.loin: return
    # a steel floor along the north side, with a straight flight to it
    z=3.2;x0,x1,y0,y1=-18.6,8.,7.4,12.2;dalle_poly(B,rect(x0,x1,y0,y1),z,.16,(),m='ind_larmee',mb=BB);[bx(B,SOL,x-.1,x+.1,y0+.1,y0+.3,.1,z-.16,PE,'xXyY',FA.T_VERT,True) for x in np.arange(x0+.6,x1,5.2)];bx(B,SOL,x0,x1,y0-.02,y0+.12,z-.42,z,PE,'yYz',FA.T_VERT)
    B.garde([(x0,y0+.06,z),(x1,y0+.06,z),(x1,y1,z)][:2],1.05,JAUNE);B.escalier((x1+4.6,y0+.9,.13),(-1,0),4.6,z-.13,1.4,JAUNE,SOMBRE)
    FA.coffret(B,o['W'],7.6);FA.coffret(B,o['S'],17.2)
# ---------------------------------------------------------------- les dix maisons qui ferment les rues : jamais deux pareilles
MA=dict(m1=('brun',4,[(5,FA.T_VERT,1)],'pignon',dict(oriel=1)),m2=('chamois',3,[],'mansarde',{}),m3=('rouge',4,[(9,FA.T_VERT,0)],'marches',{}),m4=('blanc',3,[],'pente',dict(oriel=2)),m5=('rouge',4,[(11,FA.T_BLEU,0),(15,FA.T_BRUN,1)],'mansarde',{}),
 m6=('chamois',3,[(12,FA.T_BORD,0)],'marches',{}),m7=('blanc',4,[(14,FA.T_VERT,1)],'tourelle',{}),m8=('brun',3,[],'mansarde',{}),m9=('pierre',4,[(1,FA.T_BORD,1)],'mansarde',dict(oriel=1)),m10=('rouge',4,[],'pignon',dict(oriel=2)),
 r1=('pierre',4,[(7,FA.T_VERT,1),(2,FA.T_BORD,0)],'mansarde',dict(ouv=1)),r7=('rouge',3,[(13,FA.T_BRUN,1)],'marches',{}),r2=('brun',5,[(6,FA.T_BLEU,1)],'tourelle',{}),r8=('blanc',4,[(0,FA.T_VERT,1)],'pignon',dict(oriel=1)),r3=('rouge',5,[(3,FA.T_VERT,1),(4,FA.T_BORD,1)],'mansarde',dict(ouv=1,oriel=2)),r5=('chamois',4,[(12,FA.T_BORD,0),(9,FA.T_VERT,1)],'marches',dict(ouv=1)),r4=('brun',3,[],'pente',dict(oriel=1)))
def maison(n):
    def f(B):
        sty,ne,sh,to,op=MA[n];b_=PB.BAT[n];x1,y1=b_['P'][2];R_=(-x1,x1,-y1,y1);L=2*x1;st=S_(sty);g=(100 if n[0]=='m' else 160)+int(n[1:])*5;ouv=op.get('ouv',0);ki=dict(mi='ind_im_enduit',ferme={0}) if ouv else {};Z=[.10,4.2 if sh else 3.7];[Z.append(round(Z[-1]+3.15,2)) for _ in range(ne-1)]
        nb=max(4,round(L/3.));l=L/nb;lp=1.16;xp=L/2 if len(sh)!=1 else L-1.5;tr=[(xp-lp/2,xp+lp/2,Z[0],Z[0]+2.9)];SH=[]
        if len(sh)==1: SH=[(.3,xp-1.15)]
        elif len(sh)==2: SH=[(.3,xp-1.1),(xp+1.1,L-.3)]
        tr+=[(a+.08,b1-.08,Z[0],Z[0]+3.8) for a,b1 in SH];p0='.'*nb if sh else ''.join('.' if abs((i+.5)*l-xp)<l*.62 else 'f' for i in range(nb));k=op.get('oriel',0);OX=[L/2] if k==1 else [L*.22,L*.78] if k==2 else []
        haut=''.join('m' if any(abs((i+.5)*l-u)<1.9 for u in OX) else 'f' for i in range(nb));cor=to in('mansarde','tourelle')
        for c,(p,q) in cotes(R_).items():
            ns=max(3,round((2*y1)/3.))
            if c=='S': r,_=FA.facade(B,p,q,Z,st,[p0]+[haut]*(ne-1),g=g,troue=tr,cor=cor or to=='marches' and False,tuyaux=(.2,),soub=0 if not sh else .75,**ki)
            elif c=='N': r_n,_=FA.facade(B,p,q,Z,st,['f'*(nb//2)+'m'+'f'*(nb-nb//2-1)]+['f'*nb]*(ne-1),g=g+1,cor=False,clims=.22,troue=[((nb//2+.5)*l-.6,(nb//2+.5)*l+.6,Z[0],Z[0]+2.3)] if ouv else (),**ki)
            else: FA.facade(B,p,q,Z,st,['f'*(ns-1)+'w']+['f'*ns]*(ne-1),g=g+2+(c=='W'),cor=False,**ki)
        for (a,b1),(ks,tt,ray) in zip(SH,sh): FA.boutique(B,r,a,b1,Z[0],3.8,st,k=ks,t=tt,porte=.5 if len(SH)==1 else (.8 if a<1 else .2),sto=(tt,FA.T_CREME) if ray else None,num=(g+int(a),0),ouverte=bool(ouv))
        FA.porte_immeuble(B,r,xp,Z[0],st,(FA.T_VERT,FA.T_BORD,FA.T_NOIR,FA.T_BLEU)[g//5%4]);B.loin or [FA.lanterne_mur(B,r,xp+s*.95,3.0) for s in(-1,1)]
        if not sh and not B.loin: FA.soubassement(B,r,L,Z[0],.7,.06,st['pierre'],[(xp-.95,xp+.95)])
        [FA.oriel(B,r,u,Z,1,ne,st,2.9 if k==1 else 2.6,.8,g+i,toit=True) for i,u in enumerate(OX)]
        zt=Z[-1]
        if to=='mansarde': combles(B,R_,Z,st,dict(S=max(2,round(L/4.5)),N=2),g,2.9,1.25,1)
        elif to=='pignon': FA.pignon_facade(B,r,L,zt,st,min(5.,L*.32),0);rn=FA.repere((x1,y1),(-x1,y1))[0];FA.pignon_facade(B,rn,L,zt,st,min(5.,L*.32),0);toit_pente(B,R_,zt,min(5.,L*.32),'y',.1)
        elif to=='marches': FA.pignon_facade(B,r,L,zt,st,3.6,5);toiture(B,R_,zt,st,(),2,g)
        elif to=='pente': toit_pente(B,R_,zt,3.6,'x',.5);[FA.pignon_facade(B,FA.repere(*s_)[0],2*y1,zt,st,3.6,0) for s_ in(((x1,-y1),(x1,y1)),((-x1,y1),(-x1,-y1)))];[FA.lucarne(B,(u,-y1+.55),(0,-1),zt+.55,st=st,num=(g+i,3)) for i,u in enumerate((-x1*.5,x1*.5))]
        elif to=='tourelle': toiture(B,R_,zt,st,(),2,g);FA.tourelle(B,-x1,-y1,2.1,Z,{**st,'bois':FA.T_VERT},8,3.4,g,1)
        if ouv and not B.loin:
            i=etage(B,R_,0,Z,PQ_ if g%2 else CA,(),True);B.dedans.append((i[0],i[2],i[1],i[3],Z[0]-.1,Z[1]))
            if B.pres:
                X0,X1,Y0,Y1=i;ym=Y1-3.4;h=Z[1]-.22;cloison(B,(X0,ym),(X1,ym),Z[0],h,('ind_im_sauge','ind_im_ocre','ind_im_bleu')[g//5%3],(1.6,L/2-.8,L-4.2),1);cloison(B,(xp-x1,Y0+.05),(xp-x1,ym),Z[0],h,'ind_im_enduit',((ym-Y0)*.55,),2)
                [lampe(B,x_,y_,h) for x_ in(-x1*.55,x1*.55) for y_ in((Y0+ym)/2,(ym+Y1)/2)];plinthe(B,X0,X1,Y0,Y1,Z[0]+.03);[comptoir(B,s*x1*.55,ym-1.5,Z[0]+.03,0,FA.T_BRUN,2.8) for s in(-1,1)]
        if not B.loin: FA.coffret(B,r_n,1.2);bx(B,SOL,-x1+.05,x1-.05,-y1+.05,y1-.05,zt-.1,zt,BB,'Z') if to in('pignon','pente') else None
    return f
F_=dict(**{n:maison(n) for n in MA},loft=loft,hotel=hotel,rangee=rangee,barre=barre,residence=residence,marche=marche,parking=parking)
if __name__=='__main__':
    import time
    for n in sys.argv[1:] or F_:
        t0=time.time();P_=Paquet();fab(P_,'entrepot_vt_'+n,F_[n],10);[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+'neuf/entrepot_vt_'+n,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN});print(n,round(time.time()-t0),'s',flush=True)
