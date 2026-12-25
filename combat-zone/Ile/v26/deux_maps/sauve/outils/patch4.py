import sys,json,re
D=sys.path[0]+'/..'
class F:
    def __init__(s,p):s.p=D+'/'+p;s.t=open(s.p,encoding='utf8').read()
    def r(s,a,b,n=1):
        assert s.t.count(a)==n,(s.p,s.t.count(a),a[:90]);s.t=s.t.replace(a,b);return s
    def w(s):open(s.p,'w',encoding='utf8').write(s.t)
P=F('neuf/deux_pose.js')
P.r("else if(ax==='y')g.rotateX(-Math.PI/2);else dz=h/2;","else if(ax==='y')g.rotateX(-Math.PI/2);else if(ax==='z')dz=h/2;else g.rotateZ(-Math.PI/2).rotateY(ax*D2R);")
P.r(" fonte_vive:[null,"," paille:['Terreau',[2.7,2.05,.95],.9],bout:['Plancher brut',[1.15,.98,.74],1.2],\n fonte_vive:[null,")
P.w()
A=F('outils/apercu.py')
A.r("p={'z':(u,v,e),'x':(e,u,v),'y':(u,e,v)}[ax]","p={'z':(u,v,e),'x':(e,u,v),'y':(u,e,v)}[ax] if isinstance(ax,str) else (e*math.cos(math.radians(ax))-u*math.sin(math.radians(ax)),e*math.sin(math.radians(ax))+u*math.cos(math.radians(ax)),v)")
A.r("mousse=(92,104,60))","mousse=(92,104,60),fonte=(76,74,74),paille=(214,176,92),bout=(196,164,120),lampe=(255,226,160))")
A.r("in('fonte_vive','vitre_soir')","in('fonte_vive','vitre_soir','lampe')")
A.w()
C=F('outils/cartes.py')
C.r("        return (x+o[0],y+o[1],h if ax=='x' else 2*r,2*r if ax=='x' else h,0),z-r,z+r,f&1","        if not isinstance(ax,str): return (x+o[0],y+o[1],h,2*r,ax),z-r,z+r,f&1\n        return (x+o[0],y+o[1],h if ax=='x' else 2*r,2*r if ax=='x' else h,0),z-r,z+r,f&1")
C.r("    def chain(s,x,y,z0,z1):","""    def logs(s,x,y,l,w,t,yaw):
        \"\"\"trunks held between stakes; what stops is one block of the same size\"\"\"
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);r=w/4-.01;n=max(1,int((t-2*r)/(r*1.74))+1);s.bx('ecorce',x,y,0,l,w,t,yaw,f=1)
        for j in range(n):
            for i in range(2):
                v=(i-.5)*2*r+(.055 if j%2 else -.055);q=P_(((i+j)%3-1)*.05,v);R_=r-.012*((i*3+j)%3);z=r+j*r*1.76
                s.cyl('ecorce',q[0],q[1],z,R_,l,12,axis=yaw,f=2)
                for e in (-1,1): q2=P_(((i+j)%3-1)*.05+e*(l/2+.004),v);s.cyl('bout',q2[0],q2[1],z,R_*.86,.012,12,axis=yaw,f=2)
        for u in (-l*.36,l*.36):
            for v in (-w/2,w/2): q=P_(u,v);s.bx('bois_sombre',q[0],q[1],0,.09,.09,t+.12,yaw,f=2)
    def crates(s,x,y,l,w,t,yaw):
        \"\"\"two great packing cases, framed\"\"\"
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);s.bx('planches',x,y,0,l,w,t,yaw,f=1);n=2;h=t/n
        for j in range(n):
            e=.04*(j%2);L_,W_=l-.08-e,w-.08-e;s.bx('planches' if j else 'planches_claires',x,y,j*h+.03,L_,W_,h-.05,yaw,f=2)
            for v in (-1,1):
                for z in (.02,h-.13): q=P_(0,v*(W_/2+.02));s.bx('bois_sombre',q[0],q[1],j*h+z,L_+.06,.045,.11,yaw,f=2);q=P_(v*(L_/2+.02),0);s.bx('bois_sombre',q[0],q[1],j*h+z,.045,W_+.06,.11,yaw,f=2)
                for u in (-1,-.0,1): q=P_(u*(L_/2-.05),v*(W_/2+.02));s.bx('bois_sombre',q[0],q[1],j*h+.1,.11,.045,h-.22,yaw,f=2)
                for u in (-1,1): q=P_(v*(L_/2+.02),u*(W_/2-.05));s.bx('bois_sombre',q[0],q[1],j*h+.1,.045,.11,h-.22,yaw,f=2)
    def straw(s,x,y,l,w,t,yaw):
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);s.bx('paille',x,y,0,l,w,t,yaw,f=1);n=4;h=t/n
        for j in range(n):
            m=2 if j%2 else 3
            for i in range(m):
                q=P_((i-(m-1)/2)*l/m,.03*((i+j)%2));s.bx('paille',q[0],q[1],j*h+.005,l/m-.03,w-.05,h-.015,yaw+((i*5+j*3)%5-2)*.8,f=2)
                for u in (-.22,.22): q2=P_((i-(m-1)/2)*l/m+u*l/m,.03*((i+j)%2));s.bx('bois_sombre',q2[0],q2[1],j*h+.0,.025,w-.03,h-.0,yaw,f=2)
    def fence(s,x0,y0,x1,y1,h=2.3):
        \"\"\"a board fence: boards, posts, two rails\"\"\"
        L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));ux,uy=(x1-x0)/L,(y1-y0)/L;s.bx('planches',(x0+x1)/2,(y0+y1)/2,0,L,.2,h,a,f=1);n=int(L/.21)
        for i in range(n): c=(i+.5)*L/n;s.bx(('planches','planches_mouillees','planches','planches_claires')[(i*7)%4],x0+ux*c,y0+uy*c,.02,L/n-.012,.06,h-.02-.07*((i*5)%3),a,f=2)
        m=max(1,round(L/1.7))
        for i in range(m+1): c=min(max(.06,i*L/m),L-.06);s.bx('bois_sombre',x0+ux*c,y0+uy*c,0,.13,.2,h+.06,a,f=2)
        for z in (.35,1.65): s.bx('bois_sombre',(x0+x1)/2,(y0+y1)/2,z,L,.15,.12,a,f=2)
    def chain(s,x,y,z0,z1):""")
# the plain blocks of the mill become trunks, cases, straw; same places, same sizes
for x,y,w,h,yaw,q in((4.6,8.8,2.4,1.1,130,'logs'),(-16.6,-10.4,2.4,1.1,137,'straw'),(3.9,-1.6,1.9,1.0,128,'crates'),(-5.2,-11,2.4,1.1,100,'logs'),(8.8,-7.6,2.2,1.0,108,'logs'),(-9.0,11.1,2.2,1.0,68,'straw'),(10.8,-.8,2.2,1.0,69,'crates')):
    m=re.search(r"c\.bx\('planches',%s,%s,0,%s,%s,2\.1,%d\)"%tuple([re.escape(re.sub(r'^0|(?<=-)0(?=\.)','',str(v))) if abs(v)<1 else re.escape(str(v)) for v in(x,y,w,h)]+[yaw]),C.t);assert m,(x,y);C.t=C.t.replace(m[0],f"c.{q}({x},{y},{w},{h},2.1,{yaw})")
C.r("    c.bx('planches',-12.6,.9,0,1.6,1.0,1.25,0);c.bx('planches',-7.4,1.2,3.0,1.4,1.0,1.1,0)","    c.crates(-12.6,.9,1.6,1.0,1.25,0);c.bx('planches',-7.4,1.2,3.0,1.4,1.0,1.1,0)")
for a in("c.wall('planches',20,5.8,20,11,2.3,t=.2)","c.wall('planches',20,-10,20,-5,2.3,t=.2)","c.wall('planches',6,7.0,8.6,7.0,2.3,t=.2)","c.wall('planches',-14,-9.6,-9.5,-11.6,2.3,t=.2)","c.wall('planches',9.5,11.4,14.5,10.0,2.3,t=.2)","c.wall('planches',11,-13,14.5,-12,2.3,t=.2)"):
    C.r(a,a.replace("c.wall('planches',","c.fence(").replace(",2.3,t=.2)",")"))
C.r("    # ---- the great wheel, in its stone pit","""    # ---- what makes them a mill and a sawmill (nothing here stops anybody)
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
    for k in range(16): c.bx('tuiles',-11,-6.6+k,7.36,.34,.96,.12,0,f=2)   # ridge, chimney
    c.box('brique',-13.7,-12.9,5.4,6.2,5.6,8.2,f=2);c.box('pierre_taille',-13.8,-12.8,5.3,6.3,8.2,8.34,f=2)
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
    c.points=[['gouttes',0,2.35,2.2,46,.3],['gouttes',0,-2.35,1.6,30,.3]]
    # ---- the great wheel, in its stone pit""")
# bushes and leaves against the outer walls
C.r('tonneaux 14 14.6 0;caisse 3.6 8.0 5;pneu 18 13 0")','tonneaux 14 14.6 0;caisse 3.6 8.0 5;buisson_0 -21.4 -14.6 0;buisson_1 -21.3 -4.6 60;buisson_0 -21.2 11.4 120;buisson_1 -14.8 15.9 20;buisson_2 -6.6 15.8 80;buisson_0 21.3 -9.8 200;buisson_1 21.2 6.6 40;buisson_2 12.4 15.8 150;buisson_0 3.6 -15.9 90;buisson_2 -8.2 -15.9 10")')
C.w()
