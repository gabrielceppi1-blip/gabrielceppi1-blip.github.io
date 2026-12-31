"""plan_rp.py : LES REPERES, trois scenes ; RP=aq (l'aqueduc), ob (l'observatoire), ci (le cinema). Repere (u, v) propre a chaque scene, z = 0 : ZL."""
import json,math,os
import numpy as np
SCENES=('aq','ob','ci');SC=os.environ.get('RP','aq');rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];rond=lambda r,n=16:[(round(r*math.cos(2*math.pi*k/n),3),round(r*math.sin(2*math.pi*k/n),3)) for k in range(n)]
ARBRES=[];BUIS=[]
# --- cotes de l'aqueduc
XT,ZT,PAS,UA,NBAIES,CASS=15.5,7.2,11.2,-62.,10,{2:(3,3),3:(4,3)}      # fond du canal, sol de la tour, travee, 1re pile, arches, arches tombees (morceaux gardes)
AO=205.                                                                 # vers ou regarde la lunette
CH=lambda u: -.02*(np.asarray(u,float)+38.)                             # le pre du cinema descend vers l'ecran
if SC=='aq':
    NOM,VIE="LE VIEIL AQUEDUC","aqueduc";O=(-140.,-496.);TOUR=30.;ZL=11.8
    BAT=dict(aqueduc=dict(u=0.,v=0.,a=0,z=0.,P=rc(-62.9,52.2,-1.5,1.5)),tour=dict(u=-66.2,v=0.,a=0,z=ZT,P=rc(-3.2,3.2,-3.2,3.2)),blocs=dict(u=-28.4,v=0.,a=0,z=0.,P=rc(-11.,11.,-6.5,7.5)))
    CHEMINS=[[(-66.2,4.2,ZT-.05),(-66.,6.6,7.0),(-58.5,10.8,4.9),(-48.5,12.6,2.3),(-39.,11.5,.5)]]
    DEPART=(-39.,11.5);NB=dict(tour=1,aqueduc=1);FL=dict(tour=(0.,XT-ZT),aqueduc=(XT,));COFFRE=[('tour',(2.05,-2.05,XT-ZT),135),('aqueduc',(5.4,-.45,XT),0)]
    AT={'pied des blocs':(-31.,8.5,None),'porte de la tour':(-66.2,3.7,ZT),'haut de la tour':(-64.6,0.,XT),'canal cote tour':(-50.,0.,XT),'pile du milieu':(-28.4,0.,XT),'planches':(-34.,0.,XT),'canal au milieu':(5.,0.,XT),'bout du canal':(50.,0.,XT),'haut du talus':(54.,0.,XT),'pied du talus':(73.,0.,None),'sous les arches':(-.4,0.,None),'abri sous l arche tombee':(-22.6,4.1,None)}
    OBJ=[];BUIS=[('buisson_0',-24.,9.5,1.),('buisson_1',-15.5,-5.2,.9),('buisson_or',30.,6.5,1.),('buisson_0',45.,-7.,1.2),('buisson_roux',-70.6,-6.4,.9),('rocher_1',-37.5,6.4,.8),('rocher_0',-19.,8.6,1.2)]
elif SC=='ob':
    NOM,VIE="L'OBSERVATOIRE","grande lunette";O=(456.,414.);TOUR=0.;ZL=45.2
    BAT=dict(rotonde=dict(u=0.,v=0.,a=AO,z=0.,P=rond(6.4)),maison=dict(u=17.,v=-8.5,a=-20.,z=0.,P=rc(-3.4,3.4,-2.7,2.7)),terrasse=dict(u=0.,v=0.,a=0.,z=0.,P=rc(-.1,.1,-.1,.1)))
    CHEMINS=[[(-32.,31.5,-7.7),(-21.,24.,-4.7),(-9.5,17.,-1.7),(-3.2,11.5,-.05),(-1.7,7.2,-.05)],[(-1.7,8.2,-.05),(8.6,4.4,-.05),(14.6,-4.4,-.05)]]
    DEPART=(-3.2,11.5);NB=dict(rotonde=2,maison=1);FL=dict(rotonde=(.06,4.),maison=(.06,));COFFRE=[('rotonde',(-4.7,1.6,.06),-70),('rotonde',(-3.4,-2.6,4.),130),('maison',(-2.4,1.7,.06),180)]
    _p=lambda a,r:(r*math.cos(math.radians(a+AO)),r*math.sin(math.radians(a+AO)))
    AT={'bas de l allee':(-30.,30.,None),'devant la porte':(-1.8,7.8,0.),'salle des cartes':(*_p(200,3.),.06),'coupole':(*_p(95,3.),4.),'balcon, porte':(*_p(112,7.1),4.),'balcon, cote lunette':(*_p(0,7.1),4.),'balcon, au soleil':(*_p(-60,7.1),4.),'maison du gardien':(17.,-8.5,.06),'banc':(-7.5,-8.,0.)}
    OBJ=[('cm_banc',-9.2,-4.6,0.,-63),('vt_banc',-3.2,-10.2,0.,-17),('ml_mb_globe',*[round(q,2) for q in _p(150,4.6)],.06,0),('ml_mb_grandbiblio',*[round(q,2) for q in _p(192,5.25)],.06,round(192+AO+90)%360),('ml_mb_table',*[round(q,2) for q in _p(215,2.75)],.06,round(215+AO+90)%360),('ml_mb_lit_fer',18.5,-10.1,.06,70),('cm_lampe',-6.1,9.7,None,0)]
    ARBRES=[('arbre_chene',21.,4.5),('arbre_bouleau',-14.5,13.5),('arbre_erable',25.,-15.)];BUIS=[('buisson_0',12.2,-13.,1.),('buisson_or',22.3,-5.2,.9),('buisson_1',-13.6,6.5,.9)]
else:
    NOM,VIE="LE GRAND ÉCRAN","cinéma en plein air";O=(330.,-540.);TOUR=0.;ZL=21.6;z_=lambda u:round(float(CH(u)),3)
    BAT=dict(ecran=dict(u=33.,v=0.,a=0,z=z_(35.),P=rc(-.4,4.6,-8.6,8.2)),cabine=dict(u=-20.,v=-8.,a=0,z=z_(-20.)+.02,P=rc(-2.3,2.3,-2.,2.)),buvette=dict(u=-20.,v=13.,a=0,z=z_(-20.)+.02,P=rc(-2.3,2.3,-3.8,3.8)),entree=dict(u=-34.,v=2.,a=0,z=z_(-34.),P=rc(-1.2,1.2,3.3,5.7)))
    CHEMINS=[[(-41.,2.,-.05),(-34.,2.,z_(-34)),(-14.,2.,z_(-14)),(24.,2.,z_(24))]]+[[(24.,2.,z_(24)),(31.,-10.4,z_(31)),(36.6,-10.4,z_(36))]]
    RANGS=(-5.4,4.,13.4);DEPART=(-30.,2.);NB=dict(ecran=1,cabine=1,buvette=1);FL=dict(ecran=(9.9,),cabine=(.06,),buvette=(.06,));COFFRE=[('ecran',(1.2,6.9,9.9),0),('cabine',(-1.5,1.35,.06),180),('buvette',(-.6,-3.25,.06),90)]
    AT={'entree':(-31.,2.,None),'premier rang':(9.,-2.,None),'dernier rang':(-11.,10.,None),'cabane de projection':(-20.6,-8.,z_(-20)+.08),'buvette':(-20.6,13.,z_(-20)+.08),'pied de l escalier':(36.9,-8.2,z_(35)),'palier 1':(36.3,-.8,z_(35)+3.3),'palier 2':(36.3,-7.8,z_(35)+6.6),'passerelle, gauche':(34.1,-6.5,z_(35)+9.9),'passerelle, droite':(34.1,6.5,z_(35)+9.9)}
    _v=lambda n,r,v:(n,RANGS[r]-3.6,v,None,0);OBJ=[_v('tv_citadine',0,-13.5),_v('vt_camionnette2',0,9.),_v('auto2_citadine_epave',1,-17.),_v('break_bleu',1,-7.5),_v('fourgon',1,15.),_v('gm_taxi2',2,-10.5),_v('auto2_berline_epave',2,8.)]
    OBJ+=[('rp_poteau',RANGS[r]-2.9,v,None,90) for r in(0,1,2) for v in((-10.6,-16.4,6.,12.) if r==0 else (-4.6,-12.2,8.,12.) if r==1 else (-7.6,-13.4,5.,11.))]+[('cm_banc',-16.2,8.2,None,-90),('vt_banc',-16.2,18.3,None,90),('ca_tablepique',-13.9,20.4,None,0)]
    ARBRES=[('arbre_chene',-27.,22.5),('arbre_erable',-28.,-20.),('arbre_bouleau',-31.,17.),('arbre_chene',-22.,-25.)]
_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR));W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
