"""Ce qui sert à chercher et vérifier une place de véhicule : sol, routes, tout ce qui est posé (vrais triangles de final/flotte.py)."""
import sys,json,math,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=S+'final/'
def ouvre(pret):
    """g : sol H, modèles KIT, col(), tourne() ; g['C'] = m2_carte.json."""
    av=sys.argv;sys.argv=['flotte',pret,'0,0','1'];g={'__name__':'x'}
    try: exec(compile(open(F+'flotte.py').read().split('\nIN=[')[0].replace('@njit(cache=True)','@njit'),'f','exec'),g)
    finally: sys.argv=av
    H=g['H'];n,R=H.shape[0],1280.
    def sol(x,y):
        i=np.clip((np.asarray(x)+R),0,n-1.001);j=np.clip((R-np.asarray(y)) if g.get('NORD') else (np.asarray(y)+R),0,n-1.001);a=i.astype(int);b=j.astype(int);u,v=i-a,j-b
        return (H[b,a]*(1-u)+H[b,a+1]*u)*(1-v)+(H[b+1,a]*(1-u)+H[b+1,a+1]*u)*v
    g['sol']=sol;g['P']=[(n_,q) for n_,O in g['C']['inst'].items() if n_ in g['KIT'] for q in O];g['XY']=np.array([q[:2] for _,q in g['P']]);g['CO']={}
    return g
GAB={'quad':(.65,1.15),'pickup':(1.0,2.5),'gros':(1.4,3.6)}
def prepare(g,pret):
    """Routes (x, y nord), arbres, lacs."""
    g['NORD']=1;R=json.load(open(pret+'m2_reseau.json'));g['R']=[(w,np.array(w['P'])*[1,-1],np.array(w['h'])) for w in R['W']]
    g['A']=np.array([q[:2]+[.9 if n[:5] in('arbre','sapin') else .6] for n,O in g['C']['inst'].items() if n.startswith(('arbre','sapin','souche','buisson')) for q in O])
    g['BORD']=[(p[:,0],p[:,1],w['l']/2) for w,p,_ in g['R']]
def boite(x,y,a,hw,av,ar):
    """Points d'un rectangle : av devant, ar derrière, hw de chaque côté. a = angle du jeu (0 = nord, sens direct)."""
    r=math.radians(a);d=np.array([-math.sin(r),math.cos(r)]);k=np.array([d[1],-d[0]]);u=np.linspace(-ar,av,max(3,int((av+ar)/.3)));v=np.linspace(-hw,hw,max(3,int(2*hw/.3)));U,V=np.meshgrid(u,v)
    return x+U.ravel()*d[0]+V.ravel()*k[0],y+U.ravel()*d[1]+V.ravel()*k[1]
def pris(g,x,y,rayon):
    """Grille de 25 cm : vrai là où quelque chose de posé occupe la hauteur d'une voiture."""
    n=int(rayon*8);o=np.zeros((n,n),bool)
    for i in np.where(np.hypot(*(g['XY']-[x,y]).T)<rayon+45)[0]:
        m,q=g['P'][i]
        if m not in g['CO']:
            try: g['CO'][m]=g['col'](m)
            except ValueError: print('illisible',m,g['KIT'][m][0][-40:]);g['CO'][m]=np.zeros((0,3,3))
        if not len(g['CO'][m]): continue
        t=g['tourne'](g['CO'][m],q);t=t[(np.abs(t[...,0]-x).min(1)<rayon)&(np.abs(t[...,1]-y).min(1)<rayon)|(np.ptp(t[...,0],1)>rayon)|(np.ptp(t[...,1],1)>rayon)]
        for T in t:
            l=max(np.linalg.norm(T[1]-T[0]),np.linalg.norm(T[2]-T[0]),np.linalg.norm(T[2]-T[1]));k=int(min(90,max(1,l/.22)));a,b=np.mgrid[0:k+1,0:k+1];w=a+b<=k;a,b=a[w]/k,b[w]/k
            p=T[0]+a[:,None]*(T[1]-T[0])+b[:,None]*(T[2]-T[0]);h=g['sol'](p[:,0],p[:,1]);w=(p[:,2]>h+.3)&(p[:,2]<h+2.7);X=((p[w,0]-x+rayon)*4).astype(int);Y=((p[w,1]-y+rayon)*4).astype(int);w=(X>=0)&(Y>=0)&(X<n)&(Y<n);o[X[w],Y[w]]=True
    return o,x-rayon,y-rayon
def libre(g,O,kind,x,y,a,tout=True):
    """'' si la place est bonne, sinon la raison. O : pris() autour."""
    hw,hl=GAB[kind];o,ox,oy=O;X,Y=boite(x,y,a,hw+.4,hl+4,hl+.5);i=((X-ox)*4).astype(int);j=((Y-oy)*4).astype(int);n=o.shape[0];w=(i>=0)&(j>=0)&(i<n)&(j<n)
    if o[i[w],j[w]].any(): return 'objet'
    A=g['A'];p=A[np.hypot(A[:,0]-x,A[:,1]-y)<hl+6]
    if len(p) and (np.hypot(X[:,None]-p[:,0],Y[:,None]-p[:,1])<p[:,2]).any(): return 'arbre'
    X,Y=boite(x,y,a,hw,hl,hl);h=g['sol'](X,Y)
    if h.min()<1.2: return 'eau'
    if np.ptp(h)>(.45 if kind=='quad' else .8): return 'pente'
    if tout:
        for bx,by,l in g['BORD']:
            if (np.hypot(bx-x,by-y)<l+hw+hl).any() and (np.hypot(X[:,None]-bx,Y[:,None]-by)<l-.02).any(): return 'route'
    return ''
