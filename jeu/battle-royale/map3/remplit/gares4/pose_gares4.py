"""pose_gares4.py : pose(X). 8 gares neuves et leur scene, GARE-MINUIT (panneaux, horloge), tetes et anneaux de tunnel, voie morte. Apres kit/ajoute.py et apres le terrain de `train` + terrasses4.terrasse."""
import os,sys,math,json,numpy as np;ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[ICI,ICI+'../rues',ICI+'../metro'];import shapely as sh
from terrasses4 import *
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import dijkstra
NOMS=['VENT-DEBOUT','CLAIR-ALLÉE','BONNE-AFFAIRE','VERTIGE','GARE-MINUIT','TÔLE-FROIDE',"BOTTE-D'OR",'HAUTE-TENSION','FORT-SILENCE'];QZ=.9;DR=.33;LB={'p':13.4,'b':12.4,'w':12.4};ET={'p':3.65,'b':3.65,'w':3.5}
# scene de la cour : (modele, u le long du batiment, y depuis le bord du quai, angle) ; le batiment va de y 3,5 a 10,7, son escalier jusqu'a 16,8 pour |u|<2,2, la cour jusqu'a 16,5
SC={'VENT-DEBOUT':[('pr_casiers',-10.5,14.8,0),('pr_caisses',-10.6,12.2,0),('ba_etal_poisson',9.6,13.4,180),('dt_diable',-6.8,13.4,40),('ca_tonneau',6.6,12.2,0)],
 'CLAIR-ALLÉE':[('rp_table_parasol',-5.4,13.2,0),('rp_table_parasol',-8.6,14.6,30),('fs_fleurs_a',6.6,13.6,0),('ca_laitiers',-12.4,9.6,0),('mo_velos',11.,13.4,0)],
 'BONNE-AFFAIRE':[('ba_etal_fleur',-9.2,13.4,180),('nu_chariot_outil',-5.8,12.2,20),('tf_caisse_g',6.2,12.2,8),('rp_palette_bache',8.8,13.2,0),('tf_palette',11.6,13.0,12)],
 'VERTIGE':[('ev_tente_a',-10.8,13.2,0),('ev_tente_c',7.4,13.2,90),('ev_tente_d',11.8,12.0,0),('gu_brasero',-5.8,12.6,0),('rp_lit_camp',-4.2,13.6,10),('ev_bagages',-6.6,15.2,60)],
 'TÔLE-FROIDE':[('tf_bobine',-6.6,12.4,0),('pr_bobines',-10.8,14.6,0),('tf_bidons_bleus',6.4,12.6,0),('tf_bidons_uses',8.8,13.6,25),('br_palettes',12.2,13.4,90)],
 "BOTTE-D'OR":[('fs_charrette',-9.2,13.4,0),('botte_ronde',6.4,12.8,20),('botte_ronde',9.2,14.4,75),('ca_brouette',-5.2,12.6,30),('pt_sacs',12.0,12.4,0)],
 'HAUTE-TENSION':[('gu_sacs_l',-5.2,15.0,0),('gu_sacs_l',5.2,15.0,180),('rp_herisson',-9.2,15.2,20),('rp_herisson',9.4,15.2,50),('pu_bobine',-11.4,12.2,0),('gu_caisses',7.4,12.2,0)],
 'FORT-SILENCE':[('gu_tentemed',-10.4,13.2,90),('gu_table_carte',-5.8,13.6,0),('nu_caisses_vertes',5.8,12.2,0),('gu_caisses_med',8.2,12.2,0),('gu_sacs_l',11.8,14.4,0)]}
class Pose:
    def __init__(s,X): s.X=X;s.P=[];s.co=[];s.rap={};s.surf=[]
    def met(s,n,x,y,z,a,k=1.,genre='obj'):
        """genre : appui (tenu par un ouvrage), quai, piece, sol, mur ; note pour le controle"""
        assert n in s.X.DI,n;assert s.X.met(n,float(x),float(y),float(a),0.,k,True,float(z)),n;s.P.append((n,float(x),float(y),float(z),float(a)%360,genre))
    def boite(s,n,x,y,a): (ax,ay),(bx,by)=([-.3,-.3],[.3,.3]) if n=='gm_lampe' else (s.X.DI[n][0][:2],s.X.DI[n][1][:2]);c,q=math.cos(math.radians(a)),math.sin(math.radians(a));return sh.Polygon([(x+u*c-v*q,y+u*q+v*c) for u,v in((ax,ay),(bx,ay),(bx,by),(ax,by))])
    def vide(s,x,y,r=.5):
        """rien a moins de r (objets d'avant gardes, les notres), pas sur une route ni la voie"""
        ote={(round(q[2],3),round(q[3],3)) for q in s.oter};return s.X.route(x,y)[0]>.6 and abs(mv((x,y))[1][0])>4 and all(math.hypot(o[0]-x,o[1]-y)>min(o[2],8)+r or (round(o[0],3),round(o[1],3)) in ote for o in s.X.O) and all(math.dist(p[1:3],(x,y))>1.2 for p in s.P)
    def loc(s,g):
        c,a,b,mb,v,dy,_,_=GARES[g];x0,y0,zr,cap=pt(mb,c*2.);t=cap+(180 if c<0 else 0);C_,S_=math.cos(math.radians(t)),math.sin(math.radians(t));return (lambda u,y:(x0+u*C_-y*S_,y0+u*S_+y*C_)),t,zr
    def bord(s,g,m,y): c=GARES[g][0];x,q,z,cap=pt(m,c*(2.+y));return x,q,cap+(180 if c<0 else 0)
def gare(J,g):
    X=J.X;c,a,b,mb,v,dy,ra,rb=GARES[g];k=NOMS.index(g);L,t,zr=J.loc(g);zq=zr+QZ;W=LB[v];n=round((b-a)/10);B=lambda m,y:J.bord(g,m,y);u2m=lambda u:mb+c*u
    for i in range(n): x,y,h=B(a+5+10*i,0);J.met('g4_quai',x,y,zq-.004*(i%2),h,genre='appui')
    for i in range(1,n): x,y,h=B(a+10*i,.12);J.met('g4_quai',x,y,zq-.012,h,genre='appui')      # bouche le coin ouvert entre deux morceaux dans la courbe
    for m,on,sens in((a,ra,-1),(b,rb,1)):       # sens local de la rampe : +x si l'on va vers les metres croissants du cote gauche
        d=sens*c;x,y,h=B(m-sens*.4,.06);x2,y2,_=B(m+sens*10.6,.06);h=math.degrees(math.atan2((y2-y)*d,(x2-x)*d))
        if on: J.met('g4_rampe_d' if d>0 else 'g4_rampe_g',x,y,zq,h,genre='appui')
    gap=max(abs((np.array(B(u2m(u),3.5)[:2])-L(u,3.5))@[-math.sin(math.radians(t)),math.cos(math.radians(t))]) for u in(-W/2,0,W/2));yb=3.5-gap
    J.met('g4_gare_'+v,*L(0,yb),zq,t,genre='appui');J.met('g4_mur_%d'%k,*L(0,yb),zq+3.04,t,genre='mur');J.met('g4_mur_%d'%k,*L(0,yb+7.2),zq+3.1,t+180,genre='mur')
    # quai : tout contre le bord arriere, le devant reste libre
    q=lambda n_,u,y,an=0,ge='quai':(lambda r:J.met(n_,r[0],r[1],zq,r[2]+an,genre=ge))(B(u2m(u),y))
    U0,U1=sorted((c*(a-mb),c*(b-mb)));lib=lambda u,l=0:U0+l<=u<=U1-l
    ab=max((U1-4.5,U0+4.5),key=abs);s_=1 if ab>0 else -1;q('g4_abri',ab,0);q('gm_banc',ab-.9,2.75);q('mo_poubelle',ab-s_*4.1,2.95)
    for u in(-W/2-9.,W/2+9.,-s_*(min(abs(U0),abs(U1))-2.2)): lib(u,1.6) and abs(u-ab)>4.9 and abs(u)>W/2+1.7 and not any(p[0]=='g4_nom_%d'%k and math.dist(p[1:3],B(u2m(u),3.15)[:2])<5 for p in J.P) and q('g4_nom_%d'%k,u,3.2)
    q('g4_horloge',s_*(W/2+1.0),2.9);q('nu_distrib_b',-s_*(W/2-.9),2.95 if v!='w' else 2.95);q('gm_bagages',-s_*(W/2+5.6),2.6);q('dt_valise',ab+.6,2.6,25);q('ev_bagages',s_*(W/2+4.4),2.65,8)
    pe=-s_*(W/2+2.4);pe=pe if lib(pe,2) else s_*(W/2+2.4);q('g4_perron',pe,3.5,ge='appui')
    pris=[(-W/2-1.6,W/2+1.6),(pe-1.7,pe+1.7),(ab-4.9,ab+4.9),*[(o-1.8,o+1.8) for o in(-W/2-9.,W/2+9.,-s_*(min(abs(U0),abs(U1))-2.2),-s_*(W/2+5.6),s_*(W/2+4.4))]];lu=[]
    for u in np.arange(U0+1,U1-.9,.5):
        if all(not h[0]<u<h[1] for h in pris) and all(abs(u-w)>8 for w in lu): lu.append(u);q('gm_lampe',u,3.05,ge='lampe')
    ps=[(-W/2-.1,W/2+.1),(pe-1.3,pe+1.3),(ab-3.1,ab+3.1)];u=U0
    while u<U1-.5:
        d=[h for h in ps if h[0]<u+4.99 and h[1]>u+.01]
        if d: u=max(h[1] for h in d);continue
        if u+5<=U1+.05: q('g4_garde',u+2.5,3.5,ge='quai')
        u+=5
    on=[m for m,o in((a,ra),(b,rb)) if o]
    x,y,z,cap=pt(on[0]+(-13.6 if on[0]==a else 13.6));J.met('g4_planche',x,y,z+DR,cap,genre='appui');x,y,h=B(on[0]+(-1.2 if on[0]==a else 1.2),.9);J.surf.append((g,sh.Point(L(0,yb+8))))
    # dedans : salle d'attente, guichet, chambre du chef de gare
    I=lambda n_,u,y,an,e=0:J.met(n_,*L(u,yb+y),zq+(ET[v] if e else 0),t+an,genre='piece');h=W/2
    I('gm_banc',-2.5,6.4,0);I('gm_banc',-2.1,.8,180);I('mo_poubelle',1.3,.62,0);I('ml_mb_bureau',h-1.3,6.5,0);I('ml_mb_chaisebureau',h-1.3,5.6,200);I('nu_etag_fer',h-.6,1.0,90);I('sf_m_casier',h-3.4,.7,180);I('nu_radio_mil',h-1.9,3.0,30)
    I('ml_mb_lit_fer',h-1.1,1.6,0,1);I('cl_table',.6,5.9,0,1);I('cl_chaise',.6,5.1,180,1);I('ml_mb_armoire',2.9,6.4,0,1);I('cl_etagere',-1.6,6.7,0,1);J.co.append([*[round(w,2) for w in L(h-1.2,yb+5.9)],round(zq+ET[v]+.02,2),round(t%360),g])
    # la cour
    def C(n_,u,y,an):
        for du,dy_ in sorted(((.5*i,.5*j) for i in range(9) for j in range(6)),key=sum):      # trop pres du talus : on glisse vers le milieu, sinon on s'en passe
            p=L(u-math.copysign(du,u),y-dy_);o=J.boite(n_,*p,t+an);z=X.sol(*p)
            if max(abs(X.sol(*q)-z) for q in o.exterior.coords)<.25 and (du+dy_==0 or not any(w[1].intersects(o) for w in cour)): cour.append((n_,o.buffer(.15)));return J.met(n_,*p,z,t+an,genre='sol')
        J.rap.setdefault('cour, sans place',[]).append((g,n_))
    cour=[('',sh.box(-W/2-.3,3,W/2+.3,10.9)),('',sh.box(-2.6,10,2.6,17))];cour=[(n_,sh.Polygon([L(*q_) for q_ in o.exterior.coords])) for n_,o in cour]      # le batiment et son escalier
    for o in SC[g]: C(*o)
    for u in(-3.2,3.2): C('mo_jardiniere',u,11.6,0)
    TX={'VENT-DEBOUT':'gm_taxi','CLAIR-ALLÉE':'gm_taxi2','BONNE-AFFAIRE':'gm_taxi'}.get(g);TX and C(TX,s_*11.2,6.7,0)
    C('nu_rack_velo',-14.6,11.6,90);C('er_velo',-14.6,13.6,80);C('nu_cabine',14.9,10.2,0);C('gm_lampe',-13.6,14.9,0);C('gm_lampe',13.6,14.9,0)
    return L,t,yb
def chemin(J,g,L):
    """le chemin le plus doux de la cour a la route la plus proche (grille de 1 m), sans toucher un objet ni la voie"""
    X=J.X;gx,gy=L(0,17.4);R=130;x0,y0=round(gx)-R,round(gy)-R;n=2*R+1;xx,yy=np.meshgrid(np.arange(n)+x0,np.arange(n)+y0);p=np.c_[xx.ravel(),yy.ravel()].astype(float);Z=np.array([X.sol(*q) for q in p]).reshape(n,n)
    r=~np.char.startswith(X.Vn.astype(str),'RAIL')  # ni la ligne, ni la voie morte elle-meme
    TR=cKDTree(X.V[r][:,:2]);d,k=TR.query(p);dr=d-X.V[r][k,2];m,w=mv(p);c=GARES[g][0];a,b=GARES[g][1:3];L0=np.array(L(0,0));e=np.array(L(0,1))-L0;f=np.array([e[1],-e[0]]);uu,vv=(p-L0)@f,(p-L0)@e
    bad=((np.abs(w)<4.6)&(m>0)&(m<len(V)-1))|((np.abs(uu)<17)&(vv<16.8)&(vv>-3));O=[o for o in X.O if abs(o[0]-gx)<R+20 and abs(o[1]-gy)<R+20 and o[3] not in('gm_voie',)];o=np.array([q[:2] for q in O]+[q[1:3] for q in J.P]);ro=np.array([min(q[2],12.) for q in O]+[1.]*len(J.P));ote=set(map(tuple,np.round([q[2:] for q in J.oter],3).tolist())) if J.oter else set();ok=np.array([tuple(np.round(q,3).tolist()) not in ote for q in o]);T=cKDTree(p)
    for q,h in zip(o[ok],ro[ok]): bad[T.query_ball_point(q,h+1.0)]=True
    bad|=np.array([X.eau(*q) if abs(z)<9 else False for q,z in zip(p,Z.ravel())]);bad[T.query((gx,gy))[1]]=False;id_=np.arange(n*n).reshape(n,n);A=[];Bb=[];Cc=[]
    for i,j in((0,1),(1,0),(1,1),(1,-1),(1,2),(2,1),(1,-2),(2,-1)):
        s0=(slice(0,n-i),slice(max(0,-j),n-max(0,j)));s1=(slice(i,n),slice(max(0,j),n-max(0,-j)));l=math.hypot(i,j);u,v=id_[s0].ravel(),id_[s1].ravel();o_=~bad[u]&~bad[v];pe=np.abs(Z[s0]-Z[s1]).ravel()/l;w_=l*(1+(pe/.13)**3);A.append(u[o_]);Bb.append(v[o_]);Cc.append(w_[o_])
    A,Bb,Cc=map(np.concatenate,(A,Bb,Cc));D,pr_=dijkstra(coo_matrix((Cc,(A,Bb)),(n*n,n*n)).tocsr(),False,T.query((gx,gy))[1],return_predecessors=True);but=np.flatnonzero((dr<.9)&(dr>-.6)&np.isfinite(D))
    if not len(but): J.rap[g]='PAS DE CHEMIN';return None
    i=but[D[but].argmin()];Q=[i]
    while pr_[i]>=0: i=pr_[i];Q.append(i)
    l=sh.LineString(np.r_[[L(0,16.2)],p[Q[::-1]]]).simplify(.7);q=np.array(l.coords)
    for _ in range(2): q=np.concatenate([q[:1],np.stack([q[:-1]*.75+q[1:]*.25,q[:-1]*.25+q[1:]*.75],1).reshape(-1,2),q[-1:]])
    l=sh.LineString(q);z=[X.sol(*l.interpolate(s).coords[0]) for s in np.arange(0,l.length,2.)];J.rap[g]=(round(l.length),'m, route',str(X.Vn[r][k[Q[0]]]),'pente max %d%%'%(100*max([0,*np.abs(np.diff(z))/2])));return l
def degage(X,J):
    """enterre ce que les autres ont pose dans l'emprise des gares, sur la map du moment (l'ancien a_oter.json gardait des places perimees : 53 objets otes sur 132)"""
    cle=lambda n,q:(n,round(q[0],1),round(q[1],1));mort={}
    for g in GARES:
        L=J.loc(g)[0];o=np.array(L(0,0));ex,ey=np.array(L(1,0))-o,np.array(L(0,1))-o;c,a,b=GARES[g][:3]
        for n,l in X.C['inst'].items():
            if n.startswith(('g4_','entrepot','mt_','feu_passage','barriere_levante','gm_voie')): continue
            r=X.rayon(n);r=2.5 if n.startswith(('arbre','sapin')) else min(r,5)      # une couronne ne traverse pas le toit
            for q in l:
                if q[2]<-100 or abs(q[0]-o[0])>75 or abs(q[1]-o[1])>75: continue
                u,y=(np.array(q[:2])-o)@ex,(np.array(q[:2])-o)@ey;m,v=(float(w[0]) for w in mv(q[:2]))
                if (abs(u)<17+r and 0<y<17+r) or (a-13<m<b+13 and 0<c*v<9.5+min(r,2.5)) or (g in('VENT-DEBOUT','FORT-SILENCE') and a-2<m<b+2 and 0<c*v<14) or any(abs(m-w)<2 and 1<-c*v<5 for w in(a-18,b+16)): mort[cle(n,q)]=mort.get(cle(n,q),0)+1
    for I in(X.C['inst'],X.C.get('details31') or {},X.PL['inst']):
        for n,l in I.items():
            for q in l:
                if q[2]>-100 and cle(n,q) in mort: q[2]=-500.
    X.O=[o for o in X.O if cle(o[3],o) not in mort];X.TO=cKDTree(np.array([o[:2] for o in X.O]));return mort      # l'arbre de recherche suit la liste
def pose(X):
    J=Pose(X);J.oter=[];M=degage(X,J);J.rap['otes']=len(M);print('   emprise des gares : enterres',len(M),sorted({k[0] for k in M})[:30]);F=[];CH={}
    import pose_rues as pr;pr.ME='GARES4'
    for g in GARES:
        L,t,yb=gare(J,g);dy=GARES[g][5];zr=J.loc(g)[2];e=[abs(X.sol(*L(u,y))-zr-dy) for u in(-14,-7,7,14) for y in(12,15)];np.median(e)>.25 and print('ATTENTION',g,': la cour n est pas dans le terrain (terrasses4.terrasse), ecart',round(float(np.median(e)),1))
        U=[sh.Polygon([L(-12,10.75),L(12,10.75),L(12,16.9),L(-12,16.9)])];l=chemin(J,g,L)
        if l is not None:
            CH[g]=l;x,y=l.coords[-1];x2,y2=l.interpolate(max(0,l.length-3.)).coords[0];d=math.atan2(y-y2,x-x2);w=[(x2-math.sin(d)*e_-math.cos(d)*f_,y2+math.cos(d)*e_-math.sin(d)*f_) for f_ in(0,2,4) for e_ in(2.7,-2.7,3.4,-3.4)];w=[q for q in w if J.vide(*q,1.5) and X.pente(*q,1.5)<.22] or [None];w=w[0];w is None and J.rap.setdefault('sans panneau de rue',[]).append(g);w is not None and J.met('g4_nom_%d'%NOMS.index(g),*w,X.sol(*w),math.degrees(d)+90,genre='sol')
            for i,s in enumerate(np.arange(14.,l.length-6,17.)): (x,y),(x2,y2)=l.interpolate(s).coords[0],l.interpolate(s+.5).coords[0];d=math.atan2(y2-y,x2-x)+(math.pi/2 if i%2 else -math.pi/2);w=(x+math.cos(d)*1.75,y+math.sin(d)*1.75);J.vide(*w,1.2) and l.distance(sh.Point(w))>1.5 and J.met('gm_lampe',*w,X.sol(*w),math.degrees(d)+90,genre='sol')      # en lacet, le chemin repasse pres du lampadaire
            U.append(l.buffer(1.15,cap_style='flat'))
        F.append(pr.nappe(X,U[0],'paves_place'));len(U)>1 and F.append(pr.nappe(X,U[1],'gravier'))
    # GARE-MINUIT garde sa gare : deux panneaux et une horloge sur son quai le plus proche de la voie
    for I in(X.C['inst'],X.C.get('details31') or {},X.PL['inst']):      # un morceau de quai etait 70 cm trop haut (metre 1669) : tous au meme niveau
        L=[q for n in('gm_quai','gm_quai2') for q in I.get(n,[]) if q[2]>-100 and math.dist(q[:2],V[1700,:2])<65 and abs(mv(q[:2])[1][0])<8]
        for q in L: q[2]=q[2] if abs(q[2]-np.median([p[2] for p in L]))<.2 else float(np.median([p[2] for p in L]))
    Q=sorted((q for n in('gm_quai','gm_quai2') for q in X.C['inst'][n] if q[2]>-100),key=lambda q:abs(mv(q[:2])[1][0]))[:3];Q.sort(key=lambda q:mv(q[:2])[0][0])
    for q,n,du in((Q[0],'g4_nom_4',5.),(Q[-1],'g4_nom_4',-5.),(Q[1],'g4_horloge',4.)): a=math.radians(q[3]);J.met(n,q[0]+du*math.cos(a),q[1]+du*math.sin(a),q[2],q[3],genre='quai')
    # tunnels : parements et peau de brique
    for a,b in((780,938),(2140,2258)):
        for m,s in((a,0),(b,180)): x,y,z,cap=pt(m);J.met('g4_tete_tunnel',x,y,z,cap+s,genre='appui')
        n=round((b-a)/9.9)
        for i in range(n): x,y,z,cap=pt(a+(b-a)*(i+.5)/n);J.met('g4_anneau',x,y,z,cap+180*(i%2),genre='appui')
    # terminus : heurtoir, chateau d'eau, signal
    for m,s,g in((1.6,180,'VENT-DEBOUT'),(len(V)-2.6,0,'FORT-SILENCE')):
        x,y,z,cap=pt(m);J.met('gm_buttoir',x,y,z+DR-.33,cap+s,genre='voie');c,a,b=GARES[g][:3];m0=a+3.6 if g[0]=='V' else b-3.6
        # le chateau d'eau : la place plate la plus proche du bout du quai (a FORT-SILENCE le talus de la route nord mange la cour)
        K=[];B_=[J.boite(*p[:3],p[4]) for p in J.P if p[5]!='herbe' and math.dist(p[1:3],V[int(m0),:2])<80]
        for m1 in np.arange(a-9,b+9,1.):
            for v in(9.,8.5,10.,11.,12.,-6.,-7.,-8.):
                w=pt(m1,c*v);o=J.boite('gm_chateau',*w[:2],w[3]+(180 if c<0 else 0));h=[X.sol(*q) for q in o.exterior.coords]
                np.ptp(h)<.35 and not any(o.buffer(.4).intersects(q) for q in B_) and X.route(*w[:2])[0]>4.4 and K.append((abs(m1-m0)+abs(v-9)+(4 if v<0 else 0),w))
        if K: w=min(K,key=lambda k:k[0])[1];J.met('gm_chateau',*w[:2],X.sol(*w[:2]),w[3]+(180 if c<0 else 0),genre='sol')
        else: J.rap.setdefault('sans chateau d eau',[]).append(g)
    for g,(c,a,b,*_) in GARES.items():
        for m,s in((a-18,180),(b+16,0)):
            if 8<m<len(V)-8 and not any(p<m<q for p,q in LI['ponts']) and all(abs(m-q[0])>7 for q in LI['croisements']): w=pt(m,-c*3.1);J.met('gm_signal',*w[:2],X.sol(*w[:2]),w[3]+s,genre='sol')
    # ravitaillement a FORT-SILENCE et voie morte de l'ouest
    morte(J);J.rap['nappes']=len(F)
    if os.path.exists(X.P+'m2_voies.bin.gz'): pr.ecrit(X.P,F)
    json.dump(J.co,open(ICI+'coffres.json','w'),ensure_ascii=False);X.rap4=J.rap;X.pose4=J.P;X.ch4=CH;return J
def morte(J):
    X=J.X;A=np.array(json.load(open(S+'train/ancienne.json')))[550:1751];t=np.gradient(A[:,:2],axis=0);q=lambda m:(A[int(m),0],A[int(m),1],A[int(m),2],math.degrees(math.atan2(t[int(m),1],t[int(m),0])));rg=np.random.default_rng(44);r=~np.char.startswith(X.Vn.astype(str),'RAIL')  # ni la ligne, ni la voie morte elle-meme
    TR=cKDTree(X.V[r][:,:2])
    lib=lambda x,y,l=8:(lambda d,k:d-X.V[r][k,2]>l)(*TR.query((x,y)));plat_=lambda m:abs(X.sol(A[int(m),0],A[int(m),1])+.4-A[int(m),2])<.45
    RO=[o for o in X.O if o[3].startswith(('rocher','entrepot','rp_','ch_'))]
    for m,s in((1.6,180),(1198,0)): x,y,z,a=q(m);J.met('gm_buttoir',x,y,z,a+s,genre='voie')
    bon=[m for m in range(20,1180,2) if lib(*q(m)[:2],14) and all(plat_(m+k) for k in(-7,0,7)) and all(math.hypot(o[0]-q(m)[0],o[1]-q(m)[1])>min(o[2],6)+7.2 for o in RO)];J.rap['voie morte']=(len(bon),'m2 de voie possible');ch=[]
    def coin(m,c):       # emprise du poste : x -9,2..3,2, y -0,4..4,6, la voie vers -y
        x,y,_,a=q(m);h=a+(180 if c<0 else 0);C_,S_=math.cos(math.radians(h)),math.sin(math.radians(h));w=(x-t[m,1]*6.*c,y+t[m,0]*6.*c);f=lambda u,v:(w[0]+u*C_-v*S_,w[1]+u*S_+v*C_);return w,h,f(-3.,2.1),[X.sol(*f(u,v)) for u in(-9,-3,3) for v in(0,4.5)]
    K=[]
    for m in range(16,1184,3):
        for c in(1,-1):
            w,h,ce,so=coin(m,c)
            if np.ptp(so)<1.3 and abs(np.mean(so)-A[m,2])<1.6 and X.libre(*ce,6.6,.2,2.): K.append((abs(m-172),w,h,max(so[2:]),m))
    if K: _,w,h,zz,m=min(K);ch.append(m);J.met('g4_poste',*w,zz+.1,h,genre='appui')      # d'abord : il n'a que 6 places, les wagons en ont 78
    else: J.rap.setdefault('refus morte',[]).append('g4_poste')
    for but,n in((140,'g4_wagon'),(152,'br_wagon_citerne_b'),(430,'br_wagon_charbon_b'),(700,'g4_wagon'),(712,'br_wagon_charbon'),(880,'g4_draisine')):
        c=[m for m in bon if all(abs(m-k)>13 for k in ch)]
        if not c: J.rap.setdefault('refus morte',[]).append(n);continue
        m=min(c,key=lambda k:abs(k-but));ch.append(m);x,y,z,a=q(m);J.met(n,x,y,z+DR,a,genre='voie')
        if n=='g4_wagon': J.co.append([round(x+2.6*math.cos(math.radians(a)),2),round(y+2.6*math.sin(math.radians(a)),2),round(z+DR+1.14,2),round(a%360),'VOIE MORTE'])
    n0=len(J.P)
    for m in range(6,1194,3):        # herbe et arbustes entre les rails, plus serres loin des routes et des wagons
        x,y,z,a=q(m)
        if not lib(x,y,4) or any(abs(m-k)<8 for k in ch) or not plat_(m) or rg.random()<.45: continue
        w=(-t[m,1],t[m,0]);d=rg.choice([0,0,-1.5,1.5,1.9,-2.1])+rg.uniform(-.2,.2);xy=(x+w[0]*d,y+w[1]*d);J.met(str(rg.choice(HERBES)),*xy,X.sol(*xy)-.05,rg.uniform(0,360),float(rg.uniform(.45,.85)),genre='herbe')
    J.rap['herbes']=len(J.P)-n0
HERBES=['buisson_0','buisson_1','buisson_3','buisson_roux','buisson_or']
