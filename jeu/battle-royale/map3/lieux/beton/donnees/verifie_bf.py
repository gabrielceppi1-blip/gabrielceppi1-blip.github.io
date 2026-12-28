"""verifie_bf.py <dossier pret> [pose] : grille des collisions du chantier. « pose » : ajoute seul les abris et les ecrans qui manquent -> donnees/ajouts_bf.json, points de bots et coffres -> donnees/bots_bf.json
a lancer avec le python de Blender (numba), sans verrou"""
import sys,os,json,math,numpy as np
from numba import njit
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton/';sys.path.insert(0,D+'donnees')
import lieu_bf as LB,plan_bf as PB
from scipy import ndimage as nd
PRET=sys.argv[1].rstrip('/')+'/';POSE='pose' in sys.argv;C=json.load(open(PRET+'m2_carte.json'));G=json.load(open(PRET+'m2_jeu.json'));AV=D+'donnees/avant_bf.npz'
def ouvre_sol():
    H,S=LB.lis_sol(PRET+'m2_sol.bin.gz',C)
    if os.path.exists(AV):
        z=np.load(AV)
        if np.abs(H[LB.I0:LB.I1,LB.J0:LB.J1]-z['H1']).max()<.02: H[LB.I0:LB.I1,LB.J0:LB.J1]=z['H0'];S[:,LB.I0:LB.I1,LB.J0:LB.J1]=z['S0']
    return H,S
E=.25;U0,V0,Z0=-118.,-92.,-5.5;NU,NV,NZ=960,780,118
KITS={}
for f in(D+'pret/bf_kit',D+'../temoin/pret/tf_kit',*[D+'pret/'+n for n,*_ in LB.BATS]):
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read()
    for n,a in j['assets'].items(): KITS[n]=(a,b)
_M={}
def nuage(n):
    if n not in _M:
        if n not in KITS: x,y,z=np.meshgrid(np.arange(-2.1,2.11,.15),np.arange(-.9,.91,.15),np.arange(0,1.4,.2));_M[n]=np.stack([x.ravel(),y.ravel(),z.ravel()],1);return _M[n]
        a,b=KITS[n];c=a['col'];T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float) if c['n'] else np.zeros((0,3,3));O=[np.zeros((0,3))]
        for t in T:
            l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.17)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append(t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]))
        Q=np.concatenate(O);_M[n]=np.unique(np.round(Q/.08).astype('i4'),axis=0)*.08
    return _M[n]
def met(V,n,u,v,z,a):
    g=math.radians(a);c,s=math.cos(g),math.sin(g);Q=nuage(n);P=np.stack([Q[:,0]*c-Q[:,1]*s+u,Q[:,0]*s+Q[:,1]*c+v,Q[:,2]+z],1);I=np.floor((P-[U0,V0,Z0])/E).astype(int);w=((I>=0)&(I<[NU,NV,NZ])).all(1);V[tuple(I[w].T)]=True
@njit(cache=True)
def inonde(V,cor,si,sj,sk,HMAX):
    NU,NV,NZ=V.shape;vu=np.zeros((NU,NV,NZ),np.bool_);F=np.empty((12000000,3),np.int16);a=0;b=1;F[0]=(si,sj,sk);vu[si,sj,sk]=True
    while a<b:
        i,j,k=F[a];a+=1
        for d in range(4):
            x=i+(1,-1,0,0)[d];y=j+(0,0,1,-1)[d]
            if x<3 or y<3 or x>NU-4 or y>NV-4: continue
            q=min(k+2,NZ-9)
            while q>max(1,k-HMAX):
                if V[x,y,q-1] and not V[x,y,q]:
                    ok=True
                    for h in range(3,8):
                        if cor[x,y,q+h]: ok=False;break
                    if ok and not vu[x,y,q] and b<12000000: vu[x,y,q]=True;F[b]=(x,y,q);b+=1
                    break
                q-=1
    return vu
@njit(cache=True)
def vues(V,gz,ok,P,ndir,E,lim):
    """for each point: the longest line at eye height that sees another ground point farther than lim; and where these lines pass"""
    NU,NV,NZ=V.shape;n=len(P);best=np.zeros(n,np.float32);bd=np.zeros(n,np.int16);pas=np.zeros((NU//16+1,NV//16+1),np.float32);sens=np.zeros((NU//16+1,NV//16+1,2),np.float32)
    for q in range(n):
        i0,j0=P[q];e0=gz[i0,j0]+6.2
        for d in range(ndir):
            ca,sa=np.cos(2*np.pi*d/ndir),np.sin(2*np.pi*d/ndir);pen=-1e9;T=int(130/E);t=3;pb=0
            while t<T:
                x=int(i0+t*ca);y=int(j0+t*sa)
                if x<1 or y<1 or x>=NU-1 or y>=NV-1: break
                if t*E>lim and ok[x,y] and t%6==0:
                    e1=gz[x,y]+5.2;libre=True
                    for s in range(3,t-2):
                        X=int(i0+s*ca);Y=int(j0+s*sa);z=int(e0+(e1-e0)*s/t)
                        if z<gz[X,Y] or z>=NZ or V[X,Y,max(0,z)]: libre=False;break
                    if libre: pb=t
                t+=1
            if pb and pb*E>best[q]: best[q]=pb*E;bd[q]=d
            if pb:
                for s in range(int(pb*.2),int(pb*.8),12): X=int(i0+s*ca)//16;Y=int(j0+s*sa)//16;pas[X,Y]+=1;sens[X,Y,0]+=np.cos(4*np.pi*d/ndir);sens[X,Y,1]+=np.sin(4*np.pi*d/ndir)
    return best,bd,pas,sens
MODU=[[('bf_mur_dalle',-2.),('bf_mur_dalle',2.05)],[('tf_conteneur_creme',0.)],[('bf_tole',-2.),('bf_tole',2.05)],[('bf_buses_pile',-1.6),('bf_banche_seule',2.6)],[('bf_mur_coule',-1.8),('bf_banche_seule',2.6)],[('tf_conteneur_vert_ouvert',0.)],[('bf_mur_dalle_casse',-2.),('bf_mur_dalle',2.05)],[('bf_banche',-1.6),('bf_banche_seule',2.4)],[('tf_conteneur_bleu_traversant',0.)],[('bf_cabine_verte',0.)],[('bf_tole',-2.),('bf_mur_dalle_nom',2.05)],[('tf_conteneur_orange_ouvert',0.)]]
@njit(cache=True)
def lignes(V,gz,ok,P,ndir,E,lim,g):
    """every line of fire longer than lim: start, direction, reach"""
    NU,NV,NZ=V.shape;out=[(0.,0.,0.,0.,0.,0.)];np.random.seed(g+1)
    for q in range(len(P)):
        i0,j0=P[q];e0=gz[i0,j0]+6.2;ph=np.random.random()
        for d in range(ndir):
            ca,sa=np.cos(2*np.pi*(d+ph)/ndir),np.sin(2*np.pi*(d+ph)/ndir);T=int(125/E);pb=0;e=0.;t=int(lim/E)+1
            while t<T:
                x=int(i0+t*ca);y=int(j0+t*sa)
                if x<1 or y<1 or x>=NU-1 or y>=NV-1: break
                if ok[x,y]:
                    e1=gz[x,y]+5.2;libre=True
                    for s in range(3,t-2):
                        X=int(i0+s*ca);Y=int(j0+s*sa);z=int(e0+(e1-e0)*s/t)
                        if z<gz[X,Y] or z>=NZ or V[X,Y,max(0,z)]: libre=False;break
                    if libre: pb=t;e=e1
                t+=14
            if pb: out.append((float(i0),float(j0),ca,sa,float(pb),e))
    return np.array(out[1:]) if len(out)>1 else np.zeros((0,6))
@njit(cache=True)
def croise(L,ci,cj,ca,sa,hw,gz,E):
    """does a screen of half width hw (cells) at ci,cj cut this line in its first 44 m"""
    k=L[2]*sa-L[3]*ca
    if abs(k)<.12: return False
    dx,dy=ci-L[0],cj-L[1];t=(dx*sa-dy*ca)/k;w=(dx*L[3]-dy*L[2])/k
    if t<6 or t>min(44/E,L[4]-6) or abs(w)>hw: return False
    z=(gz[int(L[0]),int(L[1])]+6.2)*(1-t/L[4])+L[5]*t/L[4];return z<gz[ci,cj]+9.4
@njit(cache=True)
def notes(LI,viv,GX,gz,oc,E,sauf):
    n=np.zeros((len(GX),8),np.int32);I=np.nonzero(viv)[0]
    for g in range(len(GX)):
        i,j=GX[g]
        if oc[i,j]: continue
        for o in range(8):
            ca,sa=np.cos(o*np.pi/8),np.sin(o*np.pi/8);f=True
            for s in range(-12,13,3):
                x,y=int(i+s*ca),int(j+s*sa)
                if x<0 or y<0 or x>=oc.shape[0] or y>=oc.shape[1] or oc[x,y]: f=False;break
            if not f: continue
            c=0
            for q in I:
                if abs(LI[q,0]-i)<180 and croise(LI[q],i,j,ca,sa,12.5,gz,E): c+=1
            n[g,o]=c
    return n
@njit(cache=True)
def coupe(LI,viv,i,j,ca,sa,hw,gz,E):
    for q in range(len(LI)):
        if viv[q] and croise(LI[q],i,j,ca,sa,hw,gz,E): viv[q]=False
def etat(inst,H,G):
    uu=U0+(np.arange(NU)+.5)*E;vv=V0+(np.arange(NV)+.5)*E;u,v=np.meshgrid(uu,vv,indexing='ij');x,y=PB.W(u,v);h=nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1)-ZL;gz=np.clip(np.floor((h-Z0)/E).astype(int),1,NZ-9);V=np.zeros((NU,NV,NZ),bool)
    for q in LB.BATS+inst: met(V,q[0],q[1],q[2],q[3] if q[3] is not None else LB.base(q[0],q[1],q[2],q[4],lambda a,b:sol(a,b,H)),q[4])
    return u,v,x,y,h,gz,V
def sol(u,v,H): x,y=PB.W(u,v);return float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0])-ZL
if __name__=='__main__':
    H,S=ouvre_sol();ZL=LB.refait(H,S,G);co=LB.contour(G);fa=D+'donnees/ajouts_bf.json';dr_=lambda u,v:LB.droutes(G,*PB.W(np.array(u,float),np.array(v,float)));print('altitude du z local 0 : %.2f'%ZL)
    pb=lambda u,v,m:all(math.hypot(u-b[1],v-b[2])>b[5]+m if 'ronde' in b[0] else (lambda g:max(abs((u-b[1])*math.cos(g)+(v-b[2])*math.sin(g))-b[5],abs(-(u-b[1])*math.sin(g)+(v-b[2])*math.cos(g))-b[6])>m)(math.radians(b[4])) for b in PB.BAT)
    hand=LB.I;libre=lambda u,v,m=2.6:pb(u,v,2.4) and all(math.hypot(u-q[1],v-q[2])>m+(1.6 if q[0] in('bf_grue_mobile','bf_pelle','bf_toupie') else 0) for q in hand if q[3] is None);dans=lambda u,v:bool(LB.dedans(co,np.array(u),np.array(v)))
    garde=[q for q in hand if q[3] is not None or dans(q[1],q[2]) and dr_(q[1],q[2])>5.2];print('objets poses a la main',len(garde),'| ecartes (hors du lieu ou sur la route)',[(q[0],round(q[1]),round(q[2])) for q in hand if q not in garde])
    hand=garde;clo=[q for q in LB.clotures(G,co,garde,KITS) if q[0]];print('palissades et ecrans',len(clo));nu=0
    for q in clo:        # les cales du cote le plus plat ; au bord d'un vide, un panneau sans cales
        if not q[0].startswith(('bf_palis','bf_mur_l')): continue
        z0=LB.base(q[0],q[1],q[2],q[4],lambda a,b:sol(a,b,H));c,s=math.cos(math.radians(q[4])),math.sin(math.radians(q[4]));e=[max(abs(sol(q[1]+x*c-y*s,q[2]+x*s+y*c,H)-z0) for x in(-1.2,1.2) for y in(1.05*k,1.45*k)) for k in(1,-1)]
        if e[1]+.15<e[0]: q[4]=round(q[4]+180,1);e=e[::-1]
        if e[0]>.45: q[0]='bf_palis_vert_nu' if 'vert' in q[0] else 'bf_palis_nu';nu+=1
    clo=[q for q in clo if min(math.hypot(q[1]+94,q[2]-57),math.hypot(q[1]+88,q[2]+27))>1.6]      # deux panneaux au-dessus du vide
    print('panneaux sans cales',nu);inst=garde+clo;aj=[] if POSE or not os.path.exists(fa) else json.load(open(fa));inst=inst+aj
    u,v,x,y,h,gz,V=etat(inst,H,G);D_=LB.dedans(co,u,v);dr=LB.droutes(G,x,y);zz=np.arange(NZ)[None,None];terre=zz<gz[...,None];rng=np.random.default_rng(5);SOLi=np.arange(NU)[:,None],np.arange(NV)[None]
    couv=lambda V:(V[SOLi[0],SOLi[1],gz+3]|V[SOLi[0],SOLi[1],gz+4])
    BATm=~np.array(LB.nd.map_coordinates(LB.empreinte().astype(float),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)>1.2)
    # une butte est un abri : la terre monte d'un metre en moins de 3 m
    ta=nd.maximum_filter(h[::4,::4],7)-h[::4,::4]>1.1;ta=np.kron(ta,np.ones((4,4),bool))
    PETIT=['bf_gravats','bf_tas_terre','bf_gravats2','bf_dalles','bf_tas_sable','bf_buse']      # de vrais tas, rien de petit
    HAUT=['bf_buses_pile','bf_mur_coule','tf_conteneur_creme','bf_banche','bf_mur_dalle_casse','bf_cabine_verte','bf_tole','tf_conteneur_vert_ouvert','bf_mur_dalle','bf_buse','bf_banche','tf_conteneur_bleu_traversant','bf_mur_dalle','bf_cabine','bf_tole_trou','tf_conteneur_orange_ouvert']
    f4=h[::4,::4];rl=lambda k:np.kron(nd.maximum_filter(f4,k)-nd.minimum_filter(f4,k),np.ones((4,4)));R3,R15=rl(7),rl(3)
    def ajoute(n,a,b,t): q=[n,round(float(a),2),round(float(b),2),None,round(float(t),1)];aj.append(q);inst.append(q);met(V,n,q[1],q[2],LB.base(n,q[1],q[2],q[4],lambda a,b:sol(a,b,H)),q[4])
    _g=np.hypot(*np.gradient(nd.gaussian_filter(h,1.5),E));print('sol trop raide pour s y tenir : %.1f %%'%(100*(D_&~BATm&(_g>=1.05)).sum()/(D_&~BATm).sum()));Dt=D_;D_=D_&(_g<1.05);jouable=D_&~BATm
    if POSE:
        for passe in range(0):       # les ecrans d'abord : on coupe les longues vues, la meilleure place d'abord
            P=np.argwhere(jouable[::14,::14])*14;P=P[dr[P[:,0],P[:,1]]>4.];LI=lignes(V|terre,gz,D_,P,48,E,45.,passe);print('ecrans, passe',passe,'lignes',len(LI),'sur',len(P)*48,'(%.1f %%), places %.3f'%(100*len(LI)/len(P)/48,len(np.unique(LI[:,0]*1000+LI[:,1]))/len(P)),'poses',len(aj),flush=True)
            if len(LI)<40: break
            GX=np.argwhere(D_[::10,::10]&(dr[::10,::10]>6.6)&(R3[::10,::10]<.7)&~BATm[::10,::10])*10;viv=np.ones(len(LI),bool)
            for tour in range(34):
                oc=nd.binary_dilation(couv(V)|BATm|(dr<5.),iterations=4);sc=notes(LI,viv,GX,gz,oc,E,24.);b=int(np.argmax(sc));m=sc.flat[b]
                if m<6: break
                c,o=GX[b//8],b%8;an=o*22.5+rng.uniform(-5,5);uu,vv=u[c[0],c[1]],v[c[0],c[1]];ca,sa=math.cos(math.radians(an)),math.sin(math.radians(an));pr=[q[0] for q in inst if q[3] is None and math.hypot(uu-q[1],vv-q[2])<16]
                for _ in range(len(MODU)):
                    kt=(len(aj)*5+_)%len(MODU)
                    if MODU[kt][0][0] not in pr or _==len(MODU)-1: break
                for n,dx in MODU[kt]: ajoute(n,uu+dx*ca,vv+dx*sa,an+rng.uniform(-3,3)+(180 if rng.random()<.5 else 0))
                coupe(LI,viv,c[0],c[1],ca,sa,26./E*.125,gz,E)
        for k in range(26):          # puis les abris
            O=couv(V)|ta|BATm;d=nd.distance_transform_edt(~O[::2,::2])*E*2;d[~jouable[::2,::2]]=0;d[dr[::2,::2]<5.6]=0;d[R15[::2,::2]>.6]=0;a,b=np.unravel_index(np.argmax(d),d.shape)
            if d[a,b]<8.: break
            uu,vv=u[a*2,b*2],v[a*2,b*2];pr=[q[0] for q in inst if q[3] is None and math.hypot(uu-q[1],vv-q[2])<20];n=next((n for n in PETIT[k%len(PETIT):]+PETIT if n not in pr),PETIT[k%len(PETIT)]);ajoute(n,uu+rng.uniform(-.6,.6),vv+rng.uniform(-.6,.6),rng.uniform(0,360))
        json.dump(aj,open(fa,'w'));print('ajoutes',len(aj))
    VT=V|terre;O=couv(V)|ta;d=nd.distance_transform_edt(~O[::2,::2])*E*2;m=jouable[::2,::2];print('ABRI au sol : moyenne %.1f m, pire %.1f m, part a plus de 8 m %.4f'%(d[m].mean(),d[m].max(),(d[m]>8).mean()))
    LI=lignes(VT,gz,D_,(lambda P:P[dr[P[:,0],P[:,1]]>4.])(np.argwhere(jouable[::12,::12])*12),72,E,45.,99);print('LIGNES de tir de plus de 45 m hors route : %.2f %% des directions'%(100*len(LI)/72/max(1,(jouable&(dr>4.))[::12,::12].sum())));P=np.argwhere(jouable[::8,::8])*8;best,bd,*_=vues(VT,gz,D_,P,72,E,45.);dp=dr[P[:,0],P[:,1]];print('VUES au sol : part des places qui voient a plus de 45 m : %.3f (hors route %.3f), pire %.0f m'%((best>45).mean(),(best[dp>5]>45).mean(),best.max()));b=np.argsort(-best)[:8];print('  pires',[(round(u[tuple(P[q])]),round(v[tuple(P[q])]),round(float(best[q])),int(bd[q])*5) for q in b])
    # ou l'on marche
    cor=VT.copy()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(VT,(a,b),(0,1))
    cel=lambda a,b,c:(int((a-U0)/E),int((b-V0)/E),int(round((c-Z0)/E)));s=cel(-28.,8.,0);s=(s[0],s[1],int(gz[s[0],s[1]]));vu=inonde(VT,cor,*s,3);sg=vu.any(2);print('ATTEINT a pied : %.0f m2 au sol, %.0f %% du sol libre'%((sg&jouable).sum()*E*E,100*(sg&jouable).sum()/max(1,(jouable&~cor[SOLi[0],SOLi[1],gz+4]).sum())))
    def niveau(nom,cu,cv,r,z):
        i,j,k=cel(cu,cv,z);q=int(r/E);w=vu[max(0,i-q):i+q,max(0,j-q):j+q,k-1:k+2].any(2);return w.sum()*E*E
    for nom,b,Z_ in(('tour ronde',(-41,20,13),PB.RONDE['niveaux']),('immeuble',(-5,33,9.5),PB.CARRE['niveaux']),('parking dessous',(-22,-28,12.5),[-2.58]),('parking dessus',(-22,-28,12.5),[.3]),('base vie',(24,46,8.5),[PB.BAT[4][3]+.16,PB.BAT[4][3]+2.64]),('coque a',(62,36,5),[PB.BAT[5][3]+.3,PB.BAT[5][3]+3.3]),('coque b',(92,62,5),[PB.BAT[6][3]+.3,PB.BAT[6][3]+3.3])): print('ETAGES',nom,' '.join('%.1f:%.0fm2'%(z,niveau(nom,*b,z)) for z in Z_))
    # deuxieme chemin : on bouche l'escalier interieur, puis celui de dehors
    def bouche(l):
        c2=cor.copy()
        for a,b_,r in l: i,j,_=cel(a,b_,0);q=int(r/E);c2[i-q:i+q,j-q:j+q,:]=True
        return inonde(VT,c2,*s,3)
    g=math.radians(14);ci=(-5+-6.3*math.cos(g)-4.6*math.sin(g),33-6.3*math.sin(g)+4.6*math.cos(g))
    for t,l in(('sans les escaliers interieurs',[(-41,21.,1.6),(*ci,1.6)]),('sans les escaliers de dehors',[(-41+15*math.cos(3.665),20+15*math.sin(3.665),2.6),(-5+10.6*math.sin(g),33-10.6*math.cos(g),2.2),(-5-4.6*math.cos(g)+10.6*math.sin(g),33-4.6*math.sin(g)-10.6*math.cos(g),2.2)])):
        v0=vu;vu=bouche(l);print('CHEMINS',t,': tour',' '.join('%.0f'%niveau('',-41,20,13,z) for z in PB.RONDE['niveaux']),'| immeuble',' '.join('%.0f'%niveau('',-5,33,9.5,z) for z in PB.CARRE['niveaux']));vu=v0
    # coffres : la case atteinte la plus proche, degagee
    W_=np.argwhere(vu);WP=W_*E+[U0+E/2,V0+E/2,Z0];CO=[]
    for a,b,c in LB.COF:
        q=np.hypot(WP[:,0]-a,WP[:,1]-b)+3*abs(WP[:,2]-c);o=np.argsort(q)[:400];ok=next((t for t in o if not cor[max(0,W_[t][0]-2):W_[t][0]+3,W_[t][1]-2:W_[t][1]+3,W_[t][2]+2:W_[t][2]+4].any()),o[0]);p=WP[ok];CO.append([round(float(p[0]),2),round(float(p[1]),2),round(float(p[2]),2),round(float(rng.uniform(0,360)))]);q[ok]>2.5 and print('  coffre loin de sa place',(a,b,c),p.round(1))
    print('COFFRES accessibles',len(CO))
    if POSE or 'bots' in sys.argv:
        w=sg&D_;M=W_[(W_[:,0]%3==0)&(W_[:,1]%3==0)&w[W_[:,0],W_[:,1]]];rng.shuffle(M);X=[];T={}
        for p in M:
            i,j,k=p
            if cor[i-1:i+2,j-1:j+2,k+3:k+8].any(): continue
            c=(i//24,j//24);
            if any((q[0]-i)**2+(q[1]-j)**2<24**2 and abs(q[2]-k)<7 for a in(-1,0,1) for b in(-1,0,1) for q in T.get((c[0]+a,c[1]+b),())): continue
            T.setdefault(c,[]).append((i,j,k));X.append((i,j,k))
        X=np.array(X);li=[]
        @njit
        def lie(vu,a,b,c,x,y,z):
            n=int(max(abs(x-a),abs(y-b)));k=c
            for s in range(1,n+1):
                i=int(round(a+(x-a)*s/n));j=int(round(b+(y-b)*s/n));f=False
                for q in(0,1,-1,2,-2):
                    if vu[i,j,k+q]: k+=q;f=True;break
                if not f: return False
            return abs(k-z)<2
        for a in range(len(X)):
            for b in np.nonzero((np.abs(X[:,0]-X[a,0])<44)&(np.abs(X[:,1]-X[a,1])<44))[0]:
                if b>a and np.hypot(*(X[a,:2]-X[b,:2]))<44 and lie(vu,*X[a],*X[b]): li.append([int(a),int(b)])
        @njit
        def proche(vu,a,b,c,lim):
            NU,NV,NZ=vu.shape;F=[(a,b,c,0)];d={(a,b,c):0};i=0
            while i<len(F):
                x,y,z,n=F[i];i+=1
                if n>=lim: continue
                for e in range(4):
                    X_=x+(1,-1,0,0)[e];Y_=y+(0,0,1,-1)[e]
                    for q in(0,1,-1,2,-2):
                        if vu[X_,Y_,z+q]:
                            if (X_,Y_,z+q) not in d: d[(X_,Y_,z+q)]=n+1;F.append((X_,Y_,z+q,n+1))
                            break
            return d
        pa=list(range(len(X)))
        def tr(i):
            while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
            return i
        for a,b in li: pa[tr(a)]=tr(b)
        ix={tuple(int(c) for c in p):a for a,p in enumerate(X)}
        for a in range(len(X)):       # ce qui reste coupe est relie en suivant l'escalier ou la porte
            if np.bincount([tr(i) for i in range(len(X))])[tr(a)]>len(X)*.5: continue
            d=proche(vu,*(int(c) for c in X[a]),260);c=sorted((n,ix[p]) for p,n in d.items() if p in ix and tr(ix[p])!=tr(a))
            for n,b in c[:3]:
                if tr(b)!=tr(a): li.append([min(a,b),max(a,b)]);pa[tr(a)]=tr(b)
        gr=np.bincount([tr(i) for i in range(len(X))]);ok=[gr[tr(i)]>=5 for i in range(len(X))];nv=np.cumsum(ok)-1;li=[[int(nv[a]),int(nv[b])] for a,b in li if ok[a] and ok[b]];X=X[ok]
        json.dump(dict(points=[[round(float(p[0]*E+U0+E/2),2),round(float(p[1]*E+V0+E/2),2),round(float(p[2]*E+Z0),2),2] for p in X],liens=li,coffres=CO,cloture=clo,garde=garde),open(D+'donnees/bots_bf.json','w'));pa=list(range(len(X)))
        def tr(i):
            while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
            return i
        for a,b in li: pa[tr(a)]=tr(b)
        gr=np.bincount([tr(i) for i in range(len(X))]);print('BOTS',len(X),'points',len(li),'liens, plus grand groupe',gr.max(),'isoles',int((gr[gr>0]<4).sum()),'groupes de moins de 4')
