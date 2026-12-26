import sys,re
p=sys.path[0]+'/cartes.py';t=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def bloc(a,b,neuf):
    """from the text a up to (not including) the text b"""
    global t
    assert t.count(a)==1,(t.count(a),a[:90]);i=t.index(a);j=t.index(b,i+1);t=t[:i]+neuf+t[j:]
# ---------- what stops and what is seen, apart ----------
r("""    def __init__(me,**k): me.P=[];me.G=[];me.k=k;me.cur=me.P
    def add(s,p): s.cur.append(p)
""","""    def __init__(me,**k): me.P=[];me.G=[];me.k=k;me.cur=me.P;me.mode=0;me.modeles=[];me.verre=[];me.rais=[];me.halos=[];me.plantes=[];me.lierre=[];me.feuilles=[];me.moins=[]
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
""")
r("import json,math,os,sys\n","import json,math,os,sys,contextlib,random\n")
r("def wall(s,m,x0,y0,x1,y1,h,z=0,t=.4,doors=(),cop=None):","def wall(s,m,x0,y0,x1,y1,h,z=0,t=.4,doors=(),cop=None,lint='bois_sombre'):")
r("s.bx('bois_sombre',x0+ux*c,y0+uy*c,z+lin-.001,d1-d0+.3,t+.06,.18,a,f=2)","s.bx(lint,x0+ux*c,y0+uy*c,z+lin-.001,d1-d0+.3,t+.06,.18,a,f=2)")
# ---------- shared shapes, better made ----------
bloc("    def sacks(s,x,y,l,w,t,yaw,z0=0):","    def crates(","""    def sacks(s,x,y,l,w,t,yaw,z0=0):
        \"\"\"sacks of flour, two by two, each layer the other way\"\"\"
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);s.bx('toile',x,y,z0,l-.08,w-.08,t-.02,yaw,f=1);n=max(1,round(t/.24));h=t/n
        for j in range(n):
            for i in range(2):
                u=(i-.5)*l/2 if j%2 else 0;v=0 if j%2 else (i-.5)*w/2;L_,W_=(l/2-.01,w) if j%2 else (l,w/2-.01);c_=.96+.05*((i*7+j*3)%3-1);turn=((i*3+j*5)%5-2)*1.6
                if W_>L_: s.sac('toile',x+u*ca-v*sa,y+u*sa+v*ca,z0+j*h-.012,W_*c_,L_,h*1.16,yaw+90+turn)
                else: s.sac('toile',x+u*ca-v*sa,y+u*sa+v*ca,z0+j*h-.012,L_*c_,W_,h*1.16,yaw+turn)
    def pile(s,x,y,n,l,w,yaw,tout=1):
        \"\"\"sawn boards on laths, seen one by one from the ends and the sides\"\"\"
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);m=max(4,round(w/.23));b=w/m
        for i in range(n):
            z=i*.19;haut=16 if i==n-1 else 0
            for j in range(m):
                k=(i*5+j*7+int(abs(x*3)+abs(y*5)))%7;d=(k-3)*.012;L_=l-.05-.03*(k%3);q=P_(d,(j-m/2+.5)*b);cote=(8 if j==0 else 0)|(4 if j==m-1 else 0)
                s.face(('planches','planches_claires','planches','planches_grises','planches','planches_claires','planches')[(k+i)%7],q[0],q[1],z+.036,L_,b-.012,.15,yaw,3|cote|haut)
            if i<n-1: s.face('bois_sombre',x,y,z+.17,l-.12,w-.05,.012,yaw,16)
            for u in (-l*.36,0,l*.36): q=P_(u,0);s.face('bois_sombre',q[0],q[1],z-.002,.09,w-.01,.04,yaw,15)
""")
bloc("    def crates(s,x,y,l,w,t,yaw,z0=0):","    def straw(","""    def crates(s,x,y,l,w,t,yaw,z0=0):
        \"\"\"two packing cases: boards with a gap, corner posts, iron corners\"\"\"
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
""")
r("s.cyl('bout',q2[0],q2[1],z,R_*.86,.012,12,axis=yaw,f=2)","s.cyl('bout',q2[0],q2[1],z,R_*.97,.012,12,axis=yaw,f=2)")
bloc("    def bell(s,x,y,yaw=0):","    def pipes(","""    def bell(s,x,y,yaw=0):
        \"\"\"a bell just out of its mould, on two beams\"\"\"
        a=math.radians(yaw)
        for u in (-.42,.42): s.bx('bois_sombre',x-u*math.sin(a),y+u*math.cos(a),0,1.5,.2,.2,yaw)
        z=.2
        with s.seul():
            for r0,r1,h in ((.74,.70,.10),(.70,.56,.22),(.56,.47,.34),(.47,.42,.30),(.42,.30,.12),(.30,.12,.06)): s.cyl('bronze',x,y,z,r0,h,28,r2=r1);z+=h
        z=.2
        for r0,r1,h in ((.74,.725,.05),(.725,.68,.07),(.68,.585,.13),(.585,.52,.16),(.52,.475,.18),(.475,.445,.18),(.445,.415,.13),(.415,.35,.08),(.35,.24,.06),(.24,.10,.04)): s.cyl('bronze',x,y,z,r0,h,28,r2=r1,f=2);z+=h
        for q,e in ((.33,.678),(.62,.548),(.68,.538),(1.03,.442),(1.09,.434)): s.cyl('bronze_vif',x,y,q,e+.012,.028,28,f=2)
        for u in (-.09,.09): s.bx('bronze',x+u*math.cos(a),y+u*math.sin(a),1.32,.06,.08,.18,yaw)
        s.bx('bronze',x,y,1.46,.26,.09,.07,yaw)
    def flask(s,x,y,n,w,h,col,feu=0):
        \"\"\"moulding boxes: painted steel frames with flanges, ribs, trunnions and pins, full of sand\"\"\"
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
""")
r("        for u in (-.44,.44): c.chain(x+u*.6,y,4.72,5.6)","        for u in (-.44,.44): c.chain(x+u*.6,y,4.72,5.6)")
# ====================================================================== LA FONDERIE
r("s='Val-Cendré · la dernière coulée, fin de journée'","s='Val-Cendré · la dernière coulée, un après-midi d’automne'")
r("        c.wall('brique',x0,y0,x1,y1,5.6,t=.5,cop='pierre')\n","""        with c.seul(): c.wall('brique',x0,y0,x1,y1,5.6,t=.5,cop='pierre')
        with c.vu(): c.wall('brique',x0,y0,x1,y1,5.6,t=.5,cop='pierre_taille',lint='pierre_taille',doors=[(1.0+4*i,3.0+4*i,2.56,4.84) for i in range(8)])
""")
r("c.bx('vitre_soir',wx,wy,2.6,2.0,.05,2.2,a,f=2)","da=math.radians(a);c.verre.append([[R(wx+u*math.cos(da)),R(wy+u*math.sin(da)),z] for u,z in ((-1,2.58),(1,2.58),(1,4.82),(-1,4.82))])")
r("c.bx('pierre',wx+nx*1.6,wy+ny*1.6,2.46,2.3,.2,.1,a,f=2)","""c.bx('pierre_taille',wx+nx*1.6,wy+ny*1.6,2.46,2.3,.2,.1,a,f=2)
            # the sun through the panes: a pale beam, from the south and the west
            if x==-H or y==-H:
                sx_,sy_,sz_=.55,.42,-.58
                for k,(za,o) in enumerate(((4.75,.10),(4.0,.085),(3.2,.07))):
                    ux,uy=(1,0) if abs(y)==H else (0,1);tt=(za-.02)/-sz_;A_=[(wx+e*ux*.95,wy+e*uy*.95,za) for e in (-1,1)]
                    c.rais.append([[*[[R(v) for v in q] for q in A_],*[[R(q[0]+sx_*tt),R(q[1]+sy_*tt),.02] for q in A_[::-1]]],[o,o,0,0]])""")
bloc("    for y in (-11,-5.5,0,5.5,11):\n        c.box('fer',-H,H,y-.09","    # two furnaces, one the half turn","""    # the roof: iron trusses, sheets along the walls, glass above, a long opening at the ridge for the smoke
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
""")
# the covers: what stops stays as it was, the drawing is new
bloc("            else: mould(c_[0],c_[1],n,0,w,1.5 if w<2 else 1.3)","        # ladles:","""            else:
                h_=1.5 if w<2 else 1.3
                with c.seul(): mould(c_[0],c_[1],n,0,w,h_)
                X_,Y_=c_
                if (x,y)==(9.6,-9.4):      # pallets, two piles
                    for k in range(2): c.modele('palettes',X_,Y_,k*1.11,w,h_,1.10,k*180)
                elif (x,y)==(-6.2,-12.6):  # painted drums on pallets
                    for k in range(2): c.modele('palette_seule',X_,Y_,k*1.11,w,h_,.17,90*k);c.modele('futs_peints',X_,Y_,.165+k*1.11,w-.06,h_-.1,.94,180*k)
                elif (x,y)==(8.2,-13.6):   # cable reels
                    for k in range(2): c.modele('touret',X_,Y_,k*.735,w,h_,.735,40*k)
                else: c.flask(X_,Y_,n,w,h_,{(-13,-9.8):('bleu','rouille','bleu'),(-6.4,-6.6):('vert_machine','vert_machine','rouille'),(-4.6,-7.2):('ocre','rouille')}[(x,y)],feu=(x,y)!=(-13,-9.8))
""")
# the floor: painted in one picture; rails, halos
bloc("    for i in range(-3,4):   # the joints of the floor","    # what makes the hall a foundry:","")
r("""        for u in (-1,1):
            c.box('jaune',*sorted((-9.2*sx,-.95*sx-1.05*sx)),-2.6*sx+u*1.35-.045,-2.6*sx+u*1.35+.045,-.03,.014,f=2)
        for i in range(12): q=S_(-8.9,-3.75+i*.2);c.bx('jaune',q[0],q[1],-.03,.5,.09,.044,35,f=2)
""","""        # narrow rails, flush: from the great doors to the ladle and to the furnace
        for d in (-.3,.3):
            c.poutre('fer_clair',(*S_(-1.95+d,-15.7),.0),(*S_(-1.95+d,-10.2),.0),.055,.026);c.poutre('fer_clair',(*S_(-15.7,6+d),.0),(*S_(-12.1,6+d),.0),.055,.026)
            for e in (-.055,.055): c.poutre('suie',(*S_(-1.95+d+e,-15.7),.0),(*S_(-1.95+d+e,-10.2),.0),.05,.014);c.poutre('suie',(*S_(-15.7,6+d+e),.0),(*S_(-12.1,6+d+e),.0),.05,.014)
        # the light of the metal: before the mouth, over the runner and its basin
        x,y=S_(-7.55,4.5);c.halos+=[[x,y,.95,3.4,2.9,90,.55],[x+.7*sx,y,.03,4.6,3.4,0,.50,1],[*S_(-2.5,4.5),.06,2.6,2.6,0,.55,1],[*S_(-2.4,-9.4),1.72,2.6,2.6,0,.5,1],[*S_(-5.2,4.5),.05,5.6,1.3,0,.30,1]]
""")
r("""    c.points=[['etincelles',-2.5""","""    J,B_='#d9a326','#e4dccb'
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
    c.points=[['etincelles',-2.5""")
C_=t.index("# ====================================================================================================== LE MOULIN")
a=t[:C_];a=a.replace("c.box('tole',-1.05,1.05,-5.2,5.2,2.86,3.0)","c.box('larme',-1.05,1.05,-5.2,5.2,2.86,3.0)").replace("c.stairs('tole',","c.stairs('larme',").replace("fer_rouille',x,y,.35,.72","rouille',x,y,.35,.72").replace("'fer_rouille' if i%2","'rouille' if i%2").replace("('vitre_soir',q[0]-.45","('lampe',q[0]-.45")
t=a+t[C_:]
# ====================================================================== LE MOULIN
r("""            c.box('pierre_taille',min(x,x+.35*s_),max(x,x+.35*s_),a,b,-.55,.06)
""","""            with c.seul(): c.box('pierre_taille',min(x,x+.35*s_),max(x,x+.35*s_),a,b,-.55,.06)
            m=max(1,round((b-a)/.95));e=(b-a)/m
            for i in range(m): k=((i*7+int(x))%3-1)*.012;c.face('pierre_taille',x+.175*s_+k,a+(i+.5)*e,-.55,.35,e-.018,.61+k,0,63-32)
""")
i=t.index("    for s_,x0,x1 in ((1,-16.5,-11),(-1,-11,-5.5)):");j=t.index("    for x,y in ((-11,-2.75),(-11,4.75)): c.bx('bois_sombre',x,y,0,.3,.3,2.86)")
t=t[:i]+"""    # the roof: two straight slopes, rafters, purlins; stone gables cut to the slope; gutters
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
"""+t[j:]
r("    for k in range(16): c.bx('tuiles',-11,-6.6+k,7.36,.34,.96,.12,0,f=2)   # ridge, chimney\n","")
# stacks of boards, seen board by board
bloc("    def stack(x,y,n,l=2.6,w=1.2,yaw=0):","    stack(11.5,1.4","""    def stack(x,y,n,l=2.6,w=1.2,yaw=0):
        with c.seul():
            for i in range(n):
                z=i*.19;j=(i*7%3-1)*.04
                c.bx('planches' if i%3 else 'planches_claires',x+j,y,z,l,w,.15,yaw)
                a=math.radians(yaw)
                for u in (-l*.36,l*.36): c.bx('bois_sombre',x+u*math.cos(a),y+u*math.sin(a),z+.15,.1,w,.04,yaw)
        c.pile(x,y,n,l,w,yaw)
""")
r("        for i in range(11): c.bx('planches' if i%3 else 'planches_claires',x,y,i*.19,2.4,1.1,.16,a)","""        with c.seul():
            for i in range(11): c.bx('planches' if i%3 else 'planches_claires',x,y,i*.19,2.4,1.1,.16,a)
        c.pile(x,y,11,2.4,1.1,a)""")
r("    return c\n\nC=[fonderie(),moulin()]","""    verdure(c)
    return c
def libre(c):
    \"\"\"is a circle of the ground free of all that stands there? (floor of the map, up to the knee)\"\"\"
    M,X,Y=raster(c,.02,.5)
    def f(x,y,q):
        a,b=int((y+Y)/RES),int((x+X)/RES);k=max(1,int(round(q/RES)));return a-k>=0 and b-k>=0 and a+k<M.shape[0] and b+k<M.shape[1] and not M[a-k:a+k+1,b-k:b+k+1].any()
    return f
def verdure(c):
    \"\"\"grass, nettles, ivy and dead leaves: at the foot of the walls, along the water, never inside nor in a doorway\"\"\"
    A=random.Random(1784);ok=libre(c);U=A.uniform;dedans=lambda x,y:(-16.3<x<-5.7 and -6.8<y<8.8) or (6.9<x<19.1 and -11.1<y<4.1) or abs(x)<2.45 or 9.2<y<12.8 and abs(x)<6
    def pose(x,y,h,cel,k=1.): c.plantes.append([cel,R(x),R(y),-.03,R(h),R(U(0,180)),R(U(.75,1.1)),R(h*k)])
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

C=[]""")
r("# ---------------------------------------------------------------------------------------------- checks and pictures\n","# ---------------------------------------------------------------------------------------------- checks and pictures\n")
r("""if __name__=='__main__':
    data={}
""","""def assise(c):
    \"\"\"the soft shadow at the foot of all that stands\"\"\"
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
    \"\"\"how many triangles are drawn\"\"\"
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
""")
r("clair=getattr(c,'clair',[]))","clair=getattr(c,'clair',[]),modeles=c.modeles,verre=c.verre,rais=c.rais,halos=c.halos,plantes=c.plantes,lierre=c.lierre,feuilles=c.feuilles,assise=assise(c),peinture=getattr(c,'peinture',None))")
r("{len(c.P)} formes, {len(c.G)} mobiles\")","{len(c.P)} formes, {len(c.G)} mobiles, {tris(c)/1000:.1f} k triangles dessinés + {len(c.modeles)} objets, {len(c.plantes)} touffes\")")
open(p,'w',encoding='utf8').write(t)
