"""Plan cote de BRAISE-NOIRE, repere local (u, v) du lieu, centre et tour lus dans plan3.json.  python3 plan_br.py = controle : contour, route, relief, lignes de tir a plat."""
import json,math,os,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';P3=S+'equipes/terrain3/donnees/plan3.json';NOM='BRAISE-NOIRE'
_l=next(q for q in json.load(open(P3))['lieux'] if q['nom']==NOM);O=(_l['x'],_l['y']);TOUR=float(_l['tour']);_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c)
L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
# nom, u, v, tour, demi-u, demi-v (ronde : rayon)
BAT=[('entrepot_br_halle',-62,36,-8,23.4,13.4),('entrepot_br_bureaux',-14,79,14,11.4,6.6),('entrepot_br_chaufferie',-78,77,18,8.4,6.4),('entrepot_br_quai',-62,-14,5,14.,6.6),
 ('entrepot_br_cuve_1',34,17,0,8.,8.),('entrepot_br_cuve_2',55,8,0,6.,6.),('entrepot_br_cuve_3',77,20,0,10.,10.),('entrepot_br_cuve_4',98,10,0,5.2,5.2),('entrepot_br_cuve_5',114,-9,0,7.,7.),
 ('entrepot_br_tour',66,-34,12,5.4,5.8),('entrepot_br_pompes',98,-50,-17,7.4,5.4),('entrepot_br_bassin',20,60,0,11.,11.),
 ('cheminee_br_a',-53.5,72,0,2.8,2.8),('cheminee_br_b',-44,65,20,2.5,2.5),('cheminee_br_c',116,-74,10,2.3,2.3),
 ('entrepot_br_tuyau_a',-14,34,0,0,0),('entrepot_br_tuyau_b',42,-40,0,0,0),('entrepot_br_pont',-30,-44.5,90,0,0),('entrepot_br_rack',0,0,0,0,0)]+[('entrepot_br_dalle_'+k,0,0,0,0,0) for k in 'abcdef']+[('entrepot_br_rails',0,0,0,0,0)]
ROND=('cuve_','bassin');CUVES={1:(34,17,8.,9.),2:(55,8,6.,11.4),3:(77,20,10.,9.),4:(98,10,5.2,12.6),5:(114,-9,7.,7.8)}   # u,v,rayon,hauteur
TA=[(-17,51,0.),(-6,43,0.),(-2,31,0.),(-5,15,0.)]       # tuyau geant A : axe, points (u,v)
TB=[(20,-20,0.),(34,-26,0.),(43,-42,1.8),(58,-55,1.8)]    # tuyau geant B
RK=[(-37,14),(-13,6),(12,-4),(34,-6),(59.4,-35.4)]   # tuyaux en l'air sur portiques, h 6 m, avec chemin de service
EST=dict(cuve_1=0.,cuve_2=0.,cuve_3=1.8,cuve_4=1.8,cuve_5=1.9,tour=1.8,rack=0.,tuyau_a=0.,tuyau_b=0.)      # ces pieces se touchent : meme base, ecarts fixes (le terrain s'y plie)
HR=6.      # chemin de service des tuyaux en l'air, au-dessus de la base
BUTTES=[(48,38,9,3.4,2.4),(123,17,4.2,7,2.6),(84,-79,8,4.2,2.6),(-24,94,8,3.6,2.2),(24,-50,6,8,2.8),(-12,-31,7,4,2.2)]
# rues du dedans : (points, largeur) ; voie ferree ; bacs de retention des citernes
RUES=[([(-85,-49),(-86.5,-36),(-86,-10),(-84,8),(-66,12.5),(-42,8),(-35,18),(-34.6,46),(-36,62),(-33,70)],5.),([(-4.6,-49),(-2,-32),(2,-12),(8,6),(8.4,32),(5,50),(4,72)],4.8),([(60,-88),(61,-70),(78,-61),(83,-52),(80,-26),(66,-13.5),(40,-13.5),(14,-9.5),(2,-12)],4.8)]
RAIL=[(-97,-31),(-97,75)]
BACS=dict(A=[(22,2),(45,-2.6),(64.3,-2.6),(64.3,19),(50,30),(22,30)],B=[(64.3,5.5),(90,5.5),(90,33.5),(64.3,33.5)],C=[(90,1.5),(103.8,1.5),(103.8,-19.5),(124.5,-19.5),(124.5,2),(107,18.5),(90,18.5)])
PORTAILS=[(-86.4,-39.6,2.),(-3.3,-40.,-12.)]
RUE=5.5
def routes(D): return [[L(p[0],p[1]) for p in r['pts']] for r in D['routes'] if min(math.hypot(*L(p[0],p[1])) for p in r['pts'])<190]
def seg(u,v,a,b): d=(b[0]-a[0],b[1]-a[1]);t=max(0,min(1,((u-a[0])*d[0]+(v-a[1])*d[1])/(d[0]**2+d[1]**2+1e-9)));return math.hypot(u-a[0]-t*d[0],v-a[1]-t*d[1])
if __name__=='__main__':
    import numpy as np
    from scipy import ndimage as nd
    import lieu_br as LB
    D=json.load(open(P3));C=[L(*p) for p in _l['contour']];R=routes(D);dr=lambda u,v:min(seg(u,v,a,b) for r in R for a,b in zip(r,r[1:]));dans=lambda u,v:sum((a[1]>v)!=(b[1]>v) and u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1])+a[0] for a,b in zip(C,C[1:]+C[:1]))%2==1
    PR=S+'equipes/terrain3/pret/';K=json.load(open(PR+'m2_carte.json'));H,_=LB.lis_sol(PR+'m2_sol.bin.gz',K);h=lambda u,v:float(H[int(round(1280-W(u,v)[1])),int(round(W(u,v)[0]+1280))])
    for n,u,v,a,hu,hv in BAT:
        g=math.radians(a);Q=[(u+x*math.cos(g)-y*math.sin(g),v+x*math.sin(g)+y*math.cos(g)) for x in(-hu,0,hu) for y in(-hv,0,hv)];z=[h(*q) for q in Q];print(n[9:],'' if all(dans(*q) for q in Q) else 'DEHORS','route %.0f'%min(dr(*q) for q in Q),'z %.1f a %.1f'%(min(z),max(z)),end=' | ')
    print();[print(k,[(round(h(*p),1),round(dr(*p)),dans(*p)) for p in q]) for k,q in(('TA',TA),('TB',TB),('RK',RK))];print('relief tous les 30 m');[print(v,[round(h(u,v),1) if dans(u,v) else '--' for u in range(-120,135,20)]) for v in range(95,-105,-20)]
    # lignes de tir a plat (0,5 m) : tout ce qui depasse 1,7 m
    E=.5;u,v=np.meshgrid(np.arange(-135,135,E),np.arange(-108,106,E),indexing='ij');oc=np.zeros(u.shape,bool);De=np.array(LB.dedans(C,u,v))
    def boite(uu,vv,a,hu,hv): g=math.radians(a);oc[(abs((u-uu)*math.cos(g)+(v-vv)*math.sin(g))<=hu)&(abs(-(u-uu)*math.sin(g)+(v-vv)*math.cos(g))<=hv)]=True
    for n,uu,vv,a,hu,hv in BAT:
        if any(k in n for k in('tour','quai','pont','rack','bassin')): continue
        if 'cuve' in n: oc[np.hypot(u-uu,v-vv)<hu]=True
        elif hu: boite(uu,vv,a,hu,hv)
    for T in(TA,TB):
        for a,b in zip(T,T[1:]): boite((a[0]+b[0])/2,(a[1]+b[1])/2,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),math.dist(a[:2],b[:2])/2,1.9)
    for a,b,ra,rb,hh in BUTTES: oc[np.hypot((u-a)/ra,(v-b)/rb)<.62]=True
    HA=LB.hauts();[boite(q[1],q[2],q[4],*LB.EMP[q[0]]) for q in HA if q[0] in LB.EMP]
    P=np.argwhere(De&~oc);P=P[np.random.default_rng(1).choice(len(P),2500,False)];lo=0;pl=0;tot=0;W_=np.zeros((14,11))
    for i,j in P:
        k=0
        for d in range(72):
            t=np.arange(1,240);x=(i+t*math.cos(d*math.pi/36)).astype(int);y=(j+t*math.sin(d*math.pi/36)).astype(int);ok=(x>=0)&(y>=0)&(x<u.shape[0])&(y<u.shape[1]);x,y=x[ok],y[ok];b=np.argmax(oc[x,y]) if oc[x,y].any() else len(x);w=np.nonzero(De[x[:b],y[:b]])[0];L_=(w[-1]+1)*E if len(w) else 0;k+=L_>45
        lo+=k;tot+=72;pl+=k>0;W_[i//40,j//40]+=k
    print('LIGNES a plat de plus de 45 m : %.1f %% des directions, places %.2f'%(100*lo/tot,pl/len(P)),'obstacles hauts poses',len(HA));print('ou (u de -125 par 20, v de 95 vers le bas)');[print(int(-98+20*j),W_[:,j].astype(int).tolist()) for j in range(10,-1,-1)]
