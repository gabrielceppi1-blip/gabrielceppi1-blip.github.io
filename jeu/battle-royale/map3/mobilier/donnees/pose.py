"""pose.py <pret> [data] : MOBILIER DE RUE, apres tous les lieux et avant « transport ». Lit les sols, murs, portes, voitures et chemins de bots poses a ce moment-la ; ote d'abord ses propres objets (mo_*) : relancable."""
import sys,shutil,collections;from commun_mo import *
D=Q+'mobilier/';E=Etat(sys.argv[1]);PR=E.PR;DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;C=E.C;K=json.load(open(D+'pret/mo_kit.json'))['assets'];js=lambda n:json.load(open(D+'donnees/'+n)) if os.path.exists(D+'donnees/'+n) else [];INST=collections.defaultdict(list)
DIM=dict(feu=(.35,.35),potence=(.4,.4),lampe=(.4,.4),reverbere=(.5,.5),globes=(.4,.4),horloge=(.5,.5),poteau=(.35,.35),stop=(.35,.3),corbeille=(.6,.6),poubelle=(.6,.6),bois=(.7,.66),benne=(2.1,1.),borne=(.45,.45),borne_j=(.45,.45),lettres=(.62,.6),journaux=(.5,.55),parcmetre=(.25,.2),cabine=(1.02,1.05),velos=(2.3,1.75),bloc=(2.,.5),jardiniere=(.66,.66),terrasse=(1.7,1.75),colonne_a=(1.6,1.6),colonne_b=(1.6,1.6))
fam=lambda n:'borne' if n.startswith('borne') else 'colonne' if n.startswith('colonne') else 'lampe' if n in('lampe','reverbere','globes') else n
EQ=dict(lampe=LAMPE,corbeille=re.compile('poubelle'),poubelle=re.compile('poubelle'),bois=re.compile('poubelle'),bloc=re.compile('banc$'),velos=re.compile('velos'),terrasse=re.compile('terrasse'),jardiniere=re.compile('_bac$|plante'),colonne=re.compile('kiosque'))
def met(L,n,x,y,a,z=None,dz=0.,dim=None):
    w,d=dim or DIM.get(n,(.3,.3));p=rect(x,y,a,w,d);c=[haut(E,L,x,y)]+([haut(E,L,*q) for q in list(p.exterior.coords)[:4]] if max(w,d)>.9 else []);z=(min(c) if len(c)<2 else sorted(c)[1]) if z is None else z;L.pose.append(dict(n=n,x=x,y=y,p=p));INST['mo_'+n].append([round(float(x),3),round(float(y),3),round(float(z+dz),3),round(float(a)%360,2),1,0])
def plein(L,x,y,cap=16.):
    """the street already carries its 16 objects for 100 m, lamps included"""
    p=sh.Point(x,y)
    for ax,w in L.ax:
        if ax.length<25 or ax.distance(p)>w+2.6: continue
        g=ax.buffer(w+2.6);n=sum(g.contains(sh.Point(q[1:])) for q in L.fixe)+sum(g.contains(sh.Point(q['x'],q['y'])) for q in L.pose if q['n'] not in('egout','grille'))
        if (n+1)*100/ax.length>cap: return True
    return False
def tente(L,n,cd,nb,dm,ecart=3.2,dens=11,bonus=None,**kw):
    """nb objects, each as far as possible from its own kind"""
    w,d=DIM.get(n,(.35,.3));f=fam(n);ok=0;cd=np.asarray(cd,float).reshape(-1,3)
    while ok<nb and len(cd):
        e=EQ.get(f);M=[(q['x'],q['y']) for q in L.pose if fam(q['n'])==f]+[(q[1],q[2]) for q in L.fixe if e and e.search(q[0])];T=[(q['x'],q['y']) for q in L.pose if q['n'] not in('egout','grille')]+[q[1:] for q in L.fixe];dd=lambda P:np.min(np.hypot(cd[:,None,0]-np.array(P)[None,:,0],cd[:,None,1]-np.array(P)[None,:,1]),1) if P else np.full(len(cd),60.)
        a,b=dd(M),dd(T);s=np.minimum(a,60)+.5*np.minimum(b,9)+(np.array([bonus(*q) for q in cd]) if bonus else 0);s[(a<dm)|(b<ecart)]=-1e9;fini=True
        for i in np.argsort(-s,kind='stable')[:500]:
            if s[i]<-1e8: break
            x,y,g=cd[i]
            if dens and sum(math.hypot(x-t[0],y-t[1])<25 for t in T)>=dens: continue
            if dens and plein(L,x,y): continue
            if libre(E,L,rect(x,y,g,w,d),**kw): met(L,n,x,y,g);ok+=1;fini=False;break
        if fini: break
    return ok
def rive(L,n,recul=.35,vers='rue'):
    """along the kerb; vers: rue = faces the road, trafic = faces the cars that arrive, dos = faces the pavement"""
    d=DIM.get(n,(.35,.3))[1]
    if not len(L.kb): return []
    k=L.kb;x=k[:,0]+k[:,2]*(recul+d/2);y=k[:,1]+k[:,3]*(recul+d/2);f=dict(rue=-k[:,2:],dos=k[:,2:],trafic=np.stack([k[:,3],-k[:,2]],1))[vers];return np.stack([x,y,np.degrees(np.arctan2(f[:,1],f[:,0]))+90],1)
def grille_sol(L,g,pas):
    if g.is_empty: return np.zeros((0,2))
    a,b,c,d=g.bounds;X,Y=np.meshgrid(np.arange(a,c,pas),np.arange(b,d,pas));X,Y=X.ravel(),Y.ravel();k=sh.contains_xy(g,X,Y);return np.stack([X[k],Y[k]],1)
def adosse(L,n,loin=0.):
    """back against a wall, in the open"""
    w,d=DIM.get(n,(.6,.6));P=grille_sol(L,L.sol,1.2);O=[]
    if not L.murs or not len(P): return []
    pt=sh.points(P);i,k=L.tm.query_nearest(pt,all_matches=False);sl=sh.shortest_line(L.tm.geometries[k],pt[i]);co=sh.get_coordinates(sl).reshape(-1,2,2);l=np.hypot(*(co[:,1]-co[:,0]).T);g=(l>.5)&(l<2.2)
    for m,q,h in zip(co[g][:,0],co[g][:,1],l[g]):
        f=(q-m)/h
        if loin and L.rue.distance(sh.Point(m))<loin: continue
        t=np.array([-f[1],f[0]])
        if all(dmin(L.tm,sh.Point(m+f*.12+t*s*w/2))<.3 for s in(-1,1)) and dmin(L.tm,sh.Point(m+f*(d+1.5)))>.9: O.append((*(m+f*(d/2+.10)),face(f)))
    return O
def sur_place(L,n,b0=.9,b1=2.6):
    if L.place.is_empty: return []
    g=L.place.buffer(-b0).difference(L.place.buffer(-b1));c=L.place.centroid;return [(x,y,face((c.x-x,c.y-y))) for x,y in grille_sol(L,g,1.1)]
AD=dict(mur=.04)
def equipe(L,dos,mod): L.kb=bords(L);L.ax=plan(dos,mod) if dos else [];L.J=carrefours(L.ax);return L
def passages(L,mx,dm=17.):
    """a crossing is announced on the right of the cars that arrive, one metre before the stripes"""
    n=0
    for g in L.passages:
        c=np.array([g.centroid.x,g.centroid.y]);B=[(x,y,a) for x,y,a in rive(L,'s_passage',vers='trafic') if 1.<g.distance(sh.Point(x,y))<4.5 and np.array([math.cos(math.radians(a-90)),math.sin(math.radians(a-90))])@(np.array([x,y])-c)>1.]
        if n<mx: n+=tente(L,'s_passage',B,1,dm,ecart=1.6,dens=0,mur=.8)
    return n
def egouts(L,pas=30.,nb=60):
    ok=0
    for j,(ax,w) in enumerate(L.ax):
        s=8.+3*(j%3)
        while s<ax.length-4 and ok<nb:
            for t in(0,1.5,-1.5,3,-3,4.5,6):
                c=ax.interpolate(s+t);e=ax.interpolate(s+t+.4);u=np.array([e.x-c.x,e.y-c.y]);u/=np.hypot(*u)+1e-9;g=.75*(1 if ok%2 else -1);x,y=c.x-u[1]*g,c.y+u[0]*g;p=sh.Point(x,y).buffer(.5)
                if not L.rue.contains(p) or dmin(L.to,p)<.15 or any(q.distance(p)<.3 for q in L.passages) or any(q['n']=='egout' and math.hypot(q['x']-x,q['y']-y)<18 for q in L.pose): continue
                z=[haut(E,L,x+a,y+b) for a,b in((0,0),(.35,0),(-.35,0),(0,.35),(0,-.35))]
                if max(z)-min(z)>.03: continue
                met(L,'egout',x,y,math.degrees(math.atan2(u[1],u[0])),z=max(z));ok+=1;break
            s+=pas
    gr=0
    for x,y,a in rive(L,'grille',recul=-.35-.21*2+.12):
        p=rect(x,y,a,.72,.42);z=[haut(E,L,*q) for q in list(p.exterior.coords)[:4]]
        if gr<nb and L.rue.contains(p) and max(z)-min(z)<=.035 and dmin(L.to,p)>.1 and all(q.distance(p)>.5 for q in L.passages) and all(math.hypot(q['x']-x,q['y']-y)>(34 if q['n']=='grille' else 1.2) for q in L.pose): met(L,'grille',x,y,a,z=max(z));gr+=1
    return ok,gr
def bus(L,affiche=True):
    for o in C['inst'].get('vt_abribus',[]):
        if math.hypot(o[0]-L.c[0],o[1]-L.c[1])>L.r: continue
        g=math.radians(o[3]);u=np.array([math.cos(g),math.sin(g)]);v=np.array([-u[1],u[0]]);X=[(*(np.array(o[:2])+u*s*t+v*w),face(np.array([L.kb[np.argmin(np.hypot(*(L.kb[:,:2]-o[:2]).T)),3],-L.kb[np.argmin(np.hypot(*(L.kb[:,:2]-o[:2]).T)),2]])) if len(L.kb) else o[3]) for t in(3.4,4.2,5.) for s in(1,-1) for w in(-.6,-.2,.3)]
        tente(L,'s_bus',X,1,40,ecart=0.,dens=0,mur=.8,seul=.5)
        if affiche: q=np.array(o[:2])-u*2.245+v*.15;INST['mo_affiche_abri'].append([round(float(q[0]),3),round(float(q[1]),3),round(o[2]+1.2,3),round((o[3]+face((-1,0)))%360,2),1,0])
def dirs(a): g=math.radians(a-90);return np.array([math.cos(g),math.sin(g)])
def centre_ville():
    L=equipe(E.lieu('VERTIGE',122),'rue29','plan_vt');J=js('fils.json');vus={}
    # poteaux et fils des rues secondaires
    for i,q in enumerate((J or {}).get('poteaux',[])):
        if libre(E,L,rect(q['x'],q['y'],0,.3,.3),mur=.6,obs=.35,bots=.2): met(L,'poteau',q['x'],q['y'],q['a']);vus[i]=1
    for k,(i,j) in enumerate((J or {}).get('fils',[])):
        if i in vus and j in vus: q=J['poteaux'][i];INST['mo_fils_%02d'%k].append([q['x'],q['y'],round(haut(E,L,q['x'],q['y']),3),0,1,0])
    # feux aux trois plus grands carrefours, STOP ailleurs
    JJ=sorted(L.J,key=lambda j:-sum(w for _,w,_ in j[1])-.01*len(j[1]));FX=[];ns=0
    KT=np.array(rive(L,'feu',vers='trafic'))
    def arrive(j,u,n):
        x,y=j;dr=np.array([-u[1],u[0]]);r=KT[:,:2]-np.array(j);s=r@u;lat=r@dr;f=np.stack([np.cos(np.radians(KT[:,2]-90)),np.sin(np.radians(KT[:,2]-90))],1);k=(s>3.5)&(s<14)&(lat>1.)&(lat<7)&(f@u>.8);cz=[(np.array([g.centroid.x,g.centroid.y])-np.array(j)) for g in L.passages];cz=[c@u for c in cz if 2<c@u<13 and abs(c@dr)<3];but=(min(cz)+2.3) if cz else 6.5
        for q in KT[k][np.argsort(abs(s[k]-but))][:14]:
            g=np.array([-dirs(q[2])[1],dirs(q[2])[0]])
            if libre(E,L,rect(q[0],q[1],q[2],*DIM[n]),mur=.7,obs=.35,seul=.6,bots=.2) and (n!='potence' or dmin(L.tm,sh.LineString([q[:2],q[:2]-dr*3.9]))>.5): met(L,n,*q);return 1
        return 0
    for j,B in JJ:
        if len(FX)<3 and all(math.dist(j,k)>30 for k in FX):
            B=sorted(B,key=lambda b:-b[1]);n=0
            for i,(u,w,_) in enumerate(B): n+=(arrive(j,u,'potence') if i==0 else 0) or arrive(j,u,'feu')
            if n: FX.append(j);print('  feux',n,'sur',len(B),'arrivees')
        elif all(math.dist(j,k)>16 for k in FX):
            k=min(range(len(B)),key=lambda k:max([0]+[-(B[a][0]@B[b][0]) for a in range(len(B)) for b in range(a) if a!=k and b!=k])*-1+B[k][1]*.05)
            if all(math.dist(j,(q['x'],q['y']))>22 for q in L.pose if q['n']=='stop'): ns+=arrive(j,B[k][0],'stop')
    # noms de rue : une plaque par rue, le meme nom partout
    NR={0:0,2:1,3:2,4:3,5:4,6:5,7:6};nr=0
    for j,B in L.J:
        I=list(dict.fromkeys(i for _,_,i in B if i in NR))[:2]
        if len(I)<2: continue
        for q in sorted(rive(L,'rue',recul=.45),key=lambda q:abs(math.dist(q[:2],j)-6.2))[:60]:
            if 3.5<math.dist(q[:2],j)<12 and libre(E,L,rect(*q,.3,.3),mur=1.2,obs=.4,seul=.7,bots=.2):
                for t,i in enumerate(I):
                    u=next(b[0] for b in B if b[2]==i);A=[math.degrees(math.atan2(s*u[1],s*u[0])) for s in(1,-1)];a=max(A,key=lambda a:L.rue.distance(sh.Point(q[0]+1.*math.cos(math.radians(a)),q[1]+1.*math.sin(math.radians(a)))));z=haut(E,L,q[0],q[1])-(.26 if t else 0);INST['mo_rue_%02d'%NR[i]].append([round(float(q[0]),3),round(float(q[1]),3),round(z,3),round(a%360,2),1,0])
                L.pose.append(dict(n='rue',x=q[0],y=q[1],p=rect(*q,.3,.3)));nr+=1;break
    print('  stop',ns,'coins de rue nommes',nr,'passages signales',passages(L,6))
    # parcmetres : quatre, devant des voitures garees
    best=[]
    V=[g.centroid for g,n in L.obs if re.search('taxi|citadine|break|fourgon|camionnette|berline',n) and L.rue.distance(g.centroid)<1.6];P=rive(L,'parcmetre',recul=.3,vers='dos')
    for v in V:
        o=min(P,key=lambda q:math.hypot(q[0]-v.x,q[1]-v.y))
        if math.hypot(o[0]-v.x,o[1]-v.y)>3.6: continue
        t=np.array([math.cos(math.radians(o[2])),math.sin(math.radians(o[2]))]);r=[]
        for k in range(-3,4):
            w=o[:2]+t*5.6*k;q=min(P,key=lambda q:math.hypot(*(q[:2]-w)))
            if math.hypot(*(q[:2]-w))<1. and libre(E,L,rect(*q,.25,.2),mur=1.,obs=.25,bots=.15): r.append(q)
            elif len(r)>=3: break
            else: r=[]
        if len(r)>len(best): best=r[:4]
    # 29 dec. (chef) : un parcmetre pour deux cases dessinees par l'equipe des routes (routes/places.json), cinq par rangee au plus, seize en tout
    f_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../routes/places.json')
    if os.path.exists(f_):
        R_={};nv=[]
        for q in json.load(open(f_)):
            if q['lieu']=='VERTIGE' and q['sorte']=='trottoir' and q['usage'] in('','P'): R_.setdefault(q['rangee'],[]).append(q['parcmetre'])
        for g in sorted(R_.values(),key=len,reverse=True):
            r=[]
            for x_,y_ in g[::2]:
                q=min(P,key=lambda q:math.hypot(q[0]-x_,q[1]-y_))
                if math.hypot(q[0]-x_,q[1]-y_)<1.5 and all(math.hypot(q[0]-w[0],q[1]-w[1])>4.5 for w in nv+r) and len(r)<5 and len(nv)+len(r)<16 and libre(E,L,rect(*q,.25,.2),mur=1.,obs=.25,bots=.15): r.append(q)
            nv+=r
        if len(nv)>len(best): best=nv
    [met(L,'parcmetre',*q) for q in best];bus(L);PA=L.place.centroid;pres=lambda x,y,a:-.25*math.hypot(x-PA.x,y-PA.y)
    print('  parcmetres',len(best),'horloge',tente(L,'horloge',sur_place(L,'horloge',.8,4.),1,0,dens=0,bonus=pres),'colonnes',tente(L,'colonne_a',sur_place(L,'colonne_a',1.4,5.)+list(rive(L,'colonne_a',.5)),1,16,dens=0,bonus=pres),tente(L,'colonne_b',rive(L,'colonne_b',.5),1,28,dens=0,mur=1.2),
      'cabine',tente(L,'cabine',adosse(L,'cabine'),1,0,bonus=pres,**AD),'lettres',tente(L,'lettres',rive(L,'lettres'),2,60,bonus=pres),'journaux',tente(L,'journaux',rive(L,'journaux',vers='dos'),2,60,bonus=pres),'velos',tente(L,'velos',adosse(L,'velos')+list(rive(L,'velos',.5)),2,45,seul=1.2,**AD))
    # deux terrasses : une table et un bac de plantes, contre une facade large
    for _ in range(2):
        if tente(L,'terrasse',[q for q in adosse(L,'terrasse') if L.rue.distance(sh.Point(q[:2]))<7],1,24,mur=.04,porte=2.2,bots=.2,bonus=lambda x,y,a:-1.5*math.hypot(x-PA.x,y-PA.y)):
            q=L.pose[-1];tente(L,'jardiniere',[p for p in adosse(L,'jardiniere') if 1.4<math.dist(p[:2],(q['x'],q['y']))<3.2],1,12,ecart=1.3,dens=0,seul=.35,porte=1.6,**{'mur':.04})
    print('  terrasses',sum(q['n']=='terrasse' for q in L.pose),'bennes',tente(L,'benne',adosse(L,'benne',5.),3,42,dens=0,**AD),'lampes',tente(L,'lampe',rive(L,'lampe'),6,23,dens=12),'corbeilles',tente(L,'corbeille',rive(L,'corbeille'),6,28),'bornes',sum(tente(L,'borne' if i%2 else 'borne_j',rive(L,'borne'),1,48) for i in range(5)),'bois',tente(L,'bois',rive(L,'bois'),4,34),'poubelles',tente(L,'poubelle',adosse(L,'poubelle',2.),5,26,**AD),'bancs',tente(L,'bloc',rive(L,'bloc',.45,'dos'),4,24),
      'panneaux',tente(L,'s_p',[q for q in rive(L,'s_p',vers='trafic') if best and 4<min(math.dist(q[:2],b[:2]) for b in best)<9],1,0,ecart=1.5,dens=0,mur=.8),tente(L,'s_vitesse',rive(L,'s_vitesse',vers='trafic'),2,80,bonus=lambda x,y,a:.4*math.hypot(x-PA.x,y-PA.y)),tente(L,'s_stat',rive(L,'s_stat',vers='trafic'),2,70),'egouts, grilles',egouts(L))
    n=0
    for i,q in enumerate(js('murs.json')):
        b=(C['inst'].get(q['bat']) or [None])[0]
        if b: g=math.radians(b[3]);INST['mo_affiche_%02d'%i].append([round(b[0]+q['u']*math.cos(g)-q['v']*math.sin(g),3),round(b[1]+q['u']*math.sin(g)+q['v']*math.cos(g),3),round(b[2]+q['z'],3),round((b[3]+q['a'])%360,2),1,0]);n+=1
    print('  affiches',n);return L
# ---- les autres lieux : (dossier, plan, rayon, [(objet, combien, ecart entre deux pareils, ou)])
R,M_,PL='rive','mur','place'
LX={'CENT-MARCHES':('place29','plan_cm',95,[('reverbere',8,22,R),('horloge',1,0,PL),('corbeille',3,28,R),('bloc',3,24,PL),('lettres',1,0,R),('velos',1,0,M_),('borne',1,0,R),('s_p',1,0,'trafic')]),
 'SANG-FROID':('hopital29','plan_sf',115,[('s_urgences',1,0,'urg'),('s_hopital',1,0,'trafic'),('corbeille',4,28,R),('bois',2,34,M_),('bloc',3,24,R),('s_p',1,0,'trafic'),('s_vitesse',1,0,'trafic'),('lettres',1,0,R),('borne',2,48,R),('cabine',1,0,M_)]),
 'GARE-MINUIT':('gare30','plan_gm',110,[('horloge',1,0,PL),('reverbere',5,22,R),('corbeille',3,28,R),('bois',2,34,M_),('bloc',3,24,PL),('s_p',1,0,'trafic'),('cabine',1,0,M_),('velos',1,0,M_),('lettres',1,0,R),('journaux',1,0,M_)]),
 'COUP-FRANC':('stade29','plan_cf',130,[('globes',8,22,R),('corbeille',4,30,R),('bois',3,36,M_),('bloc',4,24,R),('s_p',2,70,'trafic'),('velos',1,0,M_),('borne',2,50,R)]),
 'DERNIER-RANG':(None,'',80,[('s_enfants',2,45,'trafic'),('corbeille',2,30,M_),('bois',1,0,M_),('bloc',2,26,M_),('s_p',1,0,'trafic'),('lettres',1,0,R),('borne',1,0,R),('poubelle',1,0,M_)]),
 'GRAND-FRISSON':('fete29','plan_gf',110,[('corbeille',4,30,PL),('bois',3,36,M_),('bloc',3,24,PL),('s_p',1,0,'trafic'),('velos',1,0,M_)]),
 'CLAIR-ALLÉE':(None,'',55,[('poubelle',2,24,M_),('borne',1,0,R),('s_vitesse',1,0,'trafic'),('bloc',1,0,R)]),'BONNE-AFFAIRE':(None,'',50,[('bois',1,0,M_),('poubelle',1,0,M_),('s_p',1,0,'trafic'),('velos',1,0,M_),('lettres',1,0,M_),('benne',1,0,M_)]),
 'PLEIN-PHARE':(None,'',50,[('bois',1,0,M_),('benne',1,0,M_),('s_p',1,0,'trafic'),('journaux',1,0,M_),('cabine',1,0,M_),('borne',1,0,R)]),'MARÉE-BASSE':(None,'',55,[('corbeille',1,0,M_),('bois',1,0,M_),('s_p',1,0,'trafic'),('velos',1,0,M_),('bloc',1,0,M_)])}
def autre(nom):
    dos,mod,r,W=LX[nom]
    if nom not in E.noms or not any(b.get('lieu')==nom for b in C['bat']): print(nom,': pas encore pose, rien fait');return None
    L=equipe(E.lieu(nom,r),dos,mod);out=[]
    for n,nb,dm,ou in W:
        if ou==PL and L.place.is_empty: ou=R
        if ou=='urg': b=next((q for q in L.bat if 'urgences' in q[0]),None);cd=rive(L,n,vers='trafic');cd=[q for q in cd if b and 12<math.dist(q[:2],b[1:3])<45] if len(cd) else [];cd=[q for q in cd if (lambda u,f:f[0]*u[1]-f[1]*u[0])((np.array(b[1:3])-q[:2]),-dirs(q[2]))<0]
        else: cd=adosse(L,n) if ou==M_ else sur_place(L,n,1.,3.) if ou==PL else rive(L,n,vers='trafic' if ou=='trafic' else 'dos' if n=='bloc' else 'rue')
        if ou==M_ and not L.nappes: cd=[q for q in cd if dirs(q[2])@(np.array(L.c)-q[:2])>.35*math.dist(L.c,q[:2])]      # back to the wall, looking into the place: never in the meadow behind it
        k=tente(L,n,cd,nb,dm,dens=9,**(AD if ou==M_ else dict(mur=1.2)));out.append('%s %d/%d'%(n,k,nb))
    if L.nappes: out.append('passages %d'%passages(L,3));bus(L,False)
    if L.ax and not any(k.startswith('vt_plaque') and any(math.hypot(o[0]-L.c[0],o[1]-L.c[1])<r for o in v) for k,v in C['inst'].items()): out.append('egouts, grilles %s'%(egouts(L),))
    print(nom,'rue %.0f m2, sol %.0f'%(L.rue.area,L.sol.area),', '.join(out));return L
LL=[]
for nom in['VERTIGE',*LX]:
    try: q=centre_ville() if nom=='VERTIGE' and any(b.get('lieu')==nom for b in C['bat']) else autre(nom) if nom in LX else None
    except Exception as e: import traceback;traceback.print_exc(limit=4);print(nom,'SAUTE :',str(e)[:120]);q=None
    if q: LL.append(q)
# ---- campagne
arb=np.array([o[:2] for n,q in C['inst'].items() if n.startswith(('arbre','sapin','pin','rocher','entrepot','buisson')) for o in q]);nc=0
for n,x,y,a in [(q['nom'],q['x'],q['y'],0.) for q in js('poteaux.json')]+[tuple(q) for q in js('campagne.json')]:
    if n in K and np.hypot(*(arb-np.array([x,y])).T).min()>.9: INST[n].append([x,y,round(E.terrain(x,y)-.03,3),a,1,0]);nc+=1
manque=[n for n in INST if n not in K];assert not manque,manque
C['inst'].update({n:INST[n] for n in sorted(INST)});json.dump(C,open(PR+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));PQ=json.load(open(PR+'m2_paquets.json'));PQ={k:v for k,v in PQ.items() if not k.startswith('mo_')};PQ.update({n:['mo_kit'] for n in K});json.dump(PQ,open(PR+'m2_paquets.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));ME=sorted(f for f in os.listdir(D+'pret') if f.startswith('mo_'));[shutil.copyfile(D+'pret/'+f,PR+f) for f in ME]
fj=DA+'fichiers.json' if DA else ''
if fj and os.path.exists(fj): Lf=[q for q in json.load(open(fj)) if not q[0].startswith('mo_')]+[[f,os.path.abspath(PR+f),os.path.getsize(PR+f)] for f in ME if f.endswith('.webp')];json.dump(Lf,open(fj,'w'),ensure_ascii=False,separators=(',',':'))
print('MOBILIER :',sum(map(len,INST.values())),'objets,',len(INST),'sortes ; campagne',nc)
# ---- le compte : par rue, et la distance entre deux objets pareils
for L in LL:      # nothing in the way of the bots nor of a door
    H_=[q for q in L.pose if q['n'] not in('egout','grille')];print('controle',L.nom,': chemin de bot le plus pres %.2f m, porte la plus proche %.1f m (%d portes), %d objets'%(min(dmin(L.tb,q['p']) for q in H_),min([math.hypot(q['x']-a,q['y']-b) for q in H_ for a,b in L.portes] or [99]),len(L.portes),len(H_)))
RA=['# par rue de VERTIGE : longueur, objets (lampadaires compris, plaques au sol non), pour 100 m']
import textes_mo as TX
for L in LL:
    if L.nom=='VERTIGE':
        for i,(ax,w) in enumerate(L.ax): g=ax.buffer(w+2.6);A=[q[0] for q in L.fixe if g.contains(sh.Point(q[1:]))];B=[q['n'] for q in L.pose if q['n'] not in('egout','grille') and g.contains(sh.Point(q['x'],q['y']))];RA.append('%d %s %.0f m : %d deja la + %d = %.1f pour 100 m'%(i,TX.RUES[{0:0,2:1,3:2,4:3,5:4,6:5,7:6}[i]] if i in(0,2,3,4,5,6,7) else '-',ax.length,len(A),len(B),(len(A)+len(B))*100/ax.length))
    G=collections.defaultdict(list);[G[q['n']].append((q['x'],q['y'])) for q in L.pose];RA.append('## '+L.nom+' : '+' ; '.join('%s x%d, le plus pres %.0f m'%(n,len(P),min(math.dist(a,b) for k,a in enumerate(P) for b in P[:k])) if len(P)>1 else n+' x1' for n,P in sorted(G.items())))
open(D+'compte.txt','w').write('\n'.join(RA)+'\n')
