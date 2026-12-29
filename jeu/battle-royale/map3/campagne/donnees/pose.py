"""pose.py <pret> [data] [fichiers.json] : LA CAMPAGNE HABITEE, 34 petites scenes + 10 affiches en ville. A passer apres tous les lieux et avant « transport ». Se relance sans rien doubler (ca_marque.json).
Change m2_carte, m2_jeu (bots, coffres), m2_sol, m2_paquets, m2_loin. Copie pret/ca_* a cote."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sol_ca import *
import shapely as sh,shutil,random,scenes
from shapely import affinity as AF
from PIL import Image
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ,LJ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json'),js('m2_loin.json');H,K=lis_sol(PR+'m2_sol.bin.gz',C);H=np.array(H,float);K=np.array(K);NOM='CAMPAGNE';MA=PR+'ca_marque.json';AV=D+'donnees/avant_ca.npz';bo=G['bots'];PL=json.load(open(D+'donnees/places.json'));SC={s['nom']:s for s in scenes.SC};POR=json.load(open(D+'donnees/portes.json'));SEUIL=.14
BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read())
DEJA=os.path.exists(MA)
if DEJA:
    m=json.load(open(MA));z=np.load(AV);I=z['idx'];assert np.abs(H.ravel()[I]-z['H1']).max()<.02,'le terrain a change depuis la derniere pose : repartir d une copie neuve'
    H.ravel()[I]=z['H0'];K.reshape(len(K),-1)[:,I]=z['S0']
    for n,L in m['inst'].items():
        O=C['inst'].get(n,[])
        for q in L:
            if q in O: O.reverse();O.remove(q);O.reverse()
        if not O: C['inst'].pop(n,None)
    C['coffres']=[q for q in C['coffres'] if q[4]!=NOM];bo['points']=bo['points'][:m['points']];bo['liens']=bo['liens'][:m['liens']];[LJ.pop(n,None) for n in m['loin']];BL=BL[:m['fin']]
Hav,Kav=H.copy(),K.copy();MOI={};n0,l0=len(bo['points']),None
def ajoute(n,q): C['inst'].setdefault(n,[]).append(q);MOI.setdefault(n,[]).append(q)
EXT={};DOK=[PR,D+'pret/',S+'transport/pret/']
def ext(n):
    if n not in EXT:
        f=n and next((d+k+'.json' for k in(['ca_kit'] if n.startswith('ca_') else ['tv_kit'] if n.startswith('tv_') else PQ.get(n,[])) for d in DOK if os.path.exists(d+k+'.json')),None);a=json.load(open(f))['assets'][n]['parts']['near'] if f else None;EXT[n]=(np.min([p['mn'] for p in a],0),np.max([np.add(p['mn'],p['sz']) for p in a],0)) if a else (np.array([-.5,-.5,0.]),np.array([.5,.5,1.]))
        if n.startswith('arbre'): EXT[n]=(np.array([-.35,-.35,0]),np.array([.35,.35,9.]))
    return EXT[n]
RT=[(sh.LineString(np.array(r)[:,:2]),q['largeur']) for r,q in zip(G['routes'],json.load(open(S+'terrain3/donnees/plan3.json'))['routes']) if len(r)>1];TR=sh.STRtree([r for r,_ in RT]);s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));bruit=lambda x,y:np.sin(x*1.7+y*.9)*.5+np.sin(x*.8-y*1.9)*.5
OUVRE={'cabanon4':((.5,.35),(-.8,1.3)),'cabane3':((.5,.2),(-.9,1.9)),'cabane4':((1.6,.2),(-1.6,1.35)),'cabanon1':((-1.8,1.1),(2.5,1.5))}      # un point dedans, la place du coffre
PORTE={'ca_kiosque':(1.35,-1.6),'ca_borie':(0.,-3.0)};DEDANS={'ca_kiosque':((1.3,-.3),(1.9,.55,270)),'ca_borie':((0.,.2),None)}
for n,k in scenes.CAB.items(): PORTE[n]=tuple(POR[k][:2]);DEDANS[n]=OUVRE[k]
COUL=[];HL=json.load(open(D+'donnees/pont.json'))['LP']/2;NIVE=json.load(open(D+'donnees/nivelle.json')) if os.path.exists(D+'donnees/nivelle.json') else [];PTS=[];LIE=[];SOLIDES=[];INFO=[];CONTR=[];JETE=[]
for ip,p in enumerate(PL):
    s=SC[p['nom']];X0,Y0=p['x'],p['y'];g=math.radians(p['a']);c_,s_=math.cos(g),math.sin(g);W=lambda u,v:(X0+u*c_-v*s_,Y0+u*s_+v*c_);R3=random.Random(ip*13+5)
    if s['fam']=='pont':        # en travers de la riviere : on lit son sens, et la hauteur des deux berges
        s=dict(s,obj=[(o[0],o[1],o[2]-(HL-6) if o[2]<-1 else o[2],*o[3:]) for o in s['obj']],bou=[(u,v+(HL-6)*(1 if v>0 else -1),n) for u,v,n in s['bou']])
    i0,i1,j0,j1=int(R_-Y0)-24,int(R_-Y0)+25,int(X0+R_)-24,int(X0+R_)+25;ii,jj=np.mgrid[i0:i1,j0:j1];x_,y_=jj-R_,R_-ii;U=(x_-X0)*c_+(y_-Y0)*s_;V=-(x_-X0)*s_+(y_-Y0)*c_;b_=(slice(i0,i1),slice(j0,j1));pt=sh.points(x_,y_);dr=np.full(U.shape,99.)
    for q in TR.query(sh.Point(X0,Y0).buffer(45)): dr=np.minimum(dr,sh.distance(RT[q][0],pt)-RT[q][1]/2)
    vr=float(-V[dr<0].max()) if False else None;h0=H[b_].copy();NV={};rect=lambda q,m=0.:np.hypot(np.maximum(np.maximum(q[0]-m-U,U-q[1]-m),0),np.maximum(np.maximum(q[2]-m-V,V-q[3]-m),0))
    loc=lambda o,x,y:(o[1]+x*math.cos(math.radians(o[3]))-y*math.sin(math.radians(o[3])),o[2]+x*math.sin(math.radians(o[3]))+y*math.cos(math.radians(o[3])))
    def boite(o,m=0.):
        a,b=ext(o[0]);e=o[4].get('s',1.);P=[loc(o,x*e,y*e) for x,y in((a[0]-m,a[1]-m),(b[0]+m,a[1]-m),(b[0]+m,b[1]+m),(a[0]-m,b[1]+m))];return P
    te=np.zeros(U.shape);nu=np.zeros(U.shape);path=[]
    if s['fam']=='station':
        z=p['zr']+.03;NV['pad']=z;q=(-9.,9.,-5.35,5.35);d=rect(q);k=s01(1-d/5.)*np.clip((dr-.2)/1.2,0,1);H[b_]=H[b_]*(1-k)+(z-.05)*k;H[b_]=np.where(d<.8,np.minimum(H[b_],z-.06),H[b_]);nu=np.maximum(nu,(d<.6)*1.)
    for o in s['obj']:        # objets longs qui touchaient mal : le sol est aplani dessous
        x,y=W(o[1],o[2])
        if any(abs(x-q[0])<.13 and abs(y-q[1])<.13 for q in NIVE): P=np.array(boite(o));q=[P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()];d=rect(q,.3);z=float(np.average(H[b_],weights=(rect(q,.5)<=0)+1e-9));k=s01(1-d/1.8)*np.clip((dr-.3)/1.5,0,1);H[b_]=H[b_]*(1-k)+z*k
    if s['fam']=='pont':
        zp=max(float(haut(H,*W(0,e))) for e in(-HL-.3,HL+.3));NV['pont']=zp
        for e in(-1,1): d=rect((-1.5,1.5,*sorted((e*(HL-.1),e*(HL+1.6)))));k=s01(1-d/2.6)*np.where(np.abs(V)<HL-.4,0,1.);H[b_]=H[b_]*(1-k)+(zp-.03)*k
    for o in s['obj']:
        n=o[0]
        if n in scenes.CAB or n=='ca_borie' or n.startswith(('ca_choux','ca_salades','ca_tournesols','ca_abribus','ca_barque','ca_linge')):
            P=np.array(boite(o));q=[P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()];cab=n in PORTE
            if cab: q=[q[0]+.1,q[1]-.1,q[2]-.6,q[3]-.1]
            z=float(np.average(H[b_],weights=(rect(q,.5)<=0)+1e-9));NV[id(o)]=z;d=rect(q,.3);k=s01(1-d/(4.5 if cab else 1.8))*np.clip((dr-.3)/1.5,0,1);H[b_]=H[b_]*(1-k)+z*k;f=rect([q[0],q[1],q[2]+(1.7 if cab else 0),q[3]]);nu=np.maximum(nu,(f<.05)*1.)
        if n in PORTE:
            pu,pv=loc(o,*PORTE[n]);vb=float(V[dr<1.].max()) if (dr<1.).any() and s['fam']!='pont' else -9.;vb=min(vb,pv-4.);path+=[sh.LineString([(pu,pv+.2),(pu,pv-2.2),(pu*.55,(pv+vb)/2-.6),(pu*.35,vb)])]
    if path:
        L=sh.union_all(path);d=sh.distance(L,sh.points(U,V));te=np.maximum(te,1-s01((d-.35-.25*bruit(x_,y_))/.9))
    te=te*np.clip((dr-.1)/.8,0,1);Q=K[:,i0:i1,j0:j1].astype(float)
    Q[0]=Q[0]*(1-te)+185*te;Q[8]*=1-.92*te;Q[11]=Q[11]*(1-te)+60*te                       # le sentier use jusqu'a la porte
    for a,v in((0,60),(8,0),(11,0),(10,0),(7,255)): Q[a]=np.where(nu>0,v,Q[a])
    K[:,i0:i1,j0:j1]=Q.round().astype(K.dtype);so=lambda u,v:float(haut(H,*W(u,v)))
    # objets
    sol_=[];pre=None
    for o in s['obj']:
        n,u,v,a,op=o;e=op.get('s',1.);x,y=W(u,v);P=np.array(boite(o));M=[(P[0]*(1-a1)+P[1]*a1)*(1-b1)+(P[3]*(1-a1)+P[2]*a1)*b1 for a1 in(.04,.35,.65,.96) for b1 in(.1,.5,.9)]
        if op.get('z')=='pad': z=NV['pad']
        elif op.get('z')=='comme': z=pre
        elif op.get('z')=='pont': z=NV['pont'];h_=(z,so(u,v),p.get('eau',0))
        elif id(o) in NV: z=NV[id(o)]
        elif n=='ca_panneau': z=min(so(u+q,v+r) for q in(-.4,.4) for r in(-.4,.4))
        elif n.startswith(('arbre','rocher')): z=so(u,v)-(.05 if n[0]=='a' else .12)
        else: z=min(so(*q) for q in M)
        pre=z;ajoute(n,[round(x,3),round(y,3),round(z,3),round((p['a']+a)%360,2),e,0])
        if n.startswith(('ca_affiche','ca_sol','ca_arrosoir','ca_gamelle')): continue
        pg=sh.Polygon([W(*q) for q in P]);sol_.append((n,pg,z))
        if n=='ca_panneau': sol_[-1]=(n,sh.Point(x,y).buffer(.7),z)
    if s['fam']=='pont': INFO.append(('pont',[round(q,2) for q in h_]))
    SOLIDES+=sol_;tout=sh.union_all([q for _,q,_ in sol_]);corr=sh.union_all([sh.LineString([W(*q) for q in L.coords]) for L in path]).buffer(1.1) if path else sh.Polygon();BU=[]
    path and COUL.append(corr.buffer(-.25))
    for u,v,nb in s['bou']:
        ha=s['fam']=='haie';t_=0;k=0
        while k<nb and t_<200:
            t_+=1;r=R3.random()**.5;a=R3.uniform(0,6.283);x,y=W(u+r*math.cos(a)*(2.3 if ha else .85+.25*nb),v+r*math.sin(a)*(.55 if ha else .95));q=sh.Point(x,y)
            if tout.distance(q)<.42 or corr.contains(q) or any(math.hypot(x-c1,y-d1)<.8 for c1,d1 in BU) or min([RT[j][0].distance(q)-RT[j][1]/2 for j in TR.query(q.buffer(12))] or [9])<2.2 or s['fam']=='station' and abs((x-X0)*c_+(y-Y0)*s_)<9.4 and -(x-X0)*s_+(y-Y0)*c_<5.7: continue
            BU.append((x,y));k+=1;ajoute('ca_buisson_'+'abcd'[R3.randrange(4)],[round(x,3),round(y,3),round(float(haut(H,x,y))-.09,3),round(R3.uniform(0,360)),round(R3.uniform(.8,1.18),2),0])
    # coffre, bots
    ent=next((o for o in s['obj'] if o[0] in PORTE),None);PB=[]
    if ent:
        z=(NV['pad']+.05 if s['fam']=='station' else NV[id(ent)]+(.03 if ent[0] in('ca_borie','ca_cabanon_bois','ca_cabanon_vert','ca_cabanon_rouge') else SEUIL));de,co=DEDANS[ent[0]];po=PORTE[ent[0]];PB=[(*W(*loc(ent,*de)),z),(*W(*loc(ent,po[0],po[1]-1.3)),None),(*W(*loc(ent,po[0],po[1]-4.2)),None)]
        CONTR.append(dict(nom=p['nom'],objet=ent[0],dedans=[*PB[0]],porte=[*W(*loc(ent,*po)),z],avant=[*PB[2][:2]],coffre=None))
        if s.get('coffre') and co: q=[*[round(k,3) for k in W(*loc(ent,co[0],co[1]))],round(z+.02,3),round((p['a']+ent[3]+(co[2] if len(co)>2 else 0))%360),NOM];C['coffres'].append(q);CONTR[-1]['coffre']=q
    else:
        for u,v in sorted(((u,v) for u in np.arange(-7,7.1,1.) for v in np.arange(-7.5,6.1,1.)),key=lambda q:abs(q[1]+3.6)+.3*abs(q[0])):
            x,y=W(u,v)
            if tout.distance(sh.Point(x,y))<.95 or any(math.hypot(x-q[0],y-q[1])<4.5 for q in PB) or any(math.hypot(x-c1,y-d1)<.7 for c1,d1 in BU) or s['fam']=='pont' and haut(H,x,y)<p['eau']+.1: continue
            PB.append((x,y,None))
            if len(PB)==2: break
        if s['fam']=='pont': z=pre;PB=[(*W(0,-HL-1.6),None),(*W(0,0),z+.55),(*W(0,HL+1.6),None)]
    PTS.append((s['fam'],bool(ent),PB))
# ---- affiches de ville (murs.json, fait par murs.py)
if os.path.exists(D+'donnees/murs.json'):
    for q in json.load(open(D+'donnees/murs.json')): ajoute(q['objet'],[q['x'],q['y'],q['z'],q['tour'],1,0])
# ---- la nature d'avant : arbres trop pres d'un objet a nous (otes), hauteur de ce qui est autour
TS=sh.STRtree([q for _,q,_ in SOLIDES]);CO_=sh.union_all(COUL);sh.prepare(CO_);ote={};bouge=0
if not DEJA:
    for n in list(C['inst']):
        if not n.startswith(('arbre','sapin','buisson','rocher','souche','bois_mort','pin')): continue
        MI={id(q) for q in MOI.get(n,[])};O=[]
        for q in C['inst'][n]:
            if id(q) not in MI:
                r=1.5 if n.startswith(('arbre','sapin')) else 1.1;i=min(N-1,max(0,int(round(R_-q[1]))));j=min(N-1,max(0,int(round(q[0]+R_))))
                if CO_.contains(sh.Point(q[0],q[1])): ote[n]=ote.get(n,0)+1;continue
                if abs(H[i,j]-Hav[i,j])>.0 or len(TS.query(sh.Point(q[0],q[1]).buffer(r))):
                    if any(SOLIDES[t][1].distance(sh.Point(q[0],q[1]))<r for t in TS.query(sh.Point(q[0],q[1]).buffer(r))): ote[n]=ote.get(n,0)+1;continue
                    e=float(haut(H,q[0],q[1])-haut(Hav,q[0],q[1]))
                    if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2);bouge+=1
            O.append(q)
        C['inst'][n]=O
# ---- bots : liens qui traversent un de nos objets otes, nos points cousus aux voisins
B0=np.array([q[:3] for q in bo['points']],float)
def libre(a,b,m=.35):
    l=sh.LineString([a[:2],b[:2]]);return not any(SOLIDES[t][1].distance(l)<m and min(a[2],b[2])<SOLIDES[t][2]+2.5 for t in TS.query(l.buffer(m)))
if not DEJA:
    sous=[i for i in range(len(B0)) if len(TS.query(sh.Point(B0[i][:2]).buffer(.5))) and any(SOLIDES[t][1].distance(sh.Point(B0[i][:2]))<.5 for t in TS.query(sh.Point(B0[i][:2]).buffer(.5)))];dep=0
    for i in sous:      # un point de bot sous un de nos objets : il fait un pas de cote
        for r_,k_ in((r_,k_) for r_ in(1.2,1.8,2.5,3.2,4.) for k_ in range(12)):
            x=B0[i][0]+r_*math.cos(k_*.5236);y=B0[i][1]+r_*math.sin(k_*.5236)
            if not any(SOLIDES[t][1].distance(sh.Point(x,y))<.75 for t in TS.query(sh.Point(x,y).buffer(.75))): bo['points'][i]=[round(x,2),round(y,2),round(float(haut(Hav,x,y)),1),*bo['points'][i][3:]];dep+=1;break
    INFO.append(('points de bots decales',dep,'sur',len(sous)));B0=np.array([q[:3] for q in bo['points']],float)
    LL=[];ko=0
    for a,b in bo['liens']:
        if len(TS.query(sh.box(min(B0[a][0],B0[b][0]),min(B0[a][1],B0[b][1]),max(B0[a][0],B0[b][0]),max(B0[a][1],B0[b][1])))) and not libre(B0[a],B0[b],.15): ko+=1;continue
        LL.append([a,b])
    bo['liens']=LL;INFO.append(('liens coupes',ko))
    e=haut(H,B0[:,0],B0[:,1])-haut(Hav,B0[:,0],B0[:,1])
    for i in np.nonzero(np.abs(e)>.05)[0]: bo['points'][i][2]=round(bo['points'][i][2]+float(e[i]),1)
    INFO.append(('points de bots sous un objet',sum(1 for i in range(len(B0)) if any(SOLIDES[t][1].distance(sh.Point(B0[i][:2]))<.3 for t in TS.query(sh.Point(B0[i][:2]).buffer(.3))))))
B0=np.array([q[:3] for q in bo['points']],float);l0=len(bo['liens']);seul=[]
for fam,ent,PB in PTS:
    k0=len(bo['points']);Q=[(x,y,float(haut(H,x,y)) if z is None else z) for x,y,z in PB]
    for x,y,z in Q: bo['points'].append([round(x,2),round(y,2),round(z,1),2])
    if ent or fam=='pont': bo['liens']+=[[k0+i,k0+i+1] for i in range(len(Q)-1)]
    elif len(Q)>1 and libre(Q[0],Q[1]): bo['liens'].append([k0,k0+1])
    n_=0
    for i in((len(Q)-1,1) if ent else range(len(Q))):
        if fam=='pont' and i==1: continue
        d=np.hypot(B0[:,0]-Q[i][0],B0[:,1]-Q[i][1]);m_=0
        for t in np.argsort(d)[:16]:
            if d[t]>42 or m_>=2: break
            sx=np.linspace(0,1,max(3,int(d[t])));hx=haut(H,Q[i][0]+(B0[t][0]-Q[i][0])*sx,Q[i][1]+(B0[t][1]-Q[i][1])*sx);zl=Q[i][2]+(B0[t][2]-Q[i][2])*sx
            if np.abs(hx-zl).max()>1.3 or np.abs(np.diff(hx)).max()>.75 or not libre(Q[i],B0[t]): continue
            bo['liens'].append([int(t),k0+i]);m_+=1;n_+=1
    if not n_: seul.append(PL[PTS.index((fam,ent,PB))]['nom'])
INFO+=[('scenes non reliees aux bots',seul),('points ajoutes',len(bo['points'])-n0)]
G['coffres']=C['coffres']
# ---- modeles, images, formes de loin
KJ=json.load(open(D+'pret/ca_kit.json'));KB=open(D+'pret/ca_kit.bin','rb').read();fin=len(BL)
for f in sorted(os.listdir(D+'pret')): shutil.copyfile(D+'pret/'+f,PR+f)
for n in sorted(MOI):
    for k in(PQ.get(n,[]) if not n.startswith('ca_') else []):
        for x in('.json','.bin'):
            if not os.path.exists(PR+k+x): f=next((S+d+'/pret/'+k+x for d in('ferme','ecole','port','transport') if os.path.exists(S+d+'/pret/'+k+x)),None);f and shutil.copyfile(f,PR+k+x)
IM={v for m in KJ['mats'].values() for v in(m.get('couleur'),m.get('relief'),m.get('rugosite_metal')) if v};DI=[S+k+'/pret/' for k in('petits3','batir','transport','beton','temoin','vertige','phare','gare')]
KO=[]
for n in sorted(IM):
    if os.path.exists(PR+n): continue
    f=next((d+n for d in DI if os.path.exists(d+n)),None);shutil.copyfile(f,PR+n) if f else KO.append(n)
INFO.append(('images introuvables a cote (deja dans le jeu ?)',KO))
for n in sorted(KJ['assets']): PQ.pop(n,None);PQ[n]=['ca_kit']
PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(S+'temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
LO=[n for n in sorted(MOI) if n.startswith('ca_') and not n.startswith(('ca_affiche_mur','ca_gamelle','ca_arrosoir','ca_buisson'))]
for n in LO:
    pos,nor,col,idx,v0=[],[],[],[],0
    for p in KJ['assets'][n]['parts']['far']:
        q=np.frombuffer(KB,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(KB,'u1',p['n']*4,p['c']).reshape(-1,4);uv=np.frombuffer(KB,'<f4',p['n']*2,p['u']).reshape(-1,2);fi=str(KJ['mats'].get(p['m'],{}).get('couleur'));fi=next((d+fi for d in[D+'pret/',PR]+DI if os.path.exists(d+fi)),None);im=np.asarray(Image.open(fi).convert('RGB').resize((128,128)),float)/255 if fi else np.full((128,128,3),.45)
        c=PAL[np.minimum(k[:,3],len(PAL)-1)] if p['m'] in('ind_peint','ind_tole','ind_toile') else lin(im[(uv[:,1]%1*127).astype(int),(uv[:,0]%1*127).astype(int)]) if p['m'].startswith('ind_ca_') else np.tile(lin(im).reshape(-1,3).mean(0),(p['n'],1))
        pos.append(q);nor.append(np.frombuffer(KB,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(KB,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);LJ.pop(n,None);LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
ecrit_sol(PR+'m2_sol.bin.gz',C,H.astype('f4'),K);h1,_=lis_sol(PR+'m2_sol.bin.gz',C);I=np.nonzero((np.abs(H-Hav)>1e-6).ravel()|(K!=Kav).any(0).ravel())[0];np.savez_compressed(AV,idx=I,H0=Hav.ravel()[I],S0=Kav.reshape(len(K),-1)[:,I],H1=np.array(h1).ravel()[I])
for n in MOI: C['inst'][n]=C['inst'].pop(n)
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9,mtime=0));json.dump(dict(inst=MOI,points=n0,liens=l0,loin=LO,fin=fin),open(MA,'w'));json.dump(CONTR,open(D+'donnees/controle.json','w'),ensure_ascii=False)
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    L=json.load(open(fj));la={q[0] for q in L};A=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and n in IM];L+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in A];json.dump(L,open(fj,'w'),ensure_ascii=False)
print('CAMPAGNE posee :',len(PL),'scenes,',sum(len(q) for q in MOI.values()),'objets dont',sum(len(q) for n,q in MOI.items() if 'buisson' in n),'buissons ;',len(CONTR),'endroits ou on entre,',sum(1 for q in C['coffres'] if q[4]==NOM),'coffres ; nature otee',ote,'remise a hauteur',bouge,'; cellules de sol',len(I));print(*INFO,sep='\n')
