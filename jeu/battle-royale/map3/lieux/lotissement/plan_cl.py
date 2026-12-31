"""plan_cl.py : CLAIR-ALLÉE, le lotissement (29 dec.). Repere (u, v) du lieu, W = vers la carte. Une rue en arc (centre CU, CV, rayon RR), 3 maisons au nord (facade au soleil), 3 au sud (retournees et recolorees), petite place ronde a l'ouest, entree sur la vraie route a l'est.
Couleurs : creme, sauge, brique, ardoise. Reperes de loin : les deux tourelles pointues et le grand arbre de la place."""
import json,math
import numpy as np
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=="CLAIR-ALLÉE")
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z']-.8;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
CU,CV,RR,PHI=42.,100.,100.,20.55                      # l'arc de la rue ; lots de 13,7 degres
pol=lambda f,r:(CU+r*math.sin(math.radians(f)),CV-r*math.cos(math.radians(f)))
E0=pol(PHI,RR);DE=(math.cos(math.radians(PHI)),math.sin(math.radians(PHI)));LE=23.;PC=(pol(-PHI,RR)[0]-13*DE[0],pol(-PHI,RR)[1]+13*DE[1]);RP,RI=10.5,3.4
ent=lambda t,w=0.:(E0[0]+DE[0]*t-DE[1]*w,E0[1]+DE[1]*t+DE[0]*w)
def pente(u,v):
    """the street goes down to the real road, then dives just under it"""
    u=np.asarray(u,float);v=np.asarray(v,float);t=(u-E0[0])*DE[0]+(v-E0[1])*DE[1];w=-(u-E0[0])*DE[1]+(v-E0[1])*DE[0];c=lambda q:np.clip(q,0,1);return np.where((np.abs(w)<9.)&(t>5),-1.1*c((t-6.)/12.)-.3*c((t-18.5)/2.),0.)
# ---- les trois modeles, repere de la maison : facade = y mini
_oc=[(-5.0+2.15*math.cos(math.radians(a)),-3.9+2.15*math.sin(math.radians(a))) for a in(112.5,157.5,202.5,247.5,292.5,337.5)]
MP=dict(bois=[(-6.,-4.5),(1.2,-4.5),(1.2,-6.),(6.,-6.),(6.,-4.5),(6.,4.5),(-6.,4.5)],
 brique=[(-5.4,-4.5),(-4.9,-4.5),(-4.1,-5.6),(-2.5,-5.6),(-1.7,-4.5),(5.4,-4.5),(5.4,4.5),(-5.4,4.5)],
 pierre=[(-5.6,_oc[0][1]),*_oc,(_oc[-1][0],-4.5),(5.6,-4.5),(5.6,4.5),(-5.6,4.5)])
GAR=[(5.4,-3.6),(9.9,-3.6),(9.9,3.),(5.4,3.)];MD=dict(bois=dict(dx=-1.2,xp=-1.2,xg=8.1,yg=1.,xb=-1.75),brique=dict(dx=-2.25,xp=-.7,xg=7.65,yg=-3.5,xb=-2.35),pierre=dict(dx=-1.2,xp=-.2,xg=7.9,yg=1.,xb=-2.15))
LOTS=[('pierre1','pierre',-13.7,'N',0),('bois1','bois',0.,'N',0),('brique1','brique',13.7,'N',0),('brique2','brique',-13.7,'S',1),('pierre2','pierre',0.,'S',1),('bois2','bois',13.7,'S',1)]
BAT={};LOT={}
for _n,_m,_f,_k,_g in LOTS:
    a=_f if _k=='N' else _f+180;r=RR-15 if _k=='N' else RR+15;s=-1 if _g else 1;g=math.radians(a);x=MD[_m]['dx']*s;u,v=pol(_f,r);P=MP[_m] if _m!='brique' else MP[_m][:6]+GAR+MP[_m][6:]
    BAT[_n]=dict(u=u+x*math.cos(g),v=v+x*math.sin(g),a=a,P=[(-p[0],p[1]) for p in P[::-1]] if _g else list(P));LOT[_n]=dict(m=_m,f=_f,k=_k,s=s)
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
phi_=lambda p:math.degrees(math.atan2(p[0]-CU,CV-p[1]))
RF=dict(N=RR-5.7,S=RR+5.7);RB=dict(N=RR-23.,S=RR+23.5)
def acces(n):
    """angles where the walk and the drive cross the front line of the lot"""
    l=LOT[n];d=MD[l['m']];y=-(15-5.7);return phi_(_loc(n,d['xp']*l['s'],y)),phi_(_loc(n,d['xg']*l['s'],y))
def bords():
    """what closes the lots: (genre, points). front: white fence, hedge or low wall by model ; sides and back: hedges, a gap at the back"""
    o=[];arc=lambda f0,f1,r:[pol(f0+(f1-f0)*i/max(1,round(abs(f1-f0)/1.9)),r) for i in range(max(1,round(abs(f1-f0)/1.9))+1)]
    for n,l in LOT.items():
        r=RF[l['k']];d=math.degrees(1/r);p,g=acces(n);h=sorted([(p-.95*d,p+.95*d),(g-1.8*d,g+1.8*d)]);x=l['f']-6.85+.45*d
        for a,b in h+[(l['f']+6.85-.45*d,99)]:
            if a-x>.6*d: o.append((dict(bois='clot',brique='haie',pierre='mur')[l['m']],arc(x,a,r)))
            x=b
        r=RB[l['k']];d=math.degrees(1/r);o+=[('haie',arc(l['f']-6.85,l['f']-1.2*d,r)),('haie',arc(l['f']+1.2*d,l['f']+6.85,r))]
    for k,s in(('N',-1),('S',1)): o+=[('haie',[pol(f,RF[k]+s*(.9 if abs(f)<20 else .4)),pol(f,RB[k]-s*.45)]) for f in(-PHI,-6.85,6.85,PHI)]
    q=lambda t0,t1:[(PC[0]+(RP-.5)*math.cos(math.radians(t)),PC[1]+(RP-.5)*math.sin(math.radians(t))) for t in np.linspace(t0,t1,9)];o+=[('haie',q(62,142)),('haie',q(156,236)),('haie',q(250,284))]
    return o
def surfaces(sh,AF):
    pos=lambda n,g:AF.translate(AF.rotate(g,BAT[n]['a'],origin=(0,0)),BAT[n]['u'],BAT[n]['v']);mi=lambda n,g:AF.scale(g,LOT[n]['s'],1,origin=(0,0));M=lambda n,g:pos(n,mi(n,g));mx=lambda n:MD[LOT[n]['m']]
    bat=sh.union_all([pos(n,sh.Polygon(b['P'])) for n,b in BAT.items()])
    ax=sh.LineString([pol(f,RR) for f in np.linspace(-PHI-7,PHI,56)]+[ent(t) for t in(6,12,18,LE)]);D_=sh.Point(PC).buffer(RP,quad_segs=14);ru=sh.union_all([ax.buffer(3.5,cap_style='flat'),sh.Polygon([ent(13,3.5),ent(13,-3.5),ent(LE-3.5,-6.6),ent(LE,-6.6),ent(LE,6.6),ent(LE-3.5,6.6)])]).difference(D_).buffer(0)
    # UN SEUL dallage : trottoirs, allees, seuils et place d'un seul morceau, a la hauteur des seuils ; il va jusque sous le pied des murs
    fin=sh.Polygon([ent(14.5,-9),ent(40,-9),ent(40,9),ent(14.5,9)]);al=ax.buffer(5.1,cap_style='flat').difference(sh.union_all([ru,fin]));P_=[al,D_];sec=lambda f0,f1,r0,r1:sh.Polygon([pol(f,r0) for f in np.linspace(f0,f1,24)]+[pol(f,r1) for f in np.linspace(f1,f0,24)])
    for n in BAT:
        d=mx(n);k=n[:-1];P_+=[M(n,sh.box(d['xp']-.8,-11.,d['xp']+.8,-4.3)),M(n,sh.box(d['xg']-1.6,-11.,d['xg']+1.6,d['yg'])),M(n,sh.box(d['xb']-1.7,4.3,d['xb']+2.,7.)),M(n,sh.box(-6.2,-7.3,1.4,-4.3) if k=='bois' else sh.box(d['xp']-1.25,-6.7,d['xp']+1.25,-4.3))]
        if k=='brique': P_.append(M(n,sh.box(7.2,2.8,9.3,5.)))
    pav=sh.union_all(P_).buffer(.04,join_style='mitre').buffer(-.04,join_style='mitre').difference(sh.union_all([ru,sh.Point(PC).buffer(RI,quad_segs=10)]));pav=sh.union_all([g for g in sh.get_parts(pav) if g.area>1.])
    lot=sh.union_all([sec(-PHI-.4,PHI+.4,RR-5,RB['N']-.6),sec(-PHI-.4,PHI+.4,RR+5,RB['S']+.6),D_.buffer(.6),sh.Point(ent(3.6,8.2)).buffer(2.8)]);return dict(bat=bat,ru=ru,da=pav,al=sh.Polygon(),bk=sh.Polygon(),sp=sh.Polygon(),lot=lot)
ARBRES=[(PC[0],PC[1],'hetre')]+[(*pol(f,r),k) for f,r,k in((-18.6,82.,'bouleau'),(-4.9,80.,'hetre'),(9.2,81.,'bouleau'),(18.9,79.,'hetre'),(-5.2,91.8,'bouleau'),(-8.7,119.5,'hetre'),(-18.4,120.,'bouleau'),(5.,120.,'bouleau'),(8.6,119.,'hetre'),(19.,108.,'bouleau'))]
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre')
# ---- ce qui habite le lieu. DEDANS : batiment, nom, x, y, z, tour ; les maisons retournees sont calculees
F0,F1=.07,2.87;FX=('sf_m_sofa','sf_m_lavabo','sf_m_wc')     # ceux dont l'avant est l'axe x
_t=lambda x,y:[('cl_table',x,y,F0,0),('cl_chaise',x-.4,y-.78,F0,180),('cl_chaise',x+.4,y+.78,F0,0)]
MEU=dict(bois=[('sf_m_sofa',-2.5,0.,F0,180),('cl_basse',-3.9,0.,F0,90),('cl_etagere',.56,-2.9,F0,-90),*_t(3.1,-3.1),('ml_mb_lit_b',-4.7,-1.7,F1,90),('cl_lit',4.7,-2.2,F1,-90),('cl_etagere',-.55,-2.6,F1,90),('sf_m_lavabo',-5.5,3.4,F1,0),('sf_m_wc',-3.3,3.92,F1,-90)],
 brique=[('sf_m_sofa',-1.95,.4,F0,180),('cl_basse',-3.3,.2,F0,90),('cl_etagere',-.04,-2.6,F0,-90),*_t(2.3,-2.5),('ml_mb_lit_b',-4.1,-1.4,F1,90),('cl_lit',4.1,-2.3,F1,-90),('cl_etagere',-1.15,-2.7,F1,90),('sf_m_lavabo',-4.9,3.4,F1,0),('sf_m_wc',-3.75,3.92,F1,-90)],
 pierre=[('sf_m_sofa',-4.9,1.3,F0,0),('cl_basse',-3.5,1.3,F0,90),('cl_etagere',.66,-2.9,F0,-90),*_t(3.1,-2.4),('cl_basse',-5.,-3.9,F0,45),('ml_mb_lit_b',-4.4,.05,F1,0),('cl_lit',4.3,-2.3,F1,-90),('cl_etagere',-.95,-2.8,F1,90),('sf_m_lavabo',-5.1,3.4,F1,0),('sf_m_wc',-3.7,3.92,F1,-90)])
DEDANS=[(n,q[0],q[1]*l['s'],q[2],q[3],q[4] if l['s']>0 else (180-q[4] if q[0] in FX else -q[4])) for n,l in LOT.items() for q in MEU[l['m']]]
_v=lambda n,f,s:(n,*pol(f,RR+2.4*s),-.06,(f if s>0 else f+180)%360)
DEHORS=[_v('tv_citadine',-6.6,1),_v('break_bleu',8.6,1),_v('break_bleu',-5.2,-1),_v('tv_citadine',7.4,-1)]+[('vt_banc',PC[0]+6.4*math.cos(math.radians(t)),PC[1]+6.4*math.sin(math.radians(t)),.05,(t-90)%360) for t in(100,200)]+[('cl_reverbere',*pol(f,RR+4.75*s),.05,f if s<0 else f+180) for f,s in((-8.2,-1),(10.,-1),(-3.6,1),(14.8,1))]+[('cl_boite',*pol(acces(n)[0]+math.degrees(1.35/RR),RR+(5.3 if l['k']=='S' else -5.3)),0.,l['f'] if l['k']=='N' else l['f']+180) for n,l in LOT.items()]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z,round((a+BAT[b]['a'])%360,2)) for b,n,x,y,z,a in DEDANS]+[(q[0],round(q[1],3),round(q[2],3),q[3],round(q[4]%360,2)) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
