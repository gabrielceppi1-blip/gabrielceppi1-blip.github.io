from trace import *
# ---------------------------------------------------------------- 1. le rail : le morceau de la gare reste, la boucle est retracee (rayon 45 m et plus)
r=np.array(W0[0]['P'])*[1,-1];q=np.stack(TS.T(*r.T),1);gare=np.flatnonzero((at(DL,*q.T)<.5)&(np.hypot(*(q-[440,60]).T)<175));a,b=gare.min(),gare.max()
if b-a>len(q)*.6: z=np.flatnonzero(np.diff(gare)>50)[0];a,b=gare[z+1],gare[z]          # la gare est a cheval sur le debut de la liste
dedans=np.concatenate([q[a:],q[:b+1]]) if a>b else q[a:b+1];print('gare : rail garde',len(dedans),'m de',dedans[0].round(),'a',dedans[-1].round())
WPR=[tuple(map(float,a.split())) for a in open('rail.txt').read().strip().split('\n')]
p=dedans[-1];d=capv(*(dedans[-1]-dedans[-8]));T=[p.tolist()];cur=p+(dedans[-1]-dedans[-8])/7*6
for k,w in enumerate(WPR+[None]):
    if w is None: e=dedans[0]-(dedans[7]-dedans[0])/7*6;o,d=va(cur,d,1,e,capv(*(dedans[7]-dedans[0])),ctour=9,marge=5.5,pas=2,rail=1,porte2=e,rayon=11.)
    else: o,d=va(cur,d,0,w,ctour=9,marge=5.5,pas=2,rail=1,porte2=dedans[0],rayon=30.)
    if o is None: print('RAIL BLOQUE vers',w);continue
    T+=o[1:] if len(T)>1 else o;cur=o[-1]
T.append(dedans[0].tolist());T=np.array([dedans[-3],dedans[-2],*T,dedans[1],dedans[2]]);bou=doux(T,46.,3,3,16.);ajoute('RAIL',bou,3.2,'rail',1)
np.save('rail_gare.npy',dedans)
if len(sys.argv)>1: dessine();sys.exit()

PO=json.load(open('portes.json'));hz=lambda x,y:float(at(H,x,y))
for x,y,dx,dy,n in((-481,496,-.86,-.5,'PIERRE-FENDUE'),(-291,161,-1,.1,'PLEIN-PHARE'),(-168,57,.35,.94,'CENT-MARCHES'),(107,428,.75,-.66,'BÉTON-FRAIS')): PO.append(dict(x=x,y=y,dx=dx,dy=dy,l=5.5,genre='route',lieu=n,h=hz(x,y),voie='main'))
pris=set()
def G_(x,y):
    i=min(range(len(PO)),key=lambda i:math.hypot(PO[i]['x']-x,PO[i]['y']-y));p=PO[i];d=math.hypot(p['x']-x,p['y']-y)
    if d>16: print('porte loin',x,y,round(d))
    pris.add(i);return p
def axe_proche(p):
    b=None
    for r in RES:
        if r['genre']=='rail': continue
        q=np.array(r['pts']);d=np.hypot(*(q-p).T);k=int(d.argmin())
        if b is None or d[k]<b[0]: b=(float(d[k]),q[k],r['nom'])
    return b
def route(nom,dep,wps,fin,l=7.,genre='route',L=30.,ctour=3.):
    """dep / fin : porte (dict), point (x, y), ou 'T' (se raccorde en travers a une route deja tracee, vers le point donne)"""
    P0=[];d=-1;deuxt=False
    if isinstance(dep,dict): a=np.array([dep['x'],dep['y']]);u=np.array([dep['dx'],dep['dy']]);d=capv(*u);P0=[a.tolist(),(a+u*4).tolist()];cur=a+u*8
    elif dep[0]=='T' and not isinstance(fin,dict) and fin[0]=='T': cur=np.array(wps[0][:2],float);wps=wps[1:];deuxt=True
    elif dep[0]=='T':       # part d'une route deja la : on tourne le chemin dans l'autre sens
        o=route(nom,fin,wps[::-1],dep,l,genre,L,ctour);return o
    else: cur=np.array(dep,float)
    T=[tuple(cur)];k0=len(wps);nd=len(P0)>0
    for w in wps:
        o,d2=va(cur,d,0,w[:2],ctour=ctour,rayon=w[2] if len(w)>2 else 15.,marge=l/2+2)
        if o is None: print('   ',nom,'saute',w);continue
        T+=o[1:];cur=np.array(o[-1]);d=d2
    ha=dep['h'] if isinstance(dep,dict) else None;hb=None
    if isinstance(fin,dict):
        b=np.array([fin['x'],fin['y']]);u=np.array([fin['dx'],fin['dy']]);e=b+u*8;o,_=va(cur,d,1,e,capv(*-u),ctour=ctour,marge=l/2+2,porte2=e,rayon=6.)
        if o is None: print('RATE',nom,'vers la porte',fin['lieu']);return False
        T+=o[1:];P1=[(b+u*4).tolist(),b.tolist()];hb=fin['h'];f1=3
    elif fin[0]=='T':
        o,_=va(cur,d,2,ctour=ctour,marge=l/2+2)
        if o is None: print('RATE',nom,'raccord');return False
        T+=o[1:];q=np.array(T[-1]);z=axe_proche(q);P1=[z[1].tolist()] if z[0]>.3 else [];f1=2
    else: 
        o,_=va(cur,d,0,fin,ctour=ctour,marge=l/2+2,rayon=8.);
        if o is None: print('RATE',nom,'fin');return False
        T+=o[1:];P1=[];f1=1
    if deuxt:       # l'autre bout : repart en sens inverse jusqu'a une route
        o,_=va(np.array(T[0]),capv(T[0][0]-T[1][0],T[0][1]-T[1][1]),2,ctour=ctour,marge=l/2+2)
        if o is None: print('RATE',nom,'raccord du debut');return False
        q0=np.array(o[-1]);z=axe_proche(q0);P0=([z[1].tolist()] if z[0]>.3 else [])+[list(v) for v in o[:0:-1]]
    q=np.array(P0+[list(t) for t in T]+P1);z=np.r_[True,np.hypot(*np.diff(q,axis=0).T)>1.];q=q[z];p=doux(q,L,(2 if deuxt else 3) if P0 else 1,f1,7.);ajoute(nom,p,l,genre,**({'ha':round(ha,3)} if ha is not None else {}),**({'hb':round(hb,3)} if hb is not None else {}));return True
T='T',
route('autoroute',(-700,560),[(-690,330,30),(-655,170,25),(-645,30,25),(-540,-25,25),(-330,-55,25),(-215,-135),(-130,-143,12),(-72,-138,10),(10,-160,16),(200,-155,20),(400,-122,25),(700,-160,25),(860,-215,25)],(1010,-310),11.,L=60.,ctour=8.)
route('nord',T,[(-560,540,30),(-470,660,30),(-290,690,30),(-120,690,30),(40,640,20),(185,655,22),(275,715,16),(400,722,20),(560,668,18),(690,610,25),(785,520,22),(800,420,18),(800,320,18),(770,235,18)],G_(733,151),7.,L=36.)
route('milieu',T,[(-560,320,30),(-480,365,20),(-360,318,14),(-240,278,14),(-100,300,22),(-40,385,18),(100,395,18),(225,428,22),(296,398,24),(352,424,26),(470,388,16),(600,374,14),(690,320,18)],T,7.,L=34.)
route('gare',G_(332,155),[(440,185,18),(560,165,22),(650,185,22)],T,6.5,L=30.)
route('sud',T,[(50,-300,16),(8,-385,14),(68,-470,16)],G_(49,-596),7.,L=30.)
route('corniche',T,[(-70,-398,14),(-160,-425,18),(-228,-470,18),(-245,-620,22),(-150,-705,25)],G_(-65,-670),7.,L=32.)
route('port',G_(-448,-446),[(-400,-485,20),(-320,-475,20)],T,6.,L=28.)
route('est',G_(440,-663),[(540,-640,25),(592,-540,22),(596,-430,20),(556,-330,14),(556,-220,14)],T,7.,L=34.)
route('ecole',T,[(118,-240,14),(205,-300,16),(290,-350,14),(400,-361,14),(500,-362,12)],T,6.5,L=28.)
route('ecran',T,[(222,-400,14),(222,-500,20)],G_(152,-613),6.,L=26.)
G_(303,-599);route('plage',dict(x=296,y=-586,dx=-1.,dy=.05,h=hz(296,-586),lieu='CLAIR'),[],T,5.5,L=18.)
route('hopital',G_(147,75),[],G_(23,151),6.,L=18.)
route('passage',G_(-179,97),[],G_(-168,57),5.5,L=14.)
def main(nom,pts,l=5.5,genre='route',L=8.,**k): ajoute(nom,doux(np.array(pts,float),L,2,2,3.),l,genre,**k)
route('p61',G_(-203,-346),[],T,5.5,L=18.)
g=G_(-175,-306);main('p21',[(g['x'],g['y']),(g['x']-6,g['y']),(-190,-313),(-197,-332),(-199.5,-362)],ha=g['h'])
route('ilot',G_(-543,-91),[],T,4.,'chemin',L=16.)
# ---------------------------------------------------------------- les portes encore seules : au plus court vers une route
RES_=len(RES);ordre=[]
for i,p in enumerate(PO):
    if i in pris or p['lieu']=='ÎLOT': continue
    z=axe_proche(np.array([p['x'],p['y']]));ordre.append((z[0],i))
for d,i in sorted(ordre):
    p=PO[i]
    if d<1.5 or p['lieu']=='GARE-MINUIT' and abs(p['x']-268)<3 or p['voie']=='centre' or (p['lieu']=='SANG-FROID' and 100<p['y']<115) or (p['lieu']=='HAUTE-TENSION' and p['x']<300): continue
    a=np.array([p['x'],p['y']]);u=np.array([p['dx'],p['dy']]);ok=False      # tout droit si une route passe juste devant
    for v in np.arange(3,36,1.):
        z=axe_proche(a+u*v)
        if z[0]<1.2:
            r=next(r for r in RES if r['nom']==z[2]);q=np.array(r['pts']);k=int(np.hypot(*(q-z[1]).T).argmin());w=q[min(k+2,len(q)-1)]-q[max(k-2,0)];w/=np.hypot(*w);ok=abs(w@u)<.68
            if ok: ajoute('p%d'%i,np.array([a+(z[1]-a)*s for s in np.linspace(0,1,max(3,int(v/2)))]),5.5 if p['genre']!='chemin' else p['l'],p['genre'],ha=p['h'])
            break
    if ok: continue
    route('p%d'%i,p,[],T,p['l'] if p['genre']=='chemin' else 5.5,p['genre'],L=20.)
    if RES[-1]['nom']=='p%d'%i:
        q=np.array(RES[-1]['pts']);g=np.hypot(*np.diff(q,axis=0).T).sum()
        if g>230: print('     trop long, ote',p['lieu'],round(g))
json.dump(RES,open('neuf.json','w'));dessine()
