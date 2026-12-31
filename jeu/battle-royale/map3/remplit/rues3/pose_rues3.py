"""pose_rues3.py : def pose(X). Files de lampadaires, carrefours complets, passages pietons equipes, bouches d'incendie, mobilier au bord des rues, grands panneaux ou l'on monte. Outils : ../rues/pose_rues.py ; masques : cuit/ (../rues/cuire_rues.py lance d'ici, a refaire si un batiment ou une voie bouge)."""
import os,sys,json,math,gzip
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.append(ICI+'../rues')
import pose_rues as pr;from pose_rues import *
from scipy.spatial import cKDTree
ICI=pr.ICI=os.path.dirname(os.path.abspath(__file__))+'/'      # ses masques et ses chemins ../ partent de ce dossier
NON=MUR|TOIT|VOIE|OBJ|PORTE|PT|EAU;PAS=25;LAMPES={'ht_lampe':0,'vt_lanterne1':0,'mo_reverbere':90,'mo_globes':90}      # angle a ajouter a la direction de la rue (bras vers +x)
BOURG="CLAIR-ALLÉE PLEIN-PHARE BOTTE-D'OR BONNE-AFFAIRE MARÉE-BASSE PIERRE-FENDUE BOIS-DEBOUT MORTE-LUNE FORT-SILENCE".split();VILLE='VERTIGE GARE-MINUIT CENT-MARCHES SANG-FROID GRAND-FRISSON DERNIER-RANG'.split()      # les autres : industrie
BORD='mo_lettres vt_banc nu_morris mo_corbeille mo_parcmetre nu_rack_velo mo_cabine mo_jardiniere gm_banc mo_journaux nu_armoire_b vt_kiosque mo_corbeille mo_horloge mo_lettres vt_abribus'.split()      # le mobilier d'un trottoir, dans l'ordre ou il revient
# petits ensembles au bord de la rue : (modele, u le long, v depuis le bord, angle ; o = facultatif)
COIN=[[('ca_abribus|vt_abribus',0,1.1,0),('mo_s_bus',-2.7,.2,90),('mo_corbeille',2.6,.6,0),('mo_horloge',3.6,.5,0,o)],[('vt_banc',0,.8,0),('mo_jardiniere',-1.6,.7,0),('mo_jardiniere',1.6,.7,0),('mo_corbeille',2.7,.7,0,o)],[('mo_cabine',0,.6,0),('mo_lettres',1.3,.4,0),('mo_journaux',2.2,.4,0),('mo_journaux',2.9,.4,0,o)],
 [('nu_rack_velo',0,.6,0),('nu_rack_velo',2.7,.6,0),('er_velo',.3,1.5,0,o),('mo_s_p',-1.7,.3,0)],[('nu_morris',0,.9,0),('gm_banc',2.4,.8,0),('mo_corbeille',4.,.7,0,o)],[('nu_armoire_b',0,.5,0),('nu_armoire_b',1.1,.5,0),('rp_incendie',2.4,.3,0),('mo_bois|mo_borne',-1.4,.4,0,o)],[('vt_kiosque',0,1.2,0),('mo_journaux',2.7,.6,0),('mo_lettres',3.5,.6,0,o),('mo_corbeille',-2.7,.6,0,o)]]
ang=lambda v:math.degrees(math.atan2(v[1],v[0]))
def met(X,n,x,y,t,z,pied=False):
    X.met(n,x,y,t,0,1,True,z);p=coins(X,'_pied' if pied else n,x,y,t);X._oc[X._on]=(x,y);X._on+=1;X._op.append(p);X._mis.append((n,p,X.DI[n][1][2]));[s.poly(p,OBJ) for s in X.LI if s.dedans(x,y,1)]
def ok(X,n,x,y,t,v=None,non=NON):
    """hauteur de pose ou None ; v = direction qui s'eloigne de la rue : 1,2 m libres derriere"""
    L=[s for s in X.LI if s.dedans(x,y,4)]
    if math.hypot(x-JX,y-JY)>JR-6: return None
    if not L: a,b=X.DI[n][:2];return X.sol(x,y) if X.libre(x,y,max(b[0]-a[0],b[1]-a[1])/2,.5,.3) and not len(X.BT.query(sh.Point(x,y).buffer(1.2),'intersects')) and not len(X.CH.query(sh.Point(x,y).buffer(max(b[0]-a[0],b[1]-a[1])/2+.2),'intersects')) else None
    for s in L:
        z=s.va(n,x,y,t,non,.08)
        if isinstance(z,str): return None
        if v is not None:
            d=max(abs(a) for a in X.DI[n][0][:2])+.15;q=np.array([(x,y)]).repeat(6,0)+np.asarray(v)*np.linspace(d,d+1.2,6)[:,None]
            if (s.G[s.ij(q)]&(MUR|OBJ)).any(): return None
    return z
def bati(X,x,y,n):
    """le bord d'une vraie rue : un trottoir ici, ou un mur a moins de 20 m en s'eloignant de la chaussee"""
    q=np.array([(x,y)])+np.asarray(n)*np.arange(0,20,.25)[:,None];return any(s.dedans(x,y,4) and ((s.vo[s.ij(q[:9])]==2).any() or (s.G[s.ij(q)]&MUR).any()) for s in X.LI)
def voies(X):
    """par voie : points, sens, distance aux lieux (0 = dedans), au sol"""
    U=sh.unary_union([sh.Polygon(q['contour']).buffer(4) for q in X.PL['quartiers']]);O=[]
    for w in X.W:
        if w['genre'] in('rail','chemin') or w['l']<5 or len(w['P'])<8: continue
        p=np.array(w['P'])*[1,-1];t=np.gradient(p,axis=0);t/=np.hypot(*t.T)[:,None]+1e-9;O.append((w,p,t,sh.distance(U,sh.points(p)),np.array([c=='0' for c in w['f']])))
    return O
def lampadaires(X,V):
    EX=[(q[0],q[1],n) for n in[*LAMPES,'pr_lampe','cm_lampe','gf_lampe','vt_lanterne2','cl_reverbere','gm_lampe','ml_lampe','mo_horloge'] for q in X.C['inst'].get(n,[]) if q[2]>-100];P=[e[:2] for e in EX];tot=[0,0,0,{}]
    Q=[(q['nom'],sh.Polygon(q['contour'])) for q in X.PL['quartiers']]
    for w,p,t,d,f in V:
        va=(d<=60)&f&(np.hypot(*(p-[JX,JY]).T)<JR-8)
        if not va.any(): continue
        m=sh.Point(p[np.nonzero(va)[0][va.sum()//2]]);nom=min(Q,key=lambda q:q[1].distance(m))[0];T=cKDTree(p);sur=[e[2] for e in EX if e[2] in LAMPES and T.query(e[:2])[0]<w['l']/2+4]
        ty=max(LAMPES,key=sur.count) if len(sur)>2 else 'ht_lampe' if w['l']>=6 or nom not in BOURG+VILLE else 'vt_lanterne1' if nom in VILLE else 'mo_reverbere'
        c=np.nonzero(np.diff(np.r_[0,va.astype(int),0]))[0]
        for a,b in zip(c[::2],c[1::2]):
            if b-a<18: continue
            n_=max(1,round((b-a-8)/PAS));C=[a+4+(b-a-8)*(k+.5)/n_ for k in range(n_)]
            def un(i,k):
                for di in(0,1,-1,2,-2,3,-3,4,-4):
                    j=int(min(max(i+di,a),b-1));n=np.array([-t[j][1],t[j][0]])*k
                    for o in(1.5,1.3,1.75,1.1,2.1,2.6,3.2):      # la chaussee dessinee deborde de 1 m environ de la largeur notee
                        x,y=p[j]+n*(w['l']/2+o)
                        if min((math.dist((x,y),e) for e in P),default=99)<12: continue
                        z=ok(X,'_pied',x,y,0,n)
                        if z is not None: return ty,x,y,ang(-n)+LAMPES[ty],z
            la=lambda i:min(math.dist(p[int(i)],e) for e in P)<PAS*.55
            co=1 if w['l']>=7 else max((1,-1),key=lambda k:sum(la(i) or un(i,k) is not None for i in C))
            for r,i in enumerate(C):
                tot[0]+=1;k=co*(-1)**r if w['l']>=7 else co
                if la(i): tot[1]+=1;continue
                q=un(i,k) or un(i,-k)
                if q: met(X,*q,pied=True);P.append(q[1:3]);tot[2]+=1;tot[3][ty]=tot[3].get(ty,0)+1
    X.rap['lampadaires : places voulues, deja la, poses']=tot
def noeuds(X,V):
    """carrefours a 3 branches ou plus : (centre, [(voie, rang du point a 14 m, sens vers le dehors, finit ici)])"""
    N=[];T=[cKDTree(v[1]) for v in V];R=[]
    for a,(w,p,*_) in enumerate(V):
        for c,(u,q,*_) in enumerate(V):
            if c==a: continue
            for b in(0,-1):
                d,i=T[c].query(p[b])
                if d<u['l']/2+3: N.append(q[i])
            if c<a:
                k=np.nonzero(T[c].query(p,distance_upper_bound=1.)[0]<1.)[0]
                if len(k): N.append(p[k[len(k)//2]])
    N=np.array(N);g=np.arange(len(N))
    for a,b in cKDTree(N).query_pairs(16): g[g==g[a]]=g[b]
    for k in np.unique(g):
        c=N[g==k].mean(0);B=[]
        for w,p,t,d,f in V:
            r=np.hypot(*(p-c).T)
            for i in np.nonzero((r[:-1]<14)!=(r[1:]<14))[0]: s=1 if r[i+1]>r[i] else -1;B.append((w,p,i,t[i]*s,s,min(r[0],r[-1])<12,d[i]))
        if len(B)>2 and math.dist(c,(JX,JY))<JR-20: R.append((c,B))
    return R
def carrefours(X,V):
    S_=lambda *N:np.array([q[:2] for n in N for q in X.C['inst'].get(n,[]) if q[2]>-100]).reshape(-1,2);ST,FE=S_('mo_stop','ru_cedez'),S_('mo_feu','mo_potence');pres=lambda A,c,r:np.hypot(*(A-c).T)<r;tot=dict(carrefours=0,feux=0,stops=0,mixtes=[],plaques=0,potelets=0,sans=[]);RU=['mo_rue_%02d'%i for i in range(7)];plaque={}
    for c,B in noeuds(X,V):
        if min(b[6] for b in B)>60: continue
        tot['carrefours']+=1;st,fe=pres(ST,c,26).sum(),pres(FE,c,26).sum();larg=max(b[0]['l'] for b in B)/2
        if st and fe: tot['mixtes'].append([round(float(v)) for v in c])
        def panneau(n,b,o0=(0,1.5,3,4.5,6.5,9)):
            w,p,i,u,s,*_=b
            for e in o0:
                j=int(min(max(i+s*(e-14+larg+3.5),0),len(p)-1));t=-u;d=np.array([t[1],-t[0]])      # t : sens de celui qui arrive ; d : sa droite
                for o in(1.,1.4,.8,1.9,2.5,3.2):
                    x,y=p[j]+d*(w['l']/2+o);z=ok(X,'_pied',x,y,0,d)
                    if z is not None: met(X,n,x,y,ang(t)-90,z,pied=True);return 1
            return 0
        a=[b for b in B if not any(np.hypot(*(q-b[1][b[2]]).T)<15 for q in FE)]
        if not st: k=sum(panneau('mo_potence' if b[0]['l']>=11 else 'mo_feu',b) for b in a);tot['feux']+=k;k<len(a) and tot['sans'].append(['feu',*(round(float(v)) for v in c)])
        elif not fe:
            for b in B:
                if b[5] and not pres(ST,b[1][b[2]],15).any(): tot['stops']+=panneau('mo_stop',b)
        i=next((i for i in range(len(B)) if B[i][6]<25),None)
        if i is not None:      # la plaque de rue au premier coin libre, puis des potelets le long des trottoirs
            b=B[i];ru=plaque.setdefault(b[0]['nom'],RU[len(plaque)%7])
            for b in B:
                if panneau(ru,b,(-3,-2,4,6)): tot['plaques']+=1;break
            for w,p,i,u,s,*_ in B:
                for k in(1,-1):
                    for h,o in((h,o) for h in(2,-1,5) for o in(1.5,1.3,1.8,2.3)):
                        j=int(min(max(i-s*h,0),len(p)-1));n=np.array([-u[1],u[0]])*k;x,y=p[j]+n*(w['l']/2+o);z=ok(X,'vt_potelets',x,y,ang(u),n)
                        if z is not None and bati(X,x,y,n): met(X,'vt_potelets',x,y,ang(u),z);tot['potelets']+=1;break
    X.rap['carrefours']=tot
def passages(X,V):
    """les passages deja peints : bandes de 0,5 x 3 m du marquage, groupees"""
    J=js(X.P+'m2_voies.json');B=gzip.open(X.P+'m2_voies.bin.gz').read();C=[];R=[]
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    for f in J:
        if not f['n'].startswith(('chaussee','ballast')) and (f['n']!='marquage' or f.get('lieu')!='ROUTES'): continue
        v=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);t=np.frombuffer(B,'<u2',f['ni'],f['x']).reshape(-1,3).astype(int);P=np.c_[v[:,0],-v[:,2]]
        if f['n']!='marquage': R.append(P[t]);continue
        k=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,0]],np.r_[t[:,1],t[:,2]])),shape=(len(P),)*2),directed=False)[1];o=np.argsort(k,kind='stable');s=np.split(o,np.nonzero(np.diff(k[o]))[0]+1)
        for i in s:
            q=P[i];m=q.mean(0);e=np.linalg.svd(q-m,full_matrices=False)[2] if len(i)>2 else np.eye(2);L=np.ptp((q-m)@e.T,axis=0)
            if 2.3<L[0]<3.8 and .3<L[1]<.75: C.append((*m,*e[0]))
    R=sh.polygons(np.concatenate(R));X.CH=sh.STRtree(R[sh.area(R)>1e-4]);C=np.array(C);g=np.arange(len(C))
    for a,b in cKDTree(C[:,:2]).query_pairs(1.6): g[g==g[a]]=g[b]
    G=[C[g==k] for k in np.unique(g) if (g==k).sum()>=4];return [(q[:,:2].mean(0),q[0,2:]) for q in G if math.dist(q[:,:2].mean(0),(JX,JY))<JR-15]
def pietons(X,V,PS):
    S_=np.array([q[:2] for n in('mo_stop','ru_cedez','mo_feu','mo_potence','feu_passage') for q in X.C['inst'].get(n,[]) if q[2]>-100]);F=[];tot=dict(passages=len(PS),panneaux=0,bornes=0,feux=0)
    for c,t in PS:
        w=min(V,key=lambda v:np.hypot(*(v[1]-c).T).min());m=w[0]['l']/2;n=np.array([-t[1],t[0]]);feu=np.hypot(*(S_-c).T).min()>42 and all(math.dist(c,e)>70 for e in F);r=0
        for k in(1,-1):      # k : sens de marche ; sa droite
            u=t*k;d=np.array([u[1],-u[0]])
            for ty in(['mo_potence' if m>5 else 'mo_feu'] if feu else [])+['mo_s_passage']:
                for e,o in((e,o) for e in((2.6,3.4,4.4,5.6,7.) if ty!='mo_s_passage' else (3.6,4.8,2.4,6.,8.)) for o in(.9,1.2,.7,1.7,2.3,3.2)):
                    x,y=c-u*e+d*(m+o);z=ok(X,'_pied',x,y,0,d)
                    if z is None: continue
                    met(X,ty,x,y,ang(u)-90,z,pied=True);r+=ty!='mo_s_passage';tot['feux' if ty!='mo_s_passage' else 'panneaux']+=1;break
            for e in(2.15,-2.15):
                for o in(1.3,1.6,1.,2.):
                    x,y=c+u*e+d*(m+o);z=ok(X,'mo_borne',x,y,0,d)
                    if z is not None: met(X,'mo_borne',x,y,ang(d)-90,z);tot['bornes']+=1;break
        if r: F.append(c)
    X.rap['passages']=tot
def incendie(X,V):
    P=[q[:2] for q in X.C['inst'].get('rp_incendie',[]) if q[2]>-100];n0=len(P)
    for w,p,t,d,f in V:
        for i in range(12,len(p)-8,6):
            if d[i]>4 or not f[i] or min((math.dist(p[i],e) for e in P),default=99)<62: continue
            for k,o in((k,o) for k in(1,-1) for o in(1.4,1.2,1.7,2.2,3.)):
                n=np.array([-t[i][1],t[i][0]])*k;x,y=p[i]+n*(w['l']/2+o);z=ok(X,'rp_incendie',x,y,ang(n)-90,n)
                if z is not None: met(X,'rp_incendie',x,y,ang(n)-90,z);P.append((x,y));break
    X.rap['bouches : avant, posees']=(n0,len(P)-n0)
def mobilier(X,V):
    """tous les 13 m au moins, d'un cote puis de l'autre, la ou la rue est batie : un ensemble tous les 34 m, un objet seul entre deux ; jamais le meme a la suite"""
    Q=[(q['nom'],sh.Polygon(q['contour']).buffer(4),20 if q.get('petit') else 46) for q in X.PL['quartiers']];N={q[0]:0 for q in Q};P=[(0,0)];E=[(0,0)];tot=[0,0];F,G=list(BORD),list(COIN)
    for w,p,t,d,f in V:
        k=1
        for i in range(9,len(p)-7,3):
            if d[i]>0 or not f[i] or min(math.dist(p[i],e) for e in P)<13+w['l']/2: continue
            nom,_,mx=min(Q,key=lambda q:q[1].distance(sh.Point(p[i])))
            if N[nom]>=mx: continue
            grp=min(math.dist(p[i],e) for e in E)>34;s=next((s for s in X.LI if s.dedans(*p[i],14)),None);fait=0
            for m,c in((m,c) for c in(k,-k) for m in(G[:5] if grp and s else [])+F[:6]):
                n=np.array([-t[i][1],t[i][0]])*c;cap=ang(n)-90;seul=isinstance(m,str)
                for e in(1.3,1.1,1.7,2.4,3.2):
                    x,y=p[i]+n*(w['l']/2+e)
                    if not bati(X,x,y,n): break
                    if seul: b=X.DI[m];h=(b[1][1]-b[0][1])/2;L=[(m,x+n[0]*h,y+n[1]*h,cap,ok(X,m,x+n[0]*h,y+n[1]*h,cap,n))]
                    else: L=scene(s,x,y,cap,m,[0],NON,0)[0]
                    if not L or any(q[4] is None or not seul and ok(X,*q[:4]) is None for q in L): continue
                    [met(X,*q) for q in L];P.append((x,y));N[nom]+=len(L);tot[not seul]+=1;H=F if seul else G;H.remove(m);H.append(m);seul or E.append((x,y));k=-c;fait=1;break
                if fait: break
    X.rap['mobilier au bord des rues : seuls, ensembles']=(tot,N)
def halos(X,n0):
    """la lumiere de nuit des lampadaires neufs, a la meme place de la tete que sur ceux qui en ont deja une"""
    L=X.C['vie']['lampes'];T=cKDTree(np.array(L)[:,:2]);O={}
    for n in LAMPES:
        l=X.C['inst'][n];v=[]
        for q in l[:n0.get(n,0)]:
            for k in T.query_ball_point(q[:2],2.2): a=rad(q[3]);dx,dy=L[k][0]-q[0],L[k][1]-q[1];v.append((dx*math.cos(a)+dy*math.sin(a),dy*math.cos(a)-dx*math.sin(a),L[k][2]-q[2]))
        if len(v)>2: O[n]=np.median(v,0)
    N=[[round(q[0]+u*math.cos(rad(q[3]))-v*math.sin(rad(q[3])),2),round(q[1]+u*math.sin(rad(q[3]))+v*math.cos(rad(q[3])),2),round(q[2]+h,2),round(X.sol(*q[:2]),2)] for n,(u,v,h) in O.items() for q in X.C['inst'][n][n0.get(n,0):]];L+=N;X.rap['halos de nuit']=(len(N),{n:np.round(v,1).tolist() for n,v in O.items()})
def publicites(X,V,PS):
    """au bord des grandes routes, pres des entrees : affiche tournee vers celui qui arrive"""
    J=js(X.P+'m2_voies.json');B=gzip.open(X.P+'m2_voies.bin.gz').read();ca=[]
    for f in J:
        if f['n']=='cable': v=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);ca.append(np.c_[v[:,0],-v[:,2]])
    ca+=[np.array([q[:2] for q in X.C['inst'].get(n,[])]).reshape(-1,2) for n in('mo_poteau','mo_fils_00','mo_fils_01')];CA=cKDTree(np.concatenate(ca));AR=cKDTree(np.array([q[:2] for n,l in X.C['inst'].items() if n.startswith(('arbre','sapin')) for q in l if q[2]>-100]));A=[]
    for w,p,t,d,f in V:
        if w['l']<6: continue
        for i in range(10,len(p)-10,5):
            if not f[i] or d[i]>130 or math.dist(p[i],(JX,JY))>JR-25: continue
            for k,sens,ec in((k,s_,e) for k in(1,-1) for s_ in(1,-1) for e in(7.4,9.5,12.)):      # il regarde celui qui roule dans le sens 'sens', un peu tourne vers la route
                n=np.array([-t[i][1],t[i][0]])*k;c=p[i]+n*(w['l']/2+ec);h=-t[i]*sens*.92-n*.39;x,y=c
                if abs(X.sol(x,y)-X.sol(*p[i]))>2.2 or X.pente(x,y,4)>.14 or CA.query(c)[0]<9: continue
                A.append((abs(d[i]-22)*.02+len(AR.query_ball_point(c+h*13,12))*.12+(-.25 if w['l']>=7 else 0)+(0 if k*sens<0 else .1)+ec*.03,x,y,ang(h)+90,w['nom']))      # a droite de celui qui arrive : mieux
    A.sort(key=lambda a:a[0]);R=[];VU={}
    for sc,x,y,tour,nom in A:
        if len(R)>=11: break
        co,si=math.cos(rad(tour)),math.sin(rad(tour))
        if any(math.dist((x,y),r[1:3])<130 for r in R) or VU.get(nom,0)>=3: continue
        n='r3_pub_%s%d'%('ab'[len(R)%2],len(R)//2%4);a,b=X.DI[n][:2];g=np.stack(np.meshgrid(np.linspace(a[0]-1,b[0]+1,9),np.linspace(a[1]-1.2,b[1]+1,5)),-1).reshape(-1,2);q=np.c_[x+g[:,0]*co-g[:,1]*si,y+g[:,0]*si+g[:,1]*co];h=sols(X,q)
        z=float(h.max())-.04;pi=min(X.sol(x+u*co-v*si,y+u*si+v*co) for u in(3.3,4.3) for v in(b[1]-.1,b[1]-1.2))
        if np.ptp(h)>1.05 or pi<z-.66 or not all(X.libre(*e,.2,.3,1.1) for e in q) or len(X.BT.query(sh.Polygon(coins(X,n,x,y,tour,1,2.)),'intersects')): continue
        L=[s for s in X.LI if s.dedans(x,y,9)]
        if any(isinstance(s.va(n,x,y,tour,NON,.8),str) and s.va(n,x,y,tour,NON,.8)!='pente' for s in L): continue
        met(X,n,x,y,tour,z);R.append((n,round(x,1),round(y,1),round(tour)%360,nom));VU[nom]=VU.get(nom,0)+1
    X.rap['grands panneaux']=R
def toits(X):
    """toits.json (toits.py) : (panneau, x, y, z, tour, batiment, bx, by) ; pose si le batiment est toujours la"""
    f=ICI+'toits.json';n=0
    for m,x,y,z,t,ba,bx,by in js(f) if os.path.exists(f) else []:
        if any(math.dist(q[:2],(bx,by))<.05 and q[2]>-100 for q in X.C['inst'].get(ba,[])+[(b['x'],b['y'],0) for b in X.C['bat'] if b['n']==ba]): X.met(m,x,y,t,0,1,True,z);n+=1
    X.rap['panneaux sur les toits']=n
def pose(X):
    n0={n:len(l) for n,l in X.C['inst'].items()};objets(X);X._mis=[];X._bp=np.array([p[:2] for p in X.PL['bots']['points']]);X.rap={};X.why={}
    X.DI.update({k:v for k,v in js(ICI+'kit/dims_r3.json').items()});X.DI['_pied']=[[-.2,-.2,0],[.2,.2,5],True]
    X.BT=sh.STRtree([sh.Polygon(coins(X,n,q[0],q[1],q[3])) for n,l in [*X.C['inst'].items()]+[(b['n'],[(b['x'],b['y'],0,b['tour'])]) for b in X.C['bat']] if n in X.DI and n.startswith(BATI) and '_sol' not in n for q in l if q[2]>-100])
    X.LI=[Lieu(X,k) for k in range(len(X.PL['quartiers']))]
    for s in X.LI: s.loin=None
    V=voies(X);PS=passages(X,V)
    for c,t in PS:      # les deux bouts d'un passage restent libres
        w=min(V,key=lambda v:np.hypot(*(v[1]-c).T).min());n=np.array([-t[1],t[0]]);[s.rond(*(c+n*k*(w[0]['l']/2+.9)),1.3,PORTE) for k in(1,-1) for s in X.LI if s.dedans(*c,1)]
    publicites(X,V,PS);carrefours(X,V);pietons(X,V,PS);lampadaires(X,V);incendie(X,V);mobilier(X,V);halos(X,n0);toits(X)
    T=sh.STRtree([sh.Polygon(p).buffer(.1) for n,p,h in X._mis if h>.42]);l=np.array(X.PL['bots']['liens']);b=X._bp;c=np.unique(T.query(sh.linestrings(np.stack([b[l[:,0]],b[l[:,1]]],1)),'intersects')[0]);pt=np.unique(T.query(sh.points(b),'intersects')[0])
    json.dump(dict(liens=l[c].tolist(),points=pt.tolist()),open(ICI+'liens_coupes.json','w'));X.rap['liens coupes']=(len(c),len(pt))
