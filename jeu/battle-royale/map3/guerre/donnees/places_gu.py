"""places_gu.py : cherche ou poser les scenes et les cachettes a construire -> places.json. bash py.sh places_gu.py (etat = ../essai/etat)"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/donnees')
from commun_gu import *
from sol_gu import lis_sol,haut as hz
from scipy.spatial import cKDTree as KT
import random
S=Q;D=Q+'guerre/';P=D+'essai/etat/';E=Etat(P+'pret');C=json.load(open(P+'pret/m2_carte.json'));G=json.load(open(P+'pret/m2_jeu.json'));H=E.H;P3=json.load(open(S+'terrain3/donnees/plan3.json'));PLA=json.load(open(P+'data/m2_placements.json'))
CO={q['nom']:sh.Polygon(q['contour']).buffer(0) for k in('quartiers','petits') for q in(PLA.get(k) or [])+(G.get(k) or []) if isinstance(q,dict) and len(q.get('contour') or [])>2};TC=sh.union_all(list(CO.values()));sh.prepare(TC);ZO=sh.Polygon(G['zone']['bord']).buffer(-25);ZO_=ZO;ZO=ZO.intersection(sh.Point(120,50).buffer(935,quad_segs=64));sh.prepare(ZO);NO={q[0]:(q[1],q[2]) for q in G['noms']}
RT=[(sh.LineString(np.array(r)[:,:2]),q['largeur'],np.array(r)[:,:3]) for r,q in zip(G['routes'],P3['routes']) if len(r)>1];TR=sh.STRtree([r for r,_,_ in RT]);RIV=sh.LineString(np.array(C['riviere'])[:,:2]);RAIL=sh.LineString(np.array(G['rail']['voie'])[:,:2])
OB=[];AR=[];ARI=[];HT=[]
for n,L in C['inst'].items():
    if n.startswith(('mo_egout','mo_grille','mo_affiche','vt_fils','mo_fils','vt_guirlande','herbe','fleur')) or re.search(r'sol|dalle|pelouse|_rails|guirl',n): continue
    A=None if n.startswith(('arbre','sapin','pin','bouleau')) else E.asset(n);t=A and A[1].get('taille')
    for o in L:
        if n.startswith(('arbre','sapin','pin','bouleau')): AR.append(o[:2]);ARI.append((n,*o));HT.append(9.);OB.append(sh.Point(o[:2]).buffer(.5));continue
        e=o[4] if len(o)>4 and o[4] else 1.;HT.append((t[5] if t else 1.5)*e);OB.append(rect(o[0],o[1],o[3],(t[3]-t[0])*e,(t[4]-t[1])*e,(t[0]+t[3])/2*e,(t[1]+t[4])/2*e) if t else sh.Point(o[:2]).buffer(.7))
TO=sh.STRtree(OB);KA=KT(np.array(AR));BP=np.array([q[:2] for q in G['bots']['points']]);KB=KT(BP);TL=sh.STRtree([sh.LineString([BP[i],BP[j]]) if i!=j else sh.Point(BP[i]) for i,j in G['bots']['liens']]);na_=[g for f in E.V for g in()]
n0_=len(json.load(open(S+'campagne/donnees/places.json')));CAMP=[(q['x'],q['y'],45) for q in json.load(open(S+'campagne/donnees/places.json'))]+[(394,-78,74),(320,-130,45),(-205,562,120),(*NO['CLAIR-ALLÉE'],62)];PR_=[]
def lit_r(o):
    if isinstance(o,dict):
        c=o.get('centre') or o.get('pos') or ([o['x'],o['y']] if 'x' in o and 'y' in o else None);r=o.get('r',o.get('rayon',8))
        if c and all(isinstance(v,(int,float)) for v in c[:2]): CAMP.append((c[0],c[1],float(r if isinstance(r,(int,float)) else 8)+36))
        for v in o.values(): lit_r(v)
    elif isinstance(o,list):
        if 2<=len(o)<=4 and all(isinstance(v,(int,float)) for v in o) and max(map(abs,o[:2]))>30: CAMP.append((o[0],o[1],34.))
        else: [lit_r(v) for v in o]
n_=len(CAMP)
if os.path.exists(S+'quetes/reserve.json'): lit_r(json.load(open(S+'quetes/reserve.json')));print('places des quetes',CAMP[n_:][:12])
NAP=[];
for f in E.V:
    if f.get('lieu'): a,z=f['mn'],f['sz'];NAP.append(sh.box(a[0],-a[2]-z[2],a[0]+z[0],-a[2]))
TN=sh.STRtree(NAP)
def nappe(p):
    """does a paved sheet of a place cover this outline?"""
    c=p.centroid;r=math.sqrt(p.area)
    if not len(TN.query(p)): return False
    T=E.tri(lambda f:f.get('lieu') is not None,(c.x,c.y),r+6);return len(T)>0 and U_(sh.polygons(sh.linearrings(np.concatenate([T[...,:2],T[:,:1,:2]],1)))).intersects(p)
def loin_(x,y,m=60,cam=True): return all(math.hypot(x-a,y-b)>r for a,b,r in(CAMP)) and all(math.hypot(x-q['x'],y-q['y'])>m for q in PR_) and math.hypot(x-290,y-330)>126 and ZO.contains(sh.Point(x,y))
# 29 dec., 14 h (chef) : une place deja verifiee reste, sauf si elle ne respecte plus les regles
ANC={}
for q in json.load(open(D+'donnees/places.json')) if os.path.exists(D+'donnees/places.json') else []:
    if loin_(q['x'],q['y'],0): ANC[q['nom']]=q
    else: print('a refaire :',q['nom'],q['x'],q['y'],[c for c in CAMP if math.hypot(q['x']-c[0],q['y']-c[1])<c[2]][:2],flush=True)
PR_+=ANC.values()
def cadre(x,y,a,u0,u1,v0,v1): return rect(x,y,a,u1-u0,v1-v0,(u0+u1)/2,(v0+v1)/2)
def net(p,m=.5,li=None,arb=0):
    k=[i for i in TO.query(p.buffer(m)) if OB[i].distance(p)<m]
    if len(k)>arb: return False
    return li is None or not any(TL.geometries[i].distance(p)<li for i in TL.query(p.buffer(li)))
def pente(x,y,a,u0,u1,v0,v1):
    g=math.radians(a);U,V=np.meshgrid(np.linspace(u0,u1,7),np.linspace(v0,v1,6));U,V=U.ravel(),V.ravel();h=hz(H,x+U*math.cos(g)-V*math.sin(g),y+U*math.sin(g)+V*math.cos(g));A=np.c_[U,V,np.ones(len(U))];m=np.linalg.lstsq(A,h,rcond=None)[0];return math.hypot(m[0],m[1]),float(np.abs(h-A@m).max()),float(h.max()-h.min())
rte=lambda q,sauf=None:min([RT[i][0].distance(q)-RT[i][1]/2 for i in TR.query(q.buffer(140)) if i!=sauf] or [140.])
def garde(nom,x,y,a,**k): PR_.append(dict(nom=nom,x=round(float(x),2),y=round(float(y),2),a=round(float(a)%360,1),**k));print(nom.ljust(24),PR_[-1]['x'],PR_[-1]['y'],PR_[-1]['a'],k,min(((round(math.hypot(x-c[0],y-c[1])),n) for n,c in NO.items())),flush=True)
def mieux(nom,L,**k):
    if nom in ANC: return True
    if L: s,x,y,a,e=min(L,key=lambda q:q[0]);garde(nom,x,y,a,**{**k,**e});return True
    print(nom,': PAS DE PLACE',flush=True);return False
# ---- sur les routes, a la sortie des villes
def sorties(l,L,U0,U1,W,wmin=5.4,m=45,mu=70):
    O=[];c=CO[l]
    for i,(g,w,_) in enumerate(RT):
        if w<wmin or g.distance(c)>90 or g.length<U1-U0+8: continue
        for s in np.arange(-U0+2,g.length-U1-2,4.):
            p=g.interpolate(s);d=c.distance(p)
            if not 8<d<L or any(k!=l and q.contains(p) for k,q in CO.items()): continue
            a,b_=g.interpolate(s+U0),g.interpolate(s+U1);co=U1-U0-a.distance(b_);t=np.array([b_.x-a.x,b_.y-a.y]);t/=np.hypot(*t);q=np.array([p.x-c.centroid.x,p.y-c.centroid.y])
            if t@q<0: t=-t
            an=math.degrees(math.atan2(t[1],t[0]))
            if co>.6 or not loin_(p.x,p.y,m,False) or rte(p,i)<mu*.25: continue
            r=cadre(p.x,p.y,an,-U1 if t@q<0 else U0,U1,-w/2-W,w/2+W);pe=pente(p.x,p.y,an,U0,U1,-w/2,w/2)
            if not net(r,.3) or pe[0]>.085 or pente(p.x,p.y,an,U0*.5,U1*.5,-w/2-W,w/2+W)[1]>.45: continue
            O.append((d*.5+pe[0]*200+co*20,p.x,p.y,an,dict(l=w,lieu=l,W=W)))
    return O
faits=0
for l in('VERTIGE','CENT-MARCHES','GARE-MINUIT','COUP-FRANC','BÉTON-FRAIS','SANG-FROID'):
    if faits<3 and l in CO:
        L=next((q for q in(sorties(l,70,-8,8,w) for w in(3.6,2.6,1.6)) if q),None)
        if L and mieux('barrage '+'ABC'[faits],L,sc='barrage_'+'abc'[faits]): faits+=1
for l in('CLAIR-ALLÉE','VERTIGE','CENT-MARCHES','GARE-MINUIT','BONNE-AFFAIRE','COUP-FRANC','SANG-FROID','BÉTON-FRAIS'):
    L=sorties(l,110,-20,20,1.0,5.4,70) if l in CO else []
    if L: mieux('la file de voitures',L,sc='file');break
# ---- dans et pres de l'hopital, sur une place
def autour(c,r0,r1,X,AN,pas=2.,li=.5,nap=None,pmax=.05,dans=None,cam=True,m=25,arb=0):
    O=[]
    for x in np.arange(c[0]-r1,c[0]+r1,pas):
        for y in np.arange(c[1]-r1,c[1]+r1,pas):
            d=math.hypot(x-c[0],y-c[1])
            if not r0<d<r1 or not loin_(x,y,m,cam) or len(TO.query(sh.Point(x,y),predicate='within')): continue
            for a in AN:
                p=cadre(x,y,a,*X)
                if (dans is not None and not dans.contains(p)) or not net(p,.5,li,arb): continue
                if min(RT[i][0].distance(p)-RT[i][1]/2 for i in list(TR.query(p.buffer(60)))+[0])<.8: continue
                pe=pente(x,y,a,*X)
                if pe[0]>pmax or pe[1]>.35: continue
                O.append((d*.3+pe[0]*300+pe[1]*20,x,y,a,{}))
    if nap is not None: O=sorted(O,key=lambda q:q[0])[:60];O=[q for q in O if nappe(cadre(q[1],q[2],q[3],*X))==nap][:1]
    return O
u_=next(b for b in C['bat'] if b['n'].endswith('sf_urgences'));B4=lambda t:[t%90+90*k for k in range(4)]
L=autour((u_['x'],u_['y']),10,60,(-5.5,6.5,-5,5),B4(28)+B4(20)) or autour((u_['x'],u_['y']),10,95,(-4.5,5.5,-4.5,4.5),B4(28)+B4(20),li=.2);mieux("la tente de l'hopital",L,sc='tente')
for l in('CENT-MARCHES','BONNE-AFFAIRE','GARE-MINUIT','VERTIGE','DERNIER-RANG','CLAIR-ALLÉE'):
    b_=next((b for b in C['bat'] if b['lieu']==l),None);L=autour(NO[l],0,75,(-4.4,4.4,-3.2,3.2),B4(b_['tour']),li=.4,dans=CO[l],pmax=.04) if b_ else []
    if L: mieux('le vieux char',L,sc='char',lieu=l);break
# ---- en pleine nature
R3=random.Random(5);x0,y0,x1,y1=ZO_.bounds
def nature(X,AN,crit,n=5000,pmax=.06,re=.4,ct=30,m=80,arb=0,li=1.,grille=False,centre=None,marge=.6):
    O=[]
    for _ in range(n):
        x,y=(R3.uniform(x0,x1),R3.uniform(y0,y1)) if centre is None else (lambda a,r:(centre[0]+r*math.cos(a),centre[1]+r*math.sin(a)))(R3.uniform(0,6.283),R3.uniform(centre[2],centre[3]))
        if grille: x,y=round(x),round(y)
        q=sh.Point(x,y)
        if not loin_(x,y,m) or (TC.distance(q)<ct): continue
        a=AN[R3.randrange(len(AN))] if AN else R3.uniform(0,360);p=cadre(x,y,a,*X)
        if RIV.distance(p)<9 or RAIL.distance(p)<11 or not net(p,marge,li,arb): continue
        r=min([RT[i][0].distance(p)-RT[i][1]/2 for i in TR.query(p.buffer(130))] or [130.])
        if r<2.5: continue
        pe=pente(x,y,a,*X)
        if pe[0]>pmax or pe[1]>re: continue
        s=crit(x,y,a,r,pe)
        if s is not None: O.append((s,x,y,a,{}))
    if O: O=sorted(O,key=lambda q:q[0])[:12];O=[q for q in O if not nappe(cadre(q[1],q[2],q[3],*X))]
    return O
arbres=lambda x,y,r:len(KA.query_ball_point((x,y),r));dc=lambda x,y:math.hypot(x-120,y-50)
mieux("l'avion",nature((-15,13,-18,9),None,lambda x,y,a,r,pe:None if not 6<r<75 or not net(cadre(x,y,a,-46,-15,-4,4),.3,None,2) or pente(x,y,a,-46,-12,-3,3)[1]>1.6 else pe[0]*150+pe[1]*15+dc(x,y)*.02,26000,.07,.7,m=90),sc='avion')
hi=lambda x,y:float(hz(H,x,y)-np.mean([hz(H,x+60*math.cos(k*.524),y+60*math.sin(k*.524)) for k in range(12)]))
mieux('le poste radio',nature((-6,6,-5,6),None,lambda x,y,a,r,pe:None if hi(x,y)<4 else -hi(x,y)*4+dc(x,y)*.03+pe[0]*60,16000,.13,.7,m=90,arb=0),sc='radio')
B9=[0,90,180,270];pc=NO['LE PONT CASSÉ']
mieux('la tranchee',nature((-12,12,-4,4),B9,lambda x,y,a,r,pe:math.hypot(x-pc[0],y-pc[1])*.4+pe[0]*250+pe[1]*30,6000,.09,.6,ct=8,m=30,grille=True,centre=(*pc,20,120)),sc='tranchee')
O=[];cs=NO['SANG-FROID']
for x in np.arange(cs[0]-105,cs[0]+105,1.5):
    for y in np.arange(cs[1]-105,cs[1]+105,1.5):
        if not loin_(x,y,24,False) or any(HT[k]>2.7 and OB[k].distance(sh.Point(x,y))<5.3 for k in TO.query(sh.Point(x,y).buffer(5.3))): continue
        for a in B4(20)+B4(28):
            p=cadre(x,y,a,-6.4,3.4,-1.6,1.6)
            if not net(p,.35) or min(RT[i][0].distance(p)-RT[i][1]/2 for i in list(TR.query(p.buffer(60)))+[0])<.6 or any(HT[k]>1.8 for k in TO.query(p.buffer(.6)) if OB[k].distance(p)<.6): continue
            pe=pente(x,y,a,-6.4,3.4,-1.6,1.6);d=min(math.hypot(x-b['x'],y-b['y']) for b in C['bat'] if b['n'].endswith(('sf_parking','sf_urgences')))
            if pe[0]<.07 and pe[1]<.35: O.append((d*.2+pe[0]*200,x,y,a,{}))
mieux("l'helicoptere",O,sc='helico')
g_=next(b for b in C['bat'] if b['n'].endswith('bo_grange'));v_=NO['VERTIGE']
ess=lambda nom,X,ct_,sc:mieux(nom,next((q for q in(nature(X,B9,lambda x,y,a,r,pe:math.hypot(x-c[0],y-c[1])*.4+pe[0]*250+pe[1]*30,9000,p_,re_,ct=-99,m=30,grille=True,centre=(*c,r0,r1),li=l_,arb=a_) for c,r0,r1,p_,re_,l_,a_ in ct_) if q),[]),sc=sc)
ess('la cave de la grange',(-8.4,8.4,-3.4,3.4),[((g_['x'],g_['y']),17,95,.08,.5,.6,0),((g_['x'],g_['y']),17,130,.12,.8,.4,2),((g_['x'],g_['y']),17,190,.15,1.1,.3,4)],'cave')
ess('le passage de la ville',(-11.4,11.4,-3.4,3.4),[(v_,60,200,.08,.5,.6,0),(NO['CENT-MARCHES'],50,170,.10,.7,.5,2),(v_,60,240,.13,1.,.3,4),(NO['GARE-MINUIT'],50,200,.13,1.,.3,4)],'passage')
mieux('le bunker',nature((-9.5,9.5,-4.5,4.5),B9,lambda x,y,a,r,pe:None if r<18 or arbres(x,y,38)<9 else -min(arbres(x,y,38),40)*.8+pe[0]*250+dc(x,y)*.03,26000,.09,.6,ct=45,m=90,grille=True,arb=1),sc='bunker')
L=[]
for (n,*o) in ARI:
    x,y=o[:2];e=o[4] if len(o)>4 else 1
    if not n.startswith('arbre') or e<.85 or not loin_(x,y,90) or TC.distance(sh.Point(x,y))<35 or not 9<arbres(x,y,34): continue
    r=rte(sh.Point(x,y))
    if not 8<r<48: continue
    for a in range(0,360,45):
        p=cadre(x,y,a,1.,8.5,-4,4)
        if net(p,.4,.6) and pente(x,y,a,-3,8.5,-4,4)[0]<.12 and pente(x,y,a,-3,8.5,-4,4)[1]<.6: L.append((r*.3+dc(x,y)*.03+pente(x,y,a,-3,8.5,-4,4)[0]*100,x,y,a,dict(arbre=n,e=e)));break
mieux('le parachute',L,sc='para')
O=[];sb=0
for i,(g,w,z) in enumerate(RT):
    if w<5.4 or g.length<40: continue
    for s in np.arange(14,g.length-14,9.):
        p=g.interpolate(s)
        if not loin_(p.x,p.y,100) or not 30<TC.distance(p)<160: continue
        a,b_=g.interpolate(s-7),g.interpolate(s+7);t=np.array([b_.x-a.x,b_.y-a.y]);t/=np.hypot(*t)
        if 14-a.distance(b_)>.3: continue
        for sg in(1,-1):
            n=np.array([-t[1],t[0]]);an=math.degrees(math.atan2(-t[1]*sg,-t[0]*sg)) if sg<0 else math.degrees(math.atan2(t[1],t[0]));f=math.radians(an);nn=np.array([-math.sin(f),math.cos(f)]);c=np.array([p.x,p.y])-nn*(w/2+2.2);r=cadre(*c,an,-6.5,6.5,-3.4,1.5);pe=pente(*c,an,-6.5,6.5,-3.4,1.5)
            if net(r,.4) and pe[0]<.06 and pe[1]<.35 and rte(sh.Point(c),i)>12: O.append((pe[0]*300+pe[1]*40+dc(*c)*.03,*c,an,dict(l=w)))
mieux('le camion en panne',O,sc='camion')
json.dump(PR_,open(D+'donnees/places.json','w'),ensure_ascii=False,indent=0);print(len(PR_),'places')
