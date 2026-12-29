"""scenes_ev.py : ce qui est pose autour de chaque construction, terrain, points de bots, coffres, controles. Lu par pose.py et par voir_scenes.py. Repere local de chaque scene (u, v)."""
import math,numpy as np
import plan_ev as EV
from plan_ev import nav,ZF,ZD,ZP,ZG
Z0=dict(z='o')
SC=dict(
 epave=[('epave',0,0,0,Z0),('ev_ancre',20.9,5.9,-62),('pr_filets',-10.5,11.6,176,dict(dz=-.12)),('pr_caisses2',6.6,8.6,14),('lc_barque',13.2,12.6,152),('ca_tonneau',-4.2,7.3,0),('ca_tonneau',-5.1,7.0,90),('ev_caisse',3.4,6.9,70)],
 cabane=[('cabane',0,0,0,Z0),('ca_buches',8.2,-2.6,0),('ca_billot',5.2,-4.6,20),('ml_mb_lit_fer',16.35,-1.35,0,dict(z='o',dz=EV.HB_)),('ml_mb_chaise',13.8,1.3,180,dict(z='o',dz=EV.HB_)),('ca_tonneau',10.4,3.3,0,dict(z='o',dz=EV.HB_)),('ev_panier_a',.9,3.45,0,dict(z='o',dz=EV.HA)),('ev_lanterne',13.25,2.15,0,dict(z='o',dz=EV.HB_+.78))],
 camp=[('ev_feu',0,0,0),('ev_tente_a',6.0,0,0),('ev_tente_b',.4,6.6,90),('ev_tente_c',-5.0,4.4,-42),('ev_tente_d',4.6,-6.0,127),('ev_rondin_a',-2.15,0,90),('ev_rondin_b',0,-2.15,0),('ev_canoe',-7.0,-1.7,82),('ca_tablepique',-2.6,-5.0,30),('ev_lanterne',-2.5,-4.9,0,dict(dz=.71)),('ev_glaciere',-1.0,-5.9,12),('ev_bagages',2.9,3.2,10),('ca_linge',5.6,6.0,-48),('ca_buches',-6.2,-7.0,58),('ev_panier_c',-3.9,-4.0,0)],
 ballon=[('ballon',0,0,0,Z0),('ev_bache',9.2,0,90),('ev_ventilo',5.2,-3.6,150),('vt_camionnette',3.4,11.2,0),('ev_remorque',-2.4,11.2,0),('ev_bombonnes',-.4,8.6,0),('ev_panier_a',2.2,-3.6,0),('ev_panier_b',2.9,-4.1,0),('ev_panier_c',1.5,-4.2,30),('ev_bagages',4.4,8.6,8)])
# coffres : u, v, z (None = sol), tour ; le devant du coffre regarde y - au tour 0
COF=dict(epave=[(*nav(-11.7,-1.35,ZP),90),(*nav(7.8,-2.9,ZF),180)],cabane=[(13.6,-2.02,EV.HB_,180)],camp=[(1.45,8.15,None,270)],ballon=[(.85,0,EV.NZ_,270)])
_g=lambda g,z,r=1.36:(r*math.cos(math.radians(g)),r*math.sin(math.radians(g)),z);G0=-76
ESC=[(-1.0,-3.9,None),(-.35,-2.3,None)]+[_g(G0+22*28*k/8,EV.HA*k/8) for k in range(9)]+[(-2.95,-.75,EV.HA)];ne=len(ESC)
CA=ESC+[(-2.9,2.9,5.),(0,2.95,5.),(2.95,2.9,5.),(2.95,0,5.),(2.9,-2.9,5.),(0,-2.95,5.),(6.75,0,5.6),(10.3,0,7.),(10.6,-.6,7.),(13.0,-.5,7.),(14.7,.9,7.),(10.6,-3.3,7.),(14.,-3.4,7.),(17.6,-3.3,7.),(17.7,3.4,7.),(11.,3.3,7.)]
PTS=dict(
 epave=([(0,9.,None),nav(0,3.4,ZF),nav(0,.6,ZF),nav(4.5,.5,ZF),nav(1.2,-2.5,ZF),nav(-1.9,-2.52,ZF+1.72),nav(-4.9,-2.5,ZD),nav(-5.5,.4,ZD),nav(-5.4,3.4,ZD),nav(-8.,3.47,ZP-1.3),nav(-10.5,3.4,ZP),nav(-10.5,1.,ZP),nav(-9.4,-.8,ZP),nav(-8.6,.7,ZD),nav(1.2,1.95,ZD),nav(4.,2.5,ZD),nav(7.9,2.6,ZD),nav(8.2,-2.,ZD),nav(11.3,-2.2,ZG),nav(13.6,.0,ZG)],[(0,1),(1,2),(2,3),(2,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,12),(7,13),(7,14),(14,15),(15,16),(16,17),(17,18),(18,19)],(0,)),
 cabane=(CA,[(i,i+1) for i in range(ne-1)]+[(ne-1,ne),(ne,ne+1),(ne+1,ne+2),(ne+2,ne+3),(ne+3,ne+4),(ne+4,ne+5),(ne+5,ne-1),(ne+3,ne+6),(ne+6,ne+7),(ne+7,ne+8),(ne+8,ne+9),(ne+9,ne+10),(ne+8,ne+11),(ne+11,ne+12),(ne+12,ne+13),(ne+13,ne+14),(ne+14,ne+15),(ne+15,ne+7)],(0,1)),
 camp=([(-1.3,1.6,None),(2.6,0,None),(6.0,0,None),(.4,3.4,None),(.4,6.6,None),(.4,9.8,None),(-3.8,-1.2,None),(2.,-3.4,None)],[(0,1),(1,2),(0,3),(3,4),(4,5),(0,6),(1,7)],(5,6,7)),
 ballon=([(-6.6,0,None),(-4.6,0,None),(-2.95,0,1.25),(-.9,0,2.5),(.2,-6.2,None),(0,6.4,None)],[(0,1),(1,2),(2,3)],(0,4,5)))
CONTR=dict(
 epave=[('cale',nav(0,1.,ZF),nav(-3.,1.,ZF),(0,10.),nav(4.5,.5,ZF),None),('timonerie',nav(-10.,-.6,ZP),nav(-3.,1.,ZF),(0,10.),nav(-8.6,.7,ZD),0),('gaillard',nav(12.,-2.2,ZG),nav(3.,1.,ZF),(0,10.),nav(4.,2.5,ZD),1)],
 cabane=[('plateforme basse',(-2.95,-.75,5.),(6.,0,1.5),(-1.,-4.6),(2.95,2.9,5.),None),('la cabane',(13.,-.5,7.),(6.,0,1.5),(-1.,-4.6),(17.6,-3.3,7.),0)],
 camp=[('tente creme',(6.0,0,None),(3.,2.,None),(-3.4,-1.4),(7.4,0,None),None),('tente verte',(.4,6.6,None),(3.,2.,None),(-3.4,-1.4),(.4,9.8,None),0)],
 ballon=[('nacelle',(-.7,0,2.5),(-2.,0,1.),(-7.4,0),None,0)])
TY=dict(n='Descente de la cabane',de=(18.0,-3.8,EV.HB_+3.5),L=46.,th=-45.)
s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def rect(U,V,x0,x1,y0,y1): return np.hypot(np.maximum(np.maximum(x0-U,U-x1),0),np.maximum(np.maximum(y0-V,V-y1),0))
def terrain(s,U,V,h,X,Y,dr,Q):
    """new heights, z of the object, and the paint (Q: the 12 layers, float). h: the ground of the moment; dr: distance to the edge of a road"""
    b=lambda l,p=0.:np.sin(X*l+Y*l*.6+p)*.5+np.sin(X*l*.5-Y*l*1.1+p*2)*.5
    def melange(w,d): 
        for i,v in d.items(): Q[i]=Q[i]*(1-w)+v*w
    if s=='epave':
        zo=1.4;r=h-zo;dq=rect(U,V,-16.5,14.5,-3.9,3.9);bab=np.clip(r,-.12,.7);tri=np.clip(r,-1.6,-.95)+.5*s01((U-4.)/6.);t=np.where(V>0,bab,tri)*1.;m=s01((V+4.4)/1.6);t=bab*m+tri*(1-m)+.05*b(.9)*(dq>1.5)
        w=1-s01((dq-1.2)/8.);n=r*(1-w)+t*w;pl=1.133+V*.1736-1.7+U*.035-.15;ins=(abs(V)<=4.45)&(U>-7.4)&(U<11.4);n=np.where(ins,np.minimum(pl,-.1),n)
        g=1-s01((rect(U,V,-19.5,-10.,-6.,2.5)-.6)/5.5);n=n*(1-g)+np.minimum(n,-.62-zo)*g;br=1-s01((rect(U,V,-2.2,2.2,4.45,7.5)-.2)/2.5);n=n*(1-br*(V>4.4))+(-.03)*br*(V>4.4)
        sw=(1-s01((dq-6.)/5.5+.18*b(.8)))*(X*0+1);melange(sw,{0:0,1:250,2:0,5:0,8:0,10:0,11:0,9:15*(b(2.1)>.6)});return n+zo,zo
    if s=='cabane':
        zo=float(np.average(h,weights=(np.hypot(U,V)<2.6)+1e-9));w=1-s01((np.hypot(U,V)-2.6)/3.5);n=h*(1-w)+(zo-.02)*w;p=np.maximum(1-s01((np.hypot(U,V+1.)-2.2-.6*b(1.3))/1.4),.8*(1-s01((np.hypot(U+5.8,V+2.6)-.9-.3*b(2.))/.8)));p=np.maximum(p,.7*(1-s01((np.hypot(U-6.,V+4.6)-1.3-.5*b(1.9))/1.2)));melange(p,{0:190,8:20,11:45,5:0,10:0});return n,zo
    if s=='camp':
        k=np.hypot(U,V)<9.;A=np.stack([U[k],V[k],U[k]*0+1],1);c=np.linalg.lstsq(A,h[k],rcond=None)[0];f=min(1.,.016/max(1e-6,math.hypot(c[0],c[1])));pl=(U*c[0]+V*c[1])*f+c[2];w=1-s01((np.hypot(U,V)-9.4)/5.5);n=h*(1-w)+pl*w;p=np.maximum(1-s01((np.hypot(U,V)-2.9-.7*b(1.2))/1.6),.75*(1-s01((np.hypot(U-.6,V-3.6)-1.2-.4*b(1.7))/1.2)));p=np.maximum(p,.7*(1-s01((rect(U,V,1.5,4.,-.7,.7)-.2-.3*b(2.))/.9)));p=np.maximum(p,.6*(1-s01((np.hypot(U+2.6,V+4.8)-1.6-.5*b(1.6))/1.)));melange(p,{0:200,8:15,11:35,5:0,10:0,1:0});return n,float(c[2])
    if s=='ballon':
        k=np.hypot(U,V)<10.5;zo=float(h[k].mean());w=1-s01((np.maximum(np.hypot(U,V)-10.6,rect(U,V,-4.5,6.5,9.8,12.6)*0+np.hypot(U,V)-10.6))/6.);w=np.maximum(w,1-s01((rect(U,V,-5.,6.8,9.6,12.8)-.3)/4.))*np.clip((dr-.2)/1.6,0,1);n=h*(1-w)+zo*w;tr=np.zeros(U.shape)
        for v0 in(10.35,12.05): tr=np.maximum(tr,(1-s01((abs(V-v0-.02*(U+4)**2*0)-.22-.08*b(2.3))/.35))*s01((7.2-U)/2.)*s01((U+16)/5.))
        p=np.maximum(.75*tr,.8*(1-s01((np.hypot(U+5.4,V)-.9-.4*b(1.8))/1.2)));melange(p,{0:175,8:35,11:60,5:0,10:0});return n,zo
