"""finir3.py : matieres du sol, arbres, rochers, abris, coffres -> pret/m2_sol.bin.gz, pret/m2_carte.json, travail/pose.json (voir FORMAT.md)"""
from plan3 import *;from relief3 import lit,s01,HAUT,X,Y
import gzip,time;from lieux3 import A as MOT,PETITS,TAS
from scipy import ndimage as nd
T=ICI+'../travail/';P=ICI+'../pret/';BAS=-16.;t0=time.time();f4=lambda n:np.fromfile(T+n,'<f4').reshape(N,N)
H=f4('H1.f32');TON=f4('ton.f32');ROU=f4('route.f32');M0=np.fromfile(T+'masque.u8','u1').reshape(N,N,4);Z=dict(np.load(T+'champs.npz'));MOU,Q,dr,nivr,e,dv,da,co,mo=(Z[k] for k in('MOU','Q','dr','nivr','e','dv','da','co','mo'))
b=lambda l,g:bruit(X/l,Y/l,g).astype('f4')
# le quai du port : un bord droit, la terre s'arrete net derriere le mur de beton
_u,_v=NOM['PORT-ROUILLE'].loc(X,Y);_q=_v+NOM['PORT-ROUILLE'].b+6;_m=np.abs(_u)<131;H=np.where(_m&(_q>-2)&(_q<4),NOM['PORT-ROUILLE'].z,H);H=np.where(_m&(_q<=-2)&(_q>-16),np.minimum(H,-6.5),H).astype('f4');del _u,_v,_q,_m
# ---------- gues : la riviere remonte sur un lit de galets, de l'eau aux chevilles ----------
RV=np.array(RIVIERE);PO=np.array([q[:2] for r_ in json.load(open(T+'voies.json')) if r_['genre']!='rail' for q in r_['pts']]);GUES=[]
for k in range(30,len(RV)-24):
    x,y,z=RV[k]
    if mo[min(N-1,int(R-y)),min(N-1,int(x+R))]<20 or np.hypot(PO[:,0]-x,PO[:,1]-y).min()<48 or any(math.hypot(x-a,y-c)<230 for a,c,_ in GUES): continue
    i,j=int(R-y),int(x+R)
    if max(H[i-24:i+25,j-24:j+25].max()-z,0)>13: continue
    GUES.append((x,y,z));d=np.hypot(X[i-40:i+41,j-40:j+41]-x,Y[i-40:i+41,j-40:j+41]-y);h_=H[i-40:i+41,j-40:j+41];w=s01(13,6,d+(bruit(X[i-40:i+41,j-40:j+41]/5,Y[i-40:i+41,j-40:j+41]/5,71)-.5)*5);t_=z-.32+.24*bruit(X[i-40:i+41,j-40:j+41]/2.2,Y[i-40:i+41,j-40:j+41]/2.2,72);h_[:]=np.where(h_<t_,h_*(1-w)+t_*w,h_);dr_=dr[i-40:i+41,j-40:j+41];h_[:]=np.where(h_>z+.5,h_*(1-.75*s01(22,8,d))+(z+.5+.16*np.maximum(dr_-8,0))*.75*s01(22,8,d),h_)
print('gues',len(GUES))
# ---------- petits lieux : buttes et fosses, puis un sol plat sous chaque grande chose ----------
DIM=json.load(open(T+'dims.json'));COL=['bleu','creme','orange','vert'];rl=np.random.default_rng(19);POSE=[]
def nomme(m,g):
    n=MOT.get(m,m)
    return 'tf_conteneur_'+COL[int(g.integers(4))]+n[4:] if n[:4]=='cont' else n
def demi(n): q=DIM.get(n);return ((q[3]-q[0])/2,(q[4]-q[1])/2) if q else (2.1,.9) if n[:4]=='auto' else (.9,.9)
def rect(x,y,t,a,b_,f,m=5.):
    k=int(math.hypot(a,b_)+m+2);i,j=int(R-y),int(x+R);sl=(slice(max(0,i-k),i+k+1),slice(max(0,j-k),j+k+1));c,s=math.cos(math.radians(t)),math.sin(math.radians(t));u=(X[sl]-x)*c+(Y[sl]-y)*s;v=-(X[sl]-x)*s+(Y[sl]-y)*c;H[sl]=f(H[sl],u,v,np.hypot(np.maximum(np.abs(u)-a,0),np.maximum(np.abs(v)-b_,0)),dv[sl])
def aplat(x,y,t,a,b_):
    def f(h,u,v,d,q): z=h[d<=.5].mean();w=s01(2.6,.3,d)*s01(1.2,3.,q);return h*(1-w)+z*w
    rect(x,y,t,a,b_,f)
for nom,txt in PETITS.items():
    l=NOM[nom];L_=[]
    for e_ in txt.split(';'):
        q=e_.split();v=list(map(float,q[1:]))
        if q[0]=='B':
            x,y=l.monde(v[0],v[1]);n_=v[2];rect(x,y,l.tour+v[5],v[3],v[4],lambda h,uu,vv,d,qv:h+n_*s01(1.25,.45,np.hypot(uu/v[3],vv/v[4])*(1+.3*(bruit(uu/5,vv/5,int(l.k))-.5)))*s01(1.5,5,qv),8.)
        elif q[0][:2]=='W:':
            n=nomme(q[0][2:],rl);p=2*demi(n)[0]+.05;d=math.hypot(v[2]-v[0],v[3]-v[1]);k=max(1,round(d/p));t=math.degrees(math.atan2(v[3]-v[1],v[2]-v[0]))
            for i_ in range(k):
                if i_==int(v[4])%max(k,1) and k>2 and v[4]<9: continue
                f_=(i_+.5)/k;L_.append((n,v[0]+(v[2]-v[0])*f_+rl.normal(0,.07),v[1]+(v[3]-v[1])*f_+rl.normal(0,.07),t+rl.normal(0,1.6)))
        else: L_.append((nomme(q[0],rl),v[0],v[1],v[2]+rl.normal(0,3)))
    for n,u,v,t in L_:
        x,y=l.monde(u,v);i,j=int(R-y),int(x+R);a_,b2_=demi(n)
        if dv[i,j]<min(a_,b2_)+.9 or da[i,j]<max(a_,b2_)+3.4 or e[i,j]<2 or H[i,j]<.5: continue
        if n[:3]!='roc' and a_>1.2: aplat(x,y,t+l.tour,a_,b2_)
        POSE.append((n,x,y,(t+l.tour)%360,max(a_,b2_)))
print('petits lieux :',len(POSE),'choses')
# le conteneur du bord de riviere, les rives
HL=nd.gaussian_filter(H,.8);gy_,gx_=np.gradient(HL);p=np.hypot(gx_,gy_);cr6=nd.uniform_filter(H,13)-H;cr3=nd.gaussian_filter(H,3.2)-H;voie=TON>=0;dedans=s01(3,-9,MOU)
# ---------- matieres en taches de 2 a 6 m, bords flous ----------
n1,n2,n3,n4=b(3.1,201),b(6.2,202),b(31,203),b(88,204)
PET=(np.array([l.petit for l in LIEUX])[np.maximum(Q,0)]&(Q>=0))*s01(46,20,MOU);terre=s01(.63,.80,-.13*PET+.20*n1+.40*n2+.33*n3+.10*n4+.17*s01(6,.6,dv)+.09*s01(12,-6,MOU)+.26*s01(.42,.80,p)-.02);grav=s01(.67,.80,-.09*s01(12,45,dv)*s01(8,20,e)-.05*PET+.26*b(2.3,211)+.40*b(4.6,212)+.34*b(37,213)+.12*s01(5,1,dv)+.62*s01(6.5,1,e+(b(3.2,215)-.5)*5)*(co>0)+.22*s01(11,4,da)*(np.abs(p)<.5))*(dr>0);roc=np.maximum(s01(1.0,1.42,p+(b(5.5,221)-.5)*.42),s01(66,104,H+(n3-.5)*30)*s01(.50,.95,p+(n2-.5)*.4)*.9);sable=np.maximum(s01(26,8,co+(b(14,231)-.5)*18+(b(5,232)-.5)*7)*s01(7.5,3.5,H),s01(-1,-6,e)*.6)*s01(1.1,.6,p);neige=s01(122,158,H+(n3-.5)*46+(n2-.5)*12)*s01(1.5,.9,p)
haute=np.maximum.reduce([PET*s01(.44,.60,b(10,247)),s01(.6,1.8,dv)*s01(8,4,dv)*s01(.40,.56,b(8,241)),s01(-3,2,MOU)*s01(10,5,MOU)*s01(.40,.58,b(9,242)),s01(.10,.30,cr3)*s01(.32,.5,b(7,243)),s01(.52,.66,.5*b(12,244)+.5*b(45,245))*.95,s01(.4,1.6,e)*s01(9,4.5,e)*s01(.42,.55,b(11,246))]).astype('f4')
# dalles et cours des lieux : une matiere par lieu, trouee d'herbe et de terre, jamais un carre
SOLS={'VERTIGE':(.62,.86),'PORT-ROUILLE':(.62,.9),'TÔLE-FROIDE':(.9,.85),'BRAISE-NOIRE':(.62,.8),'GARE-MINUIT':(.33,.75),'HAUTE-TENSION':(.62,.62),'BÉTON-FRAIS':(.33,.35),'PLEIN-PHARE':(.9,.82),'BONNE-AFFAIRE':(.05,.84),'CENT-MARCHES':(.05,.84),'GARDE-À-VOUS':(.62,.55),'SANG-FROID':(.62,.6),'DERNIER-RANG':(.2,.5),'GRAND-FRISSON':(.33,.45),'COUP-FRANC':(.33,.4),'FORT-SILENCE':(.05,.72),'VENT-DEBOUT':(.62,.3),'CLAIR-ALLÉE':(.2,.3),'MORTE-LUNE':(.33,.32),'PIERRE-FENDUE':(.33,.5),'MARÉE-BASSE':(.2,.25),"BOTTE-D'OR":(.33,.14),'BOIS-DEBOUT':(.33,.18)}
PLEINS=();ch=(.44*b(19,251)+.32*b(8,252)+.24*b(3.4,253));dalle=np.zeros((N,N),'f4');ton=np.full((N,N),128/255.,'f4')
for q,l in enumerate(LIEUX):
    t_,c=SOLS.get(l.nom,(.33,.22));m=int(max(l.a,l.b)*1.3+16);a_=slice(max(0,int(R-l.y)-m),int(R-l.y)+m);b_=slice(max(0,int(l.x+R)-m),int(l.x+R)+m);k=(Q[a_,b_]==q)&(MOU[a_,b_]<3)
    if not k.any(): continue
    s=np.quantile(ch[a_,b_][k],c*(.95 if l.nom in PLEINS else .62 if l.nom=='TÔLE-FROIDE' or l.petit else .30));w=s01(s+.035,s-.035,ch[a_,b_]+.10*s01(-16,-1,MOU[a_,b_]))
    if l.nom=='VENT-DEBOUT': u,v=l.loc(X[a_,b_],Y[a_,b_]);w=np.maximum(w,s01(14.5,12.5,np.abs(v+21)+(b(4,254)[a_,b_]-.5)*2.4)*s01(136,130,np.abs(u)))
    w=w*k*s01(3,-3,MOU[a_,b_]);dalle[a_,b_]=np.maximum(dalle[a_,b_],w);ton[a_,b_]=np.where(k,t_,ton[a_,b_])
dalle*=(co>2)&(e>1);dur=np.maximum(dalle,voie)
herbe=(.40*(1-.93*terre)+.60*haute*(1-.6*terre))*(1-roc)*(1-sable)*(1-.9*neige)*(1-.85*grav)*(1-dur)*(H>.5)*(e>.5);herbe=np.where((co<6),0,herbe)
print('matieres',round(time.time()-t0),'s',{n:round(float(v[(co>4)&(mo>0)].mean()),2) for n,v in dict(terre=terre,gravier=grav,roche=roc,sable=sable,dalle=dalle,herbe_haute=(herbe>.55),herbe_rase=(herbe>.15)&(herbe<=.55)).items()},flush=True)
# ---------- arbres : bouquets de 3 a 6, 5 a 15 m entre eux ----------
r=np.random.default_rng(77);INST={};GR={};TR=[]
def ij(x,y): return min(N-1,max(0,int(round(R-y)))),min(N-1,max(0,int(round(x+R))))
def pres(x,y,m,G=GR,c=16.):
    a,b2=int(x//c),int(y//c);k=int(m//c)+1
    return any((x-q[0])**2+(y-q[1])**2<m*m for i in range(a-k,a+k+1) for j in range(b2-k,b2+k+1) for q in G.get((i,j),()))
def met(x,y,G=GR,c=16.,*r_): G.setdefault((int(x//c),int(y//c)),[]).append((x,y)+r_)
_nat=json.load(open(P+'m2_nature.json'))['assets'];HR={n:max(q['mn'][2]+q['sz'][2] for q in _nat[n]['parts']['near'])-min(q['mn'][2] for q in _nat[n]['parts']['near']) for n in('rocher_0','rocher_1','rocher_2','rocher_3')};BR_={n:min(q['mn'][2] for q in _nat[n]['parts']['near']) for n in HR};print('rochers, hauteur du modele',{n:round(v,2) for n,v in HR.items()})
def roche(n,x,y,t,a=.55,b_=1.2): h=r.uniform(a,b_);s=h/HR[n];z=min(float(lit(H,x+u,y+v)) for u,v in((0,0),(.5,0),(-.5,0),(0,.5),(0,-.5)));INST.setdefault(n,[]).append([round(x,2),round(y,2),round(z-BR_[n]*s-h/3,2),round(t%360),round(s,3),0])
def pose(n,x,y,t,s=1,dz=0.,k=0): i,j=ij(x,y);INST.setdefault(n,[]).append([round(x,2),round(y,2),round(float(lit(H,x,y))+dz,2),round(t%360),round(s,2),k])
ESPECES=dict(sapins=['sapin_n2','sapin_n1','sapin_n2','sapin_n3'],pins=['sapin_pin','sapin_n1'],eau=['arbre_peuplier'],feuillus=[['arbre_bouleau'],['arbre_hetre'],['arbre_erable'],['arbre_chene']])   # noms a changer ici quand arbres3 est pret
for n,x,y,t,q in POSE: met(x,y);met(x+q*.5,y);met(x-q*.5,y)
den=s01(.30,.62,b(130,301))*(.62+.38*s01(30,90,MOU))+s01(210,40,mo)*.75;CE={}
ok=(MOU>7)&(dv>5)&((da>8))&(e>5)&(co>17)&(p<.8)&(H<128)&(H>2.2)&(TON<0)
for _ in range(112000):
    x,y=r.uniform(-1255,1255,2);i,j=ij(x,y)
    if not ok[i,j] or r.random()>.35+.65*min(1,den[i,j]): continue
    if pres(x,y,13+30*(1-min(1.,den[i,j]))+r.uniform(0,9),CE,64.): continue
    met(x,y,CE,64.);u=r.random();n=int(r.integers(3,9)) if u<.88 else 1;v=r.random();eau_=e[i,j]<34;sp=ESPECES['sapins'] if v<.40+.2*(mo[i,j]<150) else ESPECES['pins'] if v<.62 else ESPECES['eau'] if eau_ and v<.85 else ESPECES['feuillus'][int(r.integers(4))]
    X0=[(x,y)]
    for k in range(n*6):
        if len(X0)>n: break
        a,d=r.uniform(0,6.28),r.uniform(5.,12);q=X0[int(r.integers(len(X0)))];x1,y1=q[0]+d*math.cos(a),q[1]+d*math.sin(a);i,j=ij(x1,y1)
        if abs(x1)>1262 or abs(y1)>1262 or not ok[i,j] or pres(x1,y1,5.2): continue
        X0.append((x1,y1));met(x1,y1);n_=sp[int(r.integers(len(sp)))];s=r.uniform(.86,1.22)*(1.0 if 'n3' not in n_ else 1.1);pose(n_,x1,y1,r.uniform(0,360),s,-.10-.35*float(p[i,j]));TR.append((x1,y1,(5 if n_[0]=='s' else 6.5)*s))
        if len(X0)-1>=n: break
print('arbres',len(TR),flush=True)
# ---------- rochers, buissons, souches ----------
AB=[]
okr=(MOU>4)&(dv>3)&(da>6)&(e>1.5)&(co>9)&(H<150)&(TON<0);ro=s01(.35,.8,p)*.7+s01(.62,.75,b(26,311))*.5
def seme(n,noms,s0,s1,cond,poids,ecart,dz=0.,abri=0):
    c=0
    for _ in range(n*14):
        x,y=r.uniform(-1200,1200,2);i,j=ij(x,y)
        if not cond[i,j] or r.random()>poids[i,j] or pres(x,y,ecart): continue
        s=r.uniform(s0,s1);n_=noms[int(r.integers(len(noms)))];(roche(n_,x,y,r.uniform(0,360)) if n_[:3]=='roc' else pose(n_,x,y,r.uniform(0,360),s,-dz*s-.5*float(p[i,j])*s));met(x,y);c+=1
        if abri: AB.append((x,y,abri*s))
        if c>=n: break
    return c
c1=seme(1700,['rocher_2','rocher_3'],.55,1.35,okr&(p<1.1),ro,4.5,.25,0);c2=seme(1100,['rocher_0','rocher_1'],.6,1.5,okr,np.minimum(1,ro+.12),3.2,.08);bu=np.minimum(1,.12+.5*haute+.4*s01(.05,.25,cr3));c3=seme(1900,['buisson_0','buisson_1','buisson_3','buisson_0'],.8,1.7,okr&(p<.8)&(H<110),bu,2.6);c4=seme(420,['buisson_or','buisson_roux'],.55,.95,okr&(p<.7)&(H<110),bu,4.2);c5=seme(150,['souche_1'],.8,1.3,okr&(p<.5)&(H<110),np.full((N,N),.5),4.)
riv=s01(.2,1.2,e)*s01(6,3,e);c6=seme(520,['rocher_0','rocher_1','rocher_0'],.45,1.25,(e>.2)&(e<6)&(co>6)&(mo>-20)&(dv>3),riv,2.2,.15)
for x,y,z in GUES:
    for q_ in range(16): a=r.uniform(0,6.28);d=r.uniform(2,11);roche('rocher_'+str(int(r.integers(2))),x+d*math.cos(a),y+d*math.sin(a),r.uniform(0,360),.3,.7)
pt=PET*s01(-26,-12,MOU);c7=seme(1100,['buisson_0','buisson_1','buisson_3','buisson_or','buisson_roux'],.8,1.5,(PET>.15)&(dv>2.5)&(da>6)&(TON<0)&(co>8)&(p<.8),np.maximum(PET,.2),2.3);c8=seme(620,['rocher_0','rocher_1','rocher_2'],.5,1.,(PET>.15)&(dv>2.5)&(da>6)&(TON<0)&(co>8),np.maximum(PET,.2),2.4);print('autour des petits lieux : buissons',c7,'cailloux',c8);print('rochers',c1,c2,'buissons',c3,c4,'souches',c5,flush=True)
# ---------- abris : partout, jamais plus de 13 m dehors, 10 m dans un lieu ----------
C2=2;n2_=N//C2+1;abri=np.zeros((n2_,n2_),bool);bosse=(H-nd.gaussian_filter(H,7))>1.15;abri|=bosse[::C2,::C2][:n2_,:n2_]
def marque(x,y,d=.9): i,j=int(round((R-y)/C2)),int(round((x+R)/C2));k=max(0,int(d//C2));abri[max(0,i-k):i+k+1,max(0,j-k):j+k+1]=True
for x,y,_ in TR: marque(x,y)
for x,y,d in AB: marque(x,y,d)
V=RAIL
for a in range(0,len(RAIL),4):    # les piliers du train
    x,y,z=RAIL[a]
    if z-lit(H,x,y)>4: marque(x,y)
g2=lambda a:a[::C2,::C2][:n2_,:n2_];jou=g2((co>5)&(mo>-20)&(e>1.5)&(p<.95)&(H>.6));libre=g2((dv>2.4)&(da>5.2)&(e>2.6)&(co>8)&(TON<0)&(p<.62));MO2=g2(MOU);GEN=np.array([l.genre=='S' for l in LIEUX])
mod={n:json.load(open(T+'ancienne_carte.json'))['inst'][n][0][4:] for n in('auto2_citadine_epave','auto2_berline_epave')}
def depose(n,x,y,t,q=None):
    a,b_=demi(n);c,s=math.cos(math.radians(t)),math.sin(math.radians(t));h=[lit(H,x+u*c-v*s,y+u*s+v*c) for u,v in((-a,-b_),(a,-b_),(a,b_),(-a,b_),(0,0))];ec=max(h)-min(h);lim=.42 if max(a,b_)<1.6 else .75 if n[:7]!='bf_tas_' else 1.6
    if n[:3]=='roc': roche(n,x,y,t,.8,1.2);marque(x,y,.6);return 1
    if n[:3]=='bui' or n[:3]=='sou': pose(n,x,y,t,r.uniform(.85,1.25),-.08);return 1
    if q is None and ec>lim: return 0
    INST.setdefault(n,[]).append([round(x,2),round(y,2),round(min(h)+.3*ec-(.05 if n[:6]=='bf_tas' or 'grav' in n else 0),2),round(t%360,1)]+(mod.get(n) or []));marque(x,y,max(a,b_)*.8);return 1
for n,x,y,t,q in POSE: depose(n,x,y,t,1)
def tas(nom,x,y):
    t=r.uniform(0,360);m=1 if r.random()<.5 else -1;f=0;c,s=math.cos(math.radians(t)),math.sin(math.radians(t));L=TAS[nom][3].split(';');g=r.uniform(.92,1.22)
    if L[0][0]=='H':   # une butte d'herbe : l'abri naturel
        _,h_,a_,b_=L[0].split();h_,a_,b_=float(h_)*r.uniform(.9,1.25),float(a_)*g,float(b_)*g;i,j=ij(x,y)
        if dv[i,j]<9 or da[i,j]<11 or e[i,j]<9 or co[i,j]<14 or pres(x,y,6.5): return 0
        rect(x,y,t,a_,b_,lambda h,uu,vv,d,qv:h+h_*s01(1.5,.35,np.hypot(uu/a_,vv/b_)*(1+.3*(bruit(uu/2.5+x,vv/2.5)-.5))),3.);met(x,y);marque(x,y,a_*.8);f=1;L=L[1:]
    for k,e_ in enumerate(L):
        if f and k==0: k=1
        q=e_.split();u,v,a=map(float,q[1:]);u,v=u*g+r.normal(0,.22),v*m*g+r.normal(0,.22);n=nomme(q[0],r);a_,b_=demi(n);x1,y1=x+u*c-v*s,y+u*s+v*c;i,j=ij(x1,y1);d=max(a_,b_)
        if k and r.random()<.16: continue
        if dv[i,j]<min(d,2.4)+1. or da[i,j]<d+3.6 or e[i,j]<2.6 or co[i,j]<7 or pres(x1,y1,min(d,b_+.5)+(.9 if k==0 else .1)): 
            if k==0: return 0
            continue
        if depose(n,x1,y1,t+a*m+r.normal(0,5)): met(x1,y1);f+=1
        elif k==0: return 0
    return f
nb=nt=0;NT=list(TAS);GT={}
for passe,(seuil,zone) in enumerate(((14.,jou&(MO2>2)),(11.,jou&(MO2<=2)))):
    for tour in range(16):
        D_=nd.distance_transform_edt(~abri)*C2;k=zone&libre&(D_>seuil*.93);I=np.argwhere(k&(nd.maximum_filter(np.where(k,D_,0),7)==D_))
        if not len(I) or (zone&(D_>seuil)).sum()<200: break
        r.shuffle(I);f=0
        for i,j in I[:1500]:
            x,y=j*C2-R+r.uniform(-1.6,1.6),R-i*C2+r.uniform(-1.6,1.6);i1,j1=ij(x,y)
            if pres(x,y,6.): continue
            # la nature loin de tout, les epaves pres des routes, le chantier pres des lieux ; jamais deux tas pareils a moins de 85 m
            w=np.array([1.5*s01(14,40,dv[i1,j1])*s01(12,45,MOU[i1,j1])+.15,s01(34,8,dv[i1,j1])+.05,s01(60,10,MOU[i1,j1])*(1.3 if passe else .8)+.05]);po=np.array([float(np.dot(w,TAS[n][:3])) for n in NT]);vus={q[2] for q in [q for a in range(-2,3) for c in range(-2,3) for q in GT.get((int(x//48)+a,int(y//48)+c),())] if math.hypot(q[0]-x,q[1]-y)<85};po=po*np.array([n not in vus for n in NT])
            if po.sum()<=0: po=po+1.
            po/=po.sum()
            for _ in range(5):
                n=NT[int(r.choice(len(NT),p=po))];q=tas(n,x,y)
                if q: f+=q;nt+=1;met(x,y,GT,48.,n);break
        nb+=f
        if f<12: break
print('tas',nt)
D_=nd.distance_transform_edt(~abri)*C2;deh=jou&(MO2>2);ded=jou&(MO2<=2);print('abris',nb,'objets ; dehors : moyenne %.1f m, plus de 15 m : %.1f %% ; dans les lieux : moyenne %.1f m, plus de 10 m : %.1f %%'%(D_[deh].mean(),100*(D_[deh]>15).mean(),D_[ded].mean(),100*(D_[ded]>10).mean()),flush=True)
# ---------- sous les arbres, puis le fichier du sol ----------
OMB=np.zeros((N,N),'f4');BOI=np.zeros((N,N),'f4')
for x,y,q in TR:
    i,j=ij(x,y);m=int(q)+1;a=slice(max(0,i-m),i+m+1);b_=slice(max(0,j-m),j+m+1);d=np.hypot(X[a,b_]-x,Y[a,b_]-y);OMB[a,b_]=np.minimum(255,OMB[a,b_]+150*np.clip(1-d/q,0,1));BOI[a,b_]=np.maximum(BOI[a,b_],s01(q*1.15,q*.3,d))
herbe=np.maximum(herbe,.9*s01(.55,.95,BOI)*(b(6,321)>.45)*(1-roc)*(1-dur)*(co>8));q8=lambda a:np.clip(np.round(a*255/11)*11+(a>.985)*2,0,255).astype('u1')
SO=[q8(np.maximum(terre*(1-dur),M0[...,0]/255.*np.where(voie,.75,.4)*np.where(dv<2,1,0))),q8(sable*np.where(roc>.5,.4,1)),q8(roc),q8(np.where(voie,TON,np.where(dalle>.02,ton,128/255.)))]
OM=[q8(np.clip(1-np.maximum(0,cr6)*.07,.74,1)),q8(BOI*.62*(H>1)),q8(neige),q8(np.maximum(voie,dalle))];MA=[q8(herbe),q8(np.clip(cr6*2.6,0,1)),(OMB//11*11).astype('u1'),q8(np.maximum(np.where(voie,0,ROU),grav*.9*(1-dur)))]
h=np.clip(np.round((H-BAS)/(HAUT-BAS)*65535/3)*3,0,65535).astype('i8');d=np.diff(h,axis=1,prepend=0)&65535
with open(P+'m2_sol.bin.gz','wb') as f: f.write(gzip.compress(b''.join(a.tobytes() for a in [(d&255).astype('u1'),(d>>8).astype('u1')]+SO+OM+MA),7))
print('m2_sol %.1f Mo'%(os.path.getsize(P+'m2_sol.bin.gz')/1e6),flush=True)
# ---------- coffres, shops, helicos, vehicules, panneaux ----------
CO=[];SH=[];HE=[];VE=[];PA=[];pl=nd.maximum_filter(H,9)-nd.minimum_filter(H,9)
def place(l,rayon,haut,ec,n,d0=2.,essais=2600,m=-7):
    O=[]
    for _ in range(essais):
        x,y=l.x+r.uniform(-1,1)*l.a*1.1,l.y+r.uniform(-1,1)*l.a*1.1;i,j=ij(x,y)
        if MOU[i,j]>m or Q[i,j]!=LIEUX.index(l) or dv[i,j]<d0 or da[i,j]<7 or pl[i,j]>haut or pres(x,y,rayon) or any(math.hypot(x-a,y-c)<ec for a,c in O): continue
        O.append((x,y))
        if len(O)>=n: break
    return O
for n in('VENT-DEBOUT','COUDE-À-COUDE'):
    l=NOM[n];o=place(l,8.5,1.1,1,1,9.,9000,-10) or place(l,7.,2.,1,1,8.,9000,-9);[HE.append([round(x,1),round(y,1)]) or met(x,y) for x,y in o]
for n in('VERTIGE','PORT-ROUILLE','GARE-MINUIT','FORT-SILENCE','COUP-FRANC','TÔLE-FROIDE','CLAIR-ALLÉE','HAUTE-TENSION','GARDE-À-VOUS'):
    for x,y in place(NOM[n],3.4,.9,1,1,4.,5000,-10): SH.append([round(x,2),round(y,2),round(lit(H,x,y),3),int(r.integers(0,360))]);met(x,y)
for l in LIEUX:
    for x,y in place(l,1.5,1.2,20 if not l.petit else 14,6 if not l.petit else 2,3.,3000,-5 if l.petit else -8): CO.append([round(x,2),round(y,2),round(lit(H,x,y),3),int(r.integers(0,360)),l.nom]);met(x,y)
k=0
for rt in ROUTES:
    q=np.array(rt['pts'])
    if rt['nom'][:7]=='entree_':
        l=LIEUX[int(rt['nom'].split('_')[1])];a,b2=q[min(len(q)-2,len(q)//2)],q[min(len(q)-1,len(q)//2+1)];v=(b2-a)/(np.hypot(*(b2-a))+1e-6);x,y=a+np.array([-v[1],v[0]])*(rt['largeur']/2+1.5);PA.append([l.nom,round(float(x),2),round(float(y),2),round(lit(H,x,y),3),round(math.degrees(math.atan2(v[1],v[0]))+90)%360])
        if rt['nom'].endswith('_1') and (not l.petit or k%3==0): a=q[1];w=q[min(3,len(q)-1)]-q[1];w=w/(np.hypot(*w)+1e-6);x,y=a+np.array([-w[1],w[0]])*(rt['largeur']/2-1.2);VE.append(['quad' if k%2 else 'pickup',round(float(x),2),round(float(y),2),round(math.degrees(math.atan2(w[1],w[0]))+90)])
        k+=1
VE+=[['helico',x,y,0] for x,y in HE]
C=dict(N=N,R=R,bas=BAS,haut=HAUT,inst=INST,etages=[],bat=[],lacs=[],riviere=RIVIERE,tranchees=json.load(open(T+'couv.json')),champs=[],panneaux=PA,coffres=CO,planchers=[],dessous=[],soutiens=[],nature31=1)
json.dump(C,open(P+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));json.dump(dict(helis=HE,shops=SH,vehicules=VE),open(T+'pose.json','w'));json.dump([(x,y) for x,y,_ in TR],open(T+'arbres.json','w'));json.dump({},open(P+'m2_loin.json','w'));open(P+'m2_loin.bin.gz','wb').write(gzip.compress(b'\0'*16));open(T+'BASE_NEUVE','w').write('1')
print('coffres',len(CO),'shops',len(SH),'helis',len(HE),'vehicules',len(VE),'panneaux',len(PA),'objets',sum(map(len,INST.values())),{n:len(v) for n,v in INST.items() if n[:2] in('tf','au')},round(time.time()-t0),'s')
