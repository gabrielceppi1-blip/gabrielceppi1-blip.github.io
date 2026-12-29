"""suite_ch.py : ce qui vient apres les cours (accidents, ruines, routes en travaux, interieurs, cabanons). Meme ecriture que PIECES de tables_ch.py ; une scene passe en entier ou pas du tout, sauf ses objets {'si':1}. Options d'un objet : c = peut toucher les notres (gravats), voie = a le droit d'etre sur la route, sauf = noms qu'il peut toucher, s = taille, dz, pile."""
import os,json,math,numpy as np;from pose_chantiers import *;from tables_suite_ch import *
VERT=('buisson','ca_buisson','fleur','rocher_0','souche','herbe','dt_herbe')
class Lieu:
    def __init__(s,X):
        s.X=X;s.G=[];s.NG=[];s.V=[];s.mis=[];s.coupes=set();s.bilan={};s.trous=[]
        P=[(n,q) for n,l in X.C['inst'].items() for q in l if q[2]>-100]+[(b['n'],(b['x'],b['y'],X.sol(b['x'],b['y']),b['tour'])) for b in X.C['bat']]
        for n,q in P:
            if n.startswith(VERT): s.V.append((n,q));continue
            if n.startswith(MOU) or 'fils' in n or 'guirlande' in n or n.endswith('_sol'): continue
            e=(q[4] if len(q)>4 else 1) or 1
            if n.startswith(('arbre','sapin')) or n not in X.DI: s.G.append(Point(q[:2]).buffer(.9 if n.startswith(('arbre','sapin')) else .6));s.NG.append(n);continue
            if n in X.DI and X.DI[n][1][2]*e<.3: continue
            if not n.startswith('entrepot') and q[2]+X.DI[n][0][2]*e>X.sol(q[0],q[1])+2.6: continue
            s.G.append(boite(X,n,q[0],q[1],q[3],e));s.NG.append(n)
        for g,n in gene(X)+[(LineString(a['pts']).buffer(a['l']/2+.4),'acces') for a in json.load(open(D+'acces.json'))]+[(boite_c(c),'cour') for c in COURS]: s.G.append(g);s.NG.append(n)
        s.A=sh.STRtree(s.G);bp=np.array([p[:2] for p in X.PL['bots']['points']]);s.PT=sh.STRtree(sh.points(bp));s.K=np.array(X.PL['bots']['liens'])[:,:2].astype(int);s.LI=sh.STRtree(sh.linestrings(np.stack([bp[s.K[:,0]],bp[s.K[:,1]]],1)));s.n=len(bp);s.TV=sh.STRtree(sh.points([q[:2] for _,q in s.V]))
        D_=np.load(D+'murs.npz');from plan_ch import LX;s.M=[(D_['m%d'%i],D_['a%d'%i].astype(float),*v) for i,v in enumerate(LX.values())]
    def mur(s,x,y):
        """(mur ?, epaisseur de dalle) aux points donnes, d'apres les murs cuits ; None hors des lieux cuits"""
        for mu,ap,cx,cy,cap,R in s.M:
            c,t=math.cos(math.radians(cap)),math.sin(math.radians(cap));u,v=(x-cx)*c+(y-cy)*t,-(x-cx)*t+(y-cy)*c
            if np.abs(u).max()<R and np.abs(v).max()<R: i,j=((R-v)*5).astype(int),((u+R)*5).astype(int);return mu[i,j],ap[i,j]
    def va(s,n,x,y,t,o,avec):
        X=s.X;e=o.get('s',1);a,b=X.DI[n][:2];p=boite(X,n,x,y,t,e,-.27*e*min(b[0]-a[0],b[1]-a[1]) if o.get('c') else .1);haut=(b[2]-a[2])*e;ent=False
        for k in s.A.query(p,'intersects'):
            if s.NG[k].startswith(o.get('sauf',())or('\0',)): continue
            if s.NG[k].startswith('entrepot'): ent=True;continue
            if o.get('mou'): continue
            return 'contre '+s.NG[k]
        g=math.radians(t);U,V=np.meshgrid(np.arange(a[0]*e-.15,b[0]*e+.3,.35),np.arange(a[1]*e-.15,b[1]*e+.3,.35));U,V=U.ravel(),V.ravel();ex=0
        if ent:
            m=s.mur(x+U*math.cos(g)-V*math.sin(g),y+U*math.sin(g)+V*math.cos(g))
            if m is None or m[0].any(): return 'mur' if m else 'contre un batiment'
            ex=float(m[1].min())
            if m[1].max()-ex>.35: return 'marche'
        if not o.get('c'):
            q=boite(X,n,x,y,t,e,.03)
            if any(q.intersects(m) for m in avec) or s.mis and s.TM.query(q,'intersects').size: return 'contre les notres'
        if haut>.42 and not o.get('c') and len(s.PT.query(p.buffer(.35),'intersects')): return 'point de bot'
        Q=[(x,y)]+list(p.exterior.coords)[:4]
        if any(X.eau(*q) or not o.get('voie') and X.route(*q)[0]<.35 for q in Q): return 'voie ou eau'
        if ent and o.get('pile'): return 'plafond'
        Z=[X.V[X.TV.query(q)[1]][4]-.02 if o.get('voie') else X.sol(*q)+ex for q in Q]
        if max(Z)-min(Z)>(.95 if o.get('c') else .6): return 'pente'
        return p,min(Z),set() if haut<=.42 or o.get('c') else set(s.LI.query(p,'intersects').tolist())
    def choix(s,m):
        for o in m.split('|'):
            i=max(o.find('@'),o.find('~'),o.find('!'));n=o[:i] if i>0 else o
            if n in s.X.DI: return n,(o[i] if i>0 else '!'),float(o[i+1:]) if i>0 else 0.
        return None,'',0
    def angle(s,n,k,a,cap):
        d0,d1=s.X.DI[n][:2];return (a+cap+(90 if k=='@' and n.startswith(DEV) or k=='~' and d1[1]-d0[1]>d1[0]-d0[0] else 0))%360     # '!' = angle brut du modele
    def scene(s,nom,x0,y0,cap,items,g=2.,liens=6,z=None,caps=(0,),carte=None):
        """carte(u,v) -> (x,y,cap) remplace le repere droit (routes courbes)"""
        X=s.X;best=None;pq={};I=[]
        for m,u,v,*o in items:
            n,k,a=s.choix(m)
            if not n: X.refus.append((nom,m,'modele absent'));continue
            I.append((n,k,a,u,v,o[0] if o else {}))
        GL=sorted((math.hypot(i,j)+k*.6,i,j,c) for i in np.arange(-g,g+.1,.8) for j in np.arange(-g,g+.1,.8) for k,c in enumerate(caps) if math.hypot(i,j)<=g) or [(0,0,0,0)]
        for d,i,j,dc in GL:
            if best and best[0]<=d: break
            c,t=math.cos(math.radians(cap+dc)),math.sin(math.radians(cap+dc));L=[];cu=set();man=0
            for n,k,a,u,v,o in I:
                x,y,w=carte(u,v) if carte else(x0+i+u*c-v*t,y0+j+u*t+v*c,cap+dc);w=s.angle(n,k,a,w);r=s.va(n,x,y,w,o,[q[4][0] for q in L if not q[5].get('c')])
                if isinstance(r,str):
                    pq[n+' '+r]=pq.get(n+' '+r,0)+1
                    if o.get('si'): man+=1;continue
                    break
                L.append((n,x,y,w,r,o));cu|=r[2]-s.coupes
            else:
                if len(cu)<=liens and(best is None or d+.5*len(cu)+man<best[0]): best=(d+.5*len(cu)+man,L,cu)
        if not best: X.refus.append((nom,'',str(sorted(pq.items(),key=lambda q:-q[1])[:2])));return False
        for n,x,y,w,r,o in best[1]:
            e=o.get('s',1);d0,d1=X.DI[n][:2];zz=o['z'] if 'z' in o else (r[1] if z is None else z)-(0 if o.get('c') else max(0,d0[2])*e)+o.get('dz',0);X.met(n,x,y,w,0,e,True,zz)
            for k in s.TV.query(r[0],'intersects'): s.V[k][1][2]=-500.;s.trous.append(s.V[k])
            for h in o.get('pile',[]): q,k2,a2=s.choix(h);zz+=d1[2]*e-X.DI[q][0][2];X.met(q,x,y,s.angle(q,k2,a2,cap),0,1,True,zz);e,d1=1,X.DI[q][1]
            if not o.get('c'): s.mis.append(r[0])
        s.TM=sh.STRtree(s.mis);s.coupes|=best[2];s.bilan[nom.split(':')[0]]=s.bilan.get(nom.split(':')[0],0)+len(best[1]);return True
def murs(s,nb,cles,loin,recul):
    """une voiture dans un mur de cloture qui existe : le troncon est enterre, une breche prend sa place exacte"""
    X=s.X;K=[];pris=s.pris
    for mo,br in cles.items():
        L=[q for q in X.C['inst'].get(mo,[]) if q[2]>-100 and((q[4] if len(q)>4 else 1) or 1)==1];w=X.DI[mo][1][0]-X.DI[mo][0][0]
        for q in L:
            g=math.radians(q[3]);u=(math.cos(g),math.sin(g))
            if sum(abs(math.hypot(p[0]-q[0],p[1]-q[1])-w)<.35 and abs((p[3]-q[3]+90)%180-90)<9 for p in L)<2: continue      # un voisin de chaque cote
            for t in(0,180):
                n=(math.sin(g+math.radians(t)),-math.cos(g+math.radians(t)));d,_,nr,_=X.route(q[0]+n[0]*2,q[1]+n[1]*2);d0=X.route(q[0],q[1])[0]
                if d<d0-1 and 3.<d0<loin and nr!='RAIL' and math.hypot(q[0]-JX_,q[1]-JY_)<790: K.append((abs(d0-6),q,(q[3]+t)%360,br))
    K.sort(key=lambda k:k[0]);fait=0;r0=len(X.refus)
    for _,q,cap,br in K:
        if fait>=nb: break
        if any(math.hypot(q[0]-a,q[1]-b)<110 for a,b in pris): continue
        i=len(pris);V=AUTOS_MUR if br!='ch_breche_h' else CAMIONS_MUR;S_=('dt_mur','dt_pil','br_mur','ca_muret');z=q[2];eb='ch_eboulis_'+('p' if br[-1] in 'pm' else 'c' if br[-1] in 'cw' else 'b')
        for k,da in((k,da) for k in(0,1) for da in((9,-13,24,-26) if i%2 else(-11,7,-24,26))):
            n=s.choix(V[(i+k)%len(V)]+'@90')[0];d0,d1=X.DI[n][:2];l=max(d1[0]-d0[0],d1[1]-d0[1])
            if s.scene('mur:%d %s'%(i,n),q[0],q[1],cap,[(br+'!0',0,0,dict(c=1,mou=1,z=z)),(n+'@%d'%(90+da),(l/2-recul)*math.sin(math.radians(da)),(recul-l/2)*math.cos(math.radians(da)),dict(sauf=S_)),(eb+'!180',.4,.3,dict(c=1,sauf=S_,si=1))]+[(m,u*(1 if i%2 else -1),-v_,dict(si=1)) for m,u,v_ in DEVANT[i%len(DEVANT)]],g=0,liens=4):
                for I in(X.C['inst'],X.PL['inst']):
                    for p in I.get({v:k_ for k_,v in cles.items()}[br],[]):
                        if p[:2]==q[:2]: p[2]=-500.
                pris.append((q[0],q[1]));fait+=1;break
    X.refus[r0:]=[('mur:',mo,'%d places demandees, %d trouvees'%(nb,fait))] if fait<nb else [];return fait
def facades(s,nb,nc=2):
    """trous dans de vraies facades plates : d'abord nc maisons enfoncees par un char, puis nb trous avec gravats"""
    X=s.X;K=json.load(open(D+'facades.json'));K.sort(key=lambda f:(-f[5],abs(f[6]-3)));pris=[];sorte={};r0=len(X.refus)
    def va(f,i,char):
        x,y,z,cap,b,gr,_=f;c,t=math.cos(math.radians(cap)),math.sin(math.radians(cap));z=min([z]+[X.sol(x+a*c-e*t,y+a*t+e*c) for a in(.8,3.) for e in(-3,0,3)]);n='ch_trou_g' if gr else ('ch_trou_c','ch_trou_b')[i%2]      # dehors = -y du modele = la normale
        for da in((5,-6,24,-26) if char else (0,)):
            g=math.radians(da);L=[(n+'!0',0,0,dict(c=1,z=z,sauf=('entrepot',)))]+([('rp_char@%d'%(90+da),5.4*math.sin(g),-5.4*math.cos(g),dict(sauf=(b,))),('ch_eboulis_b!0',-2.2,-1.2,CS)] if char else [(m,u,-v,SI) for m,u,v in PIED[i%len(PIED)]])
            if s.scene('facade:%s'%b,x,y,cap+90,L,g=0,liens=8 if char else 4): return 1
    for char,m,ec in((1,nc,150),(0,nc+nb,75)):
        for f in K:
            if len(pris)>=m: break
            if any(math.hypot(f[0]-a,f[1]-b)<ec for a,b in pris) or sorte.get(f[4],0)>1: continue
            if va(f,len(pris),char): pris.append(f[:2]);sorte[f[4]]=sorte.get(f[4],0)+1
        if char: print('chars contre une maison',len(pris),pris)
    del X.refus[r0:];return len(pris)
JX_,JY_=165.,70.
def travaux_(s):
    X=s.X;TR=[]
    for nom,voie,x,y,v0,items,bord,trous in T:
        w=next(w for w in X.W if w['nom']==voie);P=np.array([(p[0],-p[1]) for p in w['P']]);h=np.array(w['h']);S_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s0=S_[int(np.hypot(*(P-[x,y]).T).argmin())]
        def carte(u,v,s1,k):
            p=np.array([np.interp(s1+u*k,S_,P[:,i]) for i in(0,1)]);a,b=([np.interp(s1+u*k+e,S_,P[:,i]) for i in(0,1)] for e in(-1.5,1.5));d=np.subtract(b,a)*k;d/=np.hypot(*d);return p[0]-d[1]*v,p[1]+d[0]*v,math.degrees(math.atan2(d[1],d[0]))
        V_=[(m,u,v,dict(o[0] if o else {},voie=1)) for m,u,v,*o in items]
        r1=len(X.refus)
        for ds,k in sorted(((d,k) for d in range(-60,61,10) for k in(1,-1)),key=lambda q:abs(q[0])):
            if s.scene('travaux:'+nom,0,0,0,V_,g=0,liens=40,carte=lambda u,v:carte(u,v,s0+ds,k)):
                del X.refus[r1:];print('travaux',nom,'a',ds,'m, cote',k,[round(float(q)) for q in carte(0,0,s0+ds,k)[:2]])
                for m,u,v,*o in bord:
                    r0=len(X.refus)
                    for du,dv in sorted(((a,b) for a in np.arange(-6,6.1,1.5) for b in np.arange(-.6,4.1,.8)),key=lambda q:math.hypot(*q)):
                        if s.scene('travaux:'+nom,0,0,0,[(m,0,0,{})],g=0,liens=6,carte=lambda *_:carte(u+du,v+dv,s0+ds,k)): del X.refus[r0:];break
                for u,v in trous:
                    x_,y_,c=carte(u,v,s0+ds,k);r=np.random.default_rng(int(abs(x_)*10));t=r.uniform(0,6.28);l=r.uniform(1.3,2.1);e=(math.cos(t),math.sin(t));l2=l*r.uniform(.8,1.1);Z=[]
                    for a_,b_ in((-1,-1),(1,-1),(1,1),(-1,1)): q=np.array([x_+e[1]*a_*l/2+e[0]*b_*l2/2,y_-e[0]*a_*l/2+e[1]*b_*l2/2]);m=int(np.clip(np.hypot(*(P-q).T).argmin(),1,len(P)-2));d_=P[m+1]-P[m-1];Z.append(round(float(h[m]+(q-P[m])@d_/(d_@d_)*(h[m+1]-h[m-1])),3))
                    TR.append(['trou%d'%r.integers(4),*(round(float(q),3) for q in(x_,y_,*e,l,l2)),Z])
                break
    json.dump(TR,open(D+'trous.json','w'))
def cabanons(s):
    X=s.X;nb=0
    for i,(x,y,cap) in enumerate(CAB):
        n=MAISONS[i];a,b=X.DI[n][:2]
        if not s.scene('cabanon:%d %s'%(i,n),x,y,cap,[(n+'!0',0,0)],g=4,liens=4): continue
        x,y=X.neufs[-1][:2];nb+=1
        for m,k,e,v in VIE[i%len(VIE)]+([(AUTOS_CAB[i//2%len(AUTOS_CAB)],1,4.4,-1.6)] if i%2==0 else []):
            q=s.choix(m)[0];d0,d1=X.DI[q][:2];w=(b[0] if k>0 else -a[0])+e+min(d1[0]-d0[0],d1[1]-d0[1])/2;c=math.radians(cap);u=(a[0]+b[0])/2*0+k*w;s.scene('cabanon:vie',x+u*math.cos(c)-v*math.sin(c),y+u*math.sin(c)+v*math.cos(c),cap,[(m,0,0)],g=1.6,liens=2)
    print('cabanons',nb,'sur',len(CAB))
def ranger(s,zone,cx,cy,R,cap,blocs,p=.5):
    """chaque bloc va dos a quelque chose (mur, cloture, autre bloc), 5 m libres devant, allee reservee ; rien n'est pose au milieu"""
    from scipy.ndimage import distance_transform_edt as edt
    from PIL import Image,ImageDraw
    X=s.X;n=int(2*R/p);g=np.arange(n)*p-R+p/2;GX,GY=np.meshgrid(cx+g,cy+g);m=s.mur(np.clip(GX,cx-R+1,cx+R-1),np.clip(GY,cy-R+1,cy+R-1));im=Image.new('L',(n,n));d=ImageDraw.Draw(im);T_=lambda x,y:((x-cx+R)/p,(y-cy+R)/p)
    for i in s.A.query(sh.box(cx-R,cy-R,cx+R,cy+R)):
        if not s.NG[i].startswith('entrepot') and s.G[i].geom_type=='Polygon': d.polygon([T_(*q) for q in s.G[i].exterior.coords],fill=1,outline=1)
    for q in s.mis: d.polygon([T_(*c) for c in q.exterior.coords],fill=1,outline=1)
    de=Image.new('L',(n,n));[ImageDraw.Draw(de).polygon([T_(*q) for q in P_],fill=1) for P_ in DEDANS[zone]];dur=(np.array(im)>0)|m[0]|(np.array(de)<1);vo=X.TV.query(np.c_[GX.ravel(),GY.ravel()]);dur|=(vo[0]-X.V[vo[1]][:,2]).reshape(n,n)<.6;al=np.zeros_like(dur);ok=0;r0=len(X.refus)
    for nom,L,P,items in blocs:
        E_=edt(~dur)*p;K=[]
        for a in(0,90,180,270):
            c,t=math.cos(math.radians(cap+a)),math.sin(math.radians(cap+a))
            def grille(u0,u1,v0,v1): U,V=np.meshgrid(np.arange(u0,u1+.01,1.),np.arange(v0,v1+.01,1.));return((U*c-V*t)/p).ravel(),((U*t+V*c)/p).ravel()
            Co,Al,Do=grille(-L/2-.6,L/2+.6,-P/2,P/2+.2),grille(-L/2,L/2,-P/2-5,-P/2-.5),grille(-L/2,L/2,P/2+.9,P/2+1.9);I,J=np.nonzero(E_[2:-2:2,2:-2:2]>min(P,L)/2);I,J=I*2+2,J*2+2
            if not len(I): continue
            f=lambda M_,G,i,j:M_[np.clip((i[:,None]+G[1]).astype(int),0,n-1),np.clip((j[:,None]+G[0]).astype(int),0,n-1)];w=~(f(dur,Co,I,J).any(1)|f(al,Co,I,J).any(1));I,J=I[w],J[w];w=~f(dur,Al,I,J).any(1);I,J=I[w],J[w]
            if len(I): K+=[(q,i,j,a) for q,i,j in zip((-f(dur,Do,I,J).mean(1)*10+.004*np.hypot(I-n/2,J-n/2)).tolist(),I.tolist(),J.tolist())]
        K.sort()
        for _,i,j,a in K[:260]:
            x,y=cx-R+(j+.5)*p,cy-R+(i+.5)*p
            if _>-2.5: break          # rien derriere : on ne pose pas au milieu
            if s.scene(zone+':'+nom,x,y,cap+a,items,g=0,liens=4):
                c,t=math.cos(math.radians(cap+a)),math.sin(math.radians(cap+a));ok+=1
                for M_,v0,v1 in((dur,-P/2,P/2),(al,-P/2-5,-P/2)):
                    im=Image.new('L',(n,n));ImageDraw.Draw(im).polygon([T_(x+u*c-v*t,y+u*t+v*c) for u,v in((-L/2,v0),(L/2,v0),(L/2,v1),(-L/2,v1))],fill=1);M_|=np.array(im)>0
                break
    rates=[r[0].split(':')[1]+' '+str(r[2])[:60] for r in X.refus[r0:]][-3:];X.refus[r0:]=[(zone+':','','%d blocs poses sur %d'%(ok,len(blocs)))];print(zone,ok,'blocs sur',len(blocs))
JX_,JY_=165.,70.
def pose(X):
    s=Lieu(X);s.pris=[];a=len(X.neufs);r=len(X.refus)
    for nom,x,y,cap,it,*o in ACCIDENTS: s.scene('accident:'+nom,x,y,cap,it,**(o[0] if o else {})) and s.pris.append((x,y))
    print('murs',murs(s,10,dict(dt_mur_b='ch_breche_b',dt_mur_c='ch_breche_c',dt_mur_p='ch_breche_p',dt_mur_w='ch_breche_w',ca_muret_3='ch_breche_m'),30,.75),'grands murs',murs(s,3,dict(br_mur_brique='ch_breche_h'),30,1.6),'facades',facades(s,9))
    travaux_(s);cabanons(s)
    for z in INTERIEURS: ranger(s,*z)
    d=np.bincount(s.K.ravel(),minlength=s.n);t=np.bincount(s.K[list(s.coupes)].ravel(),minlength=s.n) if s.coupes else 0*d
    json.dump(dict(liens=getattr(X,'liens_cours',[])+s.K[sorted(s.coupes)].tolist(),points=np.nonzero((d-t<=0)&(t>0))[0].tolist()),open(D+'liens_coupes.json','w'))
    X.bots2=(len(s.coupes),int(((d-t<=0)&(t>0)).sum()));print('SUITE',s.bilan,len(X.neufs)-a,'objets,',len(X.refus)-r,'refus, verts enterres',len(s.trous),'liens coupes, points isoles',X.bots2);return s
