# neuf_sf.py (29 dec.) : facades et toits de l'hopital, avec le kit du chef (batir). Trois couleurs : brique blanche, pierre creme, vert bouteille ; touches rouges. Execute par bat_sf.py.
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA
import kit31 as _k31
PIB,PIR,_tri,_bo,ARD,PEI=FA.PIERRE,FA.ROUGE_B,FA._tri,FA._bo,FA.ARD,FA.PEINT;ENT,SAU,BLU,PLF,OCB='ind_im_enduit','ind_im_sauge','ind_im_bleu','ind_im_plafond','ind_im_ocre'
[COTE.setdefault(m,2.5) for m in(ENT,SAU,BLU,PLF,OCB)];COTE.setdefault(ARD,1.);INT.clear()      # dedans : enduits du kit, plus de blanc tache
_k31.NEUVES.update({Fb:ENT,Fe:ENT,Fm:SAU,Fc:BLU,Fo:OCB,Fj:ENT,PLA:PLF})
VB,RB,CB,WB=FA.T_VERT,FA.T_ROUGE,FA.T_CREME,FA.T_BLANC
import lib_sf as _ls;BLB=_ls._w_('brblanc','sf_brblanc',2.01,'im_brique');_k31.NEUVES[IN_]=PEI      # la peinture : seule ind_peint prend sa teinte dans le programme, sf_enduit restait blanche
_co=base.couleurs;PROPRE={BLB:(.22,.12),PIB:(.45,.3),PIR:(.6,.45)}      # moins d'humidite et de coulures noires sur les murs clairs
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*(.72 if q[1]==BLB else .85)
    return K,C
base.couleurs=_coul
_s=lambda k,**o:dict(FA.STYLES[k],bandeau=(),**o) if not(set(o)&set(FA.STYLES[k])) else {**FA.STYLES[k],'bandeau':(),**o}
S_BL=_s('blanc',bois=VB,linteau='cle',carreaux=2,corniche=PIB,chaine=True);S_B2=_s('blanc',bois=WB,linteau='chapeau',carreaux=2,corniche=VB);S_BL['mur']=S_B2['mur']=BLB;S_AN=_s('rouge',bois=WB,linteau='cle',carreaux=3,corniche=PIB,chaine=True)
S_RO=_s('rouge',bois=VB,linteau='arc',carreaux=2,corniche=PIB);S_PI=_s('pierre',bois=VB,linteau='cle',carreaux=2,corniche=PIB);S_EN=_s('blanc',bois=RB,linteau='arc',carreaux=1,corniche=RB);S_EN['mur']=BLB
FAS=dict(coeur=S_BL,aile_a=S_BL,aile_b=S_BL,aile_c=S_BL,urgences=S_B2,maternite=S_B2,enfants=S_EN,ancienne=S_AN,centrale=S_RO,labo=S_BL,cafeteria=S_PI,pharmacie=S_B2,admin=S_PI,ecole=S_RO,lingerie=S_B2,garage=S_RO)
DEDANS=dict(coeur=ENT,aile_a=BLU,aile_b=SAU,aile_c=BLU,maternite=SAU,labo=BLU,pharmacie=SAU,ecole=SAU)
PORCHE=dict(ancienne=(0,3),ecole=(0,1),maternite=(0,1),labo=(0,2),admin=(0,1),aile_a=(0,1),aile_c=(0,3),lingerie=(2,1))
CUR=['']
_k31.NEUVES[BB]=PIB      # smooth stone everywhere: the picture of the raw concrete had bolt holes (black dots)
def trottoir(B,P,l=0,z=0):
    """no building brings its own pavement any more (rule 11): the slab already goes 1.2 m down"""
def tour_esc(B,NZ,y0=.03,L=5.,w=1.3,t=VERT):
    """outside stairs: steps, landings, rails; each landing is held by the wall (two struts) and by one post at its outer corner"""
    yi,ye=y0+1.32,y0+2.72;Y0,Y1=y0,y0+3.5;x2=L/2;x3=x2+1.15;haut={}
    for k,(a,b_) in enumerate(zip(NZ,NZ[1:])):
        s=1 if k%2==0 else -1;y=ye if s>0 else yi;B.escalier((-s*x2,y,a),(s,0),L,b_-a,w,VERT,SOMBRE,marche=.2);u0,u1=sorted((s*x2,s*x3));B.tablier(u0,Y0,u1,Y1,b_+.01,LM,.12,SOMBRE);garde(B,[(s*x3,Y0+.3,b_),(s*x3,Y1,b_),(s*x2,Y1,b_)],1.05,VERT);haut[s]=b_
        if k==len(NZ)-2: e=ye if s<0 else yi;garde(B,[(s*x2,e-w/2,b_),(s*x2,e+w/2,b_)],1.05,VERT)
        B.loin or [B.barre((x,Y0+.02,b_-1.5),(x,Y0+1.75,b_-.12),(1,0,0),.08,.08,PEI,VB,False) for x in(s*(x2+.12),s*(x3-.12))]
    for s,h in haut.items(): x=s*(x3-.08);B.tube([(x,Y1-.08,-.5),(x,Y1-.08,h-.05)],.06,PEI,8,VB);B.bloc(SOL,x-.07,x+.07,Y1-.15,Y1-.01,-.3,h,"xXyY")
def mur_enc(q):
    """a piece of the wall round the grounds, heights taken from the ground (enceinte.json): brick, stone foot and cap that follow the slope, pillars, gates"""
    def pilier(B,r,s,b_,h,c=.27,boule=False):
        _bo(B,r,s-c,s+c,b_,h,-c,c,PIB,'xXzZ');k=c+.07;_bo(B,r,s-k,s+k,h,h+.1,-k,k,PIB,'xXyYzZ');_bo(B,r,s-c+.03,s+c-.03,h+.1,h+.17,-c+.03,c-.03,PIB,'xXYzZ');B.bloc(r,s-c,s+c,b_,h+.1,-c,c)
        if boule and not B.loin: B.tour(tuple(r.p(s,h+.17,0)),[(.08,0),(.08,.08),(.2,.2),(.22,.36),(.12,.5),(0,.52)],PIB,10)
    def vantail(B,r,s0,s1,z,g0,g1,h):
        """an open leaf laid back along the wall: its bars follow the slope"""
        n=max(6,round(abs(s1-s0)/.16));A=lambda t,y,o=0.:r.p(s0+(s1-s0)*t,g0+(g1-g0)*t+y,z+o)
        for y in(.1,.95,h-.12): B.barre(A(0,y),A(1,y),r.y,.05,.05,PEI,VB,True)
        for i in range(n+1): t=i/n;B.pres or i in(0,n) or i%3==0 or None;(B.pres or i%4==0) and B.barre(A(t,.08),A(t,h+(.0 if i in(0,n) else .06)),r.z,.09 if i in(0,n) else .03,.05 if i in(0,n) else .03,PEI,VB,True)
        B.bute([A(0,0),A(1,0),A(1,h),A(0,h)])
    def f(B):
        for m in q['murs']:
            e,n=m['e'],m['n'];o=R((m['p'][0],m['p'][1],0.),(e[0],e[1],0.),(0,0,1));sg=1. if o.z[0]*n[0]+o.z[1]*n[1]>0 else -1.      # sg : the side of o.z that looks into the grounds
            N=m['N'] if not B.loin or not m['N'] else m['N'][::2]+([m['N'][-1]] if len(m['N'])%2==0 else [])
            for (a,ga,ta),(b_,gb,tb) in zip(N,N[1:]):
                for z,rv in((.14,0),(-.14,1)):
                    F=lambda y0,y1,y2,y3,zz,mat:B.face(o,[(a,y0,zz),(b_,y1,zz),(b_,y2,zz),(a,y3,zz)][::-1 if rv else 1],mat);w=.05*(1 if z>0 else -1);F(ga+.55,gb+.55,tb,ta,z,PIR);F(ga,gb,gb+1.24,ga+1.24,z+w,PIB)
                    if not B.loin: _tri(B,[o.p(a,ga+1.24,z+w),o.p(b_,gb+1.24,z+w),o.p(b_,gb+1.29,z),o.p(a,ga+1.29,z)],PIB,0,(0,0,1.));F(ta-.02,tb-.02,tb+.09,ta+.09,z+w*1.7,PIB);_tri(B,[o.p(a,ta-.02,z),o.p(b_,tb-.02,z),o.p(b_,tb-.02,z+w*1.7),o.p(a,ta-.02,z+w*1.7)],PIB,0,(0,0,-1.))
                    B.bute([o.p(a,ga,z),o.p(b_,gb,z),o.p(b_,tb+.09,z),o.p(a,ta+.09,z)])
                T_=[o.p(a,ta+.09,.225),o.p(b_,tb+.09,.225),o.p(b_,tb+.09,-.225),o.p(a,ta+.09,-.225)];_tri(B,T_,PIB,0,(0,0,1.));B.bute(T_)
            [pilier(B,o,*p) for p in m['pil']]
            for L,k,g0,g1,g2,g3,g4,g5 in m['por']:
                if k=='pieton': [pilier(B,o,s,g-1.,g+1.75,.24) for s,g in((-.1,g2),(L+.1,g3))];continue
                h=2.5 if k=='rue' else 3.7;[pilier(B,o,s,g-1.2,max(g2,g3)+h,.4,True) for s,g in((-.25,g2),(L+.25,g3))];l=3.9 if k=='rue' else 2.3
                for s,d,ga,gb in((-.68,-1,g2,g1 if l<3 else g0),(L+.68,1,g3,g4 if l<3 else g5)):
                    vantail(B,o,s,s+d*l,sg*.5,ga+.05,ga+(gb-ga)*l/(2.1 if l<3 else 4.2)+.05,2.0)
                    B.loin or [_bo(B,o,*sorted((s-d*.06,s-d*.0)),ga+y,ga+y+.09,*sorted((sg*.36,sg*.54)),PEI,'xXyYzZ',VB) for y in(.35,1.75)]
                    if B.pres: FA.lanterne_mur(B,o if o.z[0]*n[0]+o.z[1]*n[1]<0 else R(o.p(0,0,0),(-e[0],-e[1],0.),(0,0,1)),0,0) if 0 else None
                if k=='arche':
                    y=max(g2,g3)+2.72;_bo(B,o,-.1,L+.1,y,y+.72,-.07,.07,PEI,'xXyYzZ',VB);_bo(B,o,-.2,L+.2,y+.72,y+.82,-.13,.13,PIB,'xXyYzZ');a_=math.degrees(math.atan2(e[1],e[0]));c=o.p(L/2,y+.36,0)
                    [ens(B,mural(c[0]-math.sin(math.radians(a_+t))*-.08,c[1]+math.cos(math.radians(a_+t))*-.08,c[2],a_+t),'hopital',0,0,4.6,0,.04) for t in(0,180)]
    return f
def horloge(B,r,x,y,d,z=.03):
    """a round clock in a stone ring"""
    a,b_,cw,ch=CLE['horloge'];KW,KH=CLE['_'];n=20 if B.pres else 10;W=[2*math.pi*i/n for i in range(n)];h=d/2;ci=lambda k,zz:[(x+k*h*math.cos(w),y+k*h*math.sin(w),zz) for w in W];O,I,J=ci(1.14,z+.08),ci(.97,z+.08),ci(1.14,0);uv=np.array([((a+cw*(.5+.485*math.cos(w)))/KW,(b_+ch*(.5-.485*math.sin(w)))/KH) for w in W])
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O[i],O[j],I[j]],PIB);B.face(r,[O[i],J[i],J[j],O[j]],PIB)
    P=ci(.98,z+.06)
    for i in range(1,n-1): B.face(r,[P[0],P[i],P[i+1]],SF,0,uv=uv[[0,i,i+1]])
_garde0=garde
def garde(B,P,h=1.05,t=VB,*a,**k):
    v=kit_bf.PE;kit_bf.PE=PEI
    try: return _garde0(B,P,h,t,*a,**k)
    finally: kit_bf.PE=v
def fen2(B,r,q,st,num,ouv=False,ep=.17):
    """a sash window seen from both sides; ouv: its lower half is raised, one shoots through"""
    if not B.pres: FA.fenetre(B,r,q,st,num,ep=ep);return
    a0,a1,b0,b1=q;t=st['bois'];p=st['pierre'];m=(b0+b1)/2;z=-ep;e=.055;b=lambda x0,x1,y0,y1,z0,z1,f:_bo(B,r,x0,x1,y0,y1,z0,z1,PEI,f,t)
    b(a0,a0+e,b0,b1,z-.05,z+.085,'XzZ');b(a1-e,a1,b0,b1,z-.05,z+.085,'xzZ');b(a0+e,a1-e,b1-e,b1,z-.05,z+.085,'yzZ');b(a0+e,a1-e,b0,b0+.035,z-.05,z+.085,'YzZ')
    x0,x1=a0+e,a1-e;k=.042;dh=(m-b0)*.86 if ouv else 0.
    for y0,y1,zz,bas in((b0+.035+dh,m+.02+dh,z,.075),(m-.02,b1-e,z+.045,.04)):
        y1=min(y1,b1-e);b(x0,x0+k,y0,y1,zz-.02,zz+.018,'XzZ');b(x1-k,x1,y0,y1,zz-.02,zz+.018,'xzZ');b(x0+k,x1-k,y0,y0+bas,zz-.02,zz+.018,'yYzZ');b(x0+k,x1-k,y1-.04,y1,zz-.02,zz+.018,'yzZ')
        for i in range(1,st['carreaux'] if (st['carreaux']<3 or bas<.05) else 1): x=x0+k+(x1-x0-2*k)*i/st['carreaux'];b(x-.012,x+.012,y0+bas,y1-.04,zz-.012,zz+.014,'xXzZ')
        if st['carreaux']>=3 and bas<.05: b(x0+k,x1-k,(y0+y1)/2-.012,(y0+y1)/2+.012,zz-.012,zz+.014,'yYzZ')
        Q=[(x0+k,y0+bas,zz),(x1-k,y0+bas,zz),(x1-k,y1-.04,zz),(x0+k,y1-.04,zz)];B.face(r,Q,VE)
    ouv or B.bloc(r,a0,a1,b0,b1,z-.03,z+.03,'zZ')
    _bo(B,r,a0-.11,a1+.11,b0-.12,b0,-.03,.085,p);_bo(B,r,a0-.05,a1+.05,b0-.17,b0-.12,-.01,.04,p,'xXyZ');B.face(r,[(a0,b0+.001,.0),(a1,b0+.001,.0),(a1,b0+.035,z+.085),(a0,b0+.035,z+.085)],p)
    _bo(B,r,a0-.06,a1+.06,b0-.05,b0,-EP-.12,-EP+.09,PEI,'xXyYz',WB);FA.linteau(B,r,q,st)
def porche(B,r,x,y,w,st,h=3.0,prof=1.9,croix=False):
    """two stone columns, a stone beam and a small slate gable above a main door"""
    p=st['pierre'];a,b=x-w/2,x+w/2
    if not B.loin:
        for u in(a+.18,b-.18): c=r.p(u,y,prof-.25);B.tour(tuple(c),[(.2,-.6),(.2,.32),(.15,.36),(.14,h-.42),(.2,h-.36),(.2,h-.3)],p,10);B.bloc(r,u-.15,u+.15,y,y+h-.3,prof-.4,prof-.1);_bo(B,r,u-.14,u+.14,y,y+h-.3,-.02,.10,p,'xXZ')
    _bo(B,r,a-.05,b+.05,y+h-.32,y+h,0,prof,p,'xXyYZ');_bo(B,r,a-.15,b+.15,y+h,y+h+.09,0,prof+.12,p,'xXyYZ');B.bloc(r,a,b,y+h-.32,y+h+.09,0,prof);k=y+h+.09;f=w*.36
    B.face(r,[(a-.1,k,prof),(b+.1,k,prof),(x,k+f,prof)],p);s=lambda u,v,z:r.p(u,v,z);o=.22
    for sg in(-1,1): _tri(B,[s(x+sg*(w/2+.3),k-.04,prof+o),s(x,k+f+.05,prof+o),s(x,k+f+.05,0),s(x+sg*(w/2+.3),k-.04,0)],ARD,0,r.x*sg*.6+np.array([0,0,1.]));B.loin or B.barre(s(x+sg*(w/2+.3),k-.03,prof+o-.03),s(x,k+f+.03,prof+o-.03),r.z,.08,.13,PEI,VB,False)
    if B.pres: FA.lanterne_mur(B,r.a(0,0,-.1),x,y+h-.82) if 0 else (B.tube([r.p(x,y+h-.32,prof*.55),r.p(x,y+h-.55,prof*.55)],.014,PEI,5,FA.T_NOIR),B.tour(tuple(r.p(x,y+h-.92,prof*.55)),[(0,0),(.1,0),(.15,.3),(.05,.42),(0,.42)],'ind_lampe',6),B.lampes.append((*r.p(x,y+h-1.,prof*.55),(1.6,1.1,.6),6.5,False)))
def fronton(B,r,x0,x1,y,h,st,prof=1.7,genou=.55,quoi=None):
    """a gable standing on the cornice: knee wall, triangle, stone rakes, slate behind"""
    p=st['pierre'];m=st['mur'];c=(x0+x1)/2;g=y+genou
    for z,rv in((0,0),(-prof,1)): B.face(r,[(x0,y,z),(x1,y,z),(x1,g,z),(c,g+h,z),(x0,g,z)][::-1 if rv else 1],m)
    for x,s in((x0,-1),(x1,1)): _bo(B,r,min(x,x+.01),max(x,x+.01),y,g,-prof,0,m,'X' if s>0 else 'x');_bo(B,r,min(x-s*.45,x+s*.06),max(x-s*.45,x+s*.06),y,g+.02,-.02,.08,p,'xXyYZ')
    B.bloc(r,x0,x1,y,g,-prof,0);A=lambda u,v,z:r.p(u,v,z)
    for s in(-1,1):
        u=c+s*((x1-x0)/2+.32);Q=[A(u,g-.1,.18),A(c,g+h+.12,.18),A(c,g+h+.12,-prof-.1),A(u,g-.1,-prof-.1)];_tri(B,Q,ARD,0,r.x*s*.6+np.array([0,0,1.]));B.bute([np.array(v) for v in Q]);B.barre(A(u,g-.12,.10),A(c,g+h+.08,.10),r.z,.24,.2,p,0,True)
    B.bute([A(x0,g,0),A(x1,g,0),A(c,g+h,0)])
    if B.loin: return
    _bo(B,r,x0-.1,x1+.1,y-.02,y+.16,-.02,.12,p)
    if quoi=='croix': croix(B,r,c,g+h*.34,min(1.5,h*.62))
    elif quoi=='horloge': horloge(B,r,c,g+h*.36,min(1.9,h*.66))
def croix(B,r,x,y,s):
    """the red cross on its white plate, in a stone frame"""
    h=s/2;_bo(B,r,x-h-.09,x+h+.09,y-h-.09,y+h+.09,-.01,.05,PIB);_bo(B,r,x-h,x+h,y-h,y+h,.05,.08,PEI,'xXyYZ',WB);k=s*.15;l=s*.4;_bo(B,r,x-k,x+k,y-l,y+l,.08,.13,PEI,'xXyYZ',RB);_bo(B,r,x-l,x+l,y-k,y+k,.08,.131,PEI,'xXyYZ',RB)
def toit_p(B,Q,z,h,rec,luc={},st=S_BL,g=0,bord=.42,t=CB):
    """slate slopes over any convex outline (turning left), dormers on the sides given in luc, small flat top"""
    E,I=offset(Q,bord),offset(Q,-rec);n=len(Q)
    for i in range(n):
        p,q,a,d=E[i],E[(i+1)%n],I[i],I[(i+1)%n];r,L=repere(p,q);nn=r.z;P=[(*p,z+.06),(*q,z+.06),(*d,z+h),(*a,z+h)];_tri(B,P,ARD,0,(nn[0],nn[1],.5));B.bute([np.array(v,float) for v in P])
        if not B.loin: _bo(B,r,-.02,L+.02,z-.06,z+.12,-.14,.05,PEI,'xXyYZ',VB);r2,L2=repere(a,d);L2>.3 and _bo(B,r2,-.06,L2+.06,z+h-.06,z+h+.13,-.14,.09,PEI,'xXyYzZ',t);B.pres and B.barre(np.array((*p,z+.1)),np.array((*a,z+h+.05)),(0,0,1),.12,.06,PEI,FA.T_ACIER,False)
        r3,L3=repere(Q[i],Q[(i+1)%n]);k=luc.get(i,0)
        for j in range(k): u=(j+.5)*L3/k;v=r3.p(u,0,.02);FA.lucarne(B,(v[0],v[1]),(nn[0],nn[1]),z+.62,st=st,num=(g*7+i*5+j,3),t=t)
    _tri(B,[(*q,z+h) for q in I],'ind_vt_toit',0,(0,0,1));B.bute([np.array((*q,z+h),float) for q in I])
def chem(B,x,y,z,h=2.4,m=PIR,a=0):
    """a brick chimney with its stone cap and two pots"""
    r=sols(x,y,z,a);bx(B,r,-.62,.62,-.36,.36,0,h,m,"xXyY",0,True);B.boite(r,-.72,.72,-.46,.46,h,h+.16,PIB,"xXyYzZ");B.boite(r,-.68,.68,-.42,.42,h-.55,h-.42,PIB,"xXyYzZ");B.loin or [B.tour((*r.p(u,0,0)[:2],z+h+.16),[(.15,0),(.12,.5),(0,.5)],'ind_tuile' if 0 else PEI,8,FA.T_BRUN) for u in(-.32,.32)]
def lanterneau(B,x0,x1,y,z,st,w=1.5,h=.95):
    """a long raised light on a ridge, with its own slates"""
    r=R((0,y,z),(1,0,0),(0,0,1));_bo(B,r,x0,x1,0,h,-w/2,w/2,PEI,'xXzZ',CB);n=max(2,round((x1-x0)/1.1))
    for s in(-1,1):
        rr=R((x0 if s>0 else x1,y-s*w/2,z),(s,0,0),(0,0,1));L=x1-x0
        for i in range(n): FA.vitre(B,rr,L*i/n+.09,L*(i+1)/n-.09,.2,h-.1,.012,(int(i+z),2))
        _tri(B,[(x0-.25,y-s*(w/2+.25),z+h-.05),(x1+.25,y-s*(w/2+.25),z+h-.05),(x1+.25,y,z+h+.6),(x0-.25,y,z+h+.6)],ARD,0,(0,-s*.6,1.))
    [B.face(R((x,y,z),(0,s,0),(0,0,1)),[(-w/2,h,0),(w/2,h,0),(0,h+.55,0)],PEI,CB) for x,s in((x1,1),(x0,-1))];B.bloc(r,x0,x1,0,h+.4,-w/2,w/2)
def edicule(B,n,z,T,st,h=2.6,fl=1.9,tour=None):
    """the house of the stairs: brick, stone corners, pointed slate roof. tour: a second stage with a clock on its four sides"""
    a,b_,c,d=T;o=.12;X=b_-a-W14(a,b_)/2+o;r_=None
    for i,(p,q,t) in enumerate((((a-o,c),(b_+o,c),[(X-.65,X+.65,z,z+2.36)]),((b_+o,c),(b_+o,d+o),[]),((b_+o,d+o),(a-o,d+o),[]),((a-o,d+o),(a-o,c),[]))):
        r=mur6(B,p,q,z,z+h+.1,.14,st['mur'],ENT,trous=t);i==0 and not B.loin and [_bo(B,r,*k,-.02,.07,st['pierre'],'xXyYZ') for k in((X-.85,X-.65,z,z+2.36),(X+.65,X+.85,z,z+2.36),(X-.95,X+.95,z+2.36,z+2.56))]
    nm='entrepot_sf_'+n;B.pres and not B.moyen and nm not in BATT and batt(nm,b_-W14(a,b_)/2-.635,c-.07,z,0);R_=(a-o,b_+o,c,d+o);zc=z+h+.1
    bx(B,SOL,a-.42,b_+.42,c-.42,d+.42,zc,zc+.16,st['pierre'],'xXyYzZ',0,True)
    if tour:
        cx,cy=(a+b_)/2,(c+d)/2;w=(b_-a)/2-.05;Q=PV_.rc(cx-w,cx+w,cy-w,cy+w);z1=zc+.16;FA.mansarde(B,R_,z1-.05,.8,.75,st)
        for p,q in zip(Q,Q[1:]+Q[:1]):
            r,L=repere(p,q);B.nappe(r,0,L,z1,z1+tour,st['mur'],0);B.bloc(r,0,L,z1,z1+tour,-.3,0);FA.corniche(B,r,L,z1+tour-.5,PIB,h=.6,pas=.9);B.loin or horloge(B,r,L/2,z1+tour*.55,L*.56)
            if not B.loin: [FA.chaine(B,r,x,s,z1+.8,z1+tour-.45,PIB) for x,s in((0.,1),(L,-1))];_bo(B,r,-.05,L+.05,z1+.74,z1+.9,-.02,.09,PIB)
        toit_p(B,Q,z1+tour+.1,1.2,.75,st=st,bord=.5);Q=PV_.rc(cx-w+.75,cx+w-.75,cy-w+.75,cy+w-.75);toit_p(B,Q,z1+tour+1.25,3.8,w-.83,st=st,bord=.05);B.tour((cx,cy,z1+tour+5.),[(.1,0),(.16,.2),(.04,.34),(.025,1.7),(0,1.75)],PEI,8,VB)
    else: toit_p(B,PV_.rc(a-o,b_+o,c,d+o),zc+.12,fl,min(b_-a,d-c)/2+o-.1,st=st,bord=.34);B.loin or B.tour(((a+b_)/2,(c+d)/2,zc+fl+.1),[(.07,0),(.12,.14),(.03,.26),(.02,.9),(0,.92)],PEI,8,VB)
def bords(B,P,z,st,sauf={},bal=False,h=1.05):
    """round a terrace: a stone rail with its small pillars, or a low brick wall with its cap"""
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);x=0.
        for a,b_ in sorted(sauf.get(i,[]))+[(L,L)]:
            a=min(a,L)
            if a-x>.2:
                if bal: FA.balustrade(B,r.a(0,0,-.2),x,a,z,h,pas=.4)
                else: _bo(B,r,x,a,z,z+h-.1,-.24,0,st['mur'],'xXzZ');_bo(B,r,x-.04,a+.04,z+h-.1,z+h,-.3,.06,st['pierre'],'xXyYzZ');B.bloc(r,x,a,z,z+h,-.24,0)
            x=max(x,b_)
def jupe(B,P,z,h=1.1,rec=1.05,sans=(),st=S_BL):
    """a skirt of slates all round a terrace: from outside a sloping roof, from inside a wall one hides behind"""
    E,I=offset(P,.42),offset(P,-rec);n=len(P)
    for i in range(n):
        if i in sans: continue
        j=(i+1)%n;p,q,a,d=E[i],E[j],I[i],I[j];r,L=repere(p,q);Q=[(*p,z+.05),(*q,z+.05),(*d,z+h),(*a,z+h)];_tri(B,Q,ARD,0,(r.z[0],r.z[1],.8));B.bute([np.array(v,float) for v in Q]);r2,L2=repere(a,d);B.face(r2,[(L2,z,0),(0,z,0),(0,z+h,0),(L2,z+h,0)],st['mur']);B.bloc(r2,0,L2,z,z+h,-.03,.1)
        B.loin or (_bo(B,r,-.02,L+.02,z-.07,z+.11,-.14,.05,PEI,'xXyYZ',VB),_bo(B,r2,-.05,L2+.05,z+h-.05,z+h+.07,-.16,.12,st['pierre'],'xXyYzZ'))
        for k,s in((i,(i-1)%n in sans),(j,j in sans)):
            if s: A=[(*E[k],z),(*I[k],z),(*I[k],z+h)];_tri(B,A,st['mur'],0,(np.array(P[k])-np.array(P[j if k==i else i])).tolist()+[0.])
def halle(B,x0,x1,y0,y1,z0,z1,h,rec,nx=4,ny=2,pied=.75):
    """green iron posts on stone feet, wooden ceiling, slate roof"""
    _bo(B,SOL,x0,x1,y0,y1,0,0,PEI,'') if 0 else None;bx(B,SOL,x0,x1,y0,y1,z1-.05,z1,'ind_planches','z');B.bloc(SOL,x0,x1,y0,y1,z1-.05,z1+.2,'xXyYzZ');X=np.linspace(x0+.55,x1-.55,nx);Y=np.linspace(y0+.6,y1-.6,ny) if ny>1 else [y0+.6]
    for i,(p,q) in enumerate(zip(*(lambda P:(P,P[1:]+P[:1]))(PV_.rc(x0,x1,y0,y1)))): r,L=repere(p,q);_bo(B,r,-.04,L+.04,z1-.3,z1+.1,-.14,.05,PEI,'xXyYzZ',VB);B.pres and _bo(B,r,-.04,L+.04,z1-.12,z1-.06,.05,.07,PEI,'xXyYZ',CB)
    toit_p(B,PV_.rc(x0,x1,y0,y1),z1+.06,h,rec,bord=.35)
    for x in X:
        for y in Y:
            B.tour((x,y,z0),[(.11,0),(.11,z1-z0-.2)],PEI,8,VB);B.loin or (bx(B,SOL,x-.26,x+.26,y-.26,y+.26,z0-.6,z0+pied,PIB,'xXyYZ'),B.tour((x,y,z1-.55),[(.11,0),(.19,.12),(.19,.25)],PEI,8,VB));B.bloc(SOL,x-.2,x+.2,y-.2,y+.2,z0-.5,z1-.1,'xXyY')
            if B.pres: [B.barre((x+s*.1,y,z1-1.05),(x+s*.85,y,z1-.2),(0,1,0),.07,.09,PEI,VB,False) for s in(-1,1) if x0<x+s*.8<x1]
def fac(B,p,q,z,zt,z2,mo,S,k,g=0,ext=(),cour=False):
    """one storey of one front with the kit of facades. bays: g pair of windows, G v tall row, f one, l high small one, a tall old one, c child window, b d D doors, O garage, n nothing (a bay window hangs there), m blind window"""
    n_=CUR[0];st=FAS.get(n_,S_BL);L=math.dist(p,q);n=len(mo);w=L/n;P_=BAT[n_]['P'];nb=len(BAT[n_]['Z'])-1;haut=k==nb-1;i_=next((j for j,v in enumerate(P_) if math.dist(v,p)<.02),0);O=[];X=[];lim=(z2-.78 if haut else zt)-.34
    if k==nb-1 and nb>2: st=dict(st,linteau='plat' if st['linteau']!='arc' else 'arc')
    for j,c in enumerate(mo):
        x=(j+.5)*w;D_=min(1.6,w*.42);H=[];o={'b':(x-.75,x+.75,z,z+2.35),'d':(x-.75,x+.75,z,z+2.45),'D':(x-D_,x+D_,z,z+2.8),'O':(x-w*.4,x+w*.4,z,z+3.3)}.get(c)
        if o: H=[o]
        else:
            m_,la,b0,ha={'g':(max(1,min(3,round(w/2.3))),1.12,.85,1.95 if k==0 else 1.8),'G':(max(1,round((w-.3)/1.55)),1.1,.5,2.35),'v':(max(1,round((w-.3)/1.5)),1.12,.55,2.3),'f':(1,1.12,.85,1.8),'l':(1,.9,1.5,.85),'a':(1,1.24,.9,2.05),'c':(1,1.12,.85,1.35)}.get(c,(0,0,0,0));e_=w/m_ if m_ and c=='g' else 1.5
            if m_ and c in 'Gv': e_=min(1.5,(w-.2)/m_)
            H=[(x+(a-(m_-1)/2)*e_-la/2,x+(a-(m_-1)/2)*e_+la/2,z+b0,min(z+b0+ha,lim)) for a in range(m_)]
        H=[h for h in H if not any(h[0]<e[1]+.2 and h[1]>e[0]-.2 for e in ext) and h[0]>.12 and h[1]<L-.12]
        X.append((x,c,H));O+=H
    al=sorted(O+list(ext));pr=st['pierre'];F='xXyYZ';e=((q[0]-p[0])/L,(q[1]-p[1])/L);pd=[(p[0]+e[0]*(o[0]+o[1])/2-e[1]*.5,p[1]+e[1]*(o[0]+o[1])/2+e[0]*.5) for o in al if o[2]<z+.3]
    if B.loin:
        r,_=repere(p,q);B.nappe(r,0,L,z-(1.2 if k==0 else 0),z2,st['mur'],0)
        for x,c,H in X:
            for j,h in enumerate(H): B.face(r,[(h[0],h[2],.02),(h[1],h[2],.02),(h[1],h[3],.02),(h[0],h[3],.02)],PEI,VB) if c in 'bdDO' else FA.vitre(B,r,*h,.02,(int(x*3)+j+g,k+1))
        haut and FA.corniche(B,r,L,z2-.55,st['corniche'],h=.62);return pd
    r=mur6(B,p,q,z,zt,EP,st['mur'],DEDANS.get(n_,ENT),trous=al);FA.bandeau(B,r,L,zt-.01,dict(st),h=z2-zt+.0,s=.055);por=PORCHE.get(n_)
    if k==0:
        x0=0.;_bo(B,r,-.05,L+.05,-1.2,.0,-.05,.05,pr,'xXYZ')
        for o in sorted(o for o in al if o[2]<.3)+[(L,L)]:
            u=o[0]-(.3 if o[0]<L else 0);u-x0>.1 and (_bo(B,r,x0-(.05 if x0==0 else 0),u+(.05 if o[0]==L else 0),.0,.62,-.02,.05,pr,'xXZ'),_bo(B,r,x0-(.08 if x0==0 else 0),u+(.08 if o[0]==L else 0),.62,.69,-.02,.085,pr));x0=o[1]+.3
    if st['chaine'] and L>3.4: [FA.chaine(B,r,x,s,z+(.69 if k==0 else .02),zt-.02,pr) for x,s in((0.,1),(L,-1))]
    for j,(x,c,H) in enumerate(X):
        G=int(x*3+k*7+g*5+j)
        if c in 'gGvflac':
            s_=dict(st,linteau='arc') if c in 'ac' else st
            for a,h in enumerate(H): fen2(B,r,h,s_,(G+a*2,k+1),ouv=(G+a)%3==0 and c!='l')
            if c=='g' and G%4==1 and B.pres and H: q0,q1=r.p(H[0][0]-.1,0,-EP-.1),r.p(H[0][1]+.1,0,-EP-.1);rideau(B,q0[:2],q1[:2],z+.5,2.05,(BL_,VTENDRE,JPALE)[G%3],.45)
        elif c in 'dDb' and H:
            o=H[0];por_=por and k==0 and por==(i_,j)
            for b_ in((o[0]-.26,o[0],z,o[3]),(o[1],o[1]+.26,z,o[3]),(o[0]-.32,o[1]+.32,o[3],o[3]+.3)): _bo(B,r,*b_,-.02,.09,pr,F)
            _bo(B,r,o[0]-.42,o[1]+.42,o[3]+.3,o[3]+.4,-.02,.26,pr,F)
            if por_: porche(B,r,x,z,o[1]-o[0]+1.7,st,h=o[3]-z+.75)
            elif k==0:
                y=o[3]+.42;a,b=o[0]-.5,o[1]+.5;A=r.p      # un petit toit d'ardoise sur deux consoles
                _tri(B,[A(a,y,1.05),A(b,y,1.05),A(b-.25,y+.55,0),A(a+.25,y+.55,0)],ARD,0,r.z*.5+np.array([0,0,1.]));_bo(B,r,a,b,y-.12,y+.02,0,1.06,PEI,'xXyZ',VB);[_tri(B,[A(u,y,1.05),A(v,y+.55,0),A(u,y,0)],ARD,0,r.x*s+np.array([0,0,.3])) for u,v,s in((a,a+.25,-1),(b,b-.25,1))]
                if B.pres: [B.barre(A(u,y-.75,.08),A(u,y-.12,.85),r.x,.07,.09,PEI,VB,False) for u in(a+.1,b-.1)];FA.lanterne_mur(B,r,o[1]+.62,z+1.95);n_ not in('coeur',) and FA.coffret(B,r,o[0]-1.05 if o[0]>1.7 and not any(h[0]<o[0]-.7<h[1]+.5 for h in al if h!=o) else -99,z+1.0,haut=z+2.9) if o[0]>1.7 and not any(h[0]<o[0]-.7<h[1]+.5 for h in al if h!=o) else None
            if c in 'db' and B.pres: W_d=(o[1]-o[0])/2-.01;k_a=78 if c=='d' else 84;[feuille_v(B,R(r.p(u,z,-.16),*(lambda c_,s_:(r.x*s*c_-r.z*s_,r.y))(math.cos(math.radians(k_a)),math.sin(math.radians(k_a)))),W_d,o[3]-z-.02,VB) for u,s in((o[0]+.03,1),(o[1]-.03,-1))]
            if c=='D' and B.pres: [(B.face(r.a(0,0,-.16),[(u,z+.05),(u+.62,z+.05),(u+.62,z+2.7),(u,z+2.7)],VE),B.boite(r.a(0,0,-.16),u-.02,u+.64,z+.02,z+.12,-.03,.03,PEI,"xXyYzZ",VB),[B.boite(r.a(0,0,-.16),v-.03,v+.03,z+.02,z+2.75,-.03,.03,PEI,"xXzZ",VB) for v in(u,u+.62)]) for u in(o[0]+.03,o[1]-.65)]
            if c=='b' and k and not cour: FA.balcon_fer(B,r,o[0]-.55,o[1]+.55,z,VB,.95)
        elif c=='O' and H:
            o=H[0];_bo(B,r,o[0]-.02,o[1]+.02,o[3]-.42,o[3]+.02,-.2,.03,PEI,'xXyYzZ',VB);[_bo(B,r,u,v,z,o[3],-.03,.10,pr,F) for u,v in((o[0]-.34,o[0]),(o[1],o[1]+.34))];_bo(B,r,o[0]-.44,o[1]+.44,o[3],o[3]+.3,-.02,.14,pr,F);B.pres and [_bo(B,r,o[0],o[1],o[3]-.40+i*.1,o[3]-.34+i*.1,.03,.05,PEI,'yYZ',VB) for i in range(4)];FA.applique(B,r,x,o[3]+.42)
        elif c=='m':
            if k==0: FA.coffret(B,r,x-.5,z+1.,haut=zt-.2);FA.grille(B,r,x+.6,z+.95)
            for x in ([x] if w<3.6 else [x-w/4,x+w/4]) if k else []: h=(x-.56,x+.56,z+.85,min(z+2.6,lim));_bo(B,r,h[0]-.1,h[1]+.1,h[2]-.12,h[2],-.03,.085,pr);FA.linteau(B,r,h,st);[_bo(B,r,u,v,h[2],h[3],-.01,.03,pr,'xXZ') for u,v in((h[0]-.1,h[0]),(h[1],h[1]+.1))]
        if c=='v' and H and not any(h[0]-.4<e_[1] and h[1]+.4>e_[0] for h in H for e_ in ext) and n_ in('cafeteria','pharmacie'): FA.store(B,r,H[0][0]-.25,H[-1][1]+.25,H[0][3]+.36,RB if n_=='cafeteria' else VB,CB,1.15,.62)
    if haut:
        FA.corniche(B,r,L,z2-.55,st['corniche'],h=.62,pas=1.0)
        if L>6 and not ext: FA.descente(B,r,.32,.1,z2-.5,VB if st is not S_EN else RB)
    if cour:
        _bo(B,r,0,L,z-.24,z-.01,0,1.55,pr,'xXyYZ');B.bloc(r,0,L,z-.22,z-.01,0,1.55,"xXyYZ");Q=[r.p(u,0,v) for u,v in((.05,.1),(.05,1.5),(L-.05,1.5),(L-.05,.1))];garde(B,[(*q_[:2],z) for q_ in Q],1.05,VB,plinthe=False);_bo(B,r,-.03,L+.03,z-.34,z+.05,1.5,1.6,PEI,'xXyYZ',VB)
        zb=BAT[n_]['Z'][k-1]
        for u in np.linspace(.12,L-.12,n+1):       # les colonnes de la galerie, d'un etage a l'autre
            v=r.p(u,0,1.45);B.tour((v[0],v[1],zb if k>1 else -.5),[(.075,0),(.075,z-.3-(zb if k>1 else -.5))],PEI,8,VB);B.bloc(r,u-.08,u+.08,zb,z-.3,1.37,1.53,'xXzZ');B.pres and [B.barre(r.p(u+s*.05,z-1.0,1.5),r.p(u+s*.7,z-.32,1.5),r.z,.05,.07,PEI,VB,False) for s in(-1,1) if .1<u+s*.7<L-.1]
        if haut:      # le toit d'ardoise de la galerie, au-dessus du dernier etage
            y=zt-.5;_tri(B,[r.p(-.1,y,1.8),r.p(L+.1,y,1.8),r.p(L+.1,y+.62,.05),r.p(-.1,y+.62,.05)],ARD,0,r.z*.4+np.array([0,0,1.]));_bo(B,r,-.1,L+.1,y-.14,y+.03,1.68,1.83,PEI,'xXyYzZ',VB);_bo(B,r,0,L,y-.05,y-.02,.05,1.7,'ind_planches','y')
            for u in np.linspace(.12,L-.12,n+1): v=r.p(u,0,1.45);B.tour((v[0],v[1],z),[(.06,0),(.06,y-z-.05)],PEI,8,VB)
    if B.pres and k==0:      # un peu de terre au pied du mur, plus de grosses taches
        Q=random.Random(g*7+1);x=.8+Q.random()*3
        while x<L-1.2: a=Q.uniform(1.4,2.2);all(x+a*.4<o[0] or x-a*.4>o[1] or o[2]>.8 for o in al) and sg(B,r,'bas',x,z+.3,a,Q.uniform(.4,.55),.055);x+=a*Q.uniform(3.,5.)
    return pd
# ---------- les toits, batiment par batiment : (pente d'ardoise ici, terrasse la ou l'escalier arrive) ----------
RC=PV_.rc
def reste(P,Q):
    """on each side of P, the part that the outline Q already covers"""
    s={}
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);U=[u for v in Q for u,d in[((np.array([*v,0.])-r.p(0,0,0))@r.x,abs((np.array([*v,0.])-r.p(0,0,0))@r.z))] if d<.02 and -.02<u<L+.02]
        if len(U)>1 and max(U)-min(U)>.05: s[i]=[(min(U)-.0,max(U))]
    return s
def toit_mixte(Q,h=3.,rec=1.45,luc={},bal=True,che=(),plus=None,sauf={},fl=1.9):
    def f(B,n,z,P,T,gap={}):
        st=FAS[n];toit_p(B,Q,z,h,rec,luc,st,sum(map(ord,n))%9);s=reste(P,Q);[s.setdefault(k,[]).extend(v) for k,v in {**sauf}.items()];[s.setdefault(k,[]).extend(v) for k,v in gap.items()];bords(B,P,z,st,s,bal);T and T[0]>-90 and edicule(B,n,z,T,st,fl=fl);[chem(B,*c) for c in che];plus and plus(B,z,st)
    return f
def t_aile(n,Zt):
    e={3:[(0,99)]};R1=RC(10.9,24.,-6.5,6.5)
    def plus(B,z,st):
        r,_=repere((24,-6.5),(24,6.5));Z=BAT[n]['Z'];nb=len(Z)-1
        r2,_=repere((24.,6.5),(0.,6.5));FA.oriel(B,r2,7.2,Z,1,nb,dict(st,bois=VB),w=2.9,d=.85,num=nb+3,t=VB)
        pots(B,2.2,-4.6,z,1,1.35,0,1.4)
    return toit_mixte(R1,3.2,1.5,{0:3,1:3,2:3},True,[(14.2,1.8,Zt+2.4,2.3),(20.6,-1.8,Zt+2.4,2.3,)],plus,e)
def t_urg(B,z,st): FA.tourelle(B,0.,-2.2,1.15,[z+1.9,z+3.7],dict(st,bois=WB),8,1.5,40,0);r,_=repere((-11,-7),(11,-7));fronton(B,r,8.4,13.6,z+.06,1.7,st,3.,.5,'croix')
def t_cent(B,z,st): lanterneau(B,-4.6,4.6,-2.45,z+2.45,st);FA.reservoir(B,-6.6,4.2,z,1.25,2.3,1.9,VB)
def t_enf(B,n,z,P,T,gap={}):
    st=FAS[n];jupe(B,P,z,1.12,1.1,(),st);edicule(B,n,z,T,dict(st,pierre=PIB),h=2.6,fl=3.2)
def t_caf(B,n,z,P,T,gap={}):
    st=FAS[n];jupe(B,P,z,1.1,1.0,tuple(gap),st);bords(B,P,z,st,{**{i:[(0,99)] for i in range(len(P)) if i not in gap},**gap});FA.tourelle(B,0,0,1.7,[z,z+2.5],dict(st,bois=VB),8,2.3,30,0)
def t_anc(B,n,z,P,T,gap={}):
    st=FAS[n];Y=5.5
    for x0,x1 in((-17,-8.2),(8.2,17)): toit_p(B,RC(x0,x1,-Y,Y),z,3.7,1.7,{0:3,2:3,(3 if x0<0 else 1):3},st,3);chem(B,(x0+x1)/2,.0,z+2.9,2.6)
    r,_=repere((-17,-Y),(17,-Y));bords(B,P,z,st,{0:[(0,8.8),(13.2,20.8),(25.2,99)],2:[(0,8.8),(25.2,99)],1:[(0,99)],3:[(0,99)]},True);fronton(B,r,13.2,20.8,z+.06,3.,st,2.,.9,'horloge');edicule(B,n,z,T,st,fl=3.4)
def pig(n_,x0=0): return lambda B,z,st:(lambda r:fronton(B,r[0],*x0,z+.06,1.9,st,2.4,.6))(repere(BAT[n_]['P'][0],BAT[n_]['P'][1]))
TOITS=dict(aile_a=t_aile('aile_a',10.8),aile_b=t_aile('aile_b',17.4),aile_c=t_aile('aile_c',14.1),enfants=t_enf,cafeteria=t_caf,ancienne=t_anc,
 maternite=toit_mixte([(-1.5,-6),(8,-6),(11,-4.6),(12.6,-2.),(12.6,2.),(11,4.6),(8,6),(-1.5,6)],3.,1.5,{0:3,3:1,6:3},True,[(3.,0.,13.0,2.2)]),
 urgences=toit_mixte(RC(-11,11,-7,2.6),2.3,4.55,bal=False,plus=t_urg),
 centrale=toit_mixte(RC(-9,9,-6.5,1.6),2.6,3.85,bal=False,plus=t_cent),
 labo=toit_mixte(RC(1.2,10,-6,6),2.9,1.4,{0:2,1:3,2:2},True,[(5.6,0.,9.2,2.2)]),
 pharmacie=toit_mixte([(-6.5,-4.5),(6.5,-4.5),(6.5,1.5),(3.5,4.5),(-6.5,4.5)],2.3,3.1,{0:2},False,[(-3.4,1.9,5.2,2.0)]),
 admin=toit_mixte(RC(-1.4,6,-5,5),2.8,1.35,{0:2,1:2,2:2},True,[(2.3,0.,9.2,2.1)]),
 ecole=toit_mixte(RC(-1.2,11,-5.2,5.2),2.9,1.4,{1:2,2:3},True,[(2.,0.,12.6,2.2),(8.2,0.,12.6,2.2)],pig('ecole',(12.6,19.2))),
 lingerie=toit_mixte(RC(-8,3.6,-5,5),2.5,4.75,bal=False,plus=lambda B,z,st:lanterneau(B,-3.4,-1.,0.,z+2.35,st)),
 garage=toit_mixte(RC(-8,8,-5,5),2.6,4.75,{0:0},False,[(5.4,1.9,5.2,2.4)]))
def dessus(B,n,z,P,T,S,OC=(),NM=5):
    """the old crowded roofs are gone: the roofs of TOITS do it; the heart and the car park only keep the house of their stairs"""
    if n=='coeur': edicule(B,n,z,T,FAS[n],tour=4.2)
def auvent_urg(B):
    """the canopy of the ambulances: green iron, wooden ceiling, slates, white gable with the red cross, lanterns"""
    st=FAS['urgences'];halle(B,-9.6,9.6,-13.4,-7.05,0.,4.0,1.5,2.9,4,1);r=R((0,-13.5,0),(1,0,0),(0,0,1));fronton(B,r,-2.9,2.9,4.14,1.8,st,2.6,.75,'croix')
    for s in(-1,1): ens(B,r.a(0,0,.02),'urgences',s*6.1,4.62,4.4,RB,.14)
    if B.pres:
        for x in(-5.8,0,5.8): B.tube([(x,-10.4,3.95),(x,-10.4,3.62)],.016,PEI,5,FA.T_NOIR);B.tour((x,-10.4,3.2),[(0,0),(.13,0),(.19,.34),(.06,.44),(0,.44)],'ind_lampe',6);B.lampes.append((x,-10.4,3.1,(1.8,1.35,.8),9.,False))
    ens(B,mural(0,7.12,3.3,180),'urgences',0,0,3.2,RB,.08)
def cheminee(B):
    x,y=-11.6,3.2;n=16 if not B.loin else 9;bx(B,SOL,x-1.5,x+1.5,y-1.5,y+1.5,-1.,2.2,PIR,"xXyYZ",0,True);bx(B,SOL,x-1.62,x+1.62,y-1.62,y+1.62,2.2,2.45,PIB,"xXyYzZ");H=[(1.18,2.4),(1.06,8),(.96,14),(.88,19),(.84,22.)];[B.tour((x,y,0),[H[i],H[i+1]],PIR,n) for i in range(4)]
    [B.tour((x,y,h),[(a-.02,0),(a+.1,.04),(a+.1,.26),(a-.02,.3)],PIB,n) for h,a in((8,1.06),(14,.96),(19,.88))];B.tour((x,y,22.),[(.84,0),(1.02,.25),(1.08,.5),(1.08,.9),(.62,.9),(.62,-.6)],PIB,n);B.bloc(sols(x,y,0),-.9,.9,-.9,.9,2.2,22.8,"xXyY");B.tube([(-9,3.2,5.2),(x+.8,3.2,5.2)],.35,PEI,10,FA.T_ACIER)
    if B.pres: [B.boite(R((x,y-1.13+h*.0145,h),(1,0,0),(0,0,1)),-.2,.2,-.02,.02,.0,.14,PEI,"xXyYzZ",VB) for h in np.arange(3.,21.8,.42)]
    ens(B,mural(-2.4,-6.56,5.0,0),'centrale',0,0,4.2,VB,.1)
def entree(B,P):
    """the great porch of the heart: stone columns, stone rail, the name of the hospital, the red cross"""
    st=S_BL;r,L=repere(P[0],P[1]);_bo(B,r,.6,L-.6,3.3,3.72,0,4.5,PIB,'xXyYZ');_bo(B,r,.45,L-.45,3.72,3.86,0,4.66,PIB,'xXyYZ');B.bloc(r,.6,L-.6,3.3,3.86,0,4.6,"xXyYzZ")
    for u in(1.15,3.7,L-3.7,L-1.15):
        v=r.p(u,0,4.1);B.tour((v[0],v[1],-.6),[(.3,0),(.3,1.0),(.23,1.06),(.2,3.5),(.3,3.6),(.3,3.92)],PIB,12);B.bloc(r,u-.22,u+.22,-.5,3.3,3.88,4.32,"xXzZ")
    [FA.balustrade(B,r.a(0,0,4.3),a,b,3.86,.9,pas=.3) for a,b in((.7,2.3),(L-2.3,L-.7))];_bo(B,r,2.3,L-2.3,3.86,5.5,4.1,4.4,S_BL['mur'],'xXyYzZ');_bo(B,r,2.2,L-2.2,5.5,5.66,4.02,4.48,PIB,'xXyYzZ');ens(B,r.a(L/2,4.68,4.4),'hopital',0,0,7.6,VB,.1);croix(B,r,L/2,15.7,2.2)
    if B.pres: [(B.tube([r.p(u,3.3,2.2),r.p(u,2.95,2.2)],.016,PEI,5,FA.T_NOIR),B.tour(tuple(r.p(u,2.5,2.2)),[(0,0),(.13,0),(.19,.34),(.06,.44),(0,.44)],'ind_lampe',6),B.lampes.append((*r.p(u,2.4,2.2),(1.8,1.35,.8),9.,False))) for u in(3.,L/2,L-3.)]
def tour_h(B,P,z):
    """the edge of the roof of the heart: stone rail and three gables"""
    st=S_BL;s={i:[(0,99)] if i==3 else [] for i in range(6)}
    for i in(0,2,4): s[i]=[(3.1,9.9)]
    bords(B,P,z,st,s,True)
    for i in(0,2,4): fronton(B,repere(P[i],P[(i+1)%6])[0],3.1,9.9,z+.06,2.7,st,1.5,.7,'i_coeur' if 0 else None);r=repere(P[i],P[(i+1)%6])[0];FA.vitre(B,r,6.,7.,z+1.,z+2.35,.02,(i+3,3));B.loin or [_bo(B,r,*q,-.01,.07,PIB) for q in((5.85,6.,z+.95,z+2.4),(7.,7.15,z+.95,z+2.4),(5.8,7.2,z+2.35,z+2.55),(5.75,7.25,z+.84,z+1.))]
def parking2(B):
    parking(B);P=[tuple(p) for p in BAT['parking']['P']];z=6.
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):      # des piliers de brique a chapeau de pierre, un sur trois panneaux
        r,L=repere(p,q)
        for u in([.32,L-.32] if i in(1,3) else np.linspace(.32,L-.32,6)): _bo(B,r,u-.36,u+.36,-.6,z+1.12,.0,.24,PIR,'xXZ');_bo(B,r,u-.44,u+.44,z+1.12,z+1.3,-.3,.32,PIB,'xXyYzZ');B.loin or _bo(B,r,u-.42,u+.42,-.6,.62,0,.3,PIB,'xXYZ');B.bloc(r,u-.36,u+.36,-.6,z+1.2,0,.24)
        B.loin or [_bo(B,r,-.1,L+.1,h_-.30,h_+.02,.05,.13,PIB,'xXyYZ') for h_ in(3.,6.)]
    halle(B,-4.6,18.7,-12.3,-4.6,z,z+3.1,2.,3.5,5,2,.5);T=(-18.6,-15.4,-12.1,-7.65);a,b_,c,d=T;bx(B,SOL,a-.42,b_+.52,c-.42,d+.42,z+2.6,z+2.76,PIB,'xXyYzZ',0,True);toit_p(B,RC(a-.1,b_+.2,c-.1,d+.1),z+2.72,2.,1.6,st=S_RO,bord=.34)
def ecrit(P,f): import batir as b;P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN})
