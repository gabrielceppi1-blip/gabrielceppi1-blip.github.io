"""verifie_bf.py <dossier pret> [pose] : grille des collisions du chantier. « pose » : ajoute seul les abris et les ecrans qui manquent -> donnees/ajouts_bf.json, points de bots et coffres -> donnees/bots_bf.json
a lancer avec le python de Blender (numba), sans verrou"""
import sys,os,json,math,numpy as np
from numba import njit
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path.insert(0,D+'donnees')
import lieu_vd as LB,plan_vd as PB
from scipy import ndimage as nd
PRET=sys.argv[1].rstrip('/')+'/';POSE='pose' in sys.argv;C=json.load(open(PRET+'m2_carte.json'));G=json.load(open(PRET+'m2_jeu.json'));AV=D+'donnees/avant_vd.npz'
def ouvre_sol():
    H,S=LB.lis_sol(PRET+'m2_sol.bin.gz',C)
    if os.path.exists(AV):
        z=np.load(AV)
        if np.abs(H[LB.I0:LB.I1,LB.J0:LB.J1]-z['H1']).max()<.02: H[LB.I0:LB.I1,LB.J0:LB.J1]=z['H0'];S[:,LB.I0:LB.I1,LB.J0:LB.J1]=z['S0']
    return H,S
E=.25;U0,V0,Z0=-144.,-72.,-6.;NU,NV,NZ=1152,576,166
KITS={}
for f in(D+'pret/vd_kit',D+'../gare/pret/gm_kit',D+'../port/pret/pr_kit',D+'../vertige/pret/vt_kit',D+'../beton/pret/bf_kit',D+'../temoin/pret/tf_kit',*[D+'pret/entrepot_vd_'+n for n in PB.BAT]):
    if not os.path.exists(f+'.json'): continue
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read()
    for n,a in j['assets'].items(): KITS[n]=(a,b)
_M={}
def nuage(n):
    if n not in _M:
        if n not in KITS:
            if n[12:] in PB.BAT:
                b=PB.BAT[n[12:]];P=b['P'];o=[]
                for p,q in zip(P,P[1:]+P[:1]):
                    L=math.dist(p,q)
                    for s in np.arange(0,L,.2):
                        f=s/L;o+=[(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f,z) for z in np.arange(0,b['Z'][-1],.2) if not(L>4 and abs(s-L*.3)<.8 and z<2.4)]
                _M[n]=np.array(o);return _M[n]
            if n not in PB.HAUTS: _M[n]=np.zeros((0,3)) if n.startswith(('vd_m_','vd_feu','buisson','arbre')) else np.array([(x,y,z) for x in np.arange(-.5,.51,.2) for y in np.arange(-.4,.41,.2) for z in np.arange(0,1.1,.2)]);return _M[n]
            a,b=PB.HAUTS[n];x,y,z=[q.ravel() for q in np.meshgrid(np.arange(-a,a+.01,.2),np.arange(-b,b+.01,.2),np.arange(0,PB.HZ.get(n,2.6),.2))];m=(abs(x)>a-.3)|(abs(y)>b-.3)
            if n in PB.CREUX: m=(abs(y)>b-.4)|(x<-a+.4)&bool(PB.CREUX[n][0])
            _M[n]=np.stack([x,y,z],1)[m];return _M[n]
        a,b=KITS[n];c=a['col'];T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float) if c['n'] else np.zeros((0,3,3));O=[np.zeros((0,3),'i2')]
        for t in T:
            l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.17)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append(np.round((t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]))/.08).astype('i2'))
        Q=np.concatenate(O).astype('i4');Q=Q-(m0:=Q.min(0)) if len(Q) else Q;m0=m0 if len(Q) else np.zeros(3,'i4');e=Q.max(0)+1 if len(Q) else np.ones(3,'i4');k=np.unique(Q[:,0].astype('i8')*e[1]*e[2]+Q[:,1]*e[2]+Q[:,2]);_M[n]=((np.stack([k//(e[1]*e[2]),k//e[2]%e[1],k%e[2]],1)+m0)*.08).astype('f4')
    return _M[n]
def met(V,n,u,v,z,a):
    g=math.radians(a);c,s=math.cos(g),math.sin(g);Q=nuage(n);P=np.stack([Q[:,0]*c-Q[:,1]*s+u,Q[:,0]*s+Q[:,1]*c+v,Q[:,2]+z],1);I=np.floor((P-[U0,V0,Z0])/E).astype(int);w=((I>=0)&(I<[NU,NV,NZ])).all(1);V[tuple(I[w].T)]=True
@njit(cache=True)
def inonde(V,cor,si,sj,sk,HMAX):
    NU,NV,NZ=V.shape;vu=np.zeros((NU,NV,NZ),np.bool_);F=np.empty((6000000,3),np.int16);a=0;b=1;F[0]=(si,sj,sk);vu[si,sj,sk]=True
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
                    if ok and not vu[x,y,q] and b<6000000: vu[x,y,q]=True;F[b]=(x,y,q);b+=1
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
MODP=[[('vt_claustra',0.)],[('tf_palissade_creme',0.)],[('vd_fret2',0.)],[('bf_palis_vert',0.)],[('tf_palissade_bleue',0.)],[('vt_claustra2',0.)],[('vd_groupe',0.)],[('bf_tole',0.)],[('vd_helices',0.)]]
GRAN=[[('vd_antibruit',-2.95),('vd_antibruit',2.95)],[('vd_fret',-2.7),('tf_conteneur_creme_b',3.4)],[('vt_haie3',0.)],[('vd_antibruit2',-2.95),('vd_antibruit2',2.95)],[('vd_citerne',-.6),('vd_souffle',5.6)],[('tf_conteneur_bleu_b',-3.2),('tf_conteneur_orange_ouvert',3.4)],[('vd_tente',-3.4),('vd_tente2',3.4)]]
MODU=[[('vd_antibruit',0.)],[('vd_fret2',0.)],[('vt_haie2',0.)],[('vd_souffle',0.)],[('vd_antibruit2',0.)],[('tf_palissade_bleue',-2.),('tf_palissade_creme',2.1)],[('vt_claustra',0.)],[('vd_bagages',0.),('vd_groupe',6.)],[('vd_tente2',0.)],[('vt_haie3',0.)],[('tf_conteneur_creme_b',0.)],[('vd_helices',-2.),('vd_fret',3.)],[('bf_palis_vert',0.)],[('vd_cuve',0.)],[('vt_claustra2',0.),('vt_kiosque',4.)],[('vd_citerne',0.)]]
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
def croise(L,ci,cj,ca,sa,hw,gz,E,ht=9.4):
    """does a screen of half width hw (cells) at ci,cj cut this line in its first 44 m"""
    k=L[2]*sa-L[3]*ca
    if abs(k)<.12: return False
    dx,dy=ci-L[0],cj-L[1];t=(dx*sa-dy*ca)/k;w=(dx*L[3]-dy*L[2])/k
    if t<6 or t>min(44/E,L[4]-6) or abs(w)>hw: return False
    z=(gz[int(L[0]),int(L[1])]+6.2)*(1-t/L[4])+L[5]*t/L[4];return z<gz[ci,cj]+ht
@njit(cache=True)
def notes(LI,viv,GX,gz,oc,E,sauf,hw=12.5,ht=9.4,br=12):
    n=np.zeros((len(GX),8),np.int32);I=np.nonzero(viv)[0]
    for g in range(len(GX)):
        i,j=GX[g]
        if oc[i,j]: continue
        for o in range(8):
            ca,sa=np.cos(o*np.pi/8),np.sin(o*np.pi/8);f=True
            for s in range(-br,br+1,3):
                x,y=int(i+s*ca),int(j+s*sa)
                if x<0 or y<0 or x>=oc.shape[0] or y>=oc.shape[1] or oc[x,y]: f=False;break
            if not f: continue
            c=0
            for q in I:
                if abs(LI[q,0]-i)<180 and croise(LI[q],i,j,ca,sa,hw,gz,E,ht): c+=1
            n[g,o]=c
    return n
@njit(cache=True)
def coupe(LI,viv,i,j,ca,sa,hw,gz,E,ht=9.4):
    for q in range(len(LI)):
        if viv[q] and croise(LI[q],i,j,ca,sa,hw,gz,E,ht): viv[q]=False
def etat(inst,H,G):
    uu=U0+(np.arange(NU)+.5)*E;vv=V0+(np.arange(NV)+.5)*E;u,v=np.meshgrid(uu,vv,indexing='ij');x,y=PB.W(u,v);h=nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1)-ZL;gz=np.clip(np.floor((h-Z0)/E).astype(int),1,NZ-9);V=np.zeros((NU,NV,NZ),bool)
    for q in LB.BATS+inst: met(V,q[0],q[1],q[2],q[3] if q[3] is not None else sol(q[1],q[2],H),q[4])
    _M.clear();return u,v,x,y,h,gz,V
def sol(u,v,H): x,y=PB.W(u,v);return float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0])-ZL
if __name__=='__main__':
    RAPIDE='rapide' in sys.argv;H,S=ouvre_sol();ZL=LB.refait(H,S,G);co=LB.contour(G);fa=D+'donnees/ajouts_vd.json';dr_=lambda u,v:LB.droutes(G,*PB.W(np.array(u,float),np.array(v,float)));print('altitude du z local 0 : %.2f'%ZL)
    pb=lambda u,v,m:all(math.hypot(u-b[1],v-b[2])>b[5]+m if 'ronde' in b[0] else (lambda g:max(abs((u-b[1])*math.cos(g)+(v-b[2])*math.sin(g))-b[5],abs(-(u-b[1])*math.sin(g)+(v-b[2])*math.cos(g))-b[6])>m)(math.radians(b[4])) for b in PB.BAT)
    hand=[q for q in LB.I if q[3] is not None or bool(LB.dedans(co,np.array(q[1]),np.array(q[2]))) and dr_(q[1],q[2])>4.8];print('objets a la main',len(hand),'sur',len(LB.I));garde=hand;clo=[];inst=list(hand);aj=[] if POSE and 'plus' not in sys.argv or not os.path.exists(fa) else json.load(open(fa));aj=[q for q in aj if not q[0].startswith('buisson')] if POSE else aj;aj=[q for q in aj if POSE is False or all(math.hypot(q[1]-o[1],q[2]-o[2])>3.4 for o in hand if o[3] is None and o[0] in PB.HAUTS)];inst=inst+aj
    u,v,x,y,h,gz,V=etat(inst,H,G);D_=PB.coeur(G,u,v);PT=PB.portes();dpo=__import__('functools').reduce(lambda d,q:np.minimum(d,np.hypot(u-q[0],v-q[1])),PT,np.full(u.shape,1e6));ru=PB.drue(u,v);dro=LB.droutes(G,x,y);dr=dro;qz=np.zeros(u.shape,bool);zz=np.arange(NZ)[None,None];terre=zz<gz[...,None];rng=np.random.default_rng(5);SOLi=np.arange(NU)[:,None],np.arange(NV)[None]
    couv=lambda V:(V[SOLi[0],SOLi[1],gz+3]|V[SOLi[0],SOLi[1],gz+4])
    BATm=~np.array(LB.nd.map_coordinates(LB.empreinte().astype(float),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)>.3)
    # une butte est un abri : la terre monte d'un metre en moins de 3 m
    ta=nd.maximum_filter(h[::4,::4],7)-h[::4,::4]>1.1;ta=np.kron(ta,np.ones((4,4),bool))
    PETIT=['vd_bagages','tf_caisse_g','vd_groupe','tf_bobine','vt_bac','vd_helices','tf_bloc','tf_bidons_uses','vd_fret','tf_muret','tf_planches','vd_cones']
    HAUT=['bf_buses_pile','bf_mur_coule','tf_conteneur_creme','bf_banche','bf_mur_dalle_casse','bf_cabine_verte','bf_tole','tf_conteneur_vert_ouvert','bf_mur_dalle','bf_buse','bf_banche','tf_conteneur_bleu_traversant','bf_mur_dalle','bf_cabine','bf_tole_trou','tf_conteneur_orange_ouvert']
    def ajoute(n,a,b,t): q=[n,round(float(a),2),round(float(b),2),None,round(float(t),1)];aj.append(q);inst.append(q);met(V,n,q[1],q[2],sol(q[1],q[2],H),q[4])
    D_=D_&~(nd.map_coordinates(((H<ZL-9)[LB.I0:LB.I1,LB.J0:LB.J1]).astype(float),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)>.01);jouable=D_&~BATm&~qz;PLm=nd.map_coordinates(np.minimum(LB.sh.distance(LB.FO['place'],LB.sh.points(LB._x.astype(float),LB._y.astype(float))),50.),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)
    if POSE:
        for passe in range(9 if aj else 0,int(os.environ.get('PASSES','28'))):       # les ecrans d'abord : on coupe les longues vues, la meilleure place d'abord
            e_=11 if passe>11 else 14;P=np.argwhere(jouable[::e_,::e_])*e_;P=P[dro[P[:,0],P[:,1]]>=3.];LI=lignes(V|terre,gz,D_,P,48,E,45.,passe);print('ecrans, passe',passe,'lignes',len(LI),'sur',len(P)*48,'(%.1f %%), places %.3f'%(100*len(LI)/len(P)/48,len(np.unique(LI[:,0]*1000+LI[:,1]))/len(P)),'poses',len(aj),flush=True)
            if len(np.unique(LI[:,0]*1000+LI[:,1]))/len(P)<.012 or len(aj)>200: break
            grand=passe<6;fin_=passe>11;MO=GRAN if grand else MODP if fin_ else MODU;par=(16.5,16.2,15) if grand else (7.6,8.8,8) if fin_ else (12.5,9.4,12)
            GX=np.argwhere(D_[::10,::10]&(dr[::10,::10]>(4.7 if fin_ else 5.2))&~BATm[::10,::10]&(dpo[::10,::10]>(2.7 if fin_ else 4.))&(np.hypot(u-PB.SHOP[0],v-PB.SHOP[1])[::10,::10]>7)&(ru[::10,::10]>.8)&~qz[::10,::10])*10;viv=np.ones(len(LI),bool)
            for tour in range(90):
                oc=nd.binary_dilation(couv(V)|BATm|(dr<(4.5 if fin_ else 5.)),iterations=2 if fin_ else 4);sc=notes(LI,viv,GX,gz,oc,E,24.,*par);b=int(np.argmax(sc));m=sc.flat[b]
                if m<(4 if grand else 2): break
                c,o=GX[b//8],b%8;an=o*22.5+rng.uniform(-5,5);uu,vv=u[c[0],c[1]],v[c[0],c[1]];ca,sa=math.cos(math.radians(an)),math.sin(math.radians(an));pr=[q[0] for q in inst if q[3] is None and math.hypot(uu-q[1],vv-q[2])<16]
                oq=couv(V)|BATm;bon=None
                def tient(n,p,q,t):
                    hx,hy=PB.HAUTS.get(n,(.9,.6));t=math.radians(t);X,Y=np.meshgrid(np.linspace(-hx-.2,hx+.2,max(5,int(hx*4))),(-hy,0,hy));I_=np.clip(((p+X*math.cos(t)-Y*math.sin(t)-U0)/E).astype(int),0,NU-1);J_=np.clip(((q+X*math.sin(t)+Y*math.cos(t)-V0)/E).astype(int),0,NV-1);return h[I_,J_].max()-h[I_,J_].min()<(.62 if hy<.7 else .34) and not oq[I_,J_].any() and ru[I_,J_].min()>.1 and dr[I_,J_].min()>4.4 and dpo[I_,J_].min()>1.7
                for _ in range(len(MO)*2):
                    kt=(len(aj)*(1 if grand else 5)+_)%len(MO)
                    if (MO[kt][0][0] not in pr or _>=len(MO) or 'rideau' in MO[kt][0][0]) and all(tient(n,uu+dx*ca,vv+dx*sa,an) for n,dx in MO[kt]): bon=MO[kt];break
                if bon is None: GX=np.delete(GX,b//8,0);continue
                for n,dx in bon: ajoute(n,uu+dx*ca,vv+dx*sa,an+rng.uniform(-2,2)+(180 if rng.random()<.5 else 0))
                coupe(LI,viv,c[0],c[1],ca,sa,par[0],gz,E,par[1])
        json.dump(aj,open(fa,'w'))
        for k in range(160):          # puis les abris
            O=couv(V)|ta|BATm;d=nd.distance_transform_edt(~O[::2,::2])*E*2;d[~jouable[::2,::2]]=0;[d.__setitem__(np.hypot(u[::2,::2]-q[1],v[::2,::2]-q[2])<3.2,0) for q in inst if q[0] in('vt_velos','vt_travaux','vt_passage')];d[(dr<7.4)[::2,::2]|((ru<1.)&(np.arange(NU)[:,None]%2==0))[::2,::2]]=0;a,b=np.unravel_index(np.argmax(d),d.shape)
            if d[a,b]<6.: break
            uu,vv=u[a*2,b*2],v[a*2,b*2];pr=[q[0] for q in inst if q[3] is None and math.hypot(uu-q[1],vv-q[2])<20];n=next((n for n in PETIT[k%len(PETIT):]+PETIT if n not in pr),PETIT[k%len(PETIT)]);ajoute(n,uu,vv,rng.uniform(0,360))
        # fourres : trois arbustes hauts (2,5 m, sans choc) la ou une ligne fine passe encore ; comptes pour l'oeil, pas pour les pieds
        VF=np.zeros_like(V);nf=0
        for passe in range(30,36):
            P=np.argwhere(jouable[::14,::14])*14;P=P[dro[P[:,0],P[:,1]]>=3.];LI=lignes(V|terre|VF,gz,D_,P,48,E,45.,passe);print('fourres, passe',passe,'lignes',len(LI),'places %.3f'%(len(np.unique(LI[:,0]*1000+LI[:,1]))/len(P)),'poses',nf,flush=True)
            if nf>=60 or len(LI)<8: break
            GX=np.argwhere(D_[::8,::8]&(PB.dpiste(u,v)[::8,::8]>1.)&(dr[::8,::8]>5.8)&~BATm[::8,::8]&(dpo[::8,::8]>3.)&(np.hypot(u-PB.SHOP[0],v-PB.SHOP[1])[::8,::8]>6)&(ru[::8,::8]>2.6)&(PLm[::8,::8]>1.5)&~qz[::8,::8])*8;viv=np.ones(len(LI),bool)
            for tour in range(16):
                oc=nd.binary_dilation(couv(V)|BATm|(dr<4.4)|couv(VF),iterations=3);sc=notes(LI,viv,GX,gz,oc,E,24.,8.,8.8,8);b=int(np.argmax(sc));m=sc.flat[b]
                if m<2 or nf>=60: break
                c,o=GX[b//8],b%8;an=o*22.5;uu,vv=u[c[0],c[1]],v[c[0],c[1]];ca,sa=math.cos(math.radians(an)),math.sin(math.radians(an));nf+=1
                for dx in(-1.35,0.,1.35): aj.append(['buisson_3',round(float(uu+dx*ca),2),round(float(vv+dx*sa),2),None,round(float(rng.uniform(0,360)))])
                for s in np.arange(-2.,2.01,.2):
                    for e in(-.4,-.2,0,.2,.4): i_,j_=int(c[0]+(s*ca-e*sa)/E),int(c[1]+(s*sa+e*ca)/E);(0<=i_<NU and 0<=j_<NV) and VF[i_,j_].__setitem__(slice(gz[i_,j_],gz[i_,j_]+9),True)
                coupe(LI,viv,c[0],c[1],ca,sa,8.,gz,E,8.8)
        for q in aj:
            pass
        np.save(D+'donnees/fourres.npy',np.packbits(VF))
        json.dump(aj,open(fa,'w'));print('ajoutes',len(aj))
    VF=VF if POSE else np.unpackbits(np.load(D+'donnees/fourres.npy'))[:V.size].reshape(V.shape).astype(bool) if os.path.exists(D+'donnees/fourres.npy') else np.zeros_like(V);VT=V|terre;O=couv(V)|ta;d=nd.distance_transform_edt(~O[::2,::2])*E*2;m=jouable[::2,::2];print('ABRI au sol : moyenne %.1f m, pire %.1f m, part a plus de 8 m %.4f'%(d[m].mean(),d[m].max(),(d[m]>8).mean()))
    LI=lignes(VT|VF,gz,D_,(lambda P:P[dr[P[:,0],P[:,1]]>4.])(np.argwhere(jouable[::12,::12])*12),72,E,45.,99);print('LIGNES de tir de plus de 45 m hors route : %.2f %% des directions'%(100*len(LI)/72/max(1,(jouable&(dr>4.))[::12,::12].sum())));P=np.argwhere(jouable[::8,::8])*8;best,bd,*_=vues(VT|VF,gz,D_,P,72,E,45.);b2=vues(VT,gz,D_,P,72,E,45.)[0];print('sans compter le feuillage des fourres : %.3f'%(b2>45).mean());dp=dr[P[:,0],P[:,1]];print('VUES au sol : part des places qui voient a plus de 45 m : %.3f (hors route %.3f), pire %.0f m'%((best>45).mean(),(best[dp>5]>45).mean(),best.max()));b=np.argsort(-best)[:8];print('  pires',[(round(u[tuple(P[q])]),round(v[tuple(P[q])]),round(float(best[q])),int(bd[q])*5) for q in b])
    dl=dro[P[:,0],P[:,1]]*0+99;dq=dro[P[:,0],P[:,1]];lo=best>45;zo={'sur la voie du train (moins de 3 m)':dl<3,'bord de la route (moins de 5 m)':(dq<5)&(dl>=3),'tout le reste':(dq>=5)&(dl>=3)};print('PAR ZONE :',' ; '.join('%s %.1f %% des places dont %.1f %% voient loin'%(k,100*w.mean(),100*lo[w].mean()) for k,w in zo.items()))
    from PIL import Image,ImageDraw
    im=np.full((NV,NU,3),(120,140,90),'u1');im[(couv(V)).T]=(60,60,60);im[(~D_).T]=(160,170,150);im[(abs(PB.dpiste(u,v))<.3).T]=(200,60,60);im[(BATm).T]=(230,190,140);im=Image.fromarray(im);d_=ImageDraw.Draw(im)
    for q in np.nonzero(lo)[0]: a,b=P[q];d_.ellipse([a-2,b-2,a+2,b+2],fill=(255,230,0) if dl[q]>=3 else (255,140,0))
    for q in np.nonzero(lo&(dl>=3))[0][::4]: a,b=P[q];t=2*math.pi*bd[q]/72;d_.line([a,b,a+best[q]/E*math.cos(t),b+best[q]/E*math.sin(t)],fill=(255,255,255))
    im.transpose(Image.FLIP_TOP_BOTTOM).save(D+'essai/vues_longues.png')
    del terre,VF;import gc;gc.collect()
    if RAPIDE: sys.exit()
    # ou l'on marche
    cor=VT.copy()
    cor[1:]|=VT[:-1];cor[:-1]|=VT[1:];cor[:,1:]|=VT[:,:-1];cor[:,:-1]|=VT[:,1:]
    cor[BATm]=VT[BATm]      # dans les batiments : la grille de 25 cm est trop grosse pour elargir encore les murs (escaliers prouves a 12,5 cm par essai_esc.py)
    cel=lambda a,b,c:(int((a-U0)/E),int((b-V0)/E),int(round((c-Z0)/E)));s=min(((a_,b_) for a_ in range(cel(-12,0,0)[0],cel(14,0,0)[0]) for b_ in range(cel(0,-20,0)[1],cel(0,-8,0)[1]) if not cor[a_-2:a_+3,b_-2:b_+3,gz[a_,b_]+1:gz[a_,b_]+8].any()),key=lambda q:abs(q[0]-cel(2,0,0)[0])+abs(q[1]-cel(0,-15,0)[1]));s=(s[0],s[1],int(gz[s[0],s[1]]));vu=inonde(VT,cor,*s,3);sg=vu.any(2);print('ATTEINT a pied : %.0f m2 au sol, %.0f %% du sol libre'%((sg&jouable).sum()*E*E,100*(sg&jouable).sum()/max(1,(jouable&~cor[SOLi[0],SOLi[1],gz+4]).sum())))
    def niveau(nom,cu,cv,r,z):
        i,j,k=cel(cu,cv,z);q=int(r/E);w=vu[max(0,i-q):i+q,max(0,j-q):j+q,k-1:k+2].any(2);return w.sum()*E*E
    def etages(t):
        print('ETAGES',t);[print('  %-9s'%n,' '.join('%.0f'%niveau(n,b['u'],b['v'],max(max(map(abs,p)) for p in b['P'])*.92,LB.ZB[n]+z) for z in b['Z'])) for n,b in PB.BAT.items()]
    etages('tout ouvert (m2 atteints, du sol au toit)')
    def bouche(l):
        c2=cor.copy()
        for a,b_,r in l: i,j,_=cel(a,b_,0);q=int(r/E);c2[i-q:i+q,j-q:j+q,:]=True
        return inonde(VT,c2,*s,3)
    # coffres : la case atteinte la plus proche, degagee
    W_=np.argwhere(vu).astype('i4');WP=W_.astype('f4')*E+np.array([U0+E/2,V0+E/2,Z0],'f4');CO=[]
    for a,b,c in LB.COF:
        q=np.hypot(WP[:,0]-a,WP[:,1]-b)+3*abs(WP[:,2]-c);o=np.argsort(q)[:400];ok=next((t for t in o if not cor[max(0,W_[t][0]-2):W_[t][0]+3,W_[t][1]-2:W_[t][1]+3,W_[t][2]+2:W_[t][2]+4].any()),o[0]);p=WP[ok];CO.append([round(float(p[0]),2),round(float(p[1]),2),round(float(p[2]),2),round(float(rng.uniform(0,360)))]);q[ok]>2.5 and print('  coffre loin de sa place',(a,b,c),p.round(1))
    print('COFFRES accessibles',len(CO))
    # places de coffres et d'armes, batiment par batiment, dos a un mur : [combien, x, y, z en cm, quart de tour, ...] pour m2_lieux.json
    CM={};NB=dict(hangar=2);ESC={};pt_=np.array(PT);import random as RD
    for n,b in PB.BAT.items():
        g=math.radians(b['a']);R2=RD.Random(len(n)*7);L_=[];par=[]
        for z in b['Z']:
            kz=int(round((LB.ZB[n]+z-Z0)/E));m=vu[:,:,max(0,kz-1):kz+2].any(2);w=np.argwhere(m);p=w*E+[U0+E/2,V0+E/2];x_=(p[:,0]-b['u'])*math.cos(g)+(p[:,1]-b['v'])*math.sin(g);y_=-(p[:,0]-b['u'])*math.sin(g)+(p[:,1]-b['v'])*math.cos(g);ok=PB.dpoly(p[:,0],p[:,1],PB.contour_b(n))<-.55;e_=ESC.get(n)
            if e_: ok&=np.hypot(x_-e_[0],y_-e_[1])>3.2
            i_=np.nonzero(ok)[0];i_=np.array([i for i in i_ if np.hypot(*(pt_-p[i]).T).min()>1.9],int);c_=[]
            for i in i_:
                a_,b__=w[i]
                if cor[a_-1:a_+2,b__-1:b__+2,kz+2:kz+5].any(): continue
                for r in range(4):
                    h=g+r*math.pi/2;dx,dy=-math.sin(h),math.cos(h);t=lambda s:VT[int(a_-dx*s/E),int(b__-dy*s/E),kz+2:kz+4].any()
                    if (t(.5) or t(.75)) and not any(VT[int(a_+dx*s/E),int(b__+dy*s/E),kz+2:kz+7].any() for s in(.5,.75,1.,1.25)): c_.append((float(x_[i]),float(y_[i]),float(z),r));break
            R2.shuffle(c_);par.append(c_)
        for tour in range(6):
            for c_ in par:
                q=next((q for q in c_ if all(math.dist(q[:2],o[:2])>3. or abs(q[2]-o[2])>2 for o in L_)),None)
                if q and len(L_)<14: L_.append(q)
        CM['entrepot_vd_'+n]=[NB.get(n,1)]+[t for q in L_ for t in(round(q[0]*100),round(q[1]*100),round(q[2]*100)+2,q[3])]
    json.dump(CM,open(D+'donnees/coffres_vd.json','w'));print('PLACES de coffres',{k[12:]:len(v)//4 for k,v in CM.items()},'coffres',sum(v[0] for v in CM.values()))
    if POSE or 'bots' in sys.argv:
        pas_=np.zeros(u.shape,bool);w=sg&(D_|pas_);M=W_[(W_[:,0]%3==0)&(W_[:,1]%3==0)&w[W_[:,0],W_[:,1]]];rng.shuffle(M);X=[];T={}
        Mp=M*E+[U0+E/2,V0+E/2,Z0];pr=(Mp[:,2]<-2.)&pas_[M[:,0],M[:,1]]       # d'abord dans les wagons, le passage, les etages : sinon le point du quai d'a cote les efface
        for q in inst:
            if q[0] in PB.ENTRE: a_=math.radians(q[4]);z_=(q[3] if q[3] is not None else sol(q[1],q[2],H));lx,ly,za,zb=PB.ENTRE[q[0]];X_,Y_=(Mp[:,0]-q[1])*math.cos(a_)+(Mp[:,1]-q[2])*math.sin(a_),-(Mp[:,0]-q[1])*math.sin(a_)+(Mp[:,1]-q[2])*math.cos(a_);pr|=(abs(X_)<lx)&(abs(Y_)<ly)&(Mp[:,2]-z_>za)&(Mp[:,2]-z_<zb)
        for n,b in PB.BAT.items(): pr|=(PB.dpoly(Mp[:,0],Mp[:,1],PB.contour_b(n))<-.4)&(Mp[:,2]>LB.ZB[n]+2.4)
        print('places de bots en priorite',int(pr.sum()));M=np.concatenate([M[pr],M[~pr]])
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
            for n,b in c[:6]:
                if tr(b)!=tr(a): li.append([min(a,b),max(a,b)]);pa[tr(a)]=tr(b)
        gr=np.bincount([tr(i) for i in range(len(X))]);ok=[gr[tr(i)]>=5 for i in range(len(X))];nv=np.cumsum(ok)-1;li=[[int(nv[a]),int(nv[b])] for a,b in li if ok[a] and ok[b]];X=X[ok]
        json.dump(dict(points=[[round(float(p[0]*E+U0+E/2),2),round(float(p[1]*E+V0+E/2),2),round(float(p[2]*E+Z0),2),2] for p in X],liens=li,coffres=CO,cloture=clo,garde=garde),open(D+'donnees/bots_vd.json','w'));pa=list(range(len(X)))
        def tr(i):
            while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
            return i
        for a,b in li: pa[tr(a)]=tr(b)
        gr=np.bincount([tr(i) for i in range(len(X))]);print('PRIORITE dedans',int(sum(1 for p in X if 0)));print('BOTS',len(X),'points',len(li),'liens, plus grand groupe',gr.max(),'isoles',int((gr[gr>0]<4).sum()),'groupes de moins de 4')
