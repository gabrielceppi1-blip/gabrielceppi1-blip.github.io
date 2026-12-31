"""pose_routes.py : def pose(X) : lampadaires, panneaux, bancs aux carrefours et aux entrees, arrets de bus, 2 stations, champs, scenes, rythme des routes, abris. Deterministe. Bilan dans compte.json. Voir MEMO.md."""
import sys,os,json,math,random,time,importlib.util,numpy as np
from collections import Counter,defaultdict
from scipy.ndimage import distance_transform_edt as edt
ICI=os.path.dirname(os.path.abspath(__file__))+'/';S=ICI+'../../';sys.path.insert(0,ICI)
from scenes_routes import N,AB
JX,JY,JR=165.,70.,822.;RES=.5;X0,Y0=JX-834,JY-834;NN=int(1668/RES)
OBJ,ROUTE,EAU,PT,VERT,LIEU,CIME,LIEN=1,2,4,8,16,32,64,128
MONT={0,19,24,4,7,8};FORET={1,2,6,16}
rad=math.radians;ang=lambda dx,dy:math.degrees(math.atan2(dy,dx));ecart=lambda a,b:abs((a-b+180)%360-180)
GROUPES=[['ca_cabanon_bois','ca_cabanon_vert','ca_cabanon_rouge'],['ca_cabanon_bleu','ca_cabanon_ocre'],['break_bleu','tv_citadine','pk_auto'],['mr_barque','mr_barque2','lc_barque'],['ev_tente_b','ev_tente_a'],['gu_camion','gu_camion_b'],['gu_auto_b','gu_auto_a','gu_auto_c'],['gu_auto_e','gu_auto_d'],['dt_mur_p','dt_mur_c'],['pr_etal','pr_etal2'],['br_camion_b','br_camion'],['auto2_citadine_epave','auto2_berline_epave'],['ca_ruche_a','ca_ruche_c'],['dt_fut_a','dt_fut_b']]
class A:
    def __init__(s,X):
        s.X=X;s.t=time.time();s.G=np.zeros((NN,NN),'u1');s.sorte=Counter();s.quoi=defaultdict(list);s.lampes=0;s.r=random.Random(29);s.coupes=0;s.sc=[];s.faites=defaultdict(list);H=X.H;s.H=H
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
        s.sig=defaultdict(list)
    # ---- grille
    def ij(s,p): return ((p[...,0]-X0)/RES).astype(int),((p[...,1]-Y0)/RES).astype(int)
    def marque(s,p,b):
        i,j=s.ij(p);k=(i>=0)&(j>=0)&(i<NN)&(j<NN);s.G[j[k],i[k]]|=b
    def disques(s,p,r,b):
        g=np.arange(-r,r+.01,.4);a,c=np.meshgrid(g,g);k=a*a+c*c<=r*r;q=np.c_[a[k],c[k]]
        for i in range(0,len(p),4000): s.marque((p[i:i+4000,None]+q[None]).reshape(-1,2),b)
    def rond(s,x,y,r,b): s.disques(np.array([[x,y]]),r,b)
    def boite(s,n,m=0.,e=1):
        if n.startswith(('arbre','sapin')): r=.8+m;return -r,-r,r,r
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
    def ok(s,n,x,y,t,e=1,m=.3,non=OBJ|ROUTE|EAU|PT|VERT|LIEU,dz=None,liens=False):
        """None = refuse ; sinon la hauteur du pied"""
        if math.hypot(x-JX,y-JY)>JR-8: return None
        p=s.monde(n,x,y,t,m,e);i,j=s.ij(p);g=s.G[j,i]
        if n in s.X.DI and s.X.DI[n][1][2]>2.6 and not n.startswith(('mo_','cl_','gu_lev')) : non|=CIME
        if (g&non).any(): return None
        if liens and (g&LIEN).any(): return None
        h=s.sols(s.monde(n,x,y,t,0,e));a,b=float(h.min()),float(h.max());c=s.boite(n,0,e);T=max(c[2]-c[0],c[3]-c[1])
        if b-a>(min(.55,.12+.11*T) if dz is None else dz): return None
        if n.startswith(('arbre','sapin')): return a-.08
        return a+(b-a)*(.3 if n.startswith(('gu_auto','gu_camion','break','tv_','pk_auto','fourgon','auto2','br_camion','sf_amb')) else .12)
    def met(s,n,x,y,t,sorte,e=1,z=None,**k):
        if z is None:
            z=s.ok(n,x,y,t,e,**k)
            if z is None: return False
        if not s.X.met(n,x,y,t,0,e,True,z): return False
        i,j=s.ij(s.monde(n,x,y,t,0,e));s.coupes+=bool((s.G[j,i]&LIEN).any());s.plein(n,np.array([[x,y,t,e]],float));s.sorte[sorte]+=1;s.quoi[n].append((x,y))
        if n in('mo_reverbere','mo_globes','mo_potence'): s.lampes+=1
        return True
    def loin(s,n,x,y,d): return all(math.hypot(a-x,b-y)>d for a,b in s.quoi[n]) and all(math.hypot(q[0]-x,q[1]-y)>d for q in s.X.C['inst'].get(n,[])[:400])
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
        s.car=[];JP=sorted(C,key=lambda q:(round(q[0]/7),q[1]));types=['mo_reverbere','mo_globes','mo_potence'];der=[]
        T=importlib.util.spec_from_file_location('tm',S+'mobilier/donnees/textes_mo.py');sys.path.insert(0,S+'mobilier/donnees');T_=importlib.util.module_from_spec(T);T.loader.exec_module(T_);PD=json.load(open(S+'mobilier/donnees/poteaux.json'));f=S+'final/etat/pret/m2_jeu.json';NO={q[0]:q[1:3] for q in json.load(open(f))['noms']}
        for ic,q in enumerate(JP):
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
            if len(B)<3: continue
            B.sort();co=[]
            for i,b in enumerate(B):
                c=B[(i+1)%len(B)];g=(c[0]-b[0])%360;h=max(b[1],c[1])
                if g<38: continue
                co.append((g,b[0]+g/2,(h+1.35)/max(.3,math.sin(rad(min(g,180)/2)))))
            co.sort(key=lambda c:abs(c[0]-100));pr=[t for a,b,t in der if math.hypot(a-q[0],b-q[1])<150];n=min(types,key=lambda t:(pr.count(t),sum(z[2]==t for z in der)));pos=lambda a,d:(q[0]+d*math.cos(rad(a)),q[1]+d*math.sin(rad(a)));k=0
            for g,a,d in co[:3]:
                if k<2 and s.lampes<92:
                    for dd in(0,1,2.2,3.5):
                        if s.lampe(n,*pos(a,d+dd),a+180): k+=1;break
            if k: der.append((q[0],q[1],n))
            # panneau de direction : celui dont les fleches tombent juste ici
            best=None
            for P in PD:
                for t in range(0,360,6):
                    e=0
                    for i,dk,rot in P['L']:
                        nm=T_.LIEUX[i];l=NO.get(nm)
                        if l is None: e=999;break
                        D=math.hypot(l[0]-q[0],l[1]-q[1]);dv=ecart(rot+t,ang(l[0]-q[0],l[1]-q[1]));db=min(ecart(rot+t,b[0]) for b in B);an=(dk+1)*100
                        if dv>62 or db>16 or abs(D-an)>max(70,.3*D): e=999;break
                        e+=dv+db+abs(D-an)/8
                    if e<900 and s.loin(P['nom'],*q,350) and (best is None or e/len(P['L'])-8*len(P['L'])<best[0]): best=(e/len(P['L'])-8*len(P['L']),P['nom'],t)
            if best and ic%5!=4:
                for g,a,d in co[::-1]:
                    if any(s.met(best[1],*pos(a+da,d+dd),best[2],'panneaux de direction') for dd in(.6,2,3.4) for da in(0,8,-8)): break
            # le mobilier change d'un carrefour a l'autre
            g,a,d=co[0] if co else (0,0,0);var=[[('ca_banc',0,1.2,0),('mo_corbeille',1.7,1.2,0)],[('mo_jardiniere',-1.0,.8,0),('mo_jardiniere',1.0,.8,0)],[('dt_mur_p',-1.05,1.6,0),('dt_mur_p',1.05,1.6,0),('ca_banc',0,.5,0)],[('mo_lettres',-.8,.6,0),('mo_poubelle',.7,.6,0)],[('cm_bac',0,1.0,0)],[('gm_banc',0,1.4,0),('mo_jardiniere',-1.9,1.3,0)],[('mo_borne',-1.6,.4,0),('mo_borne',0,.6,0),('mo_borne',1.6,.4,0)]][ic%7]
            for g,a,d in co[1:]+co[:1]:
                if any(s.scene(*pos(a,d+dd),a-90,var,'mobilier de carrefour') for dd in(1.2,2.6,4.5)): break
            # stop : sur la plus petite branche, a droite, tourne vers celui qui arrive
            b=min(B,key=lambda b:b[1])
            if len(B)==3 and ic%3!=2 and s.loin('mo_stop',*q,20):
                u=rad(b[0]);dr=max(z[1] for z in B)+2.6;dx=b[1]+1.25;s.met('mo_stop',q[0]+dr*math.cos(u)-dx*math.sin(u),q[1]+dr*math.sin(u)+dx*math.cos(u),(b[0]+90)%360,'panneaux de route')
            s.car.append(tuple(q))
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
                if f(*pt(k,c,w['h']+1.3)): return True
        for z in((5,8,11),(27,30,24),(48,44,52))[:3 if ne%3 else 2]:
            if s.lampes<108: essai(z,cote,lambda x,y,v:s.lampe(n,x,y,v)) or essai(z,-cote,lambda x,y,v:s.lampe(n,x,y,v))
        # vitesse ou ecole, a droite de celui qui arrive, face a lui
        k=min(max(i0+pas*36,0),len(w['p'])-1);a=w['th'][k]+(0 if pas>0 else 180);dehors=a;sg='mo_s_enfants' if l=='DERNIER-RANG' else 'mo_s_vitesse'
        for kk in(36,40,32,20):
            x,y,_=pt(kk,pas,w['h']+1.2)
            if s.loin(sg,x,y,45) and s.met(sg,x,y,(dehors+90)%360,'panneaux de route'): break
        V=[[('ca_banc',0,.8,0),('mo_corbeille',1.7,.7,0)],[('mo_jardiniere',-1.2,.5,0),('mo_jardiniere',1.2,.5,0)],[('gm_banc',0,.9,0),('mo_lettres',2.0,.5,0)],[('dt_mur_c',-1.0,1.0,0),('dt_mur_c',1.01,1.0,0),('dt_pil_c',2.3,1.0,0,dict(sur=1)),('dt_pil_c',-2.3,1.0,0,dict(sur=1))]][ne%4]
        for kk in(15,18,12,36,21):
            x,y,v=pt(kk,-cote,w['h']+1.2)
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
        K=[(w,i,c) for w,i,c in s.bords(5,5.4) if 6<s.vlieu(*w['p'][i])<75];s.r.shuffle(K);K.sort(key=lambda k:-k[0]['h']);F=[(q[0],q[1]) for q in s.X.C['inst'].get('ca_abribus',[])+s.X.C['inst'].get('mo_s_bus',[])];s.bu=[]
        for w,i,c in K:
            if len(s.bu)>=10: break
            x,y,cap=s.ancre(w,i,c,w['h']+2.1)
            if any(math.hypot(a-x,b-y)<230 for a,b in F): continue
            k=len(s.bu);l=['mo_reverbere','mo_globes'][k%2];V=[[('mo_corbeille',-2.7,-.2,0),('mo_journaux',-3.7,-.1,0)],[('mo_poubelle',-2.7,-.2,0),('dt_valise',-1.1,-.9,20)],[('mo_corbeille',4.4,-.2,0),('er_velo',-3.0,.2,84)],[('mo_jardiniere',-2.8,.2,0),('mo_poubelle',4.2,.2,0)],[('mo_cabine',-3.4,.3,0),('mo_corbeille',-2.3,-.3,0)]][k%5]
            if s.scene(x,y,cap,[('ca_abribus',0,.4,0),('ca_banc',0,.7,0,dict(sur=1)),(('mo_s_bus','ca_arret')[k%2],3.1,-.7,0),(l,5.6,.2,0)]+V,'arrêts de bus',miroir=k%3==1): F.append((x,y));s.bu.append((x,y));s.sc.append((x,y))
    # ---- 4. stations
    def stations(s):
        st=[('ca_sol_station',0,2.15,0),('ca_kiosque',-.6,3.45,0)];A_=st+[('ca_pompes',-.6,-1.2,0),('ca_gasoline',7.5,-3.2,0),('ca_huiles',2.9,1.5,0),('break_bleu',-6.75,-2.4,90),('ca_banc',4.6,3.4,0)];B_=st+[('pp_pompe',-2.2,-1.2,0),('pp_pompe',1.4,-1.2,0),('fourgon',-6.6,-1.9,90),('pk_pneus',5.6,4.6,0),('dt_fut_a',3.4,3.4,0),('dt_fut_b',4.0,2.9,0),('ca_huiles',3.0,1.3,0)];P0=[(q[0],q[1]) for n in('ca_pompes','pp_totem') for q in s.X.C['inst'].get(n,[])];s.sta=[]
        for nom,O,ou in(('nord',A_,lambda x,y:y>330),('sud-est',B_,lambda x,y:x>330 and y<-60)):
            M=[]
            for w,i,c in s.bords(3,5.4):
                x,y,cap=s.ancre(w,i,c,w['h']+4.5)
                if not ou(x,y) or min(math.hypot(a-x,b-y) for a,b in P0)<300: continue
                a=rad(cap);X,Y=x-2.15*math.sin(a),y+2.15*math.cos(a);p=s.monde('ca_sol_station',X,Y,cap,.2);gi,gj=s.ij(p)
                if (s.G[gj,gi]&(OBJ|EAU|ROUTE|LIEU|CIME)).any(): continue
                h=s.sols(p);e=float(h.max()-h.min());av=float(h.max())+.03-float(s.sols(np.array([w['p'][i]]))[0])
                if e<.75 and abs(av)<.45: M.append((e+abs(av)+.02*bool((s.G[gj,gi]&PT).any()),x,y,cap,float(h.max())+.03,w['n'],e))
            if not M: print('  station',nom,': aucune place assez plate');continue
            e,x,y,cap,z,wn,ec=min(M);O=[(*o[:4],dict(z=1)) for o in O]
            if ec>.36: O.insert(1,('ca_sol_station',0,2.15,0,dict(z='bas')))
            c,d=math.cos(rad(cap)),math.sin(rad(cap))
            for o in O: s.met(o[0],x+o[1]*c-o[2]*d,y+o[1]*d+o[2]*c,(cap+o[3])%360,'stations-service',1,z-(.37 if o[4]['z']=='bas' else 0))
            for u in(-10.4,10.4): s.lampe('mo_potence' if nom=='nord' else 'mo_globes',x+u*c+1.4*d,y+u*d-1.4*c,cap-90) or s.lampe('mo_potence' if nom=='nord' else 'mo_globes',x+u*c-3*d,y+u*d+3*c,cap-90)
            if nom!='nord': any(s.met('pp_totem',x+u*c+1.8*d,y+u*d-1.8*c,cap+90,'stations-service') for u in(13,-13,15,-15))
            s.sta.append((round(x),round(y),wn,round(ec,2)));s.sc.append((x,y));P0.append((x,y))
    # ---- 5. les champs des grands vides
    def champs(s):
        V={v[0]:v[1:] for v in json.load(open(ICI+'vides.json'))};s.V=V;G_=dict(ble=('bo_ble',8.0,4.45,5,6,.6),tour=('ca_tournesols',6.15,4.3,5,5,.6),vigne=('ca_haricots',3.8,3.0,8,6,.5),verger=('arbre_chene',6.2,6.2,6,4,.9),foin=('botte_ronde',12,10.5,4,4,.4),potager=(('ca_choux','ca_salades'),7.2,4.5,3,4,.45))
        plan=[(5,'ble'),(9,'tour'),(10,'verger'),(11,'vigne'),(13,'potager'),(15,'verger'),(17,'foin'),(18,'ble'),(20,'potager'),(21,'vigne'),(22,'tour'),(23,'foin'),(12,'foin')];s.ch=[]
        for nv,quoi in plan:
            x0,y0,r=V[nv];n,dx,dy,NX,NY,dz=G_[quoi];best=(0,);gx=s.X.sol(x0+9,y0)-s.X.sol(x0-9,y0);gy=s.X.sol(x0,y0+9)-s.X.sol(x0,y0-9);d,c0,_,_=s.X.route(x0,y0);caps=[ang(-gy,gx) if math.hypot(gx,gy)>.5 else c0,c0]
            non=OBJ|ROUTE|EAU|LIEU|PT if quoi not in('ble','tour') else OBJ|ROUTE|EAU|LIEU
            for cap in caps:
                c,d=math.cos(rad(cap)),math.sin(rad(cap))
                for ox in range(-24,25,8):
                    for oy in range(-24,25,8):
                        L=[]
                        for a in range(NX):
                            for b in range(NY):
                                u=(a-(NX-1)/2)*dx;v=(b-(NY-1)/2)*dy;m=n if isinstance(n,str) else n[(a+b)%2];x,y=x0+ox+u*c-v*d,y0+oy+u*d+v*c
                                if s.ok(m,x,y,cap,m=.05 if quoi in('ble','tour') else .3,non=non,dz=dz) is not None: L.append((a,b,m,x,y))
                        # le plus grand morceau d'un seul tenant, sans trou au milieu : rangs complets
                        if len(L)>best[0]: best=(len(L),cap,L)
            if best[0]<6: s.ch.append((nv,quoi,0));continue
            _,cap,L=best;k=0
            for a,b,m,x,y in L:
                j=s.r.random;t=cap+(180*(s.r.random()<.5) if quoi!='foin' else (90*(b%2)+8*j()-4));e=.40+.06*j() if quoi=='verger' else 1
                k+=s.met(m,x,y,t,'champs cultivés',e,m=.0,non=non,dz=dz)
            s.ch.append((nv,quoi,k));s.pos_ch=getattr(s,'pos_ch',[])+[(x0,y0,quoi)]
            # l'outil du champ, au bout des rangs, du cote de la route
            X_=np.array([l[3:5] for l in L]);m_=X_.mean(0);k=s.X.TV.query(m_)[1];vr=s.X.V[k][:2]-m_;vr/=np.hypot(*vr)+1e-9
            O=dict(ble=[('bo_tracteur',0,0,0),('bo_remorque',5.6,.2,0)],tour=[('ca_brouette',0,0,20),('ca_cageots',1.8,.2,0)],vigne=[('cm_charrette',0,0,0),('ca_cageots',2.8,0,10)],verger=[('ca_echelle',0,0,0),('ca_cageots',1.6,0,0),('ca_brouette',3.4,.2,20)],foin=[('bo_remorque',0,0,0),('bo_ballots',5.2,.2,0)],potager=[('ca_cabanon_ocre',0,0,0),('ca_arrosoir',4.4,-2,0),('dt_bac',5.6,-1.4,0)])[quoi]
            for D in range(8,46,2):
                p=m_+vr*D
                if s.scene(p[0],p[1],ang(*vr)+90,O,'champs cultivés'): break
    # ---- 6. scenes
    def scenes(s):
        sp=importlib.util.spec_from_file_location('sc_vieilles',S+'campagne/donnees/scenes.py');M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M);inst=s.X.C['inst'];nb=lambda n:len(inst.get(n,[])) or 999;Z={}
        for k,v in N.items(): Z[k]=dict(o=v['o'],b=v['b'],cle=v['cle'],ou=v['ou'],neuf=1)
        for q in M.SC:
            if q['fam'] in('station','pont') or q['nom']=="l'arrêt de bus": continue
            c=min((o[0] for o in q['obj'] if not o[0].startswith('arbre')),key=lambda n:(nb(n),-s.X.rayon(n)))
            if q['fam']=='panneau': c=[o[0] for o in q['obj'] if 'affiche' in o[0]][0]
            Z[q['nom']]=dict(o=q['obj'],b=q['bou'],cle=c,ou='eau' if q.get('eau') else None,neuf=0,pan=q['fam']=='panneau',haie=q['fam']=='haie')
        K=s.bords(8);P=np.array([w['p'][i] for w,i,c in K]);SV=[[V_[0],V_[1],V_[2]*.9] for v,V_ in s.V.items() if v in MONT|FORET];ordre=[]
        for tour in range(3):
            k=[n for n in Z if not(tour and Z[n].get('pan')) and not(tour==2 and not Z[n]['neuf'])];s.r.shuffle(k);k.sort(key=lambda n:-Z[n]['neuf']);ordre+=[(tour,n) for n in k]
        for tour,nom in ordre:
            z=Z[nom];O=[list(o[:4])+[dict(o[4]) if len(o)>4 else {}] for o in z['o']]
            # couleur la moins vue de chaque groupe
            for o in O:
                for g in GROUPES:
                    if o[0] in g: o[0]=min(g,key=lambda n:(len(s.quoi[n]),g.index(n)!=g.index(o[0])))
            deja=s.faites[nom]+[(q[0],q[1]) for q in inst.get(z['cle'],[]) if nb(z['cle'])<6 or (q[0],q[1]) in s.quoi[z['cle']]][:60];vm=s.avant(O);T=[]
            aut=np.array(s.sc+[(0,-9999)]);da=np.hypot(*(P[:,None]-aut[None]).transpose(2,0,1)).min(1);ds=np.hypot(*(P[:,None]-np.array(deja+[(0,-9999)])[None]).transpose(2,0,1)).min(1)
            for k in np.nonzero((da>40)&(ds>365))[0]:
                w,i,c=K[k];x,y=P[k];l=s.vlieu(x,y)
                if l<9 or (z['ou']=='eau' and s.veau(x,y)>60) or (z['ou']=='ville' and l>60) or (z['ou'] is None and z.get('pan') and w['h']<3.2): continue
                T.append((min(da[k],130)+.12*min(ds[k],800)+12*w['h']+((k*7919)%97)*.25,k))
            T.sort(reverse=True)
            for _,k in T[:170]:
                w,i,c=K[k];mi=bool((k+tour)%2);x,y,cap=s.ancre(w,i,c,w['h']+1.0-vm+(k%3)*.5);O2=[(o[0],o[1],o[2],o[3],dict(o[4],z=1) if 'affiche' in o[0] else {q:v for q,v in o[4].items() if q!='z'}) for o in O]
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
                    break
            else: s.nonpl=getattr(s,'nonpl',[])+[(tour,nom,getattr(s,'rate',''))]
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
            L=s.bord(w,c,w['h']+1.5);o=[];i=8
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
        for c in(1,-1): L=s.bord(w,c,w['h']+2.7);o=[(q,i) for q,i in s.marche(L,pas) if not w['f'][max(0,i-8):i+9].any() and s.vlieu(*q)>4 and all(math.hypot(q[0]-a,q[1]-b)>13 for a,b in s.car) and s.ok(esp,q[0],q[1],0,m=.5) is not None and not s.cime(q)];R.append((len(o),c,o))
        for q,i in max(R,key=lambda r:r[0])[2]:
            if s.r.random()<.07: continue                    # un arbre manque de temps en temps
            s.met(esp,q[0],q[1],s.r.random()*360,"arbres d'alignement",round(ech*(.92+.16*s.r.random()),2))
    def cime(s,q): i,j=s.ij(np.array(q)[None]);return bool(s.G[j,i][0]&CIME)
    def suite(s,nom,mod,pas,longs,trous,d,sorte,bout=None,porte=None,maxi=99):
        w=[q for q in s.W if q['n']==nom][0];R=[]
        for c in(1,-1):
            L=s.bord(w,c,w['h']+d);M=s.marche(L,pas);R.append((sum(s.vlieu(*a)>3 and s.ok(mod,*((a+b)/2),ang(*(b-a)),m=0) is not None for (a,_),(b,_) in zip(M,M[1:])),c,M))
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
                    for e in(S_[0][2],S_[-1][3]): s.X.met(bout,float(e[0]),float(e[1]),S_[0][1],0,1,True) and s.sorte.update([sorte])
                tot+=1
            k+=max(len(S_),1)+(r.choice(trous) if len(S_)>=3 else 0)
    def variante(s,m,j): return {'dt_mur_p':('dt_mur_p','dt_mur_p','dt_mur_p_g'),'dt_mur_w':('dt_mur_w','dt_mur_w_h'),'dt_mur_b':('dt_mur_b','dt_mur_b_h','dt_mur_b','dt_mur_b_g')}.get(m,(m,))[j%len({'dt_mur_p':'abc','dt_mur_w':'ab','dt_mur_b':'abcd'}.get(m,'a'))]
    def rythme(s):
        for n in('nord','gare'): s.poteaux(n)
        for a in(('autoroute','arbre_erable',19,.8),('sud','arbre_peuplier',13,.85),('ecole','arbre_hetre',15,.72)): s.arbres(*a)
        P='murets de bord de route';C='clôtures de champ'
        s.suite('milieu','dt_mur_p',2.0,(6,8,10),(12,16,20),1.3,P,'dt_pil_p');s.suite('corniche','dt_mur_w',2.0,(5,7),(9,12),1.2,P,'dt_pil_w');s.suite('est','ca_cloture_a',4.05,(6,8,9),(5,7),1.7,C,None,'ca_barriere');s.suite('ecran','ca_cloture_b',2.7,(6,9),(8,11),1.5,C);s.suite('port','dt_mur_b',2.0,(6,8),(10,14),1.2,P,'dt_pil_b')
        for q in('p49','p55','p28','p15','p63','p2','p78','p9'): s.suite(q,*(('ca_cloture_b',2.7) if int(q[1:])%2 else ('ca_cloture_a',4.05)),(5,7,8),(6,9),1.6,C,maxi=3)
        for q in('p8','p19','p31','p67','p76','p1'): s.suite(q,'ca_muret_3',3.0,(3,4),(5,7),1.4,P,maxi=2)
    # ---- 7. des abris dans les grands champs
    def abris(s):
        inst=s.X.C['inst'];B=[]
        for n,l in inst.items():
            if n not in s.X.DI: continue
            a,b=s.X.DI[n][:2]
            if b[2]>=.95 and max(b[0]-a[0],b[1]-a[1])>=1.6 and not n.startswith(('buisson','ca_buisson','mo_fils','bo_ble','ca_tour')): B+=[(q[0],q[1]) for q in l if q[2]>-100]
        from scipy.spatial import cKDTree
        T=cKDTree(np.array(B));TA=cKDTree(np.array([(q[0],q[1]) for n,l in inst.items() if n.startswith(('arbre','sapin')) for q in l]));neufs=[];noms=list(AB);dern=defaultdict(list);SV=[V_ for v,V_ in s.V.items() if v in MONT|FORET];G=[(x,y) for x in range(int(JX-JR),int(JX+JR),11) for y in range(int(JY-JR),int(JY+JR),11)];G.sort(key=lambda p:(p[0]*7919+p[1]*104729)%1009)
        for x,y in G:
            if math.hypot(x-JX,y-JY)>JR-25 or s.vlieu(x,y)<16 or s.veau(x,y)<5: continue
            if any(math.hypot(x-a,y-b)<r for a,b,r in SV) or T.query((x,y))[0]<17 or len(TA.query_ball_point((x,y),16))>5 or s.X.route(x,y)[0]<9 or any(math.hypot(x-a,y-b)<42 for a,b in neufs): continue
            if s.X.pente(x,y,4)>.2: continue
            gx=s.X.sol(x+4,y)-s.X.sol(x-4,y);gy=s.X.sol(x,y+4)-s.X.sol(x,y-4);cap=ang(-gy,gx) if math.hypot(gx,gy)>.3 else s.X.route(x,y)[1]
            for n in sorted(noms,key=lambda n:(len(dern[n]),noms.index(n))):
                if all(math.hypot(x-a,y-b)>170 for a,b in dern[n]) and s.scene(x,y,cap,AB[n],'abris des champs',m=.15): neufs.append((x,y));dern[n].append((x,y));break
        s.ab=neufs
    def bilan(s):
        X=s.X;O={k:v for k,v in s.sorte.most_common()};n=sum(v for k,v in O.items() if k[0]!='(')
        print('ROUTES',n,'objets,',s.lampes,'lampadaires',Counter({k:len(s.quoi[k]) for k in('mo_reverbere','mo_globes','mo_potence')}),round(time.time()-s.t,1),'s');print(O);print('carrefours',len(s.car),'entrees',len(s.ent),'bus',len(s.bu),'stations',s.sta,'scenes',len(s.sc),'abris',len(s.ab),'liens de bots touches',s.coupes);print('champs',s.ch);print('non placees',[(a,b,c) for a,b,c in getattr(s,'nonpl',[]) if a==0][:20])
        try: json.dump(dict(objets=n,lampadaires=s.lampes,sortes=O,modeles={k:len(v) for k,v in s.quoi.items() if v},carrefours=[[round(float(a)),round(float(b))] for a,b in s.car],bus=s.bu,stations=s.sta,scenes={k:[[round(float(a)),round(float(b))] for a,b in v] for k,v in s.faites.items()},champs=s.ch),open(ICI+'compte.json','w'),ensure_ascii=False)
        except OSError: pass
def pose(X):
    a=A(X);a.noms=json.load(open(S+'final/etat/pret/m2_jeu.json'))['noms'];t=time.time()
    for f in('carrefours','entrees','stations','bus','champs','scenes','rythme','abris'): getattr(a,f)();print('  ',f,sum(a.sorte.values()),round(time.time()-a.t,1),'s')
    a.bilan()
