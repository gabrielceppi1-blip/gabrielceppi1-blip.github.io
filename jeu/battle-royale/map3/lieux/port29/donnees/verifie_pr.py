"""verifie_bf.py <dossier pret> [pose] : grille des collisions du chantier. « pose » : ajoute seul les abris et les ecrans qui manquent -> donnees/ajouts_bf.json, points de bots et coffres -> donnees/bots_bf.json
a lancer avec le python de Blender (numba), sans verrou"""
import sys,os,json,math,numpy as np
from numba import njit
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/';sys.path.insert(0,D+'donnees')
import lieu_pr as LB,plan_pr as PB
from scipy import ndimage as nd
PRET=sys.argv[1].rstrip('/')+'/';POSE='pose' in sys.argv;C=json.load(open(PRET+'m2_carte.json'));G=json.load(open(PRET+'m2_jeu.json'));AV=D+'donnees/avant_pr.npz'
def ouvre_sol():
    H,S=LB.lis_sol(PRET+'m2_sol.bin.gz',C)
    if os.path.exists(AV):
        z=np.load(AV)
        if np.abs(H[LB.I0:LB.I1,LB.J0:LB.J1]-z['H1']).max()<.02: H[LB.I0:LB.I1,LB.J0:LB.J1]=z['H0'];S[:,LB.I0:LB.I1,LB.J0:LB.J1]=z['S0']
    return H,S
E=.25;U0,V0,Z0=-150.,-150.,-8.;NU,NV,NZ=1200,1000,150;NAGE=-4.4
KITS={}
for f in(D+'pret/pr_kit',D+'../beton/pret/bf_kit',D+'../temoin/pret/tf_kit'):
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read()
    for n,a in j['assets'].items(): KITS[n]=(a,b)
for n in(*PB.BAT,*LB.QU): q=np.load(D+'essai/col_%s.npy'%n);KITS['entrepot_pr_'+n]=(dict(col=dict(n=len(q),p=0)),q.astype('<f4').tobytes())     # collisions : python sec.py d'abord
_M={}
def nuage(n):
    if n not in _M:
        if n not in KITS: x,y,z=np.meshgrid(np.arange(-2.1,2.11,.15),np.arange(-.9,.91,.15),np.arange(0,1.4,.2));_M[n]=np.stack([x.ravel(),y.ravel(),z.ravel()],1);return _M[n]
        a,b=KITS[n];c=a['col'];T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float) if c['n'] else np.zeros((0,3,3));O=[np.zeros((0,3))]
        for t in T:
            l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.17)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append(t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]))
        if 'tf_conteneur' in n and n.endswith(('_ouvert','_traversant')):      # la poche entre une porte ouverte et le flanc : un bot s'y coince, on la bouche pour le calcul
            x_,y_,z_=[k.ravel() for k in np.meshgrid(np.arange(2.3,3.6,.15),np.arange(1.25,1.75,.12),np.arange(.2,2.3,.2),indexing='ij')];O+=[np.stack([sx*x_,sy*y_,z_],1) for sx in((1,-1) if n.endswith('_traversant') else (1,)) for sy in(1,-1)]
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
MODU12=[[('pr_mur12',0.)],[('pr_remorque',0.)],[('pr_filets',-3.1),('pr_filets2',3.1)],[('pr_cabane',0.)],[('pr_mur12b',0.)],[('pr_bateau',-2.6),('pr_casiers',4.)],[('pr_remorque2',0.)],[('pr_tracteur2',0.)]]
MODU=[[('pr_filets',0.)],[('pr_mur',0.)],[('pr_casiers',-1.4),('pr_caisses2',3.9)],[('pr_remorque',0.)],[('pr_mur2',0.)],[('pr_filets2',0.)],[('pr_tracteur2',0.)],[('pr_caisses',-1.2),('pr_casiers2',4.1)],[('pr_cabane',0.)],[('pr_bateau2',0.)]]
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
def notes(LI,viv,GX,gz,oc,E,sauf,dl=12):
    n=np.zeros((len(GX),8),np.int32);I=np.nonzero(viv)[0]
    for g in range(len(GX)):
        i,j=GX[g]
        if oc[i,j]: continue
        for o in range(8):
            ca,sa=np.cos(o*np.pi/8),np.sin(o*np.pi/8);f=True
            for s in range(-dl,dl+1,3):
                x,y=int(i+s*ca),int(j+s*sa)
                if x<0 or y<0 or x>=oc.shape[0] or y>=oc.shape[1] or oc[x,y]: f=False;break
            if not f: continue
            c=0
            for q in I:
                if abs(LI[q,0]-i)<180 and croise(LI[q],i,j,ca,sa,dl+.5,gz,E): c+=1
            n[g,o]=c
    return n
@njit(cache=True)
def coupe(LI,viv,i,j,ca,sa,hw,gz,E):
    for q in range(len(LI)):
        if viv[q] and croise(LI[q],i,j,ca,sa,hw,gz,E): viv[q]=False
def etat(inst,H,G):
    uu=U0+(np.arange(NU)+.5)*E;vv=V0+(np.arange(NV)+.5)*E;u,v=np.meshgrid(uu,vv,indexing='ij');x,y=PB.W(u,v);h=nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1)-ZL;h=np.where(h<-3.2,np.maximum(h,NAGE),h);gz=np.clip(np.floor((h-Z0)/E).astype(int),1,NZ-9);V=np.zeros((NU,NV,NZ),bool)
    for q in LB.BATS+inst: met(V,q[0],q[1],q[2],q[3] if q[3] is not None else sol(q[1],q[2],H),q[4])
    return u,v,x,y,h,gz,V
def sol(u,v,H): x,y=PB.W(u,v);return float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0])-ZL
if __name__=='__main__':
    H,S=ouvre_sol();ZL=LB.refait(H,S,G);co=LB.contour(G);fa=D+'donnees/ajouts_pr.json';dr_=lambda u,v:LB.droutes(G,*PB.W(np.array(u,float),np.array(v,float)));print('altitude du z local 0 : %.2f'%ZL)
    pb=lambda u,v,m:all(math.hypot(u-b[1],v-b[2])>b[5]+m if 'ronde' in b[0] else (lambda g:max(abs((u-b[1])*math.cos(g)+(v-b[2])*math.sin(g))-b[5],abs(-(u-b[1])*math.sin(g)+(v-b[2])*math.cos(g))-b[6])>m)(math.radians(b[4])) for b in PB.BAT)
    hand=[q for q in LB.I if q[3] is not None or bool(LB.zone(G,q[1],q[2])) and(dr_(q[1],q[2])>4.8 or any(q[0]==r[0] and abs(q[1]-r[1])+abs(q[2]-r[2])<.1 for r in PB.ROUTE))];print('objets a la main',len(hand),'sur',len(LB.I));garde=hand;clo=[];inst=list(hand);aj=[] if POSE and 'plus' not in sys.argv or not os.path.exists(fa) else json.load(open(fa));inst=inst+aj
    u,v,x,y,h,gz,V=etat(inst,H,G);D_=PB.coeur(G,u,v);PT=PB.portes();dpo=np.minimum.reduce([np.hypot(u-a,v-b) for a,b in PT]);ru=PB.drue(u,v);dr=LB.droutes(G,x,y);zz=np.arange(NZ)[None,None];terre=zz<gz[...,None];rng=np.random.default_rng(5);SOLi=np.arange(NU)[:,None],np.arange(NV)[None]
    couv=lambda V:(V[SOLi[0],SOLi[1],gz+3]|V[SOLi[0],SOLi[1],gz+4])
    BATm=~np.array(LB.nd.map_coordinates(LB.empreinte().astype(float),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)>.3)
    # une butte est un abri : la terre monte d'un metre en moins de 3 m
    ta=nd.maximum_filter(h[::4,::4],7)-h[::4,::4]>1.1;ta=np.kron(ta,np.ones((4,4),bool))
    PETIT=['pr_cordages','tf_caisse_g','pr_bouees','tf_bloc','pr_fenwick','tf_bidons_uses','pr_caisses','tf_palette','bf_barriere','tf_bobine','pr_glace','tf_caisse_p','tf_sacs','tf_bidons_bleus','tf_planches','pr_ancre','tf_muret']
    HAUT=['bf_buses_pile','bf_mur_coule','tf_conteneur_creme','bf_banche','bf_mur_dalle_casse','bf_cabine_verte','bf_tole','tf_conteneur_vert_ouvert','bf_mur_dalle','bf_buse','bf_banche','tf_conteneur_bleu_traversant','bf_mur_dalle','bf_cabine','bf_tole_trou','tf_conteneur_orange_ouvert']
    def ajoute(n,a,b,t): q=[n,round(float(a),2),round(float(b),2),None,round(float(t),1)];aj.append(q);inst.append(q);met(V,n,q[1],q[2],sol(q[1],q[2],H),q[4])
    jouable=D_&~BATm&(np.abs(u-38)>7.6)|D_&~BATm&(v>-31)
    if POSE:
        for passe in range(11):       # les ecrans d'abord : on coupe les longues vues, la meilleure place d'abord
            P=np.argwhere(jouable[::14,::14])*14;P=P[dr[P[:,0],P[:,1]]>4.];LI=lignes(V|terre,gz,D_,P,48,E,45.,passe);print('ecrans, passe',passe,'lignes',len(LI),'sur',len(P)*48,'(%.1f %%), places %.3f'%(100*len(LI)/len(P)/48,len(np.unique(LI[:,0]*1000+LI[:,1]))/len(P)),'poses',len(aj),flush=True)
            MO=MODU12 if passe<5 else MODU;dl=22 if passe<5 else 12
            if len(LI)<40 or len(aj)>190 or len(np.unique(LI[:,0]*1000+LI[:,1]))/len(P)<.075: break
            GX=np.argwhere(D_[::10,::10]&(dr[::10,::10]>6.6)&~BATm[::10,::10]&(dpo[::10,::10]>4.)&(np.hypot(u+49,v+11)[::10,::10]>5)&(v[::10,::10]>-80)&(np.abs(u-38)[::10,::10]>12)&~PB.clair(u,v)[::10,::10])*10;viv=np.ones(len(LI),bool)
            for tour in range(22):
                oc=nd.binary_dilation(couv(V)|BATm|(dr<5.),iterations=4);sc=notes(LI,viv,GX,gz,oc,E,24.,dl);b=int(np.argmax(sc));m=sc.flat[b]
                if m<5: break
                c,o=GX[b//8],b%8;an=o*22.5+rng.uniform(-5,5);uu,vv=u[c[0],c[1]],v[c[0],c[1]];ca,sa=math.cos(math.radians(an)),math.sin(math.radians(an));pr=[q[0] for q in inst if q[3] is None and math.hypot(uu-q[1],vv-q[2])<16]
                for _ in range(len(MO)):
                    kt=(len(aj)*5+_)%len(MO)
                    if MO[kt][0][0] not in pr or _==len(MO)-1: break
                for n,dx in MO[kt]: ajoute(n,uu+dx*ca,vv+dx*sa,an+rng.uniform(-3,3)+(180 if rng.random()<.5 else 0))
                coupe(LI,viv,c[0],c[1],ca,sa,dl+1.,gz,E)
        for k in range(160):          # puis les abris
            O=couv(V)|ta|BATm;d=nd.distance_transform_edt(~O[::2,::2])*E*2;d[~jouable[::2,::2]]=0;d[(dr<5.6)[::2,::2]|((ru<1.)&(np.arange(NU)[:,None]%2==0))[::2,::2]]=0;a,b=np.unravel_index(np.argmax(d),d.shape)
            if d[a,b]<6.: break
            uu,vv=u[a*2,b*2],v[a*2,b*2];pr=[q[0] for q in inst if q[3] is None and math.hypot(uu-q[1],vv-q[2])<20];n=next((n for n in PETIT[k%len(PETIT):]+PETIT if n not in pr),PETIT[k%len(PETIT)]);ajoute(n,uu+rng.uniform(-.6,.6),vv+rng.uniform(-.6,.6),rng.uniform(0,360))
        json.dump(aj,open(fa,'w'));print('ajoutes',len(aj))
    VT=V|terre;O=couv(V)|ta;d=nd.distance_transform_edt(~O[::2,::2])*E*2;m=jouable[::2,::2];print('ABRI au sol : moyenne %.1f m, pire %.1f m, part a plus de 8 m %.4f'%(d[m].mean(),d[m].max(),(d[m]>8).mean()))
    LI=lignes(VT,gz,D_,(lambda P:P[dr[P[:,0],P[:,1]]>4.])(np.argwhere(jouable[::12,::12])*12),72,E,45.,99);print('LIGNES de tir de plus de 45 m hors route : %.2f %% des directions'%(100*len(LI)/72/max(1,(jouable&(dr>4.))[::12,::12].sum())));P=np.argwhere(jouable[::8,::8])*8;best,bd,*_=vues(VT,gz,D_,P,72,E,45.);dp=dr[P[:,0],P[:,1]];print('VUES au sol : part des places qui voient a plus de 45 m : %.3f (hors route %.3f), pire %.0f m'%((best>45).mean(),(best[dp>5]>45).mean(),best.max()));b=np.argsort(-best)[:8];print('  pires',[(round(u[tuple(P[q])]),round(v[tuple(P[q])]),round(float(best[q])),int(bd[q])*5) for q in b])
    # ou l'on marche
    cor=VT.copy()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(VT,(a,b),(0,1))
    cel=lambda a,b,c:(int((a-U0)/E),int((b-V0)/E),int(round((c-Z0)/E)));s=cel(-49.,-8.,0);s=(s[0],s[1],int(gz[s[0],s[1]]));vu=inonde(VT,cor,*s,3);sg=vu.any(2);print('ATTEINT a pied : %.0f m2 au sol, %.0f %% du sol libre'%((sg&jouable).sum()*E*E,100*(sg&jouable).sum()/max(1,(jouable&~cor[SOLi[0],SOLi[1],gz+4]).sum())))
    def niveau(nom,cu,cv,r,z):
        i,j,k=cel(cu,cv,z);q=int(r/E);w=vu[max(0,i-q):i+q,max(0,j-q):j+q,k-1:k+2].any(2);return w.sum()*E*E
    def bouche(l):
        c2=cor.copy()
        for n,x,y,z,r in l: a,b_=LB._w(n,x,y);i,j,k=cel(a,b_,LB.ZB[n]+z);q=int(r/E);c2[i-q:i+q+1,j-q:j+q+1,max(0,k):k+11]=True
        return inonde(VT,c2,*s,3)
    print('NIVEAUX (m2 atteints)');[print('  %-9s'%n,' '.join('%+.1f:%.0f'%(z,niveau(n,b['u'],b['v'],max(max(map(abs,p)) for p in b['P'])*.95,LB.ZB[n]+z)) for z in b['Z'])) for n,b in PB.BAT.items()]
    ENT=dict(cargo=[(-14.3,9.,0,2.2),(10.8,9.,3.2,1.4),(-27.,9.,3.2,1.2),(20.8,-9.,-2.4,1.2)],hangar=[(-9.2,-10.5,0,2.4),(9.,-10.5,0,2.6),(18,-4.4,0,1.2),(0.,10.5,0,2.2),(-18,2.9,0,1.2),(-12.3,10.5,4.3,1.2)],criee=[(0,-7.5,0,3.4),(-11,-7.5,0,1.9),(-6.8,-7.5,0,1.9),(6.8,-7.5,0,1.9),(11,-7.5,0,1.9),(-4.,7.5,0,2.8) if 0 else (4.,7.5,0,2.8),(14,2,0,1.6),(-14,0,0,1.8),(8.7,7.5,4.2,1.)],capi=[(-.1,-5.5,0,1.1),(-7,-.2,0,1.),(3.1,5.5,0,1.),(4.9,5.5,3.3,.9),(4.9,5.5,6.6,.9)],filets=[(-4,-5.5,0,1.8),(9.5,-.3,0,1.1),(3.1,5.5,0,1.1),(6.1,5.5,3.6,.9)],douane=[(.9,-3.8,0,1.),(-5,-.1,0,.9)])
    INT=dict(cargo=(-14,-3,0.),hangar=(-1,-6.,.1),criee=(1.,-.4,.15),capi=(-1.5,-1.5,.15),filets=(0,1.,.15),douane=(1.,-1.6,.15));V_=vu
    for n,P in ENT.items():
        o=[];a,b_=LB._w(n,*INT[n][:2])
        for q in P: vu=bouche([(n,*p) for p in P if p is not q]);o.append(int(niveau(n,a,b_,2.,LB.ZB[n]+INT[n][2])>1))
        print('ENTREES',n,'%d sur %d suffisent seules'%(sum(o),len(P)),o)
    vu=V_
    # sortir de l'eau : la case nageable la plus proche d'une marche
    eau=(h<=NAGE+.3)&~cor[SOLi[0],SOLi[1],gz+4];kn=int((NAGE-Z0)/E);nage_=vu[:,:,kn-1:kn+2].any(2);so=nage_&(nd.maximum_filter(vu[:,:,kn+3:kn+6].any(2),5));pr=eau&nage_&(np.abs(u)<131)&(v>-140);dd=nd.distance_transform_edt(~so)*E;print('EAU : %d m2 nageables pres du port, sortie la plus proche %.0f m en moyenne, %.0f m au pire ; le long du quai (v -92 a -89.6) pire %.0f m'%(pr.sum()*E*E,dd[pr].mean(),dd[pr].max(),dd[pr&(v>-92)&(v<-89.6)].max() if (pr&(v>-92)&(v<-89.6)).any() else -1))
    # coffres : la case atteinte la plus proche, degagee
    W_=np.argwhere(vu&(np.minimum(1,1)>0));WP=W_*E+[U0+E/2,V0+E/2,Z0];CO=[]
    for a,b,c in LB.COF:
        q=np.hypot(WP[:,0]-a,WP[:,1]-b)+3*abs(WP[:,2]-c);o=np.argsort(q)[:400];ok=next((t for t in o if not cor[max(0,W_[t][0]-2):W_[t][0]+3,W_[t][1]-2:W_[t][1]+3,W_[t][2]+2:W_[t][2]+4].any()),o[0]);p=WP[ok];CO.append([round(float(p[0]),2),round(float(p[1]),2),round(float(p[2]),2),round(float(rng.uniform(0,360)))]);q[ok]>2.5 and print('  coffre loin de sa place',(a,b,c),p.round(1))
    print('COFFRES accessibles',len(CO))
    if POSE or 'bots' in sys.argv:
        w=vu[:,:,kn+3:].any(2)&LB.zone(G,u,v)&(dr>2);M=W_[(W_[:,0]%3==0)&(W_[:,1]%3==0)&w[W_[:,0],W_[:,1]]];rng.shuffle(M);X=[];T={}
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
            d=proche(vu,*(int(c) for c in X[a]),80);c=sorted((n,ix[p]) for p,n in d.items() if p in ix and ix[p]!=a)
            for n,b in c[:6]:
                if tr(b)!=tr(a): li.append([min(a,b),max(a,b)]);pa[tr(a)]=tr(b)
        gr=np.bincount([tr(i) for i in range(len(X))]);ok=[gr[tr(i)]>=5 for i in range(len(X))];nv=np.cumsum(ok)-1;li=[[int(nv[a]),int(nv[b])] for a,b in li if ok[a] and ok[b]];X=X[ok]
        json.dump(dict(points=[[round(float(p[0]*E+U0+E/2),2),round(float(p[1]*E+V0+E/2),2),round(float(p[2]*E+Z0),2),2] for p in X],liens=li,coffres=CO,cloture=clo,garde=garde),open(D+'donnees/bots_pr.json','w'));pa=list(range(len(X)))
        def tr(i):
            while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
            return i
        for a,b in li: pa[tr(a)]=tr(b)
        gr=np.bincount([tr(i) for i in range(len(X))]);print('BOTS',len(X),'points',len(li),'liens, plus grand groupe',gr.max(),'isoles',int((gr[gr>0]<4).sum()),'groupes de moins de 4')
