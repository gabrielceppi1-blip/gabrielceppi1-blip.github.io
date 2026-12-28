"""pose_paquet.py : met un quartier (« paquet ») a sa place sur la nouvelle map : bon endroit, bon sens, bonne hauteur, sol compris.
  python3 pose_paquet.py tous                     repose tous les paquets de paquets.json sur la base neuve (apres refais.sh)
  python3 pose_paquet.py "TÔLE-FROIDE" DOSSIER    ajoute (ou remplace) un paquet, puis repose tout
Un paquet = un dossier avec `paquet.json`, tout en coordonnees locales (u, v) du lieu (u = long du lieu, v = +90 degres, origine au centre du lieu) :
  nom, z0 (hauteur locale qui tombe a l'altitude du lieu), decale [u, v, tour] (facultatif), modeles (dossier des .json/.bin/.webp, relatif au paquet),
  kits ["tf_kit"] (modeles communs), pads [[u0,u1,v0,v1,z]…] (sols plats du paquet), garde [[[u,v]…]…] (routes qu'on laisse passer),
  bat [[modele,u,v,z,tour]…], inst [[modele,u,v,z,tour]…], sol [[modele,u,v,tour]…] (poses sur la terre), coffres [[u,v,z,tour]…], shop [u,v,z,tour] (facultatif), bots {points [[u,v,z,genre]…], liens [[i,j]…]}"""
import json,os,sys,math,gzip,shutil,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';PR=ICI+'../pret/';PLAN=json.load(open(ICI+'plan3.json'));LI={l['nom']:l for l in PLAN['lieux']};N,R=2561,1280
s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def adapte_temoin(d):
    """le quartier temoin (plan31.py, terrain31.py, bots31.json) dit dans la forme commune"""
    sys.path.insert(0,d);import plan31 as PL;sys.path.pop(0);b=json.load(open(d+'/bots31.json'))
    P=dict(nom='TÔLE-FROIDE',z0=7.2,modeles='../pret',kits=['tf_kit'],pads=[list(p) for p in PL.PADS],garde=[[list(q) for q in PL.ROUTE]],bat=[list(q) for q in PL.BAT],inst=[list(q) for q in PL.INST],sol=[[n,u,v,a] for n,u,v,z,a in PL.EXT],coffres=[list(q) for q in PL.COFFRES],bots=dict(points=[[*map(lambda v:round(v,2),PL.L(p[0],p[1])),p[2],p[3]] for p in b['points']],liens=b['liens']))
    return P
def lis_sol(C): b=np.frombuffer(gzip.open(PR+'m2_sol.bin.gz').read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(PR+'m2_sol.bin.gz','wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7))
def pose_paquet(nom,dossier,E):
    """E : l'etat ouvert une fois pour tous (carte, hauteurs, sol, jeu, voies…)"""
    d=os.path.abspath(dossier);pj=d+'/paquet.json';P=json.load(open(pj)) if os.path.exists(pj) else adapte_temoin(d);l=LI[nom];C,H,S,G=E['C'],E['H'],E['S'],E['G'];MD=os.path.normpath(d+'/'+P.get('modeles','.'))+'/'
    du,dv_,dt=P.get('decale') or (0,0,0);T0=l['tour']+dt;c0,s0=math.cos(math.radians(l['tour'])),math.sin(math.radians(l['tour']));ox,oy=l['x']+du*c0-dv_*s0,l['y']+du*s0+dv_*c0;c,s=math.cos(math.radians(T0)),math.sin(math.radians(T0));dz=l['z']-P['z0'];W=lambda u,v:(ox+u*c-v*s,oy+u*s+v*c);L=lambda x,y:((x-ox)*c+(y-oy)*s,-(x-ox)*s+(y-oy)*c)
    gar=P.get('garde') or []
    def droute(u,v):
        D=np.full(np.shape(u),1e9)
        for g in gar:
            for a,b in zip(g,g[1:]): t=np.clip(((u-a[0])*(b[0]-a[0])+(v-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);D=np.minimum(D,np.hypot(u-a[0]-t*(b[0]-a[0]),v-a[1]-t*(b[1]-a[1])))
        return D
    def dedans(x,y,m=1.5): u,v=L(x,y);return any(a-m<u<b+m and e-m<v<f+m for a,b,e,f,_ in P['pads'])
    # le sol
    m=int(max(max(abs(p[0]),abs(p[1]),abs(p[2]),abs(p[3])) for p in P['pads'])*1.5+14);i0,i1,j0,j1=int(R-oy)-m,int(R-oy)+m,int(ox+R)-m,int(ox+R)+m;yy,xx=np.mgrid[i0:i1,j0:j1];u,v=L(xx-R,R-yy);h0=H[i0:i1,j0:j1].copy();dr=droute(u,v);best=np.full(u.shape,1e9);z=np.zeros(u.shape)
    for a,b,e,f,q in P['pads']: w=np.hypot(np.maximum(0,np.maximum(a-u,u-b)),np.maximum(0,np.maximum(e-v,v-f)));k=w<best-1e-6;best[k]=w[k];z[k]=q+dz
    h=h0+(z-h0)*(1-s01(best/11.));h=h0+(h-h0)*s01((dr-4.4)/3.4);H[i0:i1,j0:j1]=h;ins=(best<2.5)&(dr>3.9);K=S[:,i0:i1,j0:j1]
    for k,q in enumerate((0,0,0,229,255,0,0,255,0,0,None,0)):
        if q is not None: K[k][ins]=q
    r=np.random.default_rng(3).random(u.shape)<.6;K[8][(best>0)&(best<4)&(dr>4.5)&r]=200
    sol=lambda x,y,A=H:(lambda i,j:(lambda a,b,f,g:float((A[a,b]*(1-f)+A[a+1,b]*f)*(1-g)+(A[a,b+1]*(1-f)+A[a+1,b+1]*f)*g))(int(i),int(j),i-int(i),j-int(j)))(R-y,x+R);H0=H.copy() if False else None
    vieux=lambda x,y:sol(x,y,E['tmp'])if E.get('tmp') is not None else 0
    A=H[i0:i1,j0:j1]-h0;delta=lambda x,y:float(A[min(max(int(round(R-y))-i0,0),A.shape[0]-1),min(max(int(round(x+R))-j0,0),A.shape[1]-1)]) if i0<=R-y<i1 and j0<=x+R<j1 else 0.
    ote=0
    for n in list(C['inst']):
        O=[]
        for q in C['inst'][n]:
            if abs(q[0]-ox)>m or abs(q[1]-oy)>m: O.append(q);continue
            if dedans(q[0],q[1]): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
            O.append(q)
        C['inst'][n]=O
    C['coffres']=[q for q in C['coffres'] if q[4]!=nom and not dedans(q[0],q[1])];C['panneaux']=[q for q in C['panneaux'] if not dedans(q[1],q[2],0)]
    for q in C['coffres']+C['panneaux']: k=0 if not isinstance(q[0],str) else 1;q[2+k]=round(q[2+k]+delta(q[k],q[1+k]),3)
    f=lambda u,v,z,a:[*(round(w,3) for w in W(u,v)),round(z+dz,3),round((T0+a)%360,2)]
    for n,u_,v_,z_,a in P['bat']: q=f(u_,v_,z_,a);C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=nom));C['inst'].setdefault(n,[]).append(q)
    for n,u_,v_,z_,a in P['inst']: C['inst'].setdefault(n,[]).append(f(u_,v_,z_,a))
    for n,u_,v_,a in P.get('sol') or []: x,y=W(u_,v_);C['inst'].setdefault(n,[]).append([round(x,2),round(y,2),round(sol(x,y),2),round((T0+a)%360),*((E['mod'].get(n) or [[0,0,0,0,1,0]])[0][4:])])
    for u_,v_,z_,a in P['coffres']: C['coffres'].append(f(u_,v_,z_,a)+[nom])
    # les modeles
    for n in os.listdir(MD):
        if n.endswith(('.json','.bin','.webp')) and not n.startswith('m2_') and os.path.abspath(MD+n)!=os.path.abspath(PR+n) and not os.path.exists(PR+n): shutil.copyfile(MD+n,PR+n)
    for k in P['kits']: E['PQ'].update({n:[k] for n in json.load(open(MD+k+'.json'))['assets']})
    E['PQ'].update({b[0]:[b[0]] for b in P['bat']});[loin(b[0],MD,E) for b in P['bat']]
    # shops, bots, departs
    pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in P['bots']['points']]
    for sh in G['shops']:
        if dedans(sh[0],sh[1]):
            if P.get('shop'): sh[:]=f(*P['shop'])
            else:
                I=np.array([q[:2] for L_ in C['inst'].values() for q in L_ if abs(q[0]-ox)<m and abs(q[1]-oy)<m]);c_=[(float(np.hypot(I[:,0]-q[0],I[:,1]-q[1]).min()),q) for q in pts if abs(q[2]-sol(q[0],q[1]))<.3 and float(droute(*map(np.array,L(q[0],q[1]))))>6];q=max(c_,key=lambda e:e[0])[1];sh[0],sh[1],sh[2]=q[:3]
        else: sh[2]=round(sh[2]+delta(sh[0],sh[1]),3)
    bo=G['bots'];g=[i for i,q in enumerate(bo['points']) if not(abs(q[0]-ox)<m and abs(q[1]-oy)<m and dedans(q[0],q[1],1.) and droute(*L(q[0],q[1]))>3.5)];re={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re[a],re[b]] for a,b in bo['liens'] if a in re and b in re];n0=len(P2);ra=0
    for q in P2: q[2]=round(q[2]+delta(q[0],q[1]),1)
    pr=[i for i,q in enumerate(P2) if abs(q[0]-ox)<m+12 and abs(q[1]-oy)<m+12]
    for k,q in enumerate(pts):
        o=sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8)
        for h_,i in o[:2]:
            if h_<11: LL.append([i,n0+k]);ra+=1
    bo['points']=P2+[[round(a,2) for a in q[:3]]+[q[3]] for q in pts];bo['liens']=LL+[[a+n0,b+n0] for a,b in P['bots']['liens']]
    G['departs']=[q for q in G['departs'] if not dedans(q[0],q[1])] ;G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dedans(q[1],q[2]) or droute(*L(q[1],q[2]))<3.4]
    # les rues provisoires sous le paquet : leurs triangles sont vides
    vu=0
    for q in E['V']:
        x0,z0_=q['mn'][0],q['mn'][2]
        if x0>ox+m or x0+q['sz'][0]<ox-m or -z0_<oy-m or -z0_-q['sz'][2]>oy+m: continue
        b=E['VB'];p_=np.frombuffer(b,'<u2',q['nv']*3,q['p']).reshape(-1,3)/65535*np.array(q['sz'])+np.array(q['mn']);ty='<u4' if q['nv']>65535 else '<u2';ix=np.frombuffer(b,ty,q['ni'],q['x']).reshape(-1,3).copy();e=p_[ix].mean(1);uu,vv=L(e[:,0],-e[:,2]);k=np.zeros(len(e),bool)
        for a_,b_,c_,d_,_ in P['pads']: k|=(uu>a_-1)&(uu<b_+1)&(vv>c_-1)&(vv<d_+1)
        k&=droute(uu,vv)>4.6
        if k.any(): ix[k]=ix[k][:,:1];b[q['x']:q['x']+ix.nbytes]=ix.astype(ty).tobytes();vu+=int(k.sum())
    print(nom,'pose en (%.0f, %.0f), tour %.0f, altitude %.1f : %d batiments, %d objets, %d coffres, %d points de bots, %d raccords ; ote %d objets, %d triangles de rue'%(ox,oy,T0,l['z'],len(P['bat']),len(P['inst']),len(P['coffres']),len(pts),ra,ote,vu))
PAL=None
def loin(n,MD,E):
    """la forme de loin : chaque point porte la couleur moyenne de son image"""
    global PAL
    from PIL import Image
    if PAL is None: import re;t=open(ICI+'../../temoin/donnees/applique.py').read();PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',t).group(1))))
    lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);j=json.load(open(MD+n+'.json'));b=open(MD+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0;B=E['LB']
    def coul(m,d): f=MD+str(d.get('couleur'));return lin(np.asarray(Image.open(f).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if os.path.exists(f) else np.ones(3)*(.05 if m=='ind_noir' else .62)
    def met(a):
        while len(B)%4: B.append(0)
        r=len(B);B.extend(a.tobytes());return r
    for p in j['assets'][n]['parts'].get('far') or j['assets'][n]['parts']['near']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);c=np.tile(coul(p['m'],j['mats'].get(p['m'],{})),(p['n'],1));k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4)
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        c=c*(1-.45*k[:,2:3]/255);pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    if not pos or v0>65535: print('loin : rien pour',n,v0);return
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);E['LJ'][n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
def tous():
    BA=ICI+'../travail/base/';F=['m2_sol.bin.gz','m2_carte.json','m2_jeu.json','m2_voies.bin.gz','m2_loin.json','m2_loin.bin.gz','m2_paquets.json'];os.makedirs(BA,exist_ok=True);neuf=ICI+'../travail/BASE_NEUVE'
    if os.path.exists(neuf): [shutil.copyfile(PR+n,BA+n) for n in F];os.unlink(neuf)   # la base sort de refais.sh : on la garde
    else: [shutil.copyfile(BA+n,PR+n) for n in F]
    js=lambda n:json.load(open(PR+n));C=js('m2_carte.json');H,S=lis_sol(C);E=dict(C=C,H=H,S=S,G=js('m2_jeu.json'),PQ=js('m2_paquets.json'),V=js('m2_voies.json'),VB=bytearray(gzip.open(PR+'m2_voies.bin.gz').read()),LJ=js('m2_loin.json'),LB=bytearray(gzip.open(PR+'m2_loin.bin.gz').read()),mod=json.load(open(ICI+'../travail/ancienne_carte.json'))['inst'])
    K=json.load(open(ICI+'../../temoin/pret/tf_kit.json'));E['PQ'].update({n:['tf_kit'] for n in K['assets']});BF=ICI+'../../beton/pret/'
    if os.path.exists(BF+'bf_kit.json'): [shutil.copyfile(BF+f,PR+f) for f in os.listdir(BF) if f[:3]=='bf_'];E['PQ'].update({n:['bf_kit'] for n in json.load(open(BF+'bf_kit.json'))['assets']})
    for nom,d in json.load(open(ICI+'paquets.json')): pose_paquet(nom,d,E)
    G=E['G'];G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',E['PQ']);w('m2_loin.json',E['LJ']);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(E['LB']),9));open(PR+'m2_voies.bin.gz','wb').write(gzip.compress(bytes(E['VB']),9));ecrit_sol(C,H,S)
if __name__=='__main__':
    f=ICI+'paquets.json';L=json.load(open(f)) if os.path.exists(f) else []
    if sys.argv[1]!='tous': L=[q for q in L if q[0]!=sys.argv[1]]+[[sys.argv[1],os.path.abspath(sys.argv[2])]];json.dump(L,open(f,'w'),ensure_ascii=False)
    tous()
