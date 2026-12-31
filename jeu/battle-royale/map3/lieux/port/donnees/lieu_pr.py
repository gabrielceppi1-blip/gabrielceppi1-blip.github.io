"""lieu_pr.py : terrain, matieres du sol et objets de PORT-ROUILLE, repere (u, v, z) de plan_pr.py ; tout est lu sur le terrain du moment (z local 0 = le quai)."""
import json,math,os,random,gzip,numpy as np
from scipy import ndimage as nd
import plan_pr as PB
from plan_pr import W,L,O,TOUR,S as SC,D
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='PORT-ROUILLE'
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read()
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=190;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
contour=PB.contour_l;dedans=PB.dedans
def zone(G,u,v):
    """all that belongs to the port: the outline, the quay, the water in front of it"""
    u,v=np.asarray(u,float),np.asarray(v,float);return dedans(contour(G),u,v)|((v<-50)&(v>-140)&(np.abs(u)<131.5))
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
SOLS=[n for n,b in PB.BAT.items() if b['sol']];PLEINS=[n for n,b in PB.BAT.items() if b['plein'] or n in('cale',)]
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce([DB[n] for n in PLEINS])
def empreinte(): return DBM
BATS=[];ZB={};QU=dict(quai_a=-98.5,quai_b=-33.,quai_c=33.,quai_d=98.5)
def aplanit(H,G,ZL):
    """the ground made flat under each long thing that stands on it (lorry, hut, boat, long wall): the game cannot tilt a model, so on a slope one end hung in the air (seen by the player, 28 Dec)"""
    B=json.load(open(D+'donnees/bots_pr.json'));aj=json.load(open(D+'donnees/ajouts_pr.json')) if os.path.exists(D+'donnees/ajouts_pr.json') else [];h=H[I0:I1,J0:J1];n0=0
    piles=[q for q in B['garde']+aj if q[0].startswith('tf_conteneur') and q[3] is not None];garde=np.full(U.shape,99.)      # sous les piles rien ne bouge : leur hauteur est deja ecrite
    for q in piles: garde=np.minimum(garde,np.hypot(U-q[1],V-q[2]))
    fixe=s01((garde-3.3)/2.)*s01((DBM-1.2)/2.);w=np.zeros(U.shape);acc=np.zeros(U.shape);pose=np.zeros(U.shape)
    for q in B['garde']+aj:
        t=PB.HAUTS.get(q[0]) or PB.HAUTS.get(q[0].rstrip('23b')) or PB.HAUTS.get(q[0].rstrip('b'))
        if q[3] is not None or not t or max(t)<2.: continue
        g=math.radians(q[4]);c,s=math.cos(g),math.sin(g);x=(U-q[1])*c+(V-q[2])*s;y=-(U-q[1])*s+(V-q[2])*c;d=np.hypot(np.maximum(np.abs(x)-t[0]-.6,0),np.maximum(np.abs(y)-t[1]-.6,0));i=d<.3
        if not i.any() or np.ptp(h[i])<.10: continue
        e=1-s01(d/3.2);z=float(np.mean(h[i]));f=e**3/(d+.25)**2;w+=f;acc+=f*z;pose=np.maximum(pose,e);n0+=1
    m=pose*fixe;H[I0:I1,J0:J1]=h*(1-m)+acc/np.maximum(w,1e-9)*m;print('terrain aplani sous',n0,'gros objets')
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0 (the quay)"""
    h0=H[I0:I1,J0:J1].copy();dr=droutes(G,_x,_y);q=(V>-83)&(V<-64)&(np.abs(U)<110)&(np.abs(U-38)>14);ZL=round(float(np.median(h0[q])),2);h=h0-ZL;co=PB.coeur(G,U,V);bas_=(1-s01((h-.35)/.7))*co*(V>-70);h_=h;h=h*(1-bas_)+(.25*h-.04)*bas_;hs=nd.gaussian_filter(h,6.);ZB.clear()
    for n,b in PB.BAT.items(): ZB[n]=round(float(np.median(hs[DB[n]<1.5]))+.12,2) if b['z'] is None else b['z']
    n1,n2=bruit(5.,1),bruit(2.2,2);cible=np.where(V<-60,h,h*.35+hs*.65+.09*n1*s01((DBM-3)/4.));som=np.zeros(U.shape);poi=np.zeros(U.shape);acc=np.zeros(U.shape)
    for n in SOLS: d=DB[n];e=1-s01((d-2.4)/6.);w=e/(np.maximum(d,0)+.6);poi=np.maximum(poi,e);som+=w;acc+=w*(ZB[n]-.17)
    cible=cible*(1-poi)+acc/np.maximum(som,1e-9)*poi
    for n in SOLS: cible=np.where(DB[n]<-.4,cible-.45,cible)
    m=s01((dr-4.4)/4.)*np.where(co|(DBM<5),1.,0.);m=nd.gaussian_filter(m,1.)*(dr>4.4)*(V>-83);new=h_*(1-m)+cible*m;h=h_
    # la cale seche : la terre s'enleve dessous et derriere les murs ; la margelle couvre le bord
    x,y=U-38.,V+57.;f=np.where(y<14.4,-3.05,-3.05+2.85*np.clip((y-14.4)/12.1,0,1));k=(np.abs(x)<8.3)&(y>-27.2)&(y<26.3);new=np.where(k,np.minimum(new,f),new)
    for s,y0,y1 in((1,2.4,5.),(1,-14.6,-12.),(-1,-6.5,-3.9)): k=(y>y0-.6)&(y<y1+.6)&(s*x>0)&(s*x<11.);new=np.where(k,np.minimum(new,-3.2+np.clip((s*x-6.2)/4.1,0,1)*2.8),new)
    pl=(np.abs(x)<12.5)&(y>-27)&(y<28)&~((np.abs(x)<8.3)&(y<26.3));new=np.where(pl&(new>-.5),np.clip(new,-.10,.02),new)
    H[I0:I1,J0:J1]=np.where(np.abs(new-h)>1e-3,new+ZL,h0)
    aplanit(H,G,ZL)
    BATS[:]=[['entrepot_pr_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]+[['entrepot_pr_'+n,u,0.,0.,0] for n,u in QU.items()]
    # ---- ce dont le sol est fait : dalles de beton usees, bandes d'asphalte, paves pres de la criee, gravier et terre en haut, herbes au pied des murs
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6)&(V>-90);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6);haut=s01((h-1.1)/.9);pied=np.minimum.reduce([np.abs(DB[n]) for n in SOLS])
    voie=np.clip((1-haut)*(1-.92*t(3.2,21,.75,1.35))+haut*(.95*t(6.,22,-.35,.35)),0,1);voie=np.maximum(voie,(1-s01((pied-2.6-n1)/2.4))*.95);voie=np.maximum(voie,s01((-60-V)/3.));voie*=1-.8*s01((nd.gaussian_gradient_magnitude(hs,1.)-.22)/.2);nu=1-voie
    ton=np.full(U.shape,158.);ton[t(7.,23,.35,.6)>.5]=238;ton[(np.minimum(DB['criee'],DB['capi'])<6.5+n1*1.4)]=13;ton[(haut>.5)&(t(5.,24,.2,.5)>.5)]=84;ton[(V<-61)&(ton>200)]=158;ha=t(2.4,25,.35,1.);te=t(3.,26,-.2,.9);ga=t(2.2,27,.2,1.);fis=s01((1.5-pied)/1.)*t(1.2,28,.1,.8)
    for k_,v in {0:nu*(70+165*te)+voie*22*t(1.5,29,.9,1.6),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie*(1-.35*t(1.1,30,1.1,1.8)),0,1),8:np.maximum(nu*np.where(ha>.45,180+60*ha,95+25*n2*.5)*(1-.5*te),205*fis*(V>-60)),11:nu*225*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0
    import rues_pr,shapely as sh;global FO;FO=sol_dur(G);du=sh.contains_xy(FO['tout'].buffer(-.6),_x.ravel(),_y.ravel()).reshape(U.shape);K[8][du]=np.where((pied[du]<1.3)&(V[du]>-60),75*t(1.4,33,.0,.7)[du],0).astype('u1')
    global _HL;_HL=lambda u,v:_alt(H,u,v)-ZL
    objets(G);return ZL
def sol_dur(G):
    """the hard ground laid as a model (the program only paints planes 9 and 5 beyond 120 m): shapely shapes in world metres; 'doux' = the edges that melt into the grass"""
    import rues_pr,shapely as sh
    from shapely.geometry import Polygon,LineString,box
    po=lambda P:Polygon([W(*p) for p in P]);w=lambda u:15.+4.*math.sin(u/19.+1.)+2.6*math.sin(u/7.3)+1.2*math.sin(u/3.1);co=po(contour(G)).buffer(0).union(po(PB.rc(-131,131,-90,-55)));RO=sh.union_all([LineString([W(*p) for p in P]) for P in PB.routes(G,175)]);ro=RO.buffer(4.1)
    q=po([(-131,-81.1),(131,-81.1)]+[(u,-61.-(0 if abs(u)>129 else 0)) for u in(131,-131)]);bas_=po([(-128,-61),(128,-61)]+[(u,w(u)) for u in np.arange(126,-127,-2.)]).intersection(co)
    haut=sh.union_all([po(PB.contour_b(n)).buffer(5.5) for n in('filets','douane','hangar')]);bat=sh.union_all([po(PB.contour_b(n)).buffer(-.25) for n,b in PB.BAT.items() if b['sol']]+[po(PB.tourne(PB.rc(-11.4,11.4,-27.,27.4),38,-57,0))])
    pav=sh.union_all([po(PB.contour_b(n)).buffer(7.) for n in('criee','capi')]);pav=pav.buffer(3).buffer(-3).intersection(bas_.union(haut)).difference(q);asp=bas_.union(haut).difference(q).difference(pav);F={}
    for k,p in(('quai',q),('pave',pav),('cour',asp)): p=p.difference(ro).difference(bat).intersection(co.buffer(-.4) if k!='quai' else q);F[k]=sh.union_all([g for g in(p.geoms if hasattr(p,'geoms') else [p]) if g.area>14.])
    tout=sh.union_all([F[k] for k in F]);F['doux']=tout.buffer(.05).boundary.difference(sh.union_all([RO.buffer(4.6),bat.buffer(.6),po(PB.rc(-131.5,131.5,-82,-60.5))]));F['tout']=tout;return F
def _alt(H,u,v): x,y=W(u,v);return float(nd.map_coordinates(H,[[R_-y],[x+R_]],order=1)[0])
I=[];ARB=[];COF=[]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
def _pied(u,v,a,l,w): return min(_HL(u+x*math.cos(math.radians(a))-y*math.sin(math.radians(a)),v+x*math.sin(math.radians(a))+y*math.cos(math.radians(a))) for x in(-l,0,l) for y in(-w,w))
def pile(u,v,a,n,g,k,q,bl=False):
    """n containers one on the other, each a little askew; the lowest of kind g"""
    z=_pied(u,v,a,2.9,1.1)-.04;e=.35 if bl else 1.
    for i in range(n): c=PB.CO[(k*3+i*(1+k%3)+k//4)%4];s={'f':'','o':'_ouvert','t':'_traversant'}[g if i==0 else 'f' if (k+i)%4 or bl else 'o'];I.append(['tf_conteneur_'+c+s,round(u+(e*q.uniform(-.14,.14) if i else 0),2),round(v+(e*q.uniform(-.1,.1) if i else 0),2),round(z+2.6*i,2),round(a+(e*q.uniform(-2.2,2.2) if i else 0)+(180 if (k+i)%2 and not bl else 0),1)])
def objets(G):
    I.clear();ARB.clear();COF.clear();q=random.Random(21);ESCA=[]
    for k,(u,v,a,n,g,*b_) in enumerate(PB.PILES): pile(u,v,a,n,g,b_[0] if b_ else k,q,bool(b_));n==1 and ESCA.append((u,v,a))
    for k,(n,u,v,a) in enumerate(PB.ecrans()):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        if n in('rang2','rang3'):
            m=int(n[-1]);niv=((2,1),(2,2),(1,2),(3,2))[k%4] if m==2 else ((2,2,1),(1,2,2),(2,3,2),(2,1,2))[k%4];ty='ftoftfof'[k%8]
            for i in range(m): d=(i-(m-1)/2)*6.14;pile(u+d*c+q.uniform(-.1,.1),v+d*s+q.uniform(-.1,.1),a+q.uniform(-1.4,1.4),niv[i],'t' if ty=='t' else ('f','o')[(i+k)%3==0],k*2+i+5,q)
        elif n=='mur12': I.append([('pr_mur12','pr_mur12b')[k%2],u,v,None,a])
        elif n=='filets12': c,s=math.cos(math.radians(a)),math.sin(math.radians(a));I.append(['pr_filets',u-3.12*c,v-3.12*s,None,a]);I.append(['pr_filets2',u+3.12*c,v+3.12*s,None,a+3])
        elif n=='pr_bateau': I.append([('pr_bateau','pr_bateau2')[k%2],u,v,None,a])
        elif n=='pr_tracteur': I.append([('pr_tracteur','pr_tracteur2')[k//8%2],u,v,None,a])
        else: I.append([n,u,v,None,a])
    for n,u,v,a in PB.MIS+PB.ROUTE: I.append([n,u,v,None,a])
    # des marches pour monter sur les conteneurs seuls
    def lib(u,v,m,sauf=None): return all(math.hypot(u-o[1],v-o[2])>m+(3.1 if o[0].startswith(('tf_cont','pr_tr','pr_mur','pr_cab','pr_ba','pr_rem')) else 1.2) for o in I if o is not sauf) and min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(n))) for n in PB.BAT)>m
    for u,v,a in ESCA:
        for s in(1,-1):
            t=math.radians(a+90*s);x,y=u+math.cos(t)*3.72,v+math.sin(t)*3.72
            if sum(1 for o in I if o[0].startswith(('tf_','pr_')) and math.hypot(o[1]-x-math.cos(t)*.8,o[2]-y-math.sin(t)*.8)<3.4 and math.hypot(o[1]-u,o[2]-v)>.5)==0 and min(float(PB.dpoly(np.array(x),np.array(y),PB.contour_b(n))) for n in PB.BAT)>2.8 and bool(PB.coeur(G,np.array(x),np.array(y))): I.append(['tf_escalier',round(x,2),round(y,2),round(_HL(u,v)-.03,2),a+90*s+180]);break
    # sur l'eau, autour de la jetee
    for n,u,v,a in(('pr_barque',99.6,-101.,91),('pr_barque2',108.6,-108.,-88),('pr_barque',109.2,-124.5,93),('pr_barque2',98.9,-128.,-94),('pr_barque2',62.,-92.6,178),('pr_barque',-101.,-92.8,3)): I.append([n,u,v,-3.88,a])
    # la cale du navire et son pont
    b=PB.BAT['cargo']
    for n,x,y,z,a in(('tf_conteneur_vert',-3.6,-6.2,-2.4,2),('tf_conteneur_bleu_ouvert',.2,5.6,-2.4,-88),('tf_caisse_g',-12,3,-2.4,14),('tf_caisse_g',-20,-3,-2.4,60),('tf_caisse_p',-19,-1.6,-2.4,20),('tf_bidons_uses',-25,5,-2.4,0),('tf_planches',-11,-7.4,-2.4,2),('tf_bobine',-23,1,0,40),('tf_caisse_g',-10,-6,0,10),('tf_planches',-22,-4.4,0,88),('tf_conteneur_orange_traversant',17,1.4,-2.4,4),('tf_conteneur_creme',24.5,6.2,-2.4,-3),('tf_conteneur_vert',24.6,6.1,.2,2),('tf_caisse_g',13,-6.4,-2.4,30),('tf_caisse_g',34.6,4,-2.4,80),('tf_bidons_bleus',22.4,-3,-2.4,0),('tf_caisse_p',12,6,-2.4,15),('tf_conteneur_bleu',16.,-2.2,4.31,89),('tf_conteneur_orange_ouvert',12.2,2.6,4.31,91),('tf_conteneur_creme_traversant',20.2,.6,4.31,88),('tf_caisse_g',-1.5,-7.4,3.2,8),('tf_caisse_g',32,7.2,3.2,20),('tf_bobine',14,-7.3,3.2,70),('tf_caisse_p',5.6,4.6,3.2,30),('pr_cordages',44.8,0,5.6,0),('pr_cordages',-48.5,-3.4,3.2,40),('tf_caisse_g',26.,-7.3,3.2,85),('tf_bidons_bleus',-28.6,-3.2,3.2,20)): I.append([n,b['u']+x,b['v']+y,z,a])
    # autour des batiments : etals dehors, chariots, tas, lampadaires
    for n,B_,x,y,a in(('pr_etal','criee',-9.,-9.9,4),('pr_etal2','criee',-1.,-10.3,-6),('pr_etal','criee',9.6,-9.8,2),('pr_glace','criee',-16.6,5.4,86),('pr_caisses2','criee',11.,9.6,4),('pr_fenwick','criee',-4.,10.4,-20),('pr_fenwick','hangar',4.,-13.6,120),('pr_bobines','hangar',-15.,-13.4,2),('pr_caisses','hangar',13.6,12.6,-3),('pr_ancre','capi',-4.6,-8.4,20),('pr_bouees','capi',5.,-8.6,0),('pr_cordages','filets',6.8,-7.6,0),('pr_casiers2','filets',-12.4,1.5,88),('pr_filets2','filets',12.8,3.6,80),('pr_bouees','filets',-6.4,-8.6,60),('bf_barriere','douane',-8.4,-2.,80),('bf_barriere','douane',8.6,1.,96),('tf_sacs','douane',4.8,-7.,10),('tf_sacs','capi',9.6,-6.,60),('pr_ancre','phare',-6.6,3.6,70)): x,y=_w(B_,x,y);I.append([n,round(x,2),round(y,2),None,a+PB.BAT[B_]['a']])
    for u,v,a in((-104,-66,0),(-72,-66,0),(-44,-60,0),(-10,-64,0),(26,-62,0),(54,-64,0),(82,-63,0),(108,-62,0),(-108,-28,90),(-60,-16,90),(-34,-24,90),(-4,-16,90),(28,-24,90),(56,-14,90),(92,-26,90),(-116,24,0),(-84,24,0),(-40,28,0),(-2,16,0),(24,34,0),(48,26,0),(76,28,0),(108,44,0),(-88,52,0),(-30,52,0)):
        o=next(((u+x,v+y) for x,y in((0,0),(3,0),(-3,0),(0,3),(0,-3),(5,3),(-5,-3)) if lib(u+x,v+y,1.) and bool(PB.coeur(G,np.array(u+x),np.array(v+y)))),None);o and I.append(['pr_lampe',o[0],o[1],None,a])
    ES=('sapin_pin','arbre_bouleau','sapin_pin','arbre_chene');T=[]
    for _ in range(4000):
        u,v=q.uniform(-128,128),q.uniform(22,72)
        if len(T)>=16: break
        if any(math.hypot(u-a,v-b)<9 for a,b in T) or not bool(PB.coeur(G,np.array(u),np.array(v))) or not lib(u,v,2.) or float(droutes(G,*W(np.array(u),np.array(v))))<6.5: continue
        T.append((u,v));ARB.append([ES[len(T)%4],u,v,round(q.uniform(0,360))])
    for n,k,x,y in(('cargo',0,30.,-1.),('cargo',4,-35.,-4.),('cargo',3,-33.,4.8),('hangar',1,-14.,8.),('hangar',0,14.,-7.),('criee',1,-12.,3.),('criee',0,12.4,-1.),('capi',2,5.2,-3.4),('capi',1,-5.6,-4.4),('phare',1,-2.9,-2.),('filets',1,7.6,-4.),('douane',0,3.6,1.),('grue_a',1,4.,-5.),('cale',0,-3.6,8.)): COF.append((*_w(n,x,y),ZB[n]+PB.BAT[n]['Z'][k]))
