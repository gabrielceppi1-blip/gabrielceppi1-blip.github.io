"""plan_lc.py : LE LAC et sa petite ile (29 dec.). Repere (u, v) : u vers l'est, v vers le nord, centre (290, 330). z = 0 : la surface de l'eau (11,80 m).
Trois couleurs : pierre blonde, ardoise, vert bouteille ; touche vive : le rouge des barques. Reperes de loin : le clocher de l'ile et le grand chene."""
import json,math,os
import numpy as np
S_='/tmp/claude-0/s/676820219990/scratchpad/equipes/';O=(290.,330.);TOUR=0.;ZL=11.8
W=lambda u,v:(O[0]+u,O[1]+v);L=lambda x,y:(x-O[0],y-O[1]);rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def lisse(P,n=6):
    """a closed smooth curve through the points"""
    P=np.array(P,float);o=[];m=len(P)
    for i in range(m):
        a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for k in range(n): t=k/n;o.append(tuple(np.round(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3),2).tolist()))
    return o
RIVE=lisse([(60,9),(62,22),(59,38),(49,50),(31,53),(14,46),(1.4,49),(-13,50),(-28,46),(-42,39),(-54,27),(-61,12),(-62,-4),(-56,-19),(-45,-30),(-31,-38),(-18,-43),(-9,-44.5),(1,-42),(9,-34.5),(18,-27.5),(30,-29),(43,-33),(55,-26),(59.5,-9)],5)
ILE=lisse([(26,4),(23.5,13.5),(14,20),(2,21),(-8,17),(-13,8),(-12,-3),(-5,-10.5),(6,-13),(17,-11.5),(24,-5)],5)
# la riviere : memes points, hauteurs refaites entre les reperes 218 et 253 seulement (les bouts gardent la leur)
_R=[list(map(float,p)) for p in json.load(open(S_+'final/avant_lieux/pret3/m2_carte.json'))['riviere']];IA,I0_,I1_,IB=218,226,247,253
def riviere():
    s=[0.]
    for a,b in zip(_R,_R[1:]): s.append(s[-1]+math.dist(a[:2],b[:2]))
    o={}
    for i in range(IA+1,IB):
        if i<=I0_: z=_R[IA][2]+(ZL+.06-_R[IA][2])*(s[i]-s[IA])/(s[I0_]-s[IA])
        elif i<=I1_: z=ZL-.02
        else: z=ZL-.02+(_R[IB][2]-ZL+.02)*(s[i]-s[I1_])/(s[IB]-s[I1_])
        o[i]=[_R[i][0],_R[i][1],round(z,3)]
    return o
RZ=riviere();RIV=[(*L(*(RZ.get(i,_R[i]))[:2]),RZ.get(i,_R[i])[2]-ZL) for i in range(205,262)]      # local : u, v, hauteur de l'eau
GUE=(4.6,54.4);AP=21.                                                                         # le gue, l'angle du petit pont
DK,DP_,ZC=.7,.92,2.                                                                            # dessus du hangar et des pontons, de la passerelle, sol de la chapelle
BAT=dict(chapelle=dict(u=3.6,v=10.2,a=0,z=ZC,P=[(-5.3,-2.7),(0,-2.7),(0,-3.8),(9.2,-3.8),(9.2,3.8),(0,3.8),(0,2.7),(-5.3,2.7)]),
 hangar=dict(u=60.5,v=13.,a=0,z=DK,P=[(-7,-5),(6,-5),(6,5),(-7,5),(-7,-2.8),(-18,-2.8),(-18,-1.4),(-22.5,-1.4),(-22.5,-6.4),(-18,-6.4),(-18,-5)]),
 passerelle=dict(u=-38.,v=5.5,a=0,z=DP_,P=rc(-30.6,30.6,-.85,.85)),
 pontet=dict(u=-6.6,v=-50.,a=AP,z=1.,P=rc(-10.2,10.2,-1.,1.)),
 quai=dict(u=27.,v=3.,a=0,z=DK,P=rc(-7.,8.,-1.1,1.1)))
RAMPES=[[(71.5,20,.95),(75.5,6,4.),(78.5,-9,7.4),(82.,-23,10.9),(89.,-35,14.2)],[(-68,14,.95),(-72.5,26,3.9),(-75,40,7.3),(-75,54,10.6),(-70,70,13.4)]]
PLAGE_=(54.,-26.)
def objets():
    o=[('cm_banc',-66.6,-6.,None,-90),('cm_banc',30.,-36.6,None,180),('cm_banc',18.5,-6.6,None,155),('lc_barque',60.5,-27.5,None,38)]
    return o
SAULES=[(-46.3,-31.3,1.05,20),(-38.9,-35.6,.9,140),(-57.3,-20.,1.12,250),(-25.2,-42.3,.8,80)]
q_=np.random.default_rng(4)
ROSEAUX=[(-57.8+.2*k*k*.35+q_.uniform(-.8,.8),16.+2.*k+q_.uniform(-.6,.6)) for k in range(9)]
