"""choisit.py [stat] : lit meubles_tous.pkl, garde 300 meubles au plus, les plus parlants, jamais au milieu d'un passage ni devant une porte -> meubles_garde.json {batiment:[[nom,x,y,z]...]}, relu par vrai() (vrais_sf.py)"""
import sys,json,math,pickle,collections,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/';S=pickle.load(open(D+'donnees/meubles_tous.pkl','rb'));T=json.load(open(D+'mod/meubles.json'));C=collections.Counter
def points(col,z):
    """murs et boites entre 30 cm et 1,2 m du sol, en points tous les 8 cm"""
    if not len(col): return np.zeros((0,2))
    k=(col[...,2].min(1)<z+1.1)&(col[...,2].max(1)>z+.3)&(np.ptp(col[...,2],axis=1)>.1);t=col[k];o=[]
    for a,b in((0,1),(1,2),(2,0)):
        p,q=t[:,a],t[:,b];m=np.linspace(0,1,40);w=p[:,None]+(q-p)[:,None]*m[None,:,None];w=w.reshape(-1,3);w=w[(w[:,2]>z+.25)&(w[:,2]<z+1.15)];o.append(np.round(w[:,:2]/.08))
    return np.unique(np.concatenate(o),axis=0)*.08
F=[]
for n,s in S.items():
    P={}
    for i,(m,p,tb) in enumerate(s['m']):
        o,x,y,z,a,k=m;zz=round(z,1);p=p if isinstance(p,int) else None
        if zz not in P: P[zz]=points(s['col'],z)
        g=math.radians(a);t=np.array(T[o])*k;q=P[zz]-[x,y];X=q[:,0]*math.cos(g)+q[:,1]*math.sin(g);Y=-q[:,0]*math.sin(g)+q[:,1]*math.cos(g);x0,y0,x1,y1=t[0]+.04,t[1]+.04,t[3]-.04,t[4]-.04
        l=(Y>y0)&(Y<y1);e=(X>x0)&(X<x1);r=lambda v:float(v.min()) if len(v) else 9.
        dd=[r(X[l&(X>x1+.08)]-x1),r(x0-X[l&(X<x0-.08)]),r(Y[e&(Y>y1+.08)]-y1),r(y0-Y[e&(Y<y0-.08)])]      # devant, derriere, gauche, droite
        por=9.;R=s['p'][p] if p is not None else None
        if R: ca,sa=math.cos(math.radians(R[5])),math.sin(math.radians(R[5]));dx,dy=x-R[1],y-R[2];u,v=dx*ca+dy*sa,-dx*sa+dy*ca;por=math.hypot(max(0,abs(u+R[3]/2-1)-max(x1,y1)),max(0,v+R[4]/2-max(x1,y1)))
        F.append(dict(b=n,o=o,x=x,y=y,z=z,a=a,p=p,q=R[0] if R else ('couloir' if n not in('cafeteria','lingerie','garage','centrale','pharmacie','parking') else 'hall'),t=tb,d=dd,por=por,i=i))
if 'stat' in sys.argv:
    for o in('lit','chaise','sieges','casier','plante','brancard','sofa','bureau','moniteur','lavabo','wc'):
        L=[f for f in F if f['o']==o];print(o,len(L),dict(C(f['q']+('_t' if f['t'] else '') for f in L).most_common(12)),'| devant porte',sum(f['por']<.5 for f in L),'| loin de tout',sum(min(f['d'])>.5 for f in L))
    print('pieces',C(p[0] for s in S.values() for p in s['p']));L=[f for f in F if f['q']=='couloir' and not f['t']];print('couloirs',len(L));[print(f['b'],f['o'],f['x'],f['y'],f['z'],f['a'],[round(v,1) for v in f['d']]) for f in L if min(f['d'])>.5 or max(f['d'][0],f['d'][1])<1.1 and max(f['d'][2:])<1.1];sys.exit()
G=[];pris=set();par=collections.defaultdict(list)
for i,f in enumerate(F): f['k']=i;par[(f['b'],f['q'],f['p'],f['o'],f['t'])].append(f)
def libre(f):
    d=f['d'];return f['q']!='couloir' and f['por']>.35 or min(d)<=.75 and any(d[i]<=.75 and d[j]>=1.2 for i,j in((0,1),(1,0),(2,3),(3,2)))
def prend(o,n,q=None,parpiece=99,t=None,ok=lambda f:True,saut=1):
    """n meubles au plus de la sorte o, pieces de type q, tant par piece ; le plus dos au mur d'abord ; saut : une piece sur saut"""
    c=0;r=C();L=[f for f in F if dict(lit_vieux='lit',table_ex='brancard').get(f['o'],f['o'])==o and f['k'] not in pris and (q is None or f['q'] in q) and (t is None or f['t']==t) and (libre(f) or t) and ok(f)]
    for f in sorted(L,key=lambda f:(r[(f['b'],f['p'],f['z'])],f['z']>8,f['k'])):
        cle=(f['b'],f['p'],f['z'] if f['p'] is None else 0)
        if c>=n: break
        if r[cle]>=parpiece or f['p'] is not None and f['p']%saut: continue
        r[cle]+=1;c+=1;pris.add(f['k'])
        if o=='bureau': [pris.add(f['k']+j) for j in(1,2)]
    return c
A=lambda s:lambda f:f['b'] in s
# le grand hall : les sieges du bas, puis les canapes le long des vitres a chaque etage (22 m de large, le milieu reste libre)
[pris.add(f['k']) for f in F if f['b']=='coeur' and (f['o']=='sieges' and f['z']<5 or f['o'] in('sofa','roulant','fontaine_eau') or f['o']=='plante' and f['z']<1 and f['y']<-9)]
[prend(o,9) for o in('table_op','radio','laveuse')];prend('brancard',5,ok=A(('urgences',)));prend('moniteur',4,ok=A(('urgences',)))
prend('lit',10,'r');prend('moniteur',5,'r');prend('moniteur',3,'B');prend('lit',45,'c',1);prend('lit',18,'m',1);prend('lit',3,'n',1)
prend('sieges',9,('couloir','h'));prend('sieges',9,'a',2);prend('sieges',12,parpiece=1,ok=lambda f:f['q'] not in('couloir','a','h'));prend('bureau',7,'b');prend('bureau',5,('o','x'))
prend('wc',16,'s');prend('lavabo',9,'s',1);prend('brancard',7,'o',1);prend('brancard',5,parpiece=1)
prend('chaise',10,'hall',t=True,ok=lambda f:f['i']%2==0);prend('chaise',12,'q',2,True);prend('chaise',8,'K',2,True);prend('chaise',7,'i',1,True);prend('chaise',3,'L',1,True)
prend('sofa',9,'S',1);print('hall',[(f['o'],f['x'],f['y'],f['z'],[round(v,1) for v in f['d']]) for f in F if f['b']=='coeur' and f['o']=='sieges' and f['z']<5]);prend('casier',8,'hall');prend('plante',10,('a','h','S'),1);prend('plante',4,('couloir',))
O={}
for k in sorted(pris): f=F[k];O.setdefault('entrepot_sf_'+f['b'],[]).append([f['o'],f['x'],f['y'],f['z']])
assert len(pris)<=300,len(pris)
json.dump(O,open(D+'donnees/meubles_garde.json','w'));print('gardes',len(pris),dict(C(F[k]['o'] for k in pris)));print({n[12:]:len(v) for n,v in O.items()});print('laveuse',[[round(v,2) for v in f['d']] for f in F if f['o']=='laveuse'][:3],'| devant ou en plein passage',sum(not libre(F[k]) and not F[k]['t'] and F[k]['o'] not in('pc','chaise_b') for k in pris))
