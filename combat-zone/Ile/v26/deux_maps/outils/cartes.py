#!/usr/bin/env python3
"""The one program of the two maps: a table of shapes -> neuf/deux_data.js, the top views (SVG) and the checks.
x east, y north, z up (above the floor of the map), metres; angles turn to the left."""
import json,math,os,sys,contextlib,random
import numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R=lambda v:round(v,3)
class Carte:
    def __init__(me,**k): me.P=[];me.G=[];me.k=k;me.cur=me.P;me.mode=0;me.modeles=[];me.verre=[];me.rais=[];me.halos=[];me.plantes=[];me.lierre=[];me.feuilles=[];me.moins=[]
    # mode 1: only what stops is kept (the drawing comes from elsewhere); mode 2: only drawn, stops nobody
    def add(s,p):
        if s.mode==1:
            if not p[-1]&1: return
            p=p[:-1]+[1]
        elif s.mode==2: p=p[:-1]+[2]
        s.cur.append(p)
    @contextlib.contextmanager
    def seul(s): a=s.mode;s.mode=1;yield;s.mode=a
    @contextlib.contextmanager
    def vu(s): a=s.mode;s.mode=2;yield;s.mode=a
    # a box of which only some faces are drawn: 1 far end, 2 near end, 4 left side, 8 right side, 16 top, 32 bottom
    def face(s,m,x,y,z,w,h,t,yaw=0,q=31): s.add(['k',m,R(x),R(y),R(z+t/2),R(w),R(h),R(t),R(yaw),q,2])
    def poutre(s,m,a,b,w,h): s.add(['l',m,*map(R,a),*map(R,b),w,h,2])
    def sac(s,m,x,y,z,w,h,t,yaw=0): s.add(['e',m,R(x),R(y),R(z),R(w),R(h),R(t),R(yaw),2])
    def modele(s,n,x,y,z,l,w,h,yaw=0): s.modeles.append([n,R(x),R(y),R(z),R(yaw),l,w,h])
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
            cote='fer' if m=='larme' else 'planches_mouillees'
            if up in('e','w'): s.wedge(cote,x0,x1,q[0],q[1],z0-.02,z1-.14,up,f=2)
            else: s.wedge(cote,q[0],q[1],y0,y1,z0-.02,z1-.14,up,f=2)
    def rail(s,x0,y0,x1,y1,z,m='fer'):
        L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));n=max(1,int(L/1.4))
        s.bx(m,(x0+x1)/2,(y0+y1)/2,z+.95,L,.07,.08,a);s.bx(m,(x0+x1)/2,(y0+y1)/2,z+.52,L,.05,.05,a)
        for i in range(n+1): t=i/n;s.bx(m,x0+(x1-x0)*t,y0+(y1-y0)*t,z,.08,.08,1.0,a)
    def wall(s,m,x0,y0,x1,y1,h,z=0,t=.4,doors=(),cop=None,lint='bois_sombre'):
        """a wall from one point to another; doors: (from, to, sill, lintel) along it"""
        L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L;a=math.degrees(math.atan2(uy,ux))
        def seg(u0,u1,za,zb):
            if u1-u0<.02 or zb-za<.02:return
            c=(u0+u1)/2;s.bx(m,x0+ux*c,y0+uy*c,za,u1-u0,t,zb-za,a)
        u=0
        for d0,d1,sill,lin in sorted(doors):
            seg(u,d0,z,z+h);seg(d0,d1,z,z+sill);seg(d0,d1,z+lin,z+h);u=d1
            c=(d0+d1)/2;s.bx(lint,x0+ux*c,y0+uy*c,z+lin-.001,d1-d0+.3,t+.06,.18,a,f=2)
        seg(u,L,z,z+h)
        if cop: s.bx(cop,(x0+x1)/2,(y0+y1)/2,z+h,L+.1,t+.14,.14,a)

    # ---- things cast here and there (what stops is what one sees)
    def gears(s,x,y,n,r=.8,mat='fonte'):
        """great cast wheels lying one on the other"""
        z=0;m=round(n*.54/.43);T=15
        for i in range(m):
            q=(r,r-.16,r-.05)[i%3];k_='fonte' if i%2 else 'fer_rouille';s.cyl(k_,x,y,z,q-.17,.34,24)
            for k in range(T): a=(k+.37*i)*2*math.pi/T;s.bx(k_,x+(q-.09)*math.cos(a),y+(q-.09)*math.sin(a),z+.01,.2,.13,.32,math.degrees(a),f=2)
            s.cyl('fer',x,y,z+.34,.36,.09,18);z+=.43
        s.cyl('fer_clair',x,y,z,.16,.05,16,f=2)
        for k in range(5): a=k*2*math.pi/5+.3;s.cyl('suie',x+.47*math.cos(a),y+.47*math.sin(a),z-.09,.1,.008,12,f=2)
    def bell(s,x,y,yaw=0):
        """a bell just out of its mould, on two beams"""
        a=math.radians(yaw)
        for u in (-.42,.42): s.bx('bois_sombre',x-u*math.sin(a),y+u*math.cos(a),0,1.5,.2,.2,yaw)
        z=.2
        with s.seul():
            for r0,r1,h in ((.74,.70,.10),(.70,.56,.22),(.56,.47,.34),(.47,.42,.30),(.42,.30,.12),(.30,.12,.06)): s.cyl('bronze',x,y,z,r0,h,28,r2=r1);z+=h
        z=.2
        for r0,r1,h in ((.74,.725,.05),(.725,.68,.07),(.68,.585,.13),(.585,.52,.16),(.52,.475,.18),(.475,.445,.18),(.445,.415,.13),(.415,.35,.08),(.35,.24,.06),(.24,.10,.04)): s.cyl('bronze',x,y,z,r0,h,28,r2=r1,f=2);z+=h
        for q,e in ((.33,.678),(.62,.548),(.68,.538),(1.03,.442),(1.09,.434)): s.cyl('bronze_vif',x,y,q,e+.012,.028,28,f=2)
        for u in (-.09,.09): s.bx('bronze',x+u*math.cos(a),y+u*math.sin(a),1.34,.06,.08,.18,yaw)
        s.bx('bronze',x,y,1.48,.26,.09,.07,yaw)
    def palette(s,x,y,z,w,h,yaw=0,ton=0):
        """one pallet, 14.5 cm high: boards, three runners, three soles"""
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);m='planches_grises' if ton%3 else 'planches'
        for i in range(6): q=P_((i-2.5)*(w-.12)/5,0);s.face(m if (i+ton)%4 else 'planches_claires',q[0],q[1],z+.120,.12 if i%2 else .145,h,.022,yaw,31)
        for v in (-1,0,1): q=P_(0,v*(h/2-.05));s.face('bois_sombre',q[0],q[1],z+.022,w-.02,.09,.098,yaw,15);s.face(m,q[0],q[1],z,w,.10,.022,yaw,15)
    def drums(s,x,y,w,h):
        """four painted drums on a pallet, twice"""
        L=('bleu','rouge','bleu','vert_machine','ocre','bleu','rouille','rouge')
        for k in range(2):
            z=k*1.11;s.palette(x,y,z,w,h,90*k,k)
            for i in range(4):
                u,v=((-.37,-.35),(.37,-.35),(.37,.35),(-.37,.35))[i];u+=.02*((i*3+k)%3-1);v+=.02*((i+k*2)%3-1);m=L[(i+k*4+int(abs(x)))%8]
                s.cyl(m,x+u,y+v,z+.145,.285,.895,18,f=2)
                for q in (.29,.60,.878): s.cyl(m,x+u,y+v,z+.145+q-.015,.297,.03,18,f=2)
                if k: s.cyl('fer',x+u,y+v,z+1.04,.262,.004,16,f=2);s.cyl('fer_clair',x+u+.15,y+v+.08,z+1.04,.035,.02,8,f=2)
    def flask(s,x,y,n,w,h,col,feu=0):
        """moulding boxes: painted steel frames with flanges, ribs, trunnions and pins, full of sand"""
        for i in range(n):
            z=i*.75;c_=col[i%len(col)];haut=i==n-1
            s.face(c_,x,y,z+.05,w-.13,h-.13,.62,0,15)
            for zz in (z,z+.64) if not haut else (z,): s.bx(c_,x,y,zz,w,h,.065,0,f=2)
            if haut:
                for v in (-1,1): s.bx(c_,x,y+v*(h/2-.05),z+.64,w,.10,.075,0,f=2);s.bx(c_,x+v*(w/2-.05),y,z+.64,.10,h-.2,.075,0,f=2)
                s.face('sable',x,y,z+.60,w-.18,h-.18,.07,0,16)
                for k,(u,v) in enumerate(((-.27,.12),(.25,-.1),(.02,.24))): s.cyl('suie',x+u*w,y+v*h,z+.655,.10-.02*k,.035,14,r2=.075-.02*k,f=2);s.cyl('fonte_vive' if feu and k<2 else 'fonte',x+u*w,y+v*h,z+.66,.055-.012*k,.035,10,f=2)
            m=max(3,round(w/.42));e=max(2,round(h/.45))
            for v in (-1,1):
                for k in range(m): s.face(c_,x+(k-(m-1)/2)*(w-.24)/(m-1),y+v*(h/2-.038),z+.065,.045,.07,.575,0,3|(4 if v>0 else 8))
                for k in range(e): s.face(c_,x+v*(w/2-.038),y+(k-(e-1)/2)*(h-.24)/max(1,e-1),z+.065,.07,.045,.575,0,12|(1 if v>0 else 2))
                s.cyl(c_,x+v*(w/2+.0),y,z+.36,.115,.05,14,axis='x',f=2);s.cyl('fer_clair',x+v*(w/2+.05),y,z+.36,.06,.12,12,axis='x',f=2)
                for u in (-1,1): s.bx('fer_clair',x+u*(w/2-.17),y+v*(h/2-.01),z+.60,.05,.07,.15,0,f=2)
    def pipes(s,x,y,n=3,l=1.9,r=.27,axis='x',mat='fer_rouille'):
        """cast pipes piled between two posts"""
        for j in range(n):
            for i in range(n-j):
                u=(i-(n-1-j)/2)*2*r;z=r+j*r*1.74;d=(0,u) if axis=='x' else (u,0);s.cyl(mat,x+d[0],y+d[1],z,r,l,14,axis=axis)
                for e in (-1,1):
                    q=(x+e*(l/2-.05),y+u) if axis=='x' else (x+u,y+e*(l/2-.05));s.cyl('fer',q[0],q[1],z,r+.012,.1,14,axis=axis,f=2)
                    q=(x+e*(l/2+.004),y+u) if axis=='x' else (x+u,y+e*(l/2+.004));s.cyl('sable',q[0],q[1],z,r*.76,.01,14,axis=axis,f=2)
        for e in (-1,1):
            u=e*(n*r+.07);q=(x,y+u) if axis=='x' else (x+u,y);s.bx('fer',q[0],q[1],0,.1,.1,.8)
    def logs(s,x,y,l,w,t,yaw):
        """trunks held between stakes; what stops is one block of the same size"""
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);r=w/4-.01;n=max(1,int((t-2*r)/(r*1.74))+1);s.bx('ecorce',x,y,0,l,w,t,yaw,f=1)
        for j in range(n):
            for i in range(2):
                v=(i-.5)*2*r+(.055 if j%2 else -.055);q=P_(((i+j)%3-1)*.05,v);R_=r-.012*((i*3+j)%3);z=r+j*r*1.76
                s.cyl('ecorce',q[0],q[1],z,R_,l,12,axis=yaw,f=2)
                for e in (-1,1): q2=P_(((i+j)%3-1)*.05+e*(l/2+.004),v);s.cyl('bout',q2[0],q2[1],z,R_*.97,.012,12,axis=yaw,f=2)
        for u in (-l*.36,l*.36):
            for v in (-w/2,w/2): q=P_(u,v);s.bx('bois_sombre',q[0],q[1],0,.09,.09,t+.12,yaw,f=2)
    def sacks(s,x,y,l,w,t,yaw,z0=0):
        """sacks of flour, two by two, each layer the other way"""
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);s.bx('toile',x,y,z0,l-.08,w-.08,t-.02,yaw,f=1);n=max(1,round(t/.24));h=t/n
        for j in range(n):
            for i in range(2):
                u=(i-.5)*l/2 if j%2 else 0;v=0 if j%2 else (i-.5)*w/2;L_,W_=(l/2-.01,w) if j%2 else (l,w/2-.01);c_=.96+.05*((i*7+j*3)%3-1);turn=((i*3+j*5)%5-2)*1.6
                if W_>L_: s.sac('toile',x+u*ca-v*sa,y+u*sa+v*ca,z0+j*h-.012,W_*c_,L_,h*1.16,yaw+90+turn)
                else: s.sac('toile',x+u*ca-v*sa,y+u*sa+v*ca,z0+j*h-.012,L_*c_,W_,h*1.16,yaw+turn)
    def pile(s,x,y,n,l,w,yaw,tout=1):
        """sawn boards on laths, seen one by one from the ends and the sides"""
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);m=max(4,round(w/.23));b=w/m
        for i in range(n):
            z=i*.19;haut=16 if i==n-1 else 0
            for j in range(m):
                k=(i*5+j*7+int(abs(x*3)+abs(y*5)))%7;d=(k-3)*.012;L_=l-.05-.03*(k%3);q=P_(d,(j-m/2+.5)*b);cote=(8 if j==0 else 0)|(4 if j==m-1 else 0)
                s.face(('planches','planches_claires','planches','planches_grises','planches','planches_claires','planches')[(k+i)%7],q[0],q[1],z+.036,L_,b-.012,.15,yaw,3|cote|haut)
            if i<n-1: s.face('bois_sombre',x,y,z+.17,l-.12,w-.05,.012,yaw,16)
            for u in (-l*.36,0,l*.36): q=P_(u,0);s.face('bois_sombre',q[0],q[1],z-.002,.09,w-.01,.04,yaw,15)
    def crates(s,x,y,l,w,t,yaw,z0=0):
        """two packing cases: boards with a gap, corner posts, iron corners"""
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);s.bx('planches',x,y,z0,l,w,t,yaw,f=1);n=2;h=t/n
        for j in range(n):
            e=.05*(j%2);L_,W_=l-.05-e,w-.05-e;z=z0+j*h;m=4;b=(h-.1)/m
            s.face('bois_sombre',x,y,z+.03,L_-.07,W_-.07,h-.05,yaw,31)
            for i in range(m):
                for v in (-1,1):
                    q=P_(0,v*(W_/2-.03));s.face(('planches','planches_claires','planches')[(i+j+v)%3],q[0],q[1],z+.05+i*b,L_-.02,.03,b-.014,yaw,28 if v>0 else 24)
                    q=P_(v*(L_/2-.03),0);s.face(('planches_claires','planches','planches')[(i+j)%3],q[0],q[1],z+.05+i*b,.03,W_-.02,b-.014,yaw,17 if v>0 else 18)
            for k in range(5): q=P_(0,(k-2)*(W_-.06)/5);s.face('planches' if (k+j)%2 else 'planches_claires',q[0],q[1],z+h-.045,L_,(W_-.06)/5-.012,.035,yaw,19)
            for u in (-1,1):
                for v in (-1,1): q=P_(u*(L_/2-.045),v*(W_/2-.045));s.bx('planches_claires',q[0],q[1],z+.01,.10,.10,h-.06,yaw,f=2);q=P_(u*(L_/2-.05),v*(W_/2-.05));s.bx('fer',q[0],q[1],z+h-.12,.125,.125,.07,yaw,f=2);s.bx('fer',q[0],q[1],z+.02,.125,.125,.07,yaw,f=2)
            for v in (-1,1): q=P_(0,v*(W_/2-.012));s.bx('planches_claires',q[0],q[1],z+.05,.09,.035,h-.12,yaw,f=2)
    def straw(s,x,y,l,w,t,yaw):
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);s.bx('paille',x,y,0,l,w,t,yaw,f=1);n=4;h=t/n
        for j in range(n):
            m=2 if j%2 else 3
            for i in range(m):
                q=P_((i-(m-1)/2)*l/m,.03*((i+j)%2));s.bx('paille',q[0],q[1],j*h+.005,l/m-.03,w-.05,h-.015,yaw+((i*5+j*3)%5-2)*.8,f=2)
                for u in (-.22,.22): q2=P_((i-(m-1)/2)*l/m+u*l/m,.03*((i+j)%2));s.bx('bois_sombre',q2[0],q2[1],j*h+.0,.025,w-.03,h-.0,yaw,f=2)
    def fence(s,x0,y0,x1,y1,h=2.3):
        """a board fence: boards, posts, two rails"""
        L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));ux,uy=(x1-x0)/L,(y1-y0)/L;s.bx('planches',(x0+x1)/2,(y0+y1)/2,0,L,.2,h,a,f=1);n=int(L/.21)
        for i in range(n): c=(i+.5)*L/n;s.bx(('planches','planches_mouillees','planches','planches_claires')[(i*7)%4],x0+ux*c,y0+uy*c,.02,L/n-.012,.06,h-.02-.07*((i*5)%3),a,f=2)
        m=max(1,round(L/1.7))
        for i in range(m+1): c=min(max(.06,i*L/m),L-.06);s.bx('bois_sombre',x0+ux*c,y0+uy*c,0,.13,.2,h+.06,a,f=2)
        for z in ((.35,1.65) if h>1.8 else (.6,)): s.bx('bois_sombre',(x0+x1)/2,(y0+y1)/2,z,L,.15,.12,a,f=2)
    def chain(s,x,y,z0,z1):
        n=int((z1-z0)/.13)
        for i in range(n): s.bx('fer',x,y,z0+i*.13,.075 if i%2 else .03,.03 if i%2 else .075,.15,f=2)
    def stain(s,m,x,y,a,b,yaw,o): s.k.setdefault('_s',[]).append([m,R(x),R(y),a,b,R(yaw),o])
    def text(s,t,x,y,z,w,h,yaw,bg='#2b2320',fg='#e9d9b8'):
        """a painted board; yaw 0: read from the south"""
        s.k.setdefault('_t',[]).append([t,R(x),R(y),R(z),w,h,yaw,bg,fg])

# ====================================================================================================== LA FONDERIE
def fonderie():
    c=Carte(id='fonderie',t='La Fonderie',s='Val-Cendré · la dernière coulée, un après-midi d’automne',n=10,half=16,
        lim=[[-16,-16],[16,-16],[16,16],[-16,16]],A=[-13,-13.6],B=[13,13.6],sites=[[-11,-5.5],[11,5.5]])
    H=16
    c.floor=[(-16,16,-16,16,0,'sol_fonte')]
    # the hall: brick walls with pillars, an open roof of iron trusses
    for x0,y0,x1,y1 in ((-H,-H,H,-H),(H,-H,H,H),(H,H,-H,H),(-H,H,-H,-H)):
        with c.seul(): c.wall('brique',x0,y0,x1,y1,5.6,t=.5,cop='pierre')
        with c.vu(): c.wall('brique',x0,y0,x1,y1,5.6,t=.5,cop='pierre_taille',lint='pierre_taille',doors=[(1.0+4*i,3.0+4*i,2.56,4.84) for i in range(8)])
        for i in range(1,8):
            t=i/8;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;nx=-x*.0 ;c.bx('brique_noire',x*(1-.28/H) if abs(x)==H else x,y*(1-.28/H) if abs(y)==H else y,0,.7,.7,5.9)
        a=math.degrees(math.atan2(y1-y0,x1-x0))
        for i in range(8):  # tall windows lit by the evening, painted on the wall
            t=(i+.5)/8;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
            wx,wy=x*(1-.27/H) if abs(x)==H else x,y*(1-.27/H) if abs(y)==H else y;da=math.radians(a);c.verre.append([[R(wx+u*math.cos(da)),R(wy+u*math.sin(da)),z] for u,z in ((-1,2.58),(1,2.58),(1,4.82),(-1,4.82))])
            ux,uy=(1,0) if abs(y)==H else (0,1);nx,ny=(-.05 if x==H else .05 if x==-H else 0),(-.05 if y==H else .05 if y==-H else 0)
            for k in range(6): c.bx('fer',wx+ux*(-1+k*.4)+nx,wy+uy*(-1+k*.4)+ny,2.6,.05 if k%5 else .1,.05,2.2,a,f=2)
            for k in range(5): c.bx('fer',wx+nx,wy+ny,2.58+k*.54,2.1,.05,.045 if k%4 else .1,a,f=2)
            c.bx('pierre_taille',wx+nx*1.6,wy+ny*1.6,2.46,2.3,.2,.1,a,f=2)
            # the sun through the panes: a pale beam, from the south and the west
            if x==-H or y==-H:
                sx_,sy_,sz_=.55,.42,-.58
                for k,(za,o) in enumerate(((4.75,.10),(4.0,.085),(3.2,.07))):
                    ux,uy=(1,0) if abs(y)==H else (0,1);tt=(za-.02)/-sz_;A_=[(wx+e*ux*.95,wy+e*uy*.95,za) for e in (-1,1)]
                    c.rais.append([[*[[R(v) for v in q] for q in A_],*[[R(q[0]+sx_*tt),R(q[1]+sy_*tt),.02] for q in A_[::-1]]],[o*1.25,o*1.25,0,0]])
    # the roof: iron trusses, sheets along the walls, glass above, a long opening at the ridge for the smoke
    pente=lambda x:5.98+.275*(16.3-abs(x))
    for y in (-11,-5.5,0,5.5,11):
        c.poutre('fer',(-H,y,6.14),(H,y,6.14),.13,.15)
        for sx in (1,-1):
            X_=lambda v:v*sx
            c.poutre('fer',(X_(16.2),y,pente(16.2)-.12),(X_(3.9),y,pente(3.9)-.12),.13,.16)
            for a,b in ((13,13),(10,10),(7,7),(4,4)): c.poutre('fer',(X_(a),y,6.2),(X_(b),y,pente(b)-.14),.08,.08)
            for a,b in ((13,10),(10,7),(7,4)): c.poutre('fer',(X_(b),y,6.2),(X_(a),y,pente(a)-.14),.06,.06)
            c.poutre('fer',(X_(3.95),y,pente(4)-.2),(X_(3.95),y,10.05),.10,.10);c.poutre('fer',(X_(4.3),y,9.98),(0,y,10.75),.10,.12)
            for u in (13,10,7,4): c.bx('fer',X_(u),y,6.02,.34,.05,.26,0,f=2)
    for sx in (1,-1):
        for u in (14.6,12.6,10.6,8.4,6.2,4.1): c.poutre('fer',(u*sx,-16.3,pente(u)-.05),(u*sx,16.3,pente(u)-.05),.09,.11)
        for i in range(12): y0=-16.45+i*2.742;c.poutre('tole',(16.75*sx,y0+1.371,pente(16.75)+.03+.012*(i%2)),(10.55*sx,y0+1.371,pente(10.55)+.03+.012*(i%2)),2.80,.035)
        for i in range(31): y=-16.3+i*32.6/30;c.poutre('fer',(10.6*sx,y,pente(10.6)+.04),(4.0*sx,y,pente(4)+.04),.045,.055)
        for i in range(6): a,b=-16.3+i*32.6/6,-16.3+(i+1)*32.6/6;c.verre.append([[R(10.6*sx),R(a),R(pente(10.6)+.05)],[R(4*sx),R(a),R(pente(4)+.05)],[R(4*sx),R(b),R(pente(4)+.05)],[R(10.6*sx),R(b),R(pente(10.6)+.05)]])
        c.poutre('tole',(4.5*sx,0,9.95),(1.5*sx,0,10.54),33.0,.035)
        fx,fy=-10*sx,4.5*sx;c.cyl('zinc',fx,fy,pente(10)-.10,1.42,.42,20,r2=1.14,f=2)
        c.cyl('zinc',16.95*sx,0,5.86,.10,33.0,10,axis='y',f=2)
    # two furnaces, one the half turn of the other: brick stack, iron bands, a mouth that glows
    for sx in (1,-1):
        fx,fy=-10*sx,4.5*sx
        c.box('brique',fx-2,fx+2,fy-2,fy+2,0,2.3)
        c.cyl('brique_noire',fx,fy,2.3,1.75,2.6,24,r2=1.25);c.cyl('brique',fx,fy,4.9,1.25,3.4,24,r2=.9);c.cyl('fer',fx,fy,8.3,1.0,.5,24,f=2)
        for k in range(9): c.cyl('fer',fx,fy,2.4+k*.62,1.82-k*.105 if k<4 else 1.34-(k-4)*.075,.09,32,f=2)
        for k in range(24):
            a=k*math.pi*2/24
            for z in (2.46,4.94): c.bx('fer_rouille',fx+1.8*math.cos(a) if z<3 else fx+1.33*math.cos(a),fy+1.8*math.sin(a) if z<3 else fy+1.33*math.sin(a),z,.09,.09,.09,math.degrees(a),f=2)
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
            c_=P(x,y);q={(-9.4,-10.4):'g4',(3.4,-12):'g4',(5.2,-6.2):'g4',(13.2,-12.0):'g3',(-1.6,-13.4):'b',(-13.4,-2.4):'b',(-6.4,-1.0):'p'}.get((x,y))
            if q and q[0]=='g': c.gears(c_[0],c_[1],int(q[1]),.84 if w>1.6 else .8)
            elif q=='b': c.bell(c_[0],c_[1],20*sx)
            elif q=='p': c.pipes(c_[0],c_[1],2,1.6,.34)
            else:
                h_=1.5 if w<2 else 1.3
                with c.seul(): mould(c_[0],c_[1],n,0,w,h_)
                X_,Y_=c_
                if (x,y)==(9.6,-9.4):      # pallets, two piles
                    for k in range(15): c.palette(X_+.012*((k*7)%5-2),Y_+.012*((k*3)%5-2),k*.147,w-.06,h_-.04,((k*5)%7-3)*.7+(180 if k%2 else 0),k)
                elif (x,y)==(-6.2,-12.6):  # painted drums on pallets
                    c.drums(X_,Y_,w,h_)
                elif (x,y)==(8.2,-13.6):   # cable reels
                    for k in range(2): c.modele('touret',X_,Y_,k*.735,w,h_,.735,40*k)
                else: c.flask(X_,Y_,n,w,h_,{(-13,-9.8):('bleu','rouille','bleu'),(-6.4,-6.6):('vert_machine','vert_machine','rouille'),(-4.6,-7.2):('ocre','rouille')}[(x,y)],feu=(x,y)!=(-13,-9.8))
        # ladles: a great pot on two cheeks, the melt still red inside
        x,y=P(-2.4,-9.4)
        c.cyl('rouille',x,y,.35,.72,1.35,28,r2=.98);c.cyl('fer',x,y,.55,.84,.12,28);c.cyl('fer',x,y,1.55,1.04,.16,28);c.cyl('fonte_vive',x,y,1.62,.86,.06,28,f=2)
        for k in (-1.12,1.12): c.bx('fer',x+k,y,0,.18,.9,1.35);c.cyl('fer_clair',x+k*.94,y,1.2,.14,.24,12,axis='x')
        c.bx('fer',x,y,0,2.2,.6,.3)
        # an ingot pile and two low benches
        x,y=P(11.6,0.2)
        for i in range(3):
            for k in range(4-i):
                with c.seul(): c.bx('fer_clair',x,y-.9+k*.6+i*.3,i*.34,1.3,.5,.32)
                # pigs of iron, eight in the place of each block
                for u in (-.33,.33):
                    for v in (-.125,.125):
                        for e in (0,1): c.face('fonte' if (i+k+e)%3 else 'fer_clair',x+u+.012*((k+e*2)%3-1),y-.9+k*.6+i*.3+v,i*.34+e*.165,.625,.235,.155,((k*3+e*5+i)%5-2)*.8,31)
        x,y=P(-7.6,8.8);c.bx('bois_sombre',x,y,.82,2.6,1.0,.14);c.bx('fer',x-1.1,y,0,.16,.9,.82);c.bx('fer',x+1.1,y,0,.16,.9,.82);c.bx('fer_rouille',x-.5,y,.96,.5,.4,.3);c.bx('sable',x+.5,y,.96,.7,.6,.22)
    # the gantry: a deck at 3 m over the middle, one climbs at both ends
    c.box('larme',-1.05,1.05,-5.2,5.2,2.86,3.0)
    for k in range(27): c.box('fer',-1.05,1.05,-5.2+k*.4,-5.2+k*.4+.05,3.0,3.012,f=2)
    for y in (-5.1,0,5.1):
        for x in (-1.0,1.0): c.bx('fer',x,y,0,.18,.18,2.86) if y else None
    for x in (-1.0,1.0):
        c.rail(x,-5.2,x,5.2,3.0);c.box('fer',x-.06,x+.06,-5.2,5.2,2.62,2.86)
    c.stairs('larme',-1.0,1.0,-10.0,-5.2,0,3.0,'n');c.stairs('larme',-1.0,1.0,5.2,10.0,0,3.0,'s')
    # the conveyor: two lengths of roller table that do not line up; the covers slide on them
    for sx,(x0,x1),y in ((1,(-8.4,-1.6),-2.6),(-1,(1.6,8.4),2.6)):
        c.box('fer',x0,x1,y-.75,y-.6,.0,1.05);c.box('fer',x0,x1,y+.6,y+.75,.0,1.05);c.box('fer_rouille',x0,x1,y-.6,y+.6,.55,.8)
        c.box('fer',x0,x0+.15,y-.6,y+.6,0,1.05);c.box('fer',x1-.15,x1,y-.6,y+.6,0,1.05)
        n=int((x1-x0)/.34)
        for i in range(n): c.cyl('fer_clair',x0+.25+i*.34,y,.92,.11,1.2,14,axis='y',f=2)
        c.box('fer',x0,x1,y-.6,y+.6,.8,.92,f=1)
        for i in range(2):
            # the two covers go together, always the same gap: they never meet and nobody is squeezed between them
            c.group(type='slide',a=[x0+1.0+i*2.7,y],b=[x1-1.0-(1-i)*2.7,y],v=.4,phase=0 if sx>0 else .5,name='couvercle%d%d'%(sx>0,i),span=[x1-x0-4.7,1.2])
            # a mould cover standing in its cradle: a thick iron plate with ribs
            c.bx('fer_rouille',0,0,1.08,1.7,.34,1.25)
            for k in (-.6,0,.6): c.bx('fer',k,0,1.1,.12,.46,1.2)
            c.bx('fer',0,0,2.33,1.8,.44,.12);c.bx('fer',0,0,1.04,1.9,1.05,.1)
            for k in (-.7,.7): c.cyl('fer_clair',k,0,2.45,.09,.16,10)
            c.end()
    # what makes the hall a foundry: nothing below stops anybody, all of it lies flat, hangs high or hugs a wall
    for sx in (1,-1):
        S_=lambda x,y:(x*sx,y*sx)
        # the runner: molten iron under an iron grating, from the mouth of the furnace to its basin
        x0,x1=sorted((-7.62*sx,-2.5*sx));y=4.5*sx
        c.box('sable',x0-.1,x1+.1,y-.42,y+.42,-.03,.010,f=2);c.box('fonte_vive',x0,x1,y-.13,y+.13,-.02,.016,f=2)
        for e in (-.2,.2): c.box('fer',x0-.05,x1+.05,y+e-.035,y+e+.035,-.01,.045,f=2)
        for i in range(int((x1-x0)/.17)): c.box('fer',x0+.06+i*.17,x0+.10+i*.17,y-.2,y+.2,.012,.036,f=2)
        bx_=-2.5*sx;c.cyl('fer',bx_,y,-.02,.62,.05,28,f=2);c.cyl('fonte_vive',bx_,y,-.02,.48,.056,28,f=2)
        for k in range(-3,4): c.bx('fer',bx_+k*.14,y,.03,.035,2*math.sqrt(max(.01,.25-(k*.14)**2)),.02,f=2)
        # sand spilled round the moulds, soot before the furnaces, the yellow lines of the ways
        for x,y,w,h,a in ((-11,-10.6,3.0,1.9,7),(-5.6,-11.8,2.2,1.8,-14),(4.4,-11.4,2.4,1.9,10),(9.4,-11.2,1.9,2.6,-8),(-6,-6.6,2.6,1.5,4),(6,-6.4,1.9,1.7,22),(-13.4,-3.2,1.5,2.0,12),(-10.6,-8.2,1.6,1.0,40),(12.9,-11.6,1.7,1.4,5)):
            q=S_(x,y);c.stain('sable_sol',q[0],q[1],w,h,a+(180 if sx<0 else 0),.95)
        for x,y,w,h,o in ((-6.8,4.5,1.9,2.1,.75),(-9.9,1.6,2.0,1.0,.5),(-2.5,4.5,1.2,1.1,.6),(-2.4,-9.4,1.5,1.4,.6),(-5,-4.4,1.3,.7,.45),(3.0,-9.0,1.0,.7,.4),(-11.6,-6,1.1,.8,.35),(-13.6,-13.2,1.6,1.1,.3),(6.6,-14.2,2.0,.9,.4),(-3.4,1.2,1.2,.9,.35)): q=S_(x,y);c.stain('suie',q[0],q[1],w,h,x*31%180,o)
        # narrow rails, flush: from the great doors to the ladle and to the furnace
        for d in (-.3,.3):
            c.poutre('fer_clair',(*S_(-1.95+d,-15.7),.0),(*S_(-1.95+d,-10.2),.0),.055,.026);c.poutre('fer_clair',(*S_(-15.7,6+d),.0),(*S_(-12.1,6+d),.0),.055,.026)
            for e in (-.055,.055): c.poutre('suie',(*S_(-1.95+d+e,-15.7),.0),(*S_(-1.95+d+e,-10.2),.0),.05,.014);c.poutre('suie',(*S_(-15.7,6+d+e),.0),(*S_(-12.1,6+d+e),.0),.05,.014)
        # the light of the metal: before the mouth, over the runner and its basin
        x,y=S_(-7.55,4.5);c.halos+=[[x,y,.95,3.4,2.9,90,.55],[x+.7*sx,y,.03,4.6,3.4,0,.50,1],[*S_(-2.5,4.5),.06,2.6,2.6,0,.30,1],[*S_(-2.4,-9.4),1.72,2.6,2.6,0,.5,1],[*S_(-5.2,4.5),.05,5.6,1.3,0,.20,1]]
        # a ladle that hangs over the rollers, its beam, its chains
        x,y=S_(-5.0,-2.6);c.box('fer',x-.12,x+.12,min(y-3.0*sx,y+2.7*sx),max(y-3.0*sx,y+2.7*sx),5.86,6.12,f=2);c.bx('fer_rouille',x,y,5.55,.5,.7,.34,f=2)
        for u in (-.44,.44): c.chain(x+u*.6,y,4.72,5.6)
        c.bx('fer',x,y,4.62,1.5,.12,.12);c.cyl('fer_rouille',x,y,3.5,.42,.8,20,r2=.6);c.cyl('fer',x,y,4.2,.62,.1,20)
        for u in (-.66,.66): c.bx('fer',x+u,y,3.95,.07,.1,.72,f=2)
        # chains and hooks between the trusses
        for u,v,z in ((-12.2,0,4.3),(-3.4,-5.5,4.5),(6.0,-11,4.2),(11.6,-5.5,4.4),(2.6,5.5,4.7)):
            q=S_(u,v);c.chain(q[0],q[1],z,6.1);c.bx('fer_clair',q[0],q[1],z-.16,.07,.05,.18,f=2);c.bx('fer_clair',q[0]+.06,q[1],z-.2,.17,.05,.05,f=2);c.bx('fer_clair',q[0]+.13,q[1],z-.18,.045,.05,.12,f=2)
        # the walls: steam pipes on brackets, great doors, tools, boards
        for e,(z,r_) in enumerate(((5.15,.13),(4.98,.07))):
            c.cyl('cuivre' if e else 'fer_rouille',0,-15.42*sx+.0,z,r_,31,12,axis='x',f=2);c.cyl('cuivre' if e else 'fer_rouille',-15.42*sx,0,z,r_,31,12,axis='y',f=2)
        for i in range(-3,4): c.cyl('fer',i*4+2*(.5),-15.42*sx,5.15,.18,.1,12,axis='x',f=2);c.cyl('fer',-15.42*sx,i*4+1,5.15,.18,.1,12,axis='y',f=2)
        def door(x,y,yaw):
            a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,d:(x+u*ca-d*sa,y+u*sa+d*ca)
            for k in range(14): q=P_(-1.52+k*.234,0);c.bx('bois_sombre' if k%3 else 'planches',q[0],q[1],0,.222,.1,2.46,yaw,f=2)
            for z in (.12,1.2,2.24): q=P_(0,.07);c.bx('fer',q[0],q[1],z,3.26,.05,.12,yaw,f=2)
            q=P_(0,.09);c.bx('fer',q[0],q[1],2.44,3.6,.1,.12,yaw,f=2)
            for u in (-1.1,1.1): q=P_(u,.12);c.cyl('fer_clair',q[0],q[1],2.42,.12,.05,14,axis='y' if yaw%180==0 else 'x',f=2)
            q=P_(1.2,.1);c.bx('fer_clair',q[0],q[1],1.0,.06,.07,.34,yaw,f=2)
        q=S_(-2,-15.68);door(q[0],q[1],0 if sx>0 else 180);q=S_(-15.68,6.0);door(q[0],q[1],-90 if sx>0 else 90)
        def rack(x,y,yaw):
            a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,d:(x+u*ca-d*sa,y+u*sa+d*ca)
            q=P_(0,0);c.bx('bois_sombre',q[0],q[1],1.9,2.6,.06,.14,yaw,f=2)
            for i,(u,h) in enumerate(((-1.1,1.7),(-.7,1.5),(-.3,1.75),(.15,1.55),(.6,1.7),(1.05,1.45))):
                q=P_(u,.07);c.bx('planches',q[0],q[1],2.02-h,.045,.045,h,yaw+0,f=2);c.bx('fer_clair' if i%2 else 'fer',q[0],q[1],2.02-h-.02,.24 if i%2 else .1,.05,.3 if i%2 else .2,yaw,f=2)
        q=S_(6,-15.66);rack(q[0],q[1],0 if sx>0 else 180);q=S_(-15.66,-6);rack(q[0],q[1],-90 if sx>0 else 90)
        # the switchboard, with its lamps
        q=S_(10,-15.6);c.bx('vert_machine',q[0],q[1],.5,1.5,.26,1.7,0,f=2)
        for i in range(3): c.bx('fer_clair',q[0]-.45+i*.45,q[1]+.15*sx,1.6,.3,.03,.3,0,f=2);c.bx('lampe',q[0]-.45+i*.45,q[1]+.15*sx,1.2,.08,.04,.08,0,f=2)
    c.text('FONDERIE DU VAL-CENDRÉ',-2,-15.70,2.62,3.7,.52,0);c.text('FONDERIE DU VAL-CENDRÉ',2,15.70,2.62,3.7,.52,180)
    c.text('HALLE 2 · COULÉE',-15.70,6,2.62,3.4,.5,-90,'#7a1f14','#f3e6cc');c.text('HALLE 2 · COULÉE',15.70,-6,2.62,3.4,.5,90,'#7a1f14','#f3e6cc')
    # small things of ours
    c.o=("fut -14.9 6.6 0;fut -14.2 7.1 30;fut 14.9 -6.6 0;fut 14.2 -7.1 30;caisse -14.8 14.6 10;caisse 14.8 -14.6 10;caisse_b -13.7 14.9 40;caisse_b 13.7 -14.9 40;"
         "caisse_b 6.6 9.4 12;caisse_b -6.6 -9.4 12;tonneaux 14.4 2.8 90;tonneaux -14.4 -2.8 90;jerrican -2.6 6.4 20;jerrican 2.6 -6.4 20")
    J,B_='#d9a326','#e4dccb'
    tr=lambda L:[L,[[-a,-b] for a,b in L]]
    c.peinture=dict(traces=[[l,w,o] for L,w,o in (([[-15.2,-15],[-15,-7.5],[-15,1.5],[-13.6,7.6],[-10,8.6],[-4,11.2],[-4,15.4]],.17,.15),([[-13,-14.6],[-7.6,-11],[-3.6,-6],[-3.2,-.6],[-3.4,3.4],[-8,.9],[-12.6,1.4]],.16,.13),([[-1.95,-15.6],[1.9,-12.6],[2.2,-5],[3.2,.4],[8,.2],[14.4,-3]],.17,.14),([[-11.4,-13.2],[-7.4,-8.6],[-8.6,-4.4],[-11.2,-5.2]],.15,.12)) for l in tr(L)],
        flaques=[[x*s,y*s,a,b] for s in (1,-1) for x,y,a,b in ((-3.4,.6,1.5,.9),(-11.6,-6.2,1.1,.8),(1.9,-11.2,.9,1.3),(11.4,-6.6,1.2,.8),(-13.9,3.2,.7,1.1),(6.8,-3.2,1.0,.6))],
        peint=[q for s in (1,-1) for q in (
            ['ligne',[[-9.3*s,-1.25*s],[-1.5*s,-1.25*s],[-1.5*s,-3.95*s],[-9.3*s,-3.95*s],[-9.3*s,-1.25*s]],.09,J],['hachures',*(v for v in (min(-9.25*s,-8.55*s),min(-3.9*s,-1.3*s),max(-9.25*s,-8.55*s),max(-3.9*s,-1.3*s))),J],
            ['hachures',min(-7.9*s,-7.0*s),min(2.7*s,6.3*s),max(-7.9*s,-7.0*s),max(2.7*s,6.3*s),J],
            ['ligne',[[-14.4*s,-13.0*s],[-14.4*s,2.6*s]],.10,B_,[.9,.5]],['ligne',[[-3.7*s,-15.4*s],[-3.7*s,-5.2*s]],.10,B_,[.9,.5]],['ligne',[[1.6*s,-4.6*s],[14.9*s,-4.6*s]],.10,J],['ligne',[[1.6*s,-1.3*s],[9.9*s,-1.3*s]],.08,B_,[.5,.4]],
            ['texte','COULÉE',-5.2*s,3.35*s,.62,0 if s>0 else 180,B_],['texte','DÉFENSE DE STATIONNER',-5.4*s,-.78*s,.34,0 if s>0 else 180,J],
            ['grille',-13.2*s,.6*s,.62,.62],['grille',2.6*s,-9.4*s,.62,.62],['grille',12.6*s,-2.0*s,2.4,.34])]
            +[['texte','A',-11,-5.5,1.9,0,B_],['texte','B',11,5.5,1.9,0,B_],['texte','1',-13.9,-15.1,1.1,0,B_],['texte','2',13.9,15.1,1.1,180,B_]])
    c.points=[['etincelles',-2.5,4.5,.05,36,0],['etincelles',2.5,-4.5,.05,36,0],['etincelles',-2.4,-9.4,1.66,30,0],['etincelles',2.4,9.4,1.66,30,0]]
    c.glow=[[-5,4.5,0,2.4],[5,-4.5,0,2.4],[-2.5,4.5,0,2.6],[2.5,-4.5,0,2.6],[-7.9,4.5,.8,5.5],[7.9,-4.5,.8,5.5],[-2.4,-9.4,1.6,2.6],[2.4,9.4,1.6,2.6]]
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
            with c.seul(): c.box('pierre_taille',min(x,x+.35*s_),max(x,x+.35*s_),a,b,-.55,.06)
            m=max(1,round((b-a)/.95));e=(b-a)/m
            for i in range(m): k=((i*7+int(x))%3-1)*.012;c.face('pierre_taille',x+.175*s_+k,a+(i+.5)*e,-.55,.35,e-.018,.61+k,0,63-32)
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
    # the roof: two straight slopes, rafters, purlins; stone gables cut to the slope; gutters
    for s_ in (1,-1):
        X_=lambda v:-11-v*s_
        c.poutre('tuiles',(X_(5.85),1,4.72),(X_(-.02),1,7.32),16.5,.10);c.poutre('planches',(X_(5.75),1,4.66),(X_(0),1,7.215),16.2,.03)
        for k in range(12): c.poutre('bois_sombre',(X_(5.7),-6.7+k*1.4,4.60),(X_(.05),-6.7+k*1.4,7.11),.09,.13)
        for v in (1.6,3.6): c.poutre('bois_sombre',(X_(v),-6.4,7.12-.443*v-.14),(X_(v),8.4,7.12-.443*v-.14),.15,.17)
        for y in (-7.24,9.24): c.poutre('tuiles',(X_(5.87),y,4.76),(X_(0),y,7.37),.20,.15);c.poutre('bois_sombre',(X_(5.80),y,4.62),(X_(0),y,7.19),.05,.18)
        for y in (-6.5,8.5): c.wedge('pierre',*sorted((X_(5.2),X_(0))),y-.2,y+.2,4.9,7.12,'e' if s_>0 else 'w',f=2)
        c.cyl('zinc',X_(5.95),1,4.64,.085,16.5,10,axis='y',f=2)
        for y in (-6.95,8.95): c.cyl('zinc',X_(5.62),y,.1,.045,4.5,8,f=2);c.poutre('zinc',(X_(5.95),y,4.62),(X_(5.62),y,4.5),.08,.08)
    c.poutre('bois_sombre',(-11,-6.4,6.98),(-11,8.4,6.98),.16,.20);c.cyl('tuiles',-11,1,7.33,.15,16.5,10,axis='y',f=2)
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
        c.sacks(x,y,.84,.6,.72,20);c.sacks(x,y,.66,.46,.24,35,.72)
    c.crates(-12.6,.9,1.6,1.0,1.25,0);c.crates(-7.4,1.2,1.4,1.0,1.1,0,3.0);c.sacks(-12.5,6.4,1.3,.95,1.2,15,3.0);c.crates(-10,-3.6,1.8,1.0,1.2,90,3.0)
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
    c.fence(11,-11,19,-11,2.4);c.fence(19,-11,19,-8,2.4);c.fence(19,-6,19,-.5,2.4);c.fence(19,1.5,19,4,2.4);c.fence(19,4,13,4,2.4)
    c.fence(7,-11,11,-11,1.0)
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
        with c.seul():
            for i in range(n):
                z=i*.19;j=(i*7%3-1)*.04
                c.bx('planches' if i%3 else 'planches_claires',x+j,y,z,l,w,.15,yaw)
                a=math.radians(yaw)
                for u in (-l*.36,l*.36): c.bx('bois_sombre',x+u*math.cos(a),y+u*math.sin(a),z+.15,.1,w,.04,yaw)
        c.pile(x,y,n,l,w,yaw)
    stack(11.5,1.4,11,2.8,1.3);stack(15.6,-.6,6,2.4,1.4,90);stack(16.4,2.0,11,2.6,1.2);stack(11.8,-9.2,7,2.4,1.1)
    stack(5.2,-9.6,11,2.6,1.3,90);stack(5.0,1.2,6,2.2,1.2,90);stack(12.6,7.4,11,3.0,1.3);stack(17.6,8.2,7,2.6,1.3,30)
    stack(9.0,-14.4,11,3.0,1.4,20);stack(17.0,-14.0,6,2.6,1.3);stack(5.6,14.6,7,2.4,1.2,70)
    # west bank and the starts
    c.wall('pierre',-18,-10,-18,-4,2.3,t=.45,cop='pierre_taille');c.wall('pierre',-18,4,-18,10,2.3,t=.45,cop='pierre_taille')
    c.fence(20,5.8,20,11);c.fence(20,-10,20,-5)
    c.wall('pierre',-7.5,-12.5,-3.6,-12.5,2.2,t=.45,cop='pierre_taille');c.wall('pierre',-13,13,-9,13,2.2,t=.45,cop='pierre_taille')
    c.fence(6,7.0,8.6,7.0);c.wall('pierre',-4.2,6.6,-4.2,8.8,2.2,t=.45)
    # sluice gate across the south of the canal: cuts the long view along the water
    for x in (-2,1.85): c.box('bois_sombre',x,x+.15,-9.2,-8.9,-.55,2.6)
    c.box('planches_mouillees',-1.85,.55,-9.12,-8.98,-.55,1.9);c.box('bois_sombre',-2,2,-9.2,-8.9,2.45,2.65)
    # buttresses of the outer wall: no view runs along the edges
    for x,y0,y1 in ((-9,13.6,17),(8,13.2,17),(-12,-17,-13.4),(7.5,-17,-13.6)): c.wall('pierre',x,y0,x,y1,2.4,t=.6,cop='pierre_taille')
    c.logs(4.6,8.8,2.4,1.1,2.1,130);c.straw(-16.6,-10.4,2.4,1.1,2.1,137);c.crates(3.9,-1.6,1.9,1.0,2.1,128);c.logs(-5.2,-11,2.4,1.1,2.1,100);c.logs(8.8,-7.6,2.2,1.0,2.1,108);c.wall('pierre',-15,-17,-15,-13.8,2.4,t=.6,cop='pierre_taille');c.straw(-9.0,11.1,2.2,1.0,2.1,68);c.crates(10.8,-0.8,2.2,1.0,2.1,69)
    # stacks of planks (sacks of flour in the mill) where the long views ran
    for x,y,a in ((4.2,12.1,89),(-5.5,12.6,77),(-3.5,-4.7,84),(4.4,-12.3,93),(4.1,5.8,89),(5.7,-3.2,28),(-3.9,-2.7,112),(10.5,-5.1,118),(3.4,2.7,103),(7.5,.5,91),(-3.8,4.9,21)):
        with c.seul():
            for i in range(11): c.bx('planches' if i%3 else 'planches_claires',x,y,i*.19,2.4,1.1,.16,a)
        c.pile(x,y,11,2.4,1.1,a)
    c.sacks(-7.2,-2.0,2.0,1.0,1.5,32);c.sacks(-7.2,-2.0,1.5,.95,.6,37,1.5)
    # the woodshed and the cart shed: they cut the two long diagonals
    c.fence(-14,-9.6,-9.5,-11.6);c.fence(9.5,11.4,14.5,10.0);c.wall('pierre',-15,11,-11.6,10.2,2.2,t=.45,cop='pierre_taille');c.fence(11,-13,14.5,-12)
    # ---- what makes them a mill and a sawmill (nothing here stops anybody)
    for cx,cy in ((-16,-6.5),(-6,-6.5),(-6,8.5),(-16,8.5)):   # corner stones
        ex,ey=(1 if cx<-11 else -1),(1 if cy<0 else -1)
        for i in range(12): lx,ly=((.62,.40) if i%2 else (.40,.62));c.box('pierre_taille',*sorted((cx-.235*ex,cx+(lx-.2)*ex)),*sorted((cy-.235*ey,cy+(ly-.2)*ey)),i*.41,i*.41+.385,f=2)
    c.box('pierre_taille',-16.26,-5.74,-6.76,-6.72,2.84,3.02,f=2);c.box('pierre_taille',-16.26,-5.74,8.72,8.76,2.84,3.02,f=2);c.box('pierre_taille',-16.26,-16.22,-6.76,8.76,2.84,3.02,f=2)
    def shutter(x,y,w,z,yaw,h=1.1):   # two leaves held open against the wall
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a)
        for e in (-1,1):
            u=e*(w/2+w/4+.04);px,py=x+u*ca+.25*sa,y+u*sa-.25*ca;c.bx('volet',px,py,z,w/2,.05,h,yaw,f=2)
            for q in (.16,h-.26): c.bx('volet',px+.03*sa,py-.03*ca,z+q,w/2-.04,.03,.1,yaw,f=2)
        c.bx('pierre_taille',x+.24*sa,y-.24*ca,z-.12,w+.3,.12,.12,yaw,f=2)
    shutter(-8.4,-6.5,1.2,1.0,0);shutter(-6,.1,1.2,1.0,90);shutter(-8.6,8.5,1.2,1.0,180);shutter(-16,1.4,1.2,1.0,-90)
    shutter(-13.3,-6.5,1.4,3.95,0,.95);shutter(-8.7,-6.5,1.4,3.95,0,.95);shutter(-6,-3.8,1.4,3.95,90,.95);shutter(-9.7,8.5,1.4,3.95,180,.95);shutter(-16,4.8,1.4,3.95,-90,.95);shutter(-16,-1.2,1.4,3.95,-90,.95)
    c.box('brique',-13.7,-12.9,5.4,6.2,6.24,8.2,f=2);c.box('pierre_taille',-13.8,-12.8,5.3,6.3,8.2,8.34,f=2)
    for x,y in ((-13.5,5.65),(-13.1,5.95)): c.cyl('tuiles',x,y,8.34,.13,.4,12,f=2)
    def lamp(x,y,z,yaw):   # an iron arm and its lantern
        a=math.radians(yaw);dx,dy=math.sin(a),-math.cos(a);c.bx('fer',x+dx*.25,y+dy*.25,z+.42,.04,.5,.04,yaw,f=2);c.bx('lampe',x+dx*.45,y+dy*.45,z+.08,.15,.15,.24,yaw,f=2);c.bx('fer',x+dx*.45,y+dy*.45,z+.32,.22,.22,.05,yaw,f=2);c.bx('fer',x+dx*.45,y+dy*.45,z+.04,.19,.19,.04,yaw,f=2)
    lamp(-11.0,-6.72,2.2,0);lamp(-5.78,-1.9,2.2,90);lamp(-12.4,8.72,2.2,180);lamp(-16.22,-1.4,2.2,-90)
    for x,y in ((-13.4,-2.75),(-8.4,-2.75),(-13.4,1),(-8.4,1),(-13.4,4.75),(-8.4,4.75)): c.cyl('fer',x,y,2.5,.015,.36,6,f=2);c.cyl('lampe',x,y,2.42,.07,.09,10,f=2);c.cyl('fer',x,y,2.5,.2,.07,14,r2=.05,f=2)
    c.text('MOULIN DU BIEF · 1784',-11,-6.74,3.2,3.6,.5,0,'#e6dcc2','#3a2a1c');c.text('MOULIN DU BIEF · 1784',-5.74,-.4,3.2,3.6,.5,90,'#e6dcc2','#3a2a1c')
    # the joists under the loft
    for k in range(9): c.box('bois_sombre',-15.9,-6.1,-6.1+k*1.72,-5.98+k*1.72,2.72,2.86,f=2) if not -1.2<-6.1+k*1.72<4.2 else c.box('bois_sombre',-14.2,-6.1,-6.1+k*1.72,-5.98+k*1.72,2.72,2.86,f=2)
    # the sawmill: braces, lamps, sawdust, the rails of the log carriage, its board
    for x in (7,11,15,19):
        for y in (-11,-3.5,4):
            zt=4.1 if x!=7 else 3.0
            for e in (-1,1):
                if x+e*.9<6.5 or x+e*.9>19.5: continue
                for k in range(6): c.bx('bois_sombre',x+e*(.16+k*.14),y,zt-.92+k*.14,.17,.1,.2,0,f=2) if zt>4 else None
    for x,y in ((9,-7.2),(13,-7.2),(17,-7.2),(13,.3),(17,.3)): c.cyl('fer',x,y,3.5,.015,.95,6,f=2);c.cyl('lampe',x,y,3.42,.08,.1,10,f=2);c.cyl('vert_machine',x,y,3.5,.28,.12,16,r2=.06,f=2)
    for x,y,r_ in ((14.3,-5.4,.85),(12.6,-4.6,.5),(17.9,-10.2,.7),(9.9,3.2,.6)):
        for z,q,w in ((0,1,.10),(.10,.72,.10),(.20,.42,.09)): c.cyl('sciure',x,y,z-.02,r_*q,w+.02,18,r2=r_*(q-.27),f=2)
    for y in (-7.0,-6.2): c.box('fer',11.0,15.8,y-.03,y+.03,.0,.06,f=2)
    c.text('SCIERIE DU VAL',13,-11.12,1.75,3.4,.5,0,'#5b2f1c','#f0dfbf');c.text('SCIERIE DU VAL',19.12,-1.7,1.75,3.0,.5,90,'#5b2f1c','#f0dfbf')
    for x,h_ in ((11.6,1.3),(12.2,1.5),(12.8,1.2),(16.9,1.4),(17.5,1.3)): c.bx('planches_claires',x,-10.86,.75,.045,.045,h_,0,f=2);c.bx('fer_clair',x,-10.86,.72,.26,.04,.2,0,f=2)
    for x,y,w,h,o in ((14,-6,3.4,2.0,.9),(9.5,-8.5,1.8,1.6,.7),(16.5,1.4,2.2,1.5,.7),(11.5,3.2,1.6,1.2,.6),(8.4,-2,1.4,2.4,.5)): c.stain('sciure',x,y,w,h,x*13%60,o)
    for x,y,w,h,o in ((-9.6,-1.2,2.0,1.8,.5),(-9.6,3.4,2.0,1.8,.5),(-7.4,6.8,1.3,1.1,.45)): c.stain('toile',x,y,w,h,x*31%90,o)
    for x,y,w,h,o in ((-17.6,.3,1.4,3.6,.8),(-18.6,-12,2.4,1.6,.7),(-3.6,-8.6,1.0,2.4,.7),(3.8,-7.6,1.1,2.2,.7),(20.7,0,1.2,4.4,.8),(4.2,7.6,1.6,1.2,.6),(-4.3,.8,1.2,2.6,.6),(13,9,3.6,1.4,.6),(4.3,-14.6,1.4,1.5,.6)): c.stain('sable_sol',x,y,w,h,x*7%25,o)
    c.points=[['gouttes',0,2.35,2.2,46,.3],['gouttes',0,-2.35,1.6,30,.3]]
    # ---- the great wheel, in its stone pit in the middle of the canal
    c.box('pierre',-.95,-.72,-2.75,2.75,-.55,1.05);c.box('pierre',.72,.95,-2.75,2.75,-.55,1.05)
    c.box('pierre',-.72,.72,-2.75,-2.55,-.55,1.05);c.box('pierre',-.72,.72,2.55,2.75,-.55,1.05)
    for a in ((-1.0,-.67,-2.8,2.8),(.67,1.0,-2.8,2.8),(-.67,.67,-2.8,-2.5),(-.67,.67,2.5,2.8)): c.box('pierre_taille',*a,1.05,1.10,f=2)   # the coping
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
         "caisse_b -3.6 1.6 10;tonneaux -7.8 10.4 90;table_pique -18.5 13.5 20;caisse 21 14.6 20;fut 20.8 -14.8 0;caisse_b 3.4 -2.0 30;tonneaux 14 14.6 0;caisse 3.6 8.0 5;buisson_0 -21.4 -14.6 0;buisson_1 -21.3 -4.6 60;buisson_0 -21.2 11.4 120;buisson_1 -14.8 15.9 20;buisson_2 -6.6 15.8 80;buisson_0 21.3 -9.8 200;buisson_1 21.2 6.6 40;buisson_2 12.4 15.8 150;buisson_0 3.6 -15.9 90;buisson_2 -8.2 -15.9 10")
    c.glow=[]
    c.clair=[[-15.95,-6.05,-6.45,8.45,-.1,2.9,1.75],[-15.95,-6.05,-6.45,8.45,2.9,8,1.6],[6.9,19.1,-11.1,4.1,-.1,4.6,1.35]]
    verdure(c)
    return c
def libre(c):
    """is a circle of the ground free of all that stands there? (floor of the map, up to the knee)"""
    M,X,Y=raster(c,.02,.5)
    def f(x,y,q):
        a,b=int((y+Y)/RES),int((x+X)/RES);k=max(1,int(round(q/RES)));return a-k>=0 and b-k>=0 and a+k<M.shape[0] and b+k<M.shape[1] and not M[a-k:a+k+1,b-k:b+k+1].any()
    return f
def verdure(c):
    """grass, nettles, ivy and dead leaves: at the foot of the walls, along the water, never inside nor in a doorway"""
    A=random.Random(1784);ok=libre(c);U=A.uniform;dedans=lambda x,y:(-16.3<x<-5.7 and -6.8<y<8.8) or (6.9<x<19.1 and -11.1<y<4.1) or abs(x)<2.45 or 9.2<y<12.8 and abs(x)<6
    def pose(x,y,h,cel,k=1.): c.plantes.append([cel,R(x),R(y),-.03,R(h),R(U(0,180)),R(U(1.0,1.35)*(1.7 if cel in (7,8) else 1)),R(h*k)])
    def pied(x0,y0,x1,y1,nx,ny,d,haut=1.):
        L=math.hypot(x1-x0,y1-y0);n=int(L*d)
        for i in range(n):
            u=(i+U(.1,.9))/n;e=U(.10,.34);x,y=x0+(x1-x0)*u+nx*e,y0+(y1-y0)*u+ny*e
            if dedans(x,y) or not ok(x,y,.05): continue
            cel=A.choice((0,1,2,3,0,1,4,11,5,7,6,8,9,10));pose(x,y,{4:.85,11:.8,7:.66,5:.5,6:.45,8:.34,9:.95,10:.9}.get(cel,U(.38,.62))*U(.85,1.1)*haut,cel)
    X,Y=22.5,17
    pied(-X+.3,-Y,-X+.3,Y,1,0,1.7);pied(X-.3,-Y,X-.3,Y,-1,0,1.7);pied(-X,-Y+.3,-2.6,-Y+.3,0,1,1.7);pied(2.6,-Y+.3,X,-Y+.3,0,1,1.7);pied(-X,Y-.3,-2.6,Y-.3,0,-1,1.7);pied(2.6,Y-.3,X,Y-.3,0,-1,1.7)
    dedans_=dedans;dedans=lambda x,y:abs(x)<2.4 or (-16.2<x<-5.8 and -6.7<y<8.7) or (7.05<x<18.95 and -10.95<y<3.95)
    for a in ((-16,-6.72,-14,-6.72,0,-1),(-12.1,-6.72,-6,-6.72,0,-1),(-16,8.72,-13.9,8.72,0,1),(-12,8.72,-6,8.72,0,1),(-16.22,-6.5,-16.22,-4.5,-1,0),(-16.22,-2.6,-16.22,4.4,-1,0),(-5.78,-3.4,-5.78,5.4,1,0)): pied(*a,1.5,.8)
    for a in ((11,-11.16,19,-11.16,0,-1),(19.16,-11,19.16,-8,1,0),(19.16,-6,19.16,-.5,1,0),(13,4.16,19,4.16,0,1)): pied(*a,1.6,.8)
    for x in (-2.42,2.42):
        for a,b in ((-16.6,-14.6),(-11.8,-5.6),(-3.4,3.7),(5.7,9.1),(12.9,16.6)): pied(x,a,x,b,1 if x>0 else -1,0,1.1,.62)
    for i in range(130):
        x,y=U(-X+.8,X-.8),U(-Y+.8,Y-.8)
        if not dedans(x,y) and ok(x,y,.12): pose(x,y,U(.22,.40),A.choice((0,1,2,3,8,6)))
    for i in range(90):
        x,y=(U(-X+.5,X-.5),U(-Y+.5,Y-.5)) if i%3 else (A.choice((-1,1))*U(19,22),U(-Y+.6,Y-.6))
        if abs(x)>2.6 and not dedans(x,y) and ok(x,y,.3): q=U(.7,1.25);c.feuilles.append([A.choice((12,13,12,13,15,14)),R(x),R(y),.022,R(q),R(U(0,180)),R(U(.8,1.1)),R(q)])
    # ivy: hangs from the top of the walls
    def lierre(x,y,haut,w,h,yaw): c.lierre.append([A.randrange(4),R(x),R(y),R(haut-h),R(h),yaw,R(U(.8,1.05)),R(w)])
    for x,w,h in ((-20,2.2,2.3),(-18.3,1.7,1.9),(-9.6,2.1,2.0),(-7.9,1.6,1.5),(5.1,2.0,2.0),(13.6,2.2,2.2),(15.2,1.7,1.7),(20.4,2.0,2.3)): lierre(x,-Y+.33,2.82,w,h,180);lierre(-x+.7,Y-.33,2.82,w,h,0)
    for y,w,h in ((-13.4,2.2,2.2),(-9.2,1.8,1.7),(1.2,2.1,2.0),(6.6,2.3,2.3),(8.3,1.6,1.6),(14.2,2.0,2.2)): lierre(-X+.33,y,2.82,w,h,90);lierre(X-.33,-y,2.82,w,h,-90)
    for x,z,w,h in ((-15.2,4.75,2.0,2.6),(-14.3,4.75,1.6,1.7),(-15.4,2.6,1.7,2.4)): lierre(x,-6.75,z,w,h,0)
    for y,z,w,h in ((7.2,4.7,2.1,2.7),(8.1,4.7,1.5,3.6),(6.4,4.7,1.3,1.5)): lierre(-5.75,y,z,w,h,90)
    for y,z,w,h in ((-5.9,4.7,1.8,3.0),(.6,2.9,1.6,1.6)): lierre(-16.26,y,z,w,h,-90)

C=[]
# ---------------------------------------------------------------------------------------------- checks and pictures
OU=[.5]   # where the covers are when one looks
def prims(c):
    for p in c.P: yield p,(0,0,0)
    for g in c.G:
        if g['type']=='slide':
            for p in g['P']: yield p,(g['a'][0]+(g['b'][0]-g['a'][0])*OU[0],g['a'][1],0)
def foot(p,o):
    """footprint (cx,cy,w,h,yaw), z0, z1, stops bodies"""
    if p[0]=='b': return (p[2]+o[0],p[3]+o[1],p[5],p[6],p[8]),p[4]-p[7]/2,p[4]+p[7]/2,p[9]&1
    if p[0]=='c':
        _,m,x,y,z,r,r2,h,n,ax,f=p;r=max(r,r2)
        if ax=='z': return (x+o[0],y+o[1],2*r*.9,2*r*.9,0),z,z+h,f&1
        if not isinstance(ax,str): return (x+o[0],y+o[1],h,2*r,ax),z-r,z+r,f&1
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
def assise(c):
    """the soft shadow at the foot of all that stands"""
    L=[];vus=set()
    for p in c.P:
        f=foot(p,(0,0,0))
        if not f or not f[3] or f[1]>.12 or f[2]<.45: continue
        cx,cy,w,h,yaw=f[0]
        if min(w,h)<.12 or min(w,h)>4.5: continue
        k=(round(cx,1),round(cy,1),round(w),round(h))
        if k in vus or c.k['id']=='moulin' and abs(cx)<1.9 and abs(cy)<16.5: continue
        vus.add(k);L.append([R(cx),R(cy),R(w),R(h),R(yaw)])
    return L
def tris(c):
    """how many triangles are drawn"""
    q=lambda v:max(1,min(6,math.ceil(v/1.6)));n=0
    for p,fin in [(p,1) for p in c.P]+[(p,0) for g in c.G for p in g['P']]:
        if not p[-1]&2: continue
        if p[0] in 'bk':
            a,b,d=(q(p[5]),q(p[6]),q(p[7])) if fin else (1,1,1);m=p[9] if p[0]=='k' else 63
            n+=2*(b*d*((m&1)+(m>>1&1))+a*d*((m>>2&1)+(m>>3&1))+a*b*((m>>4&1)+(m>>5&1)))
        else: n+={'c':4*p[8] if p[0]=='c' else 0,'e':100,'w':12,'l':12,'a':12}[p[0]]
    return n
C[:]=[fonderie(),moulin()]
if __name__=='__main__':
    data={}
    for c in C:
        V=[]
        for OU[0] in ((0,.33,.67,1) if c.k['id']=='fonderie' else (.5,)): V.append(sight(c))
        OU[0]=.5;c.sight=max(V,key=lambda q:q[0]);b,n=starts(c);lost,free=walk(c)
        print(f"{c.k['id']}: vue max {c.sight[0]:.1f} m {c.sight[1] and [[round(float(q),1) for q in e] for e in c.sight[1]]} ; départs visibles {b}/{n} ; sol non joint {lost:.1f} m² sur {free:.0f} ; {len(c.P)} formes, {len(c.G)} mobiles, {tris(c)/1000:.1f} k triangles dessinés + {len(c.modeles)} objets, {len(c.plantes)} touffes")
        open(f"{D}/vues/{c.k['id']}.svg",'w').write(svg(c))
        data[c.k['id']]=dict(sol=c.floor,decals=getattr(c,'decals',[]),eau=getattr(c,'water',[]),P=c.P,G=c.G,glow=c.glow,o=c.o,textes=c.k.get('_t',[]),taches=c.k.get('_s',[]),points=getattr(c,'points',[]),clair=getattr(c,'clair',[]),modeles=c.modeles,verre=c.verre,rais=c.rais,halos=c.halos,plantes=c.plantes,lierre=c.lierre,feuilles=c.feuilles,assise=assise(c),peinture=getattr(c,'peinture',None))
    open(D+'/neuf/deux_data.js','w').write('// Made by outils/cartes.py: do not edit by hand.\nexport const DEUX='+json.dumps(data,separators=(',',':'),ensure_ascii=False)+';\nexport const FICHES='+json.dumps([{a:b for a,b in c.k.items() if a[0]!='_'} for c in C],ensure_ascii=False)+';\n')
