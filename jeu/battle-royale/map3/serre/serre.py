"""serre.py <source/> <pret/> <data/> : coupe le vide de la map. Lit la map posee (source = copie de etat/), ecrit la map serree dans pret/ et data/. A lancer apres la pose de tous les lieux, avant donnees/portes/butin (SUITE=1)."""
import json,gzip,math,sys,os,time,numpy as np
from numba import njit
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates,gaussian_filter,binary_dilation,distance_transform_edt
from PIL import Image
import tisse as TS
from tisse import T,tour,N,R_,lit
t0=time.time();dit=lambda *a:print(round(time.time()-t0,1),*a,flush=True)
A,P,D=[a.rstrip('/')+'/' for a in sys.argv[1:4]];S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();exec('def lis_sol'+_t.split('def lis_sol')[1].split('PIED=')[0])
js=lambda f:json.load(open(f,encoding='utf8'))
def ecris(f,o): json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G=js(A+'pret/m2_carte.json'),js(A+'pret/m2_jeu.json');RS=js(A+'pret/m2_reseau.json');PL=js(A+'data/m2_placements.json');CE=js(S+'serre/blocs.json')['cercle'];JX,JY,JR=165,70,float(os.environ.get('RAYON',822))
H,K=lis_sol(A+'pret/m2_sol.bin.gz',C)
# ------------------------------------------------ 1. le sol
SX,SY,trous=TS.inverse();dit('trous du recollage',trous)
li=2560-SY.T[::-1];co=SX.T[::-1]          # ligne 0 = nord
def prend(F,o=1): return map_coordinates(F.astype('f4'),[li,co],order=o,mode='nearest')
HN=map_coordinates(H,[li,co],order=1,mode='nearest').astype('f8')
KN=np.empty_like(K)
for i in range(12): KN[i]=np.clip(np.round(prend(K[i])),0,255)
dit('sol',HN.shape)
tr=np.array(C['tranchees'],float).reshape(-1,2);TM=np.full(N*N,np.nan);TM[tr[:,0].astype(int)]=tr[:,1];tv=TM.reshape(N,N)[np.round(li).astype(int).clip(0,N-1),np.round(co).astype(int).clip(0,N-1)].ravel();k=np.flatnonzero(~np.isnan(tv));C['tranchees']=[v for a in k for v in(int(a),round(float(tv[a]),2))]
# ------------------------------------------------ 2. les voies : axes resserres, pas regulier
def regul(P_,w):
    x,y=T(P_[:,0],P_[:,1]);n=len(x);d=np.hypot(np.diff(x),np.diff(y));s=np.r_[0,np.cumsum(d)];return np.stack([x,y],1),s
W=RS['W'];LONG={};LN=[];AX=[];AH=[];AD=[];AI=[];AK=[]
for w in W:
    p=np.array(w['P'])*[1,-1];q,s=regul(p,w);n=len(p);st=np.linspace(0,s[-1],n);a=np.interp(st,s,np.arange(n));f=lambda v:np.interp(a,np.arange(n),v)      # a[k] = ancien indice de la nouvelle case k
    AX.append(q);AD.append(np.full(n,w['l']/2));AI.append(np.full(n,w['i']));AK.append(np.arange(n));LONG[w['i']]=s;w['anc']=p;AH.append(np.where(np.array(list(w['f']))=='0',np.array(w['h'],float),1e6))
    nv=np.interp(np.arange(n),a,np.arange(n))            # nouvel indice d'un ancien
    w['P']=np.stack([np.interp(st,s,q[:,0]),-np.interp(st,s,q[:,1])],1).round(2).tolist();w['h']=f(np.array(w['h'])).round(3).tolist();w['f']=''.join(w['f'][int(round(v))] for v in a);LN.append(w['L']-s[-1]);w['L']=float(s[-1]);w['ds']=float(s[-1]/(n-1));w['nv']=nv
    for c in('ponts','tunnels'): w[c]=[[int(round(np.interp(u,np.arange(n),nv))) for u in o] for o in w[c]]
AXC,ADC,AIC,AKC=map(np.concatenate,(AX,AD,AI,AK));TA=cKDTree(AXC);dit('voies raccourcies de',round(sum(LN)),'m ; rail',round(W[0]['L']))
NV={w['nom']:w['nv'] for w in W}
for c in RS['croix']:
    x,y=T(c['x'],-c['z']);c['x'],c['z']=float(x),-float(y)
    for a,b in(('a','ka'),('b','kb')): c[b]=float(np.interp(c[b],np.arange(len(NV[c[a]])),NV[c[a]]))
S_=np.array(RS['solides'])
x,y=T(S_[:,0],-S_[:,1]);u,v=T(S_[:,2],-S_[:,3]);S_[:,0],S_[:,1],S_[:,2],S_[:,3]=x,-y,u,-v;RS['solides']=S_.round(2).tolist()
# ------------------------------------------------ 3. adoucir les pentes la ou le vide s'est serre (jamais dans un lieu, sur une voie, dans la riviere)
jj,ii=np.meshgrid(np.arange(N)-R_,R_-np.arange(N));m=np.hypot(jj-JX,ii-JY)<JR+170
pts=np.stack([jj[m],ii[m]],1);d,k=TA.query(pts,workers=4);libre=np.zeros((N,N),bool);dv=np.full((N,N),99.);dv[m]=d-ADC[k];bl=np.zeros((N,N),bool)
B8=TS.BLOC>=0;bi=np.repeat(np.repeat(B8,8,0),8,1)[:N,:N];bs=bi[np.clip(np.round(co).astype(int),0,N-1),np.clip(2560-np.round(li).astype(int),0,N-1)] # source dans un lieu
ri=np.array(C['riviere']);rx,ry=T(ri[:,0],ri[:,1]);dr=np.full((N,N),99.);dr[m]=cKDTree(np.stack([rx,ry],1)).query(pts,workers=4)[0]
# une route n'est jamais sous la terre : le talus d'a cote s'arrete a son bord
hr=np.full((N,N),1e6);hr[m]=np.concatenate(AH)[k];plaf=hr+np.where(dv<1.2,.02,.02+(dv-1.2)*.7);z=(dv<9)&(hr<1e5)&(HN>plaf+.12)&~bs;dit('talus rabattus',int(z.sum()),'m2, au plus',round(float((HN-plaf)[z].max()),1) if z.any() else 0);HN=np.where(z,plaf,HN)
obj=np.zeros((N,N),bool);nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere')
for n,L in list(C['inst'].items())+[('',[[b['x'],b['y']] for b in C['bat']])]:
    if n.startswith(nat): continue
    for q in L: 
        x,y=T(q[0],q[1]);a,b=int(round(R_-y)),int(round(x+R_))
        if 0<=a<N and 0<=b<N: obj[a,b]=1
obj=binary_dilation(obj,iterations=5)
libre=m&(dv>2.5)&(dr>17)&~bs&~obj&(HN>1.2)
@njit(cache=True)
def adoucit(H,L,p,it):
    n,m=H.shape;tot=0.
    for t in range(it):
        for i in range(1,n-1):
            for j in range(1,m-1):
                if not L[i,j]: continue
                h=H[i,j];s=0.
                for a,b,d in((-1,0,1.),(1,0,1.),(0,-1,1.),(0,1,1.),(-1,-1,1.414),(1,1,1.414),(-1,1,1.414),(1,-1,1.414)):
                    e=H[i+a,j+b]-h
                    if e>p*d: s+=(e-p*d)
                    elif e<-p*d: s+=(e+p*d)
                H[i,j]=h+s*.16
    return H
pn=lambda h:np.hypot(*np.gradient(h));av=pn(HN)[libre];HF=adoucit(HN.copy(),libre,.62,260)
# les bosses aplaties en rides par la coupe : lissees d'autant plus que le vide a ete serre
a,b=np.gradient(li);c_,d_=np.gradient(co);q=a*a+b*b+c_*c_+d_*d_;ec=np.sqrt((q+np.sqrt(np.maximum(q*q-4*(a*d_-b*c_)**2,0)))/2);we=gaussian_filter(np.clip((ec-1.2)/.8,0,1).astype('f4'),4)*np.clip(distance_transform_edt(libre)/14,0,1)*libre
for s in(9,5): HF=HF*(1-we)+gaussian_filter(HF,s)*we
HF=adoucit(HF,libre,.55,120)
# les petites mares au niveau de la mer, coincees entre deux morceaux : rebouchees
from scipy.ndimage import label
lb,nl=label(HF<.6);nb_=np.bincount(lb.ravel());dans=np.hypot(jj-JX,ii-JY)<JR+60;from scipy.ndimage import minimum as mini;pr_=np.asarray(mini(np.minimum(dv,dr-15),lb,np.arange(nl+1)));ma=(nb_[lb]<6000)&(lb>0)&dans&(pr_[lb]>12)
if ma.any(): big=binary_dilation(ma,iterations=9);i_=distance_transform_edt(big,return_distances=False,return_indices=True);r_=gaussian_filter(HF[tuple(i_)],6);HF=np.where(big&~bs,np.maximum(HF,r_),HF);HF=np.where(ma&~bs,np.maximum(HF,1.6),HF);dit('mares rebouchees',int(ma.sum()),'m2')
z=libre&(np.abs(HF-HN)>.02);g=gaussian_filter(HF,2.2);w_=np.clip(gaussian_filter(z.astype('f4'),3)*1.6,0,1)*np.clip(distance_transform_edt(libre)/6,0,1);HF=np.where(libre,HF*(1-w_)+g*w_,HF);DE=HF-HN
ap=pn(HF)[libre];dit('pentes > 39 degres',round((av>.8).mean()*100,2),'% ->',round((ap>.8).mean()*100,2),'% ; terre bougee max',DE.min().round(1),DE.max().round(1))
de=lambda x,y:map_coordinates(DE,[R_-np.atleast_1d(np.asarray(y,float)),np.atleast_1d(np.asarray(x,float))+R_],order=1,mode='nearest')
solv=lambda x,y:map_coordinates(H,[R_-np.atleast_1d(np.asarray(y,float)),np.atleast_1d(np.asarray(x,float))+R_],order=1,mode='nearest')      # l'ancien sol
sol=lambda x,y:map_coordinates(HF,[R_-np.atleast_1d(np.asarray(y,float)),np.atleast_1d(np.asarray(x,float))+R_],order=1,mode='nearest')
np.savez_compressed(S+'serre/sol_neuf.npz',H=HF.astype('f4'),H0=H.astype('f4'),libre=libre,DE=DE.astype('f4'));C['tranchees'] and None;ecrit_sol(P+'m2_sol.bin.gz',C,HF,KN);dit('sol ecrit')
# raideur des routes
pire=[]
for w in W:
    if w['rail']: continue
    h=np.array(w['h']);n5=max(1,int(8/max(w['ds'],.05)));g=np.abs(h[n5:]-h[:-n5])/(n5*w['ds']) if len(h)>n5 else np.zeros(1);k=int(g.argmax());pire.append((round(float(g.max()),2),w['nom'],[round(v) for v in(w['P'][k][0],-w['P'][k][1])],round(float((g>.2).sum()*w['ds']))))
pire.sort(reverse=True);dit('routes raides (pente, nom, ou, metres > 20 %)',pire[:12],'total',sum(p[3] for p in pire))
# ------------------------------------------------ 4. tout ce qui est pose
rd=lambda v,n=3:round(float(v),n)
def lot(L,ang=3,signe=1):
    if not L: return L
    M=np.array([q[:3] for q in L],float);x,y=T(M[:,0],M[:,1]);r=np.degrees(tour(M[:,0],M[:,1]));z=M[:,2]+sol(x,y)-solv(M[:,0],M[:,1]);o=[]
    for i,q in enumerate(L):
        q=list(q);q[0],q[1],q[2]=rd(x[i]),rd(y[i]),rd(z[i])
        if ang is not None and abs(r[i])>.05: q[ang]=rd((q[ang]+signe*r[i])%360,2)
        o.append(q)
    return o
TA0=cKDTree(np.concatenate([w['anc'] for w in W]))
def ecarte(n,L0,L):      # un objet du bord qui arrive sur la voie est repousse au bord
    if not L or n.startswith(nat+('entrepot','ca_pont','gm_voie','mo_passage')): return L
    p0=np.array([q[:2] for q in L0]);p=np.array([q[:2] for q in L]);d0,k0=TA0.query(p0);d1,k1=TA.query(p)
    for i in np.flatnonzero((d1<ADC[k1]+.2)&(d0>=ADC[k0]+.1)):
        v=p[i]-AXC[k1[i]];g=np.hypot(*v);t_=AXC[min(k1[i]+2,len(AXC)-1)]-AXC[max(k1[i]-2,0)];m_=np.array([-t_[1],t_[0]])/(np.hypot(*t_)+1e-9);m_=m_ if g<.05 or v@m_>=0 else -m_;q=AXC[k1[i]]+m_*(ADC[k1[i]]+min(1.6,max(.7,d0[i]-ADC[k0[i]])));L[i][0],L[i][1]=rd(q[0]),rd(q[1]);L[i][2]=rd(sol(*q)[0]) if abs(L[i][2]-sol(*p[i])[0])<.6 else L[i][2];pousse.append(n)
    return L
pousse=[]
for n in C['inst']: C['inst'][n]=ecarte(n,C['inst'][n],lot(C['inst'][n]))
# la nature : rien sur une route ni sur le rail, pas deux arbres l'un dans l'autre
ot=0;vus={}
for n in C['inst']:
    if not n.startswith(nat): continue
    L=C['inst'][n]
    if not L: continue
    q=np.array([a[:2] for a in L]);d,k=TA.query(q);r=1.6+(1.2 if n.startswith('rocher') else 0);k=d>ADC[k]+r;gros=not n.startswith(('buisson','souche'));o=[]
    for a,b in zip(L,k):
        c=(int(a[0]//2.4),int(a[1]//2.4))
        if not b or gros and any((c[0]+u,c[1]+v) in vus and math.hypot(vus[c[0]+u,c[1]+v][0]-a[0],vus[c[0]+u,c[1]+v][1]-a[1])<2.1 for u in(-1,0,1) for v in(-1,0,1)): ot+=1;continue
        if gros: vus[c]=a
        o.append(a)
    C['inst'][n]=o
dit('nature otee (route, doublon)',ot)
for b in C['bat']:
    x,y=T(b['x'],b['y']);r=math.degrees(float(tour(b['x'],b['y'])));b['z']=rd(b['z']+sol(x,y)[0]-solv(b['x'],b['y'])[0]);b['x'],b['y']=rd(x),rd(y)
    if abs(r)>.05: b['tour']=rd((b['tour']+r)%360,2)
xy=lambda q,n=3:[rd(v,n) for v in T(q[0],q[1])]
def xyz(q,n=3): x,y=T(q[0],q[1]);return[rd(x,n),rd(y,n),rd(q[2]+sol(x,y)[0]-solv(q[0],q[1])[0],n)]
for l in C['lacs']: l['contour']=[xy(q,2) for q in l['contour']]
C['riviere']=[[rd(a,2),rd(b,2),q[2]] for a,b,q in zip(rx,ry,ri.tolist())]
for n in C['details31']: C['details31'][n]=ecarte(n,C['details31'][n],lot(C['details31'][n]))
dit('repousses au bord des voies',len(pousse),pousse[:14])
C['details31_liens']=[[*q[:3],xyz(q[3],1),xyz(q[4],1)] for q in C['details31_liens']]
v=C['vie']
for c in('fumees','vapeurs'): v[c]=[xyz(q,2)+list(q[3:]) for q in v[c]]
for o in v['oiseaux']: o['p']=[xy(q,2) for q in o['p']];o['x'],o['y']=xy((o['x'],o['y']),2)
v['drapeaux']=[xyz(q,2)+list(q[3:]) for q in v['drapeaux']];v['linge']=[xy(q[:2],2)+xy(q[2:4],2)+list(q[4:]) for q in v['linge']];v['lampes']=[(lambda a:a+[rd(q[3]+a[2]-q[2],2)]+list(q[4:]))(xyz(q,2)) for q in v['lampes']];v['feux']=[xy(q)+list(q[2:]) for q in v['feux']];v['phares']=[xyz(q,2)+list(q[3:]) for q in v['phares']]
v['sons']={k:[xyz(q,2)+list(q[3:]) for q in L] for k,L in v['sons'].items()}
pan=lambda L:[[q[0],*xyz(q[1:4]),rd((q[4]+math.degrees(float(tour(q[1],q[2]))))%360,1),*q[5:]] for q in L];cof=lambda L:[[*xyz(q),rd((q[3]+math.degrees(float(tour(q[0],q[1]))))%360,1),*q[4:]] for q in L]
def jeu(o):      # m2_jeu et m2_placements ont les memes cles
    ch=lambda c,f:c in o and o.__setitem__(c,[f(q) for q in o[c]])
    if 'panneaux' in o:o['panneaux']=pan(o['panneaux'])
    if 'coffres' in o:o['coffres']=cof(o['coffres'])
    r=o['rail'];M=np.array(r['voie']);x,y=T(M[:,0],M[:,1]);s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];n=int(round(s[-1]))+1;st=np.linspace(0,s[-1],n);r['voie']=[[rd(a,2),rd(b,2),rd(c)] for a,b,c in zip(np.interp(st,s,x),np.interp(st,s,y),np.interp(st,s,M[:,2]))]
    r['tunnels']=[xy(q,2)+[rd(q[2]+math.degrees(float(tour(q[0],q[1]))),1)] for q in r['tunnels']]
    for g in r['gares']: g['x'],g['y']=xy((g['x'],g['y']),1)
    r['passages']=[xy(q,2) for q in r['passages']]
    ch('vehicules',lambda q:[q[0],*xy(q[1:3],2),*q[3:]]);ch('quads',lambda q:xy(q,2)+list(q[2:]));ch('helis',lambda q:xy(q,1)+list(q[2:]));ch('mouettes',lambda q:xy(q,0))
    ch('shops',lambda q:xyz(q)+list(q[3:]));ch('noms',lambda q:[q[0],*xy(q[1:3],1)]);ch('or27',lambda q:[q[0],*xy(q[1:3],1)]);ch('departs',lambda q:xyz(q,2)+list(q[3:]));ch('snipers',lambda q:xyz(q,2)+list(q[3:]))
    for t in o['tyroliennes']:
        a,b=xyz(t['de'],2),xyz(t['a'],2);t['de'],t['a']=a,b;t['long']=rd(math.dist(a,b),1)
        if 'sol_de' in t: t['sol_de']=rd(sol(*a[:2])[0],2);t['sol_a']=rd(sol(*b[:2])[0],2);t['de'][2]=rd(max(a[2],t['sol_de']+3.4),2)
        s=np.linspace(.06,.94,60);x=a[0]+(b[0]-a[0])*s;y=a[1]+(b[1]-a[1])*s;z=t['de'][2]+(b[2]-t['de'][2])*s;t_=float((z-sol(x,y)).min())
        if t_<2: print('   TYROLIENNE BASSE',t['n'],round(t_,1),'m du sol')
    z=o['zone'];z['bord']=[xy(q,1) for q in z['bord']]
    for c in('jeu','depart'):
        if c in z: z[c]=dict(z[c],x=float(JX),y=float(JY),rayon=JR)
    if 'avion' in o:o['avion'].update(centre=[float(JX),float(JY)],rayon=JR+90)
    M=np.array([q[:3] for q in o['bots']['points']]);x,y=T(M[:,0],M[:,1]);zz=M[:,2]+sol(x,y)-solv(M[:,0],M[:,1]);o['bots']['points']=[[rd(a,1),rd(b,1),rd(c,1),*q[3:]] for a,b,c,q in zip(x,y,zz,o['bots']['points'])]
    for c in('quartiers','petits'):
        for q in o[c]: q['centre']=xyz(q['centre'],1) if len(q['centre'])>2 else xy(q['centre'],1);q['contour']=[xy(a,1) for a in q['contour']]
    if 'routes' in o:o['routes']=[[xyz(q,2) if len(q)>2 else xy(q,2) for q in L] for L in o['routes']]
jeu(G);C['panneaux'],C['coffres']=G['panneaux'],G['coffres']
jeu(PL)
if 'shop_etal' in PL['inst']: PL['inst']['shop_etal']=[xyz(q)+list(q[3:]) for q in PL['inst']['shop_etal']]
for w in W: w.pop('anc');w.pop('nv')
ecris(P+'m2_carte.json',C);ecris(P+'m2_jeu.json',G);ecris(P+'m2_reseau.json',RS);ecris(D+'m2_placements.json',PL);dit('donnees ecrites')
# ------------------------------------------------ 5. les formes : routes, trottoirs, rails, ponts, marques
J=js(A+'pret/m2_voies.json');B=gzip.open(A+'pret/m2_voies.bin.gz').read();OUT=[];o_=0;ota=0
def met(b):
    global o_
    r=o_;OUT.append(b);o_+=len(b);e=(4-o_%4)%4
    if e: OUT.append(b'\0'*e);o_+=e
    return r
ANC=np.concatenate([np.array(w['P'])*[1,-1] for w in js(A+'pret/m2_reseau.json')['W']]);TV=cKDTree(ANC);SL=np.concatenate([LONG[w['i']] for w in W]);SO=np.concatenate([np.arange(len(LONG[w['i']]))*w0['ds'] for w,w0 in zip(W,js(A+'pret/m2_reseau.json')['W'])]);MV=[]
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
nJ=[]
for f in J:
    nv,ni=f['nv'],f['ni'];w=4 if nv>65535 else 2;PV=np.frombuffer(B,'<u2',nv*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);X=np.frombuffer(B,'<u%d'%w,ni,f['x']).copy();q=np.frombuffer(B,'i1',nv*4,f['q']).reshape(-1,4).copy();uv=B[f['u']:f['u']+nv*8];so=f['m'].startswith('sol_');b=np.frombuffer(B,'<i2',nv*4,f['b']).reshape(-1,4).copy() if so else B[f['b']:f['b']+nv*4]
    x,y=PV[:,0],-PV[:,2]
    if f['n'] in('marquage','pylone','lampes') :      # chaque marque, chaque pylone reste entier
        tI=X.reshape(-1,3).astype(int);key=np.round(PV*200).astype(np.int64);_,iu=np.unique(key,axis=0,return_inverse=True);iu=iu.ravel();g=iu[tI];nu=iu.max()+1;nc,l=connected_components(coo_matrix((np.ones(len(g)*2),(np.r_[g[:,0],g[:,1]],np.r_[g[:,1],g[:,2]])),shape=(nu,nu)));l=l[iu];cn=np.bincount(l);cx,cy=np.bincount(l,x)/cn,np.bincount(l,y)/cn;ax,ay=T(cx,cy);r=tour(cx,cy);c,s=np.cos(r)[l],np.sin(r)[l];dx,dy=x-cx[l],y-cy[l];xn,yn=ax[l]+dx*c-dy*s,ay[l]+dx*s+dy*c;rr=r[l]
        if f['n']=='marquage':      # deux marques qui se marchent dessus : on en garde une
            ra=np.zeros(nc);np.maximum.at(ra,l,np.hypot(dx,dy));av_=np.hypot(ax-cx,ay-cy);ko=np.zeros(nc,bool)
            for i in np.argsort(-ra):
                if abs(r[i])<1e-3 and abs(ax[i]-cx[i]-round(ax[i]-cx[i]))<1e-3: MV.append((ax[i],ay[i],ra[i]));continue
                for u,v_,e in MV[-900:]:
                    if math.hypot(u-ax[i],v_-ay[i])<.62*(e+ra[i]): ko[i]=1;break
                if not ko[i]: MV.append((ax[i],ay[i],ra[i]))
            if ko.any(): ota+=int(ko.sum());X=X.reshape(-1,3)[~ko[l[tI[:,0]]]].ravel()
    else: xn,yn=T(x,y);rr=tour(x,y)
    if so and f['n'].startswith('chaussee') and not f.get('lieu'):      # la longueur le long de la route : la matiere ne s'ecrase pas
        d,k=TV.query(np.stack([x,y],1));ds=(SL[k]-SO[k])*25;nb=b[:,3]+ds;ok=(np.abs(b[:,3])<31900)&(np.abs(nb)<31900);b[:,3]=np.where(ok,nb,b[:,3]).round()
    z=PV[:,1]+(de(xn,yn) if not f['n'] in('cable',) else 0);c,s=np.cos(rr),np.sin(rr);nx,ny=q[:,0].astype(float),-q[:,2].astype(float);q[:,0]=np.clip(np.round(nx*c-ny*s),-127,127);q[:,2]=np.clip(np.round(-(nx*s+ny*c)),-127,127)
    PN=np.stack([xn,z,-yn],1);mn=PN.min(0);sz=np.maximum(PN.max(0)-mn,1e-3);g=dict(f,mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],ni=int(len(X)))
    if not len(X): continue
    g['k']=int(math.floor((PN[:,0].mean()+R_)/128)*100+math.floor((PN[:,2].mean()+R_)/128));g['p']=met(np.round(np.clip((PN-np.array(g['mn']))/np.array(g['sz']),0,1)*65535).astype('<u2').tobytes());g['q']=met(q.tobytes());g['u']=met(uv);g['b']=met(b.astype('<i2').tobytes() if so else b);g['x']=met(X.tobytes())
    if 'passages' in f: g['passages']=[[*xy(p[:2]),rd(p[2]+float(tour(p[0],p[1]))),*p[3:]] for p in f['passages']]
    nJ.append(g)
open(P+'m2_voies.bin.gz','wb').write(gzip.compress(b''.join(OUT),7,mtime=0));ecris(P+'m2_voies.json',nJ);dit('formes',len(nJ),'marques otees',ota)
# ------------------------------------------------ 6. le dessin de la carte
for a,b in((A+'pret/m2_mini.webp',P+'m2_mini.webp'),(A+'data/m2_plan.webp',D+'m2_plan.webp')):
    if not os.path.exists(a): continue
    im=np.asarray(Image.open(a).convert('RGB'),'f4');w=im.shape[0];s=np.linspace(0,N-1,w);I,Jj=np.meshgrid(s,s,indexing='ij');q=(w-1)/(N-1);l2=map_coordinates(li,[I,Jj],order=1)*q;c2=map_coordinates(co,[I,Jj],order=1)*q;oo=np.stack([map_coordinates(im[...,c],[l2,c2],order=1) for c in range(3)],-1);m_=gaussian_filter(map_coordinates(np.where(dv>7,np.clip(we*1.5,0,1),0).astype('f4'),[I,Jj],order=1),.8)[...,None];fl=np.stack([gaussian_filter(oo[...,c],(1.7*w/1024,1.7*w/1024)) for c in range(3)],-1);oo=oo*(1-m_)+fl*m_;Image.fromarray(oo.clip(0,255).round().astype('u1')).save(b,quality=92,method=6);dit('dessin',b,w)
