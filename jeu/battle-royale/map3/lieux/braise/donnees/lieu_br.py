"""lieu_br.py : le terrain et les objets de BRAISE-NOIRE, repere local (u, v, z) de plan_br.py. ZL (altitude du z local 0) est pris sur le terrain du moment."""
import json,math,os,gzip,numpy as np
from scipy import ndimage as nd
import plan_br as PB
from plan_br import W,L,BAT,BUTTES
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));M_=165
_i,_j=R_-int(round(PB.O[1])),R_+int(round(PB.O[0]));I0,I1,J0,J1=_i-M_,_i+M_,_j-M_,_j+M_
yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U=(_x-PB.O[0])*PB._c+(_y-PB.O[1])*PB._s;V=-(_x-PB.O[0])*PB._s+(_y-PB.O[1])*PB._c
def bruit(l,g): r=np.random.default_rng(g).standard_normal(U.shape);b=nd.gaussian_filter(r,l,mode='wrap');return b/b.std()
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(-1,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
def droutes(G,x,y):
    D=np.full(np.shape(x),1e9)
    for r in G['routes']:
        P=[q[:2] for q in (r['pts'] if isinstance(r,dict) else r)]
        if min(math.hypot(a-PB.O[0],b-PB.O[1]) for a,b in P)>200: continue
        for a,b in zip(P,P[1:]): t=np.clip(((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);D=np.minimum(D,np.hypot(x-a[0]-t*(b[0]-a[0]),y-a[1]-t*(b[1]-a[1])))
    return D
def contour(G): q=next(q for q in G['quartiers'] if q['nom']==PB.NOM);return [L(*p[:2]) for p in q['contour']]
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def dligne(P):
    d=np.full(U.shape,1e9);s=np.zeros(U.shape);l=0.
    for a,b in zip(P,P[1:]):
        k=math.dist(a[:2],b[:2]);t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/k**2,0,1);q=np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]));s=np.where(q<d,l+t*k,s);d=np.minimum(d,q);l+=k
    return d,s/l
def dbat(b,U=U,V=V):
    n,u,v,a,hu,hv=b[:6];g=math.radians(a)
    if any(k in n for k in PB.ROND): return np.hypot(U-u,V-v)-hu
    p,q=(U-u)*math.cos(g)+(V-v)*math.sin(g),-(U-u)*math.sin(g)+(V-v)*math.cos(g);return np.hypot(np.maximum(abs(p)-hu,0),np.maximum(abs(q)-hv,0))+np.minimum(np.maximum(abs(p)-hu,abs(q)-hv),0)
def empreinte():
    d=np.full(U.shape,1e9)
    for b in BAT:
        if b[4]: d=np.minimum(d,dbat(b))
    for T in(PB.TA,PB.TB): d=np.minimum(d,dligne(T)[0]-1.9)
    return d
SOLS=np.load(os.path.dirname(os.path.abspath(__file__))+'/sols_br.npz') if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/sols_br.npz') else None
BZ={}       # z local de chaque batiment, calcule par refait
PLAT={'tf_conteneur':(3.1,1.3),'br_camion':(5.6,1.3),'br_tubes':(3.1,1.4),'br_carcasses':(2.1,3.),'br_cuve_couchee':(3.7,1.6),'br_echangeur':(3.8,1.4),'br_transfo':(2.3,1.5),'br_palettes':(1.4,.7),'br_soute':(4.3,3.3),'br_cuve_v':(1.5,1.5),'br_silo':(1.6,1.6),'tf_benne':(2.6,1.2),'br_pompe':(1.6,1.6),'br_tuyaux':(3.,.9),'br_portail':(5.4,1.),'br_ferraille':(3.8,3.),'br_tas_charbon':(4.6,3.6),'tf_caisse_g':(.8,.7),'tf_bobine':(.9,.9),'tf_planches':(1.6,.7),'tf_sacs':(1.4,.7),'tf_muret':(1.6,.5)}
def appuis():
    "the big things already placed (bots_br.json, ajouts_br.json); nothing while verifie_br chooses their places"
    if os.environ.get('SANS_APPUIS'): return []
    f=os.path.dirname(os.path.abspath(__file__));o=[]
    for n in('bots_br.json','ajouts_br.json'):
        if os.path.exists(f+'/'+n): j=json.load(open(f+'/'+n));o+=j if isinstance(j,list) else j['garde']+j['cloture']
    return o
def refait(H,S,G):
    """change H et S sur place ; rend ZL"""
    h0=H[I0:I1,J0:J1].copy();C=contour(G);De=dedans(C,U,V);dr=droutes(G,_x,_y);co=nd.distance_transform_edt(De);ZL=float(np.median(h0[De&(dr>6)]));h=h0-ZL;n1,n2,n3=bruit(5.5,1),bruit(2.4,2),bruit(12,3)
    li=nd.gaussian_filter(h,1.5);lis_=nd.gaussian_filter((SOLS['large']|SOLS['rue']|SOLS['rail']).astype(float),1.5) if SOLS is not None else 0*h;br_=(1-np.clip(lis_*1.25,0,1));n2=n2*br_;n1_=n1*br_;cible=li*br_+nd.gaussian_filter(h,4.)*(1-br_)+.13*n1_+.05*n2+.16*n3*br_;pb=empreinte();est=lambda n:next((k for k in PB.EST if n.endswith('br_'+k)),None);base=float(np.median([np.median(li[dbat(b)<1])-PB.EST[est(b[0])] for b in BAT if est(b[0]) and b[4]]))
    # quatre paliers adoucis : le relief naturel garde sa pente entre les batiments
    for b in BAT:
        if not b[4]: continue
        d=dbat(b);z=round(float(np.median(li[d<1])),2) if not est(b[0]) else round(base+PB.EST[est(b[0])],2);BZ[b[0]]=z;k=1-s01((d-1.)/6.);cible=cible*(1-k)+(z-.03+.05*n2*(d>.6))*k
    if SOLS is not None:      # la voie ferree : un profil doux
        a_,b_=PB.RAIL;d,s_=dligne(PB.RAIL);zr_=float(np.median(li[d<2.5]));k=1-s01((d-2.6)/5.);cible=cible*(1-k)+zr_*k
    for T,n in((PB.TA,'entrepot_br_tuyau_a'),(PB.TB,'entrepot_br_tuyau_b')):
        d,s=dligne(T);BZ[n]=round(base,2);q=np.r_[0,np.cumsum([math.dist(a[:2],b[:2]) for a,b in zip(T,T[1:])])];z=base+np.interp(s*q[-1],q,[p[2] for p in T]);k=1-s01((d-2.2)/5.);cible=cible*(1-k)+(z-.02)*k
    BZ['entrepot_br_rack']=round(base,2);BZ['entrepot_br_pont']=round(float(np.median(h[(abs(U+30)<2)&(abs(V+47)<3)])),2)
    for u,v,rx,ry,hh in BUTTES: f=np.hypot((U-u)/rx,(V-v)/ry)*(1+.10*n1)+.05*n2;cible+=hh*np.clip(1-np.clip(f,0,1)**1.6,0,1)*(1+.07*n2)
    u,v=[b for b in BAT if 'bassin' in b[0]][0][1:3];cible=np.where(np.hypot(U-u,V-v)<10.2,BZ['entrepot_br_bassin']-2.2,cible)
    m=s01(co/9.)*s01((dr-4.4)/3.6);m=nd.gaussian_filter(m,.8)*(dr>4.4)*De;hn=h*(1-m)+cible*m;
    pres=np.full(U.shape,1e9);Zt=np.zeros(U.shape)      # chaque point suit l'objet le plus proche : un sol plat ne defait pas celui du voisin
    for q in appuis():
        e=next((v for k_,v in PLAT.items() if q[0].startswith(k_)),None)
        if e is None or q[3] is not None: continue
        d=dbat(('x',q[1],q[2],q[4],*e))
        if d.min()>1: continue
        z=float(np.median(hn[d<.6])) if (d<.6).any() else float(hn.flat[np.argmin(d)]);w=d<pres;pres[w]=d[w];Zt[w]=z
    k=(1-s01((pres-.75)/1.9))*s01((dr-3.1)/.7)*(De|(pres<1.))*s01((dligne(PB.RAIL)[0]-2.6)/1.2);hn=hn*(1-k)+Zt*k;m=np.maximum(m,(k>1e-3)*1.)
    H[I0:I1,J0:J1]=np.where(m>1e-3,hn+ZL,h0)
    # ---------- matieres : beton use en grandes taches, terre, gravier, herbe au pied des murs et dans les bords
    K=S[:,I0:I1,J0:J1];pe=np.hypot(*np.gradient(H[I0:I1,J0:J1]));t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));ga=t(2.6,11,-.1,.8);te=t(3.6,12,-.6,.7);ha=t(3.,13,.3,1.2);bo=1-s01((dr-4.)/8.);lis=1-s01(co/14.);pied=np.exp(-((pb-1.3)/1.1)**2)
    dal=np.clip(np.exp(-(np.maximum(pb-1.,0)/5.5)**2)*t(3.4,15,-1.3,.0)+.95*t(6.5,16,-.35,.5)*(1-lis),0,1)*(pe<.38)*(pb>-.2);tro=t(1.9,17,1.0,1.7);dal=dal*(1-.8*tro);her=np.clip(.8*ha*lis+.7*bo*ha+.85*pied*t(1.6,14,-.1,.8)+.6*s01((pe-.25)/.5)*ha+.7*tro*ha,0,1);A=np.clip(.85*te+.3,0,1)*(1-.5*her);gr=np.clip(ga*.9*(1-her)+.35*bo,0,1)
    asp=t(8.,18,.2,.9)      # deux tons de dalle : beton clair et enrobe use
    pose_={0:A*230*(1-.35*gr),1:22*ga,2:80*s01((pe-.55)/.6)*ha,5:0,7:dal*220*(1-.55*her),8:np.where(her>.45,150+105*her,115*her/.45)*(1-.75*dal),11:gr*225*(1-dal)};mm=s01((dr-3.9)/1.6)*nd.gaussian_filter(De.astype(float),2.)*De
    for k,v in pose_.items(): K[k][:]=np.clip(K[k]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.5]=np.where(asp>.5,232,158)[mm>.5]
    if SOLS is not None:      # sous les vraies dalles et les rues : la meme couleur, vue de loin ; pas d'herbe
        da,ru,ra,tr_=[nd.gaussian_filter(SOLS[k].astype(float),.7)*(mm>.02) for k in('dalle','rue','rail','herbe')];to=np.clip(da+ru,0,1)
        for k,v in((7,240*to),(8,0*to),(0,120*to),(11,40*to),(5,0*to)): K[k][:]=np.clip(K[k]*(1-to)+v,0,255).astype('u1')
        K[3][da>.4]=158;K[3][ru>.4]=242;K[8][:]=np.clip(K[8]*(1-ra)+210*tr_*(1-ra),0,255).astype('u1');K[11][:]=np.clip(K[11]*(1-ra)+250*ra,0,255).astype('u1');K[7][:]=np.clip(K[7]*(1-ra),0,255).astype('u1')
    K[10][mm>.5]=(K[10][mm>.5]*.3).astype('u1');K[8][(pb<.15)&(mm>.02)]=0;return ZL
# ---------- les objets : [nom, u, v, z ou None = pose sur le sol, tour] ----------
EMP={'br_wagon_citerne':(5.4,1.4),'br_tuyaux_bas':(3.,.95),'br_bac':(3.,.3),'br_ferraille':(4.4,3.4),'br_carcasses':(2.,3.),'tf_conteneur':(3.05,1.25),'br_mur':(3.,.2),'br_mur_tuyau':(3.,.35),'br_camion':(5.6,1.3),'br_echangeur':(3.3,1.1),'br_cuve_v':(1.4,1.4),'br_transfo':(2.3,1.5),'br_soute':(4.2,3.4),'br_tubes':(3.1,1.2),'br_palettes':(1.7,1.),'br_mur_brique':(3.,.3),'tf_citerne':(3.6,1.2),'br_silo':(1.9,1.9)}
_C=['bleu','orange','creme','vert','bleu_traversant','creme_ouvert','vert_traversant','orange_ouvert']
for c in _C: EMP['tf_conteneur_'+c]=EMP['tf_conteneur']
def lit(t): return [[n,float(u),float(v),None,float(a)] for n,u,v,a in (l.split() for l in t.replace('\n','|').split('|') if l.strip())]
# les ecrans hauts, choisis d'abord sur le plan (lignes de tir)
def _r(n,x,y,a=0): b=next(b for b in BAT if b[0].endswith('br_'+n));g=math.radians(b[3]);return b[1]+x*math.cos(g)-y*math.sin(g),b[2]+x*math.sin(g)+y*math.cos(g),b[3]+a
def rang(N_,u,v,a,pas,b=None,z=None):
    """things side by side: N_ names, first at (u, v), next ones pas metres further in the direction a; each turned by b"""
    g=math.radians(a);return [[n,round(u+i*pas*math.cos(g),2),round(v+i*pas*math.sin(g),2),z,float(a if b is None else b)] for i,n in enumerate(N_) if n]
def file_(P0,P1,N_,l=6.02):
    """pipes laid end to end from P0 towards P1"""
    d=math.dist(P0,P1);c,s=(P1[0]-P0[0])/d,(P1[1]-P0[1])/d;e=(d-l*len(N_))/2;return [[n,round(P0[0]+c*(e+l*(i+.5)),2),round(P0[1]+s*(e+l*(i+.5)),2),None,round(math.degrees(math.atan2(s,c)),1)] for i,n in enumerate(N_) if n]
TB_,TP='br_tuyaux_bas','br_tuyaux_passe';K_=lambda c:'tf_conteneur_'+c
# le train, ses deux passages
TRAIN=[['br_loco',-97.,66.,None,90.],['br_wagon_citerne',-97.,56.3,None,90.],['br_wagon_citerne_b',-97.,45.4,None,90.],['br_wagon_charbon',-97.,30.9,None,90.],['br_wagon_charbon_b',-97.,21.,None,90.],['br_wagon_charbon',-97.,11.1,None,90.],['br_wagon_citerne_b',-97.,-3.4,None,90.],['br_wagon_citerne',-97.,-14.3,None,90.],['br_wagon_charbon_b',-97.,-24.6,None,90.]]
TUYAUX=file_((-33,12.7),(-14,6.4),[TB_,TB_,TB_])+file_((-11,5.2),(12,-4),[TB_,TB_,TP])+file_((13,-4.1),(33,-5.9),[TB_,TB_,TB_])+file_((35,-7.2),(58,-33.8),[TP,TB_,TB_,TB_,TB_])+file_((90,-44),(73,-37.4),[TB_,TP])+file_((103,-43.5),(111.6,-21),[TB_,TP,TB_])+file_((22.4,46.6),(25,33),[TB_,TB_])
CAMIONS=[['br_camion',*_r('quai',-9.4,-13.4)[:2],None,95.],['br_camion_b',*_r('quai',-4.6,-13.2)[:2],None,96.],['br_camion',*_r('quai',6.,-13.6)[:2],None,94.]]+rang(['br_camion_b','br_camion','br_camion_b'],69,-66,-8,4.4,82)
DEPOT=rang([K_('bleu'),K_('creme_ouvert'),K_('orange')],-39.6,-9.6,5,6.2)+rang([K_('vert'),K_('bleu_traversant'),K_('creme')],-38.8,-18.2,5,6.2)+rang([K_('orange_ouvert'),K_('vert'),None],-38.,-26.8,5,6.2)+rang([K_('creme'),K_('orange_traversant'),K_('bleu')],94.,-67.,-8,6.2)+rang([K_('vert'),K_('bleu_ouvert'),K_('orange')],93.,-75.6,-8,6.2)+rang([K_('orange'),K_('vert_traversant')],98.6,-84.4,-8,6.2)
ETAGE=[(K_('orange'),-33.4,-9.05,5),(K_('creme'),-38.8,-18.2,5),(K_('vert'),-32.6,-17.65,5),(K_('bleu'),100.1,-67.9,-8),(K_('creme'),93.,-75.6,-8)]      # poses sur les autres, z calcule par verifie
PARC=rang(['br_tubes']*3,-13.6,-9.6,-90,6.7,90)+rang(['br_tubes']*2,9.4,-17.,-90,6.7,90)+rang(['br_tubes']*2,14.2,-17.,-90,6.7,90)+rang(['br_tubes']*2,44.,-64.6,-90,6.7,82)+rang(['br_tubes']*2,49.,-65.4,-90,6.7,82)
FERRAILLE=[['br_ferraille',17.,84.,None,10.],['br_ferraille_b',26.5,86.,None,80.],['br_carcasses',35.,80.5,None,8.],['br_carcasses_b',10.,92.,None,95.],['br_ferraille_b',33.6,88.4,None,150.],['br_carcasses',21.6,93.4,None,2.],['br_ferraille_b',36.,-67.,None,30.],['br_carcasses_b',29.6,-64.,None,-50.],['tf_benne',25.4,79.,None,8.]]
CHARBON=[['br_tas_charbon',-66.,63.6,None,20.]]+rang(['br_soute']*3,-57.6,92.4,0,8.5,180)+[['br_soute',-27.4,22.,None,-90.],['br_soute',-27.4,30.5,None,-90.],['br_soute',-27.4,39.,None,-90.]]
RESERVE=rang(['br_silo']*3,15.8,14.,90,5.4)+rang(['br_echangeur']*2,1.4,18.,90,6.,90)+rang(['br_cuve_couchee']*2,33.,36.4,90,4.2,0)+rang(['br_transfo']*3,-27.6,58.6,0,5.4)+rang(['br_cuve_v']*3,97.,27.4,-12,4.)+rang(['br_cuve_v']*2,74.6,-46.6,-17,4.2)+[['br_palettes',118.,24.4,None,-40.],['br_palettes',-73.,-26.,None,5.],['br_palettes',-50.4,-26.,None,95.],['br_echangeur',112.,-54.,None,73.],['br_transfo',121.,-31.,None,90.]]
HAUTS=TRAIN+TUYAUX+CAMIONS+DEPOT+PARC+FERRAILLE+CHARBON+RESERVE+[['br_portail',u,v,None,a] for u,v,a in PB.PORTAILS]
def hauts(): return HAUTS

BATS=[[b[0],b[1],b[2],0.,b[3]] for b in BAT];
for b in BATS:
    if any(k in b[0] for k in('tuyau_','rack')): b[1]=b[2]=0.
_DZ=os.path.dirname(os.path.abspath(__file__))+'/dalles_br.npz'
if os.path.exists(_DZ):
    _dz=np.load(_DZ)
    for b in BATS:
        if 'dalle_' in b[0]: b[1],b[2]=(float(q) for q in _dz['C_'+b[0][-1]])
        BZ[b[0]]=0. if 'dalle_' in b[0] or 'rails' in b[0] else BZ.get(b[0],0.)
def cale():
    "les z de refait, dans BATS"
    for b in BATS: b[3]=BZ[b[0]]
SAPINS=['sapin_n1', 'sapin_n3', 'sapin_n2']
def suite(P,N_,ok,ouv=(),l=6.02,tous=0,pose_=None):
    """a wall in one piece along P: every straight side is filled end to end; ouv: sides with a way through (side, fraction); tous: a way every n pieces"""
    out=[];k=0
    for c,(a,b) in enumerate(zip(P,P[1:])):
        L_=math.dist(a,b)
        if L_<2.6: continue
        t=((b[0]-a[0])/L_,(b[1]-a[1])/L_);g=math.degrees(math.atan2(t[1],t[0]));trou=[f for s_,f in ouv if s_==c];n=max(1,int((L_-3.2*len(trou))//l) if trou else math.ceil((L_-.4)/l));pas=l if trou else (L_-l)/max(1,n-1) if n>1 else 0;X=[l/2+i*pas for i in range(n)] if n>1 or trou else [L_/2]
        for f in trou: X=[x+(L_-n*l)/len(trou) if x>f*L_ else x for x in X]
        for x in X:
            k+=1;u,v=a[0]+t[0]*x,a[1]+t[1]*x
            if tous and k%tous==0: continue
            if ok(u,v,g): out.append([N_[k%len(N_)],round(u,2),round(v,2),None,round(g,1)])
    return out
def pas_regulier(P,l):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(d[-1]//l);return [(float(np.interp(i*l,d,P[:,0])),float(np.interp(i*l,d,P[:,1]))) for i in range(n+1)]
def tour_rue(G):
    for r in G['routes']:
        P=np.array([L(*p[:2]) for p in (r['pts'] if isinstance(r,dict) else r)])
        if np.hypot(P[:,0],P[:,1]).min()>105 or len(P)<3 or (P[:,0]<-60).sum()<4 or (P[:,1]>-30).sum()<4: continue
        P=P[(abs(P[:,0])<140)&(abs(P[:,1])<112)]
        if len(P)>12: return P if P[0][1]>P[-1][1] else P[::-1]
def droit(P,e):
    t=np.gradient(P,axis=0);t/=np.hypot(*t.T)[:,None];n=np.stack([-t[:,1],t[:,0]],1);c=np.sign(((np.array([0.,10.])-P)*n).sum(1));return P+n*(e*c)[:,None]
def drues(u,v): return min(PB.seg(u,v,a,b) for l,_ in PB.RUES for a,b in zip(l,l[1:]))
PONT_=lambda u,v:-43<u<-20 and -58<v<-33
def murs(G,C,ok):
    """walls that are walls: the enclosure along the road, the bund round the tanks, the scrapyard"""
    lib=lambda q:(lambda u,v,g:ok(u,v,q) and drues(u,v)>4.4);out=suite(pas_regulier(droit(tour_rue(G),7.3),6.02),['br_mur_brique'],lambda u,v,g:lib(1.2)(u,v,g) and not PONT_(u,v) and all(math.hypot(u-a,v-b)>7.4 for a,b,_ in PB.PORTAILS),tous=7)
    for a,b,g in PB.PORTAILS: c,s=math.cos(math.radians(g)),math.sin(math.radians(g));out+=[['br_mur_brique',round(a+k*7.9*c,2),round(b+k*7.9*s,2),None,g] for k in(-1,1)]
    B=PB.BACS;bac=['br_bac','br_bac_b'];lb=lib(1.3)
    out+=suite(B['A'][:3],bac,lb,((1,.3),))+suite([(64.3,-2.6),(64.3,33.5)],bac,lb,((0,.16),(0,.86)))+suite([(22,30),(22,2)],bac,lb,((0,.62),))+suite([(64.3,19),(50,30),(22,30)],bac,lb,((1,.5),))+suite([(64.3,33.5),(90,33.5),(90,1.5)],bac,lb,((0,.4),(1,.7)))+suite([(64.3,5.5),(90,5.5)],bac,lb,((0,.7),))+suite([(90,1.5),(103.8,1.5),(103.8,-19.5),(124.5,-19.5),(124.5,2),(107,18.5),(90,18.5)],bac,lb,((1,.3),(2,.6),(4,.5)))
    out+=suite([(12,75.4),(40.5,75.4),(41.5,84)],['br_mur','br_mur','br_mur_c'],lib(1.),((0,.42),))+suite([(12,75.4),(3.6,79),(3.6,99)],['br_mur','br_mur_c'],lib(1.),((1,.5),))
    out+=suite([(-90,98.4),(26,98.4)],['br_mur_brique'],lib(1.),tous=6)+suite([(90,37.8),(121,27),(130,8),(128.6,-14),(125.4,-37),(121.5,-60),(118.5,-84)],['br_mur_brique'],lib(1.),tous=6)
    out+=suite([(-20,-9),(-19,-36)],['br_mur_brique'],lib(1.),((0,.5),))+suite([(26,-58),(36,-61),(56,-61)],['br_mur','br_mur_c'],lib(1.),((1,.6),))
    return out
def barrages(G):
    """the road round the place: half barriers, left then right; a car weaves between them (5 m left, one every 15 m)"""
    P=tour_rue(G);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];out=[];M_=[('tf_conteneur_bleu',88,3.0),('br_camion',62,3.1),('tf_conteneur_creme',94,3.0),('br_tubes',90,2.9),('br_camion_b',118,3.1),('tf_conteneur_orange',86,3.0),('br_cuve_couchee',90,3.2)];k=0
    for s in np.arange(9.,d[-1]-6,14.5):
        c=np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);e=np.array([np.interp(s+1,d,P[:,0]),np.interp(s+1,d,P[:,1])])-c;e/=np.hypot(*e);n=np.array([-e[1],e[0]])*(1 if k%2 else -1);m,a,q=M_[k%len(M_)];u,v=c+n*q
        if PONT_(c[0],c[1]) or drues(u,v)<4.6: k+=1;continue
        out.append([m,round(float(u),2),round(float(v),2),None,round(math.degrees(math.atan2(e[1],e[0]))+a,1)]);k+=1
    return out
def rideaux(G,dans):
    "screens of fir trees across the grass strip on the far side of the road"
    P=tour_rue(G);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];out=[];q=np.random.default_rng(4)
    for i,s in enumerate(np.arange(3.,d[-1],9.)):
        c=np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);e=np.array([np.interp(s+1,d,P[:,0]),np.interp(s+1,d,P[:,1])])-c;e/=np.hypot(*e);n=np.array([-e[1],e[0]]);n=n if n@(np.array([0.,10.])-c)<0 else -n
        for k,w in enumerate((6.4,8.7,11.,13.3)):
            u,v=c+n*(w+q.uniform(-.4,.4))+e*q.uniform(-1.3,1.3)
            if dans(u,v) and not PONT_(u,v): out.append([SAPINS[(i+k)%len(SAPINS)],round(float(u),2),round(float(v),2),None,float(q.integers(0,360))])
    return out
# ensembles que verifie_br peut ajouter lui-meme, d'un bloc de 12 m, toujours d'equerre avec le batiment voisin : [nom, x, y, tour]
_b2=lambda a,b=None:[(a,-3.01,0,0),(b or a,3.01,0,0)]
ENS=[_b2('br_tuyaux_bas'),_b2('tf_conteneur_creme','tf_conteneur_vert')+[('br_palettes',0,2.6,0)],_b2('br_mur_brique')+[('br_cuve_v',-2.2,2.3,0),('br_cuve_v',1.8,2.3,0)],[('br_camion',0,0,0)],_b2('br_bac','br_bac_b')+[('br_cuve_couchee',0,2.2,0)],[('br_tubes',-3.2,0,0),('br_tubes',3.2,0,0)],_b2('br_mur','br_mur_c')+[('br_transfo',1.5,2.2,0)],_b2('tf_conteneur_bleu_traversant','tf_conteneur_orange'),_b2('br_tuyaux_bas'),[('br_soute',0,0,0),('br_silo',6.6,0,0)],_b2('br_mur_brique')+[('br_palettes',2.,-1.7,0)],[('br_camion_b',0,0,0)],[('br_carcasses',-3.,0,90),('br_carcasses_b',3.,0,90)]]
# coffres : piece, x, y dans son repere, hauteur au-dessus de son sol
COF_=[('halle',-16.,10.6,4.6),('halle',18.,-3.,.1),('halle',-2.,4.,.1),('bureaux',8.6,-4.6,3.6),('bureaux',-6.4,-4.4,7.),('bureaux',0.,-1.,10.4),('chaufferie',5.6,-.6,4.4),('chaufferie',-5.,-4.4,8.7),('quai',.6,.3,1.15),('cuve_3',3.4,4.6,.12),('cuve_4',-1.4,-2.2,12.6),('tour',-3.4,-1.4,12.7),('tour',2.6,3.,25.3),('pompes',4.8,2.2,.15),('pompes',-1.,-3.,4.1),('bassin',-5.,4.,-2.2)]
def local(n,x,y,z): b=next(b for b in BATS if b[0].endswith('br_'+n));g=math.radians(b[4]);return (b[1]+x*math.cos(g)-y*math.sin(g),b[2]+x*math.sin(g)+y*math.cos(g),b[3]+z)
