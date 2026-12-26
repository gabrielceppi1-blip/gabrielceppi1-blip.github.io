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
X0,Y0,X1,Y1=-770,-690,770,690          # grille de 1 m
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
rng=np.random.default_rng(27)
def cotier(P,amp):
    """courbe, puis petites irregularites : aucune cote lisse"""
    c=spline(P,True,3)[:-1];n=len(c);t=np.roll(c,-1,0)-np.roll(c,1,0);t/=np.maximum(np.hypot(*t.T),1e-6)[:,None];nr=np.c_[-t[:,1],t[:,0]]
    N=lambda s:gf(rng.standard_normal(n),s,mode='wrap')*math.sqrt(s)/.53
    b=amp*(18*(.62-np.abs(N(20)))+10*(.6-np.abs(N(8)))+3.4*N(3.6)+1.0*N(2))   # caps pointus, criques rondes
    q=np.min([np.hypot(c[:,0]-x,c[:,1]-y) for x,y in QUAIS],0);b*=np.clip((q-34)/40,0,1);return c+nr*b[:,None]
QUAIS=[(355,-209),(410,-189),(466,-202),(330,-222),(492,-214)]
grande=Polygon(cotier(COTE,1.0)).buffer(0);grande=max(getattr(grande,'geoms',[grande]),key=lambda g:g.area)
ILOT=[Polygon(cotier(p,.12)).buffer(0) for _,p in ILOTS]
cote=unary_union([grande]+ILOT);terre=masque(cote)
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
    if n=='trio_vertige': return [('immeuble_arcades',0,0,0),('immeuble_vollaire',32,0,0),('immeuble_belvedere',66,0,0)]
    if n=='stade': return [(k,0,0,0) for k in ('stade_terrain','stade_sud','stade_nord','stade_ouest','stade_est','stade_parking')]
RP=spline(RAIL,True,2)[:-1];riv=spline([p[:2] for p in RIVIERE],pas=2)
LAC=[Polygon(spline(l['pts'],True,3)) for l in LACS];ILE=Polygon(spline(LACS[0]['ile'],True,2))
VOIES=[dict(n=n,g=g,l=l,P=spline(p,pas=2)) for n,g,l,p in ROUTES]+[dict(n=n,g='chemin',l=l,P=spline(p,pas=2)) for n,l,p in CHEMINS]
VN={v['n']:v for v in VOIES}
RAILB=LineString(np.vstack([RP,RP[:1]])).buffer(3.6)
RUES=unary_union([LineString(v['P']).buffer(v['l']/2+(.9 if v['g']!='chemin' else .6)) for v in VOIES])
EAUX=unary_union([LineString(riv).buffer(9)]+LAC);INT=cote.buffer(-6)
BLOC=unary_union([RUES,RAILB,EAUX]);RATE=[]
SOLS={'cour_acierie_ind','cour_camp_ind','cour_port_ind','cour_piste_ind','aire_a_sol','aire_b_sol','stade_terrain','stade_parking','stade_lignes','quai_ind_1','quai_ind_2','chateau_cour','parc_man_21'}|{f'cour_fer_2{i}' for i in range(1,7)}
MER={'cargo_ind','navire_quai','grue_quai_ind','quai_ind_1','quai_ind_2','loge_ile','phare_pet','barrage_malrive','chalutier_ind_1','chalutier_ind_2','abri_peche'}
def boite(n):
    if n in CAT: return CAT[n]['b']
    if n in NEUF: return NEUF[n][0]
    raise SystemExit('inconnu '+n)
def met(q,n,x,y,t,**k):
    g=groupe(n);z_=q.get('z')
    if n not in MER and not k.get('sur') and not k.get('rue') and not n.startswith('conteneur'):
        U=[]
        for (m,ax,ay,at) in (g or [(n,0,0,0)]): u,v=tourne(ax,ay,t);U.append(affinity.translate(affinity.rotate(box(*boite(m)),t+at,origin=(0,0)),x+u,y+v))
        U=unary_union(U).buffer(1);voisin=[b['poly'] for b in BAT if b['poly'].distance(U)<60]
        for dx,dy in PASSE:
            w=affinity.translate(U,dx,dy)
            if not w.intersects(BLOC) and INT.contains(w) and not any(w.intersects(p) for p in voisin): break
        else: RATE.append((q['id'],'place',n))
        x+=dx;y+=dy
    for (m,ax,ay,at) in (g or [(n,0,0,0)]):
        u,v=tourne(ax,ay,t);b=boite(m);p=affinity.translate(affinity.rotate(box(*b),t+at,origin=(0,0)),x+u,y+v)
        h=(CAT.get(m) or {}).get('h') or (NEUF[m][1] if m in NEUF else 1)
        BAT.append(dict(n=m,x=round(x+u,2),y=round(y+v,2),z=(z_ or 0)+(4.5 if n=='chateau' else 0),tour=round((t+at)%360,1),h=h,poly=p,lieu=q['id'],neuf=m in NEUF,mer=m in MER,ens=f"{n}#{round(x)}" if g else None,**k))
PASSE=sorted([(a,b) for a in range(-44,45,2) for b in range(-44,45,2)],key=lambda t:t[0]**2+t[1]**2)
def ligne(q,rue,cote_,s0,s1,noms,ecart,recul):
    v=VN[rue];P=v['P'];s=s0;s1=min(s1,(len(P)-1)*2);T_=[b['poly'] for b in BAT if b['poly'].distance(LineString(P))<60]
    for n in noms:
        b=boite(n);mit=n.startswith(('mitoyenne','porche'));ok=False;s=max(s,s0)
        c0=s
        while c0<=s1:
            i=int(c0/2);f=c0/2-i;i=min(i,len(P)-2);p=P[i]+(P[i+1]-P[i])*f;a,e=P[max(i-3,0)],P[min(i+4,len(P)-1)];t=(e-a)/np.hypot(*(e-a));nr=np.array([-t[1],t[0]])*cote_
            w=p+nr*(v['l']/2+recul-b[1]);th=math.degrees(math.atan2(-nr[0],nr[1]));cx=-(b[0]+b[2])/2;w=w+np.array(tourne(cx,0,th))
            pol=affinity.translate(affinity.rotate(box(*b),th,origin=(0,0)),*w);test=pol.buffer(ecart/2 if ecart else -.03)
            if not any(test.intersects(k) for k in T_) and not pol.intersects(BLOC) and INT.contains(pol): ok=True;break
            c0+=.1 if mit else 1
        if not ok: RATE.append((q['id'],rue,n));continue
        met(q,n,float(w[0]),float(w[1]),th,rue=(rue,int(min(i,len(P)-1))));T_.append(pol.buffer(ecart/2 if ecart else -.01));s=c0+(.3 if mit else (b[2]-b[0])/3)
for q in Q+LIEUX:
    q.setdefault('g','lieu');q.setdefault('z',None)
    for (x0,y0,x1_,y1_,nav) in q.get('quais',()):
        ph=math.degrees(math.atan2(y1_-y0,x1_-x0));T0=ph-90;m=np.array([(x0+x1_)/2,(y0+y1_)/2]);ld=np.array(tourne(0,1,ph));al=np.array(tourne(1,0,ph))
        met(q,'quai_ind_1',*(m+ld*12.4),T0)
        if nav: met(q,nav,*(m-ld*(12.2 if nav=='navire_quai' else 11.4)),T0)
        for u in ((-12,14) if nav else (0,)): met(q,'grue_quai_ind',*(m+ld*10+al*u),T0)
        for j in range(5):
            for i in range(7):
                if (i*7+j*3+int(x0))%5!=0 and not (i==3):
                    w=m+al*(i-3)*6.7+ld*(30+j*4.3+(4 if j>2 else 0));b_=boite('conteneur_ind_a');pol=affinity.translate(affinity.rotate(box(*b_),ph,origin=(0,0)),*w)
                    if not pol.intersects(BLOC) and not any(pol.intersects(k['poly']) for k in BAT if k['lieu']==q['id']): met(q,'conteneur_ind_'+'abc'[(i+j*2)%3],*w,ph)
for q in Q+LIEUX:
    for o in q['ops']:
        if o[0]=='b': u,v=tourne(o[2],o[3],q['tour']);met(q,o[1],q['c'][0]+u,q['c'][1]+v,q['tour']+o[4])
        elif o[0]=='w': met(q,o[1],o[2],o[3],o[4])
    for sol,L in q.get('dedans',{}).items():
        s_=[b for b in BAT if b['n']==sol and b['lieu']==q['id']][0]
        for (n,ax,ay,at) in L: u,v=tourne(ax,ay,s_['tour']);met(q,n,s_['x']+u,s_['y']+v,s_['tour']+at,sur=sol)
for q in Q+LIEUX:
    for o in q['ops']:
        if o[0]=='r': ligne(q,*o[1:])
# ---------- relief
A=np.array(ANCRES,float)
z=RBFInterpolator(A[:,:2],A[:,2],kernel='thin_plate_spline',smoothing=60)(np.c_[gx[::10,::10].ravel(),gy[::10,::10].ravel()]).reshape(gx[::10,::10].shape)
z=map_coordinates(z,[(gy-Y0)/10,(gx-X0)/10],order=3,mode='nearest');z=np.clip(z,3,64)
rng=np.random.default_rng(27)
def bru(s): a=gf(rng.standard_normal((z.shape[0]//4+2,z.shape[1]//4+2)),s/4);a/=a.std();return map_coordinates(a,[(gy-Y0)/4,(gx-X0)/4],order=1,mode='nearest')
z+=bru(34)*2.6+bru(15)*1.0+bru(7)*.35
bh=1+.22*bru(26)
def proche(P,val):
    """distance a une ligne et valeur au point le plus proche"""
    m=np.ones(z.shape,bool);ix=np.clip(np.round(P-[X0,Y0]).astype(int),0,[W-1,H_-1]);m[ix[:,1],ix[:,0]]=False
    d,(j,i)=edt(m,return_indices=True);o=[]
    for v in val: Z=np.zeros(z.shape);Z[ix[:,1],ix[:,0]]=v;o.append(Z[j,i])
    return d,o
for (n,L) in CRETES:
    L=np.array(L,float);P=spline(L[:,:2],pas=1);k=[np.argmin(np.hypot(*(P-p[:2]).T)) for p in L];t=np.arange(len(P));hh=gf(np.interp(t,k,L[:,2]),12,mode='nearest');ww=gf(np.interp(t,k,L[:,3]),12,mode='nearest')
    d,(hv,wv)=proche(P,(hh,ww));hv=gf(hv,7);z+=.94*hv*np.exp(-(d/(wv*1.22*bh))**2)*(1+.08*bru(12))
for (x,y,rx,ry,t,h0) in CREUX:
    u,v=gx-x,gy-y;c,s_=math.cos(math.radians(t)),math.sin(math.radians(t));r=np.sqrt(((u*c+v*s_)/rx)**2+((-u*s_+v*c)/ry)**2);k=1/(1+np.exp((r-1.22)*5));z=z*(1-k)+(h0+np.clip(r,0,1)**2*2.2)*k
for (n,x,y,h,a,b,t,g) in PICS:
    u,v=gx-x,gy-y;c,s_=math.cos(math.radians(t)),math.sin(math.radians(t));r=np.sqrt(((u*c+v*s_)/a)**2+((-u*s_+v*c)/b)**2);r=r*(1+.13*np.sin(np.arctan2(v,u)*5+x)+.06*np.sin(np.arctan2(v,u)*11));z+=h*(1/(1+np.exp((r-.66)*6.5)))
def profil(P,z0,g,fixe=(),lisse=8):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];y=gf(z0,lisse,mode='nearest');M=np.abs(s[:,None]-s[None])*g;y=((y[None]+M).min(1)+(y[None]-M).max(1))/2
    if len(fixe):
        F=np.array([[i,v] for i,v in fixe]);k=F[:,0].astype(int);hi=(F[:,1][None]+M[:,k]).min(1);lo=(F[:,1][None]-M[:,k]).max(1);y=np.clip(y,np.minimum(lo,hi),np.maximum(lo,hi));y=np.where(lo>hi,(lo+hi)/2,y)
    return y
def bande(P,zp,demi,talus,z,garde=None):
    m=np.ones(z.shape,bool);ix=np.clip(np.round(P-[X0,Y0]).astype(int),0,[W-1,H_-1]);Z=np.zeros(z.shape);G=np.zeros(z.shape,bool);m[ix[:,1],ix[:,0]]=False;Z[ix[:,1],ix[:,0]]=zp
    if garde is not None: G[ix[garde,1],ix[garde,0]]=True
    x0,y0=ix.min(0)-90;x1,y1=ix.max(0)+90;w=(slice(max(y0,0),y1),slice(max(x0,0),x1))
    d,(j,i)=edt(m[w],return_indices=True);v=Z[w][j,i];e=np.maximum(d-demi,0);k=np.clip(e/6,0,1);e=e*(.35+.65*k)*talus+np.maximum(d-demi-34,0)*2
    zz=z[w];n=np.clip(zz,v-e,v+e);n=np.where(G[w][j,i]|(d>80),zz,n);z=z.copy();z[w]=n;return z
rs=np.array([p[2] for p in RIVIERE]);rp=np.array([p[:2] for p in RIVIERE]);k=[np.argmin(np.hypot(*(riv-p).T)) for p in rp];rz=np.interp(np.arange(len(riv)),k,rs)
def plate(z,poly,h,talus=.45,marge=0,seul=None):
    x0,y0,x1,y1=[int(v) for v in poly.bounds];w=(slice(max(y0-70-Y0,0),y1+70-Y0),slice(max(x0-70-X0,0),x1+70-X0));d=edt(~contains_xy(poly.buffer(marge),gx[w],gy[w]));zz=z[w]
    if h is None: h=float(np.median(zz[d==0]))
    e=d*talus*np.clip(.3+d/12,0,1)+np.maximum(d-34,0)*2.5;n=np.clip(zz,h-e,h+e)
    if seul is not None: n=np.where(seul[w],n,zz)
    z=z.copy();z[w]=n;return z
def poselac(z):
    for l,P in zip(LACS,LAC):
        m=masque(P);d=edt(~m);di=edt(m);bas=np.where(d<16,l['z']+.35+np.minimum(d,16)*.03,-99);haut=l['z']+(.8+d*.42 if not l.get('gel') else 1+d*.6)+np.maximum(d-40,0)*2
        z=np.where(m,np.minimum(z,l['z']-np.minimum(di*.28,3.2)),np.clip(z,bas,haut))
    m=masque(ILE);di=edt(m);dd=edt(~m);z=np.where(m,9+np.minimum(.25+di*.24,3.2),z);return np.where(masque(LAC[0])&~m,np.maximum(z,9-.3-dd*.4),z)
_d,(_rz,)=proche(riv,(rz,));RIVD=_d
def creuse(z):
    raide=np.clip((gy-196)/40,0,1);pente=.5+raide*.95;lit=np.where(_d<5.5,_rz-1.5+np.maximum(_d-3,0)*.35,_rz+.2+(_d-5.5)*pente+np.maximum(_d-45,0)*1.5);return np.where(gy<297,np.minimum(z,lit),z),lit
# mer
dT=edt(terre);dM=edt(~terre)
fal=np.zeros(z.shape)
for x,y,r,k in FALAISES: fal=np.maximum(fal,k*np.exp(-((gx-x)**2+(gy-y)**2)/r**2))
fal=np.clip(fal+.25*np.clip(bru(30),0,2)*(np.hypot(gx,gy)>420),0,1.8)
def rivage(z):
    pl=.15+.05*bruR+fal*(1+.25*bruR);z=np.where(terre,np.minimum(z,.35+dT*pl+np.clip(dT-20,0,None)**1.35*(.13+.16*np.clip((gx+gy-420)/160,0,1))),z);z=np.where(terre,np.maximum(z,.25),-np.minimum(.4+dM*.16,15));return z
bruR=bru(16)
QUAI=unary_union([b['poly'] for b in BAT if b['n'].startswith('quai_ind')])
z=rivage(z);z,_=creuse(z)
# plats des ensembles d'un seul tenant
PLATS=[]
for q in Q+LIEUX:
    B=[b for b in BAT if b['lieu']==q['id']]
    if q['id']=='NOIR-CORBEAU':
        PLATS+=[([b for b in B if b['n']=='chateau_cour'][0]['poly'],q['z'],.8),(B[[b['n'] for b in B].index('cimetiere')]['poly'],None,.5)];continue
    if q.get('z') is not None: T=[b for b in B if (not b['mer'] or b['n'].startswith('quai')) and not b.get('rue')];PLATS.append((unary_union([b['poly'].buffer(9) for b in T]).buffer(9).buffer(-15),q['z'],.5));continue
    for e in {b['ens'] for b in B if b['ens']}: PLATS.append((unary_union([b['poly'] for b in B if b['ens']==e]).buffer(4).buffer(-2),None,.45))
for (p,h,t) in PLATS: z=plate(z,p,h,t)
zpads=z.copy()
# ---------- voies en hauteur
NIVEAU=np.where(~terre,0.,np.where(RIVD<9,_rz,-99.));
for l,P in zip(LACS,LAC): NIVEAU=np.where(masque(P)&~masque(ILE),l['z'],NIVEAU)
VIDE=(~terre)|(RIVD<16)
for P in LAC: VIDE|=masque(P)
VIDE|=(dT<4)&(z<2.4)
def franchit(P,zg,haut,pente):
    ix=np.round(P-[X0,Y0]).astype(int);w=VIDE[ix[:,1],ix[:,0]];nv=NIVEAU[ix[:,1],ix[:,0]];zg=zg.copy();fx=[];i=0
    while i<len(P):
        if w[i]:
            j=i
            while j+1<len(P) and w[j+1:j+5].any(): j+=1
            a,b=max(i-3,0),min(j+3,len(P)-1);bas=max(nv[i:j+1].max(),0)+haut;za,zb=zg[a],zg[b];arc=np.interp(np.arange(i,j+1),[a,b] if b>a else [a,a+1],[za,zb]);val=np.maximum(arc,bas);zg[i:j+1]=val;fx+=[(int((i+j)//2),float(val[len(val)//2]))]
            if j-i>4: fx+=[(i,float(val[0])),(j,float(val[-1]))]
            i=j+1
        else:i+=1
    return zg,fx,w
zg,fx,PR=franchit(RP,lire(zpads,RP),6.6,.04);n=len(RP);_sol=gf(lire(zpads,RP),10,mode='wrap')
for x,y,dz in [(g[1],g[2],0) for g in GARES if 'Plage' not in g[0]]+[(-420,226,-4.5),(-334,322,-6),(572,82,3),(-456,114,-11),(270,66,-3)]:
    i=int(np.hypot(RP[:,0]-x,RP[:,1]-y).argmin())
    if not PR[i]: fx.append((i,float(_sol[i])+dz))
zz3=np.r_[zg,zg,zg];FX=[(i+n*q,v) for i,v in fx for q in(0,1,2)];RZ=profil(np.vstack([RP]*3),zz3,.045,FX,16)[n:2*n];RZ=gf(RZ,6,mode='wrap')
def troncons(m,P,mini=0):
    o=[];i=0;n=len(m)
    while i<n:
        if m[i]:
            j=i
            while j+1<n and m[j+1]: j+=1
            if (j-i)*2>=mini:o.append((i,j))
            i=j+1
        else:i+=1
    return o
DZ=lire(zpads,RP)-RZ;t=DZ>8.2;TUN=np.zeros(n,bool)
for i,j in troncons(t,RP,20): TUN[i:j+1]=True
VIA=(DZ<-5.2);
for i,j in troncons(VIA|PR,RP,6): PR[i:j+1]=True
PR&=~TUN
def relie(P,z0,g,deja,f):
    fx=list(f)
    for i in range(len(P)):
        for v in deja:
            d=np.hypot(*(v['P']-P[i]).T);k=int(np.argmin(d))
            if d[k]<2.2: fx.append((i,v['z'][k]))
        d=np.hypot(*(RP-P[i]).T);k=int(np.argmin(d))
        if d[k]<2.6: fx.append((i,RZ[k] if not TUN[k] else max(float(z0[i]),RZ[k]+8.4)))
    return profil(P,z0,g,fx,7)
PENTE={'neige':.13,'col':.13,'barrage':.12,'rue_haute':.16,'rue_basse':.14,'phare':.3}
SEG={}
for a_,v in enumerate(VOIES):
    P=v['P'];z0,f,w=franchit(P,lire(zpads,P),{'phare':2.6}.get(v['n'],5.2 if v['g']!='chemin' else 2.6),0)
    if v['n']=='barrage':
        dd=np.hypot(P[:,0]-170,P[:,1]-292);z0[dd<56]=56.2;f=[(int(i),56.2) for i in np.where(dd<44)[0][::6]]+[q_ for q_ in f if dd[q_[0]]>60];w=(dd<46)|(w&(dd>60))
    v['z']=relie(P,z0,PENTE.get(v['n'],.10 if v['g']!='chemin' else .26),VOIES[:a_],f);v['pont']=w
zpic=z.copy()
for v in VOIES:
    if v['g']=='chemin': z=bande(v['P'],v['z'],v['l']/2+.6,.6,z,v['pont'])
for p_ in PICS: k_=np.clip((1.45-np.hypot(gx-p_[1],gy-p_[2])/p_[4])*4,0,1);z=z*(1-k_)+np.maximum(z,zpic)*k_
z=gf(z,1.4)
for (p,h,t) in PLATS: z=plate(z,p,h,t)
z=poselac(z)
for v in VOIES:
    if v['g']!='chemin': z=bande(v['P'],v['z'],v['l']/2+1.6,.6,z,v['pont'])
z=bande(RP,RZ-.35,3.2,.7,z,TUN|PR)
z,lit=creuse(z);av=affinity.translate(affinity.rotate(box(-13,-40,13,-6),-11,origin=(0,0)),170,292);z=np.where(masque(av),np.minimum(z,23),z)
z=poselac(z);z=rivage(z)
# ---------- chaque batiment sur son sol
gele=masque(unary_union([LineString(v['P']).buffer(v['l']/2+1.2) for v in VOIES if v['g']!='chemin']+[LineString(np.vstack([RP,RP[:1]])[i:i+2]).buffer(3.2) for i in range(n) if not TUN[i]]+[LineString(riv).buffer(7)]))
bon=terre&~gele
# talus trop raides adoucis partout, sauf falaises voulues, gorge et pitons
dur=(fal>.38)|((gy>186)&(RIVD<62)&(gx<260))|masque(BAT[[b['n'] for b in BAT].index('chateau_cour')]['poly'].buffer(30))
for p_ in PICS: dur|=((gx-p_[1])**2+(gy-p_[2])**2<(p_[4]*1.75)**2)
zd=z.copy();doux=terre&~dur
for _ in range(46):
    for dj,di,l_ in((0,1,.8),(0,-1,.8),(1,0,.8),(-1,0,.8),(1,1,1.13),(-1,-1,1.13),(1,-1,1.13),(-1,1,1.13)): zd=np.where(doux,np.minimum(zd,np.roll(zd,(dj,di),(0,1))+l_),zd)
z=np.where(gele,z,zd)
for (p,h,t) in PLATS:
    if h is not None: z=plate(z,p,h,.78,0,bon)
z=np.where(masque(QUAI.buffer(2))&terre,3,z)
for b in BAT:
    if b['ens'] and b['n'] not in SOLS or b.get('sur'): continue
    if b['mer']: 
        if b['n'] in('loge_ile','phare_pet','abri_peche'): b['z']=round(float(lire(z,[(b['x'],b['y'])])[0]),2)
        elif b['n']=='barrage_malrive': b['z']=56.2
        continue
    q=next(q for q in Q+LIEUX if q['id']==b['lieu'])
    if b['n'].startswith('chateau'): continue
    if b.get('rue'): v=VN[b['rue'][0]];h=float(v['z'][b['rue'][1]])+.12
    elif q.get('z') is not None and b['n'] not in('cimetiere','maison_ron_24'): h=q['z']
    else: h=None
    if h is None: h=float(np.median(z[masque(b['poly'])]))
    b['z']=round(h,2);z=plate(z,b['poly'],h,.8,.8,bon)
for b in BAT:
    if b['ens'] and b['n'] not in SOLS and not b['n'].startswith('chateau'):
        s_=[k for k in BAT if k['ens']==b['ens'] and k['lieu']==b['lieu'] and k['n'] in SOLS];b['z']=s_[0]['z'] if s_ else b['z']
    if b.get('sur'): b['z']=[k for k in BAT if k['n']==b['sur'] and k['lieu']==b['lieu']][0]['z']
z=np.where(terre,z,-np.minimum(.4+dM*.16,15))
# derniere main : sous chaque batiment, exactement plat
for b in BAT:
    if b['mer'] or b['n'].startswith('chateau') or b.get('sur') or b['ens'] and b['n'] not in SOLS: continue
    m=masque(b['poly'].buffer(.7))&terre&~gele;z[m]=b['z']
for (p,h,t) in PLATS:
    if h is None: hh=[b['z'] for b in BAT if b['n'] in SOLS and b['ens'] and p.contains(b['poly'].centroid)];h=hh[0] if hh else None
    if h is not None: z[masque(p)&terre&~gele]=h
pads=gele|masque(unary_union([b['poly'].buffer(.8) for b in BAT if not b['mer']]))
zr=np.where(pads&terre,z,-99.)
for _ in range(24):
    for dj,di,l_ in((0,1,.79),(0,-1,.79),(1,0,.79),(-1,0,.79),(1,1,1.11),(-1,-1,1.11),(1,-1,1.11),(-1,1,1.11)): zr=np.maximum(zr,np.roll(zr,(dj,di),(0,1))-l_)
z=np.where(doux&(RIVD>10)&(dT>3)&~pads,np.maximum(z,zr),z)
COLLINES=[(k[0],*max(((float(lire(z,[(x+u,y+v_)])[0]),x+u,y+v_) for x,y,h,w in k[1] for u in range(-16,17,4) for v_ in range(-16,17,4)))[1:],0,40,40,0,'douce') for k in CRETES if k[0]!='Le Massif']+[(p[0],p[1],p[2],p[3],p[4],p[5],p[6],'raide') for p in PICS]
if __name__=='__main__':
    print('aire',round(cote.area/868**2,3),'rate',RATE);print('rail',len(RP)*2,RZ.min().round(1),RZ.max().round(1),(np.abs(np.diff(RZ)).max()/2).round(3),'tunnels',[(tuple(RP[i].round()),(j-i)*2) for i,j in troncons(TUN,RP)],'viaducs',[(tuple(RP[i].round()),(j-i)*2) for i,j in troncons(PR,RP)])
    print([(c[0],round(c[1]),round(c[2]),round(float(lire(z,[(c[1],c[2])])[0]))) for c in COLLINES]);print({v['n']:(round(float(np.abs(np.diff(v['z'])).max()/2*100)),len(troncons(v['pont'],v['P']))) for v in VOIES})
