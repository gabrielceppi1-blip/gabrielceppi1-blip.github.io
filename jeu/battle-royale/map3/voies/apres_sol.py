"""apres_sol.py : le terrain la ou il touche les routes, les rails, les ponts, l'eau et le bord des villes.
lisse(HF, K, bs, W) corrige HF sur place (appele par pose_neuf.py, partie 1). `python apres_sol.py` mesure avant et apres sur la map posee."""
import json,gzip,math,os,sys,time,numpy as np
from numba import njit
from scipy.ndimage import map_coordinates,gaussian_filter,label,binary_dilation,maximum_filter,minimum_filter
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';V=S+'voies/';N,R_=2561,1280;JX,JY,JR=165.,70.,822.
E_=.5;X0,Y0=JX-JR-6,JY+JR+6;M=int(2*(JR+6)/E_)+1        # trame fine : colonne = (x-X0)/E_, ligne = (Y0-y)/E_
@njit(cache=True)
def edt(m):
    """distance (m) a la case fausse la plus proche, 99 au plus ; legere en memoire"""
    n,q=m.shape;O=np.empty((n,q),np.float32);g=np.empty(max(n,q)+1);v=np.empty(max(n,q)+1,np.int64);f=np.empty(max(n,q))
    for i in range(n):
        d=99.
        for j in range(q): d=0. if not m[i,j] else min(99.,d+1);O[i,j]=d
        d=99.
        for j in range(q-1,-1,-1): d=0. if not m[i,j] else min(99.,d+1);O[i,j]=min(O[i,j],d)
    for j in range(q):
        for i in range(n): f[i]=O[i,j]*O[i,j]
        k=0;v[0]=0;g[0]=-1e18;g[1]=1e18
        for i in range(1,n):
            s=((f[i]+i*i)-(f[v[k]]+v[k]*v[k]))/(2*i-2*v[k])
            while s<=g[k]: k-=1;s=((f[i]+i*i)-(f[v[k]]+v[k]*v[k]))/(2*i-2*v[k])
            k+=1;v[k]=i;g[k]=s;g[k+1]=1e18
        k=0
        for i in range(n):
            while g[k+1]<i: k+=1
            O[i,j]=min(99.,math.sqrt((i-v[k])**2+f[v[k]]))
    return O
@njit(cache=True)
def _trame(P,I,HA,BA,X0,Y0,E,M):
    for t in range(len(I)//3):
        a,b,c=I[t*3],I[t*3+1],I[t*3+2];ax,ay,ah=P[a,0],-P[a,2],P[a,1];bx,by,bh=P[b,0],-P[b,2],P[b,1];cx,cy,ch=P[c,0],-P[c,2],P[c,1]
        d=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if abs(d)<1e-7: continue
        u1=bh-ah;v1=ch-ah;gx=(u1*(cy-ay)-v1*(by-ay))/d;gy=(v1*(bx-ax)-u1*(cx-ax))/d
        if gx*gx+gy*gy>3.: continue
        j0=max(0,int(math.ceil((min(ax,bx,cx)-X0)/E)));j1=min(M-1,int((max(ax,bx,cx)-X0)/E));i0=max(0,int(math.ceil((Y0-max(ay,by,cy))/E)));i1=min(M-1,int((Y0-min(ay,by,cy))/E))
        for i in range(i0,i1+1):
            y=Y0-i*E
            for j in range(j0,j1+1):
                x=X0+j*E;w1=((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/d;w2=((bx-ax)*(y-ay)-(x-ax)*(by-ay))/d
                if w1<-1e-4 or w2<-1e-4 or w1+w2>1.0001: continue
                h=ah+gx*(x-ax)+gy*(y-ay)
                if h>HA[i,j]: HA[i,j]=h
                if h<BA[i,j]: BA[i,j]=h
def trames(d,choix):
    """d = dossier des formes ; choix(f) -> nom de trame ou None. Rend {nom:(haut,bas)} ; -999 / 999 = rien."""
    J=json.load(open(d+'m2_voies.json'));B=gzip.open(d+'m2_voies.bin.gz').read();O={}
    for f in J:
        c=choix(f)
        if c is None or not f['ni']: continue
        if c not in O: O[c]=(np.full((M,M),-999.,'f4'),np.full((M,M),999.,'f4'))
        w=4 if f['nv']>65535 else 2;P=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);_trame(P,np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).astype('i8'),*O[c],X0,Y0,E_,M)
    return O
fin_x=lambda j:X0+np.asarray(j)*E_
fin_y=lambda i:Y0-np.asarray(i)*E_
def agrandit(H):      # sol au metre -> trame fine (bilineaire)
    j=(X0+R_)+np.arange(M)*E_;i=(R_-Y0)+np.arange(M)*E_;i0,j0=np.floor(i).astype(int),np.floor(j).astype(int);t=(i-i0).astype('f4')[:,None];s=(j-j0).astype('f4')[None];h=H.astype('f4');A=h[i0][:,j0]*(1-s)+h[i0][:,j0+1]*s;A*=(1-t);A+=t*(h[i0+1][:,j0]*(1-s)+h[i0+1][:,j0+1]*s);return A
CERCLE=(lambda a:np.hypot(a[None]-(JR+6),(JR+6)-a[:,None])<JR)(np.arange(M,dtype='f4')*E_)
def amas(m,v,k=3.,mini=2):
    """regroupe les cellules d'une trame fine : [(combien, pire, x, y)]"""
    l,n=label(binary_dilation(m,np.ones((3,3)),iterations=int(k)))
    if not n: return []
    i=np.flatnonzero(m);g=l.ravel()[i];w=v.ravel()[i];o=[]
    r=np.argsort(g,kind='stable');i,g,w=i[r],g[r],w[r];c=np.flatnonzero(np.r_[1,np.diff(g)]);
    for a,b in zip(c,np.r_[c[1:],len(g)]):
        if b-a<mini: continue
        k_=a+int(np.argmax(np.abs(w[a:b])));y,x=divmod(int(i[k_]),M);o.append((int(b-a),round(float(w[k_]),2),round(float(fin_x(x)),1),round(float(fin_y(y)),1)))
    return sorted(o,key=lambda a:-abs(a[1]))
TENU=V+'tenu_sol.npz';PRET=S+'final/etat/pret/'
def nom_neuf(f):
    n=f['n'].split()[0]
    return 'route' if n in('chaussee','ballast','platelage') else None
def tenu():
    """ce qui est deja bati dans les villes et que le sol ne doit pas quitter : dalles, batiments, murs, gros objets -> tenu_sol.npz (a refaire si une ville change : python apres_sol.py tenu)"""
    from PIL import Image,ImageDraw
    n_=trames(V+'o/',nom_neuf)['route'][0]>-900
    def ch(f):
        n=f['n'].split()[0]
        if n in('dalle','bordure','chaussee') and f.get('lieu') and f.get('lieu')!='ROUTES': return 'dalle'
        if n in('chaussee','ballast','platelage'): return 'vieux'
    O=trames(PRET,ch);ha,ba=O['vieux'];v=np.where((ha>-900)&~n_,np.where(ha-ba>2,ba,ha),-999.).astype('f4');d=O['dalle'][0];k=np.maximum(d,-999);I=Image.new('L',(N,N));D=ImageDraw.Draw(I);dm=json.load(open(S+'plein/dims.json'));C=json.load(open(PRET+'m2_carte.json'));nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere')
    def pose(n,x,y,t,e=1.):
        if n not in dm: return
        a,b=dm[n][:2]
        L_=sorted((b[0]-a[0],b[1]-a[1]));petit=n.startswith(('gu_','ca_panneau','ca_affiche','ca_tournesols','barriere','feu_','mo_')) or 'mur' not in n and (L_[0]*e<2.2 or L_[1]*e<3.5)      # ce qui est petit suit le sol tout seul
        if petit or L_[1]*e<2.4 or not(-1280<x<1280 and -1280<y<1280): return
        for s in(1,-1):
            c_,s_=math.cos(math.radians(t)),s*math.sin(math.radians(t));D.polygon([(x+u*e*c_-w*e*s_+R_,R_-(y+u*e*s_+w*e*c_)) for u,w in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],fill=1,outline=1)
    for b in C['bat']: pose(b['n'],b['x'],b['y'],b['tour'])
    for G_ in(C['inst'],C['details31']):
        for n,L in G_.items():
            if not n.startswith(nat):
                for q in L: pose(n,q[0],q[1],q[3],q[4] if len(q)>4 and isinstance(q[4],(int,float)) and .1<q[4]<10 else 1.)
    np.savez_compressed(TENU,vieux=v,dalle=d,objets=np.asarray(I)>0);print('tenu : dalles',int((d>-900).sum()/4),'m2, vieilles rues',int((v>-900).sum()/4),'m2, objets',int((np.asarray(I)>0).sum()),'m2')
@njit(cache=True)
def _relache(H,I,J,P,it):
    """pente au plus P partout ou c'est libre ; ce qui depasse se partage entre voisins"""
    n=len(I);D=((-1,0,1.),(1,0,1.),(0,-1,1.),(0,1,1.),(-1,-1,1.41421),(1,1,1.41421),(-1,1,1.41421),(1,-1,1.41421))
    for t in range(it):
        for q in range(n):
            k=q if t%2==0 else n-1-q;i,j,p=I[k],J[k],P[k];h=H[i,j];s=0.
            for a,b,d in D:
                e=H[i+a,j+b]-h
                if e>p*d: s+=e-p*d
                elif e<-p*d: s+=e+p*d
            H[i,j]=h+s*.19
@njit(cache=True)
def _visible(ha,ba,vx,da):
    """la chaussee qu'on voit (neuve, sinon vieille), -999 = rien ; negatif de couverture : la dalle de la ville passe dessus"""
    n,m=ha.shape;c=np.zeros((n,m),np.bool_)
    for i in range(n):
        for j in range(m):
            v=ha[i,j]
            if v>-900:
                if v-ba[i,j]>2: v=ba[i,j]
            else: v=vx[i,j]
            ha[i,j]=v;c[i,j]=v>-900 and not da[i,j]>v-.05
    return c
@njit(cache=True)
def _colle(H,L,F,X,B,vis,i0,j0,E,it):
    """les points de chaussee X (ligne, colonne de la trame fine) : le sol passe dessous ; B = bord, le sol ne descend pas a plus de 12 cm"""
    n=len(X);nb=0
    for t in range(it):
        nb=0
        for q in range(n):
            a,b=X[q,0],X[q,1];y=i0+a*E;x=j0+b*E;i,j=int(y),int(x);t_,s_=y-i,x-j;w=((1-t_)*(1-s_),(1-t_)*s_,t_*(1-s_),t_*s_);c=((i,j),(i,j+1),(i+1,j),(i+1,j+1));g=0.;W=0.
            for k in range(4):
                if w[k]>0:
                    g+=w[k]*H[c[k]]
                    if L[c[k]]: W+=w[k]*w[k]
            e=g-vis[a,b]
            if e>-.03: e+=.05
            elif B[q] and e<-.25: e+=.12
            else: continue
            if W<1e-6: continue
            nb+=1
            for k in range(4):
                if w[k]>0 and L[c[k]]: H[c[k]]-=e*w[k]/W;F[c[k]]=1
    return nb
def pas(H):
    P=np.pad(H,1,mode='edge').astype('f4');o=np.zeros(H.shape,'f4');n,m=H.shape
    for a,b in((0,1),(1,0),(1,1),(1,-1)): np.maximum(o,np.abs(P[1+a:n+1+a,1+b:m+1+b]-P[1-a:n+1-a,1-b:m+1-b])/(1. if a*b==0 else 1.41421),out=o)
    return o
def contexte(bs,W):
    """ce que lisse et la mesure partagent"""
    z=np.load(TENU);vis,ba=trames(V+'o/',nom_neuf)['route'];m=int(X0+R_);n0=int(R_-Y0);h=(M+1)//2;rn=np.zeros((N,N),bool);rn[n0:n0+h,m:m+h]=vis[::2,::2]>-900;da=z['dalle'];couv=_visible(vis,ba,z['vieux'],da);del ba
    sd=np.where(bs,np.minimum(edt(bs),99),-np.minimum(edt(~bs),99)).astype('f4');hp=np.full((N,N),999.,'f4')      # hauteur du tablier, a 2,5 m autour des ponts
    for w in W:
        p=np.array(w['P'])*[1,-1];r=w['l']/2+2.5;q=int(r)+1
        rond=np.hypot(*np.mgrid[-q:q+1,-q:q+1])<=r
        for (x,y),c,h_ in zip(p,w['f'],w['h']):
            if c=='0' or not(-1270<x<1270 and -1270<y<1270): continue
            i,j=int(round(R_-y)),int(round(x+R_));t=hp[i-q:i+q+1,j-q:j+q+1];t[rond]=np.minimum(t[rond],h_)
    ro=np.zeros((N,N),bool);dal=np.zeros((N,N),bool);ro[n0:n0+h,m:m+h]=vis[::2,::2]>-900;dal[n0:n0+h,m:m+h]=da[::2,::2]>-900
    return dict(vis=vis,couv=couv,sd=sd,hp=hp,pont=hp<900,ro=ro,neuve=rn,dal=binary_dilation(dal),obj=binary_dilation(z['objets']))
def lisse(HF,K,bs,W,c=None,parle=True,ville=False):
    """corrige HF sur place. W = voies neuves (o/m2_reseau.json). ville=True : aussi le bas-cote (4 m) des routes neuves au coeur des villes, a plus de 6 m du bord."""
    t0=time.time();c=c or contexte(bs,W);sd,hp=c['sd'],c['hp'];av=HF.astype('f4');y=(R_-np.arange(N))[:,None];x=(np.arange(N)-R_)[None];ce=np.hypot(x-JX,y-JY)<JR+4
    z=np.load(V+'base.npz');dr=z['dr'];eau=z['eau'];lit=(dr<5)|((eau>0)&(dr>16.5)&(HF<eau+.1));del z,eau
    # 1. l'ourlet des villes (6 m) : le talus du constructeur y revient, la ou rien n'est bati
    H1=np.fromfile(V+'t/H1.f32','<f4').reshape(N,N);rive=(sd>0)&(sd<=6)&~c['dal']&~c['obj']&ce;w=np.clip((6.6-sd)/2,0,1)*rive
    if ville: d=edt(~c['neuve']);cote=(sd>0)&(d<=4.5)&~c['dal']&~c['obj']&ce;w=np.maximum(w,np.clip((5-d)/2,0,1)*cote);rive|=cote;del d,cote
    m=w>0;HF[m]+=(H1[m]-HF[m])*w[m];del H1
    libre=ce&((sd<=0)|rive)&~lit&~c['dal']&~c['obj']
    # la terre plus haute que le tablier, aux deux bouts d'un pont : redescend ; le reste sous un pont ne bouge pas
    haut=libre&(hp<900)&(HF>hp-.12);HF[haut]=hp[haut]-.12;fait=np.zeros((N,N),bool);fait[haut]=1;pont=(hp<900);libre&=~(pont&(HF<hp-1.5))
    # 2. le sol passe sous les chaussees et ne quitte pas leur bord
    v=c['couv'];bord=v&(minimum_filter(v.astype('u1'),3)==0);pf=np.repeat(np.repeat(pont[int(R_-Y0):int(R_-Y0)+(M+1)//2,int(X0+R_):int(X0+R_)+(M+1)//2],2,0),2,1)[:M,:M];X=np.argwhere(v&CERCLE).astype('i4');B=(bord&~pf)[X[:,0],X[:,1]];peut=ce&((sd<=6)|rive)&~c['dal']&~c['obj'];del bord,pf
    colle=lambda it:_colle(HF,peut,fait,X,B,c['vis'],R_-Y0,X0+R_,E_,it)
    colle(25)
    # 3. les marches au bord des villes, et les falaises collees a une route : le terrain s'etale
    for tour,(p,it) in enumerate(((.58,500),(.75,250))):
        s=pas(HF);dro=edt(~c['ro']).astype('f4');d=((np.abs(sd)<=5)&(s>1.5)|(s>3.0)&(dro<15)&(sd<0))&ce&(HF>-.6);d|=binary_dilation(haut)&(s>1.5)&~haut;h=np.where(d,s,0);r=np.zeros((N,N),'f4')
        for q in(6,12,18,24): r=np.maximum(r,(maximum_filter(h,2*q+1)*2.2+3>q)*maximum_filter(d,2*q+1)*q)
        a=(edt(~d)<=r)&libre&~binary_dilation(c['ro'],np.ones((3,3)))&~fait;a[:2]=a[-2:]=0;a[:,:2]=a[:,-2:]=0;I,J=np.nonzero(a);_relache(HF,I,J,np.full(len(I),p),it);n=colle(20)
        if parle: print('   tour',tour+1,'marches',int(d.sum()),'m2, terrain repris',len(I),'m2, points de chaussee encore faux',n,round(time.time()-t0,1),'s')
    HF[~ce]=av[~ce];HF[lit]=np.minimum(HF[lit],av[lit])
    if parle: e=np.abs(HF-av);print('   change',int((e>.05).sum()),'m2, plus de 1 m',int((e>1).sum()),'m2, au plus',round(float(e.max()),1),'m ; dans les villes a plus de 6 m du bord :',int(((e>1e-3)&(sd>6.01)).sum()),'; lit de riviere :',int(((e>1e-3)&(dr<5)&~(c['ro'])).sum()))
    return HF
def mesure(H,c,W,detail=8,mots=''):
    """les quatre defauts, comptes par endroit"""
    A=[(w,np.array(w['P'])*[1,-1]) for w in W];TA=cKDTree(np.concatenate([p for _,p in A]));NW=np.concatenate([np.full(len(p),k) for k,(w,p) in enumerate(A)]);G=agrandit(H);v=c['couv']&CERCLE;e=np.where(v,G-c['vis'],0).astype('f4');sd=c['sd'];O={}
    pf=np.zeros((M,M),bool);q=c['pont'][int(R_-Y0):int(R_-Y0)+(M+1)//2,int(X0+R_):int(X0+R_)+(M+1)//2];pf[:]=np.repeat(np.repeat(q,2,0),2,1)[:M,:M];bord=v&(minimum_filter(c['couv'].astype('u1'),3)==0)&~pf
    O['terre qui passe a travers la chaussee (> 5 cm)']=amas(v&(e>.05),e);O['bord de chaussee en l air (> 35 cm)']=amas(bord&(e<-.35),e);del G,e,bord,pf
    s=pas(H);vx=np.load(V+'pas_vieux.npy',mmap_mode='r');y=(R_-np.arange(N))[:,None];x=(np.arange(N)-R_)[None];ce=(np.hypot(x-JX,y-JY)<JR)&(H>-.6);dro=edt(~c['ro'])
    def am(m):
        l,n=label(binary_dilation(m,np.ones((3,3)),iterations=2));I=np.argwhere(m);g=l[m];w=s[m];o=[]
        r=np.argsort(g,kind='stable');I,g,w=I[r],g[r],w[r];z=np.flatnonzero(np.r_[1,np.diff(g)]) if len(g) else []
        for a,b in zip(z,np.r_[z[1:],len(g)] if len(g) else []): k=a+int(np.argmax(w[a:b]));o.append((int(b-a),round(float(w[k]),2),int(I[k][1]-R_),int(R_-I[k][0])))
        return sorted(o,key=lambda a:-a[0]*a[1])
    b=(np.abs(sd)<=4)&ce;ne=vx<.75*s
    O['marche neuve au bord d une ville (> 1,2 m sur 2 m)']=am(b&(s>1.2)&ne);O['   dont raides (> 2 m sur 2 m)']=am(b&(s>2.)&ne);O['   dont falaises (> 3 m sur 2 m)']=am(b&(s>3.)&ne);O['marche deja la dans l ancienne map']=am(b&(s>1.2)&~ne);O['falaise hors ville a moins de 15 m d une route (> 3 m sur 2 m)']=am((sd<-4)&ce&(s>3.)&(dro<15)&ne)
    for t,L in O.items():
        print(mots,t,':',len(L),'endroits,',int(sum(a[0] for a in L)*(E_*E_ if 'chaussee' in t else 1)),'m2')
        for a in L[:detail]: print('      ',a,W[NW[TA.query(a[2:])[1]]]['nom'])
    return O
def mesure_eau(H,C,W,detail=8,mots=''):
    """la riviere comme ile27.js la dessine (de rive a rive, 26 m au plus), le lac, la mer ; ce qui est dedans"""
    lit_=lambda x,y:map_coordinates(H,[R_-np.asarray(y,float),np.asarray(x,float)+R_],order=1,mode='nearest');r=np.array(C['riviere']);O={k:[] for k in('riviere : bord d eau en l air','lac : bord d eau en l air','route au sol sous l eau','batiment dans l eau','quai mange par le sol')};EA=np.full((N,N),-99.,'f4')
    dd=np.arange(1,26.01,.5);NIV={}
    for i in range(len(r)):
        a,b=r[max(0,i-1)],r[min(len(r)-1,i+1)];l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;s=np.array([(b[1]-a[1])/l,-(b[0]-a[0])/l]);z=max(r[i][2],.004)
        for k in(-1,1):
            h=lit_(r[i][0]+s[0]*dd*k,r[i][1]+s[1]*dd*k);t=np.flatnonzero(h>=z+.25);d=(dd[t[0]] if len(t) else 26.);fin=float(lit_([r[i][0]+s[0]*(d+1.2)*k],[r[i][1]+s[1]*(d+1.2)*k])[0])
            if math.hypot(r[i][0]-JX,r[i][1]-JY)<JR and fin<z-.1 and z>.05: NIV[round(r[i][0]+s[0]*d*k,1),round(r[i][1]+s[1]*d*k,1)]=z;O['riviere : bord d eau en l air'].append((1,round(z-fin,2),round(r[i][0]+s[0]*d*k,1),round(r[i][1]+s[1]*d*k,1)))
            for u in np.arange(0,d+.6,.7):
                p,q=int(round(R_-r[i][1]-s[1]*u*k)),int(round(r[i][0]+s[0]*u*k+R_))
                if not(2<p<N-2 and 2<q<N-2): break
                EA[max(0,p-1):p+2,max(0,q-1):q+2]=np.maximum(EA[max(0,p-1):p+2,max(0,q-1):q+2],z)
    from PIL import Image,ImageDraw
    for l in C['lacs']:
        c=np.array(l['contour']);n=np.roll(c,-1,0)-np.roll(c,1,0);n/=np.hypot(*n.T)[:,None]+1e-9;n=np.stack([n[:,1],-n[:,0]],1);ai=np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1]);n=n if ai>0 else -n;q=c+n*4;h=lit_(q[:,0],q[:,1])
        for (x,y),v in zip(q,h):
            if v<l['niveau']-.1: NIV[round(float(x),1),round(float(y),1)]=l['niveau'];O['lac : bord d eau en l air'].append((1,round(l['niveau']-float(v),2),round(float(x),1),round(float(y),1)))
        I=Image.new('L',(N,N));ImageDraw.Draw(I).polygon([(x+R_,R_-y) for x,y in q],fill=1);LAC=np.where(np.asarray(I)>0,l['niveau'],-99.);AU={}
        for a in O['riviere : bord d eau en l air']: AU[a[2:4]]=LAC
        for a in O['lac : bord d eau en l air']: AU[a[2:4]]=EA
        RIV=EA;EA=np.maximum(EA,LAC)
    EA=np.where((H<0)&(EA<-50),0,EA);f=lambda F,x,y:F[np.clip(np.round(R_-np.asarray(y)).astype(int),0,N-1),np.clip(np.round(np.asarray(x)+R_).astype(int),0,N-1)]
    def sec(a):      # manque sous le bord, une fois comptee l'eau voisine (4 m)
        i,j=int(round(R_-a[3])),int(round(a[2]+R_));fin=NIV[a[2:4]]-a[1];return NIV[a[2:4]]-max(fin,float(AU[a[2:4]][max(0,i-4):i+5,max(0,j-4):j+5].max()))
    for k in list(O)[:2]:      # le bord touche une autre eau presque au meme niveau : rien ne flotte
        O[k]=[a+(round(float(f(np.maximum(EA,H),a[2],a[3])),1),) for a in O[k] if sec(a)>.12]
    for w in W:
        p=np.array(w['P'])*[1,-1];g=np.array([c=='0' for c in w['f']])&(np.hypot(p[:,0]-JX,p[:,1]-JY)<JR);e=f(EA,*p.T)-np.array(w['h']);k=np.flatnonzero(g&(e>-.15))
        if len(k): j=k[np.argmax(e[k])];O['route au sol sous l eau'].append((len(k),round(float(e[j]),2),round(float(p[j][0]),1),round(float(p[j][1]),1),w['nom']))
    dm=json.load(open(S+'plein/dims.json'))
    for b in C['bat']:
        e=float(f(EA,b['x'],b['y']))-b['z']-dm[b['n']][1][2]*0
        if e>.1 and math.hypot(b['x']-JX,b['y']-JY)<JR: O['batiment dans l eau'].append((1,round(e,2),round(b['x']),round(b['y']),b['n']))
    for n,L in C['inst'].items():
        if 'quai' not in n or n not in dm: continue
        a,b=dm[n][:2]
        for q in L:
            t=math.radians(q[3]);u=np.array([(x,y) for x in np.linspace(a[0]+.4,b[0]-.4,7) for y in np.linspace(a[1]+.4,b[1]-.4,5)]);x=q[0]+u[:,0]*math.cos(t)-u[:,1]*math.sin(t);y=q[1]+u[:,0]*math.sin(t)+u[:,1]*math.cos(t);e=lit_(x,y)-(q[2]+b[2])
            if (e>.05).sum()>2: O['quai mange par le sol'].append((int((e>.05).sum()),round(float(e.max()),2),round(q[0]),round(q[1]),n))
    for t,L in O.items():
        print(mots,t,':',len(L))
        for a in sorted(L,key=lambda a:-a[1])[:detail]: print('      ',a)
    return O
def mesure_ponts(H,W,d,mots=''):
    """on roule sur chaque pont, 14 m avant et apres, trois files : marche de plus de 15 cm, trou, et le raccord du sol sous le bout"""
    T_=trames(d,lambda f:'p' if f['n'].split()[0] in('chaussee','platelage','ballast','passerelle') else 'a' if f['n'].split()[0]=='acier' else None);AC=T_['a'][0];T_=T_['p'][0];lit_=lambda x,y:float(map_coordinates(H,[[R_-y],[x+R_]],order=1)[0])
    for w in W:
        p=np.array(w['P'])*[1,-1];h=np.array(w['h']);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;m=np.stack([-t[:,1],t[:,0]],1)
        for a,b in w['ponts']:
            s=np.arange(max(0,a-14),min(len(p)-1,b+14)+.01,.5);k=np.arange(len(p));pire=[]
            for u in((0,-.9,.9) if w['rail'] else (0,-.32*w['l'],.32*w['l'])):
                q=np.stack([np.interp(s,k,p[:,c]+m[:,c]*u) for c in(0,1)],1);hs=np.interp(s,k,h);v=T_[np.round((Y0-q[:,1])/E_).astype(int),np.round((q[:,0]-X0)/E_).astype(int)];g=np.array([lit_(*c) for c in q]);ac=AC[np.round((Y0-q[:,1])/E_).astype(int),np.round((q[:,0]-X0)/E_).astype(int)] if w['rail'] else v;trou=(v<-900)&(np.abs(ac-hs)>.7);v=np.where((v<-900)&~trou,hs,v);sol=np.where(trou,g,np.maximum(v,g));e=(sol-hs);st=np.abs(np.diff(e))
                for i in np.flatnonzero(st>.15): pire.append(('marche',round(float(st[i]),2),round(float(q[i][0]),1),round(float(q[i][1]),1),'a %.0f m du bout'%min(abs(s[i]-a),abs(s[i]-b))))
                for i in np.flatnonzero(trou&(hs-g>.4)): pire.append(('trou',round(float(hs[i]-g[i]),2),round(float(q[i][0]),1),round(float(q[i][1]),1),'a %.0f m du bout'%min(abs(s[i]-a),abs(s[i]-b))))
                for i in np.flatnonzero(~trou&(g>v+.05)): pire.append(('terre',round(float(g[i]-v[i]),2),round(float(q[i][0]),1),round(float(q[i][1]),1),'a %.0f m du bout'%min(abs(s[i]-a),abs(s[i]-b))))
            print(mots,w['nom'],a,b,'%.0f m'%((b-a)*w['ds']),'defauts',len(pire),sorted(pire,key=lambda a:-a[1])[:4])

if __name__=='__main__':
    import resource
    t0=time.time();C=json.load(open(PRET+'m2_carte.json'));C={k:C[k] for k in('riviere','lacs','bat','inst')};W=json.load(open(V+'o/m2_reseau.json'))['W']
    if 'tenu' in sys.argv or not os.path.exists(TENU): tenu()
    z=np.load(V+'base.npz');bs=z['bs'];HF=z['HN'];H=np.fromfile(V+'t/H1.f32','<f4').reshape(N,N);m=~(bs&(np.fromfile(V+'t/masque.u8','u1')[::4].reshape(N,N)==0));HF[m]=H[m];del H,m,z;c=contexte(bs,W);WP=json.load(open(PRET+'m2_reseau.json'))['W']
    mesure(HF,c,W,0,'AVANT');mesure_eau(HF,C,WP,0,'AVANT');lisse(HF,None,bs,W,c=c,ville='ville' in sys.argv);np.save(V+'_HF.npy',HF.astype('f4'));mesure(HF,c,W,10,'APRES');del c;mesure_eau(HF,C,WP,10,'APRES');mesure_ponts(HF,WP,PRET,'APRES');print(round(time.time()-t0,1),'s, au plus',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3),'Mo')
