"""parking_vt.py : une voiture (3,2 m de large au moins, 1,9 m de haut) peut-elle monter ? Lu dans les vrais blocs de choc du batiment et des objets poses dessus."""
import sys;sys.argv=[sys.argv[0],'../../final/pret3']
import verifie_vt as VV,plan_vt as PB,lieu_vt as LB,numpy as np,math,json
from scipy import ndimage as nd
H,S=VV.ouvre_sol();ZL=LB.refait(H,S,VV.G);VV.ZL=ZL
E=VV.E;b=PB.BAT['parking'];Q=LB.ZB['parking'];inst=[q for q in LB.I if math.hypot(q[1]-b['u'],q[2]-b['v'])<30]+[q for q in json.load(open('ajouts_vt.json')) if math.hypot(q[1]-b['u'],q[2]-b['v'])<34]
u,v,x,y,h,gz,V=VV.etat(inst,H,VV.G);g=math.radians(b['a']);X=(u-b['u'])*math.cos(g)+(v-b['v'])*math.sin(g);Y=-(u-b['u'])*math.sin(g)+(v-b['v'])*math.cos(g);k=lambda z:int(round((Q+z-VV.Z0)/E));terre=lambda z:gz>k(z)
prev=None
for n,z in enumerate(b['Z']):
    F=~(V[:,:,k(z+.45):k(z+1.9)].any(2)|terre(z+.45));sup=(V[:,:,k(z-.3):k(z+.1)+1].any(2))|(gz>=k(z-.45));F&=sup if n else True
    ok=nd.distance_transform_edt(F)*E>1.6;L,_=nd.label(ok);bas=ok&(abs(X+13.9)<1.2)&(abs(Y-10.1)<.8);haut=ok&(abs(X-11.9)<1.2)&(abs(Y-10.1)<.8);B_=set(L[bas])-{0};T_=set(L[haut])-{0}
    dehors=ok&(np.maximum(abs(X)-19,abs(Y)-12.5)>2.5)&(np.maximum(abs(X)-19,abs(Y)-12.5)<6);print('niveau',n,'pied de rampe libre',bool(B_),'arrivee libre',bool(T_),'pied et arrivee relies',bool(B_&T_),'relie dehors',bool(B_&(set(L[dehors])-{0})) if n==0 else '','surface roulable %.0f m2'%((ok&(abs(X)<19)&(abs(Y)<12.5)).sum()*E*E))
L=22.;print('rampe : longueur %.1f m, montee 3,0 m, pente %.1f %% (%.1f degres), largeur libre %.2f m entre bordures, hauteur sous dalle %.2f m'%(L,300/L,math.degrees(math.atan(3/L)),4.2-.16-.18,2.74))
# largeur libre mesuree sur la rampe
for n in range(3):
    w=[]
    for xx in np.arange(-10,8.1,2.):
        z=(xx+12)/22*3+b['Z'][n];m=(abs(X-xx)<.2)&(abs(Y-10.1)<3.);F=~V[:,:,k(z+.35):k(z+1.9)].any(2);yy=np.sort(Y[m&F]);a=[t for t in yy if abs(t-10.1)<3];lo=10.1;hi=10.1
        while any(abs(t-(lo-E))<E*.75 for t in a) and lo>7.5: lo-=E
        while any(abs(t-(hi+E))<E*.75 for t in a) and hi<12.6: hi+=E
        w.append(round(hi-lo,2))
    print('rampe',n,'largeur mesuree tous les 2 m',w)
