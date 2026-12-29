"""kit_sf.py : objets de l'hopital (ambulances, car de sante, murs de jardin, totems, oxygene, bassin). x long, z haut, pose sur z=0.  py.sh kit_sf.py [vite] -> pret/sf_kit.json/.bin"""
import noms
_k=noms.lire('kit_vt.py');exec(_k[:_k.index('KV=dict(')].replace('from lib_vt import *','from lib_sf import *'))
_en=en;SIG={}
def en(B,r,k,x,y,w,h=None,dz=.012):
    if k in SIG: SIG[k] and sn(B,r,SIG[k],x,y,w,None,dz)
    else: _en(B,r,k,x,y,w,h,dz)
def ambulance(B,t=BL_,c=ORANGE):
    global SIG
    SIG={'e10':'ambu_v'};camionnette(B,t);bx(B,SOL,-2.55,.55,-.92,.92,2.2,2.5,PE,"xXyYZ",t,True);bx(B,SOL,.62,.95,-.62,.62,2.22,2.40,PE,"xXyYZ",BLEU);bx(B,SOL,-2.5,-2.25,-.6,.6,2.5,2.62,PE,"xXyYZ",BLEU);bx(B,SOL,-1.4,-.7,-.4,.4,2.5,2.62,PE,"xXyYZ",GRIS)
    for s in(-1,1): r=R((0,s*.98,0),(-s,0,0),(0,0,1));B.loin or [B.boite(r,*sorted((-s*u,-s*(u+.3))),1.02,1.2,.0,.014,PE,"xXyYZ",(c,JPALE)[i%2]) for i,u in enumerate(np.arange(-2.5,2.1,.3))];sn(B,r,'i_croix',s*2.05,1.93,.5,None,.03)
    sn(B,R((-2.655,0,0),(0,-1,0),(0,0,1)),'ambu',0,1.2,1.2,None,.05);sn(B,R((2.1,0,1.22),(0,1,0),N3(V3(-.68,0,.9))),'ambu',0,-.0-.12,1.1,None,.02) if 0 else None;SIG={}
def camion_linge(B):
    global SIG
    SIG={'e10':None};camionnette(B,CIELP);bx(B,SOL,-2.75,.95,-1.08,1.08,.78,3.0,PE,"xXyYzZ",BL_,True)
    for s in(-1,1): r=R((-.9,s*1.08,1.95),(-s,0,0),(0,0,1));sn(B,r,'linge',0,.25,3.2,None,.02);B.loin or [B.boite(r,-1.85,1.85,y,y+.09,0,.03,PE,"yYZ",(BLEU,ORANGE)[i]) for i,y in enumerate((-.75,-.55))]
    r=R((-2.76,0,1.9),(0,-1,0),(0,0,1));B.loin or [B.boite(r,u-.48,u+.48,-1.05,1.02,0,.03,PE,"xXyYZ",GRIS) for u in(-.52,.52)];SIG={}
def car(B,t,k,k2):
    global SIG
    SIG={'ligne':k,'bus':k2};bus(B,t,'ligne');SIG={}
    for s in(-1,1): sn(B,R((0,s*1.29,0),(-s,0,0),(0,0,1)),k,s*1.6,1.06 if 0 else .87,2.6,None,.03)
def liane(B,x0,x1,y,z0,z1,g=0):
    """climbing leaves against a wall seen from both sides"""
    if B.loin: return
    q=random.Random(g+5);n=max(3,round((x1-x0)/.8))
    for i in range(n): h=q.uniform(.5,1.)*(z1-z0);[touffe(B,x0+(i+.5)*(x1-x0)/n+q.uniform(-.1,.1),y,z0+j*.9,.44,.3,1.1,g+i*3+j) for j in range(max(1,round(h/.9)))]
def mur_f(B,L,g=0):
    """garden walls, never twice the same: 0 enamel panels, 1 pale brick with portholes, 2 mint mosaic with a bench box, 3 coral panels and leaves"""
    h=(2.7,2.55,2.8,2.6)[g];m=(Fb,BRQ,MOS,Fe)[g];n=max(2,round(L/3.));e=.13
    for s in(-1,1):
        r=R((-s*-L/2 if s<0 else L/2,s*e,0),(-s,0,0),(0,0,1));r=R((L/2,e,0),(-1,0,0),(0,0,1)) if s>0 else R((-L/2,-e,0),(1,0,0),(0,0,1));B.nappe(r,0,L,-.45,h,m,0,pas=1.4);B.boite(r,0,L,-.45,.35,0,.05,BB,"yYZ");sale2(B,r,L,0,h,g*3+s)
        for i in range(n):
            x=(i+.5)*L/n
            if g==0: B.boite(r,x-L/n*.38,x+L/n*.38,.62,2.3,0,.04,(Fm,Fc,Fo)[(i+(s>0))%3],"xXyYZ");i%2==(s>0) and ens(B,r,'a%d'%((i*2+(s>0))%6),x,1.5,.95,GRIS,.04,.04)
            elif g==1: B.loin or [B.tube([r.p(x,1.55,0),r.p(x,1.55,.05)],.55,PE,18,(ORANGE,CIELP,JAUNE)[(i+(s>0))%3],True)];B.pres and B.tube([r.p(x,1.55,.05),r.p(x,1.55,.06)],.40,PE,18,BL_,True)
            elif g==2: i%2 and ens(B,r,('i_H','i_coeur','i_fl')[(i+(s>0))%3],x,1.6,.9,BL_,.06)
            elif i%2==0: B.boite(r,x-.9,x+.9,.8,2.1,0,.05,Fo,"xXyYZ")
    bx(B,SOL,-L/2-.04,L/2+.04,-.22,.22,h,h+.12,BB,"xXyYzZ");[bx(B,SOL,x-.2,x+.2,-.21,.21,-.45,h+.0,BB,"xXyY") for x in(-L/2,L/2)];B.bloc(SOL,-L/2-.2,L/2+.2,-.2,.2,-.45,h+.12)
    if g==2: bx(B,SOL,-L*.3,L*.12,-.62,-.2,0,.45,BB,"xXyYZ",0,True);touffe(B,-L*.1,-.42,.45,L*.18,.2,.6,3)
    if g==3: liane(B,-L*.42,-L*.05,-.24,.2,2.4,2);liane(B,L*.08,L*.45,.24,.2,2.4,5)
def claustra_(B,g=0):
    """a concrete screen of the seventies: rounded squares cast in a wall, a coloured panel behind"""
    L,h=5.2,2.75;c=((Fo,Fb),(Fc,Fj))[g];bx(B,SOL,-L/2,L/2,-.06,.06,-.4,h,c[0],"yY",0,False);n,k=8,4;w=L/n;H_=(h-.3)/k
    for s in(-1,1):
        r=R((L/2,.06,0),(-1,0,0),(0,0,1)) if s>0 else R((-L/2,-.06,0),(1,0,0),(0,0,1))
        for i in range(n+1): B.boite(r,i*w-.06,i*w+.06,-.4,h,0,.17,BB,"xXZ")
        for j in range(k+1): B.boite(r,0,L,.2+j*H_-.06,.2+j*H_+.06,0,.17,BB,"yYZ")
        if B.pres: [B.boite(r,(i+.5)*w-.2,(i+.5)*w+.2,.2+(j+.5)*H_-.2,.2+(j+.5)*H_+.2,0,.10,c[1],"xXyYZ") for i in range(n) for j in range(k) if (i+j*(2 if g else 1))%2==0]
    bx(B,SOL,-L/2-.1,L/2+.1,-.26,.26,h,h+.1,BB,"xXyYzZ");B.bloc(SOL,-L/2,L/2,-.23,.23,-.4,h+.1)
def treille(B,g=0):
    """a planter and its trellis full of leaves"""
    bx(B,SOL,-3.2,3.2,-.42,.42,-.35,.55,(BRQ,Fm)[g],"xXyY",0,True);bx(B,SOL,-3.28,3.28,-.48,.48,.55,.63,BB,"xXyYzZ");[bx(B,SOL,x-.05,x+.05,-.05,.05,.6,2.75,W_,"xXyY") for x in(-3.1,-1.05,1.05,3.1)];[bx(B,SOL,-3.15,3.15,-.03,.03,z,z+.06,W_,"yYzZ") for z in(1.1,1.65,2.2,2.7)];q=random.Random(g+2)
    for i in range(9): x=-2.8+i*.7;k=2 if B.pres else 1;[touffe(B,x+q.uniform(-.1,.1),0,.55+j*.95,.46,.34,(1.3 if B.pres else 2.1)*q.uniform(.85,1.1),g*9+i*3+j) for j in range(k)]
    B.bloc(SOL,-3.15,3.15,-.12,.12,.55,2.5)
def colonne_(B,g=0):
    B.tour((0,0,-.3),[(.78,0),(.78,.65),(.66,.72),(.62,.74)],BB,18 if B.pres else 10);B.tour((0,0,.4),[(.6,0),(.6,2.75)],(Fm,Fo)[g],18 if B.pres else 10);B.tour((0,0,3.12),[(.62,0),(.78,.02),(.78,.14),(.5,.3),(.12,.42),(0,.42)],PE,18 if B.pres else 10,(BL_,ORANGE)[g])
    for i in range(3): a=2.094*i+.3;r=R((.62*math.cos(a),.62*math.sin(a),1.85),(-math.sin(a),math.cos(a),0),(0,0,1));ens(B,r,(('a0','a3','plan'),('a4','a1','a5'))[g][i],0,0,(.95 if (g,i)!=(0,2) else 1.05),GRIS,.05,-.04)
    B.bloc(SOL,-.6,.6,-.6,.6,-.3,3.3)
def totem_(B):
    bx(B,SOL,-.62,.62,-.24,.24,-.3,.2,BB,"xXyYZ");bx(B,SOL,-.55,.55,-.14,.14,.2,3.15,PE,"xXyYZ",BL_)
    for s in(-1,1): r=R((0,s*.14,0),(-s,0,0),(0,0,1));sn(B,r,'i_H',0,2.65,.8);[sn(B,r,k,0,2.05-i*.27,1.) for i,k in enumerate(('urgences','maternite','labo','pharmacie','cafet','parking') if s>0 else ('accueil','urgences','enfants','ancienne','centrale','ecole'))];B.boite(r,-.55,.55,.3,.44,0,.02,PE,"xXyYZ",VERT)
    B.bloc(SOL,-.55,.55,-.15,.15,-.3,3.15)
def oxygene(B):
    """two tall tanks of oxygen on their slab"""
    bx(B,SOL,-1.85,1.85,-.62,.62,-.35,.16,BB,"xXyYZ",0,True);n=16 if B.pres else 9
    for x,h,c in((-1.05,2.75,VERT),(.62,2.45,BLEU)):
        B.tour((x,0,.35),[(0,0),(.35,.04),(.55,.18),(.56,.3),(.56,h-.35),(.5,h-.14),(.25,h-.02),(0,h)],PE,n,BL_);B.tour((x,0,.35+h*.55),[(.57,0),(.575,.01),(.575,.24),(.57,.25)],PE,n,c);[bx(B,SOL,x+u-.05,x+u+.05,v-.05,v+.05,.16,.6,PE,"xXyY",GRIS) for u in(-.34,.34) for v in(-.34,.34)];B.bloc(SOL,x-.5,x+.5,-.48,.48,.1,h+.3)
    B.loin or [B.tube([(-1.05,-.5,.9),(-.2,-.5,.9),(-.2,-.5,.5),(1.5,-.5,.5),(1.5,-.5,1.3)],.035,PE,6,GRIS)];bx(B,SOL,1.3,1.75,-.5,.4,.16,1.7,PE,"xXyYZ",CIELP,True);sn(B,mural(1.52,-.5,1.35,0),'i_croix',0,0,.3)
def rolls(B):
    """linen trolleys waiting under a light canopy"""
    [B.tube([(x,y,-.1),(x,y,2.5 if y<0 else 2.3)],.04,PE,6,BL_) for x in(-3.3,0,3.3) for y in(-.85,.85)];q=[(-3.45,-1.,2.52),(3.45,-1.,2.52),(3.45,1.,2.3),(-3.45,1.,2.3)];quad(B,q,(0,-.1,1),'ind_toile',ORANGE);quad(B,[(x,y,z-.03) for x,y,z in q][::-1],(0,.1,-1),'ind_toile',BL_)
    for i,x in enumerate((-2.7,-1.6,-.5,.6,1.75,2.8)):
        r=sols(x,.12*(-1)**i,0,(4,-7,2,9,-3,6)[i]);bx(B,r,-.45,.45,-.36,.36,.14,.18,PE,"xXyYzZ",GRIS);[B.tube([r.p(u,v,.18),r.p(u,v,1.9)],.02,PE,5,GRIS) for u in(-.44,.44) for v in(-.35,.35)];h=(1.75,1.5,1.8,1.35,1.7,1.6)[i];B.boite(r,-.41,.41,-.32,.32,.18,h,'ind_toile',"xXyYZ",(BL_,CIELP,VTENDRE,BL_,JPALE,CIELP)[i]);B.pres and [B.boite(r,-.42,.42,-.33,.33,z,z+.02,'ind_toile',"xXyY",(CIELP,BL_)[j%2]) for j,z in enumerate(np.arange(.42,h-.05,.26))];roul(B,r,[(u,v) for u in(-.38,.38) for v in(-.3,.3)],.14);B.bloc(r,-.45,.45,-.35,.35,0,h)
def fresque(B):
    """the great mosaic at the end of a lane"""
    L,h=9.2,4.6
    for s in(-1,1):
        r=R((L/2,.2,0),(-1,0,0),(0,0,1)) if s>0 else R((-L/2,-.2,0),(1,0,0),(0,0,1));B.nappe(r,0,L,-.45,h,MOS if s<0 else Fc,0,pas=1.5);B.boite(r,0,L,-.45,.4,0,.06,BB,"yYZ")
        for i,(x,c,w) in enumerate(((1.6,ORANGE,1.15),(4.6,JAUNE,1.5),(7.5,(VERT,BLEU)[s>0],1.05))): y=2.1+.5*(i%2);B.tube([r.p(x,y,0),r.p(x,y,.06)],w,PE,28 if B.pres else 12,c,True);B.tube([r.p(x,y,.06),r.p(x,y,.08)],w*.68,PE,28 if B.pres else 12,BL_,True);sn(B,r,('i_coeur','i_sol','i_croix')[i] if s<0 else 'a%d'%(i*2),x,y,w*(.8 if s<0 else .72),None,.095)
        sale2(B,r,L,0,h,4+s)
    bx(B,SOL,-L/2-.08,L/2+.08,-.3,.3,h,h+.12,BB,"xXyYzZ");[bx(B,SOL,x-.22,x+.22,-.28,.28,-.45,h,BB,"xXyY") for x in(-L/2,L/2)];B.bloc(SOL,-L/2-.2,L/2+.2,-.2,.2,-.45,h)
def bassin(B):
    """the pond of the garden: a bean of concrete, water, stepping stones, reeds and a jet"""
    n=22 if B.pres else 12;f=lambda k:[((4.3+.7*math.cos(2*a+.6))*k*math.cos(a),(2.5+.45*math.cos(3*a))*k*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)[:-1]];A,I=f(1.),f(.90)
    for i in range(n):
        a,b_,c,d=A[i],A[(i+1)%n],I[(i+1)%n],I[i];quad(B,[(*a,.46),(*b_,.46),(*c,.46),(*d,.46)],(0,0,1),BB,bute=True);quad(B,[(*a,-.4),(*b_,-.4),(*b_,.46),(*a,.46)],(b_[1]-a[1],a[0]-b_[0],0),MOS,bute=True);quad(B,[(*c,.1),(*d,.1),(*d,.46),(*c,.46)],(a[1]-b_[1],b_[0]-a[0],0),BB,bute=True);quad(B,[(0,0,.30),(*d,.30),(*c,.30)] if 0 else [(0,0,.3),(*d,.3),((d[0]+c[0])/2,(d[1]+c[1])/2,.3),(*c,.3)],(0,0,1),EAU);quad(B,[(0,0,.06),(*d,.06),((d[0]+c[0])/2,(d[1]+c[1])/2,.06),(*c,.06)],(0,0,1),MS,bute=True)
    for x,y,r_ in((-2.4,.5,.5),(-1.3,-.1,.45),(-.2,.3,.5),(1.,-.2,.46)): B.tour((x,y,.05),[(r_*.9,0),(r_,.36),(0,.37)],BB,9);B.bloc(sols(x,y,0),-r_*.8,r_*.8,-r_*.8,r_*.8,0,.42)
    [touffe(B,x,y,.28,.5,.4,1.2,i) for i,(x,y) in enumerate(((3.2,.6),(2.9,-.7),(-3.4,-.6)))];B.loin or [B.tour((x,y,.31),[(.24,0),(.24,.02),(0,.03)],PE,9,VERT) for x,y in((.4,1.2),(1.1,1.4),(-.9,-1.3),(2.,.9),(-.2,-1.5))]
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as _FA;COTE.setdefault(_FA.PIERRE,_FA.COTE[_FA.PIERRE]);kit31.NEUVES[BB]=_FA.PIERRE;_mt=ecrit
def ecrit(P,f): import batir as b;P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**_FA.MATN})
KV=dict(sf_bus=lambda B:car(B,ORANGE,'sante','i_croix' if 0 else 'sante'),sf_bus2=lambda B:car(B,CIELP,'taxi','taxi'),sf_camionnette=ambulance,sf_camionnette2=lambda B:ambulance(B,BL_,VERT),sf_camion_glace=camion_linge,sf_colonne=colonne_,sf_colonne2=lambda B:colonne_(B,1),sf_totem=totem_,sf_haut=oxygene,sf_mur2=lambda B:mur_f(B,8.6,2),sf_mur2b=lambda B:mur_f(B,8.6,3),sf_mur3=lambda B:mur_f(B,12.4,1),sf_mur3b=lambda B:mur_f(B,12.4,0),sf_claustra=claustra_,sf_claustra2=lambda B:claustra_(B,1),sf_chantier=treille,sf_chantier2=lambda B:treille(B,1),sf_etals=rolls,sf_affiche4=fresque,sf_bassin=bassin)
KV['sf_places']=lambda B:([bx(B,SOL,x-.06,x+.06,-2.7,2.7,.0,.024,PE,'Z',BL_) for x in(-5.6,-2.8,0,2.8,5.6)],bx(B,SOL,-5.66,5.66,-2.76,-2.64,.0,.024,PE,'Z',BL_))
def clos(B,L):
    """a bay of the low wall round the grounds: brick pillar at its start, plaster wall, stone cap; its foot goes 1.3 m down, so that it steps with the ground"""
    bx(B,SOL,-L/2,L/2,-.14,.14,-1.3,.92,Fb,'xXyY',0,True);bx(B,SOL,-L/2,L/2,-.19,.19,.92,1.0,BB,'xXyYzZ',0,True);B.pres and [bx(B,SOL,-L/2,L/2,*sorted((s*.14,s*.165)),-1.3,.22,BRQ,'yYZ') for s in(-1,1)]
    x=-L/2;bx(B,SOL,x-.25,x+.25,-.25,.25,-1.3,1.26,BRQ,'xXyY',0,True);bx(B,SOL,x-.31,x+.31,-.31,.31,1.26,1.36,BB,'xXyYzZ')
def vantail(B,x,y0,L,s,h=1.9):
    """an open gate leaf, along y"""
    r=R((x,y0,.08),(0,1,0),(0,0,1));B.bloc(r,0,L,0,h,-.03,.03);[B.boite(r,*q,-.03,.03,PE,'xXyYzZ',VERT) for q in((0,.07,0,h),(L-.07,L,0,h),(.07,L-.07,.05,.13),(.07,L-.07,h-.14,h-.06),(.07,L-.07,.9,.96))]
    if B.pres: [B.boite(r,u-.014,u+.014,.13,h-.14,-.014,.014,PE,'xXzZ',VERT) for u in np.arange(.25,L-.15,.17)]
def portail(B,w=4.,h=2.3,k='hopital',arche=False):
    """gate: two brick pillars, the leaves folded back inside (+y), the name of the place"""
    for s in(-1,1):
        x=s*(w+.4);bx(B,SOL,x-.4,x+.4,-.4,.4,-1.3,h,BRQ,'xXyY',0,True);bx(B,SOL,x-.5,x+.5,-.5,.5,h,h+.14,BB,'xXyYzZ');B.tour((x,0,h+.14),[(.07,0),(.07,.12),(.2,.2),(.22,.36),(.12,.5),(0,.52)],PE,10,BL_);vantail(B,s*(w-.02),.42,min(w-.1,3.0),s)
    if arche: bx(B,SOL,-w-.4,w+.4,-.09,.09,h-.95,h-.12,PE,'xXyYzZ',VERT);[(sn(B,mural(0,s*.09,h-.535,0 if s<0 else 180),k,0,0,min(8.,2*w-.2),None,.012)) for s in(-1,1)]
    else: bx(B,SOL,-w-3.6,-w-.8,-.05,.05,1.1,1.62,PE,'xXyYzZ',BL_);[bx(B,SOL,x-.05,x+.05,-.04,.04,-1.,1.1,PE,'xXyY',GRIS) for x in(-w-3.4,-w-1.)];[sn(B,mural(-w-2.2,s*.05,1.36,0 if s<0 else 180),k,0,0,2.7,None,.012) for s in(-1,1)]
0 and KV.update(sf_portail=lambda B:portail(B),sf_portail_u=lambda B:portail(B,4.,2.3,'urgences'),sf_portail_e=lambda B:portail(B,2.6,4.1,'hopital',True))
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv
    for n in KV:
        try: fab(P,n,KV[n],5 if v else 14)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-600:],flush=True)
    [q.pop('vieux',None) for q in P.assets.values()];ecrit(P,'sf_kit');import os;_j=D+'donnees/larg.json';_l=json.load(open(_j)) if os.path.exists(_j) else {};_l['kit']=dict(LARG);json.dump(_l,open(_j,'w'));print('ECRIT',len(P.assets))
