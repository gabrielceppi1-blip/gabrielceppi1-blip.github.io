D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
import re
s=open(D+'plan_ml.py',encoding='utf8').read()
def entre(s,a,b,new):
    i=s.index(a);j=s.index(b,i);return s[:i]+new+s[j:]
s=entre(s," 'orangerie':dict(","def contour_b(",""" 'orangerie':_p2(45,33,0,P=rc(-13,13,-4.2,4.2),Z=[.3]),
 'ecuries':_p2(45,-22,0,P=[(-15,-4.5),(15,-4.5),(15,13),(7,13),(7,4.5),(-15,4.5)],Z=[.15,3.9]),
 'remise':_p2(-38,-30,90,P=rc(-8.5,8.5,-4.8,4.8),Z=[.15,3.6]),
 'pigeonnier':_p2(-43.3,20,0,P=rond(4.4,12,.5),Z=[.2,3.6,6.8,10.]),
 'gardien':_p2(13,-40,-90,P=rc(-4.6,4.6,-3.6,3.6),Z=[.2,3.3,6.1]),
 'jardinier':_p2(70,32.2,0,P=rc(-5.4,5.4,-3.4,3.4),Z=[.2,3.2]),
 'lavoir':_p2(46,3.4,180,P=rc(-4.2,4.2,-2.5,2.5),Z=[.15]),
 'gloriette':_p2(69.5,9.5,0,P=rond(3.1,8,.5),Z=[.5])}
""")
s=s.replace("# nom : place, tour, contour au sol","def _p2(x,y,a,**k): q=M(x,y);return dict(u=q[0],v=q[1],a=MA[2]+a,**k)      # tout est range sur les axes du manoir\n# nom : place, tour, contour au sol",1)
s=entre(s,"TROUS=[","GAPS=[]","TROUS=[(6,.36,5.2,'grille'),(19,.144,4.2,'grille2'),(20,.45,2.4,'porte'),(0,.5,2.,'porte'),(3,.5,2.6,'breche'),(10,.45,4.6,'breche'),(13,.55,3.2,'breche'),(15,.6,2.4,'porte'),(17,.45,3.4,'breche'),(8,.35,2.2,'porte')]\n")
s=entre(s,"LAB=(-26.2","LABY=","LAB=(-26.6,25.);LX=lambda x,y:M(LAB[0]+x,LAB[1]+y)\n");s=s.replace("[(0,.72,2.),(1,.3,2.),(2,.35,2.)]","[(0,.72,2.),(1,.5,2.4),(2,.35,2.)]",1)
s=entre(s,"HAIES=LABY+","# ---- grands sujets","""# jardin a la francaise (ordre du joueur, 28 dec. : lisible, degage) : une chambre de charmille symetrique, une haie droite de chaque cote de la cour
HAIES=LABY
for _k in(-1,1): HAIES=HAIES+chemin([(_k*14.5,15.),(_k*14.5,43.),(_k*3.2,43.)],[(0,.357,3.4)],M)+chemin([(_k*26.,-18.),(_k*26.,-42. if _k<0 else -38.)],[(0,.5,4.)],M)
# ---- murs de pierre : le potager seul
NG0=len(GAPS);MURS=chemin([(-50.,11.),(-28.,11.),(-28.,-12.),(-50.,-12.)],[(0,.5,2.),(1,.391,2.4),(2,.5,2.)],M);NG1=len(GAPS)
""")
i=s.index("SUJETS=[*[");j=s.index("BASSIN=rc(",i);k=s.index("\n",j)
s=s[:i]+"SUJETS=[*[_S('ml_if',e*5.4,y,0,.8,.8) for y in(-34.,-41.,-48.) for e in(-1,1)],*[_S('ml_if2',e*5.,y,0,.9,.9) for y in(17.2,40.) for e in(-1,1)],_S('ml_fontaine',0,25.,0,1.,1.),_S('ml_statue_lune',0,-24.,0,1.1,1.1)]\nBASSIN=tourne(rc(-11.,11.,-10.,10.),*M(69.5,9.5),MA[2])     # l'etang carre et ses quais"+s[k:]
i=s.index("CHEMINS=[");j=s.index("\n",i)
s=s[:i]+"""_L=lambda l,*P:([M(*p) for p in P],l)
CHEMINS=[_L(3.,(0,-11.4),(0,-55.)),_L(2.2,(0,12.6),(0,53.)),_L(1.7,(-17.,25.),(72.,25.)),_L(1.7,(27.,9.5),(58.4,9.5)),_L(1.6,(28.,25.),(28.,-15.)),_L(1.6,(-30.,-15.),(28.,-15.)),_L(1.6,(-30.,-15.),(-30.,-38.)),_L(1.1,(-26.4,2.),(-49.,2.)),_L(1.,(-39.,16.),(-39.,-12.))]"""+s[j:]
open(D+'plan_ml.py','w',encoding='utf8').write(s)
l=open(D+'lieu_ml.py',encoding='utf8').read()
def R(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]);return s.replace(a,b)
l=R(l,"sh.Point(W(*M(-1.,-21.))).buffer(8.4)","sh.Point(W(*M(0.,-24.))).buffer(8.)");l=R(l,"sh.Point(W(-13,-51.)).buffer(4.2)","sh.Point(W(*M(0,-52.))).buffer(4.4)).union(sh.Polygon(w([M(*q) for q in PB.rc(29.,51.6,-16.6,-3.)])))")
l=R(l,"nn=('ml_if','ml_if2','ml_if','ml_if3')[k%4] if n=='ml_if' else nn;","")
i=l.index("    I.append(['ml_tonnelle',*PB.LX(0.3,.2)");j=l.index("def refait(",i)
l=l[:i]+'''    I.append(['ml_tonnelle',*PB.LX(0.,0.),PB.MA[2]]);NON=[]
    def G(n,x,y,a=0): met(n,*M(x,y),PB.MA[2]+a,0.) or NON.append((n,x,y))
    for e in(-1,1):      # tout est symetrique de part et d'autre de l'axe
        for y in(19.2,34.6): G('ml_parterre',e*8.8,y)
        G('ml_banc',e*3.2,37.2,90);G('ml_banc',e*4.4,-37.5,90);G('ml_banc',e*4.4,-44.5,90);G('ml_urne',e*3.4,14.8);G('ml_urne',e*3.1,46.);[G('ml_lampe',e*x,y) for x,y in((4.2,-32.),(4.2,-51.),(3.1,32.),(3.1,20.4))]
    [G('ml_citronnier',x,22.2) for x in(35.,40.,45.,50.,55.)];[G('ml_lampe',x,7.1) for x in(33.,39.,53.)];G('ml_banc',36.,6.9);G('ml_banc',56.,6.9);G('ml_salon',70.,-4.8)
    for i,x in enumerate((-46.2,-42.,-35.8,-31.4)):      # le potager, au cordeau
        for j,y in enumerate((6.5,-2.4,-6.8)):
            if j or i<2: G(('ml_carre','ml_carre3','ml_carre2')[(i+j)%3],x,y)
    G('ml_serre',-33.6,6.8);G('ml_brouette',-37.2,-9.8,90)
    AR=[('arbre_erable',e*22.6,y,.9) for e in(-1,1) for y in(-20.5,-26.,-36.,-41.5)]+[('arbre_hetre',21.4,y,.85) for y in(17.5,32.,39.)]+[('arbre_bouleau',x,14.6,.9) for x in(34.,40.5,47.,53.5)]+[('arbre_chene',x,43.,.85) for x in(35.,43.,51.,59.)]+[('arbre_chene',x,-32.6,.85) for x in(34.,42.,50.,58.)]+[('arbre_erable',x,y,.5) for x in(66.5,72.,77.5) for y in(-12.5,-18.,-23.5,-29.)]
    for k,(n,x,y,t) in enumerate(AR):
        u,v=M(x,y);A,B_=np.array(u),np.array(v)
        if bool(dedans(PB.ENCEINTE,A,B_)) and min(float(PB.dseg(A,B_,a,b)) for a,b in SG)>1.2 and min(float(PB.dpoly(A,B_,PB.contour_b(q))) for q in PB.BAT if q!='gloriette')>2.6 and float(PB.dpoly(A,B_,PB.BASSIN))>3. and min(float(PB.dseg(A,B_,a,b))-w for a,b,w in CH)>.6: ARB.append([n,u,v,(k*77)%360,t])
        else: NON.append((n,x,y))
    print('poses a la main',len([o for o in I if not o[0].startswith(('ml_haie','ml_mur'))]),'haies et murs',len([o for o in I if o[0].startswith(('ml_haie','ml_mur'))]),'arbres',len(ARB),'refuses',NON)
'''+l[j:]
l=R(l,"x,y=W(62.5,4.);o.append(['entrepot_ml_etang',x,y,ZL+ZB['etang'],TOUR%360])","x,y=W(*M(69.5,9.5));o.append(['entrepot_ml_etang',x,y,ZL+ZB['etang'],(TOUR+PB.MA[2])%360])")
open(D+'lieu_ml.py','w',encoding='utf8').write(l)
a=open(D+'autres_ml.py',encoding='utf8').read();a=R(a,"zip((51.5,73.5,-6.,14.),(62.5,62.5,4.,4.))","zip((-11.,11.,-10.,10.),(0,0,0,0))");open(D+'autres_ml.py','w',encoding='utf8').write(a)
