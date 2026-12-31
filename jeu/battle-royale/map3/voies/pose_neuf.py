"""pose_neuf.py <source> <pret> <data> : la map serree avec ses routes neuves. source = etat_31 (map posee large). Prend base.npz (terrain), o/ et t/ (routes construites), le glissement (tisse)."""
import json,gzip,math,sys,os,time,numpy as np,collections
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/serre')
from numba import njit
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt as edt
from PIL import Image,ImageDraw
import tisse as TS
from tisse import T,tour,N,R_
t0=time.time();dit=lambda *a:print(round(time.time()-t0,1),*a,flush=True);A,P,D=[a.rstrip('/')+'/' for a in sys.argv[1:4]];S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';V=S+'voies/'
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();exec('def lis_sol'+_t.split('def lis_sol')[1].split('PIED=')[0])
js=lambda f:json.load(open(f,encoding='utf8'));rd=lambda v,n=3:round(float(v),n)
_d=lambda o:o.item() if hasattr(o,'item') else o.tolist()
def ecris(f,o): json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'),default=_d)
C,G=js(A+'pret/m2_carte.json'),js(A+'pret/m2_jeu.json');RS0=js(A+'pret/m2_reseau.json');PL=js(A+'data/m2_placements.json');JX,JY,JR=165,70,822.
H0,K0=lis_sol(A+'pret/m2_sol.bin.gz',C);z=np.load(V+'base.npz');bs=z['bs'];K=z['K'].copy();HN=z['HN'].astype('f8');f4=lambda n:np.fromfile(V+'t/'+n,'<f4').reshape(N,N);H1=f4('H1.f32').astype('f8');TON,ROU=f4('ton.f32'),f4('route.f32');MA=np.fromfile(V+'t/masque.u8','u1').reshape(N,N,4)
blo=np.repeat(np.repeat(TS.BLOC>=0,8,0),8,1)[:N,:N].T[::-1]          # lieux, dans l'ancienne map
dans_lieu=lambda x,y:blo[np.clip(np.round(R_-np.asarray(y,float)).astype(int),0,N-1),np.clip(np.round(np.asarray(x,float)+R_).astype(int),0,N-1)]
# ------------------------------------------------ 1. le sol : terrain neuf, talus et couleurs des routes
HF=np.where(bs&(MA[...,0]==0),HN,H1);hors=~bs;v=TON>=0;fl=lambda s,g:gaussian_filter(np.random.default_rng(g).standard_normal((N,N)).astype('f4'),s)*s*3.5
sys.path.insert(0,V);import apres_sol;apres_sol.lisse(HF,K,bs,js(V+'o/m2_reseau.json')['W'],ville=True);dit('sol raccorde aux routes et aux villes')      # NOTE_SOL.md
if os.environ.get('REMPLIT'):      # V3.4 : les montagnes, puis le sous-bois de la foret (remplit/)
    for _d,_m,_f in(('montagnes','relief',lambda m:m.monte(HF,K,bs,js(V+'o/m2_reseau.json')['W'])),('foret','sol',lambda m:m.seme(K,HF,bs)),('foret2','sol_foret2',lambda m:m.seme(K,HF,bs))):
        if os.path.exists(S+'remplit/%s/%s.py'%(_d,_m)): sys.path.insert(0,S+'remplit/'+_d);_f(__import__(_m));dit('remplissage',_d)
br=np.clip(ROU,0,1);K[7]=np.where(v,255,np.where(hors,np.maximum(K[7],(np.clip((br-.55)/.45,0,1)*200)),K[7])).astype('u1');K[3]=np.where(v,np.clip(TON,0,1)*255,np.where(hors&(br>.5)&(K[3]==128),84,K[3])).astype('u1')
n1=np.clip(.5+.5*fl(2.5,1),0,1);K[11]=np.where(hors,np.maximum(K[11],np.clip(br*1.3-.15,0,1)*(70+110*n1)),K[11]).astype('u1');K[0]=np.where(hors,np.maximum(K[0],np.maximum(np.clip(br*1.2-.1,0,1)*(60+120*(1-n1)),MA[...,2]/255.*(40+150*np.clip(fl(3,2)*.5+.35,0,1)))),K[0]).astype('u1');K[8]=np.where(hors|(br>.02),K[8]*np.clip(1-br*1.25,0,1),K[8]).astype('u1')
if os.environ.get('REMPLIT'):
    import glob;COURS=[c for f in sorted(glob.glob(S+'remplit/*/cours.json')) for c in js(f)]      # scenes, chantiers, stations…
    from PIL import Image as _I,ImageDraw as _D
    for c in COURS:
        i=_I.new('L',(N,N));_D.Draw(i).polygon([(x+R_,R_-y) for x,y in c['pts']],fill=1);m=np.array(i)>0
        if c.get('appui'): i=_I.new('L',(N,N));_D.Draw(i).polygon([(x+R_,R_-y) for x,y in c['appui']],fill=1);ap=np.array(i)>0      # un parking prolonge le plan de sa station
        else: ap=m
        y,x=np.nonzero(ap);p=np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],HF[ap],rcond=None)[0];y,x=np.nonzero(m);b=(slice(max(0,y.min()-6),y.max()+7),slice(max(0,x.min()-6),x.max()+7));Y,Z=np.mgrid[b];f=np.clip(1-edt(~m[b])/5,0,1);HF[b]=HF[b]*(1-f)+(p[0]*Z+p[1]*Y+p[2])*f
        K[7][m]=255;K[3][m]={'asphalte':245,'gravier':84,'terre':40}[c.get('sol','gravier')];K[8][m]=0
    dit('cours',len(COURS))
COU=js(V+'coupes.json');CO={}
for a,b,c in COU: CO.setdefault(a,[]).append((b,c))
_n=[w for w in RS0['W'] if not w['rail']];_g=np.concatenate([np.array(w['P'])*[1,-1] for w in _n if w['nom'].startswith(('rue','tole'))]);_g=cKDTree(np.stack(T(*_g.T),1));_c=[]      # vieux bouts : ou ils etaient, hors des rues gardees
for w in _n:
    for a,b in CO.get(w['nom'],[]):
        q=np.stack(T(*(np.array(w['P'][a:b+1])*[1,-1]).T),1);q=q[_g.query(q)[0]>5.5];_c+=[(x,y,w['l']/2) for x,y in q]
_c=np.array(_c);_m=np.zeros((N,N),bool)
for x,y,l in _c:
    i,j=int(round(R_-y)),int(round(x+R_));_m[i-5:i+6,j-5:j+6]|=np.hypot(*np.mgrid[-5:6,-5:6])<l+1.1
_m&=~v&(br<.35);_f=np.clip(gaussian_filter(_m.astype('f4'),.8)*1.6,0,1)*_m;_t=np.clip(170+45*fl(3,5),90,255)
K[7]=(K[7]*(1-_f)).astype('u1');K[3]=np.where(_f>.5,128,K[3]).astype('u1');K[11]=(K[11]*(1-_f*.8)).astype('u1');K[0]=(K[0]*(1-_f*.6)).astype('u1');K[8]=np.maximum(K[8],_f*_t*(1-br)).astype('u1')
sl=np.hypot(*np.gradient(gaussian_filter(HF,1.2)));K[2]=np.where(hors&(HF>1.5),np.maximum(K[2]*np.where(sl<.5,.55,1),np.clip((sl-.72)/.25,0,1)*(150+80*n1)),K[2]).astype('u1');K[8]=np.where(hors,K[8]*(1-np.clip((sl-.75)/.25,0,1)),K[8]).astype('u1')
bi=lambda F,x,y:map_coordinates(F,[R_-np.atleast_1d(np.asarray(y,float)),np.atleast_1d(np.asarray(x,float))+R_],order=1,mode='nearest');sol=lambda x,y:bi(HF,x,y);solv=lambda x,y:bi(H0,x,y)
cv=js(V+'t/couv.json');tr=np.array(C['tranchees'],float).reshape(-1,2);o=[]
for k,h in tr:
    i,j=divmod(int(k),N)
    if blo[i,j]:
        x,y=T(j-R_,R_-i);o+=[int(round(R_-float(y)))*N+int(round(float(x)+R_)),rd(h,2)]
C['tranchees']=o+cv;dit('tranchees gardees',len(o)//2,'neuves',len(cv)//2)
# ------------------------------------------------ 2. le reseau : les bouts de rue des lieux, et les voies neuves
RN=js(V+'o/m2_reseau.json');JN=js(V+'t/jeu.json');W=[];garde=[];vw=[]
for w in RS0['W']:
    p=np.array(w['P'])*[1,-1];d=dans_lieu(*p.T).copy();n=len(p);vw.append(np.zeros(n,bool))
    for a,b in CO.get(w['nom'],[]) if not w['rail'] else []: d[a:b+1]=False
    if w['rail'] or not w['nom'].startswith(('entree','rue','centre','ecole','tole','ilot')): continue
    q=np.stack(T(*p.T),1);e=np.flatnonzero(np.diff(np.r_[0,d.astype(int),0]))
    for a,b in zip(e[::2],e[1::2]):
        m=q[(a+b)//2]
        if b-a<6 or np.hypot(*(m-[JX,JY]))>JR+60: continue
        vw[-1][a:b]=1;W.append({**w,'nom':w['nom']+('' if a==e[0] else '_%d'%a),'P':[[rd(x,2),rd(-y,2)] for x,y in q[a:b]],'h':w['h'][a:b],'f':w['f'][a:b],'ponts':[[max(u,a)-a,min(v,b-1)-a] for u,v in w['ponts'] if u<b and v>=a],'tunnels':[[max(u,a)-a,min(v,b-1)-a] for u,v in w['tunnels'] if u<b and v>=a],'L':(b-a-1)*w['ds']})
r0=RS0['W'][0];p=np.array(r0['P'])*[1,-1];q=np.stack(T(*p.T),1);g=np.load(V+'rail_gare.npy');kd=cKDTree(q).query(g)[1];hg=np.array(r0['h'])[kd];vw[0][kd]=1;rn=RN['W'][0];pn=np.array(rn['P'])*[1,-1];c=3
P_=np.concatenate([g,pn[c:-c],g[:1]]);h_=np.r_[hg,rn['h'][c:-c],hg[0]];f_='0'*len(g)+rn['f'][c:-c]+'0';dd=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))];L=dd[-1];n=int(round(L))+1;s=np.linspace(0,L,n);ix=np.interp(s,dd,np.arange(len(P_)));of=len(g)-c;vers=lambda k:int(round(np.interp(dd[int(np.clip(k+of,0,len(dd)-1))],s,np.arange(n))))
from scipy.ndimage import gaussian_filter1d
h2=np.interp(s,dd,h_);raccord=np.exp(-(np.minimum(np.abs(s-dd[len(g)]),np.minimum(s,L-s))/12)**2);h2=h2*(1-raccord)+gaussian_filter1d(h2,6,mode='wrap')*raccord
RAIL={**r0,'P':[[rd(a,2),rd(-b,2)] for a,b in zip(np.interp(s,dd,P_[:,0]),np.interp(s,dd,P_[:,1]))],'h':[rd(a) for a in h2],'f':''.join(f_[int(round(v))] for v in ix),'ponts':[[vers(a),vers(b)] for a,b in rn['ponts']],'tunnels':[[vers(a),vers(b)] for a,b in rn['tunnels']],'L':float(L),'ds':float(L/(n-1))}
W=[RAIL]+W+RN['W'][1:]
for i,w in enumerate(W): w['i']=i
CR=[c for c in RS0['croix'] if dans_lieu(c['x'],-c['z'])];
for c in CR: x,y=T(c['x'],-c['z']);c['x'],c['z']=float(x),-float(y)
for c in RN['croix']: c=dict(c);c['ka' if c['a']=='RAIL' else 'kb']=vers(c['ka' if c['a']=='RAIL' else 'kb']);CR.append(c)
so=[]
for a in RS0['solides']:
    if dans_lieu(a[0],-a[1]) and dans_lieu(a[2],-a[3]): x,y=T(a[0],-a[1]);u,v=T(a[2],-a[3]);so.append([rd(x,2),rd(-y,2),rd(u,2),rd(-v,2),*a[4:]])
RS=dict(W=W,croix=CR,solides=so+RN['solides']);ecris(P+'m2_reseau.json',RS);dit('reseau',len(W),'voies, rail',round(L),'m, passages',len([c for c in CR if c.get('passage')]),'murs',len(so),'+',len(RN['solides']))
AX=np.concatenate([np.array(w['P'])*[1,-1] for w in W]);AL=np.concatenate([np.full(len(w['P']),w['l']/2) for w in W]);AN_=np.concatenate([[int(c) for c in w['f']] for w in W]);TA=cKDTree(AX);TR=cKDTree(np.array(RAIL['P'])*[1,-1])
VX=np.concatenate([np.array(w['P'])*[1,-1] for w in RS0['W']]);VG=np.concatenate(vw);_o=0
for w in RS0['W']:       # un bout coupe qui entre dans une rue gardee : la rue garde ses triangles
    n=len(w['P'])
    for a,b in CO.get(w['nom'],[]) if not w['rail'] else []:
        q=np.array(w['P'][a:b+1])*[1,-1];VG[_o+a:_o+b+1]|=_g.query(np.stack(T(*q.T),1))[0]<3.2
    _o+=n
VL=np.concatenate([np.full(len(w['P']),w['l']/2) for w in RS0['W']]);TV=cKDTree(VX)
# ------------------------------------------------ 5. les formes : celles des lieux, et les voies neuves
J=js(A+'pret/m2_voies.json');B=gzip.open(A+'pret/m2_voies.bin.gz').read();BN=gzip.open(V+'o/m2_voies.bin.gz').read();OUT=[];oo=0;nJ=[]
def met(b):
    global oo
    r=oo;OUT.append(b);oo+=len(b);e=(4-oo%4)%4
    if e: OUT.append(b'\0'*e);oo+=e
    return r
_nr=np.array([bool(w['rail']) for w in RS0['W']]);_ow=np.concatenate([np.full(len(w['P']),i) for i,w in enumerate(RS0['W'])]);_ir=np.flatnonzero(_nr[_ow]);_iv=np.flatnonzero(~_nr[_ow]);T_r=cKDTree(VX[_ir]);T_v=cKDTree(VX[_iv])
_vk=np.flatnonzero(~_nr[_ow]&VG);_cu=np.zeros(len(VX),bool);_o=0          # les points des bouts coupes ; pres d'eux, une rue gardee garde sa largeur, pas plus
for w in RS0['W']:
    for a,b in CO.get(w['nom'],[]) if not w['rail'] else []: _cu[_o+a:_o+b+1]=True
    _o+=len(w['P'])
_vk=np.flatnonzero(~_nr[_ow]&VG&~_cu);T_k=cKDTree(VX[_vk])
def garde_route(cx,cy,marge):
    q=np.stack([cx,cy],1);i=_iv[T_v.query(q)[1]];d,k=T_k.query(q);return np.where(_cu[i]|~VG[i],(d<VL[_vk[k]]+marge)&dans_lieu(cx,cy),True)
garde_rail=lambda cx,cy:VG[_ir[T_r.query(np.stack([cx,cy],1))[1]]]
jetes=collections.Counter();mpo=np.array([b_ for b_ in js(S+'serre/blocs.json')['lieux'] if b_['nom']=='PORT-ROUILLE'][0]['contour']);tpo=cKDTree(mpo)
for f in J:
    nv,ni=f['nv'],f['ni'];w=4 if nv>65535 else 2;PV=np.frombuffer(B,'<u2',nv*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);X=np.frombuffer(B,'<u%d'%w,ni,f['x']).astype(np.int64);so_=f['m'].startswith('sol_');x,y=PV[:,0],-PV[:,2]
    li=f.get('lieu')
    if li is None:
        t=X.reshape(-1,3);dl=dans_lieu(x,y);k=dl[t].all(1);cx,cy=x[t].mean(1),y[t].mean(1);port=tpo.query(np.stack([cx,cy],1))[0]<75;n=f['n']
        if n.startswith(('chaussee','bordure')): k&=garde_route(cx,cy,.1 if n[0]=='c' else .45)
        elif n.startswith(('ballast','rail_loin','platelage')): k&=garde_rail(cx,cy)
        elif n in('pylone','cable'): k&=port&(PV[:,1][t].max(1)-solv(cx,cy)<3.5)
        elif n=='socle': k&=port
        elif n in('acier','voute','couvercle','passerelle','maconnerie','taille','mur','couronne','lampes','ballast viaduc'): k&=VG[TV.query(np.stack([cx,cy],1))[1]]
        if len(t): xt,yt=T(x,y);xt,yt=np.asarray(xt),np.asarray(yt);k&=np.max([np.hypot(xt[t[:,i]]-xt[t[:,j]],yt[t[:,i]]-yt[t[:,j]])-np.hypot(x[t[:,i]]-x[t[:,j]],y[t[:,i]]-y[t[:,j]]) for i,j in((0,1),(1,2),(2,0))],0)<.6      # rien d'etire entre deux blocs
        jetes[n]+=int((~k).sum());t=t[k]
        if not len(t): continue
        us,X=np.unique(t.ravel(),return_inverse=True)
    elif li=='ROUTES': us=np.arange(nv)
    else: us=np.arange(nv)
    xn,yn=T(x[us],y[us]);z_=PV[us,1];PN_=np.stack([xn,z_,-yn],1);mn=PN_.min(0);sz=np.maximum(PN_.max(0)-mn,1e-3);g=dict(f,nv=int(len(us)),ni=int(len(X)),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz]);g['k']=int(math.floor((PN_[:,0].mean()+R_)/128)*100+math.floor((PN_[:,2].mean()+R_)/128))
    g['p']=met(np.round(np.clip((PN_-np.array(g['mn']))/np.array(g['sz']),0,1)*65535).astype('<u2').tobytes());g['q']=met(np.frombuffer(B,'i1',nv*4,f['q']).reshape(-1,4)[us].tobytes());g['u']=met(np.frombuffer(B,'<f4',nv*2,f['u']).reshape(-1,2)[us].tobytes());g['b']=met((np.frombuffer(B,'<i2',nv*4,f['b']) if so_ else np.frombuffer(B,'u1',nv*4,f['b'])).reshape(-1,4)[us].tobytes());g['x']=met(X.astype('<u4' if len(us)>65535 else '<u2').tobytes())
    if 'passages' in f: g['passages']=[[*xy(p[:2]),rd(p[2]+float(tour(p[0],p[1]))),*p[3:]] for p in f['passages']]
    nJ.append(g)
for f in js(V+'o/m2_voies.json'):
    nv=f['nv'];w=4 if nv>65535 else 2;ta=dict(p=nv*6,q=nv*4,u=nv*8,b=nv*(8 if f['m'].startswith('sol_') else 4),x=f['ni']*w);nJ.append({**f,**{k:met(BN[f[k]:f[k]+v]) for k,v in ta.items()}})
open(P+'m2_voies.bin.gz','wb').write(gzip.compress(b''.join(OUT),7,mtime=0));ecris(P+'m2_voies.json',nJ);dit('formes',len(nJ),'; vieux triangles jetes',dict(jetes))
# ------------------------------------------------ 5 bis. la terre ne perce plus rien : apres les cours et les formes, avant les objets (NOTE_SOL.md)
import percees as PC,bords;bords.trottoirs(P);_M,_gm=bords.murs(P,HF,W)      # bords des routes : trottoirs, raccords, murs (nuit/bords/MEMO.md)
_F=PC.lis_formes(P);_S=PC.surfaces(_F);_z=np.load(PC.TENU);_r=z['eau'];_l=(z['dr']<5)|((_r>0)&(z['dr']>16.5)&(HF<_r+.1))|(HF<0);_b=bords.pied(_M,np.minimum(PC.murs(P),_z['murs']));_p=PC.ponts(W)
_D,_L,_a,_c=PC.corrige(HF,_S,_b,_p,_z['pieds']|_gm,_l);C['dessous']=[*(C.get('dessous') or []),*_a];C['tranchees']+=_c;bords.fini(_M,HF,C);_n=PC.nommeur(W);PC.mesure(HF,_S,_b,_p,'POSE',4,nom=_n,D=_D,L=_L);PC.falaises(HF,_S,_b,_p,_n,'POSE',4);del _F,_S,_b,_p,_D,_L
ecrit_sol(P+'m2_sol.bin.gz',C,HF,K);np.savez_compressed(S+'serre/sol_neuf.npz',H=HF.astype('f4'),H0=H0.astype('f4'));dit('sol ecrit ; dessous',len(_a)//2,'de loin',len(_c)//2)
# ------------------------------------------------ 3. les objets
nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere');xy=lambda q,n=3:[rd(v,n) for v in T(q[0],q[1])]
def xyz(q,n=3): x,y=T(q[0],q[1]);return[rd(x,n),rd(y,n),rd(q[2]+sol(x,y)[0]-solv(q[0],q[1])[0],n)]
def lot(L,ang=3):
    if not L: return L
    M=np.array([q[:3] for q in L],float);x,y=T(M[:,0],M[:,1]);r=np.degrees(tour(M[:,0],M[:,1]));z=M[:,2]+sol(x,y)-solv(M[:,0],M[:,1]);o=[]
    for i,q in enumerate(L):
        q=list(q);q[:3]=rd(x[i]),rd(y[i]),rd(z[i])
        if abs(r[i])>.05: q[ang]=rd((q[ang]+r[i])%360,2)
        o.append(q)
    return o
ot=collections.Counter();pousse=[];_D=js(S+'plein/dims.json');PETIT={n for n,(a,b,*_) in _D.items() if max(b[0]-a[0],b[1]-a[1])<2.4 and not n.startswith('gu_')};TN=cKDTree(np.concatenate([np.array(w['P'])*[1,-1] for w in RN['W'][1:]]))
def bord(L0,L,n):      # un objet arrive sur une voie neuve : pousse au bord
    if not L or n.startswith(('entrepot','gm_voie')): return L
    p=np.array([q[:2] for q in L]);p0=np.array([q[:2] for q in L0]);h=~dans_lieu(*p0.T)|((TN.query(p)[0]<3.4)&(n in PETIT));d,k=TA.query(p)
    for i in np.flatnonzero(h&(d<AL[k]+.6)):
        v=p[i]-AX[k[i]];t=AX[min(k[i]+2,len(AX)-1)]-AX[max(k[i]-2,0)];m=np.array([-t[1],t[0]])/(np.hypot(*t)+1e-9);m=m if v@m>=0 else -m;q=AX[k[i]]+m*(AL[k[i]]+1.7);L[i][:3]=rd(q[0]),rd(q[1]),rd(L[i][2]+sol(*q)[0]-sol(*p[i])[0]);pousse.append(n)
    return L
for n in list(C['inst']):
    L=C['inst'][n]
    if n in('feu_passage','barriere_levante'): C['inst'][n]=[];continue
    if n.startswith('mo_') and L:       # le mobilier des vieilles routes s'en va avec elles
        k=dans_lieu(*np.array([q[:2] for q in L]).T);ot['mobilier']+=int((~k).sum());L=[q for q,a in zip(L,k) if a]
    if n.startswith(nat) or not L: C['inst'][n]=lot(L);continue
    C['inst'][n]=bord(L,lot(L),n)
vus={}
for n in C['inst']:
    if not n.startswith(nat) or not C['inst'][n]: continue
    L=C['inst'][n];q=np.array([a[:2] for a in L]);d,k=TA.query(q);gros=not n.startswith(('buisson','souche'));r=3.0 if n.startswith(('arbre','sapin')) else 1.9 if gros else 1.2;ok=d>AL[k]+r+np.where(AN_[k]==1,1.5,0);b_=bs[np.clip(np.round(R_-q[:,1]).astype(int),0,N-1),np.clip(np.round(q[:,0]+R_).astype(int),0,N-1)];ok|=b_&(d>AL[k]+.6);z_=sol(*q.T);ok&=z_>.5;o=[]
    for a,b in zip(L,ok):
        c=(int(a[0]//2.4),int(a[1]//2.4))
        if not b or gros and any((c[0]+u,c[1]+v) in vus and math.hypot(vus[c[0]+u,c[1]+v][0]-a[0],vus[c[0]+u,c[1]+v][1]-a[1])<2.1 for u in(-1,0,1) for v in(-1,0,1)): ot['nature']+=1;continue
        if gros: vus[c]=a
        o.append(a)
    C['inst'][n]=o
for n,L in JN['inst'].items():
    for q in L:
        q=[*q[:2],rd(q[2]+sol(q[0],q[1])[0]-bi(H1,q[0],q[1])[0]),*q[3:]]
        if math.hypot(q[0]-JX,q[1]-JY)<JR+80 and not (n.startswith('rocher') and bs[int(round(R_-q[1])),int(round(q[0]+R_))]): C['inst'].setdefault(n,[]).append(q)
for b in C['bat']:
    x,y=T(b['x'],b['y']);r=math.degrees(float(tour(b['x'],b['y'])));b['z']=rd(b['z']+sol(x,y)[0]-solv(b['x'],b['y'])[0]);b['x'],b['y']=rd(x),rd(y)
    if abs(r)>.05: b['tour']=rd((b['tour']+r)%360,2)
for l in C['lacs']: l['contour']=[xy(q,2) for q in l['contour']]
C['riviere']=[[*xy(q,2),q[2]] for q in C['riviere']]
for n in C['details31']:
    L=C['details31'][n]
    if n.startswith('mo_') and L: k=dans_lieu(*np.array([q[:2] for q in L]).T);L=[q if a else [*q[:2],-500.,*q[3:]] for q,a in zip(L,k)]     # la place dans la liste compte (liens) : enterre, pas efface
    C['details31'][n]=bord(C['details31'][n],lot(L),n)
C['details31_liens']=[[*q[:3],xyz(q[3],1),xyz(q[4],1)] for q in C['details31_liens']];dit('ote',dict(ot),'pousses au bord',len(pousse),collections.Counter(pousse).most_common(8))
v=C['vie']
for c in('fumees','vapeurs'): v[c]=[xyz(q,2)+list(q[3:]) for q in v[c]]
for o in v['oiseaux']: o['p']=[xy(q,2) for q in o['p']];o['x'],o['y']=xy((o['x'],o['y']),2)
v['drapeaux']=[xyz(q,2)+list(q[3:]) for q in v['drapeaux']];v['linge']=[xy(q[:2],2)+xy(q[2:4],2)+list(q[4:]) for q in v['linge']];v['lampes']=[(lambda a:a+[rd(q[3]+a[2]-q[2],2)]+list(q[4:]))(xyz(q,2)) for q in v['lampes'] if dans_lieu(q[0],q[1])];v['feux']=[xy(q)+list(q[2:]) for q in v['feux'] if dans_lieu(q[0],q[1])];v['phares']=[xyz(q,2)+list(q[3:]) for q in v['phares']];v['sons']={k:[xyz(q,2)+list(q[3:]) for q in L] for k,L in v['sons'].items()}
# panneaux de nom : a chaque entree de ville, au bord de la route neuve ; un stop la ou une petite route rejoint une grande
PN=[];vus_p=set();PO=js(V+'portes.json');nr={w['nom']:w for w in RN['W']}
for w in RN['W']:
    if w['rail'] or w['genre']=='chemin' or w['nom']=='passage': continue
    p=np.array(w['P'])*[1,-1]
    for bout in(0,1):
        q=p if bout==0 else p[::-1];d,k,i=min(((float(e.min()),i,int(e.argmin())) for i,a in enumerate(PO) for e in[np.hypot(a['x']-q[:70,0],a['y']-q[:70,1])]))
        if d>5 or i>55 and bout or len(q)<14 or PO[k]['i'] in vus_p: continue
        vus_p.add(PO[k]['i']);i=min(max(i+3,8),len(q)-4);u=q[min(i+2,len(q)-1)]-q[i-2];u/=np.hypot(*u);m=np.array([-u[1],u[0]]);a=q[i]+m*(w['l']/2+1.5);PN.append([PO[k]['lieu'],rd(a[0]),rd(a[1]),rd(sol(*a)[0]),rd((math.degrees(math.atan2(u[1],u[0]))+90)%360,1)])
gr={'n':collections.Counter(a[0] for a in PN)};G['panneaux']=C['panneaux']=PN;dit('panneaux de ville',len(PN),dict(gr['n']))
ST=[]
for w in RN['W'][1:]:
    if w['genre']=='chemin' or w['l']>6.6: continue
    p=np.array(w['P'])*[1,-1]
    for q in(p,p[::-1]):
        for x in RN['W'][1:]:
            if x is w or x['l']<=w['l']-.1 and x['nom'][0]=='p': continue
            a=np.array(x['P'])*[1,-1];d=np.hypot(*(a-q[0]).T).min()
            if d<1.6 and len(q)>16:
                i=int(x['l']/2+2.2);u=q[0]-q[i+2];u/=np.hypot(*u);m=np.array([u[1],-u[0]]);s_=q[i]+m*(w['l']/2+1.1);ST.append([rd(s_[0]),rd(s_[1]),rd(sol(*s_)[0]),u]);break
old=js(A+'pret/m2_carte.json')['inst'].get('mo_stop') or []
if old:        # le cap d'un stop : releve sur les anciens (face au conducteur)
    c=collections.Counter()
    for q in old:
        d,k=TV.query(q[:2]);t=VX[min(k+1,len(VX)-1)]-VX[max(k-1,0)];s0=np.array(q[:2])-VX[k];e=t if t[0]*s0[1]-t[1]*s0[0]<0 else -t;c[round(((q[3]-math.degrees(math.atan2(e[1],e[0])))%360)/15)*15%360]+=1
    dc=c.most_common(1)[0][0];print('cap des stops',c.most_common(4))
    for x,y,z_,u in ST: C['inst']['mo_stop'].append([x,y,z_,rd((math.degrees(math.atan2(u[1],u[0]))+dc)%360,1),*old[0][4:]])
dit('stops',len(ST))
# ------------------------------------------------ 4. le jeu
cof=lambda L:[[*xyz(q),rd((q[3]+math.degrees(float(tour(q[0],q[1]))))%360,1),*q[4:]] for q in L];voie=[[rd(a,2),rd(-b,2),h] for (a,b),h in zip(RAIL['P'],RAIL['h'])]
def filet(B):
    M=np.array([q[:3] for q in B['points']]);x,y=T(M[:,0],M[:,1]);h=solv(M[:,0],M[:,1]);li=dans_lieu(M[:,0],M[:,1]);z=M[:,2]+sol(x,y)-h;d0,k0=TV.query(M[:,:2]);pont=(~li)&(np.abs(M[:,2]-h)>1.1);ea=z_eau(x,y)>sol(x,y)+.35;ko=pont|((~li)&ea);P_=[[rd(a,1),rd(b,1),rd(c if l else s_,1),*q[3:]] for a,b,c,q,l,s_ in zip(x,y,z,B['points'],li,sol(x,y)+.05)];nv=np.full(len(M),-1);nv[~ko]=np.arange((~ko).sum());P_=[p for p,k in zip(P_,ko) if not k];Q_=np.array([p[:3] for p in P_]);L_=[]
    for a,b in B['liens']:
        a,b=int(nv[a]),int(nv[b])
        if a<0 or b<0: continue
        L_.append((a,b))
    # un lien ne traverse ni l'eau ni une falaise (hors des lieux)
    Lk=np.array(L_);a,b=Q_[Lk[:,0]],Q_[Lk[:,1]];lg=np.hypot(*(a-b)[:,:2].T);mi=(a+b)/2;ho=~bs[np.clip(np.round(R_-mi[:,1]).astype(int),0,N-1),np.clip(np.round(mi[:,0]+R_).astype(int),0,N-1)];mal=np.zeros(len(Lk),bool)
    for t in np.linspace(.1,.9,9): m=a+(b-a)*t;s_=sol(m[:,0],m[:,1]);mal|=(z_eau(m[:,0],m[:,1])>s_+.6)|(np.abs(s_-m[:,2])>2.6)
    mal=(mal&ho)|(lg>34);Lk=Lk[~mal];tk=cKDTree(Q_[:,:2]);neuf=[];Ln=[]
    for w in W:
        if w['rail'] or w['nom'] not in nr: continue
        p=np.array(w['P'])*[1,-1];hh=np.array(w['h']);av=None;pas=max(1,int(round(9/w['ds'])))
        for i in list(range(0,len(p),pas))+[len(p)-1]:
            if math.hypot(p[i][0]-JX,p[i][1]-JY)>JR-12: av=None;continue
            j=len(P_)+len(neuf);neuf.append([rd(p[i][0],1),rd(p[i][1],1),rd(hh[i]+.05,1),*([0]*0),2]);
            if av is not None: Ln.append((av,j))
            av=j
            for k in tk.query_ball_point(p[i],15):
                e=math.hypot(*(Q_[k][:2]-p[i]));
                if abs(Q_[k][2]-hh[i])<.75*e+.5 and w['f'][i]=='0': Ln.append((k,j))
    NV=np.array([q[:3] for q in neuf]);tn=cKDTree(NV[:,:2])
    for i,j in tn.query_pairs(9):
        if abs(NV[i][2]-NV[j][2])<2: Ln.append((len(P_)+i,len(P_)+j))
    B['points']=P_+neuf;tout={(min(a,b),max(a,b)) for a,b in [tuple(map(int,q)) for q in Lk]+Ln if a!=b};B['liens']=[list(q) for q in sorted(tout)]
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    E=np.array(B['liens']);n=len(B['points']);c,l=connected_components(coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(n,n)));t=np.bincount(l);dit('filet des bots',len(M),'->',n,'points ; otes',int(ko.sum()),'liens otes',int(mal.sum()),'; d un seul tenant',round(t.max()/n*100,1),'%, morceaux',c)
EAU=z['eau'];z_eau=lambda x,y:np.where(bi(EAU,x,y)>.01,map_coordinates(EAU,[np.round(R_-np.asarray(y)),np.round(np.asarray(x)+R_)],order=0),np.where(sol(x,y)<0,0.,-1e9))
def jeu(o,un):
    ch=lambda c,f:c in o and o.__setitem__(c,[f(q) for q in o[c]])
    if 'panneaux' in o and un:pass
    if 'coffres' in o:o['coffres']=cof(o['coffres'])
    r=o['rail'];r['voie']=voie;r['tunnels']=[];r['passages']=[[rd(c['x'],2),rd(-c['z'],2)] for c in CR if c.get('passage')]
    for g_ in r['gares']:
        x,y=T(g_['x'],g_['y']);k=TR.query((float(x),float(y)))[1];q=voie[k];g_['x'],g_['y']=(rd(x,1),rd(y,1)) if math.hypot(q[0]-x,q[1]-y)<4 else (rd(q[0],1),rd(q[1],1))
    def veh(q):
        a=np.array(T(q[1],q[2]),float);d,k=TA.query(a);dr=TR.query(a)[0]
        if dr<5.5: v_=a-np.array(voie[TR.query(a)[1]][:2]);a=np.array(voie[TR.query(a)[1]][:2])+v_/(np.hypot(*v_)+1e-6)*7
        return[q[0],rd(a[0],2),rd(a[1],2),*q[3:]]
    ch('vehicules',veh);ch('quads',lambda q:veh(['']+list(q))[1:]);ch('helis',lambda q:xy(q,1)+list(q[2:]));ch('mouettes',lambda q:xy(q,0))
    ch('shops',lambda q:xyz(q)+list(q[3:]));ch('noms',lambda q:[q[0],*xy(q[1:3],1)]);ch('or27',lambda q:[q[0],*xy(q[1:3],1)]);ch('departs',lambda q:xyz(q,2)+list(q[3:]));ch('snipers',lambda q:xyz(q,2)+list(q[3:]))
    for t in o['tyroliennes']:
        a,b=xyz(t['de'],2),xyz(t['a'],2);t['de'],t['a']=a,b
        if 'sol_de' in t: t['sol_de']=rd(sol(*a[:2])[0],2);t['sol_a']=rd(sol(*b[:2])[0],2);t['de'][2]=rd(max(a[2],t['sol_de']+3.6),2)
        for e in range(24):      # jamais a moins de 2 m du sol
            s=np.linspace(.08,.92,60);x=a[0]+(b[0]-a[0])*s;y=a[1]+(b[1]-a[1])*s;z_=a[2]+(b[2]-a[2])*s;m=float((z_-sol(x,y)).min())
            if m>=2 or e==23: break
            a[2]=rd(a[2]+.25,2);b[2]=rd(b[2]+.1,2)
        t['long']=rd(math.dist(a,b),1)
        if m<2 and un: print('   TYROLIENNE BASSE',t['n'],round(m,1))
    z_=o['zone'];z_['bord']=[xy(q,1) for q in z_['bord']]
    for c in('jeu','depart'):
        if c in z_: z_[c]=dict(z_[c],x=float(JX),y=float(JY),rayon=JR)
    if 'avion' in o:o['avion'].update(centre=[float(JX),float(JY)],rayon=JR+90)
    for c in('quartiers','petits'):
        for q in o[c]: q['centre']=xyz(q['centre'],1) if len(q['centre'])>2 else xy(q['centre'],1);q['contour']=[xy(a,1) for a in q['contour']]
    o['routes']=[[[rd(a,2),rd(-b,2),rd(h)] for (a,b),h in zip(w['P'],w['h'])] for w in W if not w['rail']];o['ponts']=[[c=='1' for c in w['f']] for w in W if not w['rail']]
jeu(G,1);filet(G['bots']);C['coffres']=G['coffres'];b=G['bots'];jeu(PL,0);PL['bots']=b
if 'shop_etal' in PL['inst']: PL['inst']['shop_etal']=[xyz(q)+list(q[3:]) for q in PL['inst']['shop_etal']]
ecris(P+'m2_carte.json',C);ecris(P+'m2_jeu.json',G);ecris(D+'m2_placements.json',PL);dit('donnees ecrites')
# ------------------------------------------------ 6. le dessin de la carte : le paysage glisse, les vieilles routes s'effacent, les neuves se dessinent
SX,SY,_=TS.inverse();li_=2560-SY.T[::-1];co_=SX.T[::-1]
for a,b in((A+'pret/m2_mini.webp',P+'m2_mini.webp'),(A+'data/m2_plan.webp',D+'m2_plan.webp')):
    if not os.path.exists(a): continue
    im=np.asarray(Image.open(a).convert('RGB'),'f4');w=im.shape[0];q=(w-1)/(N-1);I0=Image.new('L',(w,w));d=ImageDraw.Draw(I0);p=lambda x,y:((x+R_)*q,(R_-y)*q)
    for v_ in RS0['W']: d.line([p(x,-y) for x,y in v_['P']],fill=255,width=11 if v_['nom']=='autoroute' else 9,joint='curve')
    m=(np.asarray(I0)>0)&~(np.asarray(Image.fromarray(blo.astype('u1')*255).resize((w,w)))>100);bon=~m;i=edt(m,return_distances=False,return_indices=True);yy,xx=np.mgrid[:w,:w];r2=np.random.default_rng(5);a2=np.clip(2*i[0]-yy+r2.integers(-2,3,(w,w)),0,w-1);b2=np.clip(2*i[1]-xx+r2.integers(-2,3,(w,w)),0,w-1);ok=bon[a2,b2];a2,b2=np.where(ok,a2,i[0]),np.where(ok,b2,i[1]);im2=np.where(m[...,None],im[a2,b2],im)
    s=np.linspace(0,N-1,w);I,Jj=np.meshgrid(s,s,indexing='ij');l2=map_coordinates(li_,[I,Jj],order=1)*q;c2=map_coordinates(co_,[I,Jj],order=1)*q;o=np.stack([map_coordinates(im2[...,c],[l2,c2],order=1) for c in range(3)],-1);bb=np.asarray(Image.fromarray(bs.astype('u1')*255).resize((w,w)),'f4')/255
    fl_=np.stack([gaussian_filter(o[...,c],1.1) for c in range(3)],-1);o=o*bb[...,None]+fl_*(1-bb[...,None]);e=4;I=Image.fromarray(o.clip(0,255).astype('u1')).resize((w*e,w*e),Image.LANCZOS);d=ImageDraw.Draw(I);p=lambda x,y:((x+R_)*q*e,(R_-y)*q*e)
    rp=[p(x,-y) for x,y in RN['W'][0]['P']];d.line(rp,fill=(92,66,48),width=int(3.2*e));k=0
    for i in range(0,len(rp)-8,12): d.line(rp[i:i+7],fill=(236,226,200),width=int(1.7*e))
    ordre=sorted(RN['W'][1:],key=lambda v_:v_['l'])
    for coul,g_ in((1,1.5),(0,0)):
        for v_ in ordre:
            l_=(3.4 if v_['l']>9 else 2.7 if v_['l']>6 else 2.3 if v_['genre']!='chemin' else 1.6)+g_;c=(74,70,52) if coul else (250,205,96) if v_['l']>9 else (250,246,222) if v_['genre']!='chemin' else (228,214,170);pp=[p(x,-y) for x,y in v_['P']];d.line(pp,fill=c,width=int(l_*e),joint='curve')
            for x,y in(pp[0],pp[-1]): d.ellipse((x-l_*e/2,y-l_*e/2,x+l_*e/2,y+l_*e/2),fill=c)
    I.resize((w,w),Image.LANCZOS).save(b,quality=93,method=6);dit('dessin',w)
