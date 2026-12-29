"""plan_ml.py : le plan cote de MORTE-LUNE (manoir), repere local (u, v) centre sur le lieu, tour du plan3 ; (x, y) = repere du manoir (x le long de la facade, y vers le jardin).
`py.sh plan_ml.py` : distances aux routes, lignes de tir a plat, dessin plan.png"""
import json,math,os,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/manoir/';NOM='MORTE-LUNE'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM)
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def tourne(P,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
MA=(-9.,2.,-6.);M=lambda x,y:tourne([(x,y)],*MA)[0]      # le manoir : place et tour ; M passe du repere du manoir au repere du lieu
def rond(r,n,k=0.): return [(r*math.cos(2*math.pi*(i+k)/n),r*math.sin(2*math.pi*(i+k)/n)) for i in range(n)]
def _p2(x,y,a,**k): q=M(x,y);return dict(u=q[0],v=q[1],a=MA[2]+a,**k)      # tout est range sur les axes du manoir
# nom : place, tour, contour au sol (sens direct), hauteur des niveaux
BAT={
 'manoir':dict(u=MA[0],v=MA[1],a=MA[2],P=[(-24,-11),(-16,-11),(-16,-6),(16,-6),(16,-11),(24,-11),(24,8),(16,8),(16,6),(-16,6),(-16,8),(-24,8)],Z=[1.,5.4,9.4,12.8]),
 'orangerie':_p2(45,33,0,P=rc(-13,13,-4.2,4.2),Z=[.3]),
 'ecuries':_p2(45,-22,0,P=[(-15,-4.5),(15,-4.5),(15,13),(7,13),(7,4.5),(-15,4.5)],Z=[.15,3.9]),
 'remise':_p2(70.5,-17.5,180,P=rc(-8.5,8.5,-4.8,4.8),Z=[.15,3.6]),
 'pigeonnier':_p2(-43.3,20,0,P=rond(4.4,12,.5),Z=[.2,3.6,6.8,10.]),
 'gardien':_p2(13,-40,-90,P=rc(-4.6,4.6,-3.6,3.6),Z=[.2,3.3,6.1]),
 'jardinier':_p2(70,32.2,0,P=rc(-5.4,5.4,-3.4,3.4),Z=[.2,3.2]),
 'lavoir':_p2(46,3.4,180,P=rc(-4.2,4.2,-2.5,2.5),Z=[.15]),
 'gloriette':_p2(69.5,9.5,0,P=rond(3.1,8,.5),Z=[.5])}
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
ENCEINTE=[(-62.5,21),(-63.,-8),(-61.,-28),(-53.,-41),(-40.,-53),(-33.,-57.),(-22.,-55.5),(-2.,-49.),(20,-42.5),(36,-41),(52,-43.5),(65,-46),(76,-33),(77.5,-10),(77,14),(75,34),(66,48),(52,55.5),(24,55),(0,56),(-24,48),(-42,41.5),(-55,37)]
def inv(n,u,v): b_=BAT[n];g=math.radians(-b_['a']);x,y=u-b_['u'],v-b_['v'];return (x*math.cos(g)-y*math.sin(g),x*math.sin(g)+y*math.cos(g))
# le tunnel : cave du manoir -> puits de jour -> dessous des ecuries ; sol a 3,5 m sous le terrain
TUN=(M(24.,-7.),M(34.,-7.));XS=round(inv('ecuries',*TUN[1])[0],3);TUN=TUN+(tourne([(XS,4.5)],*[BAT['ecuries'][k] for k in 'uva'])[0],)
# passages dans l'enceinte : cote, place le long (0-1), largeur, genre (grille d'honneur, porte, breche)
TROUS=[(6,.36,5.2,'grille'),(19,.144,4.2,'grille2'),(20,.45,2.4,'porte'),(0,.5,2.,'porte'),(3,.5,2.2,'porte'),(10,.45,2.2,'porte'),(13,.55,2.2,'porte'),(15,.6,2.4,'porte'),(17,.45,2.2,'porte'),(8,.35,2.2,'porte')]
GAPS=[]
def coupe(a,b,T):
    """the pieces of a-b left between the gaps T = [(middle 0-1, width)]"""
    l=math.dist(a,b);x=0.;o=[];GAPS.extend((a,b,t,w) for t,w in T)
    for t,w in sorted(T): o.append((x,t*l-w/2));x=t*l+w/2
    o.append((x,l));f=lambda s:(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l);return [(f(p),f(q)) for p,q in o if q-p>.35]
def seg_enceinte():
    o=[]
    for i,a in enumerate(ENCEINTE): o+=coupe(a,ENCEINTE[(i+1)%len(ENCEINTE)],[(t,w) for k,t,w,_ in TROUS if k==i])
    return o
def chemin(P,G=(),f=None):
    """a line of hedges or walls through the points P; G: gaps (side, middle, width)"""
    P=[f(*p) if f else p for p in P];o=[]
    for i,(a,b) in enumerate(zip(P,P[1:])): o+=coupe(a,b,[(t,w) for k,t,w in G if k==i])
    return o
def cadre(x0,x1,y0,y1,G=(),f=M): return chemin([(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],G,f)
# ---- le labyrinthe, a l'ouest du jardin : trois anneaux, un kiosque de fer au milieu
LAB=(-26.6,25.);LX=lambda x,y:M(LAB[0]+x,LAB[1]+y)
LABY=cadre(-9.6,9.6,-9.2,9.2,[(0,.72,2.),(1,.5,2.4),(2,.35,2.)],LX)+cadre(-6.7,6.7,-6.3,6.3,[(0,.12,1.9),(2,.8,1.9),(3,.45,1.9)],LX)+cadre(-3.8,3.8,-3.4,3.4,[(1,.5,1.8),(3,.5,1.8)],LX)+[(LX(*a),LX(*b)) for a,b in(((-1.,-9.2),(-1.,-6.3)),((9.6,3.3),(6.7,3.3)),((-9.6,-1.),(-6.7,-1.)),((3.,6.3),(3.,9.2)),((-6.7,3.),(-3.8,3.)),((2.,-6.3),(2.,-3.4)))]
# ---- charmilles du jardin et de la cour d'honneur (2,7 m de haut, d'un seul bloc)
# jardin a la francaise (ordre du joueur, 28 dec. : lisible, degage) : une chambre de charmille symetrique, une haie droite de chaque cote de la cour
HAIES=LABY
for _k in(-1,1): HAIES=HAIES+chemin([(_k*14.5,15.),(_k*14.5,43.),(_k*3.2,43.)],[(0,.357,3.4)],M)+chemin([(_k*26.,-18.),(_k*26.,-42. if _k<0 else -38.)],[(0,.5,4.)],M)
# ---- murs de pierre : le potager seul
NG0=len(GAPS);MURS=chemin([(-50.,11.),(-28.,11.),(-28.,-12.),(-50.,-12.)],[(0,.5,2.),(1,.391,2.4),(2,.5,2.)],M);NG1=len(GAPS)
# ---- grands sujets isoles : nom, u, v, tour, demi-longueur, demi-largeur (tout ce qui depasse 1,8 m)
_S=lambda n,x,y,a,hx,hy:(n,*M(x,y),MA[2]+a,hx,hy)
SUJETS=[*[_S('ml_if',e*5.4,y,0,.8,.8) for y in(-34.,-41.,-48.) for e in(-1,1)],*[_S('ml_if2',e*4.5,y,0,.9,.9) for y in(15.9,40.6) for e in(-1,1)],_S('ml_fontaine',0,25.,0,1.,1.),_S('ml_statue_lune',0,-24.,0,1.1,1.1)]
BASSIN=tourne(rc(-11.,11.,-10.,10.),*M(69.5,9.5),MA[2])     # l'etang carre et ses quais
HX,MX=.48,.27
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def dseg(U,V,a,b): t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]))
def dpoly(U,V,C): d=np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(C,C[1:]+C[:1])]);return np.where(dedans(C,U,V),-d,d)
def donnees(f=S+'equipes/final/pret3/'): return json.load(open(f+'m2_jeu.json'))
def routes(G,r=190):
    o=[]
    for q in G['routes']:
        P=[L(*p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)]
        if min(math.hypot(*p) for p in P)<r: o.append(P)
    return o
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
PAS=.5
def grille(pas=PAS): return np.meshgrid(np.arange(-90,90,pas),np.arange(-84,70,pas))
def occupe(U,V,m=0.,vitre=True):
    o=np.zeros(U.shape,bool)
    for n in BAT:
        o|=dpoly(U,V,contour_b(n))<m
    for a,b in HAIES: o|=dseg(U,V,a,b)<HX+m
    for a,b in MURS+seg_enceinte(): o|=dseg(U,V,a,b)<max(MX,.36)+m
    for n,u,v,a,hx,hy in SUJETS: g=math.radians(a);x,y=(U-u)*math.cos(g)+(V-v)*math.sin(g),-(U-u)*math.sin(g)+(V-v)*math.cos(g);o|=(abs(x)<hx+m)&(abs(y)<hy+m)
    return o
def lignes(o,lib,portee=45.,nd=64,pas=PAS):
    import numba
    @numba.njit(cache=False)
    def f(o,lib,I,J,nd,pas,portee):
        n=np.zeros(len(I),np.int32);far=np.zeros(len(I),np.float32);chaud=np.zeros(o.shape,np.int32);T=int(150/pas)
        for q in range(len(I)):
            for d in range(nd):
                c,s=np.cos(2*np.pi*d/nd),np.sin(2*np.pi*d/nd);b=0
                for t in range(1,T):
                    i=int(round(I[q]+s*t));j=int(round(J[q]+c*t))
                    if i<0 or j<0 or i>=o.shape[0] or j>=o.shape[1] or o[i,j]: break
                    if lib[i,j]: b=t
                if b*pas>=portee:
                    n[q]+=1
                    for t in range(0,b,2): chaud[int(round(I[q]+s*t)),int(round(J[q]+c*t))]+=1
                if b*pas>far[q]: far[q]=b*pas
        return n,far,chaud
    I,J=np.nonzero(lib&(np.indices(lib.shape)[0]%2==0)&(np.indices(lib.shape)[1]%2==0));n,far,ch=f(o,lib,I,J,nd,pas,portee);return I,J,n,far,ch
try: NIVEAUX=json.load(open(D+'donnees/niveaux.json'));TG=(0.,round(NIVEAUX['ecuries']*.3,3),NIVEAUX['ecuries'])
except Exception: pass
_L=lambda l,*P:([M(*p) for p in P],l)
CHEMINS=[_L(3.,(0,-11.4),(0,-55.)),_L(2.2,(0,12.6),(0,53.)),_L(1.7,(-17.,25.),(72.,25.)),_L(1.7,(27.,9.5),(58.4,9.5)),_L(1.6,(28.,25.),(28.,-15.)),_L(1.6,(-30.,-15.),(28.,-15.)),_L(1.3,(-46.,-30.),(60.,-30.)),_L(1.2,(0.,-40.),(9.,-40.)),_L(1.6,(28.,-5.4),(77.5,-5.4)),_L(1.1,(-26.4,2.),(-49.,2.)),_L(1.,(-39.,16.),(-39.,-12.))]
def coeur(G,U,V): C=[(0,0)]+ENCEINTE;return dpoly(np.asarray(U,float),np.asarray(V,float),ENCEINTE)<2.6
def segs(): return HAIES+MURS+seg_enceinte()
if __name__=='__main__':
    from PIL import Image,ImageDraw
    from scipy import ndimage as nd
    G=donnees();R_=routes(G,130);C=contour_l(G);U,V=grille()
    for n in BAT:
        Q=contour_b(n);A=lambda k:np.array([p[k] for p in Q]);d=min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) if math.hypot(*a)<130 for u,v in Q);print('%-11s'%n,'route a %.1f m'%d,'mur %.1f'%float(-dpoly(A(0),A(1),ENCEINTE).max()),'contour' if dedans(C,A(0),A(1)).all() else 'DEHORS','voisin a %.1f'%min(float(dpoly(A(0),A(1),contour_b(m)).min()) for m in BAT if m!=n),'haie a %.1f'%min(float(dpoly(np.linspace(a[0],b[0],9),np.linspace(a[1],b[1],9),Q).min()) for a,b in HAIES+MURS))
    print('enceinte : route a %.1f, dehors %d'%(min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) if math.hypot(*a)<130 for u,v in ENCEINTE),sum(not dedans(C,np.array(u),np.array(v)) for u,v in ENCEINTE)))
    o=occupe(U,V);z=dedans(ENCEINTE,U,V);eau=dedans(BASSIN,U,V)&(dpoly(U,V,BASSIN)<-1.6)&(np.hypot(U-62.5,V-4)>4.3);lib=~occupe(U,V,.3)&z&~eau
    q,_=nd.label(lib);c=np.bincount(q[q>0]);print('sol libre %d m2, coupe du reste %d m2'%(lib.sum()*PAS**2,(lib.sum()-c.max())*PAS**2));I,J,n,far,ch=lignes(o,lib);print('PLACES AVEC VUE > 45 m : %.1f %%  pire %.0f m  abri moyen %.1f pire %.1f'%(100*(n>0).mean(),far.max(),(nd.distance_transform_edt(~o)*PAS)[lib].mean(),(nd.distance_transform_edt(~o)*PAS)[lib].max()))
    T_=[]          # les faisceaux qui restent : d'ou, vers ou, combien
    w=n>0;print('zones (carres de 12 m) qui voient loin :',sorted(((round(float(((U[I,J]//12==a)&(V[I,J]//12==b)&w).sum()/max(1,w.sum())),3),int(a*12+6),int(b*12+6)) for a in range(-6,8) for b in range(-6,6)),reverse=True)[:12])
    k=6;im=Image.new('RGB',(180*k,154*k),(134,150,96));d=ImageDraw.Draw(im);p=lambda q:((q[0]+90)*k,(70-q[1])*k)
    d.polygon([p(q) for q in C],outline=(90,90,60));d.polygon([p(q) for q in ENCEINTE],fill=(170,186,124));[d.line([p(q) for q in P],fill=(96,96,100),width=6*k) for P in R_];d.polygon([p(q) for q in BASSIN],fill=(120,170,196))
    A=np.asarray(im).copy();h=nd.zoom(np.clip(ch/max(1,np.percentile(ch[ch>0],97)) if ch.any() else ch*0.,0,1),k/ (1/PAS),order=0)[::-1][:A.shape[0],:A.shape[1],None]
    A=(A*(1-.6*h)+np.array([255,50,30])*.6*h).astype('u1');im=Image.fromarray(A);d=ImageDraw.Draw(im)
    for a,b in MURS+seg_enceinte(): d.line([p(a),p(b)],fill=(110,84,60),width=4)
    for a,b in HAIES: d.line([p(a),p(b)],fill=(30,90,40),width=6)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill=(236,214,170),outline=(0,0,0));d.text(p((BAT[m]['u']-4,BAT[m]['v'])),m,fill=(0,0,0))
    for n_,u,v,a,hx,hy in SUJETS: d.polygon([p(q) for q in tourne(rc(-hx,hx,-hy,hy),u,v,a)],fill=(40,90,200))
    for u in range(-80,90,20): d.text(p((u,-80)),str(u),fill=(0,0,0));
    for v in range(-80,70,20): d.text(p((-89,v)),str(v),fill=(0,0,0))
    im.save(D+'plan.png')
