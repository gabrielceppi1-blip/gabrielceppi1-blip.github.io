"""fab_tv.py : les vrais modeles (mod/*.npz) deviennent des objets de la map, SOUS LE MEME NOM que les notres -> pret/tv_kit.json|bin. Avant vers +x, z=0 au sol."""
import sys,os,json,copy,numpy as np
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'transport/';sys.path[:0]=[D+'outils',Q+'rue/donnees',Q+'rue/pylib']
sys.argv=['x'];import batis_ru as BATIS
from peint import O
from lib_vt import SOL
MATT={}
def mat(n,nor=None):
    k='ind_tv_'+n;f=lambda s,q=n:'tv_%s_%s.webp'%((q,s) if s!='arm' else ('arm',q));MATT[k]=dict(couleur=f('col'),rugosite_metal=f('arm'),rugosite=.45,metal=0.,verre=False);nn=nor or n
    if os.path.exists(D+'pret/'+f('nor',nn)): MATT[k]['relief']=f('nor',nn)
    return k
Z={}
def mod(m,B):
    z=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)));return z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float)
def met(B,A,k,dx=0,dy=0,dz=0,tour=0):
    A=A.copy()
    if tour: A[...,:2]*=-1;A[...,3:5]*=-1
    A[...,:3]+=np.array([dx,dy,dz]);B.tri(k,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3));return A
def bl(B,L): [B.bloc(SOL,*q) for q in L]
def simple(n,col='auto',dz=0,h=None,extra=None):
    """one model; col: 'auto' = body and cabin of a car, 'boite' = one box, 'm1' / 'm2' = the shape itself"""
    m=O[n][0];k=mat(n,'gm_voiture' if m=='voiture_train' else None)
    def f(B):
        A=met(B,mod(m,B),k,dz=dz);extra and extra(B)
        if not B.pres: return
        P=A[...,:3].reshape(-1,3);a,b=P.min(0),P.max(0)
        if col=='auto': bl(B,[(a[0]+.05,b[0]-.05,a[1]+.16,b[1]-.16,a[2],a[2]+(b[2]-a[2])*.60),(a[0]*.62,b[0]*.40,a[1]+.26,b[1]-.26,a[2]+(b[2]-a[2])*.60,b[2]-.02)])
        elif col=='boite': bl(B,[(a[0]+.05,b[0]-.05,a[1]+.10,b[1]-.10,a[2],h or b[2]-.05)])
        elif isinstance(col,list): bl(B,col)
        else: A1=Z[m][{'m1':'n1','m2':'n2'}[col]].astype(float)[...,:3].copy();A1[...,2]+=dz;B.col.extend(list(A1))
    return f
def ber(B):
    """timber cradle under a boat hauled out"""
    for x in(-2.2,1.6): B.boite(SOL,x-.14,x+.14,-1.5,1.5,0,.26,'ind_tf_bois','xXyYZ')
    for x in(-2.2,1.6):
        for s in(-1,1): B.boite(SOL,x-.09,x+.09,s*1.42-.09,s*1.42+.09,.26,1.35,'ind_tf_bois','xXyYZ')
def remorque(B,c0,dx=0):
    """a trailer: the true chassis and two true containers"""
    k=mat('chassis');A=mod('chassis',B);A=A[A[...,2].max(1)<1.36];met(B,A,k,dx=dx)
    for x in(-3.07,3.05): met(B,mod('conteneur',B),mat('conteneur_'+c0,'conteneur_bleu'),dx=dx+x-.0,dz=1.27)
    if B.pres: bl(B,[(dx-6.05,dx+6.05,-1.2,1.2,1.0,3.85),(dx-5.9,dx-1.4,-1.05,1.05,0,1.0)])
def attelage(B): met(B,mod('tracteur',B),mat('tracteur_r'),dx=5.0);remorque(B,'creme',dx=-2.0);B.pres and bl(B,[(4.4,8.0,-1.15,1.15,.2,3.7)])
def conteneur(c,g=''):
    k=mat('conteneur_'+c,'conteneur_bleu');m='conteneur'+g
    def f(B):
        A=mod(m,B);A[...,2]*=2.59/2.64;A=met(B,A,k)   # la hauteur des notres : ils sont empiles
        if not B.pres: return
        P=A[...,:3].reshape(-1,3);a,b=P.min(0),P.max(0);x0,x1=XC[g];w,h=1.21,2.59
        if not g: return bl(B,[(x0,x1,-w,w,0,h)])
        L=[(x0,x1,-w,-w+.09,0,h),(x0,x1,w-.09,w,0,h),(x0,x1,-w,w,h-.12,h),(x0,x1,-w,w,0,.17)]
        if g=='_ouvert': L.append((x0,x0+.10,-w,w,0,h))
        for s in((1,-1) if g=='_traversant' else(1,)): xe=x1 if s>0 else x0;X=sorted((xe,b[0]-.05 if s>0 else a[0]+.05));L+=[(X[0],X[1],-1.42,-1.24,.18,2.4),(X[0],X[1],1.24,1.42,.18,2.4)]
        bl(B,L)
    return f
# emprise de la caisse (sans les portes) mesuree sur le modele lui-meme : les faces des grands cotes
XC={'':(-2.98,2.95),'_ouvert':(-3.45,2.42),'_traversant':(-2.95,2.92)}
F={'gm_taxi':simple('gm_taxi'),'gm_taxi2':simple('gm_taxi2'),'break_bleu':simple('break_bleu'),'fourgon':simple('fourgon','boite'),'auto2_berline_epave':simple('auto2_berline_epave'),'auto2_citadine_epave':simple('auto2_citadine_epave'),'vt_camionnette':simple('vt_camionnette','boite'),'vt_camionnette2':simple('vt_camionnette2','boite'),'vt_camion_glace':simple('vt_camion_glace','boite',h=2.6),
 'vt_bus':simple('vt_bus','boite'),'vt_bus2':simple('vt_bus2','boite'),'cf_car':simple('cf_car','boite'),'cf_semi':attelage,'br_camion':simple('br_camion','boite'),'pr_tracteur':simple('tracteur',[(-3.,3.05,-1.15,1.15,.2,1.2),(.6,3.05,-1.2,1.2,1.2,3.9)]),'pr_tracteur2':simple('tracteur_r',[(-3.,3.05,-1.15,1.15,.2,1.2),(.6,3.05,-1.2,1.2,1.2,3.9)]),
 'pr_remorque':lambda B:remorque(B,'orange'),'pr_remorque2':lambda B:remorque(B,'bleu'),'tf_citerne':simple('tf_citerne','boite'),'pr_fenwick':simple('pr_fenwick','boite',h=1.3),'gm_voiture':simple('gm_voiture','boite',dz=.31,h=4.1),
 'pr_bateau':simple('pr_bateau','m1',dz=.20,extra=ber),'pr_bateau2':simple('pr_bateau2','m1',dz=.20,extra=ber),'pr_barque':simple('pr_barque','m2',dz=.38),'pr_barque2':simple('pr_barque2','m2',dz=.38),'entrepot_pr_chalutier':simple('entrepot_pr_chalutier','m1',dz=-2.25),
 'tf_conteneur_bleu':conteneur('bleu'),'tf_conteneur_bleu_ouvert':conteneur('bleu','_ouvert'),'tf_conteneur_bleu_traversant':conteneur('bleu','_traversant')}
def station(B):
    """the old service station (one true model) on its own slab: pumps towards +x"""
    A=mod('station',B);A=A.copy();A[...,:2]*=-1;A[...,3:5]*=-1;met(B,A,mat('station'));k=mat('station_sol');X,Y=10.4,10.6;cx,cy=.8,0.
    for i in range(4):
        for j in range(4):
            x0,x1=cx-X+X*i/2,cx-X+X*(i+1)/2;y0,y1=cy-Y+Y*j/2,cy-Y+Y*(j+1)/2;u0,u1,v0,v1=i/2,(i+1)/2,j/2,(j+1)/2;B.face(SOL,[(x0,y0,0.),(x1,y0,0.),(x1,y1,0.),(x0,y1,0.)],k,0,uv=np.array([(u0,v0),(u1,v0),(u1,v1),(u0,v1)]))
    B.boite(SOL,cx-X,cx+X,cy-Y,cy+Y,-1.2,-.001,'ind_bf_banche','xXyY');bl(B,[(cx-X,cx+X,cy-Y,cy+Y,-1.,0.)]) if B.pres else None
    if B.pres: A1=Z['station']['n1'].astype(float)[...,:3].copy();A1[...,:2]*=-1;B.col.extend(list(A1))
F['entrepot_tv_station']=station;F['tv_depanneuse']=simple('tv_depanneuse');F['tv_citadine']=simple('tv_citadine')
def murets(L): return L
F.update({'vt_abribus':simple('vt_abribus',[(-2.2,2.2,.55,.85,0,2.5),(-2.2,2.2,-.8,.85,2.35,2.6),(-2.2,-2.05,-.5,.8,0,2.4),(2.05,2.2,-.5,.8,0,2.4)]),'vt_banc':simple('vt_banc',[(-.95,.95,-.3,.3,0,.46),(-.95,.95,.15,.35,.46,.9)]),'gm_banc':simple('gm_banc',[(-.95,.95,-.3,.3,0,.46),(-.95,.95,.15,.35,.46,.9)]),'vt_poubelles':simple('vt_poubelles','boite'),
 'vt_fontaine':simple('vt_fontaine','m2'),'vt_kiosque':simple('vt_kiosque','boite',h=1.1),'vt_etals':simple('vt_etals','m2'),'tf_palette':simple('tf_palette','boite'),'tf_bidons_bleus':simple('tf_bidons_bleus','boite')})
# memes formes, autre matiere : rien de plus a telecharger
ALIAS={'gm_voiture2':('gm_voiture',{'gm_voiture':'gm_voiture2'}),'gm_auto':('gm_voiture',{'gm_voiture':'gm_auto'}),'cf_car2':('cf_car',{'cf_car':'cf_car2'}),'cf_car3':('cf_car',{'cf_car':'cf_car3'}),'br_camion_b':('br_camion',{'br_camion':'br_camion_b'}),'ht_camion':('br_camion',{'br_camion':'ht_camion'})}
for c in('bleu','creme','orange','vert'):
    for s in('','_b','_ouvert','_traversant','_plie'):
        n='tf_conteneur_%s%s'%(c,s);b='tf_conteneur_bleu'+(s if s in('_ouvert','_traversant') else '')
        if n!=b and not(s=='_plie' and c in('orange','vert')): ALIAS[n]=(b,{'conteneur_bleu':'conteneur_'+c})
if __name__=='__main__':
    P=BATIS.Paquet();import kit31
    for n,f in F.items(): BATIS.fab(P,n,f,12)
    for n,(b,r) in ALIAS.items():
        a=copy.deepcopy(P.assets[b]);[mat(v,'gm_voiture' if v.startswith('gm_') else 'conteneur_bleu' if v.startswith('cont') else None) for v in r.values()]
        for L in a['parts'].values():
            for p in L: p['m']='ind_tv_'+r.get(p['m'].replace('ind_tv_',''),p['m'].replace('ind_tv_',''))
        P.assets[n]=a
    [q.pop('vieux',None) for q in P.assets.values()]
    import batir as b,kit_bf;P.ecrit(D+'pret/tv_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT})
    j=json.load(open(D+'pret/tv_kit.json'));j['mats'].update({m:MATT[m] for x in j['assets'].values() for L in x['parts'].values() for m in {p['m'] for p in L} if m in MATT});json.dump(j,open(D+'pret/tv_kit.json','w'),ensure_ascii=False,separators=(',',':'));manque={p['m'] for x in j['assets'].values() for L in x['parts'].values() for p in L}-set(j['mats']);assert not manque,manque
    print(len(j['assets']),'objets',len(j['mats']),'matieres',{k:v for k,v in list(j['mats'].items())[:1]},round(os.path.getsize(D+'pret/tv_kit.bin')/1e6,2),'Mo ; images',round(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret') if f.endswith('.webp'))/1e6,2),'Mo')
