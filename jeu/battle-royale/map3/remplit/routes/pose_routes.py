"""pose_routes.py : def pose(X) : lampadaires, panneaux, bancs aux carrefours et aux entrees, arrets de bus, 2 stations, champs, scenes, rythme des routes, abris. Deterministe. Bilan dans compte.json. Voir MEMO.md."""
import sys,os,json,math,random,time,importlib.util,numpy as np
from collections import Counter,defaultdict
from scipy.ndimage import distance_transform_edt as edt
ICI=os.path.dirname(os.path.abspath(__file__))+'/';S=ICI+'../../';sys.path.insert(0,ICI)
from scenes_routes import N,AB
JX,JY,JR=165.,70.,822.;RES=.5;X0,Y0=JX-834,JY-834;NN=int(1668/RES)
OBJ,ROUTE,EAU,PT,VERT,LIEU,CIME,LIEN=1,2,4,8,16,32,64,128
MONT={0,19,24,4,7,8};FORET={1,2,6,16};SCENES={9,10,12,13,15,18,20};AUTRES=MONT|FORET|SCENES   # vides des autres equipes : rien au milieu
PIED=('mo_potence','mo_poteau','mo_feu','mo_stop','mo_s_','mo_dir','mo_reverbere','mo_globes','ca_arret','arbre','sapin')   # seul le pied touche le sol
TD=[66,22,.45,45]
LAMPES=('mo_reverbere','mo_globes','mo_potence')
rad=math.radians;ang=lambda dx,dy:math.degrees(math.atan2(dy,dx));ecart=lambda a,b:abs((a-b+180)%360-180)
GROUPES=[['ca_cabanon_bois','ca_cabanon_vert','ca_cabanon_rouge'],['ca_cabanon_bleu','ca_cabanon_ocre'],['break_bleu','tv_citadine','pk_auto'],['mr_barque','mr_barque2','lc_barque'],['ev_tente_b','ev_tente_a'],['gu_camion','gu_camion_b'],['gu_auto_b','gu_auto_a','gu_auto_c'],['gu_auto_e','gu_auto_d'],['dt_mur_p','dt_mur_c'],['pr_etal','pr_etal2'],['br_camion_b','br_camion'],['auto2_citadine_epave','auto2_berline_epave'],['ca_ruche_a','ca_ruche_c'],['dt_fut_a','dt_fut_b']]
class A:
    def __init__(s,X):
        s.X=X;s.t=time.time();s.G=np.zeros((NN,NN),'u1');s.sorte=Counter();s.quoi=defaultdict(list);s.lampes=0;s.strict=False;s.r=random.Random(29);s.coupes=0;s.sc=[];s.faites=defaultdict(list);H=X.H;s.H=H
        # objets deja la
        for n,l in list(X.C['inst'].items())+[(q['n'],[[q['x'],q['y'],q.get('z',0),q.get('a',q.get('r',q.get('tour',0))),1]]) for q in X.C['bat']]:
            q=[(p[0],p[1],p[3] if isinstance(p[3],(int,float)) else 0,p[4] if len(p)>4 and p[4] else 1) for p in l if p[2]>-100 and math.hypot(p[0]-JX,p[1]-JY)<JR+20]
            if q and not n.startswith(('dt_herbe','dt_feuilles','mo_egout','mo_grille')): s.plein(n,np.array(q,float))
        for q in X.C['panneaux']: s.rond(q[1],q[2],1.6,OBJ)
        for q in X.C['coffres']: s.rond(q[0],q[1],1.4,OBJ)
        s.W=[]
        for w in X.W:
            p=np.array(w['P'],float)*[1,-1];h=w['l']/2;f=np.array([c!='0' for c in w['f']]);t=np.gradient(p,axis=0);th=np.degrees(np.arctan2(t[:,1],t[:,0]));s.W.append(dict(n=w['nom'],rail=w['rail'],h=h,p=p,th=th,f=f,s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]));k=np.hypot(p[:,0]-JX,p[:,1]-JY)<JR+15
            s.disques(p[k],h+(2.4 if w['rail'] else .8),ROUTE)
        L=np.load(ICI+'lieu.npz')['L'];x=np.clip(np.round(X0+(np.arange(NN)+.5)*RES+1280).astype(int),0,2560);y=np.clip(np.round(1280-(Y0+(np.arange(NN)+.5)*RES)).astype(int),0,2560);g=np.ix_(y,x);s.G[L[g]]|=LIEU;w=(X.E>H+.02)|(H<.5);s.G[w[g]]|=EAU;s.dl=edt(~L);s.de=edt(~w)
        for f in(X.P+'m2_jeu.json',S+'final/etat/pret/m2_jeu.json'):
            if os.path.exists(f): B=json.load(open(f))['bots'];break
        P=np.array([q[:2] for q in B['points']]);K=np.array([k[:2] for k in B['liens']]);d=P[K[:,1]]-P[K[:,0]];l=np.hypot(*d.T);n=(l/.45).astype(int)+1;i=np.repeat(np.arange(len(K)),n);u=np.concatenate([np.linspace(0,1,k) for k in n]);s.marque(P[K[i,0]]+d[i]*u[:,None],LIEN);s.disques(P,.75,PT)
        s.sig=defaultdict(list);s.lamp=[(q[0],q[1]) for k,l in X.C['inst'].items() if k in LAMPES+('cm_lampe','gm_lampe','ht_lampe','ml_lampe','pr_lampe','gf_lampe','vt_lampadaire','dt_lampadaire') for q in l if q[2]>-100];s.blo=Counter()
    # ---- grille
    def ij(s,p): return ((p[...,0]-X0)/RES).astype(int),((p[...,1]-Y0)/RES).astype(int)
    def marque(s,p,b):
        i,j=s.ij(p);k=(i>=0)&(j>=0)&(i<NN)&(j<NN);s.G[j[k],i[k]]|=b
    def disques(s,p,r,b):
        g=np.arange(-r,r+.01,.4);a,c=np.meshgrid(g,g);k=a*a+c*c<=r*r;q=np.c_[a[k],c[k]]
        for i in range(0,len(p),4000): s.marque((p[i:i+4000,None]+q[None]).reshape(-1,2),b)
    def rond(s,x,y,r,b): s.disques(np.array([[x,y]]),r,b)
    def boite(s,n,m=0.,e=1):
        if n.startswith(PIED): r=(.8 if n[0] in 'as' else .3)+m;return -r,-r,r,r
        if n not in s.X.DI: return -.6-m,-.6-m,.6+m,.6+m
        a,b=s.X.DI[n][:2];return a[0]*e-m,a[1]*e-m,b[0]*e+m,b[1]*e+m
    def pts(s,n,m=0.,e=1):
        a,b,c,d=s.boite(n,m,e);u,v=np.meshgrid(np.linspace(a,c,int((c-a)/.4)+2),np.linspace(b,d,int((d-b)/.4)+2));return np.c_[u.ravel(),v.ravel()]
    def plein(s,n,q):
        b=VERT if n.startswith(('buisson','ca_buisson','rocher_0','souche')) else OBJ
        for e in np.unique(np.round(q[:,3],1)):
            k=np.round(q[:,3],1)==e;o=s.pts(n,0,e);z=q[k];c,d=np.cos(np.radians(z[:,2])),np.sin(np.radians(z[:,2]));x=z[:,0,None]+o[None,:,0]*c[:,None]-o[None,:,1]*d[:,None];y=z[:,1,None]+o[None,:,0]*d[:,None]+o[None,:,1]*c[:,None];s.marque(np.stack([x,y],-1).reshape(-1,2),b)
            if n.startswith(('arbre','sapin')): s.disques(z[:,:2],2.6,CIME)
    def sols(s,p):
        u,v=p[:,0]+1280,1280-p[:,1];i,j=np.floor(v).astype(int),np.floor(u).astype(int);f,g=v-i,u-j;h=s.X.H;return (h[i,j]*(1-g)+h[i,j+1]*g)*(1-f)+(h[i+1,j]*(1-g)+h[i+1,j+1]*g)*f
    def monde(s,n,x,y,t,m=0.,e=1): o=s.pts(n,m,e);c,d=math.cos(rad(t)),math.sin(rad(t));return np.c_[x+o[:,0]*c-o[:,1]*d,y+o[:,0]*d+o[:,1]*c]
    def ok(s,n,x,y,t,e=1,m=.3,non=OBJ|ROUTE|EAU|PT|VERT|LIEU,dz=None,liens=True):
        """None = refuse ; sinon la hauteur du pied"""
        if math.hypot(x-JX,y-JY)>JR-8: return None
        if n in LAMPES and any(math.hypot(a-x,b-y)<18 for a,b in s.lamp): return None
        p=s.monde(n,x,y,t,m,e);i,j=s.ij(p);g=s.G[j,i]
        if n in s.X.DI and s.X.DI[n][1][2]>2.6 and not n.startswith(('mo_','cl_','gu_lev')) : non|=CIME
        if (g&non).any(): return None
        c=s.boite(n,0,e);T=max(c[2]-c[0],c[3]-c[1])
        if liens and not n.startswith(('buisson','ca_buisson','ca_choux','ca_salades')) and (n not in s.X.DI or s.X.DI[n][1][2]*e>.42) and (g&LIEN).any(): return None      # pas sur un chemin de bot
        h=s.sols(np.array([[x+a,y+b] for a in(-.35,0,.35) for b in(-.35,0,.35)]) if n.startswith(PIED) else s.monde(n,x,y,t,0,e));a,b=float(h.min()),float(h.max())
        if b-a>(min(.6,.12+.13*T) if dz is None or n.startswith(PIED) else dz): return None
        if n.startswith(('arbre','sapin')): return a-.08
        if n=='bo_ble': return a-.02
        return a+(b-a)*(.3 if n.startswith(('gu_auto','gu_camion','break','tv_','pk_auto','fourgon','auto2','br_camion','sf_amb')) else .12)
    def met(s,n,x,y,t,sorte,e=1,z=None,**k):
        if z is None:
            z=s.ok(n,x,y,t,e,**k)
            if z is None: return False
        x,y,t,z,e=float(x),float(y),float(t),float(z),float(e) if e!=1 else 1
        if not s.X.met(n,x,y,t,0,e,True,z): return False
        i,j=s.ij(s.monde(n,x,y,t,0,e));cp=bool((s.G[j,i]&LIEN).any());s.coupes+=cp;s.blo[sorte]+=cp;s.plein(n,np.array([[x,y,t,e]],float));s.sorte[sorte]+=1;s.quoi[n].append((x,y))
        if n in LAMPES: s.lampes+=1;s.lamp.append((x,y))
        return True
    def loin(s,n,x,y,d): return all(math.hypot(a-x,b-y)>d for a,b in s.quoi[n]) and all(math.hypot(q[0]-x,q[1]-y)>d for q in s.X.C['inst'].get(n,[])[:400] if q[2]>-100)
    def vlieu(s,x,y): return float(s.dl[int(np.clip(round(1280-y),0,2560)),int(np.clip(round(x+1280),0,2560))])
    def veau(s,x,y): return float(s.de[int(np.clip(round(1280-y),0,2560)),int(np.clip(round(x+1280),0,2560))])
    def scene(s,x,y,cap,O,sorte,miroir=False,m=.25,z=None):
        """tout ou rien ; renvoie False ou le nombre d'objets"""
        c,d=math.cos(rad(cap)),math.sin(rad(cap));R=[]
        for o in O:
            n,u,v,t=o[:4];k=o[4] if len(o)>4 else {}
            if miroir: u,t=-u,-t
            X,Y=x+u*c-v*d,y+u*d+v*c;zz=z if z is not None and k.get('z') else s.ok(n,X,Y,t+cap,k.get('s',1),m=0. if k.get('sur') else m)
            if zz is None: s.rate=n;return False
            R.append((n,X,Y,(t+cap)%360,k.get('s',1),zz))
        for n,X,Y,t,e,zz in R: s.met(n,X,Y,t,sorte,e,zz)
        return len(R)
    def lampe(s,n,x,y,vers): return s.met(n,x,y,(vers+180 if n=='mo_potence' else vers+90)%360,'lampadaires')
    # ---- 1. carrefours
    def carrefours(s):
        R=[w for w in s.W if not w['rail'] and w['h']>=2.5];J=[]
        for w in R:
            for e in(0,-1):
                q=w['p'][e]
                for v in R:
                    if v is w: continue
                    d=np.hypot(*(v['p']-q).T);k=d.argmin()
                    if d[k]<7 and not v['f'][k]: J.append(v['p'][k])
            for v in R:                       # croisements en plein milieu
                if v['n']<=w['n']: continue
                d=np.hypot(*(v['p'][::4,None]-w['p'][None,::4]).transpose(2,0,1))
                while d.min()<4: a,b=np.unravel_index(d.argmin(),d.shape);(not v['f'][4*a] and not w['f'][4*b]) and J.append(v['p'][4*a]);d[max(0,a-8):a+9]=99
        C=[]
        for q in J:
            if math.hypot(*(q-[JX,JY]))<JR-25 and s.vlieu(*q)>2 and all(math.hypot(*(q-c))>16 for c in C): C.append(q)
        s.car=[];s.feux=[];JP=sorted(C,key=lambda q:(round(q[0]/7),q[1]));types=['mo_reverbere','mo_globes','mo_potence'];der=[]
        T=importlib.util.spec_from_file_location('tm',S+'mobilier/donnees/textes_mo.py');sys.path.insert(0,S+'mobilier/donnees');T_=importlib.util.module_from_spec(T);T.loader.exec_module(T_);PD=json.load(open(S+'mobilier/donnees/poteaux.json'));f=S+'final/etat/pret/m2_jeu.json';NO={q[0]:q[1:3] for q in json.load(open(f))['noms']}
        BR=[]
        for q in JP:
            B=[]
            for w in R:
                d=np.hypot(*(w['p']-q).T)
                if d.min()>7: continue
                k=d.argmin()
                for pas in(-1,1):
                    i=k
                    while 0<=i+pas<len(d) and d[i]<13: i+=pas
                    if d[i]>=10:
                        a=ang(*(w['p'][i]-q))
                        if all(ecart(a,b[0])>24 for b in B): B.append((a,w['h'],w['n'],w['p'][i]))
            if len(B)>=3: B.sort();BR.append((q,B))
        vieux=[(z[0],z[1]) for z in s.X.C['inst'].get('mo_feu',[]) if z[2]>-100]
        def place(q,B,b,n):   # au bord droit de la branche b, face a celui qui arrive
            u=rad(b[0]);h=max(z[1] for z in B if z is not b)
            for dx in(b[1]+1.9,b[1]+2.4,b[1]+3):
                for dr in(h+2.4,h+3.2,h+4.2,h+5.5,h+7,h+8.5,h+10):
                    p=(q[0]+dr*math.cos(u)-dx*math.sin(u),q[1]+dr*math.sin(u)+dx*math.cos(u),(b[0]+90)%360)
                    if s.ok(n,*p) is not None: return p
        CF=[]
        for q,B in BR:
            if sum(z[1]>=2.75 for z in B)<3 or max(z[1] for z in B)<3.2 or any(math.hypot(q[0]-x,q[1]-y)<60 for x,y in vieux): continue
            pl=[place(q,B,b,'mo_feu') for b in B]
            if all(pl): CF.append((len(B)*3+sum(z[1] for z in B)-s.vlieu(*q)/25,q,pl))
        s.cand_feux=len(CF)
        for _,q,pl in sorted(CF,key=lambda c:-c[0]):
            if len(s.feux)<4 and all(math.hypot(q[0]-x,q[1]-y)>220 for x,y in s.feux):
                for p in pl: s.met('mo_feu',*p,'feux tricolores')
                s.feux.append(tuple(q))
        s.PD,s.T_,s.NO=PD,T_,NO
        for ic,(q,B) in enumerate(BR):
            co=[]
            for i,b in enumerate(B):
                c=B[(i+1)%len(B)];g=(c[0]-b[0])%360;h=max(b[1],c[1])
                if g<38: continue
                co.append((g,b[0]+g/2,(h+1.9)/max(.3,math.sin(rad(min(g,180)/2)))))
            co.sort(key=lambda c:abs(c[0]-100));pr=[t for a,b,t in der if math.hypot(a-q[0],b-q[1])<150];n=min(types,key=lambda t:(pr.count(t),sum(z[2]==t for z in der)));pos=lambda a,d:(q[0]+d*math.cos(rad(a)),q[1]+d*math.sin(rad(a)));k=0
            for g,a,d in co[:3]:
                if k<2 and s.lampes<62:
                    for dd in(0,1,2.2,3.5):
                        if s.lampe(n,*pos(a,d+dd),a+180): k+=1;break
            if k: der.append((q[0],q[1],n))
            # panneau de direction : celui dont les fleches tombent juste ici
            best=s.fleches(q,B)
            if best and s.dirs<20:
                for g,a,d in co[::-1]:
                    if any(s.met(best[1],*pos(a+da,d+dd),best[2],'panneaux de direction') for dd in(0,.8,2,3.4) for da in(0,8,-8)): s.dirs+=1;break
            # le mobilier change d'un carrefour a l'autre
            g,a,d=co[0] if co else (0,0,0);var=[[('ca_banc',0,1.2,0),('mo_corbeille',1.7,1.2,0)],[('mo_jardiniere',-1.0,.8,0),('mo_jardiniere',1.0,.8,0)],[('dt_mur_p',-1.05,1.6,0),('dt_mur_p',1.05,1.6,0),('ca_banc',0,.5,0)],[('mo_lettres',-.8,.6,0),('mo_poubelle',.7,.6,0)],[('cm_bac',0,1.0,0)],[('gm_banc',0,1.4,0),('mo_jardiniere',-1.9,1.3,0)],[('ca_muret_2',-1.2,1.0,4),('ca_muret_2',1.2,1.0,-4),('mo_journaux',2.9,.7,0)]][ic%7]
            for g,a,d in co[1:]+co[:1]:
                if any(s.scene(*pos(a,d+dd),a-90,var,'mobilier de carrefour') for dd in(1.2,2.6,4.5)): break
            # stop : la branche qui debouche (sans vis-a-vis), sinon la plus petite ; pas la ou il y en a deja un
            if tuple(q) not in s.feux:
                seule=[b for b in B if all(ecart(b[0]+180,c[0])>32 for c in B if c is not b)] or [min(B,key=lambda b:b[1])]
                for b in(seule if len(B)>3 else sorted(seule,key=lambda b:b[1])[:1]):
                    u=rad(b[0]);x,y=q[0]+9*math.cos(u),q[1]+9*math.sin(u)
                    if not s.loin('mo_stop',x,y,14): s.deja=getattr(s,'deja',0)+1;continue
                    p=place(q,B,b,'mo_stop')
                    if p: s.met('mo_stop',*p,'stops')
                    else: s.sans=getattr(s,'sans',0)+1
            s.car.append(tuple(q))
    dirs=0
    def fleches(s,q,B):
        """le poteau dont les fleches (lieu, distance, cote) tombent juste en q : (note, nom, tour)"""
        best=None
        for P in s.PD:
            if not s.loin(P['nom'],*q,350): continue
            D=[]
            for i,dk,rot in P['L']:
                l=s.NO.get(s.T_.LIEUX[i]);d=math.hypot(l[0]-q[0],l[1]-q[1]) if l else 1e9
                if abs(d-(dk+1)*100)>max(80,TD[2]*d): break
                D.append((rot,ang(l[0]-q[0],l[1]-q[1]),abs(d-(dk+1)*100)/8))
            if len(D)<len(P['L']): continue
            t0=ang(sum(math.cos(rad(a-rot)) for rot,a,c in D),sum(math.sin(rad(a-rot)) for rot,a,c in D))
            for t in(t0,t0+8,t0-8):
                dv=[ecart(rot+t,a) for rot,a,c in D]
                if max(dv)<TD[3]: e=sum(dv)+sum(c for _,_,c in D);k=e/len(D)-8*len(D);best=min(best or (99,),(k,P['nom'],round(t)%360))
            for t in {round((b[0]-D[0][0]+k)%360) for b in B for k in(-10,-4,0,4,10)}:
                e=0
                for rot,a,c in D:
                    dv=ecart(rot+t,a);db=min(ecart(rot+t,b[0]) for b in B)
                    if dv>TD[0] or db>TD[1]: e=999;break
                    e+=dv+db+c
                if e<900 and (best is None or e/len(D)-8*len(D)<best[0]): best=(e/len(D)-8*len(D),P['nom'],t)
        return best
    def directions(s):
        """le reste des panneaux de direction : le long des routes, a la sortie des villes"""
        K=[k for k in s.bords(7,5.4) if 4<s.vlieu(*k[0]['p'][k[1]])<200];s.r.shuffle(K);K.sort(key=lambda k:-k[0]['h']);D=[(p[0],p[1]) for n in s.X.C['inst'] if n.startswith('mo_dir') for p in s.X.C['inst'][n] if p[2]>-100]
        for w,i,c in K:
            if s.dirs>=20: break
            x,y,_=s.ancre(w,i,c,w['h']+2.0)
            if any(math.hypot(a-x,b-y)<110 for a,b in D): continue
            b=s.fleches((x,y),[(w['th'][i],),(w['th'][i]+180,)])
            if b and s.met(b[1],x,y,b[2],'panneaux de direction'): D.append((x,y));s.dirs+=1
    def affiches(s):
        """12 grands panneaux publicitaires, le long des grandes routes"""
        K=s.bords(6,5.9);s.r.shuffle(K);K.sort(key=lambda k:k[0]['h']<3.2);D=[(p[0],p[1]) for p in s.X.C['inst'].get('ca_panneau',[]) if p[2]>-100];s.pub=0
        A_=[('ca_banc',-3.9,-.9,10),('ca_muret_3',3.9,.9,-6),('ca_lettres',3.6,-1.9,0),('mo_jardiniere',-3.6,-1.2,0),('ca_laitiers',3.5,-1.2,0),('rocher_2',-3.6,.3,40,dict(s=.5))]
        for ec,dp in((210,4.8),(210,6.6),(150,4.8),(150,6.6),(125,5.6)):
            for w,i,c in K:
                if s.pub>=12: return
                x,y,cap=s.ancre(w,i,c,w['h']+dp)
                if s.vlieu(x,y)<12 or any(math.hypot(a-x,b-y)<ec for a,b in D): continue
                for t in(cap+24,cap-24)[::1 if (s.pub+(c>0))%2 else -1]:
                    z=s.ok('ca_panneau',x,y,t,dz=.95)
                    if z is not None: break
                if z is None: continue
                z-=.1
                im=sorted(range(8),key=lambda k:(len(s.quoi['ca_affiche_duo_%d'%k]),(k*5+s.pub)%8));im=[k for k in im if s.loin('ca_affiche_duo_%d'%k,x,y,330)]
                if not im: continue
                s.met('ca_panneau',x,y,t%360,'panneaux publicitaires',z=z);s.met('ca_affiche_duo_%d'%im[0],x,y,t%360,'panneaux publicitaires',z=z);s.pub+=1;D.append((x,y));s.sc.append((x,y))
                o=A_[s.pub%6];s.scene(x,y,cap,[o],'panneaux publicitaires')
    def tris(s):
        """bacs de tri a 3 endroits de campagne, au bord d'une petite route"""
        K=[k for k in s.bords(7) if 25<s.vlieu(*k[0]['p'][k[1]])<170 and k[0]['h']<3.6];s.r.shuffle(K);D=[(p[0],p[1]) for n,l in s.X.C['inst'].items() if n.startswith(('rp_tri','rp_bac')) for p in l];n=0
        V=[[('rp_tri_rang',0,0,0),('rp_bacs_rang',5.6,.1,0)],[('rp_tri_vert',-1.7,0,0),('rp_tri_jaune',0,0,0),('rp_tri_bleu',1.7,0,0),('mo_benne',5.2,.4,0)],[('rp_tri_rang',0,0,0),('rp_bac_vert',4.2,0,0),('rp_bac_jaune',5.0,.05,0),('ca_banc',-5.2,.2,0)]]
        for w,i,c in K:
            if n>=3: return
            x,y,cap=s.ancre(w,i,c,w['h']+2.2)
            if any(math.hypot(a-x,b-y)<330 for a,b in D) or any(math.hypot(a-x,b-y)<26 for a,b in s.sc): continue
            if s.scene(x,y,cap,V[n],'bacs de tri'): n+=1;D.append((x,y));s.sc.append((x,y))
    # ---- 1 bis. entrees de ville
    def entrees(s):
        E=[];ty=['mo_globes','mo_potence','mo_reverbere'];nl={}
        for w in s.W:
            if w['rail'] or w['h']<2.7: continue
            v=np.array([s.vlieu(*p) for p in w['p']])>0
            for i in np.nonzero(v[1:]!=v[:-1])[0]:
                pas=1 if v[i+1] else -1;i0=i+(1 if pas>0 else 0);z=range(i0,min(max(i0+pas*46,-1),len(v)),pas)
                if len(z)>=34 and all(v[k] for k in z) and not any(w['f'][k] for k in z) and all(math.hypot(*(w['p'][i0]-e))>55 for e in E): E.append(w['p'][i0]);s.entree(w,i0,pas,len(E),nl,ty)
        s.ent=E
    def entree(s,w,i0,pas,ne,nl,ty):
        q=w['p'][i0];l=min(s.X.PL['nom'] if 0 else s.noms,key=lambda k:math.hypot(k[1]-q[0],k[2]-q[1]))[0];n=nl.setdefault(l,ty[len(nl)%3]);cote=1 if ne%2 else -1
        def pt(k,c,d): k=min(max(i0+pas*k,0),len(w['p'])-1);a=rad(w['th'][k]);return w['p'][k][0]-c*d*math.sin(a),w['p'][k][1]+c*d*math.cos(a),w['th'][k]-90*c
        def essai(ks,c,f):
            for k in ks:
                for dk in(0,1,-1,2,-2):
                    if f(*pt(k+dk,c,w['h']+1.9)): return True
        for z in((5,8,11),(27,30,24),(48,44,52))[:3 if ne%3 else 2]:
            if s.lampes<112: essai(z,cote,lambda x,y,v:s.lampe(n,x,y,v)) or essai(z,-cote,lambda x,y,v:s.lampe(n,x,y,v))
        # vitesse ou ecole, a droite de celui qui arrive, face a lui
        k=min(max(i0+pas*36,0),len(w['p'])-1);a=w['th'][k]+(0 if pas>0 else 180);dehors=a;sg='mo_s_enfants' if l=='DERNIER-RANG' else 'mo_s_vitesse'
        for kk in(36,37,40,38,32,34,28,44,20,24):
            x,y,_=pt(kk,pas,w['h']+1.9)
            if len(s.quoi['mo_s_vitesse'])<18 and s.loin(sg,x,y,110) and s.met(sg,x,y,(dehors+90)%360,'panneaux de route'): break
        for f,ks,nn in((('mo_borne',(3,4,6,7,9,11,13),"bouches d'incendie"),) if True else ())+(('mo_poubelle',(31,32,34,29,27,25,22,38),'poubelles'),):
            c=-cote if f=='mo_borne' else cote
            for kk in ks:
                x,y,v=pt(kk,c,w['h']+1.9)
                if len(s.quoi[f])<26 and s.loin(f,x,y,40) and s.met('mo_borne_j' if f=='mo_borne' and ne%4==0 else f,x,y,v+90,nn): break
        V=[[('ca_banc',0,.8,0),('mo_corbeille',1.7,.7,0)],[('mo_jardiniere',-1.2,.5,0),('mo_jardiniere',1.2,.5,0)],[('gm_banc',0,.9,0),('mo_lettres',2.0,.5,0)],[('dt_mur_c',-1.0,1.0,0),('dt_mur_c',1.01,1.0,0),('dt_pil_c',2.3,1.0,0,dict(sur=1)),('dt_pil_c',-2.3,1.0,0,dict(sur=1))]][ne%4]
        for kk in(15,16,18,20,12,36,38,21,23):
            x,y,v=pt(kk,-cote,w['h']+1.9)
            if s.scene(x,y,v+90,V,"mobilier d'entrée de ville"): break
    # ---- places le long des routes : (x,y,cap de scene,route,cote,indice)
    def bords(s,pas=9,lmin=0):
        O=[]
        for w in s.W:
            if w['rail'] or w['h']*2<lmin: continue
            for i in range(6,len(w['p'])-6,pas):
                if w['f'][max(0,i-14):i+14].any() or math.hypot(*(w['p'][i]-[JX,JY]))>JR-20: continue
                for c in(1,-1): O.append((w,i,c))
        return O
    def ancre(s,w,i,c,d): a=rad(w['th'][i]);return w['p'][i][0]-c*d*math.sin(a),w['p'][i][1]+c*d*math.cos(a),(w['th'][i]+(0 if c>0 else 180))%360
    def avant(s,O):  # le v le plus bas de la scene
        m=9
        for o in O:
            a,b,c,d=s.boite(o[0],0,(o[4] if len(o)>4 else {}).get('s',1));t=rad(o[3])
            for u,v in((a,b),(a,d),(c,b),(c,d)): m=min(m,o[2]+u*math.sin(t)+v*math.cos(t))
        return m
    # ---- 3. arrets de bus
    def bus(s):
        K=[(w,i,c) for w,i,c in s.bords(4,5.4) if 6<s.vlieu(*w['p'][i])<95];s.r.shuffle(K);K.sort(key=lambda k:-k[0]['h']);F=[(q[0],q[1]) for q in s.X.C['inst'].get('ca_abribus',[])+s.X.C['inst'].get('mo_s_bus',[])];s.bu=[]
        for ec,w,i,c in [(ec,*k) for ec in(230,180,140) for k in K]:
            if len(s.bu)>=9: break
            x,y,cap=s.ancre(w,i,c,w['h']+2.1+.5*(i%3))
            if any(math.hypot(a-x,b-y)<ec for a,b in F): continue
            k=len(s.bu);l=['mo_reverbere','mo_globes'][k%2];V=[[('mo_corbeille',-2.7,-.2,0),('mo_journaux',-3.7,-.1,0)],[('mo_poubelle',-2.7,-.2,0),('dt_valise',-1.1,-.9,20)],[('mo_corbeille',4.4,-.2,0),('er_velo',-3.0,.2,84)],[('mo_jardiniere',-2.8,.2,0),('mo_poubelle',4.2,.2,0)],[('mo_cabine',-3.4,.3,0),('mo_corbeille',-2.3,-.3,0)]][k%5]
            if s.scene(x,y,cap,[('ca_abribus',0,.4,0),('ca_banc',0,.7,0,dict(sur=1)),(('mo_s_bus','ca_arret')[k%2],3.1,-.7,0),(l,5.6,.2,0)]+V,'arrêts de bus',miroir=k%3==1): F.append((x,y));s.bu.append((x,y));s.sc.append((x,y))
    # ---- 5. les champs des grands vides
    def champs(s):
        V={v[0]:v[1:] for v in json.load(open(ICI+'vides.json'))};s.V=V;G_=dict(ble=('bo_ble',8.0,4.45,7,7,.75),verger2=('arbre_chene',7.,7.,5,5,1.4),tour2=('ca_tournesols',6.15,4.3,5,5,.75),tour=('ca_tournesols',6.15,4.3,5,5,.6),vigne=('ca_haricots',3.8,3.0,8,6,.5),verger=('arbre_chene',6.2,6.2,6,4,.9),foin=('botte_ronde',12,10.5,4,4,.5),potager=(('ca_choux','ca_salades'),7.2,4.5,3,4,.45))
        plan=json.load(open(ICI+'plan.json'));s.ch=[]
        for nv,quoi in plan:
            x0,y0,r=V[nv];n,dx,dy,NX,NY,dz=G_[quoi];best=(0,);gx=s.X.sol(x0+9,y0)-s.X.sol(x0-9,y0);gy=s.X.sol(x0,y0+9)-s.X.sol(x0,y0-9);d,c0,_,_=s.X.route(x0,y0);caps=[ang(-gy,gx) if math.hypot(gx,gy)>.5 else c0,c0]
            mou=quoi in('ble','vigne');non=OBJ|ROUTE|EAU|LIEU|(0 if mou else PT)
            for cap in caps:
                c,d=math.cos(rad(cap)),math.sin(rad(cap))
                for ox in range(-32,33,8):
                    for oy in range(-32,33,8):
                        L=[]
                        for a in range(NX):
                            for b in range(NY):
                                u=(a-(NX-1)/2)*dx;v=(b-(NY-1)/2)*dy;m=n if isinstance(n,str) else n[(a+b)%2];x,y=x0+ox+u*c-v*d,y0+oy+u*d+v*c
                                z=s.ok(m,x,y,cap,m=.05 if mou or quoi[:4]=='tour' else .3,non=non,dz=dz,liens=not mou);z is not None and L.append((a,b,m,x,y,z))
                        # le plus grand morceau d'un seul tenant, sans trou au milieu : rangs complets
                        if len(L)>best[0]: best=(len(L),cap,L)
            if best[0]<6: s.ch.append((nv,quoi,0));continue
            _,cap,L=best;k=0
            for a,b,m,x,y,z in L:
                j=s.r.random;t=cap+(180*(s.r.random()<.5) if quoi!='foin' else (90*(b%2)+8*j()-4));e=.40+.06*j() if quoi in('verger','verger2') else 1
                k+=s.met(m,x,y,t,'champs cultivés',e,z=z)
            s.ch.append((nv,quoi,k));s.pos_ch=getattr(s,'pos_ch',[])+[(x0,y0,quoi)]
            # l'outil du champ, au bout des rangs, du cote de la route
            X_=np.array([l[3:5] for l in L]);m_=X_.mean(0);k=s.X.TV.query(m_)[1];vr=s.X.V[k][:2]-m_;vr/=np.hypot(*vr)+1e-9
            O=dict(ble=[('rp_moissonneuse',0,0,-90),('bo_remorque',8.6,.2,0)],tour2=[('rp_tracteur',0,0,-90),('rp_futs',3.2,.4,0)],verger2=[('cm_charrette',0,0,0),('ca_echelle',3.0,0,0),('ca_cageots',4.4,0,12)],tour=[('ca_brouette',0,0,20),('ca_cageots',1.8,.2,0)],vigne=[('cm_charrette',0,0,0),('ca_cageots',2.8,0,10)],verger=[('ca_echelle',0,0,0),('ca_cageots',1.6,0,0),('ca_brouette',3.4,.2,20)],foin=[('rp_tracteur',0,0,-90),('bo_remorque',4.8,.1,0),('bo_ballots',10.2,.2,0)],potager=[('ca_cabanon_ocre',0,0,0),('ca_arrosoir',4.4,-2,0),('dt_bac',5.6,-1.4,0)])[quoi]
            for D in range(8,46,2):
                p=m_+vr*D
                if s.scene(p[0],p[1],ang(*vr)+90,O,'champs cultivés'): break
            if quoi in('ble','foin','verger','verger2','tour2'): s.enclos(X_,cap,'ca_cloture_a' if nv%2 else 'ca_cloture_b',3.4 if quoi!='ble' else 5.2)
    def enclos(s,P,cap,n,mg):
        """cloture autour d'un champ : trois morceaux de suite au moins, ouverte la ou passe un chemin"""
        c,d=math.cos(rad(cap)),math.sin(rad(cap));U=np.c_[P[:,0]*c+P[:,1]*d,-P[:,0]*d+P[:,1]*c];a,b=U.min(0)-mg,U.max(0)+mg;L=4.05 if n[-1]=='a' else 2.7
        for (x0,y0),(x1,y1),t in(((a[0],a[1]),(b[0],a[1]),0),((b[0],a[1]),(b[0],b[1]),90),((b[0],b[1]),(a[0],b[1]),180),((a[0],b[1]),(a[0],a[1]),270)):
            l=math.hypot(x1-x0,y1-y0);k=int(l//L);S_=[]
            for i in range(k+1):
                ok=None
                if i<k:
                    u=x0+(x1-x0)*(i+.5)*L/l;v=y0+(y1-y0)*(i+.5)*L/l;p=(u*c-v*d,u*d+v*c,(cap+t)%360);ok=s.ok(n,*p,m=-.06)
                if ok is not None: S_.append((p,ok));continue
                if len(S_)>=3:
                    for p,z in S_: s.met(n,*p,'clôtures de champ',z=z)
                S_=[]
    # ---- 6. scenes
    def scenes(s):
        sp=importlib.util.spec_from_file_location('sc_vieilles',S+'campagne/donnees/scenes.py');M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M);inst=s.X.C['inst'];nb=lambda n:len(inst.get(n,[])) or 999;Z={}
        for k,v in N.items(): Z[k]=dict(o=v['o'],b=v['b'],cle=v['cle'],ou=v['ou'],neuf=1)
        for q in M.SC:
            if q['fam'] in('station','pont') or q['nom']=="l'arrêt de bus": continue
            c=min((o[0] for o in q['obj'] if not o[0].startswith('arbre')),key=lambda n:(nb(n),-s.X.rayon(n)))
            if q['fam']=='panneau': continue
            if 0: c=[o[0] for o in q['obj'] if 'affiche' in o[0]][0]
            Z[q['nom']]=dict(o=q['obj'],b=q['bou'],cle=c,ou='eau' if q.get('eau') else None,neuf=0,pan=q['fam']=='panneau',haie=q['fam']=='haie')
        K=s.bords(8);P=np.array([w['p'][i] for w,i,c in K]);SV=[V_ for v,V_ in s.V.items() if v in AUTRES];lib=np.ones(len(P),bool);ordre=[]
        for a,b,c in SV: lib&=np.hypot(P[:,0]-a,P[:,1]-b)>c+4
        for tour in range(3):
            k=[n for n in Z if not(tour and Z[n].get('pan')) and not(tour==2 and not Z[n]['neuf'])];s.r.shuffle(k);k.sort(key=lambda n:-Z[n]['neuf']-2*bool(Z[n].get('pan')));ordre+=[(tour,n) for n in k]
        for tour,nom in ordre:
            z=Z[nom];O=[list(o[:4])+[dict(o[4]) if len(o)>4 else {}] for o in z['o']]
            # couleur la moins vue de chaque groupe
            for o in O:
                for g in GROUPES:
                    if o[0] in g: o[0]=min(g,key=lambda n:(len(s.quoi[n]),g.index(n)!=g.index(o[0])))
            deja=s.faites[nom]+[(q[0],q[1]) for q in inst.get(z['cle'],[]) if nb(z['cle'])<6 or (q[0],q[1]) in s.quoi[z['cle']]][:60];vm=s.avant(O);T=[]
            aut=np.array(s.sc+[(0,-9999)]);da=np.hypot(*(P[:,None]-aut[None]).transpose(2,0,1)).min(1);ds=np.hypot(*(P[:,None]-np.array(deja+[(0,-9999)])[None]).transpose(2,0,1)).min(1)
            for k in np.nonzero((da>34)&(ds>365)&lib)[0]:
                w,i,c=K[k];x,y=P[k];l=s.vlieu(x,y)
                if l<9 or (z['ou']=='eau' and s.veau(x,y)>60) or (z['ou']=='ville' and l>60) or (z['ou'] is None and z.get('pan') and w['h']<3.2): continue
                T.append((min(da[k],130)+.12*min(ds[k],800)+12*w['h']+((k*7919)%97)*.25,k))
            T.sort(reverse=True)
            for st,k in [(d,k) for d in(0,2.8,5.6) for _,k in T[:210]]:
                w,i,c=K[k];mi=bool((k+tour)%2);x,y,cap=s.ancre(w,i,c,w['h']+1.6-vm+(k%3)*.5+st);O2=[(o[0],o[1],o[2],o[3],dict(o[4],z=1) if 'affiche' in o[0] else {q:v for q,v in o[4].items() if q!='z'}) for o in O]
                za=None
                if z.get('pan'):
                    za=s.ok('ca_panneau',x,y,cap+O2[0][3]*(-1 if mi else 1))
                    if za is None: continue
                av=s.coupes
                if s.scene(x,y,cap,O2,'scènes neuves' if z['neuf'] else 'scènes connues',mi,z=za):
                    s.sc.append((x,y));s.faites[nom].append((x,y))
                    for u,v,m in z['b']:
                        for j in range(min(m,3)):
                            a=2.4*j+k;rr=0 if not j else 1.3;U=(-u if mi else u)+rr*math.cos(a);V=v+rr*math.sin(a);cc,dd=math.cos(rad(cap)),math.sin(rad(cap));s.met('ca_buisson_'+'abcd'[(k+j)%4],x+U*cc-V*dd,y+U*dd+V*cc,(k*37+j*101)%360,'buissons des scènes')
                    s.strict=False;break
            else: s.strict=False;s.nonpl=getattr(s,'nonpl',[])+[(tour,nom,getattr(s,'rate',''))]
    # ---- 2. le rythme : une route, un caractere
    def bord(s,w,c,d): a=np.radians(w['th']);return w['p']+c*d*np.c_[-np.sin(a),np.cos(a)]
    def marche(s,L,pas,i=0):
        """points a distance pas les uns des autres le long de la ligne L"""
        o=[(L[i],i)];j=i
        while j<len(L)-1:
            j+=1;d=np.hypot(*(L[j]-o[-1][0]))
            if d>=pas: a,b=L[j-1],L[j];e=(d-pas)/(np.hypot(*(b-a))+1e-9);o.append((b-(b-a)*min(1,e),j))
        return o
    def poteaux(s,nom):
        w=[q for q in s.W if q['n']==nom][0];R=[]
        for c in(1,-1):
            L=s.bord(w,c,w['h']+1.9);o=[];i=8
            while i<len(L)-6:
                for di in(0,2,-2,4,-4,6):
                    k=min(max(i+di,0),len(L)-1);q=L[k]
                    if not w['f'][max(0,k-6):k+7].any() and s.vlieu(*q)>3 and s.ok('mo_poteau',q[0],q[1],w['th'][k]) is not None: o.append(k);break
                i+=33
            cl=0
            for a,b in zip(o,o[1:]): p=np.linspace(L[a],L[b],30);gi,gj=s.ij(p);cl+=float(((s.G[gj.clip(0,NN-1),gi.clip(0,NN-1)]&CIME)>0).mean())
            R.append((len(o)-1.5*cl,c,L,o))
        _,c,L,o=max(R,key=lambda r:r[0]);av=None
        for k in o:
            z=s.ok('mo_poteau',*L[k],w['th'][k])
            if z is None or not s.met('mo_poteau',*L[k],w['th'][k],'poteaux électriques'): av=None;continue
            b=[round(float(L[k][0]),3),round(float(L[k][1]),3),round(z+.45,3),round(float(w['th'][k]),1)]
            if av and math.hypot(av[0]-b[0],av[1]-b[1])<43:
                p=np.linspace(av[:2],b[:2],30);gi,gj=s.ij(p)
                if not (s.G[gj,gi]&LIEU).any() and ((s.G[gj,gi]&CIME)>0).mean()<.4: s.X.PL['fils'].append([av,b,.75]);s.sorte['(travées de fils)']+=1
            av=b
    def arbres(s,nom,esp,pas,ech):
        w=[q for q in s.W if q['n']==nom][0];R=[]
        for c in(1,-1): L=s.bord(w,c,w['h']+2.7);o=[(q,i) for q,i in s.marche(L,pas) if not w['f'][max(0,i-8):i+9].any() and s.vlieu(*q)>4 and all(math.hypot(q[0]-a,q[1]-b)>13 for a,b in s.car) and s.ok(esp,q[0],q[1],0,m=.1) is not None and not s.cime(q)];R.append((len(o),c,o))
        for q,i in max(R,key=lambda r:r[0])[2]:
            if s.r.random()<.07: continue                    # un arbre manque de temps en temps
            s.met(esp,q[0],q[1],s.r.random()*360,"arbres d'alignement",round(ech*(.92+.16*s.r.random()),2))
    def cime(s,q): i,j=s.ij(np.array(q)[None]);return bool(s.G[j,i][0]&CIME)
    def suite(s,nom,mod,pas,longs,trous,d,sorte,bout=None,porte=None,maxi=99):
        w=[q for q in s.W if q['n']==nom][0];R=[]
        for c in(1,-1):
            L=s.bord(w,c,w['h']+d);M=s.marche(L,pas);R.append((sum(s.vlieu(*a)>3 and s.ok(mod,*((a+b)/2),ang(*(b-a)),m=-.06) is not None for (a,_),(b,_) in zip(M,M[1:])),c,M))
        _,c,M=max(R,key=lambda r:r[0]);k=2;r=s.r;tot=0
        while k<len(M)-3 and tot<maxi:
            L=r.choice(longs);S_=[]
            for j in range(k,min(k+L,len(M)-1)):
                (a,i),(b,_)=M[j],M[j+1];q=(a+b)/2;t=ang(*(b-a))+(0 if c>0 else 180)
                if w['f'][max(0,i-6):i+7].any() or s.vlieu(*q)<3 or any(math.hypot(q[0]-x,q[1]-y)<11 for x,y in s.car) or s.ok(mod,q[0],q[1],t,m=-.06) is None: break
                S_.append((q,t,a,b))
            if len(S_)>=3:
                for j,(q,t,a,b) in enumerate(S_):
                    m=porte if porte and len(S_)>=6 and j==len(S_)//2 and tot%3==0 and s.loin(porte,*q,120) else mod;v=s.variante(m,j)
                    if not s.met(v,q[0],q[1],t,sorte,m=-.12): s.met(mod,q[0],q[1],t,sorte,m=-.12)
                if bout:
                    for e in(S_[0][2],S_[-1][3]): s.sansl(bout,e) and s.X.met(bout,float(e[0]),float(e[1]),S_[0][1],0,1,True) and s.sorte.update([sorte])
                tot+=1
            k+=max(len(S_),1)+(r.choice(trous) if len(S_)>=3 else 0)
    def sansl(s,n,e): i,j=s.ij(s.monde(n,float(e[0]),float(e[1]),0,.1));return not (s.G[j,i]&LIEN).any()
    def variante(s,m,j): return {'dt_mur_p':('dt_mur_p','dt_mur_p','dt_mur_p_g'),'dt_mur_w':('dt_mur_w','dt_mur_w_h'),'dt_mur_b':('dt_mur_b','dt_mur_b_h','dt_mur_b','dt_mur_b_g')}.get(m,(m,))[j%len({'dt_mur_p':'abc','dt_mur_w':'ab','dt_mur_b':'abcd'}.get(m,'a'))]
    def rythme(s):
        s.strict=True;s.rythme_();s.strict=False
    def rythme_(s):
        for n in('nord','gare'): s.poteaux(n)
        for a in(('autoroute','arbre_erable',19,.8),('sud','arbre_peuplier',13,.85),('ecole','arbre_hetre',15,.72)): s.arbres(*a)
        P='murets de bord de route';C='clôtures de champ'
        s.suite('milieu','dt_mur_p',2.0,(6,8,10),(12,16,20),1.3,P,'dt_pil_p');s.suite('corniche','dt_mur_w',2.0,(5,7),(9,12),1.2,P,'dt_pil_w');s.suite('est','ca_cloture_a',4.05,(6,8,9),(5,7),1.7,C,None,'ca_barriere');s.suite('ecran','ca_cloture_b',2.7,(6,9),(8,11),1.5,C);s.suite('port','dt_mur_b',2.0,(6,8),(10,14),1.2,P,'dt_pil_b')
        faits={'nord','gare','autoroute','sud','ecole','milieu','corniche','est','ecran','port'};nr=0
        for w in sorted(s.W,key=lambda w:(-len(w['p']),w['n'])):
            if w['rail'] or w['n'] in faits or sum(s.vlieu(*p)>4 and math.hypot(*(p-[JX,JY]))<JR-10 for p in w['p'][::4])*4<42: continue
            nr+=1;k=nr%5;q=w['n']
            if k==0: s.arbres(q,('arbre_peuplier','arbre_bouleau','arbre_erable')[nr//5%3],14,.8)
            elif k in(1,3): s.suite(q,*(('ca_cloture_b',2.7) if k==1 else ('ca_cloture_a',4.05)),(5,7,8),(6,9),1.6,C,maxi=4)
            elif k==2: s.suite(q,'ca_muret_3',3.0,(3,4,5),(5,7),1.4,P,maxi=4)
            else: s.suite(q,'dt_mur_w',2.0,(5,7),(9,12),1.2,P,'dt_pil_w',maxi=3)
        s.nr=nr
    # ---- 7. des abris dans les grands champs
    def abris(s):
        inst=s.X.C['inst'];B=[]
        for n,l in inst.items():
            if n not in s.X.DI: continue
            a,b=s.X.DI[n][:2]
            if b[2]>=.95 and max(b[0]-a[0],b[1]-a[1])>=1.6 and not n.startswith(('buisson','ca_buisson','mo_fils','bo_ble','ca_tour')): B+=[(q[0],q[1]) for q in l if q[2]>-100]
        from scipy.spatial import cKDTree
        s.strict=True;T=cKDTree(np.array(B));TA=cKDTree(np.array([(q[0],q[1]) for n,l in inst.items() if n.startswith(('arbre','sapin')) for q in l]));neufs=[];noms=list(AB);dern=defaultdict(list);SV=[V_ for v,V_ in s.V.items() if v in AUTRES];G=[(x,y) for x in range(int(JX-JR),int(JX+JR),11) for y in range(int(JY-JR),int(JY+JR),11)];G.sort(key=lambda p:(p[0]*7919+p[1]*104729)%1009)
        for x,y in G:
            if math.hypot(x-JX,y-JY)>JR-25 or s.vlieu(x,y)<16 or s.veau(x,y)<5: continue
            if any(math.hypot(x-a,y-b)<r for a,b,r in SV) or T.query((x,y))[0]<17 or len(TA.query_ball_point((x,y),16))>5 or s.X.route(x,y)[0]<9 or any(math.hypot(x-a,y-b)<42 for a,b in neufs): continue
            if s.X.pente(x,y,4)>.2: continue
            gx=s.X.sol(x+4,y)-s.X.sol(x-4,y);gy=s.X.sol(x,y+4)-s.X.sol(x,y-4);cap=ang(-gy,gx) if math.hypot(gx,gy)>.3 else s.X.route(x,y)[1]
            for n in sorted(noms,key=lambda n:(len(dern[n]),noms.index(n))):
                if all(math.hypot(x-a,y-b)>170 for a,b in dern[n]) and s.scene(x,y,cap,AB[n],'abris des champs',m=.15): neufs.append((x,y));dern[n].append((x,y));break
        s.ab=neufs;s.strict=False
    def bilan(s):
        X=s.X;O={k:v for k,v in s.sorte.most_common()};n=sum(v for k,v in O.items() if k[0]!='(')
        print('ROUTES',n,'objets,',s.lampes,'lampadaires',Counter({k:len(s.quoi[k]) for k in('mo_reverbere','mo_globes','mo_potence')}),round(time.time()-s.t,1),'s');print(O);print('carrefours',len(s.car),'entrees',len(s.ent),'bus',len(s.bu),'feux',len(s.feux),'sur',s.cand_feux,'stops deja la',getattr(s,'deja',0),'sans place',getattr(s,'sans',0),'routes a caractere',s.nr,'pub',s.pub,'scenes',len(s.sc),'abris',len(s.ab),'liens de bots touches',s.coupes,dict(s.blo));print('champs',s.ch);print('non placees',[(a,b,c) for a,b,c in getattr(s,'nonpl',[]) if a==0][:20])
        try: json.dump(dict(objets=n,lampadaires=s.lampes,sortes=O,modeles={k:len(v) for k,v in s.quoi.items() if v},carrefours=[[round(float(a)),round(float(b))] for a,b in s.car],bus=s.bu,stations=s.sta,scenes={k:[[round(float(a)),round(float(b))] for a,b in v] for k,v in s.faites.items()},champs=s.ch),open(ICI+'compte.json','w'),ensure_ascii=False)
        except OSError: pass
def pose(X):
    a=A(X);a.noms=json.load(open(S+'final/etat/pret/m2_jeu.json'))['noms'];t=time.time()
    a.sta=[]
    for f in('carrefours','entrees','bus','directions','affiches','champs','tris','scenes','rythme','abris'): getattr(a,f)();print('  ',f,sum(a.sorte.values()),round(time.time()-a.t,1),'s')
    a.bilan()
