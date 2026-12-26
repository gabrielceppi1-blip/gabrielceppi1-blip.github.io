import sys,json,math
D='/tmp/claude-0/s/676820219990/scratchpad/v27/plan/';sys.path[:0]=[D+'outils',D+'outils/lib']
import numpy as np
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,map_coordinates
from scipy.interpolate import RBFInterpolator
from shapely.geometry import Polygon,LineString,Point,box
from shapely import affinity,contains_xy
from shapely.ops import unary_union
from donnees import *
from quartiers import Q,LIEUX,NEUF
CAT=json.load(open(D+'outils/catalogue.json'))
CAT.update({'eglise_val_01':dict(b=[-9.2,-15.5,9.2,14.3],h=35),'chapelle_val_01':dict(b=[-5,-8,5,8],h=11)})
S=D.replace('v27/plan/','')
_i=json.load(open(S+'v26/maisons/inventaire_v26.json'));INV=_i['ensembles']
for k,m in _i['maisons'].items():
    t=m['taille'];CAT[k]=dict(b=[t[0],t[1],t[3],t[4]],h=t[5])
X0,Y0,X1,Y1=-640,-600,640,600          # grille de 1 m
W,H_=X1-X0+1,Y1-Y0+1
gx,gy=np.meshgrid(np.arange(X0,X1+1),np.arange(Y0,Y1+1))   # ligne 0 = sud
def spline(P,ferme=False,pas=2.0):
    """courbe qui passe par les points (Catmull-Rom centripete), puis pas egal"""
    P=np.array(P,float)
    Q_=np.vstack([P[-1],P,P[0],P[1]]) if ferme else np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    o=[]
    for i in range(1,len(Q_)-2):
        p0,p1,p2,p3=Q_[i-1:i+3];a=.5
        t0=0;t1=t0+max(np.hypot(*(p1-p0))**a,1e-6);t2=t1+np.hypot(*(p2-p1))**a;t3=t2+max(np.hypot(*(p3-p2))**a,1e-6)
        for t in np.linspace(t1,t2,24,endpoint=False):
            A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1;A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2;A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
            B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3
            o.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    o.append(Q_[-2]);o=np.array(o);s=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))];n=max(2,round(s[-1]/pas))
    u=np.linspace(0,s[-1],n+1);return np.c_[np.interp(u,s,o[:,0]),np.interp(u,s,o[:,1])]
def lire(z,P): P=np.atleast_2d(P);return map_coordinates(z,[P[:,1]-Y0,P[:,0]-X0],order=1,mode='nearest')
def masque(poly): return contains_xy(poly,gx,gy)
def tourne(x,y,t): t=math.radians(t);return x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t)
cote=Polygon(spline(COTE,True,4));terre=masque(cote)
# ---------- batiments
def ajout(L,n,x,y,z,t,lieu,**k):
    c=CAT.get(n) or (dict(b=NEUF[n][0],h=NEUF[n][1]) if n in NEUF else None)
    if not c: raise SystemExit('inconnu '+n)
    b=c['b'];p=affinity.translate(affinity.rotate(box(*b),t,origin=(0,0)),x,y)
    L.append(dict(n=n,x=round(x,2),y=round(y,2),z=round(z,2),tour=round(t%360,1),h=c['h'] or 1,poly=p,lieu=lieu,neuf=n in NEUF,**k))
BAT=[]
def groupe(n):
    if n in INV: return [(q['neuf'],q['x'],q['y'],q['tour']) for q in INV[n]]
    if n=='chateau': return [(k,0,0,0) for k in ('chateau_cour','chateau_sud','chateau_est','chateau_logis','chateau_ouest')]
    if n=='stade': return [(k,0,0,0) for k in ('stade_terrain','stade_sud','stade_nord','stade_ouest','stade_est','stade_parking')]
for q in Q+LIEUX:
    t0=q.get('tour',0);q['i0']=len(BAT)
    def pose(n,dx,dy,t,ens=None,sur=None):
        x,y=tourne(dx,dy,t0);x+=q['c'][0];y+=q['c'][1];g=groupe(n)
        if g:
            for (m,ax,ay,at) in g:
                u,v=tourne(ax,ay,t0+t);ajout(BAT,m,x+u,y+v,q['z']+(4.5 if n=='chateau' else 0),t0+t+at,q['id'],ens=f"{n}#{len(BAT)-len(BAT)}{dx}",mer=False)
        else: ajout(BAT,n,x,y,q['z'],t0+t,q['id'],ens=ens,mer=n in q.get('mer',()),sur=sur)
    for b in q['bat']: pose(*b)
    for (cx,cy,nx,ny) in q.get('conteneurs',()):
        for i in range(nx):
            for j in range(ny):
                if (i*7+j*3+cx)%6!=0: pose('conteneur_ind_'+'abc'[(i+j*2)%3],cx+(i-(nx-1)/2)*6.6,cy+(j-(ny-1)/2)*(4.2 if j%2 else 4.2),0)
    for sol,L in q.get('dedans',{}).items():
        s=[b for b in BAT[q['i0']:] if b['n']==sol][0]
        for (n,ax,ay,at) in L: ajout(BAT,n,s['x']+ax,s['y']+ay,q['z'],at,q['id'],ens=None,mer=False,sur=sol)
SOLS={'cour_acierie_ind','cour_camp_ind','cour_port_ind','cour_piste_ind','aire_a_sol','aire_b_sol','stade_terrain','stade_parking','stade_lignes','quai_ind_1','quai_ind_2','chateau_cour','parc_man_21'}|{f'cour_fer_2{i}' for i in range(1,7)}
# ---------- relief
A=np.array(ANCRES,float)
z=RBFInterpolator(A[:,:2],A[:,2],kernel='thin_plate_spline',smoothing=20)(np.c_[gx[::8,::8].ravel(),gy[::8,::8].ravel()]).reshape(gx[::8,::8].shape)
z=map_coordinates(z,[(gy-Y0)/8,(gx-X0)/8],order=3,mode='nearest');z=np.clip(z,2.5,60)
rng=np.random.default_rng(27)
bruit=sum(gf(rng.standard_normal(z.shape),s)*s*a for s,a in ((30,4.5),(13,1.6),(6,.45)));z+=bruit*1.6
for (n,x,y,h,a,b,t,g) in COLLINES:
    u,v=gx-x,gy-y;c,s=math.cos(math.radians(t)),math.sin(math.radians(t));r=np.sqrt(((u*c+v*s)/a)**2+((-u*s+v*c)/b)**2)
    if g=='raide':
        r=r*(1+.10*np.sin(np.arctan2(v,u)*5+x)+.05*np.sin(np.arctan2(v,u)*9));z+=h*(1/(1+np.exp((r-.62)*6.5)))
    else: z+=h*np.exp(-(r**2.3)*1.0)
def profil(P,z0,g,fixe=(),lisse=8):
    """hauteur le long d'une voie : pente limitee a g, passe par les points fixes (indice, z)"""
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];y=gf(z0,lisse,mode='nearest');M=np.abs(s[:,None]-s[None])*g
    for _ in range(1): y=((y[None]+M).min(1)+(y[None]-M).max(1))/2
    for (i,v) in fixe: pass
    if fixe:
        F=np.array([[i,v] for i,v in fixe]);k=F[:,0].astype(int);hi=(F[:,1][None]+M[:,k]).min(1);lo=(F[:,1][None]-M[:,k]).max(1);y=np.clip(y,np.minimum(lo,hi),np.maximum(lo,hi))
        y=np.where(lo>hi,(lo+hi)/2,y)
    return y
def bande(P,zp,demi,talus,z,garde=None,creux=None,rond=2.0):
    """le sol rejoint la voie : a plat sur demi, puis talus"""
    m=np.ones(z.shape,bool);ix=np.clip(np.round(P-[X0,Y0]).astype(int),0,[W-1,H_-1]);Z=np.zeros(z.shape);m[ix[:,1],ix[:,0]]=False;Z[ix[:,1],ix[:,0]]=zp
    d,(j,i)=edt(m,return_indices=True);v=Z[j,i];e=np.maximum(d-demi,0);k=np.clip(e/6,0,1);e=e*(.35+.65*k)*talus+np.maximum(d-demi-14,0)*2
    n=np.clip(z,v-e,v+e)
    if garde is not None: n=np.where(garde[j,i],z,n)
    return n
riv=spline([p[:2] for p in RIVIERE],pas=2);rs=np.array([p[2] for p in RIVIERE]);rp=np.array([p[:2] for p in RIVIERE])
k=[np.argmin(np.hypot(*(riv-p).T)) for p in rp];rz=np.interp(np.arange(len(riv)),k,rs)
LAC=[Polygon(spline(l['pts'],True,3)) for l in LACS];ILE=Polygon(spline(LACS[0]['ile'],True,2))
def plate(z,poly,h,talus=.42,marge=2):
    d=edt(~masque(poly.buffer(marge)));e=d*talus*np.clip(.3+d/12,0,1)+np.maximum(d-42,0)*2.5;return np.clip(z,h-e,h+e)
# lacs
def poselac(z):
    for l,P in zip(LACS,LAC):
        m=masque(P);d=edt(~m);di=edt(m)
        bas=np.where(d<16,l['z']+.35+np.minimum(d,16)*.03,-99);haut=l['z']+(.8+d*.42 if not l.get('gel') else 1+d*.6)
        z=np.where(m,np.minimum(z,l['z']-np.minimum(di*.28,3.2)),np.clip(z,bas,haut))
    m=masque(ILE);di=edt(m);dd=edt(~m);z=np.where(m,9+np.minimum(.25+di*.24,3.2),z);return np.where(masque(LAC[0])&~m,np.maximum(z,9-.3-dd*.4),z)
# rail
RP=spline(RAIL,True,2)
def eaux(P,m=6): # points au-dessus de l'eau courante
    R=LineString(riv).buffer(m);return contains_xy(R,P[:,0],P[:,1])
def franchit(P,zg,haut):
    """au passage de la riviere : on tend une corde d'une rive a l'autre, assez haute"""
    w=eaux(P,17);zg=zg.copy();fx=[]
    i=0
    while i<len(P):
        if w[i]:
            j=i
            while j+1<len(P) and w[j+1]: j+=1
            c=(i+j)//2;ni=np.argmin(np.hypot(*(riv-P[c]).T));zz=max(rz[ni]+haut,(zg[max(i-3,0)]+zg[min(j+3,len(P)-1)])/2);zg[i:j+1]=zz;fx+=[(c,zz),(i,zz),(j,zz)];i=j+1
        else: i+=1
    return zg,fx
zpads=z.copy()
PLATS=[]
for q in Q+LIEUX:
    B=[b for b in BAT[q['i0']:] if b['lieu']==q['id']]
    if q['id'] in('EAU-QUI-DORT',):
        for b in B:
            if not b['mer']: PLATS.append((b['poly'],None,.42))
        continue
    if q['id']=='LE BARRAGE': continue
    if q['id']=='TOURS':
        PLATS+=[(b['poly'],None,.7) for b in B];continue
    T=[b['poly'] for b in B if not(b['mer'] and b['n'] not in('quai_ind_1','quai_ind_2'))]
    if q['id']=='COUP-FRANC': u=unary_union([p.buffer(5) for p in T]).buffer(12).buffer(-14)
    elif q['id']=='NOIR-CORBEAU':
        PLATS.append((B[0]['poly'],q['z'],.6));PLATS.append((B[-1]['poly'],25.5,.42));continue
    elif q['id']=="L'ANTENNE": PLATS.append((T[0],None,.9));continue
    else: u=unary_union([p.buffer(9) for p in T]).buffer(8).buffer(-14)
    PLATS.append((u,q['z'],.42))
for (p,h,t) in PLATS:
    if h is not None: zpads=plate(zpads,p,h,t,0)
LAP=len(RP)
ferme=np.vstack([RP[:-1]]*3);zg=lire(zpads,RP[:-1]);zg,fx=franchit(RP[:-1],zg,6.5);n=len(zg)
gi=[np.argmin(np.hypot(RP[:-1,0]-x,RP[:-1,1]-y)) for _,x,y in GARES];fx=[f for f in fx]+[(gi[0],15.7)]
zz=np.r_[zg,zg,zg];FX=[(i+n*q,v) for i,v in fx for q in(0,1,2)]
RZ=profil(ferme,zz,.036,FX,14)[n:2*n]
RZ=gf(RZ,6,mode='wrap');RP=RP[:-1]
rail_sol=lire(z,RP);TUN=(lire(zpads,RP)-RZ>8.5);
# garde les tunnels de plus de 30 m
def troncons(m,P,mini=0,boucle=False):
    o=[];i=0;n=len(m)
    while i<n:
        if m[i]:
            j=i
            while j+1<n and m[j+1]: j+=1
            if (j-i)*2>=mini:o.append((i,j))
            i=j+1
        else:i+=1
    return o
tun=troncons(TUN,RP,24);TUN[:]=False
for i,j in tun: TUN[i:j+1]=True
PR=eaux(RP,13)
# routes
VOIES=[]
def relie(P,z0,g,deja):
    fx=[]
    for i in sorted(set([0,len(P)-1]+list(range(0,len(P),1)))):
        for v in deja:
            d=np.hypot(*(v['P']-P[i]).T);k=int(np.argmin(d))
            if d[k]<2.2: fx.append((i,v['z'][k]))
        d=np.hypot(*(RP-P[i]).T);k=int(np.argmin(d))
        if d[k]<2.6 and not TUN[k]: fx.append((i,RZ[k]))
    return profil(P,z0,g,fx,7)
for (n_,g,l,pts) in ROUTES+[(c,'chemin',l,p) for c,l,p in CHEMINS]:
    P=spline(pts,pas=2);z0=lire(zpads,P);z0,f=franchit(P,z0,4.5)
    if n_=='nord':
        w=np.hypot(P[:,0]-235,P[:,1]-300)<56;z0[w]=46.2;f=[(int(i),46.2) for i in np.where(np.hypot(P[:,0]-235,P[:,1]-300)<44)[0][::6]]
    v=dict(n=n_,g=g,l=l,P=P)
    deja=VOIES;fxs=f
    pf=relie(P,z0,{'gare_vertige':.15,'sieste':.32}.get(n_,.10 if g!='chemin' else .24),deja)
    if f:
        M=[(i,vv) for i,vv in f]
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        lo=np.max([vv-.10*np.abs(s-s[i]) for i,vv in M],0);hi=np.min([vv+.10*np.abs(s-s[i]) for i,vv in M],0);pf=np.clip(pf,np.minimum(lo,hi),np.maximum(lo,hi))
    v['z']=pf;v['pont']=eaux(P,12) if n_!='nord' else np.hypot(P[:,0]-235,P[:,1]-300)<46
    VOIES.append(v)
# assemblage : collines -> plats -> voies -> eau -> plats durs -> cote
for v in VOIES:
    if v['g']=='chemin': z=bande(v['P'],v['z'],v['l']/2+.6,.6,z,v and None)
z=gf(z,1.5)
for (p,h,t) in PLATS:
    if h is None: h=float(np.median(z[masque(p)]))
    z=plate(z,p,h,t,1.5)
z=poselac(z)
def avec_garde(P,zp,demi,t,z,g):
    m=np.zeros(z.shape,bool);ix=np.round(P-[X0,Y0]).astype(int);m[ix[g,1],ix[g,0]]=True;return bande(P,zp,demi,t,z,m)
for v in VOIES:
    if v['g']!='chemin': z=avec_garde(v['P'],v['z'],v['l']/2+1.6,.6,z,v['pont'])
z=avec_garde(RP,RZ-.35,3.2,.7,z,TUN|PR)
# riviere, avec la gorge raide sous le barrage
m=np.ones(z.shape,bool);ix=np.round(riv-[X0,Y0]).astype(int);Z=np.zeros(z.shape);Z[ix[:,1],ix[:,0]]=rz;m[ix[:,1],ix[:,0]]=False
d,(j,i)=edt(m,return_indices=True);wz=Z[j,i];raide=np.clip((gy-215)/45,0,1);pente=.5+raide*.95
lit=np.where(d<5.5,wz-1.5+np.maximum(d-3,0)*.35,wz+.2+(d-5.5)*pente+np.maximum(d-45,0)*1.5)
barr=affinity.translate(affinity.rotate(box(-46,-24,46,2),-23,origin=(0,0)),235,300)
z=np.where((gy<306),np.minimum(z,lit),z)
aval=affinity.translate(affinity.rotate(box(-13,-40,13,-6),-23,origin=(0,0)),235,300);z=np.where(masque(aval),np.minimum(z,13),z)
for v in VOIES: pass
z=poselac(z)
for (p,h,t) in PLATS:
    if h is not None: z=np.where(masque(p.buffer(-.5)),np.where(np.abs(z-h)<6,h,z),z)
# cote
d=edt(terre);dq=edt(~terre)
quai=unary_union([b['poly'] for b in BAT if b['n'].startswith('quai_ind')]).buffer(1);
falaise=np.clip(np.exp(-((gx+545)/70)**2-((gy-170)/110)**2)*1.6+np.exp(-((gx-545)/80)**2-((gy-400)/170)**2)*1.4+np.exp(-((gx+240)/120)**2-((gy-490)/50)**2)*.7,0,1)
pl=.18+.12*np.sin(gx/37)*np.sin(gy/41)+falaise*1.6
z=np.where(terre,np.minimum(z,.35+d*pl+np.clip(d-22,0,None)**1.35*.12),z)
port=masque(box(350,-476,566,-420));z=np.where(port&terre,np.maximum(z,3),z)
z=np.where(terre,np.maximum(z,.2) ,-np.minimum(.4+dq*.16,14))
z=np.where(masque(LineString(riv).buffer(5.5)),np.minimum(z,lit),z)
# derniere passe : aucun batiment en porte-a-faux pres de la cote, tours a plat
libre_=~masque(unary_union([LineString(v['P']).buffer(v['l']/2+1.5) for v in VOIES if v['g']!='chemin']+[LineString(RP[i:i+2]).buffer(3.4) for i in range(len(RP)-1) if not TUN[i]]+[LineString(riv).buffer(7)]))
for (p,h,t) in PLATS:
    if p.is_empty: continue
    if h is None:
        d_=edt(~masque(p.buffer(1.2)));h=float(np.median(z[d_==0]));e=d_*.72+np.maximum(d_-20,0)*2.5;z=np.where(libre_&terre,np.clip(z,h-e,h+e),z)
    else:
        d_=edt(~masque(p));z=np.where(libre_&terre&(d_<30),np.maximum(z,h-d_*(1.7 if h==25.5 else .78)),z)
if __name__=='__main__':
    np.save(D+'outils/z.npy',z.astype('f4'))
    print('terre',round(cote.area),'m2 ; rapport a 868x868 :',round(cote.area/868**2,3),'boite',[round(v) for v in cote.bounds])
    s=len(RP)*2;print('rail m',s,'z',RZ.min().round(1),RZ.max().round(1),'pente max',np.abs(np.diff(RZ)/2).max().round(3),'tunnels',[(tuple(RP[i].round()),(j-i)*2) for i,j in tun])
    print('sommets',[(c[0],round(float(lire(z,[(c[1],c[2])])[0]),1)) for c in COLLINES])
    print('batiments',len(BAT),'a faire',sorted({b['n'] for b in BAT if b['neuf']}).__len__())
