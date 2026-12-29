"""brancher.py <pret> <data> : pose les deux tours neuves et leur parvis sur une map DEJA posee (apres voies/pose_neuf.py, avant l'empaquetage data/p). Relancable, ne touche ni au terrain ni a la mini-carte.
Demande donnees/{coffres_gt,bots_gt}.json et marche_gt.npz (faits par verifie_gt.py). Aucun rang ne change : on deplace au meme rang, on ajoute a la fin."""
import sys,os,json,math,gzip,shutil,re,glob,types,itertools,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';E=D+'../../';sys.path.insert(0,D+'donnees')
import plan_gt as PL
from PIL import Image
P,A=[a.rstrip('/')+'/' for a in sys.argv[1:3]];NOM='LES GÉANTES';js=lambda f:json.load(open(f,encoding='utf8'))
def net(f): os.path.islink(f) and os.remove(f);return f          # jamais ecrire a travers un lien
def ec(f,o): json.dump(o,open(net(f),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,Q,T=js(P+'m2_carte.json'),js(P+'m2_jeu.json'),js(P+'m2_paquets.json'),js(A+'m2_placements.json')
s=C['inst']['entrepot_gt_sol'][0];PL.O=tuple(s[:2]);ZL=s[2];assert abs(s[3]-PL.TOUR)<.1,'le lieu a tourne'
for n,b in PL.BAT.items(): assert math.dist(PL.W(b['u'],b['v']),C['inst']['entrepot_gt_'+n][0][:2])<.5,n
wo=lambda u,v:[round(k,3) for k in PL.W(u,v)];tour=lambda u,v,m=0:next((n for n,b in PL.BAT.items() if abs(u-b['u'])<7.5+m and abs(v-b['v'])<9+m),None)
# 1. objets
nb=[0,0]
def bouge(n,vieux,q,e=1):
    assert n in Q or n.startswith('arbre'),n
    N=[*wo(*q[:2]),round(q[2]+ZL,3),round((q[3]+PL.TOUR)%360,2)]
    for I in(C['inst'],T['inst']):
        l=I.setdefault(n,[]);o=next((o for p in(q,vieux) if p for o in l if o[2]>-100 and math.dist(PL.L(*o[:2]),p[:2])<.7),None);nb[o is None]+=1
        if o: o[:4]=N
        else: l.append(N+[e,0])
for n,v,q in PL.DEPLACES: bouge(n,v,q)
for n,*q in PL.NEUFS: bouge(n,None,q)
for i,(u,v,k) in enumerate(PL.ARBRES_P): bouge(PL.ARBRE[k],None,(u,v,.0,(i*67)%360),.8)
for n,*q in PL.DEHORS:
    x,y=wo(*q[:2])
    if n=='cm_lampe' and not any(math.dist(l[:2],(x,y))<.5 for l in C['vie']['lampes']): C['vie']['lampes'].append([round(x,2),round(y,2),round(ZL+q[2]+3.77,2),round(ZL+q[2],2)])
# 2. coffres a la main : par tour, 2 sur le toit, 2 au dernier etage, 1 a mi-hauteur, 1 en bas
cf=js(D+'donnees/coffres_gt.json');CA=[];MI=[]
for n_,v_ in cf.items():
    b=PL.BAT[n_[12:]];L_=[(b['u']+v_[i]/100,b['v']+v_[i+1]/100,v_[i+2]/100,v_[i+3]) for i in range(1,len(v_),4)];zt=PL.Z(PL.NA if 'ainee' in n_ else PL.NC);nv=lambda a,c:[q for q in L_ if a<=q[2]<=c]
    loin=lambda l:list(max(itertools.combinations(l,2),key=lambda c:math.dist(c[0][:2],c[1][:2]))) if len(l)>1 else l
    k=loin(nv(zt-.6,zt+1))+loin(nv(zt-6,zt-.7))+nv(15,zt-12)[:1]+nv(-3,3)[:1];k+=[q for q in L_ if q not in k][:6-len(k)];MI+=k;CA+=[q for q in L_ if q not in k];print(n_[12:],'coffres a',[round(q[2],1) for q in k])
de=lambda q:round((PL.TOUR+90*q[3])%360)
for K in(C,G):
    l=K['coffres'];I=[i for i,q in enumerate(l) if q[4]==NOM];M_=[[*wo(*q[:2]),round(q[2]+ZL,3),de(q),NOM] for q in MI]
    for i,q in zip(I,M_): l[i]=q
    l+=M_[len(I):];K['coffres']=[q for i,q in enumerate(l) if i not in I[len(M_):]]
ra=lambda q:round(math.radians(de(q)+180)%(2*math.pi),2);T['coffres_fixes']=[q for q in T.get('coffres_fixes',[]) if not tour(*PL.L(*q[:2]),.3)]+[[*(round(k,2) for k in wo(*q[:2])),round(q[2]-.02+ZL,2),ra(q),2 if q[2]+ZL>55 else 1] for q in MI]
# 3. butin et coffres semes : ce qui n'est plus sur un sol va au plus proche endroit ou l'on tient debout (le haut monte avec le toit)
z=np.load(D+'donnees/marche_gt.npz');M,g2=z['M'].astype(float),z['g2'];U0,V0,Z0,EC=[float(z[k]) for k in('U0','V0','Z0','E')];MT=np.array([tour(u,v,-.3) or '' for u,v,_ in M]);SOLS=np.array([PL.DK,PL.HP]+[PL.Z(k) for k in range(22)]);pris=[];bn=[0,0,0]
def vz(h): k=abs(SOLS-(h-.12)).argmin();return float(SOLS[k]) if abs(SOLS[k]-h+.12)<.2 else h-.12
for lieu in T['butin_m'].values():
    for c in('coffres','butin'):
        for q in lieu.get(c,[]):
            u,v=PL.L(*q[:2]);h=q[2]-ZL;t=tour(u,v)
            if not t and not(-14<u<33 and abs(v)<15 or 8<u<33 and abs(v)<33) or h<-3: continue
            ok=(np.hypot(M[:,0]-u,M[:,1]-v)<.5)&(abs(M[:,2]-h-.12)<.45);ok=ok.any() if c=='butin' or not t else any(math.dist(k[:3],(u,v,h))<.3 for k in CA)
            if ok: bn[0]+=1;continue
            e=round((h-.06)/PL.H);hz=h+(5*PL.H if t=='ainee' and e>=15 else 7*PL.H if t=='cadette' and e>=12 else 0)
            if t and c=='coffres' and CA: k=min((k for k in CA),key=lambda k:3*abs(k[2]-hz)+math.dist(k[:2],(u,v))+(99 if tour(*k[:2])!=t else 0));CA.remove(k);pris.append(k[:3]);q[:4]=[*(round(j,2) for j in wo(*k[:2])),round(k[2]-.02+ZL,2),ra(k)];bn[1]+=1;continue
            m=np.nonzero(MT==(t or ''))[0];o=3*abs(M[m,2]-hz)+np.hypot(M[m,0]-u,M[m,1]-v)
            for p in pris: o+=9*((np.hypot(M[m,0]-p[0],M[m,1]-p[1])<1.2)&(abs(M[m,2]-p[2])<1))
            if not t: o+=99*(M[m,2]>2)
            p=M[m[o.argmin()]];pris.append(tuple(p));q[:3]=[*(round(j,2) for j in wo(*p[:2])),round(vz(p[2])+ZL,2)];bn[2]+=1
# 4. points de bots : ceux du lieu sont refaits, cousus a ceux d'autour
B=js(D+'donnees/bots_gt.json');chez=lambda u,v:bool(tour(u,v,.6)) or -14<u<33 and abs(v)<15 or 8<u<33 and abs(v)<33
def libre(a,b):
    n=max(4,int(math.dist(a,b)/.25));av=None
    for i in range(n+1):
        i_,j_=int((a[0]+(b[0]-a[0])*i/n-U0)/EC),int((a[1]+(b[1]-a[1])*i/n-V0)/EC)
        if not(0<=i_<g2.shape[0] and 0<=j_<g2.shape[1]) or g2[i_,j_]<0 or av is not None and abs(int(g2[i_,j_])-av)>2: return False
        av=int(g2[i_,j_])
    return True
def bots(bo):
    def reste(p,li,f): k=[i for i,q in enumerate(p) if f(q)];r={i:j for j,i in enumerate(k)};return [p[i] for i in k],[[r[a],r[b]] for a,b in li if a in r and b in r]
    p,li=reste(bo['points'],bo['liens'],lambda q:not chez(*PL.L(*q[:2])));X,lx=reste(B['points'],B['liens'],lambda q:chez(q[0],q[1]));n0=len(p);co=0;V=[(i,PL.L(*q[:2])) for i,q in enumerate(p) if math.dist(q[:2],PL.W(12,0))<70]
    for j,q in enumerate(X):
        if q[2]>1.5 or tour(q[0],q[1]): continue
        for i in sorted((math.dist(a,q[:2]),i) for i,a in V)[:6]:
            if i[0]<18 and libre(PL.L(*p[i[1]][:2]),q[:2]): li.append([i[1],n0+j]);co+=1
    bo['points']=p+[[*(round(k,1) for k in PL.W(*q[:2])),round(vz(q[2])+ZL,1),2] for q in X];bo['liens']=li+[[a+n0,b+n0] for a,b in lx];return len(X),co
bb=bots(G['bots']);bots(T['bots'])
# 5. tyroliennes
q_=lambda p:[*(round(v,2) for v in PL.W(*p[:2])),round(p[2]+ZL,2)]
for K in(G,T):
    for n,a,b in PL.TYRO: t=[t for t in K['tyroliennes'] if t['n']==n];assert len(t)==1,n;t[0].update(de=q_(a),a=q_(b),long=round(math.dist(a,b),1))
# 6. modeles, images, listes
NO=['entrepot_gt_'+n for n in('ainee','cadette','sol')];im=set()
for n in NO:
    for x in('.json','.bin'): shutil.copyfile(D+'pret/'+n+x,net(P+n+x))
    j=js(D+'pret/'+n+'.json');im|={j['mats'][p['m']].get(c) for a in j['assets'].values() for L_ in a['parts'].values() for p in L_ for c in('couleur','relief','rugosite_metal')}-{None};Q[n]=[n]
MQ=[]
for f in sorted(im):
    o=D+'pret/'+f if f.startswith('gt_') else None if os.path.exists(P+f) else next(iter(glob.glob(E+'*/pret/'+f)),0);o==0 and MQ.append(f);o and shutil.copyfile(o,net(P+f))
if os.path.exists(A+'fichiers.json'): F=js(A+'fichiers.json');la={q[0] for q in F};ec(A+'fichiers.json',[[f,os.path.abspath(P+f),os.path.getsize(P+f)] if f in im and f.startswith('gt_') else [f,*r] for f,*r in F]+[[f,os.path.abspath(P+f),os.path.getsize(P+f)] for f in sorted(im-la) if os.path.exists(P+f)])
if os.path.exists(A+'m2_lieux.json'): ml=js(A+'m2_lieux.json');ml['coffres'].update(cf);ec(A+'m2_lieux.json',ml)
# 7. formes de loin : le morceau de donnees/pose.py, tel quel
S_=open(D+'donnees/pose.py',encoding='utf8').read();S_=S_[S_.index("LJ=js('m2_loin.json')"):S_.index('# le nom, le petit lieu')];net(P+'gt_loin_marque.json');g=dict(js=lambda n:js(P+n),PR=P,D=D,np=np,Image=Image,json=json,gzip=gzip,re=re,os=os,LB=types.SimpleNamespace(BATS=[[n] for n in NO]),trouve=lambda n:next((f for f in(D+'pret/'+n,P+n) if os.path.exists(f)),None));exec(S_,g)
open(net(P+'m2_loin.bin.gz'),'wb').write(gzip.compress(bytes(g['BL']),6));ec(P+'m2_loin.json',g['LJ'])
ec(P+'m2_carte.json',C);ec(P+'m2_jeu.json',G);ec(P+'m2_paquets.json',Q);ec(A+'m2_placements.json',T)
print(NOM,'branche : objets deplaces/ajoutes (carte + placements)',nb,'| coffres',len(MI),'| semes gardes/coffres/butin deplaces',bn,'| bots',bb[0],'points,',bb[1],'raccords | images',len(im),'| loin',len(g['BL'])//1024,'Ko')
