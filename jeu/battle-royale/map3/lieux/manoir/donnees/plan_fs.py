"""plan_fs.py : le plan cote de FORT-SILENCE. Repere local u est, v nord, origine (10,820) ; z 0 = altitude mediane du plateau. Lance seul : lignes de tir a plat."""
import math,sys
O=(10.,820.);W=lambda u,v:(u+O[0],v+O[1]);L=lambda x,y:(x-O[0],y-O[1])
DON=(2.,4.);RD,RI,RC=19.,9.5,12.9;ZD=[.3,4.3,8.3,12.3]      # la grande tour : rayon dehors, cour, cloison ; niveaux
HR,EPR=5.,2.6                                                # chemin de ronde, epaisseur du mur
# le mur d'enceinte, sens direct : (u,v) des coins (face dehors)
MUR=[(10.,-60.),(40.,-47.),(57.,-20.),(60.,10.),(46.,40.),(18.,55.),(-14.,52.),(-42.,38.),(-58.,8.),(-50.,-32.),(-10.,-62.)]
TOURS=dict(se=dict(c=(40.,-47.),ape=5.4,Z=[.1,5.,9.4],n=16,toit='creneaux'),est=dict(c=(59.,10.),ape=4.9,Z=[.1,5.,9.2],n=6,toit='tuiles'),nord=dict(c=(18.,54.),ape=4.6,Z=[.1,5.,9.4,13.8],n=8,toit='hourd'),nw=dict(c=(-42.,38.),ape=6.2,Z=[.1,5.],n=12,toit='ruine'))
for _i,_k in((1,'se'),(3,'est'),(5,'nord'),(7,'nw')): _c=TOURS[_k]['c'];_l=math.dist(_c,DON);MUR[_i]=(_c[0]+(_c[0]-DON[0])*1.5/_l,_c[1]+(_c[1]-DON[1])*1.5/_l)
PORTE=(0.,-61.,5.7);BASTION=(-46.,-29.,7.5)                  # chatelet (u,v,tour) ; terre-plein du coin sud-ouest
BRECHE=(2,11.,20.)                                           # troncon 2 (57,-20)->(60,10), entre ces abscisses
CASERNE=(-6.,39.5,6.,11.,4.4);CHAP=(-31.2,24.,100.,7.2,4.3)   # u,v,tour,demi-longueur,demi-largeur
N1=(-27.,1.6);N3=(20.5,27.);PW=(-55.2,-6.);PN=(MUR[4][0]+(MUR[5][0]-MUR[4][0])*.4786,MUR[4][1]+(MUR[5][1]-MUR[4][1])*.4786)     # noeuds des couloirs, sorties ouest et nord-est
PM=(-41.6,-2.4);PQ=(26.6,37.2)                                # puits de lumiere au milieu des couloirs
ZT=-3.7
COULOIRS=[(DON,N1),(N1,PM),(PM,PW),(DON,N3),(N3,PQ),(PQ,PN)]
REFENDS=[((15.2,-10.),(37.,-42.5),3.6),((-16.,-3.5),(-24.,-22.),3.4),((-29.,-31.),(-33.,-52.),3.2),((-3.,-18.),(-9.,-43.),3.4),((22.,12.),(44.,15.),3.6),((38.,17.),(41.5,36.),3.),((9.,24.),(10.5,33.),4.8),((-38.,14.),(-54.,14.),3.2),((20.,-31.),(8.,-36.),3.),((34.,-14.),(52.,-15.5),3.2),((-7.6,22.6),(-9.,32.8),5.2),((29.2,-22.6),(33.,-28.4),5.)]   # murs de refend en ruine : de, a, hauteur
def rot(c,a,l): g=math.radians(a);return [(c[0]+x*math.cos(g)-y*math.sin(g),c[1]+x*math.sin(g)+y*math.cos(g)) for x,y in l]
PORTE_R={0:.55,1:.42,2:.55,3:.42,4:.55,5:.42,6:.55,7:.42,8:.55,9:.42,10:.2,11:None}      # where the way through each of them is
BAT=[['entrepot_fs_ronde',*DON,0.,0.,19.6,19.6],['entrepot_fs_caserne',*CASERNE[:2],0.,CASERNE[2],CASERNE[3]+.3,CASERNE[4]+.3],['entrepot_fs_chapelle',*CHAP[:2],0.,CHAP[2],CHAP[3]+.3,CHAP[4]+.3],['entrepot_fs_porte',*PORTE[:2],0.,PORTE[2],11.6,6.4]]+[['entrepot_fs_tour_%s'%k if t['n']!=4 else 'entrepot_fs_tour_'+k,*t['c'],0.,0.,t['ape']+.4,t['ape']+.4] for k,t in TOURS.items()]
if __name__=='__main__':
    import numpy as np
    from PIL import Image,ImageDraw
    k=4;X=lambda p:((p[0]+75)*k,(75-p[1])*k);I=Image.new('L',(150*k,150*k));d=ImageDraw.Draw(I);M=Image.new('L',I.size);ImageDraw.Draw(M).polygon([X(p) for p in MUR],fill=1)
    d.line([X(p) for p in MUR+MUR[:1]],fill=1,width=int(2.6*k))
    for b in BAT: d.ellipse([*X((b[1]-b[5],b[2]+b[5])),*X((b[1]+b[5],b[2]-b[5]))],fill=1) if 'ronde' in b[0] or 'tour' in b[0] else d.polygon([X(p) for p in rot(b[1:3],b[4],[(-b[5],-b[6]),(b[5],-b[6]),(b[5],b[6]),(-b[5],b[6])])],fill=1)
    for a,b,h in REFENDS:       # un passage de 2 m au tiers
        l=math.dist(a,b);f=lambda t:(a[0]+(b[0]-a[0])*t/l,a[1]+(b[1]-a[1])*t/l);g=l*.42
        d.line([X(a),X(f(g-1))],fill=1,width=3);d.line([X(f(g+1)),X(b)],fill=1,width=3)
    A=np.asarray(I)>0;J=(np.asarray(M)>0)&~A;P=np.argwhere(J[::12,::12])*12;n=72;lo=0;pl=set();mx=0
    for q,(y,x) in enumerate(P):
        for i in range(n):
            g=2*math.pi*i/n;t=np.arange(4,130*k);xx=(x+t*math.cos(g)).astype(int);yy=(y+t*math.sin(g)).astype(int);ok=(xx>=0)&(yy>=0)&(xx<A.shape[1])&(yy<A.shape[0]);xx,yy=xx[ok],yy[ok];h=np.nonzero(A[yy,xx])[0];D=(h[0] if len(h) else len(xx))/k;mx=max(mx,D)
            if D>45: lo+=1;pl.add(q)
    print('surface libre %d m2 | directions a plus de 45 m : %.2f %% | places concernees %.0f %% | pire %.0f m'%(J.sum()/k/k,100*lo/len(P)/n,100*len(pl)/len(P),mx))
    I.point(lambda v:v*255).save('../essai/plan.png')
