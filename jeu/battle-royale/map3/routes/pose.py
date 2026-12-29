"""pose.py <pret> [data] : ROUTES, a passer APRES tous les lieux et les vehicules. Lit les voies et les voitures du moment : nids-de-poule, traces de pneus, lignes d'arret, passages, fleches, cases de parking ; bombe les rues, note leur trottoir. Relancable. Ecrit aussi places.json."""
import sys,os,json,gzip,math,re,shutil,collections
D=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,D+'../rue29/pylib')
import numpy as np,shapely as sh
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
PR=sys.argv[1].rstrip('/')+'/';R_=1280;ME='ROUTES';js=lambda n:json.load(open(PR+n))
J=js('m2_voies.json');B=gzip.open(PR+'m2_voies.bin.gz').read();C=js('m2_carte.json');I=C['inst'];PQ=js('m2_paquets.json')
hz=lambda *a:(math.sin(sum(v*k for v,k in zip(a,(12.9898,78.233,37.719))))*43758.5453)%1
gardes=[p for f in J if f.get('lieu')==ME for p in f.get('passages',[])];J=[f for f in J if f.get('lieu')!=ME]
def lis(f):
    w=4 if f['nv']>65535 else 2;P=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);X=np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3).astype(int);b=np.frombuffer(B,'<i2',f['nv']*4,f['b']).reshape(-1,4).copy() if f['m'].startswith('sol_') else None;return P,X,b
bouts={}        # id de forme -> octets changes
cc=lambda T:sh.polygons(np.concatenate([T,T[:,:1]],1))
# ---- les lieux et ce qui est pose
bat=[(b['x'],b['y'],b['lieu']) for b in C['bat'] if b.get('lieu')];LK=cKDTree([b[:2] for b in bat]);lieu=lambda x,y,m=130.:(lambda d,i:bat[i][2] if d<m else '')(*LK.query((x,y)))
OBJ=[(n,q) for n in I if not n.startswith(('entrepot','cm_lampe')) for q in I[n]];OK_=cKDTree([q[:2] for n,q in OBJ]);PKC={}
def dims(n):
    for p in PQ.get(n,[]):
        if p not in PKC:
            try: PKC[p]=js(p+'.json')
            except Exception: PKC[p]={}
        a=(PKC[p].get('assets') or {}).get(n) if isinstance(PKC[p],dict) else None
        if a and isinstance(a.get('parts'),dict):
            L=a['parts'].get('near') or next(iter(a['parts'].values()),[])
            if L and 'mn' in L[0]: mn=np.min([l['mn'] for l in L],0);mx=np.max([np.array(l['mn'])+l['sz'] for l in L],0);return mn[:2],mx[:2]
# ---- 1. les rues des lieux : bombe de 3,5 cm au milieu, trottoir note (1) ou bord libre (0,8) ; les anciens passages peints s'en vont, les notres prennent leur place
bv=[lis(f)[0] for f in J if f['n']=='bordure'];bv=np.concatenate(bv)[:,[0,2]]*[1,-1];BK=cKDTree(bv);rues=[f for f in J if f['n']=='chaussee rue' and f.get('lieu')];SH={}
RT=[];nb=0
for f in rues:
    P,X,b=lis(f);T=(P[X][...,[0,2]]*[1,-1]);RT.append(T)
    if f.get('rt'): continue
    P=P.copy();d=b[:,0]/100.;e=np.maximum(d-1.3,0) if d.min()>1.2 else np.maximum(d,0);dk=BK.query(P[:,[0,2]]*[1,-1])[0];b[:,1]=np.where((dk<=e+.8)&(d.min()>1.2),100,80);t=np.clip(e/2.6,0,1);P[:,1]+=.035*t*t*(3-2*t)
    mn=P.min(0);sz=np.maximum(P.max(0)-mn,1e-3);f.update(mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],rt=1);bouts[id(f)]=dict(p=np.round(np.clip((P-np.array(f['mn']))/np.array(f['sz']),0,1)*65535).astype('<u2').tobytes(),b=b.astype('<i2').tobytes());SH[id(f)]=(np.frombuffer(bouts[id(f)]['p'],'<u2').reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']),X,b);nb+=1
PASS=[]
if RT:
    G=cc(np.concatenate(RT));KT=sh.STRtree(G)
    for f in J:
        if f['n']!='dalle paves' or not f.get('lieu'): continue
        P,X,_=lis(f);T=P[X][...,[0,2]]*[1,-1];m=T.mean(1);q=KT.query(sh.points(m),predicate='intersects')[0];k=np.zeros(len(X),bool);k[q]=1
        if not k.any(): continue
        U=sh.get_parts(sh.union_all(sh.set_precision(cc(T[k]),.002)));bon=[u for u in U if .35<u.area<2.4 and u.area/max(sh.minimum_rotated_rectangle(u).area,1e-6)>.8]
        if not bon: continue
        kt=sh.STRtree(bon);z=np.unique(kt.query(sh.points(m[k]),predicate='intersects')[0]);kk=np.flatnonzero(k)[z];X=np.delete(X,kk,0)
        for u in bon: c=np.array(sh.minimum_rotated_rectangle(u).exterior.coords)[:4];a,b_=c[1]-c[0],c[2]-c[1];(a,b_)=(a,b_) if np.hypot(*a)>=np.hypot(*b_) else (b_,a);PASS.append([round(float(v),3) for v in(*c.mean(0),math.atan2(a[1],a[0]),np.hypot(*a),np.hypot(*b_))]+[f['lieu']])
        f['ni']=int(X.size);bouts[id(f)]=dict(x=X.astype('<u4' if f['nv']>65535 else '<u2').tobytes())
J=[f for f in J if f['ni']>0];neufs={p[5] for p in PASS};vivants={f.get('lieu') for f in J};PASS+=[p for p in gardes if p[5] not in neufs and p[5] in vivants]
# ---- 2. toutes les surfaces ou l'on peint, et leurs axes
S_=collections.defaultdict(list)
for f in J:
    n=f['n']
    if not(n in('chaussee rue','chaussee route') and f['m']=='sol_asphalte' or n.startswith('dalle')): continue
    P,X,b=lis(f) if id(f) not in SH else SH[id(f)];T=P[X];pr=3 if n=='chaussee route' else 2 if n=='chaussee rue' else 1;S_['t'].append(T);S_['pr'].append(np.full(len(X),pr));S_['la'].append(b[X][...,2]/100.);S_['s'].append(b[X][...,3]/25.);S_['d'].append((b[X][...,0]/100.)-(1.3 if f.get('rt') and b[:,0].min()>120 else 0));S_['l'].append(np.full(len(X),hash_:=(0 if not f.get('lieu') else 1+sorted(vivants-{None}).index(f['lieu']))))
T3,PRI,LA,SS,DD,LI=[np.concatenate(S_[k]) for k in('t','pr','la','s','d','l')];T2=T3[...,[0,2]]*[1,-1];TG=cc(T2);TR=sh.STRtree(TG);GR=PRI*100+np.where(PRI==1,0,LI);noml=['']+sorted(vivants-{None})
def dessus(P,pmin=2):
    q,t=TR.query(sh.points(np.atleast_2d(P)),predicate='intersects');o=np.zeros(len(np.atleast_2d(P)),bool);o[q[PRI[t]>=pmin]]=1;return o
def axes():
    O=[]
    for g in np.unique(GR[PRI>1]):
        k=(GR==g)&(abs(LA)<9).all(1);a=LA[k]+1e-4;t=T2[k];u=np.abs(a.max(1)-a.min(1))<6;a,t=a[u],t[u];m=(a.max(1)>0)&(a.min(1)<0);a,t=a[m],t[m]
        if not len(a): continue
        E=[]
        for i,j in((0,1),(1,2),(2,0)): c=a[:,i]*a[:,j]<0;w=a[:,i]/np.where(c,a[:,i]-a[:,j],1);E.append((c,t[:,i]+(t[:,j]-t[:,i])*w[:,None]))
        p=np.stack([e[1] for e in E],1);c=np.stack([e[0] for e in E],1);k2=c.sum(1)==2;p=p[k2][c[k2]].reshape(-1,2,2);p=p[np.hypot(*(p[:,0]-p[:,1]).T)>.02];Q=p.reshape(-1,2);z=np.array(list(cKDTree(Q).query_pairs(.07))).reshape(-1,2);n,l=connected_components(coo_matrix((np.ones(len(z)),(z[:,0],z[:,1])),(len(Q),)*2),directed=False);M=np.stack([np.bincount(l,Q[:,i])/np.bincount(l) for i in(0,1)],1)[l].reshape(-1,2,2);M=M[np.hypot(*(M[:,0]-M[:,1]).T)>.02]
        ln=sh.line_merge(sh.multilinestrings(sh.linestrings(M)));O+=[(int(g),q) for q in sh.get_parts(ln) if q.length>5]
    return O
AX=axes();AX.sort(key=lambda a:(a[0],round(a[1].coords[0][0],1),round(a[1].coords[0][1],1)));AT=sh.STRtree([a[1] for a in AX]);print('axes',len(AX),'km %.1f'%(sum(a[1].length for a in AX)/1000))
pt=lambda L,s:np.array(L.interpolate(s).coords[0])
def larg(p,o):
    n=np.array([-o[1],o[0]]);r=[]
    for s in(-1,1): k=dessus(p+np.outer(np.arange(.5,8.1,.25),n)*s);r.append(.25+.25*(np.argmin(k) if not k.all() else len(k)))
    return min(r)
# ---- 3. poser une forme : les triangles de la route decoupes par le rectangle, a leur hauteur exacte
F_=[];BO=[];ATL=dict(P=(0,512,256,768),fauteuil=(0,768,256,1024),livraison=(256,512,768,640),pneu0=(256,640,768,768),pneu1=(256,768,768,896),peint=(300,925,724,1000),droit=(768,512,1024,1024),tourne=(1024,512,1280,1024),deux=(1280,512,1536,1024),huile=(1536,512,2048,1024),**{'trou%d'%i:(i*512,0,i*512+512,512) for i in range(4)})
def coins(c,e,w,h): e=np.array(e,float);r=np.array([e[1],-e[0]]);return np.array([c+r*x*w/2+e*y*h/2 for x,y in((-1,-1),(1,-1),(1,1),(-1,1))])
def couvre(c,e,w,h,pmin=2):
    q=sh.Polygon(coins(c,e,w,h));t=TR.query(q,predicate='intersects');t=t[PRI[t]>=pmin]
    return sh.union_all(sh.intersection(TG[t],q)).area/q.area if len(t) else 0.
def forme(im,c,e,w,h,usure=.6,force=1.,mini=.97,pmin=2,miroir=0,boite=0,sorte=1):
    """e : le haut de l'image ; w x h metres. Rien si moins de mini de la forme est sur la route"""
    c=np.array(c,float);e=np.array(e,float);q=sh.Polygon(coins(c,e,w,h));t=TR.query(q,predicate='intersects');t=t[PRI[t]>=pmin]
    if not len(t): return 0
    x=sh.intersection(TG[t],q);a=sh.area(x);g=GR[t];tot={int(k):a[g==k].sum()+k*1e-6 for k in np.unique(g)};best=max(tot,key=lambda k:(tot[k]>q.area*.97,tot[k]));u=g==best
    if tot[best]<mini*q.area and sh.union_all(x).area<mini*q.area: return 0
    if tot[best]<.97*q.area: u=np.ones(len(t),bool)
    r=np.array([e[1],-e[0]]);x0,y0,x1,y1=ATL[im];V=[];N=[];UV=[];X=[];o=0;rn=hz(*c)
    for i,p in zip(t[u],x[u]):
        for z in sh.get_parts(p):
            if z.geom_type!='Polygon' or z.area<2e-5: continue
            k=np.array(sh.orient_polygons(z).exterior.coords)[:-1];a_,b_,c_=T3[i];A=np.stack([b_-a_,c_-a_],1);w_=np.linalg.solve(A[[0,2]],np.stack([k[:,0]-a_[0],-k[:,1]-a_[2]]));y=a_[1]+A[1]@w_;n=np.cross(b_-a_,c_-a_);n=n/np.linalg.norm(n)*(1 if n[1]>0 else -1)
            l=k-c;uu=(l@r)/w+.5;vv=(l@e)/h+.5;uu=1-uu if miroir else uu;V.append(np.stack([k[:,0],y+.005,-k[:,1]],1));N.append(np.tile(n,(len(k),1)));UV.append(np.stack([(x0+uu*(x1-x0))/2048,(y1-vv*(y1-y0))/1024],1));X+=[(o,o+j,o+j+1) for j in range(1,len(k)-1)];o+=len(k)
    if not X: return 0
    F_.append((np.concatenate(V),np.concatenate(N),np.concatenate(UV),np.array(X),[255*sorte,round(255*usure),round(255*rn),round(255*force)],im));BO.append(q) if boite else 0;return 1
libre=lambda c,m:not any(b.distance(sh.Point(c))<m for b in BO)
compte=collections.Counter()
# ---- 4. passages, lignes d'arret, fleches, traces de freinage
PASS=[p for i,p in enumerate(PASS) if not any(math.hypot(p[0]-q[0],p[1]-q[1])<.4 for q in PASS[:i])]
for x,y,a,L,l,li in PASS: compte['bandes']+=forme('peint',(x,y),(math.cos(a),math.sin(a)),l,L,.55,.95,.6,boite=1)
PK=cKDTree([p[:2] for p in PASS]) if PASS else None;BT=[]
for i,(g,L) in enumerate(AX):
    for s,t in((0.,4.),(L.length,L.length-4.)):
        E=pt(L,s);o=E-pt(L,t);o/=np.hypot(*o)+1e-9
        if dessus([E+o*2.5]).all() and L.length>9: BT.append((i,g,E,o,s))
if BT:
    E=np.array([b[2] for b in BT]);z=[(a,b) for a,b in cKDTree(E).query_pairs(18.) if math.hypot(*(E[a]-E[b]))<(18 if BT[a][1]>=300 or BT[b][1]>=300 else 11.5)];z=np.array(z).reshape(-1,2).astype(int);n,l=connected_components(coo_matrix((np.ones(len(z)),(z[:,0],z[:,1])),(len(BT),)*2),directed=False)
    for k in range(n):
        Q=[BT[i] for i in np.flatnonzero(l==k)]
        if len(Q)<3: continue
        pa=max(((-float(a[3]@b[3])+.05*(a[1]>=300)+.05*(b[1]>=300),i,j) for i,a in enumerate(Q) for j,b in enumerate(Q) if i<j),default=(0,0,0));pri={pa[1],pa[2]} if pa[0]>.8 else set();fait=0;compte['carrefours']+=1
        for i,(ia,g,E,o,s) in enumerate(Q):
            L=AX[ia][1];rue=g<300;dr=np.array([o[1],-o[0]]);hw=min(larg(E-o*5,o),5.);h=hz(*E)
            if hw<2.: continue
            q=1.2 if rue else -1.8;zeb=rue and g>200 and L.length>14 and hw>2.2 and fait<2 and h<.75 and (PK is None or PK.query(E-o*3)[0]>13)
            if zeb and any(abs((np.array(OBJ[z_][1][:2])-E)@o+2.9)<3.6 and abs((np.array(OBJ[z_][1][:2])-E)@dr)<hw+.4 and re.search('voiture|break|taxi|citad|fourg|camion|bus|epave|cf_car',OBJ[z_][0]) for z_ in OK_.query_ball_point(E-o*2.9,8.)): zeb=0
            if zeb:
                m=math.floor((2*hw-.5+.5)/1.);cs=[E-o*2.9+dr*(j-(m-1)/2) for j in range(m)]
                if couvre(E-o*2.9,o,m-.5,3.)>.985: fait+=1;q=5.3;compte['passages neufs']+=1;[forme('peint',c,o,.5,3.,.55,.95,.9) for c in cs];BO.append(sh.Polygon(coins(E-o*2.9,o,m,3.4)))
            if i in pri or L.length<q+4: continue
            if PK is not None and PK.query(E-o*(q+1.5))[0]<3.4: q+=4.4
            w=hw-.40;ok=forme('peint',E-o*q+dr*(w/2+.12),o,w,.5,.6,.95,.95,boite=1);compte['arrets']+=ok
            if not ok: continue
            if h>.45:
                for v in(-.75,.75): compte['freinages']+=forme('pneu%d'%(h>.7),E-o*(q+3.4)+dr*(hw/2+v),(-o[1],o[0]),6.,.26,0,.9,.95)
            sens=[(float(o@b[3])<-.75,float(b[3]@-dr)>.6,float(b[3]@dr)>.6) for j,b in enumerate(Q) if j!=i];dv,adr,aga=(any(x[0] for x in sens),any(x[1] for x in sens),any(x[2] for x in sens))
            if L.length>q+16 and hw>2.4 and h<.62:
                c=E-o*(q+7.)+dr*hw/2;im='deux' if dv and(adr or aga) else 'droit' if dv else 'tourne'
                if dv or adr or aga: compte['fleches']+=forme(im,c,o,1.9,3.8,.6,.95,.98,miroir=(aga and not adr),boite=1)
# ---- 5. les cases : autour des voitures deja garees, puis quelques-unes libres au bout de la rangee
VO=[];HS=collections.Counter()
for n,L in I.items():
    if re.search('epave|carcasse|remorque|_m_|entrepot|kiosque|carre',n) or not re.search('break|taxi|citadine|fourgon|camionnette|voiture|gm_auto|cf_car|ambulance|depanneuse|camion_(glace|pizza)|motorhome',n): continue
    m=dims(n)
    if not m: compte['sans taille '+n]+=1;continue
    for q in L:
        a=math.radians(q[3]);sc=q[4] if len(q)>4 and q[4] else 1;mi=(m[0]+m[1])/2*sc;c=np.array([q[0]+mi[0]*math.cos(a)-mi[1]*math.sin(a),q[1]+mi[0]*math.sin(a)+mi[1]*math.cos(a)]);lo,la=(m[1]-m[0])*sc
        if la>lo: lo,la=la,lo;a+=math.pi/2
        if 3.<lo<7.6 and dessus([c],1)[0]: VO.append(dict(c=c,a=a%math.pi,L=lo,l=la,nom=n))
        else: compte['voitures hors sol dur ou trop longues']+=1;HS[lieu(*c),n]+=1
def cadre(v):
    c=v['c'];e=np.array([math.cos(v['a']),math.sin(v['a'])]);i=AT.query_nearest(sh.Point(c),max_distance=14.);v['long']=0;v['tete']=None;v['ax']=99.
    if len(i): L=AX[int(i[0])][1];s=L.project(sh.Point(c));p=pt(L,s);o=pt(L,min(s+1,L.length))-pt(L,max(s-1,0));o/=np.hypot(*o)+1e-9;v['ax']=float(np.hypot(*(c-p)));v['long']=int(abs(o@e)>.92 and v['ax']<6.);v['tete']=c-p if v['ax']>.8 else None
    if v['tete'] is None or not v['long'] and abs(v['tete']@e)<.35*np.hypot(*v['tete']): v['tete']=None
    if v['tete'] is None and not v['long']:      # pas de rue : le nez est du cote ou le sol dur finit
        f=[next((r for r in np.arange(2.5,14,.5) if not dessus([c+e*r*s],1)[0]),14) for s in(1,-1)];v['tete']=e*(1 if f[0]<=f[1] else -1)
    if v['tete'] is None: v['tete']=np.array([-e[1],e[0]])
    n=e if not v['long'] else np.array([-e[1],e[0]]);v['tete']=n*(1 if v['tete']@n>0 else -1);v['n']=n*(1 if v['tete']@n>0 else -1);v['u']=np.array([-v['n'][1],v['n'][0]]);return v
VO=[cadre(v) for v in sorted(VO,key=lambda v:(round(v['c'][0],2),round(v['c'][1],2)))];vus=set();PL=[];RG=0
for i,v in enumerate(VO):
    if i in vus: continue
    if v['long'] and v['ax']<1.55: compte['voitures en pleine voie']+=1;vus.add(i);continue
    n,u,c0=v['n'],v['u'],v['c'];pas=(6. if v['long'] else 2.5);prof=2.2 if v['long'] else 5.
    if v['l']>2.15 and not v['long']: pas=3.
    if v['L']>5.1 and not v['long']: prof=6.2
    if v['L']>5.9 and v['long']: pas=7.6
    rang=[(0.,i)]
    for j,w in enumerate(VO):
        if j!=i and j not in vus and w['long']==v['long'] and abs(w['n']@n)>.985 and abs((w['c']-c0)@n)<(.7 if v['long'] else 1.1) and abs((w['c']-c0)@u)<30: rang.append((float((w['c']-c0)@u),j))
    rang.sort();k=[r[1] for r in rang].index(i);G=[rang[k]]
    for sg in(1,-1):
        p=rang[k][0];r=rang[k+1:] if sg>0 else rang[:k][::-1]
        for t,j in r:
            m=max(1,round(abs(t-p)/pas))
            if m>6 or not .80*pas<abs(t-p)/m<1.32*pas: break
            G.append((t,j));p=t
    G.sort();vus|={j for _,j in G};off=float(np.mean([(VO[j]['c']-c0)@n for _,j in G]));t0=[G[0][0]-pas/2];occ=[]
    for (a,ja),(b,jb) in zip(G,G[1:]):
        m=max(1,round((b-a)/pas));p=(b-a)/m;occ.append(ja);t0+=[a+p*(q+.5) for q in range(m)];occ+=[None]*(m-1)
    occ.append(G[-1][1]);t0.append(G[-1][0]+pas/2);cen=lambda a,b:c0+u*(a+b)/2+n*off
    def bonne(a,b):
        c=cen(a,b);e=v['a'];bx=sh.Polygon(coins(c,n,b-a,prof))
        if couvre(c,n,b-a-.05,prof-.05,1)<.985 or any(bx.intersection(q).area>.15 for q in BO): return 0
        for q in OK_.query_ball_point(c,6.):
            p=np.array(OBJ[q][1][:2])-c
            if abs(p@u)<(b-a)/2+.25 and abs(p@n)<prof/2+.25 and not re.search('plaque|feuill|herbe|papier|trait|regard',OBJ[q][0]): return 0
        k_=AT.query(bx.buffer(.45 if v['long'] else 1.6),predicate='intersects');return not len(k_)
    mal=[q for q,j in enumerate(occ) if couvre(cen(t0[q],t0[q+1]),n,t0[q+1]-t0[q],prof,1)<.72]
    if len(mal)>=len(occ): compte['voitures sans place possible']+=len(G);continue
    for sg in(1,-1):
        for q in range(3):
            if len(occ)>=7 or sum(o is None for o in occ)>=4: break
            a=t0[-1] if sg>0 else t0[0]-pas
            if not bonne(a,a+pas): break
            (t0.append(a+pas),occ.append(None)) if sg>0 else (t0.insert(0,a),occ.insert(0,None))
    RG+=1;tr=lambda c,e,w,h,m=.5:forme('peint',c,e,w,h,.5,.95,m,1);li=lieu(*c0);hd=.0
    for q,t in enumerate(t0): compte['traits']+=tr(c0+u*t+n*(off),n,.11,prof)
    if v['long']: compte['traits']+=tr(c0+u*(t0[0]+t0[-1])/2+n*(off-prof/2),u,.11,t0[-1]-t0[0]+.11)
    vides=[q for q,o in enumerate(occ) if o is None and bonne(t0[q],t0[q+1])];us=['']*len(occ)
    if vides and li in('SANG-FROID','DERNIER-RANG','GARE-MINUIT') and not any(p['usage']=='handicape' and p['lieu']==li for p in PL): q=vides.pop(0);us[q]='handicape';compte['handicape']+=forme('fauteuil',cen(t0[q],t0[q+1])-n*(0 if v['long'] else .9),n,1.5,1.5,.35,.97,.97,1)
    if vides:
        q=vides.pop(0);c=cen(t0[q],t0[q+1])
        if v['long'] and any('camion' in VO[j]['nom'] or 'fourgon' in VO[j]['nom'] for _,j in G) or v['long'] and hz(*c0)>.6: us[q]='livraison';compte['livraison']+=forme('livraison',c,n,4.4,.9,.45,.95,.97,1)
        else: us[q]='P';compte['P']+=forme('P',c-n*(0 if v['long'] else .8),n,1.35,1.5 if v['long'] else 1.9,.45,.95,.97,1)
    for q,o in enumerate(occ):
        c=cen(t0[q],t0[q+1]);
        if hz(*c,3)<.45: compte['huile']+=forme('huile',c+n*(0 if v['long'] else 1.),n,1.5,1.5,0,.85,.97,1,sorte=.6)
        a=math.degrees(math.atan2(n[1],n[0]))%360;PL.append(dict(id=len(PL),rangee=RG,lieu=li,x=round(float(c[0]),3),y=round(float(c[1]),3),angle=round(a,2),long=5. if not v['long'] else round(t0[q+1]-t0[q],2),large=round(t0[q+1]-t0[q],2) if not v['long'] else 2.2,sorte='trottoir' if v['long'] else 'bataille',usage=us[q],voiture=VO[o]['nom'] if o is not None else None,decalage=round(float(np.hypot(*(VO[o]['c']-c))),2) if o is not None else None,parcmetre=[round(float(z),2) for z in c+n*(prof/2+.6)]))
    BO.append(sh.Polygon(coins(cen(t0[0],t0[-1]),n,t0[-1]-t0[0],prof)))
for g,L in AX:         # le long des rues de ville : une rangee libre d'un seul cote, loin des carrefours
    if g<=200 or g>=300 or L.length<34: continue
    mi=pt(L,L.length/2);li=lieu(*mi)
    if li not in('VERTIGE','COUP-FRANC','CENT-MARCHES','GARE-MINUIT','DERNIER-RANG','SANG-FROID') or any(p['sorte']=='trottoir' and math.hypot(p['x']-mi[0],p['y']-mi[1])<26 for p in PL): continue
    fini=0
    for sg in((1,-1) if hz(*mi)<.5 else (-1,1)):
        for s0 in np.arange(L.length/2-9.,L.length-28.,3.) if not fini else ():
            a,b=pt(L,s0),pt(L,s0+18.);o=(b-a)/np.hypot(*(b-a));n=np.array([-o[1],o[0]])*sg;hw=min(larg(pt(L,s0+k),o) for k in(1,9,17))
            if hw<2.75 or hw>5 or L.interpolate(s0+9).distance(sh.LineString([a,b]))>.35: continue
            cs=[a+o*(3.+6*k)+n*(hw-1.13) for k in range(3)]
            if any(couvre(c,n,5.95,2.15)<.985 or any(sh.Polygon(coins(c,n,6.,2.2)).intersection(q).area>.15 for q in BO) or BK.query(c+n*1.1)[0]>1.2 or any(abs((np.array(OBJ[q][1][:2])-c)@o)<3.2 and abs((np.array(OBJ[q][1][:2])-c)@n)<1.35 for q in OK_.query_ball_point(c,5.)) for c in cs): continue
            fini=1;RG+=1;compte['rangees libres']+=1
            for k in range(4): compte['traits']+=forme('peint',a+o*6.*k+n*(hw-1.13),n,.11,2.2,.5,.95,.5)
            compte['traits']+=forme('peint',a+o*9.+n*(hw-2.23),o,.11,18.11,.5,.95,.5);lv=int(hz(*a)>.5);compte['livraison' if lv else 'P']+=forme('livraison',cs[lv],n,4.4,.9,.45,.95,.97) if lv else forme('P',cs[0],n,1.35,1.5,.45,.95,.97);BO.append(sh.Polygon(coins(cs[1],n,18.,2.2)))
            for k,c in enumerate(cs): PL.append(dict(id=len(PL),rangee=RG,lieu=li,x=round(float(c[0]),3),y=round(float(c[1]),3),angle=round(math.degrees(math.atan2(n[1],n[0]))%360,2),long=6.,large=2.2,sorte='trottoir',usage=('livraison' if lv and k==1 else 'P' if not lv and k==0 else ''),voiture=None,decalage=None,parcmetre=[round(float(z),2) for z in c+n*1.7]))
            break
# ---- 6. nids-de-poule (par groupes a la campagne) et traces dans les virages
pont=[lis(f)[0][:,[0,2]]*[1,-1] for f in J if f['n'] in('platelage','voute','couvercle')];PN=cKDTree(np.concatenate(pont)) if pont else None
def trou(c,rn,e):
    a=rn.uniform(0,6.283);w=rn.uniform(1.25,2.25)
    if PN is not None and PN.query(c)[0]<7 or not libre(c,.8) or OK_.query(c)[0]<1.1: return 0
    k=forme('trou%d'%rn.integers(4),c,(math.cos(a),math.sin(a)),w,w*rn.uniform(.8,1.1),0,1.,.72,sorte=0)
    if k: TRO.append(c)
    return k
TRO=[]
for g,L in AX:
    p0=L.coords[0];rn=np.random.default_rng(int(abs(p0[0])*10)*7919+int(abs(p0[1])*10));rue=g<300;s=rn.uniform(20,200) if not rue else rn.uniform(8,30)
    while s<L.length-5:
        for _ in range(1 if rue else rn.integers(1,5)):
            s2=s+rn.uniform(0,9);
            if s2>L.length-3: continue
            p=pt(L,s2);o=pt(L,min(s2+.5,L.length))-pt(L,s2-.5);o/=np.hypot(*o)+1e-9;hw=min(larg(p,o),6.);v=rn.choice([-1,1])*(rn.choice([.8,2.2]) if rn.random()<.7 else hw-.7)+rn.normal()*.18;v=np.clip(v,-hw+.6,hw-.6);compte['trous rue' if rue else 'trous campagne']+=trou(p+np.array([-o[1],o[0]])*v,rn,o)
        s+=rn.uniform(36,62) if rue else rn.uniform(150,285)
    if not rue:
        s=20.
        while s<L.length-20:
            a,b,c=(pt(L,s+k) for k in(-9,0,9));t=(b-a)[0]*(c-b)[1]-(b-a)[1]*(c-b)[0];an=math.asin(max(-1,min(1,t/(np.hypot(*(b-a))*np.hypot(*(c-b))+1e-9))))
            if abs(an)>.38 and hz(*b)<.5:
                o=(c-a)/np.hypot(*(c-a));nn=np.array([-o[1],o[0]])
                for k in(-1,0,1):
                    p=pt(L,s+k*5.4);q=pt(L,s+k*5.4+.6)-pt(L,s+k*5.4-.6);q/=np.hypot(*q);m=np.array([-q[1],q[0]])
                    for v in(.95,2.4): compte['virages']+=forme('pneu%d'%(k&1),p-m*np.sign(an)*(v-.15*k*k),(-q[1],q[0]),6.,.25,0,.62,.95)
                s+=26
            s+=7
# les cours sans axe (port, usine…) : un trou pour 750 m2
for g in np.unique(GR[PRI==2]):
    k=np.flatnonzero((GR==g)&(LA>50).all(1));a=sh.area(TG[k]);
    if g==200 or a.sum()<1500: continue
    rn=np.random.default_rng(int(g));
    for i in rn.choice(k,int(a.sum()/200),p=a/a.sum()): c=T2[i].mean(0);compte['trous cours']+=trou(c,rn,(1,0)) if libre(c,2.) and all(np.hypot(*(c-t))>4.5 for t in TRO) else 0
sys.path.insert(0,D+'../remplit/chantiers')
if os.path.exists(D+'../remplit/chantiers/marques.json') and os.environ.get('REMPLIT'): import marques;compte['cases neuves']=marques.pose(F_,ATL)
# ---- 7. ecrire
OUT=[];o=0;Lj=[]
def met(b):
    global o
    r=o;OUT.append(b);o+=len(b);e=(4-o%4)%4
    if e: OUT.append(b'\0'*e);o+=e
    return r
for f in J:
    nv=f['nv'];w=4 if nv>65535 else 2;ta=dict(p=nv*6,q=nv*4,u=nv*8,b=nv*(8 if f['m'].startswith('sol_') else 4),x=f['ni']*w);nw=bouts.get(id(f),{});Lj.append({**f,**{k:met(nw[k] if k in nw else B[f[k]:f[k]+v]) for k,v in ta.items()}})
G=collections.defaultdict(list)
for q in F_: m=q[0].mean(0);G[int((m[0]+R_)//128)*100+int((m[2]+R_)//128)].append(q)
tri=0
for k in sorted(G):
    V,Nn,U,Cc,X=[],[],[],[],[];b=0
    for v,n,u,x,c,im in sorted(G[k],key=lambda q:(q[5].startswith('trou'),q[5]!='huile')): V.append(v);Nn.append(n);U.append(u);X.append(x+b);b+=len(v);Cc.append(np.tile(np.array(c,'u1'),(len(v),1)))
    P,Nn,U,Cc,X=map(np.concatenate,(V,Nn,U,Cc,X));Z,ix,iv=np.unique(np.concatenate([np.round(P,3),np.round(U,4),Cc],1),axis=0,return_index=True,return_inverse=True);X=iv.ravel()[X];P,Nn,U,Cc=P[ix],Nn[ix],U[ix],Cc[ix];mn=P.min(0);sz=np.maximum(P.max(0)-mn,1e-3);mn=np.round(mn,3)-.001;sz=np.round(sz,4)+.003;tri+=len(X)
    Lj.append(dict(n='marquage',m='rt_marques',k=k,nv=len(P),ni=int(X.size),mn=[float(round(v,4)) for v in mn],sz=[float(round(v,4)) for v in sz],p=met(np.round((P-mn)/sz*65535).astype('<u2').tobytes()),q=met(np.concatenate([np.round(Nn*127),np.zeros((len(P),1))],1).astype('i1').tobytes()),u=met(U.astype('<f4').tobytes()),b=met(Cc.astype('u1').tobytes()),x=met(X.astype('<u4' if len(P)>65535 else '<u2').tobytes()),lieu=ME))
for f in Lj:
    if f.get('lieu')==ME: f['passages']=PASS;break
z=gzip.compress(b''.join(OUT),9,mtime=0);open(PR+'m2_voies.bin.gz','wb').write(z);json.dump(Lj,open(PR+'m2_voies.json','w'),separators=(',',':'))
for n in os.listdir(D+'img'): shutil.copyfile(D+'img/'+n,PR+n)
json.dump(PL,open(os.environ.get('PLACES',D+'places.json'),'w',encoding='utf8'),ensure_ascii=False,indent=0)
json.dump(dict(trous=[[round(float(v),2) for v in t] for t in TRO],carrefours=[[round(float(v),2) for v in(*b[2],*b[3],b[1])] for b in BT]),open(D+'essai/reperes.json','w')) if os.path.isdir(D+'essai') else 0;print('hors sol dur :',dict(HS))
print('ROUTES : %d rues bombees, %d places (%d avec voiture) en %d rangees, %d formes, %d triangles, %.2f Mo'%(nb,len(PL),sum(p['voiture'] is not None for p in PL),RG,len(F_),tri,len(z)/1e6));print(dict(compte));print(collections.Counter((p['lieu'],p['sorte']) for p in PL))
