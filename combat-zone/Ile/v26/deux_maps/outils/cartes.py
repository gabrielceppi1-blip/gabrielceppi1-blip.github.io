#!/usr/bin/env python3
"""The one program of the two maps: a table of shapes -> neuf/deux_data.js, the top views (SVG) and the checks.
x east, y north, z up (above the floor of the map), metres; angles turn to the left."""
import json,math,os,sys
import numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R=lambda v:round(v,3)
class Carte:
    def __init__(me,**k): me.P=[];me.G=[];me.k=k;me.cur=me.P
    def add(s,p): s.cur.append(p)
    # f: 1 stops bodies and bullets, 2 drawn (3 both, the usual)
    def box(s,m,x0,x1,y0,y1,z0,z1,f=3,yaw=0): s.add(['b',m,R((x0+x1)/2),R((y0+y1)/2),R((z0+z1)/2),R(x1-x0),R(y1-y0),R(z1-z0),yaw,f])
    def bx(s,m,x,y,z,w,h,t,yaw=0,f=3): s.add(['b',m,R(x),R(y),R(z+t/2),R(w),R(h),R(t),yaw,f])
    def cyl(s,m,x,y,z,r,h,n=20,axis='z',r2=None,f=3): s.add(['c',m,R(x),R(y),R(z),R(r),R(r if r2 is None else r2),R(h),n,axis,f])
    def wedge(s,m,x0,x1,y0,y1,z0,z1,up,f=1): s.add(['w',m,x0,x1,y0,y1,z0,z1,up,f])
    def group(s,**g):
        g['P']=[];s.G.append(g);s.cur=g['P']
    def end(s): s.cur=s.P
    def stairs(s,m,x0,x1,y0,y1,z0,z1,up):
        """visible steps, and the slope one walks on (the same line, nothing hidden beyond it)"""
        along=(x0,x1) if up in('e','w') else (y0,y1);L=along[1]-along[0];n=max(2,int(math.ceil((z1-z0)/.2)))
        for i in range(n):
            a=along[0]+L*i/n;b=along[0]+L*(i+1)/n;j=i if up in('e','n') else n-1-i;top=z0+(z1-z0)*(j+1)/n
            if up in('e','w'): s.box(m,a,b,y0,y1,top-.12,top,f=2)
            else: s.box(m,x0,x1,a,b,top-.12,top,f=2)
        s.wedge(m,x0,x1,y0,y1,z0,z1,up,f=1)
        for q in ((y0,y0+.07),(y1-.07,y1)) if up in('e','w') else ((x0,x0+.07),(x1-.07,x1)):
            if up in('e','w'): s.wedge('fer',x0,x1,q[0],q[1],z0-.02,z1-.14,up,f=2)
            else: s.wedge('fer',q[0],q[1],y0,y1,z0-.02,z1-.14,up,f=2)
    def rail(s,x0,y0,x1,y1,z,m='fer'):
        L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));n=max(1,int(L/1.4))
        s.bx(m,(x0+x1)/2,(y0+y1)/2,z+.95,L,.07,.08,a);s.bx(m,(x0+x1)/2,(y0+y1)/2,z+.52,L,.05,.05,a)
        for i in range(n+1): t=i/n;s.bx(m,x0+(x1-x0)*t,y0+(y1-y0)*t,z,.08,.08,1.0,a)
    def wall(s,m,x0,y0,x1,y1,h,z=0,t=.4,doors=(),cop=None):
        """a wall from one point to another; doors: (from, to, sill, lintel) along it"""
        L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L;a=math.degrees(math.atan2(uy,ux))
        def seg(u0,u1,za,zb):
            if u1-u0<.02 or zb-za<.02:return
            c=(u0+u1)/2;s.bx(m,x0+ux*c,y0+uy*c,za,u1-u0,t,zb-za,a)
        u=0
        for d0,d1,sill,lin in sorted(doors):
            seg(u,d0,z,z+h);seg(d0,d1,z,z+sill);seg(d0,d1,z+lin,z+h);u=d1
            c=(d0+d1)/2;s.bx('bois_sombre',x0+ux*c,y0+uy*c,z+lin-.001,d1-d0+.3,t+.06,.18,a,f=2)
        seg(u,L,z,z+h)
        if cop: s.bx(cop,(x0+x1)/2,(y0+y1)/2,z+h,L+.1,t+.14,.14,a)

# ====================================================================================================== LA FONDERIE
def fonderie():
    c=Carte(id='fonderie',t='La Fonderie',s='Val-Cendré · la dernière coulée, fin de journée',n=10,half=16,
        lim=[[-16,-16],[16,-16],[16,16],[-16,16]],A=[-13,-13.6],B=[13,13.6],sites=[[-11,-5.5],[11,5.5]])
    H=16
    c.floor=[(-16,16,-16,16,0,'sol_fonte')]
    # the hall: brick walls with pillars, an open roof of iron trusses
    for x0,y0,x1,y1 in ((-H,-H,H,-H),(H,-H,H,H),(H,H,-H,H),(-H,H,-H,-H)):
        c.wall('brique',x0,y0,x1,y1,5.6,t=.5,cop='pierre')
        for i in range(1,8):
            t=i/8;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;nx=-x*.0 ;c.bx('brique_noire',x*(1-.28/H) if abs(x)==H else x,y*(1-.28/H) if abs(y)==H else y,0,.7,.7,5.9)
        a=math.degrees(math.atan2(y1-y0,x1-x0))
        for i in range(8):  # tall windows lit by the evening, painted on the wall
            t=(i+.5)/8;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
            c.bx('vitre_soir',x*(1-.27/H) if abs(x)==H else x,y*(1-.27/H) if abs(y)==H else y,2.6,2.0,.05,2.2,a,f=2)
    for y in (-11,-5.5,0,5.5,11):
        c.box('fer',-H,H,y-.09,y+.09,6.1,6.3,f=2);c.box('fer',-H,H,y-.06,y+.06,7.0,7.12,f=2)
        for i in range(16): c.bx('fer',-15+2*i,y,6.3,.08,.08,.75,f=2)
    # two furnaces, one the half turn of the other: brick stack, iron bands, a mouth that glows
    for sx in (1,-1):
        fx,fy=-10*sx,4.5*sx
        c.box('brique',fx-2,fx+2,fy-2,fy+2,0,2.3)
        c.cyl('brique_noire',fx,fy,2.3,1.75,2.6,24,r2=1.25);c.cyl('brique',fx,fy,4.9,1.25,3.4,24,r2=.9);c.cyl('fer',fx,fy,8.3,1.0,.5,24,f=2)
        for k in range(9): c.cyl('fer',fx,fy,2.4+k*.62,1.82-k*.105 if k<4 else 1.34-(k-4)*.075,.09,32,f=2)
        for k in range(40):
            a=k*math.pi*2/40
            for z in (2.46,4.94): c.bx('fer_clair',fx+1.8*math.cos(a) if z<3 else fx+1.33*math.cos(a),fy+1.8*math.sin(a) if z<3 else fy+1.33*math.sin(a),z,.09,.09,.09,math.degrees(a),f=2)
        ex=fx+2*sx
        c.box('fonte_vive',min(ex,ex+.04*sx),max(ex,ex+.04*sx),fy-.75,fy+.75,.45,1.35,f=2)
        for k in (-.9,.9): c.bx('fer',ex+.07*sx,fy+k,.3,.14,.3,1.25)
        c.bx('fer',ex+.09*sx,fy,1.4,.18,2.1,.22);c.bx('fer',ex+.3*sx,fy,0,.6,2.1,.3)
        for k in range(7): c.bx('fer',ex+.06*sx,fy-.6+k*.2,.45,.05,.04,.9,f=2)
        c.cyl('fer',fx,fy,5.0,.22,5.0,12,axis='z',f=2)
    # moulds: stacks of iron frames filled with black sand
    def mould(x,y,n=2,yaw=0,w=1.5,h=1.5):
        for i in range(n):
            z=i*.75;c.bx('sable',x,y,z,w-.1,h-.1,.66,yaw);c.bx('fer_rouille',x,y,z,w,h,.12,yaw);c.bx('fer_rouille',x,y,z+.6,w,h,.12,yaw)
            a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a)
            for u,v in ((-1,-1),(1,-1),(1,1),(-1,1)):
                c.bx('fer_rouille',x+u*w/2*ca-v*h/2*sa,y+u*w/2*sa+v*h/2*ca,z,.13,.13,.74,yaw)
                c.cyl('fer_clair',x+u*(w/2+.02)*ca-v*(h/2-.3)*sa,y+u*(w/2+.02)*sa+v*(h/2-.3)*ca,z+.3,.07,.14,8,f=2)
    for sx in (1,-1):
        P=lambda x,y:(x*sx,y*sx)
        # the screen before each start: two stacks with a gap, open at both ends
        for x,y,n,w in ((-13,-9.8,3,2.2),(-9.4,-10.4,3,1.6),(-6.2,-12.6,3,1.6),(-1.6,-13.4,2,1.5),(3.4,-12,3,1.7),(8.2,-13.6,2,1.5),(9.6,-9.4,3,2.0),(-4.6,-7.2,2,1.5),(5.2,-6.2,3,1.5),(-13.4,-2.4,2,1.6),(-6.4,-6.6,3,1.6),(-6.4,-1.0,1,1.4),(13.2,-12.0,2,1.4)):
            c_=P(x,y);mould(c_[0],c_[1],n,0,w,1.5 if w<2 else 1.3)
        # ladles: a great pot on two cheeks, the melt still red inside
        x,y=P(-2.4,-9.4)
        c.cyl('fer_rouille',x,y,.35,.72,1.35,28,r2=.98);c.cyl('fer',x,y,.55,.84,.12,28);c.cyl('fer',x,y,1.55,1.04,.16,28);c.cyl('fonte_vive',x,y,1.62,.86,.06,28,f=2)
        for k in (-1.12,1.12): c.bx('fer',x+k,y,0,.18,.9,1.35);c.cyl('fer_clair',x+k*.94,y,1.2,.14,.24,12,axis='x')
        c.bx('fer',x,y,0,2.2,.6,.3)
        # an ingot pile and two low benches
        x,y=P(11.6,0.2)
        for i in range(3):
            for k in range(4-i): c.bx('fer_clair',x,y-.9+k*.6+i*.3,i*.34,1.3,.5,.32)
        x,y=P(-7.6,8.8);c.bx('bois_sombre',x,y,.82,2.6,1.0,.14);c.bx('fer',x-1.1,y,0,.16,.9,.82);c.bx('fer',x+1.1,y,0,.16,.9,.82);c.bx('fer_rouille',x-.5,y,.96,.5,.4,.3);c.bx('sable',x+.5,y,.96,.7,.6,.22)
    # the gantry: a deck at 3 m over the middle, one climbs at both ends
    c.box('tole',-1.05,1.05,-5.2,5.2,2.86,3.0)
    for k in range(27): c.box('fer',-1.05,1.05,-5.2+k*.4,-5.2+k*.4+.05,3.0,3.012,f=2)
    for y in (-5.1,0,5.1):
        for x in (-1.0,1.0): c.bx('fer',x,y,0,.18,.18,2.86) if y else None
    for x in (-1.0,1.0):
        c.rail(x,-5.2,x,5.2,3.0);c.box('fer',x-.06,x+.06,-5.2,5.2,2.62,2.86)
    c.stairs('tole',-1.0,1.0,-10.0,-5.2,0,3.0,'n');c.stairs('tole',-1.0,1.0,5.2,10.0,0,3.0,'s')
    # the conveyor: two lengths of roller table that do not line up; the covers slide on them
    for sx,(x0,x1),y in ((1,(-8.4,-1.6),-2.6),(-1,(1.6,8.4),2.6)):
        c.box('fer',x0,x1,y-.75,y-.6,.0,1.05);c.box('fer',x0,x1,y+.6,y+.75,.0,1.05);c.box('fer_rouille',x0,x1,y-.6,y+.6,.55,.8)
        c.box('fer',x0,x0+.15,y-.6,y+.6,0,1.05);c.box('fer',x1-.15,x1,y-.6,y+.6,0,1.05)
        n=int((x1-x0)/.34)
        for i in range(n): c.cyl('fer_clair',x0+.25+i*.34,y,.92,.11,1.2,14,axis='y',f=2)
        c.box('fer',x0,x1,y-.6,y+.6,.8,.92,f=1)
        for i in range(2):
            c.group(type='slide',a=[x0+1.0,y],b=[x1-1.0,y],v=.45,phase=i*.5+(0 if sx>0 else .25),name='couvercle%d%d'%(sx>0,i),span=[x1-x0-2.0,1.2])
            # a mould cover standing in its cradle: a thick iron plate with ribs
            c.bx('fer_rouille',0,0,1.08,1.7,.34,1.25)
            for k in (-.6,0,.6): c.bx('fer',k,0,1.1,.12,.46,1.2)
            c.bx('fer',0,0,2.33,1.8,.44,.12);c.bx('fer',0,0,1.04,1.9,1.05,.1)
            for k in (-.7,.7): c.cyl('fer_clair',k,0,2.45,.09,.16,10)
            c.end()
    # small things of ours
    c.o=("fut -14.9 6.6 0;fut -14.2 7.1 30;fut 14.9 -6.6 0;fut 14.2 -7.1 30;caisse -14.8 14.6 10;caisse 14.8 -14.6 10;caisse_b -13.7 14.9 40;caisse_b 13.7 -14.9 40;"
         "caisse_b 6.6 9.4 12;caisse_b -6.6 -9.4 12;tonneaux 14.4 2.8 90;tonneaux -14.4 -2.8 90;tuyaux -5 14.7 0;tuyaux 5 -14.7 0;jerrican -2.6 6.4 20;jerrican 2.6 -6.4 20")
    c.glow=[[-7.9,4.5,.8,5.5],[7.9,-4.5,.8,5.5],[-2.4,-9.4,1.6,2.6],[2.4,9.4,1.6,2.6]]
    return c

# ====================================================================================================== LE MOULIN
def moulin():
    c=Carte(id='moulin',t='Le Moulin',s='Val-Cendré · un matin clair d’automne, sur le bief',n=12,half=23,
        lim=[[-22.5,-17],[22.5,-17],[22.5,17],[-22.5,17]],A=[-20,0],B=[20,0],sites=[[-12,2],[13,-4]])
    X,Y=22.5,17
    c.floor=[(-X,-2,-Y,Y,0,'herbe_terre'),(2,X,-Y,Y,0,'herbe_terre'),(-2,2,-Y,Y,-.55,'lit')]
    c.decals=[(-X,-2,9.2,13,'paves'),(2,X,9.2,13,'paves'),(-16,-6,-6.5,8.5,'plancher'),(7,19,-11,4,'sciure'),(-6,-2,-7,-3,'paves'),(2,6,-7,-3,'paves')]
    # the canal: stone banks; knee-deep water; slopes where the boards cross and at the south end
    for x in (-2,2):
        s_=1 if x>0 else -1
        for a,b in ((-Y,-14.5),(-11.9,-5.5),(-3.5,9.2),(12.8,Y)):
            c.box('pierre_taille',min(x,x+.35*s_),max(x,x+.35*s_),a,b,-.55,.06)
        c.box('pierre_taille',min(x,x+.35*s_),max(x,x+.35*s_),9.2,12.8,-.55,-.02)
    # ramps out of the water (set into the canal)
    for a,b in ((-5.5,-3.5),(-14.5,-11.9)):
        c.wedge('planches',-2.0,-.8,a,b,-.55,0,'w',f=3);c.wedge('planches',.8,2.0,a,b,-.55,0,'e',f=3)
        for x in (-2,2): pass
    for i in range(6): c.box('planches_mouillees',-.8+i*.27,-.8+i*.27+.24,-5.4,-3.6,-.34,-.26)
    c.box('planches_mouillees',-.8,.8,-5.4,-3.6,-.55,-.34)
    c.water=[(-2,2,-Y,Y,-.12)]
    # outer walls, the canal comes in and leaves through iron grilles
    for y in (-Y,Y):
        c.wall('pierre',-X,y,-2,y,2.7,t=.55,cop='pierre_taille');c.wall('pierre',2,y,X,y,2.7,t=.55,cop='pierre_taille')
        for i in range(17): c.bx('fer',-2+i*.25,y,-.55,.07,.07,3.0)
        for z in (.1,2.2): c.box('fer',-2,2,y-.05,y+.05,z,z+.08)
    for x in (-X,X): c.wall('pierre',x,-Y,x,Y,2.7,t=.55,cop='pierre_taille')
    # ---- the stone bridge (north)
    c.box('pierre',-2.0,2.0,9.4,12.6,-.12,0.0)
    for x in (-1.5,1.5): pass
    for y in (9.4,12.45):
        c.box('pierre',-2.6,2.6,y,y+.15,0,.95);c.box('pierre_taille',-2.7,2.7,y-.04,y+.19,.95,1.07)
    for i in range(13):
        a=math.pi*i/12;c.bx('pierre_taille',-1.8*math.cos(a),9.45,-.55+.45*math.sin(a),.34,.12,.14,f=2)
    # ---- the mill (west): stone, ground floor and a loft at 3 m under the roof
    Mx0,Mx1,My0,My1=-16,-6,-6.5,8.5
    door=lambda a,b:(a,b,0,2.3)
    win=lambda a,b:(a,b,1.0,2.1)
    c.wall('pierre',Mx0,My0,Mx1,My0,3.0,doors=[door(2.0,3.8),win(7,8.2)])
    c.wall('pierre',Mx1,My0,Mx1,My1,3.0,doors=[door(1.2,3.0),win(6,7.2),door(12.0,13.8)])
    c.wall('pierre',Mx1,My1,Mx0,My1,3.0,doors=[door(6.2,8.0),win(2,3.2)])
    c.wall('pierre',Mx0,My1,Mx0,My0,3.0,doors=[door(2.0,3.8),win(6.5,7.7),door(11.2,13.0)])
    # loft floor, with the stair well along the west wall
    c.box('plancher',-16,-6,-6.5,-1.2,2.86,3.0);c.box('plancher',-14.2,-6,-1.2,4.2,2.86,3.0);c.box('plancher',-16,-6,4.2,8.5,2.86,3.0)
    c.stairs('planches',-15.75,-14.3,-1.2,4.2,0,3.0,'n')
    c.rail(-14.2,-1.2,-14.2,3.6,3.0,'bois_sombre');c.rail(-15.7,-1.2,-14.2,-1.2,3.0,'bois_sombre')
    # loft walls, low gables, windows one can shoot from
    c.wall('pierre',Mx0,My0,Mx1,My0,1.9,z=3,doors=[(2.0,3.4,.95,1.9),(6.6,8.0,.95,1.9)])
    c.wall('pierre',Mx1,My0,Mx1,My1,1.9,z=3,doors=[(2.0,3.4,.95,1.9),(10.2,11.8,0,1.9)])
    c.wall('pierre',Mx1,My1,Mx0,My1,1.9,z=3,doors=[(3.0,4.4,.95,1.9)])
    c.wall('pierre',Mx0,My1,Mx0,My0,1.9,z=3,doors=[(3.0,4.4,.95,1.9),(9.0,10.4,.95,1.9)])
    for y in (-6.5,-2.75,1.0,4.75,8.5):
        c.box('bois_sombre',-16,-6,y-.08,y+.08,4.9,5.08,f=2)
    for s_,x0,x1 in ((1,-16.5,-11),(-1,-11,-5.5)):
        for k in range(10):
            a=x0+(x1-x0)*k/10;z=(4.95+2.2*(k/10 if s_>0 else 1-(k+1)/10))
            c.box('tuiles',a,a+(x1-x0)/10+.06,-7.0,9.0,z,z+.3,f=2)
    for y in (-6.5,8.5):
        for k in range(5): c.box('pierre',-16+k*.9,-6-k*.9,y-.19,y+.19,4.9+k*.45,4.9+(k+1)*.45,f=2)
    for x,y in ((-11,-2.75),(-11,4.75)): c.bx('bois_sombre',x,y,0,.3,.3,2.86)
    # millstones: a stone bed and the runner that turns on it, the hopper above
    for x,y in ((-9.6,-1.2),(-9.6,3.4)):
        c.cyl('bois_sombre',x,y,0,1.25,.55,24);c.cyl('pierre_taille',x,y,.55,1.05,.34,32)
        c.group(type='spin',c=[x,y,.89],axis='z',w=1.1 if y<0 else -1.0,name='meule%d'%(y<0),fixed=1)
        c.cyl('pierre',0,0,0,.98,.32,32,f=2)
        for k in range(8): a=k*math.pi/4;c.bx('fer',.52*math.cos(a),.52*math.sin(a),.32,.85,.07,.03,math.degrees(a),f=2)
        c.cyl('fer',0,0,.32,.18,.12,12,f=2);c.end()
        c.cyl('pierre',x,y,.89,.98,.32,16,f=1)
        c.cyl('planches',x,y,1.6,.22,.8,4,r2=.65,f=3);c.cyl('bois_sombre',x,y,2.4,.12,.46,8,f=2)
    for x,y in ((-8,6.8),(-8.9,7.4),(-13.5,-5.4),(-12.4,-5.5),(-7.2,-5.2)):
        c.bx('toile',x,y,0,.8,.55,.62,20);c.bx('toile',x,y,.62,.66,.46,.28,35)
    c.bx('planches',-12.6,.9,0,1.6,1.0,1.25,0);c.bx('planches',-7.4,1.2,3.0,1.4,1.0,1.1,0);c.bx('toile',-12.5,6.4,3.0,1.2,.9,1.2,15);c.bx('planches',-10,-3.6,3.0,1.0,1.8,1.2,0)
    # ---- the footbridge, from the loft to the timber loft of the sawmill
    fy0,fy1=3.9,5.5
    c.box('planches',-6,7.0,fy0,fy1,2.86,3.0)
    c.rail(-5.8,fy0,7.0,fy0,3.0,'bois_sombre');c.rail(-5.8,fy1,7.0,fy1,3.0,'bois_sombre')
    for x in (-2.3,2.3): c.bx('bois_sombre',x,fy0+.1,0,.22,.22,2.86);c.bx('bois_sombre',x,fy1-.1,0,.22,.22,2.86)
    for x in (-2.3,2.3): c.box('bois_sombre',x-.08,x+.08,fy0,fy1,2.62,2.86)
    # ---- the sawmill (east): posts, plank walls half open, a tin roof, the saw bench
    for x in (7,11,15,19):
        for y in (-11,-3.5,4):
            c.bx('bois_sombre',x,y,0,.3,.3,3.0 if x==7 else 4.1)
    for y in (-11,-3.5,4): c.box('bois_sombre',7,19,y-.1,y+.1,4.1,4.3)
    for x in (7,11,15,19): c.box('bois_sombre',x-.08,x+.08,-11.3,4.3,4.3,4.45,f=2)
    for k in range(13): c.box('tole',6.7,19.3,-11.5+k*1.22,-11.5+k*1.22+1.2,4.46+.03*(k%2),4.54+.03*(k%2),f=2)
    c.wall('planches',11,-11,19,-11,2.4,t=.16);c.wall('planches',19,-11,19,4,2.4,t=.16,doors=[(3.0,5.0,0,2.4),(10.5,12.5,0,2.4)]);c.wall('planches',19,4,13,4,2.4,t=.16)
    c.wall('planches',7,-11,11,-11,1.0,t=.16)
    c.box('planches',7,9.4,-.6,5.5,2.86,3.0)
    c.rail(9.4,-.6,9.4,5.5,3.0,'bois_sombre');c.rail(7,3.9,7,-.6,3.0,'bois_sombre');c.rail(7,5.5,9.4,5.5,3.0,'bois_sombre')
    c.stairs('planches',7.2,9.2,-5.6,-.6,0,3.0,'n')
    for x,y in ((9.3,-.5),(9.3,5.4),(7.1,5.4)): c.bx('bois_sombre',x,y,0,.22,.22,2.86)
    # the saw bench with its round blade and the log being cut
    c.bx('planches',13.4,-6.6,.72,4.6,1.3,.16);
    for x in (11.4,13.4,15.4): c.bx('bois_sombre',x,-6.6,0,.22,1.1,.72)
    c.cyl('fer_clair',14.2,-6.6,.95,.62,.05,40,axis='y')
    for k in range(40):
        a=k*math.pi*2/40;c.bx('fer_clair',14.2+.66*math.cos(a),-6.6,.95+.66*math.sin(a)-.03,.07,.05,.07,f=2)
    c.cyl('ecorce',12.4,-6.6,1.14,.3,2.4,16,axis='x');c.cyl('planches',11.19,-6.6,1.14,.27,.02,16,axis='x',f=2)
    for x,y in ((16.8,-7.5),(16.8,-8.3),(16.8,-7.9)): c.cyl('ecorce',x,y,.3+(.55 if y==-7.9 else 0),.3,3.0,14,axis='x')
    # stacks of planks: boards on laths, different heights
    def stack(x,y,n,l=2.6,w=1.2,yaw=0):
        for i in range(n):
            z=i*.19;j=(i*7%3-1)*.04
            c.bx('planches' if i%3 else 'planches_claires',x+j,y,z,l,w,.15,yaw)
            a=math.radians(yaw)
            for u in (-l*.36,l*.36): c.bx('bois_sombre',x+u*math.cos(a),y+u*math.sin(a),z+.15,.1,w,.04,yaw)
    stack(11.5,1.4,11,2.8,1.3);stack(15.6,-.6,6,2.4,1.4,90);stack(16.4,2.0,11,2.6,1.2);stack(11.8,-9.2,7,2.4,1.1)
    stack(5.2,-9.6,11,2.6,1.3,90);stack(5.0,1.2,6,2.2,1.2,90);stack(12.6,7.4,11,3.0,1.3);stack(17.6,8.2,7,2.6,1.3,30)
    stack(9.0,-14.4,11,3.0,1.4,20);stack(17.0,-14.0,6,2.6,1.3);stack(5.6,14.6,7,2.4,1.2,70)
    # west bank and the starts
    c.wall('pierre',-18,-10,-18,-4,2.3,t=.45,cop='pierre_taille');c.wall('pierre',-18,4,-18,10,2.3,t=.45,cop='pierre_taille')
    c.wall('planches',20,5.8,20,11,2.3,t=.2);c.wall('planches',20,-10,20,-5,2.3,t=.2)
    c.wall('pierre',-7.5,-12.5,-3.6,-12.5,2.2,t=.45,cop='pierre_taille');c.wall('pierre',-13,13,-9,13,2.2,t=.45,cop='pierre_taille')
    c.wall('planches',6,7.0,8.6,7.0,2.3,t=.2);c.wall('pierre',-4.2,6.6,-4.2,8.8,2.2,t=.45)
    # sluice gate across the south of the canal: cuts the long view along the water
    for x in (-2,1.85): c.box('bois_sombre',x,x+.15,-9.2,-8.9,-.55,2.6)
    c.box('planches_mouillees',-1.85,.55,-9.12,-8.98,-.55,1.9);c.box('bois_sombre',-2,2,-9.2,-8.9,2.45,2.65)
    # buttresses of the outer wall: no view runs along the edges
    for x,y0,y1 in ((-9,13.6,17),(8,13.2,17),(-12,-17,-13.4),(7.5,-17,-13.6)): c.wall('pierre',x,y0,x,y1,2.4,t=.6,cop='pierre_taille')
    c.bx('planches',4.6,8.8,0,2.4,1.1,2.1,130);c.bx('planches',-16.6,-10.4,0,2.4,1.1,2.1,137);c.bx('planches',3.9,-1.6,0,1.9,1.0,2.1,128);c.bx('planches',-5.2,-11,0,2.4,1.1,2.1,100);c.bx('planches',8.8,-7.6,0,2.2,1.0,2.1,108);c.wall('pierre',-15,-17,-15,-13.8,2.4,t=.6,cop='pierre_taille');c.bx('planches',-9.0,11.1,0,2.2,1.0,2.1,68);c.bx('planches',10.8,-.8,0,2.2,1.0,2.1,69)
    # stacks of planks (sacks of flour in the mill) where the long views ran
    for x,y,a in ((4.2,12.1,89),(-5.5,12.6,77),(-3.5,-4.7,84),(4.4,-12.3,93),(4.1,5.8,89),(5.7,-3.2,28),(-3.9,-2.7,112),(10.5,-5.1,118),(3.4,2.7,103),(7.5,.5,91),(-3.8,4.9,21)):
        for i in range(11): c.bx('planches' if i%3 else 'planches_claires',x,y,i*.19,2.4,1.1,.16,a)
    for i in range(7): c.bx('toile',-7.2,-2.0,i*.3,2.0 if i<5 else 1.5,1.0,.31,32+i%2*5)
    # the woodshed and the cart shed: they cut the two long diagonals
    c.wall('planches',-14,-9.6,-9.5,-11.6,2.3,t=.2);c.wall('planches',9.5,11.4,14.5,10.0,2.3,t=.2);c.wall('pierre',-15,11,-11.6,10.2,2.2,t=.45,cop='pierre_taille');c.wall('planches',11,-13,14.5,-12,2.3,t=.2)
    # ---- the great wheel, in its stone pit in the middle of the canal
    c.box('pierre_taille',-.95,-.72,-2.75,2.75,-.55,1.05);c.box('pierre_taille',.72,.95,-2.75,2.75,-.55,1.05)
    c.box('pierre_taille',-.72,.72,-2.75,-2.55,-.55,1.05);c.box('pierre_taille',-.72,.72,2.55,2.75,-.55,1.05)
    c.cyl('fer',-3.6,0,2.0,.17,7.2,16,axis='x',f=3)
    for x in (-.95,.83): c.box('pierre',x,x+.12,-.35,.35,1.05,2.2)
    c.group(type='spin',c=[0,0,2.0],axis='x',w=1.047,name='roue',fold=3,steps=12)
    Rr=2.45
    for x in (-.5,.5):
        for r_,tr in ((Rr,.2),(1.55,.14)):
            for k in range(48):
                a=k*math.pi*2/48;c.add(['a','bois_sombre',R(x),R(a),R(r_),R(tr),.12,R(2*math.pi*r_/48+.03),3])
        for k in range(6): c.add(['a','bois_sombre',R(x),R(k*math.pi/3),R(Rr/2),R(Rr),.1,.16,3])
    for k in range(24):
        a=k*math.pi*2/24;c.add(['a','planches_mouillees',0,R(a),R(Rr-.02),.5,1.12,.09,3])
    for s_ in range(3):   # three closed quarters: the view opens and shuts
        for j in range(5):
            a=s_*2*math.pi/3+(j+.5)*(math.pi/3)/5
            c.add(['a','planches',0,R(a),R(1.27),2.3,.07,.30,3]);c.add(['a','planches',0,R(a),R(1.95),.9,.075,.46,3])
    c.cyl('fer',0,0,0,.34,1.3,16,axis='x',f=2);c.end()
    c.o=("barque -3.6 -16 0;tonneaux -17 -14.5 0;fut -16.8 9.8 0;caisse -19.8 -7.6 15;caisse_b -19.6 -6.4 40;caisse -20.6 7.8 70;botte_ronde -11 -13.5 30;botte_ronde -9.6 -14.2 80;botte_ronde -20 14.5 0;"
         "caisse_b -3.6 1.6 10;tonneaux -7.8 10.4 90;table_pique -18.5 13.5 20;caisse 21 14.6 20;fut 20.8 -14.8 0;caisse_b 3.4 -2.0 30;tonneaux 14 14.6 0;caisse 3.6 8.0 5;pneu 18 13 0")
    c.glow=[]
    return c

C=[fonderie(),moulin()]
# ---------------------------------------------------------------------------------------------- checks and pictures
def prims(c):
    for p in c.P: yield p,(0,0,0)
    for g in c.G:
        if g['type']=='slide':
            for p in g['P']: yield p,((g['a'][0]+g['b'][0])/2,g['a'][1],0)
def foot(p,o):
    """footprint (cx,cy,w,h,yaw), z0, z1, stops bodies"""
    if p[0]=='b': return (p[2]+o[0],p[3]+o[1],p[5],p[6],p[8]),p[4]-p[7]/2,p[4]+p[7]/2,p[9]&1
    if p[0]=='c':
        _,m,x,y,z,r,r2,h,n,ax,f=p;r=max(r,r2)
        if ax=='z': return (x+o[0],y+o[1],2*r*.9,2*r*.9,0),z,z+h,f&1
        return (x+o[0],y+o[1],h if ax=='x' else 2*r,2*r if ax=='x' else h,0),z-r,z+r,f&1
    if p[0]=='w':
        _,m,x0,x1,y0,y1,z0,z1,up,f=p; return ((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,0),z0,z1,f&1
    return None
RES=.1
def raster(c,za,zb,grow=0.):
    X=max(abs(v[0]) for v in c.k['lim']);Y=max(abs(v[1]) for v in c.k['lim']);nx,ny=int(2*X/RES),int(2*Y/RES)
    gx,gy=np.meshgrid(-X+(np.arange(nx)+.5)*RES,-Y+(np.arange(ny)+.5)*RES);M=np.zeros((ny,nx),bool)
    for p,o in prims(c):
        f=foot(p,o)
        if not f or not f[3] or f[2]<=za or f[1]>=zb: continue
        cx,cy,w,h,yaw=f[0];a=math.radians(yaw);u=(gx-cx)*math.cos(a)+(gy-cy)*math.sin(a);v=-(gx-cx)*math.sin(a)+(gy-cy)*math.cos(a)
        M|=(abs(u)<=w/2+grow)&(abs(v)<=h/2+grow)
    return M,X,Y
def sight(c):
    M,X,Y=raster(c,1.45,1.75);E,_,_=raster(c,.5,1.3,.3)
    pts=[(x,y) for x in np.arange(-X+.8,X-.5,.9) for y in np.arange(-Y+.8,Y-.5,.9) if not E[int((y+Y)/RES),int((x+X)/RES)]]
    P=np.array(pts);best=(0,None)
    for i,a in enumerate(P):
        d=P[i+1:]-a;L=np.hypot(d[:,0],d[:,1]);idx=np.nonzero(L>max(best[0],24))[0]
        if not len(idx):continue
        for j in idx[np.argsort(-L[idx])]:
            if L[j]<=best[0]:break
            t=np.arange(0,L[j],.08)/L[j];q=a+t[:,None]*d[j]
            if not M[((q[:,1]+Y)/RES).astype(int),((q[:,0]+X)/RES).astype(int)].any(): best=(float(L[j]),(tuple(a),tuple(a+d[j])));break
    return best
def seen(c,a,b,M,X,Y):
    d=np.subtract(b,a);L=math.hypot(*d);t=np.arange(0,L,.08)/L;q=np.array(a)+t[:,None]*d
    return not M[((q[:,1]+Y)/RES).astype(int),((q[:,0]+X)/RES).astype(int)].any()
def starts(c):
    M,X,Y=raster(c,1.45,1.75);bad=n=0
    for i in range(-2,3):
        for j in range(-2,3):
            a=(c.k['A'][0]+i*.8,c.k['A'][1]+j*.8);b=(c.k['B'][0]-i*.8,c.k['B'][1]-j*.8);n+=1;bad+=seen(c,a,b,M,X,Y)
    return bad,n
def walk(c):
    """ground floor only: what a body cannot reach from the start A"""
    M,X,Y=raster(c,.45,1.7,.27);ny,nx=M.shape;s=(int((c.k['A'][1]+Y)/RES),int((c.k['A'][0]+X)/RES));seenm=np.zeros_like(M);st=[s];seenm[s]=1
    while st:
        i,j=st.pop()
        for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if 0<=a<ny and 0<=b<nx and not seenm[a,b] and not M[a,b]: seenm[a,b]=1;st.append((a,b))
    free=(~M).sum();return int(free-seenm.sum())*RES*RES, int(free)*RES*RES
def svg(c):
    X=max(abs(v[0]) for v in c.k['lim']);Y=max(abs(v[1]) for v in c.k['lim']);k=20
    u=lambda x:(x+X+1)*k; v=lambda y:(Y+1-y)*k
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{(2*X+2)*k}" height="{(2*Y+2)*k+40}" font-family="sans-serif" font-size="15"><rect width="100%" height="100%" fill="#e9e3d6"/>']
    def rect(cx,cy,w,h,yaw,col,op=1): o.append(f'<rect x="{u(cx)-w*k/2:.1f}" y="{v(cy)-h*k/2:.1f}" width="{w*k:.1f}" height="{h*k:.1f}" transform="rotate({-yaw} {u(cx):.1f} {v(cy):.1f})" fill="{col}" fill-opacity="{op}"/>')
    for x0,x1,y0,y1,z,m in c.floor:
        if z<0: rect((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,0,'#7fb0c4')
    L=[(p,o_,foot(p,o_)) for p,o_ in prims(c)];L=[q for q in L if q[2] and q[2][3] and q[2][2]>.2 and q[2][1]<4]
    for p,o_,f in sorted(L,key=lambda q:q[2][2]):
        cx,cy,w,h,yaw=f[0];col='#3a3a3a' if f[2]>=1.6 and f[1]<1.6 else '#b98f56' if f[1]>=2.3 else '#8d8d8d'
        rect(cx,cy,w,h,yaw,col,.55 if f[1]>=2.3 else 1)
    for g in c.G:
        if g['type']=='slide': o.append(f'<line x1="{u(g["a"][0])}" y1="{v(g["a"][1])}" x2="{u(g["b"][0])}" y2="{v(g["b"][1])}" stroke="#d4541e" stroke-width="3" stroke-dasharray="6 4"/>')
        if g.get('name')=='roue': rect(0,0,1.2,4.9,0,'#d4541e',.8)
    for n,(x,y) in zip('AB',c.k['sites']): o.append(f'<circle cx="{u(x)}" cy="{v(y)}" r="{2*k}" fill="none" stroke="#c22" stroke-width="3"/><text x="{u(x)-6}" y="{v(y)+6}" fill="#c22" font-weight="bold">{n}</text>')
    for n,(x,y),col in (('départ 1',c.k['A'],'#1c56c0'),('départ 2',c.k['B'],'#c01c56')): o.append(f'<circle cx="{u(x)}" cy="{v(y)}" r="14" fill="{col}"/><text x="{u(x)-28}" y="{v(y)+32}" fill="{col}">{n}</text>')
    d,seg=c.sight
    if seg: o.append(f'<line x1="{u(seg[0][0])}" y1="{v(seg[0][1])}" x2="{u(seg[1][0])}" y2="{v(seg[1][1])}" stroke="#18a018" stroke-width="2"/>')
    o.append(f'<text x="20" y="{(2*Y+2)*k+28}">{c.k["t"]} · {2*X:.0f} × {2*Y:.0f} m · plus longue vue {d:.1f} m (vert) · noir : cache la tête · gris : bas · brun : étage · 5 m =</text><rect x="{(2*X+2)*k-120}" y="{(2*Y+2)*k+18}" width="{5*k}" height="6"/></svg>')
    return ''.join(o)
if __name__=='__main__':
    data={}
    for c in C:
        c.sight=sight(c);b,n=starts(c);lost,free=walk(c)
        print(f"{c.k['id']}: vue max {c.sight[0]:.1f} m {c.sight[1] and [[round(float(q),1) for q in e] for e in c.sight[1]]} ; départs visibles {b}/{n} ; sol non joint {lost:.1f} m² sur {free:.0f} ; {len(c.P)} formes, {len(c.G)} mobiles")
        open(f"{D}/vues/{c.k['id']}.svg",'w').write(svg(c))
        data[c.k['id']]=dict(sol=c.floor,decals=getattr(c,'decals',[]),eau=getattr(c,'water',[]),P=c.P,G=c.G,glow=c.glow,o=c.o)
    open(D+'/neuf/deux_data.js','w').write('// Made by outils/cartes.py: do not edit by hand.\nexport const DEUX='+json.dumps(data,separators=(',',':'),ensure_ascii=False)+';\nexport const FICHES='+json.dumps([c.k for c in C],ensure_ascii=False)+';\n')
