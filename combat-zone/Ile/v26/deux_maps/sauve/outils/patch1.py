import sys
p=sys.path[0]+'/cartes.py';t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
r("""# ====================================================================================================== LA FONDERIE
""","""    # ---- things cast here and there (what stops is what one sees)
    def gears(s,x,y,n,r=.8,mat='fer_rouille'):
        \"\"\"great cast wheels lying one on the other\"\"\"
        z=0
        for i in range(n):
            q=r-(i*7%3)*.05;h=.54;s.cyl(mat if i%2 else 'fer',x,y,z,q-.09,h,22);T=22
            for k in range(T): a=(k+.5*(i%2))*2*math.pi/T;s.bx(mat if i%2 else 'fer',x+(q-.05)*math.cos(a),y+(q-.05)*math.sin(a),z+.05,.13,.11,h-.1,math.degrees(a),f=2)
            s.cyl('fer_clair',x,y,z+h,.2,.012,14,f=2);z+=h
        s.cyl('fer_clair',x,y,z,.24,.05,16,f=2)
        for k in range(5): a=k*2*math.pi/5+.3;s.cyl('sable',x+.46*math.cos(a),y+.46*math.sin(a),z,.14,.008,12,f=2)
    def bell(s,x,y,yaw=0):
        \"\"\"a bell just out of its mould, on two beams\"\"\"
        a=math.radians(yaw)
        for u in (-.42,.42): s.bx('bois_sombre',x-u*math.sin(a),y+u*math.cos(a),0,1.5,.2,.2,yaw)
        z=.2
        for r0,r1,h in ((.74,.70,.10),(.70,.56,.22),(.56,.47,.34),(.47,.42,.30),(.42,.30,.12),(.30,.12,.06)): s.cyl('bronze',x,y,z,r0,h,28,r2=r1);z+=h
        for q,e in ((.3,.71),(.55,.575),(1.02,.45)): s.cyl('bronze_vif',x,y,q,e+.012,.035,28,f=2)
        for u in (-.09,.09): s.bx('bronze',x+u*math.cos(a),y+u*math.sin(a),z,.06,.08,.18,yaw)
        s.bx('bronze',x,y,z+.14,.26,.09,.07,yaw)
    def pipes(s,x,y,n=3,l=1.9,r=.27,axis='x',mat='fer_rouille'):
        \"\"\"cast pipes piled between two posts\"\"\"
        for j in range(n):
            for i in range(n-j):
                u=(i-(n-1-j)/2)*2*r;z=r+j*r*1.74;d=(0,u) if axis=='x' else (u,0);s.cyl(mat,x+d[0],y+d[1],z,r,l,14,axis=axis)
                for e in (-1,1):
                    q=(x+e*(l/2-.05),y+u) if axis=='x' else (x+u,y+e*(l/2-.05));s.cyl('fer',q[0],q[1],z,r+.012,.1,14,axis=axis,f=2)
                    q=(x+e*(l/2+.004),y+u) if axis=='x' else (x+u,y+e*(l/2+.004));s.cyl('sable',q[0],q[1],z,r*.76,.01,14,axis=axis,f=2)
        for e in (-1,1):
            u=e*(n*r+.07);q=(x,y+u) if axis=='x' else (x+u,y);s.bx('fer',q[0],q[1],0,.1,.1,.8)
    def chain(s,x,y,z0,z1):
        n=int((z1-z0)/.13)
        for i in range(n): s.bx('fer',x,y,z0+i*.13,.075 if i%2 else .03,.03 if i%2 else .075,.15,f=2)
    def text(s,t,x,y,z,w,h,yaw,bg='#2b2320',fg='#e9d9b8'):
        \"\"\"a painted board; yaw 0: read from the south\"\"\"
        s.k.setdefault('_t',[]).append([t,R(x),R(y),R(z),w,h,yaw,bg,fg])

# ====================================================================================================== LA FONDERIE
""")
# the covers of the foundry are no longer all the same boxes
r("""            c_=P(x,y);mould(c_[0],c_[1],n,0,w,1.5 if w<2 else 1.3)""","""            c_=P(x,y);q={(-9.4,-10.4):'g4',(3.4,-12):'g4',(5.2,-6.2):'g4',(13.2,-12.0):'g3',(-1.6,-13.4):'b',(-13.4,-2.4):'b',(-6.4,-1.0):'p'}.get((x,y))
            if q and q[0]=='g': c.gears(c_[0],c_[1],int(q[1]),.84 if w>1.6 else .8)
            elif q=='b': c.bell(c_[0],c_[1],20*sx)
            elif q=='p': c.pipes(c_[0],c_[1],2,1.6,.34)
            else: mould(c_[0],c_[1],n,0,w,1.5 if w<2 else 1.3)""")
r("""    # small things of ours
    c.o=("fut -14.9""","""    # what makes the hall a foundry: nothing below stops anybody, all of it lies flat, hangs high or hugs a wall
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
        for x,y,w,h,a in ((-11,-10.6,5.2,3.2,7),(-5.6,-11.8,3.6,3.0,-14),(4.4,-11.4,3.8,3.4,10),(9.4,-11.2,3.4,4.4,-8),(-6,-6.6,4.6,2.4,4),(6,-6.4,3.0,3.0,22),(-13.4,-3.2,2.6,3.4,12)):
            q=S_(x,y);c.bx('sable_sol',q[0],q[1],-.03,w,h,.036,a,f=2);c.bx('sable_sol',q[0]+.5,q[1]-.4,-.03,w*.7,h*1.2,.038,a+33,f=2)
        q=S_(-7.0,4.5);c.bx('suie',q[0],q[1],-.03,2.4,3.6,.034,0,f=2)
        for u in (-1,1):
            c.box('jaune',*sorted((-9.2*sx,-.95*sx-1.05*sx)),-2.6*sx+u*1.35-.045,-2.6*sx+u*1.35+.045,-.03,.014,f=2)
        for i in range(12): q=S_(-8.9,-3.75+i*.2);c.bx('jaune',q[0],q[1],-.03,.5,.09,.044,35,f=2)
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
        for i in range(3): c.bx('fer_clair',q[0]-.45+i*.45,q[1]+.15*sx,1.6,.3,.03,.3,0,f=2);c.bx('vitre_soir',q[0]-.45+i*.45,q[1]+.15*sx,1.2,.08,.04,.08,0,f=2)
    c.text('FONDERIE DU VAL-CENDRÉ',-2,-15.70,2.62,3.7,.52,0);c.text('FONDERIE DU VAL-CENDRÉ',2,15.70,2.62,3.7,.52,180)
    c.text('HALLE 2 · COULÉE',-15.70,6,2.62,3.4,.5,-90,'#7a1f14','#f3e6cc');c.text('HALLE 2 · COULÉE',15.70,-6,2.62,3.4,.5,90,'#7a1f14','#f3e6cc')
    # small things of ours
    c.o=("fut -14.9""")
r("glow=c.glow,o=c.o)","glow=c.glow,o=c.o,textes=c.k.get('_t',[]))")
r("json.dumps([c.k for c in C],ensure_ascii=False)","json.dumps([{a:b for a,b in c.k.items() if a!='_t'} for c in C],ensure_ascii=False)")
open(p,'w',encoding='utf8').write(t)
