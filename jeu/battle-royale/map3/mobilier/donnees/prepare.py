"""prepare.py <pret> : ce qui se calcule une fois : murs aveugles pour les affiches (murs.json), poteaux electriques et fils (fils.json), poteaux de direction et STOP de la campagne (poteaux.json, campagne.json). Avant fab_mo.py."""
import sys;from commun_mo import *;import bpy;from mathutils.bvhtree import BVHTree;import textes_mo as TX
from scipy.spatial import cKDTree;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import dijkstra
E=Etat(sys.argv[1]);D=Q+'mobilier/donnees/';ec=lambda n,o:json.dump(o,open(D+n,'w'),ensure_ascii=False,indent=0)
L=E.lieu('VERTIGE',122);AX=plan('rue29','plan_vt');print('VERTIGE sol %.0f m2, rue %.0f, place %.0f, passages %d, murs %d, portes %d, objets %d, carrefours %d'%(L.sol.area,L.rue.area,L.place.area,len(L.passages),len(L.murs),len(L.portes),len(L.obs),len(carrefours(AX))))
# ---- affiches : le mur est plat, plein, sur 1,4 x 2 m
import plan_vt as PV
O=[]
for n,x,y,z,a in L.bat:
    k=n.replace('entrepot_vt_','')
    if k not in PV.BAT: continue
    f=E.asset(n)[0];j=json.load(open(f));b=open(f[:-5]+'.bin','rb').read();T=[];K=[]
    for p in j['assets'][n]['parts']['near']: v=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);i=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int);T.append(v[i].reshape(-1,3,3));K+=[p['m']]*(len(i)//3)
    T=np.concatenate(T);h=BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist(),all_triangles=True);P=PV.BAT[k]['P'];ct=np.mean(P,0);g=math.radians(a);W=lambda u,v:(x+u*math.cos(g)-v*math.sin(g),y+u*math.sin(g)+v*math.cos(g))
    for p,q in zip(P,P[1:]+P[:1]):
        p,q=np.array(p,float),np.array(q,float);l=np.hypot(*(q-p))
        if l<2.4: continue
        e=(q-p)/l;m=np.array([e[1],-e[0]]);m=m if m@((p+q)/2-ct)>0 else -m
        for s in np.arange(1.,l-.9,.5):
            c=p+e*s;w=W(*(c+m*1.6));sol=haut(E,L,*w)-z;ds=[];mt=set()
            for dz in np.arange(1.0,3.3,.36):
                for ds_ in(-.7,-.35,0,.35,.7):
                    o=c+e*ds_+m*1.6;r=h.ray_cast((o[0],o[1],sol+dz),(-m[0],-m[1],0),3.)
                    if r[0] is None: ds.append(9.);continue
                    ds.append(r[3]);mt.add(K[r[2]])
            if max(ds)-min(ds)>.045 or any(re.search('verre|vitr|porte|store|enseigne|affich',v) for v in mt): continue
            t=c+m*(1.6-min(ds)+.012);w2=W(*(c+m*3.));dr=L.rue.distance(sh.Point(w2))
            if not (L.sol.contains(sh.Point(w)) or L.rue.contains(sh.Point(w))) or dr>14 or dmin(L.to,sh.Point(w))<.5: continue
            O.append(dict(bat=n,u=round(float(t[0]),3),v=round(float(t[1]),3),z=round(float(sol+2.12),3),a=round(face(m),2),w=w,s=dr-(4 if L.place.distance(sh.Point(w))<8 else 0)))
O.sort(key=lambda q:q['s']);G=[]
for q in O:
    if len(G)<8 and all(math.dist(q['w'],r['w'])>19 for r in G): G.append(q)
ec('murs.json',G);print('murs aveugles',len(O),'places possibles, gardees',[(q['bat'][12:],round(q['s'],1)) for q in G])
# ---- poteaux electriques : rues secondaires (tanneurs, marche)
KB=bords(L);PO=[];SP=[]
for ia,cote in((5,1),(5,-1),(6,1),(6,-1)):
    if ia>=len(AX) or any(q['ia']==ia for q in PO): continue
    ax,w=AX[ia];ch=[]
    for s0 in np.arange(6,ax.length-3,1.):
        if ch and s0-ch[-1][0]<26: continue
        c=ax.interpolate(s0);d=ax.interpolate(min(ax.length,s0+.5));t=np.array([d.x-c.x,d.y-c.y]);t/=np.hypot(*t)+1e-9;n=np.array([-t[1],t[0]])*cote;k=KB[(np.hypot(KB[:,0]-c.x-n[0]*w,KB[:,1]-c.y-n[1]*w)<1.6)&(KB[:,2:]@n>.8)]
        for q in k[:2]:
            X=q[:2]+q[2:]*.42
            if libre(E,L,rect(*X,0,.3,.3),mur=.9) and all(math.dist(X,(f[1],f[2]))>5 for f in L.fixe if LAMPE.search(f[0])): ch.append((s0,X,face(-q[2:])));break
    if len(ch)<2: continue
    b=len(PO);PO+=[dict(ia=ia,x=round(float(X[0]),3),y=round(float(X[1]),3),a=round(a,1),z=round(haut(E,L,*X),3)) for _,X,a in ch]
    for i in range(b,len(PO)-1):
        g=sh.LineString([(PO[i]['x'],PO[i]['y']),(PO[i+1]['x'],PO[i+1]['y'])])
        if g.length<34 and dmin(L.tm,g)>.35: SP.append((i,i+1))
ec('fils.json',dict(poteaux=PO,fils=SP));print('poteaux',len(PO),[q['ia'] for q in PO],'fils',len(SP))
# ---- campagne
RT=[np.array(r,float)[:,:3] for r in E.G['routes'] if len(r)>5];X=np.concatenate([r[:,:2] for r in RT]);ri=np.concatenate([np.full(len(r),i) for i,r in enumerate(RT)]);deb=np.cumsum([0]+[len(r) for r in RT]);kd=cKDTree(X);A,B_,W_=[],[],[]
for i,r in enumerate(RT): k=np.arange(deb[i],deb[i+1]-1);A+=list(k);B_+=list(k+1);W_+=list(np.hypot(*(X[k+1]-X[k]).T)+.01)
for a,b in kd.query_pairs(6.): 
    if ri[a]!=ri[b]: A.append(a);B_.append(b);W_.append(np.hypot(*(X[a]-X[b]))+.01)
g=coo_matrix((W_,(A,B_)),shape=(len(X),len(X))).tocsr();LI=[(i,n,E.noms[n]) for i,n in enumerate(TX.LIEUX) if n in E.noms];DI={}
for i,n,c in LI: d,k=kd.query(c,k=1);DI[i]=dijkstra(g,directed=False,indices=int(k))+d
J=[]
for i,r in enumerate(RT):
    for k in(deb[i],deb[i+1]-1):
        if any(ri[q]!=i for q in kd.query_ball_point(X[k],6.)) and all(math.dist(X[k],q)>14 for q in J): J.append(tuple(X[k]))
ch=E.tri(lambda f:f['n'].startswith('chaussee'));tc=sh.STRtree(sh.polygons(sh.linearrings(np.concatenate([ch[...,:2],ch[:,:1,:2]],1))));arb=[o[:2] for n,q in E.C['inst'].items() if not n.startswith(('fleur','herbe','touffe')) for o in q];ka=cKDTree(np.array(arb));bati=[(b['x'],b['y']) for b in E.C['bat']];GR=set(TX.LIEUX[:15]);PT=[];CA=[];nst=0
def bord(p,u,d0,marge,mx=11.):
    """first dry spot beside the road, going along u"""
    for d in np.arange(d0,mx,.25):
        q=np.array(p)+u*d
        if dmin(tc,sh.Point(q))>marge: return q if ka.query(q)[0]>1.1 else None
for x,y in J:
    if math.hypot(x-120,y-50)>965: continue
    dl=min((math.dist((x,y),c)-(128 if n in GR else 70),n) for _,n,c in LI)
    if dl[0]<0 or min((math.dist((x,y),b) for b in bati),default=99)<30: continue
    br=[]
    for q in kd.query_ball_point((x,y),9.):
        i=ri[q]
        for s in(-1,1):
            e=q+s*7
            if deb[i]<=e<deb[i+1] and deb[i]<=q+s*12<deb[i+1]:
                u=X[e]-np.array([x,y]);l=np.hypot(*u)
                if l<8: continue
                u/=l
                if all(u@b[0]<.92 for b in br): br.append((u,int(e)))
    if len(br)<3: continue
    M=[]
    for i,n,c in LI:
        d=[DI[i][e]+13 for _,e in br];k=int(np.argmin(d))
        if np.isfinite(d[k]) and 60<d[k]<2040: M.append((d[k],i,k))
    M.sort();pris={};SEL=[]
    for d,i,k in M:
        if pris.get(k,0)<(1 if len(SEL)<len(br) else 2) and len(SEL)<4: SEL.append((d,i,k));pris[k]=pris.get(k,0)+1
    an=sorted((math.atan2(u[1],u[0]),k) for k,(u,_) in enumerate(br));ga=sorted(((an[(k+1)%len(an)][0]-an[k][0])%(2*math.pi),an[k][0]) for k in range(len(an)))[::-1]
    if len(SEL)>=2 and all(math.dist((x,y),(p['x'],p['y']))>140 for p in PT):
        for w,a0 in ga:
            u=np.array([math.cos(a0+w/2),math.sin(a0+w/2)]);q=bord((x,y),u,3.,1.1)
            if q is not None: PT.append(dict(nom='mo_dir_%02d'%len(PT),x=round(float(q[0]),2),y=round(float(q[1]),2),L=[[i,int(min(19,max(0,round(d/100)-1))),round(math.degrees(math.atan2(br[k][0][1],br[k][0][0])),1)] for d,i,k in sorted(SEL)]));break
    if len(br)==3:
        k=min(range(3),key=lambda k:br[(k+1)%3][0]@br[(k+2)%3][0]);u=br[k][0]
        if max(u@br[(k+1)%3][0],u@br[(k+2)%3][0])<.75 and all(math.dist((x,y),c[1:3])>110 for c in CA if c[0]=='mo_stop'):
            p=np.array([x,y])+u*8;q=bord(p,np.array([-u[1],u[0]]),1.5,.7)
            if q is not None: CA.append(['mo_stop',round(float(q[0]),2),round(float(q[1]),2),round(face(u),1)])
# signs for the hospital, before the last two turns
hi=TX.LIEUX.index('SANG-FROID');hx=E.noms['SANG-FROID'];V=[]
for p in sorted(PT,key=lambda p:math.dist((p['x'],p['y']),hx)):
    v=next((l for l in p['L'] if l[0]==hi),None)
    if not v or len(V)>=2: continue
    for l in p['L']:
        u=np.array([math.cos(math.radians(l[2])),math.sin(math.radians(l[2]))]);h_=np.array([math.cos(math.radians(v[2])),math.sin(math.radians(v[2]))]);d=-u;cr=d[0]*h_[1]-d[1]*h_[0]
        if l[0]==hi or d@h_>.8 or abs(cr)<.45: continue
        q=bord(np.array([p['x'],p['y']])+u*26,np.array([-u[1],u[0]]),-8.,.8,12.)
        if q is not None: V.append(['mo_s_hopital' if cr<0 else 'mo_s_hopital_g',round(float(q[0]),2),round(float(q[1]),2),round(face(u),1)]);break
CA+=V;ec('poteaux.json',PT);ec('campagne.json',CA);print('embranchements',len(J),'poteaux de direction',len(PT),'STOP',sum(c[0]=='mo_stop' for c in CA),'hopital',len(V),[[TX.LIEUX[l[0]],(l[1]+1)*100] for l in PT[0]['L']] if PT else '')
