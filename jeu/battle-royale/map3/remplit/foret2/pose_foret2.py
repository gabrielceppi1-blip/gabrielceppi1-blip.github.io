"""pose_foret2.py : deux bois neufs (LE BOIS DE LA DOUCE a l'ouest, LE BOIS DES GUETTEURS entre la grande montagne et le chalet) et les couloirs de buissons entre les montagnes et la grande foret.
def pose(X) : meme moteur que foret/pose_foret.py (importe, pas modifie). On AJOUTE seulement. Ecrit plan_douce/, plan_monts/ (lus par sol.py) et coffres.json."""
import os,sys,json,math,numpy as np
from time import time
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../foret',D+'/..',D]
from outil import *
import pose_foret as F;F.D=D      # le moteur ne peut plus rien ecrire dans remplit/foret
from interdits import interdit
ZG=(-660,985,-560,880);edt=F.edt;ar=lambda n:n.startswith(('arbre','sapin'))
BOIS=dict(      # taches (x, y, rayon) ; clairieres ; alt = hauteur ou les sapins prennent le dessus
 douce=dict(Z=(-655,-475,225,440),taches=[(-556,296,33),(-590,300,26),(-530,276,20),(-566,352,24),(-548,378,24),(-552,400,17),(-614,300,15)],clair=[(-559,347,11.5),(-553,293,8.5)],alt=(35,8),nb=760,g=71),
 monts=dict(Z=(665,890,-255,-60),taches=[(742,-189,20),(768,-203,20),(794,-214,22),(748,-128,25),(775,-138,29),(808,-134,29),(834,-158,23),(804,-162,20)],clair=[(795,-216,10.),(837,-168,8.)],alt=(28.5,3),nb=820,g=72))
def monde(X):
    """tout ce qu'il faut savoir de la map, une seule fois ; les bois en decoupent un morceau"""
    o=F.fenetre(X,*ZG);x0,x1,y0,y1=ZG;m=o['dur']
    for x,y,r,n in X.neufs:
        if ar(n) or n.startswith(('buisson','souche','rocher_0')): continue
        k=int(r+9);i,j=int(round(y1-y)),int(round(x-x0));a,b,c,d=max(0,i-k),i+k+1,max(0,j-k),j+k+1
        if b>0 and d>0 and a<m.shape[0] and c<m.shape[1]: s=m[a:b,c:d];u,v=np.ogrid[a:a+s.shape[0],c:c+s.shape[1]];np.minimum(s,np.hypot(v+x0-x,y1-u-y)-r,out=s)
    o['lieu']=edt(~np.load(S+'remplit/routes/lieu.npz')['L'][R_-y1:R_-y0+1,x0+R_:x1+R_+1]);o['int']=interdit(ZG,X);o.update(x0=x0,y1=y1);return o
class Place(F.Scene):
    """comme Scene ; un objet va a l'endroit le plus PLAT autour de sa place, pose au ras du point le plus bas (il s'enfonce, il ne flotte jamais)"""
    def met(s,n,u,v,a,dz=0.,e=1,marge=.25,force=False):
        p,q=s.X.DI[n][:2]
        L=[]
        for r in(0,.8,1.6,2.4,3.2,4.2,5.2,6.4,7.6,9.,10.5):
            for k in range(1 if r==0 else 12):
                x,y=s.pt(u+r*math.cos(k*.524),v+r*math.sin(k*.524))
                if not s.X.libre(x,y,min(s.X.rayon(n)*e,4.),marge): continue
                for t in(a,a+35,a-35):
                    c,d=math.cos(math.radians(t+s.cap)),math.sin(math.radians(t+s.cap));pt=[(x+e*(i*c-j*d),y+e*(i*d+j*c)) for i in np.linspace(p[0],q[0],5) for j in np.linspace(p[1],q[1],5)]
                    if s.loin(*zip(*pt)).min()<1.: continue      # jamais sur le sentier
                    z=[s.X.sol(*w) for w in pt];L.append((max(z)-min(z)+.03*r+.05*(t!=a),x,y,t,min(z)))
        if not L: s.rates.append(n);return None
        _,x,y,t,z=min(L);s.X.met(n,x,y,t+s.cap,dz+.03,e,True,z);s.faits.append((n,x,y));return x,y
def cache(s,u,v):
    """la premiere place libre pour un coffre autour de (u, v)"""
    for r in np.arange(0,8,.6):
        for k in range(1 if r==0 else 12):
            x,y=s.pt(u+r*math.cos(k*.524),v+r*math.sin(k*.524))
            if s.X.libre(x,y,.7,.3) and s.X.pente(x,y,1)<.16: return x,y
    return s.pt(u,v)
def bois(X,W,nom,B,coffre,cpt):
    g=np.random.default_rng(B['g']);Z=B['Z'];s=np.s_[ZG[3]-Z[3]:ZG[3]-Z[2]+1,Z[0]-ZG[0]:Z[1]-ZG[0]+1];o={k:v[s] for k,v in W.items() if getattr(v,'ndim',0)==2};o.update(x0=Z[0],y1=Z[3]);sh=o['H'].shape;yy,xx=np.mgrid[:sh[0],:sh[1]];gx,gy=xx+Z[0],Z[3]-yy;at=lambda f,*p:F.at(o,f,*p)
    ok=(o['voie']>3.7)&(o['dur']>3)&(o['eau']>2)&(o['pente']<.8)&(o['lieu']>2)&(o['cercle']>-10)&(o['int']>3);deja=F.arbres_la(X,Z);dd=F.cKDTree(deja).query(np.stack([gx,gy],-1).reshape(-1,2))[0].reshape(sh)
    f=np.max([(1-np.hypot(gx-x,gy-y)/(r*(1+.14*np.sin(2*np.arctan2(gy-y,gx-x)+x)+.09*np.sin(5*np.arctan2(gy-y,gx-x)+y))))*r for x,y,r in B['taches']],0)      # metres depuis la lisiere, vers le coeur
    C=B['clair'];cout=1+2.2*np.clip(F.bruit(g,sh,9)+.6,0,2)+60*(o['dur']<1.5)+70*(dd<2.6)+25*np.clip(o['pente']-.35,0,1)+12*(o['voie']<.8)+60*(o['eau']<1.5);bv=lambda *p:F.bord_voie(o,p);ch=lambda *P:[F.chemin(o,cout,a,b) for a,b in zip(P[:-1],P[1:])]
    c1,c2=C[0][:2],C[1][:2];s_=[ch(bv(-562,338),c1,(-566,404)),ch(bv(-545,318),c2,(-592,281))] if nom=='douce' else [ch((725,-172),(758,-196),c1,bv(793,-196)),ch(bv(778,-170),c2,(801,-136),bv(792,-106))]
    SE=[np.concatenate([p if i==0 else p[1:] for i,p in enumerate(q)]) for q in s_];ds=np.min([F.dist_a(o,p) for p in SE],0);cl=np.min([np.hypot(gx-x,gy-y)-r*(1+.13*np.sin(3*np.arctan2(gy-y,gx-x)+x)) for x,y,r in C],0)
    cap=lambda c,q:math.degrees(math.atan2(q[1]-c[1],q[0]-c[0]));RU=np.array([[4000.,4000.],[4001.,4000.]]);debut=len(X.neufs);S1=Place(X,c1,cap(c1,s_[0][0][-6]));S2=Place(X,c2,cap(c2,s_[1][0][-6]));S1.loin=S2.loin=lambda x,y:at(ds,x,y)      # u = vers l'entree du sentier
    if nom=='douce':      # ---- le camp des bucherons
        S1.met('bd_troncs',-7.2,3.4,80);S1.met('bo_remorque',2.6,7.6,12);S1.met('ca_buches',-8.6,-3.6,85);S1.met('ev_tente_b',-3.2,-8.0,30);f_=S1.met('ev_feu',1.2,-3.4,0)
        if f_: [S1.met(n,1.2+2.1*math.cos(b),-3.4+2.1*math.sin(b),math.degrees(b)+90,marge=.1) for n,b in(('ev_rondin_a',2.2),('ev_rondin_b',4.4))]
        S1.met('ca_billot',5.2,2.4,200);S1.met('bd_billots',6.6,-3.0,40);S1.met('dt_outils',4.2,3.8,10);S1.met('ca_tonneau',-5.6,-4.8,0)
        for _ in range(22): an,r=g.uniform(0,6.28),g.uniform(4.5,16);x,y=c1[0]+r*math.cos(an),c1[1]+r*math.sin(an);(X.libre(x,y,.55,.5) and at(ds,x,y)>1.6 and X.met('souche_1',x,y,g.uniform(0,360),-.06,round(float(g.uniform(.7,1.1)),2),True))
        coffre(*cache(S1,-9.6,4.2),S1.cap+180,'LE BOIS DE LA DOUCE')
        # ---- la source : le vieux puits, ses pierres, et le filet de pierres qui descend au fosse
        p=S2.met('rp_puits',-1.6,1.2,0);S2.met('ca_banc',2.4,3.6,200);S2.met('dt_seau',.2,2.4,30)
        for k in range(9): an=k*.7+g.uniform(-.2,.2);r=g.uniform(2.6,3.6);q=S2.pt(-1.6+r*math.cos(an),1.2+r*math.sin(an));(at(ds,*q)>1.3 and X.libre(*q,.5,.05) and X.met('rocher_1' if k%3==0 else 'rocher_0',*q,g.uniform(0,360),-.12,round(float(g.uniform(.45,.85)),2),True))
        for u,v in((-4.6,-.6),(-3.9,-2.),(-5.2,2.6)): S2.met('lc_roseaux',u,v,g.uniform(0,360),-.05,.7,.05)
        if p:
            Hs=F.gaussian_filter(o['H'],4);q=np.array(p,float)-[0,0];L=[q.copy()];di=np.zeros(2)
            for k in range(60):
                i,j=int(round(Z[3]-q[1])),int(round(q[0]-Z[0]));gr=np.array([-(Hs[i,j+2]-Hs[i,j-2]),Hs[i+2,j]-Hs[i-2,j]]);di=.55*di+gr/(np.linalg.norm(gr)+1e-6);di+=.3*np.array([-di[1],di[0]])*math.sin(k*.5);di/=np.linalg.norm(di);q=q+di*1.5
                if at(o['voie'],*q)<2.5 or at(f,*q)<-5 or k>3 and at(o['dur'],*q)<1.5: break
                L.append(q.copy())
            if len(L)>4: RU=np.array(L)
            for k in range(4): e_=RU[-1]+g.uniform(-1.7,1.7,2);X.met('lc_roseaux',*e_,g.uniform(0,360),-.06,round(float(g.uniform(.6,.9)),2),True)      # la mare ou il se perd
            for a,b in zip(RU[2:-1],RU[3:]):
                t=(b-a)/1.5;nv=np.array([-t[1],t[0]])
                for w in(g.uniform(-.4,.4),g.uniform(.9,1.5),-g.uniform(.9,1.5)):
                    x,y=a+t*g.uniform(0,1.5)+nv*w
                    if at(ds,x,y)>1.5 and at(o['bot'],x,y)>1.2 and at(dd,x,y)>1.: X.met('rocher_0',x,y,g.uniform(0,360),-.12,round(float(g.uniform(.4,.7) if abs(w)>.8 else g.uniform(.2,.38)),2),True)
    else:                 # ---- le bivouac des guetteurs, cache sous les arbres
        S1.met('rp_tente_b',-4.6,2.6,90);S1.met('rp_jeep',4.6,5.6,250);f_=S1.met('ev_feu',2.6,-2.6,0)
        if f_: [S1.met(n,2.6+2.1*math.cos(b),-2.6+2.1*math.sin(b),math.degrees(b)+90,marge=.1) for n,b in(('ev_rondin_b',2.6),('ev_caisse',4.6))]
        S1.met('gu_caisses',-2.6,-5.4,95);S1.met('gu_sacs_c',7.4,-1.2,90);S1.met('ca_tonneau',-5.6,-4.4,0);S1.met('ev_lanterne',1.,-.6,0)
        coffre(*cache(S1,-8.6,-4.6),S1.cap,'LE BOIS DES GUETTEURS')
        # ---- l'epave : la queue d'un avion, son aile plus loin, le parachute du pilote dans un arbre
        S2.met('gu_avion_queue',-1.6,.4,150);S2.met('gu_caisse_m',4.2,-2.8,35)
        dq=np.hypot(gx-c2[0],gy-c2[1]);dq[~(ok&(o['bot']>1.8)&(ds>2.4)&(dd>2.8)&(o['dur']>6)&(dq>11)&(f>2))]=999.;i,j=np.unravel_index(dq.argmin(),sh)      # la place libre la plus proche ; le tronc du modele est a (1.9, -1.4)
        if dq[i,j]<60: t=(float(Z[0]+j),float(Z[3]-i));X.met('gu_para_arbre',t[0]-1.9,t[1]+1.4,0,0,1,True,X.sol(*t)-.06);X.neufs[-1]=(*t,1.6,'gu_para_arbre');S2.faits.append(('gu_para_arbre',*t))
        else: S2.rates.append('gu_para_arbre')
        coffre(*cache(S2,-6.6,-3.8),S2.cap,'LE BOIS DES GUETTEURS')
    # ---- les arbres : 3 m au coeur, 7 m en lisiere, avec des taches ; puis une ceinture de jeunes ; puis le sous-bois
    gene=np.full(sh,99.)
    for x,y,r,n in X.neufs[debut:]:
        if not n.startswith(('souche','ev_rondin','dt_','rocher_0')): gene=np.minimum(gene,np.hypot(gx-x,gy-y)-min(r,9))
    dr=F.dist_a(o,RU) if RU[0,0]<3000 else np.full(sh,99.);li=ok&(ds>2.2)&(cl>0)&(dr>1.8)&(gene>1.9)&(o['bot']>1.5);pat=F.bruit(g,sh,8);haut=(F.gaussian_filter(o['H'],5)-B['alt'][0])/B['alt'][1]+.6*F.bruit(g,sh,12);ch_=(haut,F.bruit(g,sh,11),F.bruit(g,sh,16))
    R=np.clip(3.75+2.3*np.exp(-np.maximum(0,f)/4.)+.95*pat,3.,7.);T=F.seme(g,o,li&(f>0),R,deja,900);n1=F.plante(X,o,g,T,ch_,f);pris=[(x,y) for x,y,r in T]+deja.tolist()
    J=F.seme(g,o,li&(f>-4.5)&(f<6),np.full(sh,3.9),pris,200)
    for x,y,r in J: X.met(F.essence(o,g,*ch_,x,y,0),x,y,g.uniform(0,360),-.08,round(float(g.uniform(.38,.62)),2),True)      # jeunes arbres
    pris+=[(x,y) for x,y,r in J];po=.3+1.7*np.exp(-((f-1.5)/3.5)**2)+.5*np.clip(F.bruit(g,sh,6),0,2);n3=F.touffes(X,o,g,ok&(f>-5)&(ds>1.4)&(cl>-1.2)&(dr>1.3)&(gene>.7)&(o['bot']>1.),po,B['nb'],pris)
    os.makedirs(D+'/plan_%s/bon'%nom,exist_ok=True);json.dump(dict(sentiers=[np.round(p,1).tolist() for p in SE],ruisseau=np.round(RU,1).tolist(),clairieres=[list(c) for c in C],Z=Z,ZB=(0,8,0,8)),open(D+'/plan_%s/bon/plan.json'%nom,'w'))
    M=dict(foret=np.round(255*np.clip(F.gaussian_filter((ok&(f>0)&(cl>0)).astype(float),2.5),0,1)).astype('u1'),bosquets=np.zeros((9,9),'u1'));cpt[nom]=dict(arbres=n1,jeunes=len(J),sousbois=n3,sentiers=[round(float(np.hypot(*np.diff(p,axis=0).T).sum())) for p in SE],source=len(RU),rates=S1.rates+S2.rates,objets=[(n,round(x),round(y)) for n,x,y in S1.faits+S2.faits]);return M
def couloirs(X,W,cpt):
    """un paquet de 13 m, un trou de 9 a 13 m, d'un cote puis de l'autre : on avance de cache en cache. Rien ou il y a deja des feuillages."""
    g=np.random.default_rng(73);at=lambda f,*p:F.at(W,f,*p);ok=(W['voie']>3.2)&(W['dur']>1.6)&(W['eau']>1.6)&(W['pente']<.9)&(W['lieu']>1.5)&(W['cercle']>3)&(W['int']>1.5)&(W['bot']>1.4);oa=ok&(W['voie']>4)&(W['dur']>4)&(W['bot']>1.6)&(W['int']>3)&(W['pente']<.7)
    V=np.array([q[:2] for n,l in X.C['inst'].items() if ar(n) or n.startswith('buisson') for q in l if q[2]>-100]);T0=F.cKDTree(V);pris=[];nb=na=pq=0;M=np.zeros(W['H'].shape);par={}
    for nom,Q in json.load(open(D+'/couloirs.json')).items():
        Q=np.array(Q);L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];u=6.;co=1;n0=nb
        while u<L[-1]-6:
            c=np.array([np.interp(u,L,Q[:,0]),np.interp(u,L,Q[:,1])]);e=np.array([np.interp(u+4,L,Q[:,0]),np.interp(u+4,L,Q[:,1])])-c;t=e/(np.linalg.norm(e)+1e-9);nv=np.array([-t[1],t[0]])
            if len(T0.query_ball_point(c,9))>9: u+=11;continue                  # deja un bois ou une haie
            m=['buisson_0','buisson_1','buisson_or','buisson_roux'][int(g.integers(4))];k0=nb;cx=c+nv*co*g.uniform(0,1.5);P=[(-5.4,2.6),(-2.6,3.6),(.4,2.9),(3.2,3.8),(5.8,2.4),(-4.,-2.8),(-.9,-3.7),(2.1,-2.5),(4.8,-3.4)]
            for i,(a,b) in enumerate(P):
                x,y=cx+t*(a+g.normal(0,.45))+nv*(co*b*g.uniform(.95,1.5)+g.normal(0,.35))
                if not at(ok,x,y) or T0.query((x,y))[0]<1.1 or any((x-p)**2+(y-q)**2<1.7 for p,q in pris[-24:]): continue
                if i==2 and at(oa,x,y) and T0.query((x,y))[0]>3.4: X.met(['arbre_chene','arbre_erable','arbre_bouleau','arbre_hetre'][int(g.integers(4))],x,y,g.uniform(0,360),-.15,round(float(g.uniform(.5,1.05)),2),True);na+=1
                else: n=m if g.random()<.5 else ['buisson_0','buisson_3','buisson_1'][int(g.integers(3))];X.met(n,x,y,g.uniform(0,360),-(.06+.3*min(1,X.pente(x,y,.8))),round(float(g.uniform(.95,1.3) if n in('buisson_or','buisson_roux') else g.uniform(1.15,1.6)),2),True);nb+=1
                pris.append((x,y));M[int(round(W['y1']-y)),int(round(x-W['x0']))]=1
            pq+=nb>k0;co=-co;u+=g.uniform(19,24)
        par[nom]=nb-n0
    cpt['couloirs']=dict(buissons=nb,arbres=na,paquets=pq,**par);return np.round(255*np.clip(F.gaussian_filter(M,2.2)*22,0,.75)).astype('u1')
def pose(X):
    t0=time();CO=[];cpt={};nba=lambda:sum(len(l) for n,l in X.C['inst'].items() if ar(n));avant=nba();W=monde(X)
    def coffre(x,y,a,nom): CO.append([round(x,2),round(y,2),round(X.sol(x,y),2),round(a%360,1),nom]);X.neufs.append((x,y,.6,'coffre'))
    M={k:bois(X,W,k,b,coffre,cpt) for k,b in BOIS.items()};M['douce']['bosquets']=couloirs(X,W,cpt);p=D+'/plan_douce/bon/plan.json';P=json.load(open(p));P['ZB']=ZG;json.dump(P,open(p,'w'))      # les couloirs sont peints avec le premier bois
    for k,m in M.items(): np.savez_compressed(D+'/plan_%s/bon/masque.npz'%k,**m)
    json.dump(CO,open(D+'/coffres.json','w'),ensure_ascii=False);print('foret2 :');[print('  ',k,v) for k,v in cpt.items()];print('   arbres de la map',avant,'->',nba(),'(+%.1f %%)'%(100*(nba()/avant-1)),'coffres',len(CO),round(time()-t0,1),'s')
