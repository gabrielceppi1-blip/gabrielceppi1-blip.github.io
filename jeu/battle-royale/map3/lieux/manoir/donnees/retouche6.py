"""retouche6.py : une seule fois (29 dec.) : le manoir passe au kit de facades, matieres propres, meubles contre les murs"""
import re
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
def F(n,L):
    t=open(D+n,encoding='utf8').read()
    for a,b,k in L:
        c=t.count(a);assert c>=1 and (k==0 or c==k),(n,a[:70],c);t=t.replace(a,b)
    open(D+n,'w',encoding='utf8').write(t)
F('lib_ml.py',[
("PS,SL,MR,PH,AJ,PF,LV,SM='ind_ml_pierre','ind_ml_ardoise','ind_ml_marbre','ind_ml_parquet','ind_ml_acajou','ind_ml_plafond','ind_ml_livres','ind_signes_ml'",
"# les noms en ind_im_enduit_* passent par la matiere PROPRE du jeu (industrie.js : ni taches ni coulures)\nPS,SL,MR,PH,AJ,PF,LV,SM='ind_im_enduit_mur','ind_im_enduit_ardoise','ind_im_enduit_marbre','ind_im_enduit_parquet','ind_im_enduit_acajou','ind_im_plafond','ind_ml_livres','ind_signes_ml';TP,PLAN_,VEL='ind_im_enduit_taille','ind_im_enduit_plancher','ind_im_enduit_velours'",1),
("_n(PS,'pierre',3.,1);_n(SL,'ardoise',2.6,1);_n(MR,'marbre',2.4,1);_n(PH,'parquet',2.2);_n(AJ,'acajou',1.3,'tf_bois','v');_n(PF,'plafond',3.6,1);",
"_n(PS,'pierre',3.,1);MATM[PS]['couleur']='ml_mur_col.webp';_n(SL,'ardoise',2.6,1);_n(MR,'marbre',2.4,1);MATM[MR]['couleur']='ml_marbre2_col.webp';_n(PH,'parquet2',2.2);_n(AJ,'acajou2',1.3,'tf_bois','v');_n(TP,'taille',2.,'im_enduit');_n(PLAN_,'plancher',1.8,'tf_bois','v');_n(VEL,'velours',.62);PQ_=PLAN_;MATM[PF]=dict(couleur='im_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[PF]=2.;",1),
("PLA='ind_ml_platre';_n(PLA,'platre',3.);","PLA='ind_im_enduit';MATM[PLA]=dict(MATM[PF],couleur='im_enduit_col.webp');COTE[PLA]=2.;",1),
("for c in('vert','bleu','corail'): PA[c]='ind_ml_papier_'+c;_n(PA[c],'papier_'+c,2.2)","for c,k in(('vert','sauge'),('bleu','bleu'),('corail','ocre')): PA[c]='ind_im_'+k;MATM[PA[c]]=dict(MATM[PF],couleur='im_%s_col.webp'%k);COTE[PA[c]]=2.",1),
("base.SANS=tuple(base.SANS)+(SM,)","base.SANS=tuple(base.SANS)+(SM,VEL)",1),
("DEHORS=None ","FAC=OUVRE=None      # facade_ml.py : le mur et la croisee du kit\ndef fen2(B,r,q,t,ouv,ep,g): return OUVRE(B,r,q,ouv,ep,g) if OUVRE else fen(B,r,q,t,ouv,ep,g)\nDEHORS=None ",1),
("    L=math.dist(p,q);T=[];mi=mi or me\n    for x,k in O: w,b0,b1,ar=GEN[k];b1=min(b1,z1-z0-.35)","    if FAC: return FAC(B,p,q,z0,z1,O,me,mi,ep,g,t,volet,coin,band,sf,rid,lam,socle,sal,tp)\n    L=math.dist(p,q);T=[];mi=mi or me\n    for x,k in O: w,b0,b1,ar=GEN[k];b1=min(b1,z1-z0-.35)",1),
("sf=PS,rid","sf=TP,rid",1),("h=.95,m=PS):","h=.95,m=TP):",1),
("[(s*.7,0),(s*.4,s*.3),(s,s*1.2),(s*.8,s*2),(0,s*2.4)],PS,10)","[(s*.7,0),(s*.4,s*.3),(s,s*1.2),(s*.8,s*2),(0,s*2.4)],TP,10)",1),
('B.boite(r,*b_,-.28,.03,PS,"xXyYzZ");B.bloc','B.boite(r,*b_,-.28,.03,TP,"xXyYzZ");B.bloc',1),
("fen(B,r,O,BL_,(int(c*3)+g)%3!=0,.28,int(c)+g);B.boite(r,c-w-.1,c+w+.1,z0+ht-.02,z0+ht+.12,-.28,.14,PS","fen2(B,r,O,BL_,(int(c*3)+g)%3!=0,.28,int(c)+g);B.boite(r,c-w-.1,c+w+.1,z0+ht-.02,z0+ht+.12,-.28,.14,TP",1),
("quad(B,[r.p(*k,.06) for k in A[::1]],r.z,PS)","quad(B,[r.p(*k,.06) for k in A[::1]],r.z,TP)",1),
("for u0,u1 in((-a1-.24,-a1+.12),(-a0-.12,-a0+.24)):","for u0,u1 in((-a1-.34,-a1+.05),(-a0-.05,-a0+.34)):",1),("int(u0*3)%7,TO,False,.09,.05,t)","int(u0*3)%7,VEL,False,.09,.05,0)",1),
("""PS,"xXyYZ");B.bloc(r,a0,a1,z-.2,z-.02,0,d""","""TP,"xXyYZ");B.bloc(r,a0,a1,z-.2,z-.02,0,d""",1),
])
F('kit_bf.py',[("m=BB,mb=BB,pas=2.2,bute=True,sauf=()):\n    \"\"\"a slab","m=BB,mb=BB,pas=2.2,bute=True,sauf=(),li=()):\n    \"\"\"li: rectangles (x0,x1,y0,y1) that only add lines of points (light kept near the walls). a slab",1),
("for t in T for i in(0,1)]});Y=","for t in (*T,*li) for i in(0,1)]});Y=",1),("for t in T for i in(2,3)]});H=[]","for t in (*T,*li) for i in(2,3)]});H=[]",1)])
F('meubles_ml.py',[("r=mur6(B,p,q,z0,z1,ep,ma,mb,trous=O)","r=_L.RANGS(B,(),lambda:mur6(B,p,q,z0,z1,ep,ma,mb,trous=O),(z0+1.02,z1-.36))",1),("import plan_ml as PM\n","import plan_ml as PM,lib_ml as _L\n",1),
('B.boite(r,0,L,z1-.16,z1,*d,PLA,"y"+f)','B.boite(r,0,L,z1-.16,z1,*d,PF,"y"+f)',1),("w=1.45,m=PS,pieds","w=1.45,m=TP,pieds",1),("m,PLA if m==PS else m,2.)","m,PLA if m==TP else m,2.)",1),("h-z,w,PS,PS,plein=True,z0=-.6)","h-z,w,TP,TP,plein=True,z0=-.6)",1)])
F('toit_ml.py',[(",TP," if 0 else "fen(B,r,(8-c","fen2(B,r,(8-c",1)])
t=open(D+'toit_ml.py',encoding='utf8').read();i=t.index('\ndef dehors(B):');h,d=t[:i],t[i:];q=d.index('r.z,PS,bute=True)');d=d[:q+17]+re.sub(r'\bPS\b','TP',d[q+17:]);h=h.replace("Z3+3.12,0,.2,PS","Z3+3.12,0,.2,TP");open(D+'toit_ml.py','w',encoding='utf8').write(h+d)
F('facade_ml.py',[("    def nn(*a,**k):\n        if 'rangs' in k and not k.get('envers'): k['rangs']=tuple(sorted({*k['rangs'],*plus}))","    def nn(*a,**k):\n        if 'rangs' in k: k['rangs']=tuple(sorted({*k['rangs'],*(dedans if k.get('envers') else (*plus,*(dedans if not plus else ()))) }))",1),
("def rangs(B,plus,f):","def rangs(B,plus,f,dedans=()):",1),
("st=STM[me];pi=","st=STX or STM[me];pi=",1),("bouts=('' if coin[0] else 'x')+('' if coin[1] else 'X')))","bouts=('' if coin[0] else 'x')+('' if coin[1] else 'X')),(z0+1.02,z1-.66))",1),
("FA.corniche(B,r,L,z1-.8,FA.PIERRE,h=.8,c=coin)","FA.corniche(B,r,L,z1-.8,TP,h=.8,c=coin,pas=.95)",1),("-.03,.05,FA.PIERRE,'xXYZ')","-.03,.05,TP,'xXYZ')",1),
("import lib_ml;lib_ml.DEHORS=dehors;lib_ml.RANGS=rangs;","""STX=None;STMAN=dict(FA.STYLES['pierre'],mur=PS,pierre=TP,bois=FA.T_CREME)
def lambris(B,r,L,z0,z1,T,ep,lam):
    \"\"\"inside: panelling under the sills, plaster cornice\"\"\"
    x=0.
    for u in T+[(L,L,-9e9,0,'')]:
        if u[4] and u[2]>z0+1.1: continue
        a_,b_=x+(ep if x==0 else .02),u[0]-(.02 if u[4] else ep);x=u[1]
        if b_-a_>.25: n=max(1,round((b_-a_)/.8));B.boite(r,a_,b_,z0,min(z0+.95,z0+.76 if any(v[0]<b_ and v[1]>a_ and v[2]>z0+.1 for v in T) else 9e9),-ep-.03,-ep,lam,"xXyYz",fil='y');[B.boite(r,a_+(b_-a_)*c/n+.08,a_+(b_-a_)*(c+1)/n-.08,z0+.16,z0+.64,-ep-.05,-ep-.03,lam,"xXyYz",fil='x') for c in range(n)]
    B.boite(r,ep,L-ep,z1-.46,z1-.3,-ep-.14,-ep,PF,"yz");B.boite(r,ep,L-ep,z1-.58,z1-.46,-ep-.07,-ep,PF,"yz")
ZH=(manoir_ml.Z2,manoir_ml.Z3+3.1)
def fac_manoir(B,p,q,z0,z1,O,me=PS,mi=None,ep=.45,g=0,t=BL_,volet=None,coin=(1,1),band=True,sf=TP,rid=None,lam=None,socle=0.,sal=True,tp=None):
    \"\"\"the walls of the manor: the kit's wall, clean stone (no stains), cornice under the roofs only, panelling inside\"\"\"
    global STX;STX=STMAN
    try: r=fac_kit(B,p,q,z0,z1,O,me,mi,ep,g,t,volet,coin,(band if band!='c' or any(abs(z1-z)<.02 for z in ZH) else True),TP,rid,None,socle,False,tp)
    finally: STX=None
    if lam and B.pres:
        T=[]
        for x,k in O: w,b0,b1,ar=GEN[k];T.append((x-w/2,x+w/2,z0+b0,z0+min(b1,z1-z0-.5),k))
        lambris(B,r,math.dist(p,q),z0,z1,sorted(T),ep,lam)
    return r
import lib_ml;lib_ml.RANGS=rangs;lib_ml.FAC=fac_manoir;lib_ml.OUVRE=lambda B,r,q,ouv,ep,g:croisee(B,r,q,STMAN,ouv,ep,(g*31+5,2),False);""",1)])
t=open(D+'facade_ml.py',encoding='utf8').read();a,b=t.split('import lib_ml;lib_ml.RANGS');k=b.index('import manoir_ml');t=a.replace("STX=None;STMAN=","import manoir_ml;STX=None;STMAN=")+'import lib_ml;lib_ml.RANGS'+b;open(D+'facade_ml.py','w',encoding='utf8').write(t.replace('FA.PIERRE,coin)','TP,coin)'))
F('manoir_ml.py',[
("lambda R_,z,T,m,mb,ep=.3:dalle_poly(B,rc(*R_),z,ep,T,m,mb,2.6);WG" if 0 else "dl=lambda R_,z,T,m,mb,ep=.3:dalle_poly(B,rc(*R_),z,ep,T,m,mb,2.6)","dl=lambda R_,z,T,m,mb,ep=.3:dalle_poly(B,rc(*R_),z,ep,T,m,mb,2.6,li=BORD.get(R_,()))",1),
("def coque(B):\n","def coque(B):\n    BORD={(-24+G,-16,-11+G,8-G):[(-23.3,-16.3,-10.3,7.3),(-23.3,-16.3,-2.75,-2.05)],(-16,-7,-6+G,6-G):[(-15.55,-7.45,-5.3,5.3),(-15.55,-7.45,.15,.85)],(-7,7,-6+G,6-G):[(-6.75,6.95,-5.3,5.3)],(7,16,-6+G,6-G):[(7.45,15.75,-5.3,5.3),(7.45,15.75,.15,.85)],(16,24-G,-11+G,8-G):[(16.45,23.3,-10.3,7.3),(16.45,23.3,1.05,1.55)]}\n",1),
("    [lierre(B,repere(p,q)[0]","    0 and [lierre(B,repere(p,q)[0]",1),
("volees(B,T,zk,h,(1,1,1),w,m_)","volees(B,T,zk,h,(1,1,1),w,TP if m_==PS else m_)",1),("1.9,MR,PS,plein=False,ep=.3)","1.9,MR,TP,plein=False,ep=.3)",1),
("armoire2(B,-23.2,-4.6,Z0,90,0,1.4)","armoire2(B,-23.22,-6.4,Z0,90,0,1.4)",1),
("(-13.3,5.32,Z0,0,.9,3.5,1),(-8.2,5.32,Z0,0,1.3,3.5,2)","(-15.27,5.32,Z0,0,.9,3.5,1),(-11.5,5.32,Z0,0,1.9,3.5,3),(-7.98,5.32,Z0,0,.9,3.5,2)",1),
("commode2(B,-10.,4.6,Z0,20,JPALE)","commode2(B,-9.6,5.22,Z0,0,JPALE)",1),("fauteuil(B,-13.4,3.8,Z0,200,VERT)","fauteuil(B,-14.6,3.4,Z0,115,VERT)",1),
("canape2(B,22.9,-.1,Z0,-90,ROUGE)","canape2(B,23.08,.2,Z0,-90,ROUGE)",1),("canape2(B,8.1,.8,Z0,90,ROUGE)","canape2(B,7.66,.8,Z0,90,ROUGE)",1),
("(14.6,5.2,0),(9.6,5.2,0),(20.6,.65,0),(21.8,.6,0),(14.4,-5.1,180),(16.8,-10.2,90),(22.9,-9.9,-120)","(14.9,5.15,0),(8.2,5.15,0),(18.9,.75,0),(19.9,.75,0),(11.3,-5.1,180),(16.85,-10.1,90),(23.1,-7.,-90)",1),
("tapis2(B,20,-8.,Z0,90,BLEU,3.4,2.2)","tapis2(B,20,-3.3,Z0,90,VERT,4.6,3.2)",1),
("armoire2(B,-23.2,-5.6,Z1,90)","armoire2(B,-23.22,-6.5,Z1,90)",1),
("fauteuil(B,-3.4,-4.9,Z0,180,ROUGE)","fauteuil(B,-2.5,-5.05,Z0,180,ROUGE)",1),("horloge(B,-2.6,5.32,Z0,0);commode2(B,2.6,5.25,Z0,0,CIELP)","horloge(B,-2.45,5.34,Z0,0);commode2(B,2.45,5.27,Z0,0,CIELP);[FA_().lanterne_mur(B,repere((x,y),(x-s,y))[0],0.,Z0+2.85,1.,8.) for y,s in((5.55,-1),(-5.55,1)) for x in(-2.45,2.45)];B.lampes+=[(0,2.,Z0+3.2,(1.7,1.45,1.05),9.,False),(0,-3.5,Z0+3.4,(1.7,1.45,1.05),9.,False)]",1),
("def meuble(B):\n","FA_=lambda:sys.modules['facade']\ndef meuble(B):\n",1),
])
F('autres_ml.py',[("FA.PIERRE","TP",0)])
t=open(D+'autres_ml.py',encoding='utf8').read();i=t.index('def citronnier');j=t.index('\ndef ',i+5);t=t[:i]+'''def citronnier(B,x,y,z,s=1.,g=0):
    """a clipped shrub in its stone tub: one uneven ball on a short trunk, or two balls, small oranges (no flat leaves)"""
    r=sols(x,y,z,g*17%30);w=.38*s;B.bloc(r,-w,w,-w,w,0,.8*s,"xXyYZ");B.boite(r,-w,w,-w,w,0,.60*s,TP,"xXyY");B.boite(r,-w-.05,w+.05,-w-.05,w+.05,.60*s,.70*s,TP,"xXyYzZ");B.boite(r,-w-.04,w+.04,-w-.04,w+.04,0,.09*s,TP,"xXyYZ")
    B.boite(r,-w+.05,w-.05,-w+.05,w-.05,.60*s,.705*s,'ind_bf_terre',"Z");q=random.Random(g);n,m=(14,9) if B.pres else (8,5) if B.moyen else (6,4);L=[(1.72*s,.56*s)] if g%3 else [(1.32*s,.50*s),(2.02*s,.33*s)];B.loin or B.tube([(x,y,z+.6*s),(x,y,z+1.6*s)],.045*s,W_,6)
    for h0,R0 in L:
        a,b_=q.uniform(0,6),q.uniform(0,6);V=[];U=[]
        for i in range(n+1):
            for j in range(m+1): u,v=2*math.pi*(i%n)/n,math.pi*j/m;k=R0*(1+(.055*math.sin(3*u+a)*math.sin(2*v+b_)+.04*math.sin(5*u+b_+3*v)+(q.uniform(-.02,.02) if 0<i<n else 0))*math.sin(v));V.append((x+k*S__(v)*C_(u),y+k*S__(v)*S__(u),z+h0-k*.96*C_(v)));U.append((u*R0/1.1,v*R0/1.1))
        X=[t for i in range(n) for j in range(m) for t in((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1),(i*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))];V=np.array(V);N=lisse(V,X);N[:m+1]=N[-m-1:]=N3_(N[:m+1]+N[-m-1:]);B.tri(HF,V,N,np.array(U),0,X)
        if B.pres:
            for i in range(6): u,v=q.uniform(0,6.3),q.uniform(.9,2.2);B.tour((x+R0*.97*S__(v)*C_(u),y+R0*.97*S__(v)*S__(u),z+h0-R0*.94*C_(v)-.05),[(0,0),(.05,.03),(.05,.08),(0,.11)],PE,6,ORANGE)
'''.rstrip()+t[j:];open(D+'autres_ml.py','w',encoding='utf8').write(t)
t=open(D+'lib_ml.py',encoding='utf8').read();t=t.replace('def tete_feuilles(','def N3_(v): v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)\ndef tete_feuilles(',1);open(D+'lib_ml.py','w',encoding='utf8').write(t)
print('retouche6 ok')
