# neuf_pr.py (29 dec.) : facades, pignons et toits du port avec le kit du chef (batir). Trois couleurs : brique, pierre creme, bleu passe. Execute par bat_pr.py (ne pas lancer seul).
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA
PIB,PIR,_tri,_bo,ARD,PEI=FA.PIERRE,FA.ROUGE_B,FA._tri,FA._bo,FA.ARD,FA.PEINT;ENT,SAU,BLU,PLF='ind_im_enduit','ind_im_sauge','ind_im_bleu','ind_im_plafond'
VB,RB,CB,WB=FA.T_BLEU,FA.T_ROUGE,FA.T_CREME,FA.T_BLANC;TOLE='ind_tole';TOI=[ARD,0];EPN=.26;SF='ind_pr_horloge';CUR=['']
[COTE.setdefault(m,2.5) for m in(ENT,SAU,BLU,PLF)];COTE.setdefault(ARD,1.);COTE[SF]=1.;MATV[SF]=dict(couleur='pr_horloge_col.webp',rugosite=.7,metal=0.,verre=False);base.SANS=tuple(base.SANS)+(SF,)
sols=lambda x,y,z,a=0:(lambda c,s:R((x,y,z),(c,s,0),(-s,c,0)))(math.cos(math.radians(a)),math.sin(math.radians(a)))
_co=base.couleurs;PROPRE={PIB:(.45,.3),PIR:(.4,.25),BLU:(.45,.35)}      # moins de coulures noires sur les murs clairs
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*(.7 if q[1]==PIR else .85)
    return K,C
base.couleurs=_coul
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital/donnees/neuf_sf.py',encoding='utf8').read()      # les formes deja faites pour l'hopital
for _k in('fen2','fronton','toit_p','chem','lanterneau','bords','jupe','porche'):
    _d='def '+_k+_t.split('\ndef '+_k)[1].split('\ndef ')[0].split('\n#')[0];exec(_d.replace('ARD,0','TOI[0],TOI[1]').replace('-EP-','-EPN-').replace('-EP+','-EPN+').replace('st=S_BL','st=None').replace("st['mur'])",("st['mur'])")))
_s=lambda k,**o:{**FA.STYLES[k],'bandeau':(),**o}
S_DO=_s('rouge',bois=VB,linteau='arc',carreaux=2,corniche=PIB,chaine=True);S_BR=_s('rouge',bois=WB,linteau='cle',carreaux=2,corniche=PIB,chaine=True);S_PI=_s('pierre',bois=VB,linteau='cle',carreaux=2,corniche=PIB,chaine=True);S_PA=_s('pierre',bois=VB,linteau='arc',carreaux=2,corniche=PIB,chaine=True);S_VI=_s('pierre',bois=VB,linteau='plat',carreaux=1,corniche=PIB,chaine=True);S_BU=_s('pierre',mur=BLU,bois=WB,linteau='chapeau',carreaux=2,corniche=PIB,chaine=True)
# par batiment, par etage : style, dedans, fenetre (allege, hauteur, largeur, pas), porte en arcade
STY=dict(hangar=[(S_DO,ENT)],criee=[(S_PA,ENT,(1.05,1.75,1.12,2.8),1),(S_BR,SAU,(.8,2.1,1.12,2.33),0)],capi=[(S_PI,ENT,(.85,1.7,1.1,2.33),0),(S_BR,SAU,(.8,1.75,1.1,2.33),0),(S_VI,BLU,(.7,1.95,1.14,1.5),0)],filets=[(S_DO,ENT,(.9,1.75,1.12,2.7),0),(S_BU,SAU,(.8,1.8,1.12,2.7),0)],douane=[(S_PI,BLU,(.85,1.65,1.1,2.4),0)])
def horloge(B,r,x,y,d,z=.03):
    """a round clock in a stone ring"""
    n=20 if B.pres else 10;W=[2*math.pi*i/n for i in range(n)];h=d/2;ci=lambda k,zz:[(x+k*h*math.cos(w),y+k*h*math.sin(w),zz) for w in W];O_,I,J=ci(1.16,z+.09),ci(.97,z+.09),ci(1.16,0);uv=np.array([(.5+.49*math.cos(w),.5-.49*math.sin(w)) for w in W])
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O_[i],O_[j],I[j]],PIB);B.face(r,[O_[i],J[i],J[j],O_[j]],PIB)
    P=ci(.98,z+.06)
    for i in range(1,n-1): B.face(r,[P[0],P[i],P[i+1]],SF,0,uv=uv[[0,i,i+1]])
def oculus(B,r,x,y,d,num=0,t=VB):
    n=16 if B.pres else 8;W=[2*math.pi*(i+.5)/n for i in range(n)];h=d/2;ci=lambda k,zz:[(x+k*h*math.cos(w),y+k*h*math.sin(w),zz) for w in W];O_,I,J=ci(1.3,.10),ci(1.,.10),ci(1.3,-.02);P=ci(1.02,.03);u=lambda q:(num+.5+(q[0]-x)/4,3.45+(q[1]-y)/3.4)
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O_[i],O_[j],I[j]],PIB);B.face(r,[O_[i],J[i],J[j],O_[j]],PIB)
    for i in range(1,n-1): B.face(r,[P[0],P[i],P[i+1]],FA.PIECE,0,uv=np.array([u(P[0]),u(P[i]),u(P[i+1])]))
    B.loin or [_bo(B,r,*q,.03,.07,PEI,'xXyYZ',t) for q in((x-h,x+h,y-.03,y+.03),(x-.03,x+.03,y-h,y+h))]
def arcade(B,r,o,y1,t=VB):
    """over a wide door: a flat stone arch and its fan of glass"""
    if B.loin: return
    x=(o[0]+o[1])/2;a=(o[1]-o[0])/2;h=y1-o[3];n=13 if B.pres else 7;W=[math.pi*i/n for i in range(n+1)];E=lambda k,e,w,zz:(x-(a+e)*math.cos(w),o[3]+(h-.30+e)*math.sin(w),zz);u=lambda q:(q[0]/4,1.3+(q[1]-o[3])/3.2)
    for i in range(n):
        v,w=W[i],W[i+1];d=.13 if i%2 else .10;A,C,D_,F_o=E(0,0,v,d),E(0,.30,v,d),E(0,.30,w,d),E(0,0,w,d);B.face(r,[A,F_o,D_,C][::-1],PIB);B.face(r,[C,D_,E(0,.30,w,-.02),E(0,.30,v,-.02)][::-1],PIB);B.face(r,[A,F_o,E(0,0,w,0),E(0,0,v,0)],PIB)
        T_=[(x,o[3],.02),E(0,0,w,.02),E(0,0,v,.02)];B.face(r,T_,FA.PIECE,0,uv=np.array([u(q) for q in T_]))
    B.pres and [B.barre(r.p(x,o[3],.05),r.p(*E(0,-.02,math.pi*k/6,.05)),r.z,.045,.05,PEI,t,False) for k in range(1,6)];_bo(B,r,o[0]-.02,o[1]+.02,o[3]-.02,o[3]+.12,-.1,.09,PEI,'xXyYZ',t);_bo(B,r,x-.17,x+.17,y1-.36,y1+.12,.02,.2,PIB,'xXyYZ')
def porte(B,r,o,st,y1,arc,g=0):
    """stone round a door; wide: an arch or a lamp; narrow: a small slate roof on two brackets, and a lantern"""
    if B.loin: return
    z=o[2];w=o[1]-o[0];p=st['pierre'];h=.26 if w<2.6 else .34;l=o[3]
    [_bo(B,r,a,b,z-.05,l,-.02,.09,p) for a,b in((o[0]-h,o[0]),(o[1],o[1]+h))];B.pres and [_bo(B,r,a,b,z-.05,z+.5,-.02,.13,p) for a,b in((o[0]-h-.04,o[0]),(o[1],o[1]+h+.04))]
    if arc and w>2.4: arcade(B,r,o,y1);return
    _bo(B,r,o[0]-h-.06,o[1]+h+.06,l,l+.32,-.02,.11,p);_bo(B,r,o[0]-h-.16,o[1]+h+.16,l+.32,l+.42,-.02,.24,p);x=(o[0]+o[1])/2
    if w>2.4: B.pres and [FA.lanterne_mur(B,r,u,l-.35) for u in(o[0]-h-.32,o[1]+h+.32)];return
    if l+1.05<y1+.3 and z<1.:
        y=l+.44;a,b=o[0]-.55,o[1]+.55;A=r.p;_tri(B,[A(a,y,1.1),A(b,y,1.1),A(b-.25,y+.55,0),A(a+.25,y+.55,0)],ARD,0,r.z*.5+np.array([0,0,1.]));_bo(B,r,a,b,y-.12,y+.02,0,1.1,PEI,'xXyZ',VB);[_tri(B,[A(u,y,1.1),A(v,y+.55,0),A(u,y,0)],ARD,0,r.x*s+np.array([0,0,.3])) for u,v,s in((a,a+.25,-1),(b,b-.25,1))]
        B.pres and [B.barre(A(u,y-.8,.08),A(u,y-.12,.9),r.x,.07,.09,PEI,VB,False) for u in(a+.1,b-.1)]
    B.pres and FA.lanterne_mur(B,r,o[1]+.62,z+1.95)
def fac2(B,p,q,z0,zt,z2,st,mi,D,rows,g=0,pied=False,haut=True,arc=0,ep=EPN,pil=(),sans=(),cor=True):
    """one front: doors kept (D: x0,x1,z0,z1 along the wall), windows of human size on a regular beat, stone base, corners, cornice. rows: (sill, height, width, step)"""
    r,L=repere(p,q);H=[];P_=st['pierre']
    for b0,ha,la,pas in rows:
        n=max(1,round((L-.7)/pas));w=L/n
        for j in range(n):
            x=(j+.5)*w;h=(x-la/2,x+la/2,b0,b0+ha)
            if any(h[0]<o[1]+.42 and h[1]>o[0]-.42 and o[3]>b0-.75 and o[2]<b0+ha+.3 for o in D) or any(h[0]<b and h[1]>a for a,b in sans) or h[0]<.55 or h[1]>L-.55 or any(h[0]<u+.42 and h[1]>u-.42 for u in pil): continue
            H.append((*h,j))
    if B.loin:
        B.nappe(r,0,L,z0-(1.1 if pied else 0),z2,st['mur'],0)
        for h in H: FA.vitre(B,r,*h[:4],.02,(h[4]+g*3,int(z0/3)+1))
        for o in D: B.face(r,[(o[0],o[2],.02),(o[1],o[2],.02),(o[1],o[3],.02),(o[0],o[3],.02)],PEI,VB)
        haut and cor and FA.corniche(B,r,L,z2-.55,st['corniche'],h=.62);return r
    T=sorted([h[:4] for h in H]+list(D));mur(B,p,q,z0,zt,ep,st['mur'],mi,0,0,trous=T);z2-zt>.03 and FA.bandeau(B,r,L,zt-.01,dict(st),h=z2-zt+.03,s=.07)
    if pied:
        _bo(B,r,-.05,L+.05,z0-1.1,z0-.02,-.05,.05,P_,'xXYZ');B.bloc(r,0,L,z0-1.1,z0,-ep,.05);x0=0.
        for o in sorted(o for o in D if o[2]<z0+.3)+[(L,L)]:
            u=o[0]-(.3 if o[0]<L else 0);a,b=x0-(.05 if x0==0 else 0),u+(.05 if o[0]==L else 0);u-x0>.1 and (_bo(B,r,a,b,z0-.02,z0+.62,-.02,.055,P_,'xXZ'),_bo(B,r,a,b,z0+.62,z0+.70,-.02,.09,P_));x0=o[1]+.3
    if st['chaine'] and L>3.4: [FA.chaine(B,r,x,s,z0+(.70 if pied else .02),zt-.02,P_) for x,s in((0.,1),(L,-1))]
    for h in H: G=h[4]*3+g*5+int(h[2]);fen2(B,r,h[:4],st,(G,int(z0/3)+1),ouv=G%4==0,ep=.17)
    for o in D: porte(B,r,o,st,zt if arc else z2,arc,g)
    for u in pil: _bo(B,r,u-.32,u+.32,z0-.9,zt-.1,-.02,.17,st['mur'],'xXYZ');_bo(B,r,u-.37,u+.37,z0-.9,z0+.75,-.02,.22,P_,'xXYZ');_bo(B,r,u-.40,u+.40,zt-.34,zt-.08,-.02,.25,P_,'xXyYZ')
    if haut and cor: FA.corniche(B,r,L,z2-.55,st['corniche'],h=.62,pas=1.);L>6 and not pil and FA.descente(B,r,.34,z0,z2-.5,VB)
    if pied and L>7 and B.pres:      # un boitier et une grille, la ou le mur est plein
        n=max(1,round((L-.7)/rows[0][3]));w=L/n;ok=[j*w for j in range(1,n) if all(j*w+.6<o[0] or j*w-.6>o[1] for o in D) and all(abs(j*w-u)>.9 for u in pil)]
        ok and FA.coffret(B,r,ok[-1],z0+1.05,haut=zt-.25);len(ok)>2 and FA.grille(B,r,ok[0],z0+.95,.5,.4)
    return r
_murs4=murs4
def murs4(B,X0,X1,Y0,Y1,z0,z1,T,me,mi=None,ep=.2,te=0,ti=0,**k):
    n=CUR[0]
    if n not in STY or n=='hangar' or X1-X0<6: return _murs4(B,X0,X1,Y0,Y1,z0,z1,T,me,mi,ep,te,ti,**k)
    Z=BATZ[n];e=min(range(len(Z)-1),key=lambda i:abs(Z[i]-z0));st,di,(b0,ha,la,pas),arc=STY[n][e];out={};haut=e==len(Z)-2
    for i,(c,p,q) in enumerate((("s",(X0,Y0),(X1,Y0)),("e",(X1,Y0),(X1,Y1)),("n",(X1,Y1),(X0,Y1)),("w",(X0,Y1),(X0,Y0)))):
        cv=dict(s=lambda a:a-X0,e=lambda a:a-Y0,n=lambda a:X1-a,w=lambda a:Y1-a)[c];D=[(*sorted((cv(o[0]),cv(o[1]))),o[2],o[3]) for o in T.get(c,[]) if o[2]<=z0+.4]
        out[c]=fac2(B,p,q,z0,z1,z1+.1,st,di,D,[(z0+b0,min(ha,z1-z0-b0-(.62 if haut else .38)),la,pas)],i+e*3,e==0,haut,arc,cor=(n!='douane'))
    return out
BATZ=dict(criee=[.15,4.2,8.],capi=[.15,3.45,6.75,10.05],filets=[.15,3.75,7.35],douane=[.15,3.4])
def murs_docks(B,X,Y,z0,he,T):
    """the docks: brick, pilasters every six metres, two rows of round-headed windows"""
    out={}
    for i,(c,p,q) in enumerate((("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y)))):
        D=[o for o in T[c] if o[2]<z0+.3 or abs(o[2]-4.3)<.06];L=2*X if c in'sn' else 2*Y;out[c]=fac2(B,p,q,z0,he,he+.4,S_DO,ENT,D,[(1.25,1.95,1.2,2.4 if c in'sn' else 2.62),(5.3,1.95,1.2,2.4 if c in'sn' else 2.62)],i,True,True,0,.3,(.34,12.,24.,L-.34) if c in'sn' else (.34,L-.34),(),c in'ew');FA.bandeau(B,out[c],L,4.72,S_DO,h=.22,s=.08)
    return out
def pignon_d(B,r,x0,x1,y,h,st,ep=.4,quoi='oculus',num=0):
    """a cut gable: shoulders, slopes and a round head, in brick with stone caps on both sides"""
    c=(x0+x1)/2;a=(x1-x0)/2;k=a/6.;f=h/4.1;G=[(-6,0),(-6,1.0),(-4.9,1.0),(-4.9,1.55),(-2.7,2.65),(-2.7,3.1),(-1.8,3.1)]+[(-1.8*math.cos(w),3.1+1.0*math.sin(w)) for w in(.5,.95,1.3)]+[(0,4.1)];G=[(u*k,v*f) for u,v in G];P=[(c+u,y+v) for u,v in G]+[(c-u,y+v) for u,v in G[-2::-1]];m=st['mur']
    for (a0,b0),(a1,b1) in zip(P,P[1:]):
        if a1-a0>.01:
            for z,rv in((0,0),(-ep,1)): B.face(r,[(a0,y,z),(a1,y,z),(a1,b1,z),(a0,b0,z)][::-1 if rv else 1],m)
            B.bute([r.p(a0,y,-ep/2),r.p(a1,y,-ep/2),r.p(a1,b1,-ep/2),r.p(a0,b0,-ep/2)])
        elif abs(b1-b0)>.01: u=a0;_bo(B,r,u,u+.001,min(b0,b1),max(b0,b1),-ep,0,m,'x' if b1>b0 else 'X')
        if B.loin: continue
        if abs(b1-b0)<.01: _bo(B,r,a0-.1,a1+.1,b0,b0+.15,-ep-.08,.11,PIB,'xXyYzZ')
        elif a1-a0>.01: B.barre(r.p(a0,b0+.04,-ep/2),r.p(a1,b1+.04,-ep/2),r.z,ep+.2,.17,PIB,0,False)
    if B.loin: return
    _bo(B,r,x0,x1,y-.08,y+.14,-.02,.12,PIB,'xXyYZ');[B.tour(tuple(r.p(c+s*a*.905,y+1.0*f+.13,-ep/2)),[(.2,0),(.2,.12),(.09,.2),(.23,.42),(.2,.6),(0,.75)],PIB,10) for s in(-1,1)]
    oculus(B,r,c,y+h*.5,1.25,num) if quoi=='oculus' else horloge(B,r,c,y+h*.5,1.7)
def pan2(B,x0,x1,y0,y1,z,h,m=TOLE,t=VB,o=.35,bouts=(0,0),st=None,dessous=None,verres=(),rive=CB,goutt=True):
    """two slopes, the ridge along x; verres: (from, to) of the glass strips along x"""
    c=(y0+y1)/2;a=(y1-y0)/2;k=h/a;e=np.array([0,0,1.])
    for s in(-1,1):
        ye=c+s*(a+o);ze=z-o*k;Q=lambda u,v,d=0.:[(u,ye,ze+d),(v,ye,ze+d),(v,c,z+h+d),(u,c,z+h+d)];n=(0,s*k,1.);_tri(B,Q(x0-o*bouts[0]*0,x1),m,t,n);B.bute([np.array(q,float) for q in Q(x0,x1)])
        dessous and _tri(B,Q(x0,x1,-.10),dessous,0,(0,-s*k,-1.))
        for u,v in verres:
            q=lambda f:(c+s*(a+o)*(1-f),ze+(z+h-ze)*f);A,C=q(.22),q(.78);_tri(B,[(u,A[0],A[1]+.05),(v,A[0],A[1]+.05),(v,C[0],C[1]+.05),(u,C[0],C[1]+.05)],FA.PIECE if not dessous else VE,0,n)
            if B.pres: [B.barre(np.array((w,A[0],A[1]+.06)),np.array((w,C[0],C[1]+.06)),(1,0,0),.06,.07,PEI,WB,False) for w in np.linspace(u,v,max(2,round((v-u)/.9)+1))];[B.barre(np.array((u-.03,g[0],g[1]+.06)),np.array((v+.03,g[0],g[1]+.06)),(0,0,1),.07,.08,PEI,WB,False) for g in(A,q(.5),C)]
        if not B.loin:
            goutt and B.tube([V3(x0,ye+s*.06,ze-.02),V3(x1,ye+s*.06,ze-.02)],.09,PEI,6,VB)
            [B.barre(np.array((u,ye,ze+.02)),np.array((u,c,z+h+.02)),(1,0,0),.12,.2,PEI,rive,False) for u,b in((x0,bouts[0]),(x1,bouts[1])) if b]
    B.loin or B.barre(np.array((x0,c,z+h+.05)),np.array((x1,c,z+h+.05)),(0,0,1),.34,.12,PEI,FA.T_ACIER,False)
def toit_docks(B,X,Y,hr):
    """three naves of blue tin side by side, cut gables on the quay and behind; the back stays a terrace, the outside stairs lead there"""
    yb=4.6;TOI[:]=[TOLE,VB]
    for i,c in enumerate((-12.,0.,12.)):
        r,_=repere((c-6,-Y),(c+6,-Y));pignon_d(B,r,0,12.,hr,4.1 if i!=1 else 4.7,S_DO,.4,'oculus' if i!=1 else 'horloge',i*2);r,_=repere((c+6,yb),(c-6,yb));pignon_d(B,r,0,12.,hr,4.1,S_DO,.35,'oculus',i*2+9);B.loin or _bo(B,r,0,12,hr,hr+.5,-.02,.06,PIB,'xXYZ')
        def nef(K,i=i): pan2(K,-Y+.3,yb-.3,-6.,6.,hr+.12,2.55,TOLE,VB,.0 if 1 else .3,verres=((-7.6,-4.8),(-1.6,1.2)));lanterneau(K,-6.8,1.4,0.,hr+2.55,S_DO,1.3,.75)
        pose(B,nef,c,0,0,90)
    P=PL.rc(-X-.05,X+.05,yb,Y+.1);bords(B,P,hr,S_DO,{0:[(0,99)],2:[(X+11.5,X+14.7)]},False);chem(B,-15.4,2.6,hr+.3,3.6);chem(B,15.4,-6.,hr+.3,3.6);TOI[:]=[ARD,0]
def halle_verre(B,X,Y,zr):
    """the glass hall: one long nave of glass and blue iron over the upper gallery; the back stays a terrace"""
    y0,y1=-Y,3.2;c=(y0+y1)/2;a=(y1-y0)/2;h=3.3;z=zr+.1;n=12;XS=np.linspace(-X,X,n+1)
    for s in(-1,1):
        Q=[(-X,c+s*(a+.25),z-.12),(X,c+s*(a+.25),z-.12),(X,c+s*.8,z+h*.86),(-X,c+s*.8,z+h*.86)];_tri(B,Q,VE if not B.loin else FA.PIECE,0,(0,s*.6,1.));B.bute([np.array(q,float) for q in Q])
        if B.loin: continue
        q=lambda f:np.array([0,c+s*((a+.25)*(1-f)+.8*f),z-.12+(h*.86+.12)*f])
        for i,x in enumerate(np.linspace(-X,X,(2*n if B.pres else n)+1)): e=np.array([x,0,0]);gros=not B.pres or i%2==0;B.barre(q(0)+e,q(1)+e,(1,0,0),.10 if gros else .045,.16 if gros else .07,PEI,VB,False)
        for f in(0,.34,.67,1.): B.barre(q(f)+np.array([-X,0,0]),q(f)+np.array([X,0,0]),(0,0,1),.08,.10,PEI,VB,False)
        B.tube([V3(-X,c+s*(a+.36),z-.12),V3(X,c+s*(a+.36),z-.12)],.1,PEI,6,VB)
    _bo(B,SOL,-X,X,y1-.12,y1+.2,zr-.05,zr+.35,PIB,'xXyYzZ')
    TOI[:]=[TOLE,VB];lanterneau(B,-X+.6,X-.6,c,z+h*.86-.05,S_PI,1.75,.85);TOI[:]=[ARD,0]
    for g,(x,s) in enumerate(((X,1),(-X,-1))):      # les deux bouts vitres, en eventail
        r=R((x,c,0),(0,s,0),(0,0,1));B.face(r,[(-a-.1,z-.1,-.05),(a+.1,z-.1,-.05),(.8,z+h*.86,-.05),(-.8,z+h*.86,-.05)],VE if not B.loin else FA.PIECE);B.bute([r.p(-a,z-.1,0),r.p(a,z-.1,0),r.p(.8,z+h*.86,0),r.p(-.8,z+h*.86,0)])
        if B.loin: continue
        _bo(B,r,-a-.2,a+.2,z-.22,z+.06,-.16,.12,PIB,'xXyYzZ');[B.barre(r.p(u,z,0),r.p(u*.62,z+min(h*.86,(a-abs(u*.62))/(a-.8)*h*.86),0),r.z,.07,.08,PEI,VB,False) for u in np.linspace(-a*.86,a*.86,7)];[B.barre(r.p(-w,z+h*.86*f,0),r.p(w,z+h*.86*f,0),r.z,.07,.09,PEI,VB,False) for f in(.33,.66) for w in[a+.1-(a-.7)*f]];[B.barre(r.p(s_*(a+.2),z-.1,0),r.p(s_*.8,z+h*.87,0),r.z,.2,.16,PEI,WB,False) for s_ in(-1,1)]
    if not B.loin:
        for x in(-10.5,-7.2,-3.6,0.,3.6,7.2,10.5):      # les fermes de fer
            B.barre(V3(x,y0+.2,zr-.12),V3(x,y1,zr-.12),(0,0,1),.10,.16,PEI,VB,False);[B.barre(V3(x,c+s*a*.9,zr-.1),V3(x,c+s*.8,z+h*.8),(1,0,0),.08,.12,PEI,VB,False) for s in(-1,1)];B.pres and [B.barre(V3(x,c+u,zr-.1),V3(x,c+u*.98,z+h*.8*(1-abs(u)/a)+.35),(1,0,0),.05,.06,PEI,VB,False) for u in(-3.,-1.5,0.,1.5,3.)]
    r,_=repere((-X,-Y),(X,-Y));fronton(B,r,X-3.6,X+3.6,zr+.06,2.2,S_BR,1.5,1.25,None);B.loin or horloge(B,r,X,zr+2.0,1.75)
    P=PL.rc(-X-.05,X+.05,y1,Y+.1);bords(B,P,zr,S_BR,{0:[(0,99)],2:[(X-9.7,X-7.9)]},True)
def tour_capi(B,z,cx=3.75,cy=-1.75,w=1.75,h=5.4):
    """the clock tower, the landmark of the port: brick, stone corners, four clocks, a pointed slate roof"""
    Q=PL.rc(cx-w,cx+w,cy-w,cy+w);st=S_BR
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);B.nappe(r,0,L,z-.05,z+h,st['mur'],0);B.bloc(r,0,L,z-.05,z+h,-.3,0);FA.corniche(B,r,L,z+h-.55,PIB,h=.65,pas=.8);horloge(B,r,L/2,z+h-1.75,1.9)
        if B.loin: continue
        [FA.chaine(B,r,x,s,z+.6,z+h-.55,PIB) for x,s in((0.,1),(L,-1))];_bo(B,r,-.06,L+.06,z,z+.6,-.02,.07,PIB,'xXyYZ');_bo(B,r,-.05,L+.05,z+2.4,z+2.58,-.02,.09,PIB);FA.fenetre(B,r,(L/2-.45,L/2+.45,z+.95,z+2.1),st,(40+i,3))
    toit_p(B,Q,z+h+.06,1.1,.6,st=st,bord=.5);Q=PL.rc(cx-w+.62,cx+w-.62,cy-w+.62,cy+w-.62)
    for p,q in zip(Q,Q[1:]+Q[:1]): r,L=repere(p,q);B.nappe(r,0,L,z+h+1.1,z+h+2.3,PEI,WB);FA.vitre(B,r,.25,L-.25,z+h+1.35,z+h+2.1,.02,(9,2));B.loin or _bo(B,r,-.08,L+.08,z+h+2.22,z+h+2.38,-.02,.14,PEI,'xXyYZ',WB)
    toit_p(B,Q,z+h+2.3,3.6,w-.68,st=st,bord=.3);B.tour((cx,cy,z+h+5.85),[(.08,0),(.15,.18),(.04,.32),(.025,1.7),(0,1.75)],PEI,8,VB)
    B.loin or voile_b(B,(cx+.04,cy),(cx+1.6,cy),z+h+6.5,z+h+7.4,2,'ind_toile',False,.3,0,VB)
def toit_capi(B,X,Y,z):
    P=PL.rc(-X-.05,X+.05,-Y-.05,Y+.05);jupe(B,P,z,1.1,1.0,(2,3),S_BR);bords(B,P,z,S_BR,{0:[(0,99)],1:[(0,99)],2:[(X-5.75,X-3.95)]},True);chem(B,-5.9,-3.6,z,2.3)
    tour_capi(B,z)
def consoles(B,r,L,y,prof,pas=2.4):
    if B.pres: [(B.barre(r.p(u,y-.95,.05),r.p(u,y-.1,prof-.2),r.x,.10,.14,PEI,VB,False),_bo(B,r,u-.06,u+.06,y-.22,y-.06,0,prof-.1,PEI,'xXyZ',VB)) for u in np.arange(.4,L,pas)]
def toit_bar(B,X,Y,z):
    """steep slates with dormers over the front, a brick gable in the middle; the stairs still come out on the terrace behind"""
    y1=.8;Q=PL.rc(-X,X,-Y,y1);r,_=repere((-X,-Y),(X,-Y));k=3.1
    pan2(B,-X-.3,X+.3,-Y,y1,z+.12,k,ARD,0,.38,(1,1),dessous=None)
    for x,s in((X,1),(-X,-1)): rr=R((x,(-Y+y1)/2,0),(0,s,0),(0,0,1));a=(y1+Y)/2;B.face(rr,[(-a,z,0),(a,z,0),(a,z+.12,0),(0,z+k+.05,0),(-a,z+.12,0)],BLU);B.bute([rr.p(-a,z,0),rr.p(a,z,0),rr.p(0,z+k,0)]);oculus(B,rr,0,z+1.15,.95,int(x)%7,WB)
    fronton(B,r,X-2.7,X+.7,z+.06,1.6,S_BU,2.4,.9);FA.vitre(B,r,X-1.5,X-.5,z+.75,z+1.85,.02,(6,3));B.loin or [_bo(B,r,*q,-.01,.07,PIB) for q in((X-1.64,X-1.5,z+.7,z+1.9),(X-.5,X-.36,z+.7,z+1.9),(X-1.7,X-.3,z+1.85,z+2.03),(X-1.75,X-.25,z+.6,z+.75))]
    for x in(-7.,-4.4,3.4,6.6): FA.lucarne(B,(x,-Y),(0,-1),z+.62,st=S_BU,num=(int(x)%9,3),t=WB)
    chem(B,-8.2,-2.3,z+1.6,2.9);chem(B,8.2,-2.3,z+1.6,2.9);P=PL.rc(-X-.05,X+.05,y1,Y+.1);bords(B,P,z,S_BR,{0:[(0,99)],2:[(X-7.,X-5.2)]},False)
def toit_douane(B,X,Y,z):
    """cream stone: a hipped slate roof with dormers, a pediment over the door, stone columns along the front, a small terrace at the stairs"""
    Q=PL.rc(-1.75,X+.45,-Y-.95,Y);toit_p(B,Q,z+.02,3.3,2.3,{1:1,2:2},S_PI,4);r,_=repere((-X,-Y-1.4),(X,-Y-1.4));fronton(B,r,X-1.3,X+3.1,z+.04,1.5,S_PI,2.2,.75);B.loin or horloge(B,r,X+.9,z+1.3,1.05);chem(B,3.4,.2,z+2.6,1.9);chem(B,.2,.2,z+2.6,1.9)
    P=PL.rc(-X-.85,X+.85,-Y-1.35,Y+.35);bords(B,P,z,S_PI,{0:[(X-1.4,99)],1:[(0,99)],2:[(0,X+2.6),(X+3.2,X+5.05)]},True,.9)
    for u in(.25,2.6,4.95,7.55,9.75):
        v=r.p(u,0,-.2);B.tour((v[0],v[1],-.6),[(.24,0),(.24,.85),(.17,.92),(.15,3.35),(.24,3.45),(.24,3.75)],PIB,12);B.bloc(r,u-.17,u+.17,-.5,z-.2,-.37,-.03)
def toit_cale(B):
    """the great roof over the dock: riveted posts, lattice trusses, blue tin, glass strips, wooden gables with the name"""
    X=9.9;z=7.9;h=3.5;Yp=(-20.6,-10.6,-.8,8.4);a,b=-22.6,10.4
    for y in Yp:
        for s in(-1,1): b3(B,s*X-.21,s*X+.21,y-.21,y+.21,.1,z+.1,PEI,"xXyY",VB);B.loin or(b3(B,s*X-.42,s*X+.42,y-.42,y+.42,-.1,.95,PIB,"xXyYZ"),b3(B,s*X-.48,s*X+.48,y-.48,y+.48,.95,1.07,PIB,"xXyYzZ",0,False),[B.barre(V3(s*X,y+g*.15,z-1.7),V3(s*X,y+g*1.7,z-.1),(1,0,0),.12,.16,PEI,VB,False) for g in(-1,1) if a<y+g*1.7<b],B.barre(V3(s*(X-.15),y,z-1.9),V3(s*(X-2.),y,z-.35),(0,1,0),.12,.16,PEI,VB,False))
        if not B.loin:
            B.barre(V3(-X,y,z-.3),V3(X,y,z-.3),(0,0,1),.16,.2,PEI,VB,False)
            for s in(-1,1): B.barre(V3(s*X,y,z-.1),V3(0,y,z+h-.25),(0,1,0),.14,.2,PEI,VB,False);[(B.barre(V3(s*u,y,z-.3),V3(s*u,y,z-.2+h*(1-u/X)),(0,1,0),.08,.1,PEI,VB,False),B.pres and B.barre(V3(s*u,y,z-.3),V3(s*(u-2.4),y,z-.2+h*(1-(u-2.4)/X)),(0,1,0),.06,.08,PEI,VB,False)) for u in(2.5,5.,7.5)]
            B.barre(V3(0,y,z-.3),V3(0,y,z+h-.3),(0,1,0),.1,.12,PEI,VB,False)
    [b3(B,s*X-.13,s*X+.13,a,b,z-.12,z+.12,PEI,"xXyYzZ",VB,False) for s in(-1,1)]
    pose(B,lambda K:(pan2(K,a,b,-X,X,z+.1,h,TOLE,VB,.75,(1,1),dessous='ind_planches',verres=((-19.6,-16.6),(-9.6,-6.6),(.4,3.4),(6.,8.6))),lanterneau_t(K,a+3.,b-3.,z+h)),0,0,0,90)
    for y,s in((b-.15,1),(a+.15,-1)):      # les pignons : planches, cadre blanc, nom
        r=R((0,y,0),(-s,0,0),(0,0,1))
        for zz,rv in((.06,0),(-.06,1)): B.face(r,[(-X,z-.15,zz),(X,z-.15,zz),(X,z+.1,zz),(0,z+h+.05,zz),(-X,z+.1,zz)][::-1 if rv else 1],TOLE,CB)
        B.bute([r.p(-X,z-.1,0),r.p(X,z-.1,0),r.p(0,z+h,0)])
        if not B.loin: _bo(B,r,-X-.1,X+.1,z-.3,z-.05,-.14,.14,PEI,'xXyYzZ',VB);oculus(B,r,0,z+2.45,.9,3);enseigne(B,r.a(0,0,.08),'cale',0,z+1.0,5.4,.1);[FA.vitre(B,r,g*4.6-.75,g*4.6+.75,z+.35,z+1.25,.075,(g+3,2)) for g in(-1,1)];[_bo(B,r,g*4.6+u0,g*4.6+u1,z+v0,z+v1,.06,.12,PEI,'xXyYZ',WB) for g in(-1,1) for u0,u1,v0,v1 in((-.85,-.75,.25,1.35),(.75,.85,.25,1.35),(-.85,.85,.25,.35),(-.85,.85,1.25,1.35),(-.04,.04,.3,1.3))]
    if B.pres:
        for y in(-15.6,-5.8,3.8): B.tube([(0,y,z+h-.4),(0,y,z-.4)],.016,PEI,5,FA.T_NOIR);B.tour((0,y,z-.95),[(.42,0),(.4,.05),(.14,.3),(.08,.5),(0,.5)],PEI,12,VB);B.tour((0,y,z-1.),[(0,0),(.16,.02),(.14,.12)],'ind_lampe',8);B.lampes.append((0,y,z-1.4,(2.4,1.9,1.2),16.,False))
def lanterneau_t(K,x0,x1,z): TOI[:]=[TOLE,VB];lanterneau(K,x0,x1,0.,z-.1,S_DO,1.9,.8);TOI[:]=[ARD,0]
