"""pose.py <pret> [data] [fichiers.json] : LES TRACES DE GUERRE ET LES CACHETTES. A passer apres tous les lieux, « details » et « campagne », avant « transport ». Se relance sans rien doubler (gu_marque.json).
Change m2_carte, m2_jeu (bots, coffres), m2_sol, m2_paquets, m2_loin. Copie ../pret/gu_* a cote."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sol_gu import *
import shapely as sh,shutil,random
from PIL import Image
from commun_gu import Etat
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ,LJ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json'),js('m2_loin.json');H,K=lis_sol(PR+'m2_sol.bin.gz',C);H=np.array(H,float);K=np.array(K);NOM='GUERRE';MA=PR+'gu_marque.json';AV=D+'donnees/avant_gu.npz';bo=G['bots'];PL=json.load(open(D+'donnees/places.json'));FX=json.load(open(D+'donnees/fixes.json')) if os.path.exists(D+'donnees/fixes.json') else []
BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read())
DEJA=os.path.exists(MA)
if DEJA:
    m=json.load(open(MA));z=np.load(AV);I=z['idx'];assert np.abs(H.ravel()[I]-z['H1']).max()<.02,'le terrain a change depuis la derniere pose : repartir d une copie neuve'
    H.ravel()[I]=z['H0'];K.reshape(len(K),-1)[:,I]=z['S0']
    for n,L in m['inst'].items():
        O=C['inst'].get(n,[])
        for q in L:
            if q in O: O.reverse();O.remove(q);O.reverse()
        if not O: C['inst'].pop(n,None)
    C['coffres']=[q for q in C['coffres'] if q[4]!=NOM];bo['points']=bo['points'][:m['points']];bo['liens']=bo['liens'][:m['liens']];[LJ.pop(n,None) for n in m['loin']];BL=BL[:m['fin']]
Hav,Kav=H.copy(),K.copy();MOI={};n0,l0=len(bo['points']),None;ETA=Etat(PR)
AVANT_L=[list(q) for q in bo['liens']]
def ajoute(n,q): C['inst'].setdefault(n,[]).append(q);MOI.setdefault(n,[]).append(q)
EXT={};DOK=[PR,D+'pret/',S+'transport/pret/']
def ext(n):
    if n not in EXT: f=next((d+k+'.json' for k in(['gu_kit'] if n.startswith('gu_') else PQ.get(n,[])) for d in DOK if os.path.exists(d+k+'.json')),None);a=json.load(open(f))['assets'][n]['parts']['near'] if f else None;EXT[n]=(np.min([p['mn'] for p in a],0),np.max([np.add(p['mn'],p['sz']) for p in a],0)) if a else (np.array([-.5,-.5,0]),np.array([.5,.5,1.]))
    return EXT[n]
RT=[(sh.LineString(np.array(r)[:,:2]),q['largeur']) for r,q in zip(G['routes'],json.load(open(S+'terrain3/donnees/plan3.json'))['routes']) if len(r)>1];TR=sh.STRtree([r for r,_ in RT]);s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));bruit=lambda x,y:np.sin(x*1.7+y*.9)*.5+np.sin(x*.8-y*1.9)*.5
Z0=dict(z='o');h=2.75
SC=dict(
 barrage_a=[('guerite',0,h+2.0,-90),('levante',-2.4,h+.5,-90),('sacs_l',3.0,1.75,0),('frise',5.4,2.1,90),('panneau',7.3,h+.8,90),('sacs_c',.4,-h-.95,0),('brasero',-3.2,h+2.3,0),('caisses',-5.4,h+1.7,90)],
 barrage_b=[('frise',4.4,2.0,90),('frise',-4.8,-2.0,90),('sacs_l',5.8,h+1.0,0),('sacs_c',-6.6,h+.8,0),('baches',.4,h+1.6,90),('groupe',3.1,h+1.3,20),('bf_projecteur',-2.8,h+1.0,-60),('panneau',7.4,-h-.8,90)],
 barrage_c=[('camion_b',-.4,h+1.0,58),('vt_ru_herisson',4.0,1.7,15),('vt_ru_herisson',5.6,.5,50),('sacs_c',3.0,-h-.8,0),('sacs_l',-4.6,-h-.9,90),('caisses',-4.4,h+1.3,95),('panneau',7.4,h+.8,90)],
 file=[('auto_c',15.4,-2.3,-7),('auto_a',8.4,-1.9,1),('auto_e',1.6,-1.95,-1),('auto_b',-5.4,-1.9,2),('auto_d',-12.2,-1.95,-1),('bagages',5.0,-3.5,20),('epars',-8.7,-3.5,-10),('bagages',12.2,-3.9,-60)],
 tente=[('tentemed',-1.9,.9,0),('caisses_med',1.6,2.3,90),('sf_m_brancard',2.6,-1.6,14),('sf_m_brancard',4.7,-1.2,-6),('sf_m_brancard',4.6,2.5,84),('groupe',-4.9,3.4,0),('bf_projecteur',5.6,-3.9,150),('baches',-4.6,-3.2,90) if 0 else ('caisse_v',-4.9,-.4,90)],
 helico=[('helico',0,0,0),('sf_m_brancard',1.2,-3.0,8),('caisses_med',3.2,-2.7,0)],
 char=[('monument',0,0,0,Z0)],
 avion=[('avion',0,0,0,Z0),('avion_queue',-6.3,-.9,11,Z0),('avion_aile',-13.2,5.9,66),('caisses',-11.4,-4.6,34),('caisse_v',-17.0,1.7,50),('caisse_m',-21.5,-1.3,15),('caisse_f',-26.0,1.1,80),('tertre',12.6,.3,0),('tertre',11.4,-1.5,40)],
 camion=[('camion',0,-.4,0),('outils',4.5,-1.3,0),('caisses',-4.9,-1.5,84),('caisse_m',-4.4,.3,10)],
 radio=[('antenne',4.0,4.0,0),('bache_toit',-.8,1.9,0),('radio',-1.9,2.5,0),('table_carte',.5,1.9,0),('sacs_l',-4.6,-2.4,0),('sacs_c',.4,-3.8,90),('groupe',-5.0,2.9,90),('caisses',4.0,-.8,85)],
 tranchee=[('tranchee',0,0,0,Z0),('sacs_l',-8.6,-3.2,0),('caisses',8.4,3.2,8),('panneau',-9.8,3.0,-90),('brasero',9.6,-2.9,0)],
 para=[('para_arbre',0,0,0),('caisses',5.2,1.5,20),('caisse_v',4.1,3.0,62),('tertre',3.3,-.5,0)],
 cave=[('cave',0,0,0,Z0),('appentis',-5,0,0,Z0),('trappe',5,0,0,Z0),('chiffon',-8.7,2.4,0),('caisse_m',-8.5,-2.0,80)],
 bunker=[('bunker',0,0,0,Z0),('portail',-5,0,0,Z0),('trappe',5,0,0,Z0),('chiffon',-8.9,-2.3,0),('rocher_1',-4.6,-3.6,30,dict(s=.8)),('rocher_2',-3.2,3.9,120,dict(s=.8)),('rocher_1',6.4,3.5,200,dict(s=.7)),('sacs_c',-8.6,4.4,0)],
 passage=[('passage',0,0,0,Z0),('edicule',-8,0,0,Z0),('trappe',8,0,0,Z0),('fleche',-10.6,0,0,dict(z='o',dz=.05)),('caisses',9.4,2.9,0) if 0 else ('caisse_v',12.4,1.6,86)])
PAD=dict(tente=[(-5.8,6.4,-4.6,4.2)],helico=[(-6.4,4.,-3.6,1.8)],avion=[(-13.,10.,-2.1,2.1)],camion=[(-6.,5.8,-2.6,.9)],radio=[(-5.8,5.2,-4.6,4.8)],char=[(-4.2,4.2,-3.,3.)],cave=[(-8.6,8.6,-3.6,3.6)],bunker=[(-8.8,8.8,-3.6,3.6)],passage=[(-11.6,11.6,-3.6,3.6)],tranchee=[(-8.,8.,-3.6,3.6)])
COF=dict(avion=(5.9,.45,.12,180),radio=(2.0,2.9,None,180),tranchee=(.3,.52,-1.74,0),para=(6.9,-1.7,None,140),tente=(-1.9,2.75,None,0),cave=(-.1,1.42,-2.97,0),bunker=(.2,1.42,-2.97,0),passage=(1.4,1.42,-2.97,0))
COUL=[];PTS=[];LIE=[];SOLIDES=[];INFO=[];CONTR=[]
def nappes(x,y,r):
    T=ETA.tri(lambda f:True,(x,y),r)
    if not len(T): return lambda a,b_:-99.
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1)+1e-12;T=T[(abs(n[:,2])/l>.8)&(l>1e-7)];A=sh.STRtree(sh.polygons(sh.linearrings(np.concatenate([T[...,:2],T[:,:1,:2]],1))))
    def f(a,b_):
        o=-99.;t0=float(haut(H,a,b_))
        for k in A.query(sh.Point(a,b_),predicate='intersects'):
            (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=T[k];d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
            if abs(d)<1e-9: continue
            u=((y1-y2)*(a-x2)+(x2-x1)*(b_-y2))/d;v=((y2-y0)*(a-x2)+(x0-x2)*(b_-y2))/d;z=u*z0+v*z1+(1-u-v)*z2
            if z<t0+1.2: o=max(o,z)
        return o
    return f
for p in PL:
    s=p['sc'];X0,Y0=p['x'],p['y'];g=math.radians(p['a']);c_,s_=math.cos(g),math.sin(g);W=lambda u,v:(X0+u*c_-v*s_,Y0+u*s_+v*c_);m=52 if s=='avion' else 26
    i0,i1,j0,j1=[int(q) for q in(max(0,R_-Y0-m),min(N,R_-Y0+m),max(0,X0+R_-m),min(N,X0+R_+m))];ii,jj=np.mgrid[i0:i1,j0:j1];x_,y_=jj-R_,R_-ii;U=(x_-X0)*c_+(y_-Y0)*s_;V=-(x_-X0)*s_+(y_-Y0)*c_;b_=(slice(i0,i1),slice(j0,j1));pt=sh.points(x_,y_);dr=np.full(U.shape,99.)
    for q in TR.query(sh.Point(X0,Y0).buffer(m*1.5)): dr=np.minimum(dr,sh.distance(RT[q][0],pt)-RT[q][1]/2)
    NA=nappes(X0,Y0,30.);sur=NA(X0,Y0)>float(haut(H,X0,Y0))-.3;rect=lambda q,e=0.:np.hypot(np.maximum(np.maximum(q[0]-e-U,U-q[1]-e),0),np.maximum(np.maximum(q[2]-e-V,V-q[3]-e),0));te=np.zeros(U.shape);nu=np.zeros(U.shape);h0=float(haut(H,X0,Y0))
    fo=s in('cave','bunker','passage','tranchee');a=dict(cave=3,bunker=3,passage=6).get(s)
    if s in PAD and (not sur or fo):
        for q in PAD[s]: h0=float(np.average(H[b_],weights=(rect(q)<=0)+1e-9));d=rect(q,.6);k=s01(1-d/(5.5 if fo or s=='avion' else 3.));k=k if fo else k*np.clip((dr-.2)/1.4,0,1);H[b_]=H[b_]*(1-k)+(h0-(.02 if fo else 0))*k
    if a:
        lo=((abs(U)<=a+.05)&(abs(V)<=2.05))|((abs(U)<=a+4.05)&(abs(V)<=1.05));H[b_]=np.where(lo,h0-3.12,H[b_]);nu=np.maximum(nu,(rect((-a-5.3,a+5.3,-3.2,3.2))<=0)*1.);e_=np.minimum(abs(U+a+7.5),99);te=np.maximum(te,(1-s01((np.hypot((U+a+6.5)*.6,V)-1.6-.5*bruit(x_,y_))/1.4))*1.);COUL.append(sh.Polygon([W(*q) for q in((-a-6,-3.8),(a+6,-3.8),(a+6,3.8),(-a-6,3.8))]))
    if s=='tranchee':
        f=np.clip((11-abs(U))/5.,0,1)*1.86;H[b_]=np.where((abs(V)<=1.05)&(abs(U)<11),H[b_]-f,H[b_]);nu=np.maximum(nu,(rect((-6.2,6.2,-3.,3.))<=0)*1.);te=np.maximum(te,1-s01((rect((-9.5,9.5,-2.6,2.6))-.4-.5*bruit(x_,y_))/1.2));COUL.append(sh.Polygon([W(*q) for q in((-12,-4),(12,-4),(12,4),(-12,4))]))
    if s=='avion':
        l=1.5+.35*bruit(x_*.6,y_*.6)+np.clip((U+46)/30,0,1)*.6;q=1-s01((abs(V+.8*np.sin(U*.09))-l)/1.1);q=q*s01((U+47)/9)*(U<12.4);te=np.maximum(te,q);H[b_]-=q*.16*(U<-13);te=np.maximum(te,(1-s01((np.hypot((U-12.4)*.8,V)-2.2-.5*bruit(x_,y_))/1.2)));COUL.append(sh.Polygon([W(*q) for q in((-46,-2.6),(13.5,-2.6),(13.5,2.6),(-46,2.6))]));COUL.append(sh.Polygon([W(*q) for q in((-3,-17.6),(4.5,-17.6),(4.5,6.6),(-3,6.6))]))
    if s in('radio','tente','camion') and not sur: te=np.maximum(te,.75*(1-s01((np.hypot(U*.75,V)-2.6-.9*bruit(x_*.7,y_*.7))/2.2)))
    te=te*np.clip((dr-.1)/.8,0,1);Q=K[:,i0:i1,j0:j1].astype(float)
    if not sur or fo:
        Q[0]=Q[0]*(1-te)+185*te;Q[8]*=1-.92*te;Q[11]=Q[11]*(1-te)+60*te
        for a_,v in((0,60),(8,0),(11,0),(10,0),(7,255)): Q[a_]=np.where(nu>0,v,Q[a_])
        K[:,i0:i1,j0:j1]=Q.round().astype(K.dtype)
    so=lambda u,v:max(float(haut(H,*W(u,v))),NA(*W(u,v)));zo=h0 if not sur or fo else so(0,0)
    for o in SC[s]:
        n,u,v,an=o[:4];op=o[4] if len(o)>4 else {};n=n if n in PQ and not n.startswith('gu_') and n.split('_')[0] in('vt','bf','sf','rocher') else 'gu_'+n;e=op.get('s',1.)
        if s.startswith('barrage') and abs(v)>h: v+=math.copysign((p['l']-5.5)/2,v)
        if s.startswith('barrage') and p.get('W',9)<2. and abs(v)>h+1.5 and n not in('gu_guerite',): continue
        A,B_=ext(n);gg=math.radians(an);P=[(u+(x*math.cos(gg)-y*math.sin(gg))*e,v+(x*math.sin(gg)+y*math.cos(gg))*e) for x,y in((A[0],A[1]),(B_[0],A[1]),(B_[0],B_[1]),(A[0],B_[1]))];P=np.array(P)
        if op.get('z')=='o': z=zo+op.get('dz',0)
        elif n.startswith('rocher'): z=min(so(*q) for q in P)-.1
        elif n=='gu_para_arbre': z=so(u+1.9,v-1.4)-.06
        elif n=='gu_antenne': z=so(u,v)-.03
        else: M=[(P[0]*(1-a1)+P[1]*a1)*(1-b1)+(P[3]*(1-a1)+P[2]*a1)*b1 for a1 in(.06,.5,.94) for b1 in(.08,.5,.92)];M=sorted(so(*q) for q in M);z=M[0]+(M[-1]-M[0])*(.35 if n.startswith(('gu_auto','gu_camion')) else 0.)
        if n=='vt_ru_herisson': z-=.10
        x,y=W(u,v);ajoute(n,[round(x,3),round(y,3),round(z,3),round((p['a']+an)%360,2),e,0])
        if n in('gu_cave','gu_bunker','gu_passage','gu_tranchee','gu_trappe','gu_fleche','gu_farine','gu_tertre','gu_epars','gu_bache_toit','gu_avion'): continue
        if n=='gu_para_arbre': SOLIDES.append((n,sh.Point(W(1.9,-1.4)).buffer(1.),z));continue
        if n=='gu_antenne': SOLIDES.append((n,sh.Point(x,y).buffer(.6),z));continue
        if n in('gu_appentis','gu_portail','gu_edicule'): SOLIDES+=[(n,sh.Polygon([W(u+q,v+t*1.1+r) for q,r in((-2.2,-.2),(2.2,-.2),(2.2,.2),(-2.2,.2))]),z) for t in(-1,1)];continue
        if n=='gu_helico': P=np.array([(-6.3,-1.2),(3.3,-1.2),(3.3,1.2),(-6.3,1.2)])
        SOLIDES.append((n,sh.Polygon([W(*q) for q in P]),z))
    if s=='avion': SOLIDES+=[('avion',sh.Polygon([W(*q) for q in((-3,t*1.6-.15),(9.5,t*1.6-.15),(9.5,t*1.6+.15),(-3,t*1.6+.15))]),zo) for t in(-1,1)]+[('aile',sh.Polygon([W(*q) for q in((0,t0),(4.2,t0),(4.2,t1),(0,t1))]),zo) for t0,t1 in((-17.2,-1.8),(1.8,6.3))]
    if s in COF: u,v,dz,r=COF[s];C['coffres'].append([*[round(q,3) for q in W(u,v)],round((zo+dz if dz is not None else so(u,v))+.02,3),round((p['a']+r)%360),NOM])
    q=C['coffres'][-1] if s in COF else None;Wz=lambda u,v,z=None:(*W(u,v),None if z is None else zo+z)
    if a:
        PTS.append((p['nom'],[Wz(0,0,-2.95),Wz(-a+.3,0,-2.95),Wz(-a-2,0,-1.5),Wz(-a-4.6,0,.05),Wz(-a-7.5,0),Wz(a-.3,0,-2.95),Wz(a+2,0,-1.5),Wz(a+4.6,0,.05),Wz(a+7.5,0)],[(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8)],(4,8)));CONTR.append(dict(nom=p['nom'],dedans=Wz(0,0,-2.95),porte=Wz(0,0,-2.),avant=W(-a-6.3,0),sortie=Wz(a+4.6,0,.05),coffre=q))
    elif s=='avion': PTS.append((p['nom'],[Wz(4.6,.3,.12),Wz(1.,.3,.12),Wz(-2.45,.3,.12),Wz(-2.45,3.4),Wz(-2.6,7.8)],[(0,1),(1,2),(2,3),(3,4)],(4,)));CONTR.append(dict(nom=p['nom'],dedans=Wz(4.,.3,.12),porte=Wz(-2.45,1.,.1),avant=W(-2.45,4.4),sortie=Wz(-5.4,1.6,0.),coffre=q))
    elif s=='tranchee': PTS.append((p['nom'],[Wz(-12.5,0),Wz(-8,0),Wz(-5,0,-1.76),Wz(0,-.2,-1.76),Wz(5,0,-1.76),Wz(8,0),Wz(12.5,0)],[(i,i+1) for i in range(6)],(0,6)));CONTR.append(dict(nom=p['nom'],dedans=Wz(0,-.2,-1.76),porte=Wz(0,0,-.5),avant=W(-12.,0),sortie=Wz(12.,0,0.),coffre=q))
    else:
        tout=sh.union_all([q_[1] for q_ in SOLIDES[-12:]]);PB=[]
        for u,v in sorted(((u,v) for u in np.arange(-8,8.1,1.) for v in np.arange(-6,6.1,1.)),key=lambda q_:abs(q_[1]+3)+.4*abs(q_[0]) if not s.startswith(('barrage','file')) else 9):
            if s.startswith(('barrage','file')): break
            if tout.distance(sh.Point(W(u,v)))<1. or any(math.hypot(u-t0,v-t1)<6 for t0,t1 in PB): continue
            PB.append((u,v))
            if len(PB)==2: break
        if PB: PTS.append((p['nom'],[(*W(*q_),so(*q_)) for q_ in PB],[],tuple(range(len(PB)))))
        if s=='tente': CONTR.append(dict(nom=p['nom'],dedans=(*W(-1.9,.9),so(-1.9,.9)),porte=(*W(-1.9,-2.),so(-1.9,-2.)),avant=W(-1.9,-4.4),sortie=None,coffre=q))
        if s in('radio','para'): CONTR.append(dict(nom=p['nom'],dedans=(*W(0,-1.6),so(0,-1.6)),porte=(*W(0,-1.6),so(0,-1.6)),avant=W(0,-6.4),sortie=None,coffre=q))
for f in FX:          # les cachettes dans ce qui existe deja (fixes.json, fait par fixes_gu.py)
    for n,x,y,z,a in f['obj']: ajoute(n,[x,y,z,a,1,0])
    if f.get('coffre'): C['coffres'].append([*f['coffre'],NOM])
    CONTR+=f.get('controle',[])
# ---- la nature d'avant : arbres trop pres d'un objet a nous (otes), hauteur de ce qui est autour
TS=sh.STRtree([q for _,q,_ in SOLIDES]);CO_=sh.union_all(COUL);sh.prepare(CO_);ote={};bouge=0
if not DEJA:
    for n in list(C['inst']):
        if not n.startswith(('arbre','sapin','buisson','rocher','souche','bois_mort','pin')): continue
        MI={id(q) for q in MOI.get(n,[])};O=[]
        for q in C['inst'][n]:
            if id(q) not in MI:
                r=1.5 if n.startswith(('arbre','sapin')) else 1.1;i=min(N-1,max(0,int(round(R_-q[1]))));j=min(N-1,max(0,int(round(q[0]+R_))))
                if CO_.contains(sh.Point(q[0],q[1])): ote[n]=ote.get(n,0)+1;continue
                if abs(H[i,j]-Hav[i,j])>.0 or len(TS.query(sh.Point(q[0],q[1]).buffer(r))):
                    if any(SOLIDES[t][1].distance(sh.Point(q[0],q[1]))<r for t in TS.query(sh.Point(q[0],q[1]).buffer(r))): ote[n]=ote.get(n,0)+1;continue
                    e=float(haut(H,q[0],q[1])-haut(Hav,q[0],q[1]))
                    if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2);bouge+=1
            O.append(q)
        C['inst'][n]=O
# ---- bots : liens qui traversent un de nos objets otes, nos points cousus aux voisins
B0=np.array([q[:3] for q in bo['points']],float)
def libre(a,b,m=.35):
    l=sh.LineString([a[:2],b[:2]]);return not any(SOLIDES[t][1].distance(l)<m and min(a[2],b[2])<SOLIDES[t][2]+2.5 for t in TS.query(l.buffer(m)))
if not DEJA:
    sous=[i for i in range(len(B0)) if len(TS.query(sh.Point(B0[i][:2]).buffer(.5))) and any(SOLIDES[t][1].distance(sh.Point(B0[i][:2]))<.5 for t in TS.query(sh.Point(B0[i][:2]).buffer(.5)))];dep=0
    for i in sous:      # un point de bot sous un de nos objets : il fait un pas de cote
        for r_,k_ in((r_,k_) for r_ in(1.2,1.8,2.5,3.2,4.) for k_ in range(12)):
            x=B0[i][0]+r_*math.cos(k_*.5236);y=B0[i][1]+r_*math.sin(k_*.5236)
            if not any(SOLIDES[t][1].distance(sh.Point(x,y))<.75 for t in TS.query(sh.Point(x,y).buffer(.75))): bo['points'][i]=[round(x,2),round(y,2),round(float(haut(Hav,x,y)),1),*bo['points'][i][3:]];dep+=1;break
    INFO.append(('points de bots decales',dep,'sur',len(sous)));B0=np.array([q[:3] for q in bo['points']],float)
    LL=[];ko=0
    for a,b in bo['liens']:
        if len(TS.query(sh.box(min(B0[a][0],B0[b][0]),min(B0[a][1],B0[b][1]),max(B0[a][0],B0[b][0]),max(B0[a][1],B0[b][1])))) and not libre(B0[a],B0[b],.15): ko+=1;continue
        LL.append([a,b])
    bo['liens']=LL;INFO.append(('liens coupes',ko))
    e=haut(H,B0[:,0],B0[:,1])-haut(Hav,B0[:,0],B0[:,1])
    for i in np.nonzero(np.abs(e)>.05)[0]: bo['points'][i][2]=round(bo['points'][i][2]+float(e[i]),1)
    INFO.append(('points de bots sous un objet',sum(1 for i in range(len(B0)) if any(SOLIDES[t][1].distance(sh.Point(B0[i][:2]))<.3 for t in TS.query(sh.Point(B0[i][:2]).buffer(.3))))))
B0=np.array([q[:3] for q in bo['points']],float);l0=len(bo['liens']);seul=[]
for nom,PB,LI,OUT in PTS:
    k0=len(bo['points']);Q=[(x,y,float(haut(H,x,y)) if z is None else z) for x,y,z in PB];n_=0
    for x,y,z in Q: bo['points'].append([round(x,2),round(y,2),round(z,1),2])
    bo['liens']+=[[k0+a,k0+b_] for a,b_ in LI]
    for i in OUT:
        d=np.hypot(B0[:,0]-Q[i][0],B0[:,1]-Q[i][1]);m_=0
        for t in np.argsort(d)[:24]:
            if d[t]>60 or m_>=2: break
            sx=np.linspace(0,1,max(3,int(d[t])));hx=haut(H,Q[i][0]+(B0[t][0]-Q[i][0])*sx,Q[i][1]+(B0[t][1]-Q[i][1])*sx);zl=Q[i][2]+(B0[t][2]-Q[i][2])*sx
            if np.abs(hx-zl).max()>1.6 or np.abs(np.diff(hx)).max()>.75 or not libre(Q[i],B0[t]): continue
            bo['liens'].append([int(t),k0+i]);m_+=1;n_+=1
    if not LI and len(Q)>1 and n_ and len({l[1] for l in bo['liens'][-n_:]})<len(Q): bo['liens'].append([k0,k0+1])
    if not n_: seul.append(nom)
def groupes(n,L):
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    a=np.array(L);l=cc(sp.coo_matrix((np.ones(len(a)),(a[:,0],a[:,1])),(n,n)),False);b_=np.sort(np.bincount(l[1]))[::-1];return l[0],b_[:3].tolist()
INFO.append(('bots : groupes avant, apres',DEJA or groupes(n0,AVANT_L),groupes(len(bo['points']),bo['liens'])))
CH=[(a,n,round(q[0]),round(q[1])) for a,g_,_ in SOLIDES for n,L in C['inst'].items() if n not in MOI and not n.startswith(('arbre','sapin','buisson','rocher','entrepot','mo_egout','mo_grille')) for q in L if g_.distance(sh.Point(q[0],q[1]))<.3]
INFO.append(('objets d une autre equipe sous les notres (a regarder)',len(CH),CH[:6]))
INFO+=[('scenes non reliees aux bots',seul),('points ajoutes',len(bo['points'])-n0)]
G['coffres']=C['coffres']
# ---- modeles, images, formes de loin
KJ=json.load(open(D+'pret/gu_kit.json'));KB=open(D+'pret/gu_kit.bin','rb').read();fin=len(BL)
for f in sorted(os.listdir(D+'pret')): shutil.copyfile(D+'pret/'+f,PR+f)
for n in sorted(MOI):
    for k in(PQ.get(n,[]) if not n.startswith('gu_') else []):
        for x in('.json','.bin'):
            if not os.path.exists(PR+k+x): f=next((S+d+'/pret/'+k+x for d in('ferme','ecole','port','transport') if os.path.exists(S+d+'/pret/'+k+x)),None);f and shutil.copyfile(f,PR+k+x)
IM={v for m in KJ['mats'].values() for v in(m.get('couleur'),m.get('relief'),m.get('rugosite_metal')) if v};DI=[S+k+'/pret/' for k in('petits3','batir','transport','beton','temoin','vertige','phare','gare')]
KO=[]
for n in sorted(IM):
    if os.path.exists(PR+n): continue
    f=next((d+n for d in DI if os.path.exists(d+n)),None);shutil.copyfile(f,PR+n) if f else KO.append(n)
INFO.append(('images introuvables a cote (deja dans le jeu ?)',KO))
for n in sorted(KJ['assets']): PQ.pop(n,None);PQ[n]=['gu_kit']
PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(S+'temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
LO=[n for n in sorted(MOI) if n.startswith('gu_') and not n.startswith(('gu_affiche_mur','gu_gamelle','gu_arrosoir','gu_buisson'))]
for n in LO:
    pos,nor,col,idx,v0=[],[],[],[],0
    for p in KJ['assets'][n]['parts']['far']:
        q=np.frombuffer(KB,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(KB,'u1',p['n']*4,p['c']).reshape(-1,4);uv=np.frombuffer(KB,'<f4',p['n']*2,p['u']).reshape(-1,2);fi=str(KJ['mats'].get(p['m'],{}).get('couleur'));fi=next((d+fi for d in[D+'pret/',PR]+DI if os.path.exists(d+fi)),None);im=np.asarray(Image.open(fi).convert('RGB').resize((128,128)),float)/255 if fi else np.full((128,128,3),.45)
        c=PAL[np.minimum(k[:,3],len(PAL)-1)] if p['m'] in('ind_peint','ind_tole','ind_toile') else lin(im[(uv[:,1]%1*127).astype(int),(uv[:,0]%1*127).astype(int)]) if p['m'].startswith('ind_gu_') else np.tile(lin(im).reshape(-1,3).mean(0),(p['n'],1))
        pos.append(q);nor.append(np.frombuffer(KB,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(KB,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);LJ.pop(n,None);LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
ecrit_sol(PR+'m2_sol.bin.gz',C,H.astype('f4'),K);h1,_=lis_sol(PR+'m2_sol.bin.gz',C);I=np.nonzero((np.abs(H-Hav)>1e-6).ravel()|(K!=Kav).any(0).ravel())[0];np.savez_compressed(AV,idx=I,H0=Hav.ravel()[I],S0=Kav.reshape(len(K),-1)[:,I],H1=np.array(h1).ravel()[I])
for n in MOI: C['inst'][n]=C['inst'].pop(n)
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9,mtime=0));json.dump(dict(inst=MOI,points=n0,liens=l0,loin=LO,fin=fin),open(MA,'w'));json.dump(CONTR,open(D+'donnees/controle.json','w'),ensure_ascii=False)
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    L=json.load(open(fj));la={q[0] for q in L};A=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and n in IM];L+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in A];json.dump(L,open(fj,'w'),ensure_ascii=False)
print('TRACES DE GUERRE posees :',len(PL),'scenes,',sum(len(q) for q in MOI.values()),'objets dont',sum(len(q) for n,q in MOI.items() if 'buisson' in n),'buissons ;',len(CONTR),'endroits ou on entre,',sum(1 for q in C['coffres'] if q[4]==NOM),'coffres ; nature otee',ote,'remise a hauteur',bouge,'; cellules de sol',len(I));print(*INFO,sep='\n')
