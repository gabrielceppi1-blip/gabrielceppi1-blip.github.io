"""pose.py <pret> [data] [fichiers.json] : L EVASION (epave, cabane dans les arbres, campement, montgolfiere). A passer apres tous les lieux, « details », « campagne », « guerre », avant « transport ». Se relance sans rien doubler (ev_marque.json).
Change m2_carte, m2_jeu (bots, coffres, une tyrolienne), m2_sol, m2_paquets, m2_loin. Copie ../pret/ev_* a cote. Construit a partir de guerre/donnees/pose.py."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sol_ev import *
import shapely as sh,shutil,random
from PIL import Image
from commun_ev import Etat
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ,LJ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json'),js('m2_loin.json');H,K=lis_sol(PR+'m2_sol.bin.gz',C);H=np.array(H,float);K=np.array(K);NOM='EVASION';MA=PR+'ev_marque.json';AV=D+'donnees/avant_ev.npz';bo=G['bots'];PL=json.load(open(D+'PLACES.json'));FX=[]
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
Hav,Kav=H.copy(),K.copy();MOI={};n0,l0=len(bo['points']),None;ETA=Etat(PR)
AVANT_L=[list(q) for q in bo['liens']]
def ajoute(n,q): C['inst'].setdefault(n,[]).append(q);MOI.setdefault(n,[]).append(q)
EXT={};DOK=[PR,D+'pret/',S+'transport/pret/']
def ext(n):
    if n not in EXT: f=next((d+k+'.json' for k in(['ev_kit'] if n.startswith('ev_') else PQ.get(n,[])) for d in DOK if os.path.exists(d+k+'.json')),None);a=json.load(open(f))['assets'][n]['parts']['near'] if f else None;EXT[n]=(np.min([p['mn'] for p in a],0),np.max([np.add(p['mn'],p['sz']) for p in a],0)) if a else (np.array([-.5,-.5,0]),np.array([.5,.5,1.]))
    return EXT[n]
RT=[(sh.LineString(np.array(r)[:,:2]),q['largeur']) for r,q in zip(G['routes'],json.load(open(S+'terrain3/donnees/plan3.json'))['routes']) if len(r)>1];TR=sh.STRtree([r for r,_ in RT])
import scenes_ev as SE;from scenes_ev import SC,s01
COUL=[];PTS=[];SOLIDES=[];INFO=[];CONTR=[]
G['tyroliennes']=[q for q in G['tyroliennes'] if q['n']!=SE.TY['n']]
for p in PL:
    s=p['sc'];X0,Y0=p['x'],p['y'];g=math.radians(p['a']);c_,s_=math.cos(g),math.sin(g);W=lambda u,v:(X0+u*c_-v*s_,Y0+u*s_+v*c_);m=42
    i0,i1,j0,j1=[int(q) for q in(max(0,R_-Y0-m),min(N,R_-Y0+m),max(0,X0+R_-m),min(N,X0+R_+m))];ii,jj=np.mgrid[i0:i1,j0:j1];x_,y_=jj-R_,R_-ii;U=(x_-X0)*c_+(y_-Y0)*s_;V=-(x_-X0)*s_+(y_-Y0)*c_;b_=(slice(i0,i1),slice(j0,j1));pt=sh.points(x_,y_);dr=np.full(U.shape,99.)
    for q in TR.query(sh.Point(X0,Y0).buffer(m*1.5)): dr=np.minimum(dr,sh.distance(RT[q][0],pt)-RT[q][1]/2)
    Q=K[:,i0:i1,j0:j1].astype(float);h_,zo=SE.terrain(s,U,V,H[b_].copy(),x_,y_,dr,Q);H[b_]=np.where(np.abs(h_-H[b_])>.004,h_,H[b_]);K[:,i0:i1,j0:j1]=Q.round().clip(0,255).astype(K.dtype)
    so=lambda u,v:float(haut(H,*W(u,v)));po=lambda *q:sh.Polygon([W(*k) for k in q]);BX=lambda a,b,c,d:po((a,c),(b,c),(b,d),(a,d))
    if s=='epave': COUL.append(BX(-19,18.5,-7,8.5));SOLIDES+=[('coque',BX(-17,-2.4,3.2,4.4),zo+2.),('coque',BX(2.4,16,2.6,4.4),zo+2.),('coque',BX(-17,16,-4.6,-3.6),zo+1.),('coque',BX(-17.2,-16.6,-4,4),zo+2.),('coque',po((14,-3),(17.5,0),(14,3)),zo+2.)]
    if s=='cabane':
        COUL+=[BX(-6.6,19.4,-6.4,5.6)];SOLIDES+=[('tronc',sh.Point(W(0,0)).buffer(.9),zo+4.),('tronc',sh.Point(W(*SE.EV.A2)).buffer(.8),zo+5.)]+[('poteau',sh.Point(W(x,y)).buffer(.2),zo+5.) for x in(10.1,17.7) for y in(-3.5,3.5)]
        T_=SE.TY;a,L=math.radians(T_['th']),T_['L'];u0,v0,z0=T_['de'];u1,v1=u0+L*math.cos(a),v0+L*math.sin(a);z1=so(u1,v1)+3.3;A=(*[round(q,2) for q in W(u0,v0)],round(zo+z0,2));B_=(*[round(q,2) for q in W(u1,v1)],round(z1,2));G['tyroliennes'].append(dict(n=T_['n'],de=list(A),a=list(B_),sens='descend',long=round(math.dist(A,B_),1),releve=[0,0]));sx=np.linspace(0,1,60);li=min(A[2]+(B_[2]-A[2])*k-so(u0+(u1-u0)*k,v0+(v1-v0)*k) for k in sx);COUL.append(sh.LineString([A[:2],B_[:2]]).buffer(2.1));INFO.append(('tyrolienne',A,B_,'cable au-dessus du sol au plus bas %.1f m'%li))
    if s=='camp': COUL.append(sh.Point(X0,Y0).buffer(9.8))
    if s=='ballon': COUL+=[sh.Point(X0,Y0).buffer(9.6),BX(-5.6,7.2,8.,13.4)];SOLIDES.append(('escalier',BX(-4.2,-1.5,-.75,.75),zo+2.))
    for o in SC[s]:
        n,u,v,an=o[:4];op=o[4] if len(o)>4 else {};n=n if '_' in n else 'ev_'+n;A,B_=ext(n);gg=math.radians(an);P=np.array([(u+x*math.cos(gg)-y*math.sin(gg),v+x*math.sin(gg)+y*math.cos(gg)) for x,y in((A[0],A[1]),(B_[0],A[1]),(B_[0],B_[1]),(A[0],B_[1]))])
        if op.get('z')=='o': z=zo+op.get('dz',0)
        else: M=sorted(so(*((P[0]*(1-a1)+P[1]*a1)*(1-b1)+(P[3]*(1-a1)+P[2]*a1)*b1)) for a1 in(.06,.5,.94) for b1 in(.08,.5,.92));z=M[0]+(M[-1]-M[0])*(.35 if n.startswith('vt_') else .5 if n.startswith('ev_tente') else .15)+op.get('dz',0)
        x,y=W(u,v);ajoute(n,[round(x,3),round(y,3),round(z,3),round((p['a']+an)%360,2),1,0])
        if op.get('z')=='o' or op.get('dz',0)>0 or n in('ev_ancre','ev_bache','ev_tente_a','ev_tente_b'):
            if n in('ev_tente_a','ev_tente_b'):
                for t in(-1,1): SOLIDES.append((n,sh.Polygon([W(u+math.cos(gg)*a-math.sin(gg)*b,v+math.sin(gg)*a+math.cos(gg)*b) for a,b in((-2.3,t*1.75-.1),(2.3,t*1.75-.1),(2.3,t*1.75+.1),(-2.3,t*1.75+.1))]),z))
                if n=='ev_tente_a': SOLIDES.append((n,sh.Polygon([W(u+a,v+b) for a,b in((2.1,-1.7),(2.3,-1.7),(2.3,1.7),(2.1,1.7))]),z))
            continue
        SOLIDES.append((n,sh.Polygon([W(*q) for q in P]).buffer(-.05),z))
    Wz=lambda u,v,z=None:(*W(u,v),so(u,v) if z is None else zo+z);qs=[]
    for u,v,z,r in SE.COF[s]: C['coffres'].append([*[round(q,3) for q in W(u,v)],round((so(u,v) if z is None else zo+z)+.02,3),round((p['a']+r)%360),NOM]);qs.append(C['coffres'][-1])
    P_,L_,O_=SE.PTS[s];PTS.append((p['nom'],[Wz(*q) for q in P_],L_,O_))
    for nom,de,pr,av,so_,co in SE.CONTR[s]: CONTR.append(dict(nom=s+' : '+nom,dedans=Wz(*de),porte=Wz(*pr),avant=W(*av),sortie=Wz(*so_) if so_ else None,coffre=None if co is None else qs[co]))
    CONTR.append(dict(nom=s+' : points',pts=[Wz(*q) for q in SE.PTS[s][0]]))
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
for nom,PB,LI,OUT in PTS:
    k0=len(bo['points']);Q=[(x,y,float(haut(H,x,y)) if z is None else z) for x,y,z in PB];n_=0
    for x,y,z in Q: bo['points'].append([round(x,2),round(y,2),round(z,1),2])
    bo['liens']+=[[k0+a,k0+b_] for a,b_ in LI]
    for i in OUT:
        d=np.hypot(B0[:,0]-Q[i][0],B0[:,1]-Q[i][1]);m_=0
        for t in np.argsort(d)[:24]:
            if d[t]>60 or m_>=2: break
            sx=np.linspace(0,1,max(3,int(d[t])));hx=haut(H,Q[i][0]+(B0[t][0]-Q[i][0])*sx,Q[i][1]+(B0[t][1]-Q[i][1])*sx);zl=Q[i][2]+(B0[t][2]-Q[i][2])*sx
            if np.abs(hx-zl).max()>1.6 or np.abs(np.diff(hx)).max()>.75 or not libre(Q[i],B0[t]): continue
            bo['liens'].append([int(t),k0+i]);m_+=1;n_+=1
    if not LI and len(Q)>1 and n_ and len({l[1] for l in bo['liens'][-n_:]})<len(Q): bo['liens'].append([k0,k0+1])
    if not n_: seul.append(nom)
def groupes(n,L):
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    a=np.array(L);l=cc(sp.coo_matrix((np.ones(len(a)),(a[:,0],a[:,1])),(n,n)),False);b_=np.sort(np.bincount(l[1]))[::-1];return l[0],b_[:3].tolist()
INFO.append(('bots : groupes avant, apres',DEJA or groupes(n0,AVANT_L),groupes(len(bo['points']),bo['liens'])))
CH=[(a,n,round(q[0]),round(q[1])) for a,g_,_ in SOLIDES for n,L in C['inst'].items() if n not in MOI and not n.startswith(('arbre','sapin','buisson','rocher','entrepot','mo_egout','mo_grille')) for q in L if g_.distance(sh.Point(q[0],q[1]))<.3]
INFO.append(('objets d une autre equipe sous les notres (a regarder)',len(CH),CH[:6]))
INFO+=[('scenes non reliees aux bots',seul),('points ajoutes',len(bo['points'])-n0)]
G['coffres']=C['coffres']
# ---- modeles, images, formes de loin
KJ=json.load(open(D+'pret/ev_kit.json'));KB=open(D+'pret/ev_kit.bin','rb').read();fin=len(BL)
for f in sorted(q for q in os.listdir(D+'pret') if q.startswith('ev_')): shutil.copyfile(D+'pret/'+f,PR+f)
for n in sorted(MOI):
    for k in(PQ.get(n,[]) if not n.startswith('ev_') else []):
        for x in('.json','.bin'):
            if not os.path.exists(PR+k+x): f=next((S+d+'/pret/'+k+x for d in('ferme','ecole','port','transport','campagne','guerre','lac','manoir') if os.path.exists(S+d+'/pret/'+k+x)),None);f and shutil.copyfile(f,PR+k+x)
IM={v for m in KJ['mats'].values() for v in(m.get('couleur'),m.get('relief'),m.get('rugosite_metal')) if v};DI=[S+k+'/pret/' for k in('ferme','campagne','manoir','guerre','port','petits3','batir','transport','beton','temoin','vertige','phare','gare')]
KO=[]
for n in sorted(IM):
    if os.path.exists(PR+n): continue
    f=next((d+n for d in DI if os.path.exists(d+n)),None);shutil.copyfile(f,PR+n) if f else KO.append(n)
INFO.append(('images introuvables a cote (deja dans le jeu ?)',KO))
for n in sorted(KJ['assets']): PQ.pop(n,None);PQ[n]=['ev_kit']
PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(S+'temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
LO=[n for n in sorted(MOI) if n.startswith('ev_') and True]
for n in LO:
    pos,nor,col,idx,v0=[],[],[],[],0
    for p in KJ['assets'][n]['parts']['far']:
        q=np.frombuffer(KB,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(KB,'u1',p['n']*4,p['c']).reshape(-1,4);uv=np.frombuffer(KB,'<f4',p['n']*2,p['u']).reshape(-1,2);fi=str(KJ['mats'].get(p['m'],{}).get('couleur'));fi=next((d+fi for d in[D+'pret/',PR]+DI if os.path.exists(d+fi)),None);im=np.asarray(Image.open(fi).convert('RGB').resize((128,128)),float)/255 if fi else np.full((128,128,3),.45)
        c=PAL[np.minimum(k[:,3],len(PAL)-1)] if p['m'] in('ind_peint','ind_tole','ind_toile') else lin(im[(uv[:,1]%1*127).astype(int),(uv[:,0]%1*127).astype(int)]) if p['m'].startswith(('ind_im_enduit_ev','ind_grille')) else np.tile(lin(im).reshape(-1,3).mean(0),(p['n'],1))
        pos.append(q);nor.append(np.frombuffer(KB,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(KB,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);LJ.pop(n,None);LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
ecrit_sol(PR+'m2_sol.bin.gz',C,H.astype('f4'),K);h1,_=lis_sol(PR+'m2_sol.bin.gz',C);I=np.nonzero((np.abs(H-Hav)>1e-6).ravel()|(K!=Kav).any(0).ravel())[0];np.savez_compressed(AV,idx=I,H0=Hav.ravel()[I],S0=Kav.reshape(len(K),-1)[:,I],H1=np.array(h1).ravel()[I])
for n in MOI: C['inst'][n]=C['inst'].pop(n)
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9,mtime=0));json.dump(dict(inst=MOI,points=n0,liens=l0,loin=LO,fin=fin),open(MA,'w'));json.dump(CONTR,open(D+'donnees/controle.json','w'),ensure_ascii=False)
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    L=json.load(open(fj));la={q[0] for q in L};A=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and n in IM];L+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in A];json.dump(L,open(fj,'w'),ensure_ascii=False)
print('L EVASION posee :',len(PL),'scenes,',sum(len(q) for q in MOI.values()),'objets dont',sum(len(q) for n,q in MOI.items() if 'buisson' in n),'buissons ;',len(CONTR),'endroits ou on entre,',sum(1 for q in C['coffres'] if q[4]==NOM),'coffres ; nature otee',ote,'remise a hauteur',bouge,'; cellules de sol',len(I));print(*INFO,sep='\n')
