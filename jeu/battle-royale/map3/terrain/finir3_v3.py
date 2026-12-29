"""finir3.py : matieres du sol, arbres, rochers, abris, coffres -> pret/m2_sol.bin.gz, pret/m2_carte.json, travail/pose.json (voir FORMAT.md)"""
from plan3 import *;from relief3 import lit,s01,HAUT,X,Y
import gzip,time
from scipy import ndimage as nd
T=ICI+'../travail/';P=ICI+'../pret/';BAS=-16.;t0=time.time();f4=lambda n:np.fromfile(T+n,'<f4').reshape(N,N)
H=f4('H1.f32');TON=f4('ton.f32');ROU=f4('route.f32');M0=np.fromfile(T+'masque.u8','u1').reshape(N,N,4);Z=dict(np.load(T+'champs.npz'));MOU,Q,dr,nivr,e,dv,da,co,mo=(Z[k] for k in('MOU','Q','dr','nivr','e','dv','da','co','mo'))
b=lambda l,g:bruit(X/l,Y/l,g).astype('f4');HL=nd.gaussian_filter(H,.8);gy_,gx_=np.gradient(HL);p=np.hypot(gx_,gy_);cr6=nd.uniform_filter(H,13)-H;cr3=nd.gaussian_filter(H,3.2)-H;voie=TON>=0;dedans=s01(3,-9,MOU)
# ---------- matieres en taches de 2 a 6 m, bords flous ----------
n1,n2,n3,n4=b(3.1,201),b(6.2,202),b(31,203),b(88,204)
terre=s01(.545,.70,.20*n1+.40*n2+.33*n3+.10*n4+.17*s01(6,.6,dv)+.09*s01(12,-6,MOU)+.42*s01(.30,.62,p)-.02);grav=s01(.60,.73,.26*b(2.3,211)+.40*b(4.6,212)+.34*b(37,213)+.12*s01(5,1,dv)+.22*s01(6,0,e)*(co>0)+.22*s01(11,4,da)*(np.abs(p)<.5))*(dr>0);roc=s01(.70,1.02,p+(b(5.5,221)-.5)*.34);sable=np.maximum(s01(26,8,co+(b(14,231)-.5)*18+(b(5,232)-.5)*7)*s01(7.5,3.5,H),s01(-1,-6,e)*.6)*s01(1.1,.6,p);neige=s01(122,158,H+(n3-.5)*46+(n2-.5)*12)*s01(1.5,.9,p)
haute=np.maximum.reduce([s01(.6,1.8,dv)*s01(8,4,dv)*s01(.40,.56,b(8,241)),s01(-3,2,MOU)*s01(10,5,MOU)*s01(.40,.58,b(9,242)),s01(.10,.30,cr3)*s01(.32,.5,b(7,243)),s01(.60,.72,.5*b(12,244)+.5*b(45,245))*.9]).astype('f4')
# dalles et cours des lieux : une matiere par lieu, trouee d'herbe et de terre, jamais un carre
SOLS={'VERTIGE':(.62,.86),'PORT-ROUILLE':(.62,.9),'TÔLE-FROIDE':(.9,.85),'BRAISE-NOIRE':(.62,.8),'GARE-MINUIT':(.33,.75),'HAUTE-TENSION':(.62,.62),'BÉTON-FRAIS':(.33,.35),'PLEIN-PHARE':(.9,.82),'BONNE-AFFAIRE':(.05,.84),'CENT-MARCHES':(.05,.84),'GARDE-À-VOUS':(.62,.55),'SANG-FROID':(.62,.6),'DERNIER-RANG':(.2,.5),'GRAND-FRISSON':(.33,.45),'COUP-FRANC':(.33,.4),'FORT-SILENCE':(.05,.72),'VENT-DEBOUT':(.62,.3),'CLAIR-ALLÉE':(.2,.3),'MORTE-LUNE':(.33,.32),'PIERRE-FENDUE':(.33,.5),'MARÉE-BASSE':(.2,.25),"BOTTE-D'OR":(.33,.14),'BOIS-DEBOUT':(.33,.18)}
PLEINS=();ch=(.44*b(19,251)+.32*b(8,252)+.24*b(3.4,253));dalle=np.zeros((N,N),'f4');ton=np.full((N,N),128/255.,'f4')
for q,l in enumerate(LIEUX):
    t_,c=SOLS.get(l.nom,(.33,.22));m=int(max(l.a,l.b)*1.3+16);a_=slice(max(0,int(R-l.y)-m),int(R-l.y)+m);b_=slice(max(0,int(l.x+R)-m),int(l.x+R)+m);k=(Q[a_,b_]==q)&(MOU[a_,b_]<3)
    if not k.any(): continue
    s=np.quantile(ch[a_,b_][k],c*(.95 if l.nom in PLEINS else .62));w=s01(s+.035,s-.035,ch[a_,b_]+.10*s01(-16,-1,MOU[a_,b_]))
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
def pose(n,x,y,t,s=1,dz=0.,k=0): i,j=ij(x,y);INST.setdefault(n,[]).append([round(x,2),round(y,2),round(float(lit(H,x,y))+dz,2),round(t%360),round(s,2),k])
den=s01(.34,.66,b(130,301))*(.62+.38*s01(30,90,MOU))+s01(170,30,mo)*.5;CE={}
ok=(MOU>7)&(dv>5)&((da>8))&(e>5)&(co>17)&(p<.8)&(H<128)&(H>2.2)&(TON<0)
for _ in range(90000):
    x,y=r.uniform(-1255,1255,2);i,j=ij(x,y)
    if not ok[i,j] or r.random()>.35+.65*min(1,den[i,j]): continue
    if pres(x,y,19+33*(1-min(1.,den[i,j]))+r.uniform(0,12),CE,64.): continue
    met(x,y,CE,64.);u=r.random();n=int(r.integers(3,7)) if u<.86 else 1;v=r.random();eau_=e[i,j]<34;sp=['sapin_n2','sapin_n1','sapin_n2','sapin_n3'] if v<.46 else ['sapin_pin','sapin_n1'] if v<.62 else ['arbre_peuplier'] if eau_ and v<.8 else [['arbre_bouleau'],['arbre_hetre'],['arbre_erable'],['arbre_chene']][int(r.integers(4))]
    X0=[(x,y)]
    for k in range(n*5):
        if len(X0)>n: break
        a,d=r.uniform(0,6.28),r.uniform(5.5,13);q=X0[int(r.integers(len(X0)))];x1,y1=q[0]+d*math.cos(a),q[1]+d*math.sin(a);i,j=ij(x1,y1)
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
        s=r.uniform(s0,s1);n_=noms[int(r.integers(len(noms)))];pose(n_,x,y,r.uniform(0,360),s,-dz*s-.5*float(p[i,j])*s);met(x,y);c+=1
        if abri: AB.append((x,y,abri*s))
        if c>=n: break
    return c
c1=seme(1700,['rocher_2','rocher_3'],.55,1.35,okr&(p<1.1),ro,5.5,.25,2.2);c2=seme(1100,['rocher_0','rocher_1'],.6,1.5,okr,np.minimum(1,ro+.12),3.2,.08);bu=np.minimum(1,.12+.5*haute+.4*s01(.05,.25,cr3));c3=seme(1900,['buisson_0','buisson_1','buisson_3','buisson_0'],.8,1.7,okr&(p<.8)&(H<110),bu,2.6);c4=seme(420,['buisson_or','buisson_roux'],.55,.95,okr&(p<.7)&(H<110),bu,4.2);c5=seme(150,['souche_1'],.8,1.3,okr&(p<.5)&(H<110),np.full((N,N),.5),4.)
print('rochers',c1,c2,'buissons',c3,c4,'souches',c5,flush=True)
# ---------- abris : partout, jamais plus de 13 m dehors, 10 m dans un lieu ----------
C2=2;n2_=N//C2+1;abri=np.zeros((n2_,n2_),bool);bosse=(H-nd.gaussian_filter(H,7))>.85;abri|=bosse[::C2,::C2][:n2_,:n2_]
def marque(x,y,d=.9): i,j=int(round((R-y)/C2)),int(round((x+R)/C2));k=max(0,int(d//C2));abri[max(0,i-k):i+k+1,max(0,j-k):j+k+1]=True
for x,y,_ in TR: marque(x,y)
for x,y,d in AB: marque(x,y,d)
V=RAIL
for a in range(0,len(RAIL),4):    # les piliers du train
    x,y,z=RAIL[a]
    if z-lit(H,x,y)>4: marque(x,y)
g2=lambda a:a[::C2,::C2][:n2_,:n2_];jou=g2((co>5)&(mo>-20)&(e>1.5)&(p<.95)&(H>.6));libre=g2((dv>2.4)&(da>5.2)&(e>2.6)&(co>8)&(TON<0)&(p<.62));MO2=g2(MOU);GEN=np.array([l.genre=='S' for l in LIEUX])
EMP=dict(tf_muret=1.6,tf_bloc=1.1,tf_planches=2.,tf_caisse_g=1.,tf_caisse_p=.6,tf_bidons_uses=1.,tf_bidons_bleus=1.,tf_bobine=1.,tf_benne=2.1,tf_sacs=1.5,tf_palette=.9,tf_citerne=2.4,auto2_citadine_epave=2.3,auto2_berline_epave=2.6,rocher_2=2.4,rocher_3=2.4,tf_chariot=1.1);cont=['bleu','creme','orange','vert'];old=json.load(open(T+'ancienne_carte.json'))['inst'];mod={n:old[n][0][4:] for n in('auto2_citadine_epave','auto2_berline_epave')}
DEH=[('rocher_2',9),('rocher_3',9),('tf_muret',10),('tf_bloc',9),('tf_planches',6),('tf_bidons_uses',5),('tf_bobine',5),('tf_caisse_g',6),('tf_sacs',7),('auto2_citadine_epave',4),('auto2_berline_epave',3),('tf_benne',3),('tf_citerne',1.2),('cont',2.2)];DED=[('tf_muret',9),('tf_bloc',9),('tf_planches',10),('tf_bidons_uses',5),('tf_bidons_bleus',6),('tf_bobine',5),('tf_caisse_g',10),('tf_sacs',7),('tf_benne',4),('cont',9),('tf_citerne',1.5),('tf_chariot',2),('auto2_citadine_epave',2)]
def objet(n,x,y,t,serre=0):
    i,j=ij(x,y)
    if n=='cont': n='tf_conteneur_'+cont[int(r.integers(4))]+['','','_ouvert','_traversant'][int(r.integers(4))]
    d=3.2 if 'conteneur' in n else EMP.get(n,.6)
    if dv[i,j]<d+.9 or da[i,j]<d+3.6 or e[i,j]<d or pres(x,y,max(1.5,d*.95) if serre else d+.9): return None
    a=math.radians(t);h=[lit(H,x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)) for u,v in((-d*.8,0),(d*.8,0),(0,d*.4),(0,-d*.4),(0,0))]
    if max(h)-min(h)>(.55 if d<3 else .7) and n[:3]!='roc': return None
    z=min(h)+.25*(max(h)-min(h))
    if n[:3]=='roc': s=r.uniform(.5,.95);INST.setdefault(n,[]).append([round(x,2),round(y,2),round(min(h)-.2*s,2),round(t%360),round(s,2),0])
    else: INST.setdefault(n,[]).append([round(x,2),round(y,2),round(z,2),round(t%360,1)]+(mod.get(n) or []))
    met(x,y);marque(x,y,d);return n
nb=0;der=None
for passe,(seuil,zone) in enumerate(((15.,jou&(MO2>2)),(13.,jou&(MO2<=2)))):
    noms,po=zip(*(DEH if passe==0 else DED));po=np.array(po)/sum(po)
    for tour in range(14):
        D_=nd.distance_transform_edt(~abri)*C2;k=zone&libre&(D_>seuil*.96);I=np.argwhere(k&(nd.maximum_filter(np.where(k,D_,0),7)==D_))
        if not len(I) or (zone&(D_>seuil)).sum()<200: break
        r.shuffle(I);f=0
        for i,j in I[:1400]:
            x,y=j*C2-R+r.uniform(-1.4,1.4),R-i*C2+r.uniform(-1.4,1.4)
            if pres(x,y,7.): continue
            for _ in range(4):
                n=noms[int(r.choice(len(noms),p=po))]
                if n!=der and objet(n,x,y,r.uniform(0,360)): der=n;f+=1;break
            else: continue
            # un tas, jamais une chose seule au milieu de rien : des voisins differents, serres, tournes
            a0=r.uniform(0,6.28)
            for q_ in range(int(r.choice([1,2,3,4,5],p=[.2,.28,.26,.16,.10]))):
                a=a0+r.uniform(-1.1,1.1);d=r.uniform(1.7,3.4)*(1+.35*q_)
                m=['tf_caisse_p','tf_palette','tf_bidons_uses','tf_caisse_g','tf_bobine','tf_sacs','tf_planches','tf_bloc','tf_caisse_p','tf_palette','rocher_0','rocher_1'][int(r.integers(12 if passe==0 else 10))]
                if m!=der and objet(m,x+d*math.cos(a),y+d*math.sin(a),r.uniform(0,360),1): der=m;f+=1
        nb+=f
        if f<12: break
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
