"""lieu_mr.py : terrain, matieres du sol et objets de MAREE-BASSE. z = 0 : la promenade ; la plage descend de 5 degres jusqu a l eau, le terrain passe 7 cm sous le pavage."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_mr29 as PB').replace('from plan_vd import W','from plan_mr29 import W').replace("D+'pylib'","SC+'equipes/aerodrome/pylib'").replace("'VENT-DEBOUT'",'"BOTTE-D\'OR"'))
from shapely import affinity as AF
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:b['z'] for n,b in PB.BAT.items()};I=[];ARB=[];BUI=[];SHOP=[48.,6.4,None,180]
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
Z_=P9.surfaces(sh,AF);BIT_=Z_['ru'];AIRE_=Z_['da'];PAV=sh.union_all([BIT_,AIRE_]);BAT_=Z_['bat'];ZO=sh.union_all([PAV,BAT_.buffer(1.),Z_['plage'],sh.box(-51.,9.,-17.,16.6)]);_p=sh.points(U,V);dPA=sh.distance(PAV,_p);dBI=sh.distance(BIT_,_p);dBA=sh.distance(BAT_,_p);dED=sh.distance(PAV.boundary,_p);dZO=sh.distance(ZO,_p)
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();ZL=P9.ZL;h=h0-ZL;dr=droutes(G,_x,_y);pe=PB.pente(U,V);n1,n2=bruit(5.,1),bruit(2.2,2)
    prof=np.where(V>2.,pe-.02,P9.sable(V)+(.07*n1+.02*n2)*s01((-1.-V)/6.));w=np.maximum(s01((dZO-1.)/14.),s01((-60.-V)/12.));cible=prof*(1-w)+h*w
    cible=np.where(dPA<.05,np.where(dED>.75,-.07,-.05)+pe,cible);cible=np.where((dBA<.05)&(dPA<.05),-.12,cible);m=s01((dr-2.4)/2.2);HB=h*(1-m)+cible*m+ZL;q=(dBI<.5)&(dr>1.2);HB[q]=np.minimum(HB[q],(ZL+pe-.05)[q]);H[I0:I1,J0:J1]=HB
    FO.clear();FO.update(rue=BIT_,trot=sh.Polygon(),place=AIRE_,routes=None);NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));BATS[:]=[['entrepot_mr_'+n,b['u'],b['v'],b['z'],b['a']] for n,b in PB.BAT.items()]+[['entrepot_mr_sol',0.,0.,0.,0.]]
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(dZO<9.)&(dr>3.4)&(V>-74.);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.4);voie=1-s01((np.minimum(dPA,dBA)-.1)/.7);sab=s01((3.2-V)/2.4);nu=(1-voie)*(1-sab)
    te=t(3.,24,1.3,2.2);ga=t(2.4,25,1.5,2.3);ha=t(2.6,23,.9,1.6);use=np.exp(-((np.minimum(dPA,dBA)-.6)/.7)**2)*t(1.8,31,-.2,.9);te=np.maximum(te,use*.7);ga=np.maximum(ga,use*.5)
    for k_,v in {0:nu*(20+150*te),1:255*sab*(1-voie),2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*np.where(ha>.5,150+55*ha,112+16*n2)*(1-.75*te),11:nu*190*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    ton=np.where(dBI<.5,236,np.where(sab>.5,132,51));K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);I.extend([list(o) for o in PB.OBJ]);ARB.extend([P9.ARBRE[n],float(u),float(v),round(q.uniform(0,360))] for u,v,n in P9.ARBRES)
