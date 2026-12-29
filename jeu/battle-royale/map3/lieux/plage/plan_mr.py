"""plan_mr.py : MARÉE-BASSE, la plage (29 dec.). Repere (u, v) du lieu : u vers l'est, v vers la terre ; la mer est au sud (v negatif). z = 0 : la promenade (5,40 m au-dessus de la mer).
Trois couleurs : blanc creme, bleu passe, rouge. Reperes de loin : le phare (22 m) et le toit pointu au bout de la jetee. 4 constructions, le sable vide entre elles."""
import json,math,os
import numpy as np
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=="MARÉE-BASSE")
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=5.4;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
sable=lambda v:np.where(np.asarray(v,float)>1.,-.10,-.10-(1.-np.asarray(v,float))*.0838)      # la pente de la plage : 5 degres, l'eau vers v = -62
PY,DK=-92.,.06                                                                               # centre du pavillon (repere de la jetee), dessus du ponton
octo=lambda a,c=(0.,0.):[(c[0]+a/math.cos(math.pi/8)*math.cos(math.radians(45*k-22.5)),c[1]+a/math.cos(math.pi/8)*math.sin(math.radians(45*k-22.5))) for k in range(8)]
_o=octo(8.2,(0.,PY));_g=[(-3.2,0.),(-3.2,-33.4),(-5.6,-33.4),(-5.6,-46.),(-3.2,-46.),(-3.2,-83.7)]
BAT=dict(jetee=dict(u=0.,v=1.9,a=0,z=0.,P=_g+[_o[(3+k)%8] for k in range(8)]+[(-x,y) for x,y in _g[::-1]]),
 cabines=dict(u=-34.,v=13.4,a=0,z=0.,P=rc(-14.9,14.9,-1.9,1.6)),
 phare=dict(u=-74.,v=4.,a=0,z=0.,P=[(-11.,-3.3),(-3.1,-3.3),(-2.2,-3.9),(2.2,-3.9),(3.9,-2.),(3.9,2.),(2.2,3.9),(-2.2,3.9),(-3.1,3.3),(-11.,3.3)]),
 secours=dict(u=36.,v=-22.,a=0,z=-2.03,P=rc(-2.9,3.2,-3.,2.6)))
U_L=(58.,64.);V_L=31.2;ZR=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/route.json')) if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/route.json') else -.9
def pente(u,v):
    """the drive goes down to the real road, then dives just under it"""
    v=np.asarray(v,float);u=np.asarray(u,float);c=lambda t:np.clip(t,0,1);return (ZR*c((v-11.5)/14.)-.30*c((v-28.6)/2.6))*c((u-46.)/8.)
MURETS=[(-88.9,-88.4,-2.9,10.6),(-88.4,-80.6,-2.9,-2.4),(-88.4,-52.,10.1,10.6),(-16.,56.6,10.1,10.6),(65.4,66.5,10.1,10.6),(66.,66.5,2.4,10.1)]
def surfaces(sh,AF):
    ru=sh.box(U_L[0],9.,U_L[1],V_L);ru=sh.union_all([ru,sh.Polygon([(56.6,10.),(65.4,10.),(64.,12.),(58.,12.)])]);da=sh.union_all([sh.box(-66.,2.,66.,10.),sh.box(-88.4,-2.4,-65.9,10.1),sh.box(-50.6,9.9,-17.4,15.4)]);v=sh.Polygon()
    pos=lambda n:AF.translate(sh.Polygon(BAT[n]['P']),BAT[n]['u'],BAT[n]['v']);return dict(bat=sh.union_all([pos('cabines'),pos('phare')]),ru=ru.difference(da),da=da,bk=v,al=v,sp=v,plage=sh.box(-84.,-60.,84.,2.))
ARBRE=dict(sapin='sapin_n3',bouleau='arbre_bouleau',hetre='arbre_hetre');ARBRES=[(-57.,22.,'hetre'),(-43.,25.5,'bouleau'),(-26.,25.,'hetre'),(-9.,21.,'bouleau'),(14.,22.,'hetre'),(33.,20.5,'bouleau'),(47.,24.,'hetre'),(-84.,20.,'hetre')]
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
def _bistrot(g,R_=4.1,d=.63):
    """a round table in front of a window, two chairs along the wall"""
    c,s=math.cos(math.radians(g)),math.sin(math.radians(g));o=[('mr_gueridon',round(R_*c,3),round(PY+R_*s,3),DK,0)]
    for k in(1,-1): x,y=-s*k,c*k;o.append(('ml_mb_chaise',round(R_*c+d*x,3),round(PY+R_*s+d*y,3),DK,round(math.degrees(math.atan2(-x,y)),1)))
    return o
DEDANS=[];_a=lambda n,L_:DEDANS.extend((n,*q) for q in L_)
_a('jetee',[('cm_lampe',2.7,-13.,DK,90),('cm_lampe',-2.7,-27.,DK,-90),('cm_lampe',2.7,-57.,DK,90),('cm_lampe',-2.7,-71.,DK,-90),('cm_banc',4.95,-42.,DK,90),('cm_banc',-4.95,-42.,DK,-90),*[q for g in(45,135,315) for q in _bistrot(g)],('mr_parasol',5.2,PY-3.4,3.6,0),('mr_parasol',-5.2,PY-3.4,3.6,0)])
_a('phare',[('ml_mb_lit_fer',-9.9,1.9,.15,0),('ml_mb_table',-6.6,-.2,.15,0),('ml_mb_chaise',-7.4,1.72,.15,180),('ml_mb_bureau',-7.4,2.6,.15,0),('ml_mb_biblio_h',-8.35,-2.78,.15,180)])
DEHORS=[('cm_lampe',u,2.6,.05,0) for u in(-60.,-46.,-32.,-18.,-5.2,5.2,20.,36.,52.)]+[('cm_banc',u,9.5,.05,0) for u in(-8.,8.,24.,40.)]
for u in(-57.,-44.,-31.,-18.): DEHORS+=[('mr_parasol',u,-19.,None,0),('mr_transat',u-1.45,-21.5,None,0),('mr_transat',u+1.45,-21.5,None,0)]
DEHORS+=[('mr_barque',55.,-37.,None,4),('mr_barque2',63.,-37.,None,-3),('mr_barque',71.,-37.,None,5)]
def objets(): return [(n,*[round(k,3) for k in _loc(b,x,y)],z+BAT[b]['z'],(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES)
