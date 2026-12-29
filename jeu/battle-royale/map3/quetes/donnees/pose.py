"""pose.py <pret> [data] [fichiers.json] : pose la cave du numero 6, l'abri de la foret et le coffre de la banque sur la map du moment. Se relance sans rien doubler. Demande CLAIR-ALLEE et CENT-MARCHES deja poses.
Change : m2_carte (objets), m2_sol (relief et matieres, trois petites fenetres), m2_jeu (points de bots otes sous nos murs), m2_paquets. Rien sur la mini-carte : c'est secret."""
import sys,os,json,math,shutil,numpy as np
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/pylib']
from plan_qt import *
import shapely as sh
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');I=C['inst']
for n in(MAISON,BANQUE):
    if not I.get(n): sys.exit('ARRET, rien ecrit : '+n+' n est pas sur la map (poser lotissement et place_cm avant)')
H,S=lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_qt.npz';m=I[MAISON][0]
if I.get('entrepot_qt_abri') and os.path.exists(AV):       # deja pose : on remet le terrain et les objets d'avant
    z=np.load(AV,allow_pickle=True)
    for k in('cave','abri'):
        b=tuple(slice(*q) for q in z[k+'_b'])
        if np.abs(H[b]-z[k+'_H1']).max()<.02: H[b]=z[k+'_H0'];S[(slice(None),)+b]=z[k+'_S0'];print('deja pose : terrain d avant remis,',k)
    mis=json.loads(str(z['mis']));ote=json.loads(str(z['ote']))
    for n,L_ in mis.items(): I[n]=[q for q in I.get(n,[]) if q not in L_]
    for n,L_ in ote.items():
        for i,q in L_: I[n].insert(i,q)
for n in[n for n in I if n.startswith('entrepot_qt_')]: del I[n]
fen=lambda x,y,r:(slice(int(R_-y)-r,int(R_-y)+r),slice(int(x+R_)-r,int(x+R_)+r));SV={};MIS={};OTE={}
# ---- 1. la cave : la terre s'enfonce seulement la ou la maison et la terrasse la cachent
cx,cy,_=W(m,2.,1.5);b=fen(cx,cy,16);H0,S0=H[b].copy(),S[(slice(None),)+b].copy();ii,jj=np.mgrid[b[0],b[1]];X,Y=jj-R_,R_-ii;bo=lambda q:sh.box(q[0],q[2],q[1],q[3])
CACHE=sh.union_all([sh.Polygon(PB).buffer(.02),bo(TERR),bo(DALLE),bo(DALLE2)]).buffer(.03,join_style='mitre');BES=sh.union_all([bo(SALLE),bo(PAS),bo(TR)]);g=np.linspace(-1,1,9);dx,dy=np.meshgrid(g,g);u,v=L(m,X[...,None]+dx.ravel(),Y[...,None]+dy.ravel())
cache=sh.contains(CACHE,sh.points(u,v)).all(-1);u0,v0=L(m,X,Y);p=sh.points(u0,v0);h=H[b];bas=cache&(sh.distance(BES,p)<1.6);h[bas]=m[2]-24.;co_=nd.binary_erosion(bas,np.ones((3,3)));h[co_]=m[2]+ZF-.33;d=sh.distance(sh.union_all([bo(DALLE),bo(DALLE2)]),p);k=(d<1.05)&~bas;h[k]=np.minimum(h[k],m[2]-.04);H[b]=h;K=S[(slice(None),)+b];k=d<.5;K[:,k]=0;K[3][k]=51;K[4][k]=255;K[7][k]=255
q=np.arange(0,1,.004);xs,ys=np.meshgrid(np.arange(-6,9.2,.06),np.arange(-4.5,7.5,.06));P=sh.points(xs,ys);zs=np.where(sh.contains(bo(TR),P),m[2]+.05-np.clip((TR[1]-xs)/(TR[1]-XM),0,1)*3.25-.18,m[2]+ZF);w_=sh.contains(BES,P);WX,WY,_=W(m,xs[w_],ys[w_]);tr_=haut(H,WX,WY,True)-zs[w_];trop=tr_.max();print('pire en',xs[w_][tr_.argmax()].round(2),ys[w_][tr_.argmax()].round(2));print('cave : %d noeuds baisses ; la terre la plus haute dans la cave est a %.2f m du sol (doit etre negatif)'%(bas.sum(),trop))
ex=sh.union_all([sh.Polygon(PB),bo(TERR),bo(DALLE),bo(DALLE2)]);xs2,ys2=np.meshgrid(np.arange(-9,12,.1),np.arange(-9,10.5,.1));w_=~sh.contains(ex.buffer(.06),sh.points(xs2,ys2));WX,WY,_=W(m,xs2[w_],ys2[w_]);Hv=H.copy();Hv[b]=H0;print('dehors, visible : terrain change de %.2f m au plus'%np.abs(haut(H,WX,WY)-haut(Hv,WX,WY)).max());E=[haut(Hv,*W(m,x,DALLE[3]+.3)[:2])-m[2] for x in np.linspace(.4,9,9)];print('bord de la terrasse : pelouse a',[round(float(e),2) for e in E]);SV.update(cave_b=[[s.start,s.stop] for s in b],cave_H0=H0,cave_S0=S0);BC=b
assert trop<0,'la terre depasse dans la cave'
# ---- 2. l'abri : la porte regarde vers le bas de la pente
fx,fy=FORET;gx=float(haut(H,fx+5,fy)-haut(H,fx-5,fy));gy=float(haut(H,fx,fy+5)-haut(H,fx,fy-5));tour=round((math.degrees(math.atan2(gy,gx))-90)%360,1);a=[fx,fy,0.,tour];za=float(np.mean([haut(H,*W(a,x,y)[:2]) for x in(-.8,0,.8) for y in(-3.,-4.5,-6.)]));a=[fx,fy,round(za+.02,2),tour,1,0]
b=fen(fx,fy,18);H0,S0=H[b].copy(),S[(slice(None),)+b].copy();ii,jj=np.mgrid[b[0],b[1]];X,Y=jj-R_,R_-ii;h=H[b];u,v=L(a,X,Y);s01=lambda q:np.clip(q,0,1)**2*(3-2*np.clip(q,0,1));dv=np.hypot(np.maximum(0,abs(u)-1.6),np.maximum(0,np.maximum(v+1.5,-8.-v)));k=1-s01((dv-.4)/4.);h[:]=h*(1-k)+(a[2]-.03)*k
du=np.hypot(np.maximum(0,abs(u)-4.6),np.maximum(0,np.maximum(v-4.8,-5.-v)));toit=a[2]+bosse(u,v)-.35;k=(abs(u)<8)&(v>-7.4)&(v<8)&(abs(u)>bord(v)+1.0);h[k]=np.minimum(h[k],np.maximum(toit[k],a[2]-1.6))
dx,dy=np.meshgrid(g,g);uu,vv=L(a,X[...,None]+dx.ravel(),Y[...,None]+dy.ravel());sous=((vv>YFA+.05)|(abs(uu)>bord(vv)+.05)).all(-1);dd=np.hypot(np.maximum(0,abs(u)-2.2),np.maximum(0,np.maximum(v-2.0,-2.1-v)));bas=sous&(dd<1.6);h[bas]=a[2]-24.;co_=bas&(np.minimum(np.hypot(u-.9,v-1.2),np.hypot(u+.9,v-1.2))<1.8);h[co_]=a[2]-1.88;H[b]=h
K=S[(slice(None),)+b];k=(abs(u)<1.9)&(v<-1.)&(v>-8.5);K[8][k]=0;K[0][k]=170;K[11][k]=40;k=(abs(u)<7)&(v>-6.5)&(v<7);K[8][k]=0
xs,ys=np.meshgrid(np.arange(-2.1,2.11,.06),np.arange(-1.6,1.91,.06));WX,WY,_=W(a,xs,ys);trop=(haut(H,WX,WY,True)-a[2]).max();xe,ye=np.meshgrid(np.arange(-.5,.51,.05),np.arange(-6.,-1.6,.05));WX,WY,_=W(a,xe,ye);se=haut(H,WX,WY,True)-a[2];print('abri : tour',tour,'sol',a[2],'; terre la plus haute dedans %.2f ; entree entre %.2f et %.2f'%(trop,se.min(),se.max()));assert trop<0,'la terre depasse dans l abri'
SV.update(abri_b=[[s.start,s.stop] for s in b],abri_H0=H0,abri_S0=S0);BA=b
for n in[n for n in I if n.startswith(('arbre','sapin','buisson','rocher','souche'))]:
    for i,q in enumerate(I[n]):
        x,y=map(float,L(a,q[0],q[1]))
        if (abs(x)<7.6 and -7.6<y<7.6 if not n.startswith('buisson') else abs(x)<7 and -8<y<7) or abs(x)<1.5 and -12<y<0: OTE.setdefault(n,[]).append([i,q])
for n,L_ in OTE.items(): k={i for i,_ in L_};I[n]=[q for i,q in enumerate(I[n]) if i not in k]
TOUF={'buisson_3':'ca_buisson_b','buisson_0':'ca_buisson_a','buisson_1':'ca_buisson_c'} if 'ca_buisson_a' in PQ else {}      # les buissons touffus de la campagne, si elle est posee : l'entree est vraiment cachee
def plante(n,x,y,r,t,dz=-.06,sur=False): n=TOUF.get(n,n);X_,Y_,_=W(a,x,y);z_=a[2]+float(bosse(x,y))-.12 if sur else float(haut(H,X_,Y_))+dz;q=[round(X_,2),round(Y_,2),round(z_,2),r%360,t,0];I.setdefault(n,[]).append(q);MIS.setdefault(n,[]).append(q)
for n,x,y,r,t in(('sapin_n2',-6.6,-8.8,20,.95),('sapin_n1',5.4,-9.2,140,1.0),('sapin_n3',9.2,-3.4,75,.9),('sapin_n2',-9.6,-1.5,210,1.05),('sapin_n1',-8.6,7.2,33,1.1),('sapin_n2',1.5,10.2,300,1.0),('sapin_n3',9.0,6.6,110,1.0),('arbre_chene',-10.5,-12.,60,1.),('arbre_hetre',10.8,-11.5,15,1.),('sapin_n1',-3.2,12.6,250,.95),('sapin_n2',12.6,1.6,190,1.1),('sapin_n1',-13.2,3.6,95,1.)): plante(n,x,y,r,t)
for n,x,y,r,t in(('buisson_3',0.35,-3.5,30,1.1),('buisson_0',-0.45,-4.3,200,1.1),('buisson_3',-0.9,-5.3,80,1.15),('buisson_0',0.75,-5.0,310,1.1),('buisson_3',1.5,-6.2,140,1.1),('buisson_1',0.1,-6.4,60,1.1),('buisson_0',-2.0,-6.9,10,1.1),('buisson_3',3.3,-6.9,250,1.05),('buisson_0',-4.6,-6.6,95,1.1)): plante(n,x,y,r,t)
for n,x,y,r,t in(('buisson_0',-2.9,-1.6,120,1.0),('buisson_3',2.4,-1.2,250,1.05),('buisson_1',.4,.6,300,.95),('buisson_3',-1.2,-1.95,20,.95),('buisson_0',1.1,-1.9,160,1.0),('buisson_0',3.6,2.6,45,1.1),('buisson_3',-2.6,3.0,160,1.0),('buisson_1',-4.8,.6,70,1.0),('buisson_0',1.,4.6,10,1.)): plante(n,x,y,r,t,0,True)
# ---- 3. les modeles ; le coffre contre un mur du rez-de-chaussee de la banque (place trouvee par trouve_qt.py)
B_=I[BANQUE][0];cf=json.load(open(D+'donnees/coffre_qt.json'));xk,yk,zk=W(B_,*cf[:3]);I['entrepot_qt_cave']=[[*m[:4],1,0]];I['entrepot_qt_abri']=[a];I['entrepot_qt_coffre']=[[round(xk,3),round(yk,3),round(zk,3),round((B_[3]+cf[3])%360,2),1,0]];K_=I['entrepot_qt_coffre'][0]
FI=['entrepot_qt_'+n for n in('cave','abri','coffre')];IM=set()
for f in FI:
    j=json.load(open(D+'pret/'+f+'.json'));PQ.update({n:[f] for n in j['assets']});IM|={v for q in j['mats'].values() for v in(q.get('couleur'),q.get('relief'),q.get('rugosite_metal')) if v}
    for x in('.json','.bin'): shutil.copyfile(D+'pret/'+f+x,PR+f+x)
for n in IM:
    if n.startswith('qt_'): shutil.copyfile(D+'pret/'+n,PR+n)
print('images',len(IM),'; absentes du dossier (deja au jeu ?) :',sorted(n for n in IM if not os.path.exists(PR+n)))
# ---- 4. les bots : ni point ni lien a travers la cave ouverte et la butte
bt=G['bots'];P=np.array([q[:3] for q in bt['points']],float);u,v=L(m,P[:,0],P[:,1]);x,y=L(a,P[:,0],P[:,1]);pz=abs(P[:,2]-m[2])<2.;ot=(u>.6)&(u<7.6)&(v>4.4)&(v<7.3)&pz|(abs(x)<7.6)&(y>-7.4)&(y<7.6)
S1,S2=sh.box(.9,4.45,7.35,6.9),sh.box(-7.3,-7.,7.3,7.5);LL=[]
near=(np.hypot(P[:,0]-m[0],P[:,1]-m[1])<40)&pz;ne2=np.hypot(P[:,0]-a[0],P[:,1]-a[1])<40;coupe=0
for i,j in bt['liens']:
    if ot[i] or ot[j]: coupe+=1;continue
    if near[i] and near[j] and sh.LineString([(u[i],v[i]),(u[j],v[j])]).intersects(S1) or ne2[i] and ne2[j] and sh.LineString([(x[i],y[i]),(x[j],y[j])]).intersects(S2): coupe+=1;continue
    LL.append([i,j])
nu=np.cumsum(~ot)-1;pts0=len(P);bt['points']=[q for q,o in zip(bt['points'],ot) if not o];bt['liens']=[[int(nu[i]),int(nu[j])] for i,j in LL]
def groupes(n,E):
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    E=np.array(E);_,l=cc(coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)),directed=False);t=np.sort(np.bincount(l))[::-1];return len(t),t[:3].tolist()
print('bots : %d points et %d liens otes ; groupes'%(ot.sum(),coupe),groupes(len(bt['points']),bt['liens']))
for n in sorted(n for n in PQ if '_qt_' in n or n.startswith('qt_')): PQ[n]=PQ.pop(n)
ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);H1,_=lis_sol(PR+'m2_sol.bin.gz',C);SV.update(cave_H1=H1[BC],abri_H1=H1[BA]);np.savez_compressed(AV,**SV,mis=json.dumps(MIS),ote=json.dumps(OTE))
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ)
# ---- 5. les places pour le programme (metres du jeu : x, y vers le nord, hauteur) et la reserve pour les autres equipes
r=lambda q:[round(float(k),2) for k in q];places=dict(cartes=[dict(ville=v,p=r(W(I[n][0],*p))) for v,n,p in VILLES],cles=[dict(ou=n,p=list(p)) for n,p in CLES],
 cave=dict(porte=r(W(m,1.8,3.2,ZF)),lecteur=r(W(m,2.38,3.85,ZF+1.32)),voyants=[r(W(m,2.36,3.85,ZF+1.44)),r(W(m,1.8,3.47,ZF+2.27)),r(W(m,5.65,4.65,1.31))],milieu=r(W(m,0,0,ZF)),tour=m[3],butin=[r(W(m,*q)) for q in((0,-.3,ZF+.3),(-2.,-1.75,ZF),(2.,-1.75,ZF),(-2.55,1.5,ZF),(-1.9,1.95,ZF),(-1.2,1.95,ZF),(-2.6,.75,ZF),(-1.9,1.2,ZF),(-1.2,1.2,ZF),(.45,1.6,ZF),(2.7,.4,ZF),(2.2,-.4,ZF),(2.7,-1.9,ZF))]),
 abri=dict(porte=r(W(a,0,-1.85,.02)),milieu=r(W(a,0,.2,.02)),tour=a[3],butin=[r(W(a,*q)) for q in((-.35,.95,.02),(.55,.9,.02),(.95,.35,.02),(.6,-.35,.02),(-.45,-.25,.02),(.1,.3,.02))]),
 coffre=dict(porte=r(W(K_,0,-.42,.12)),devant=r(W(K_,0,-1.15,0)),tour=K_[3],butin=[r(W(K_,*q)) for q in((0,-1.1,0),(-.55,-1.3,0),(.55,-1.3,0),(0,-1.75,0))]))
json.dump(places,open(D+'donnees/places.json','w'),ensure_ascii=False,indent=0);json.dump([[*r(W(m,4.6,6.,0)[:2]),6.],[*r(W(m,-.5,6.,0)[:2]),1.5],[*r(a[:2]),9.],[*r(W(a,0,-7.,0)[:2]),2.5],[*r(W(K_,0,-1.)[:2]),2.2]]+[[*q['p'][:2],1.5] for q in places['cartes']+places['cles']],open(D+'reserve.json','w'))
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    Lf=json.load(open(fj));la={q[0] for q in Lf};aj=[n for n in sorted(IM) if n not in la and os.path.exists(PR+n)];Lf+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in aj];json.dump(Lf,open(fj,'w'),ensure_ascii=False);print(os.path.basename(fj),'+',len(aj),'images')
print('LES QUETES posees : 3 modeles, %d arbres et buissons plantes, %d otes'%(sum(map(len,MIS.values())),sum(map(len,OTE.values()))))
