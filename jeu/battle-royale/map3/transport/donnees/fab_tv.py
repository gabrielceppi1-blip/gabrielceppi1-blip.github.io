"""fab_tv.py : les vrais modeles (mod/*.npz) deviennent des objets de la map, SOUS LE MEME NOM que les notres -> pret/tv_kit.json|bin. Avant vers +x, z=0 au sol."""
import sys,os,json,copy,numpy as np
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'transport/';sys.path[:0]=[D+'outils',Q+'rue/donnees',Q+'rue/pylib']
LOT=(sys.argv+['1'])[1];sys.argv=['x'];import batis_ru as BATIS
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
    for x in(-3.07,3.05): met(B,mod('conteneur',B),mat('conteneur_'+c0,'conteneur_bleu'),dx=dx+x-.0,dz=1.27) if B.pres else met(B,caisse(dx+x,0,1.27),matb(c0))
    if B.pres: bl(B,[(dx-6.05,dx+6.05,-1.2,1.2,1.0,3.85),(dx-5.9,dx-1.4,-1.05,1.05,0,1.0)])
def attelage(B): met(B,mod('tracteur',B),mat('tracteur_r'),dx=5.0);remorque(B,'creme',dx=-2.0);B.pres and bl(B,[(4.4,8.0,-1.15,1.15,.2,3.7)])
def conteneur(c,g=''):
    k=mat('conteneur_'+c,'conteneur_bleu');m='conteneur'+g
    def f(B):
        if not g and not B.pres: return met(B,caisse(-.02,0,0),matb(c))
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
# ---- porte-conteneurs, trains, voies (28 dec., le soir)
import random
def matb(c): k='ind_tv_boite_'+c;MATT[k]=dict(couleur='tv_boite_%s_col.webp'%c,relief='tv_boite_nor.webp',rugosite_metal='tv_arm_boite.webp',rugosite=.5,metal=0.,verre=False);return k
def caisse(x,y,z,L=6.04,l=2.44,h=2.59,f='xXyYZ'):
    """the true container photographed flat on a box of ten triangles: from afar, and in the stacks of the ship. f: the faces one sees"""
    a,b,c,d,e,g=x-L/2,x+L/2,y-l/2,y+l/2,z,z+h;Q=[];S_=592/1024;T_=832/1024
    F=dict(y=([(a,c,e),(b,c,e),(b,c,g),(a,c,g)],(0,-1,0),(0,S_,0,.5)),Y=([(b,d,e),(a,d,e),(a,d,g),(b,d,g)],(0,1,0),(0,S_,0,.5)),X=([(b,c,e),(b,d,e),(b,d,g),(b,c,g)],(1,0,0),(S_,T_,0,.5)),x=([(a,d,e),(a,c,e),(a,c,g),(a,d,g)],(-1,0,0),(S_,T_,.5,1.)),Z=([(a,c,g),(b,c,g),(b,d,g),(a,d,g)],(0,0,1),(0,S_,.5,1.)))
    for q in f: P,n,(u0,u1,v0,v1)=F[q];u=[(u0+.002,v1-.004),(u1-.002,v1-.004),(u1-.002,v0+.004),(u0+.002,v0+.004)];Q+=[[(*P[i],*n,*u[i]) for i in t] for t in((0,1,2),(0,2,3))]
    return np.array(Q,float)
def navire(B):
    dz=-8.75;k=mat('navire');A=met(B,mod('navire',B),k,dz=dz);q=random.Random(11);C_=('bleu','orange','creme','vert','orange','bleu');zp=11.62+dz;lots={}
    for i,x in enumerate([-38.6+6.35*j for j in range(8)]+[20.4+6.35*j for j in range(4)]+[-50.5]):
        T=[q.choice((1,2,2,3,3)) if x>-45 else q.choice((1,1,2)) for _ in range(6)]
        if i in(3,9): T[2]=T[3]=0                    # deux trouees pour circuler et se cacher
        for j,t in enumerate(T):
            y=-6.25+2.5*j;B.pres and t and B.bloc(SOL,x-3.02,x+3.02,y-1.22,y+1.22,zp,zp+2.59*t)
            for n in range(t):
                f='xXZ' if n==t-1 else 'xX';f+=('y' if j==0 or T[j-1]<=n else '')+('Y' if j==5 or T[j+1]<=n else '');c=q.choice(C_);lots.setdefault(c,[]).append((x,y,zp+2.59*n,f,j in(0,5) or n==t-1))
    for c,L in lots.items():
        met(B,np.concatenate([caisse(x,y,z,f=f) for x,y,z,f,_ in L]),matb(c))
    # passerelle vers le quai (+y), fenetres de la passerelle de commandement, garde-corps
    x0=-20.8;r=[(x0-1.1,14.6,.03),(x0+1.1,14.6,.03),(x0+1.1,8.7,zp+.03),(x0-1.1,8.7,zp+.03)];fr=BATIS.R(((x0),(14.6+8.7)/2,(zp+.06)/2),(1,0,0),(0,-1,0)) if hasattr(BATIS,'R') else None
    from lib_vt import quad
    quad(B,r,(0,.43,.9),'ind_larmee');quad(B,r[::-1],(0,-.43,-.9),'ind_larmee')
    for s in(-1,1):
        X=x0+s*1.1;[B.tube([(X,14.6-5.9*t,.03+zp*t),(X,14.6-5.9*t,1.0+zp*t)],.03,'ind_peint',5) for t in(0,.25,.5,.75,1.)];B.tube([(X,14.6,1.0),(X,8.7,1.0+zp)],.03,'ind_peint',5)
    if B.pres:
        B.col.extend([np.array([r[0],r[1],r[2]],float),np.array([r[0],r[2],r[3]],float)]);A1=Z['navire']['n1'].astype(float)[...,:3].copy();A1[...,2]+=dz;B.col.extend(list(A1))
def wagon(n,dz,h=None): return simple(n,'boite',dz=dz,h=h)
_g=json.load(open(Q+'gare/pret/gm_kit.json'));_b=open(Q+'gare/pret/gm_kit.bin','rb').read()
def lis(nom,couche,motif):
    o=[]
    for p in _g['assets'][nom]['parts'][couche]:
        if motif not in p['m']: continue
        q=np.frombuffer(_b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);n=np.frombuffer(_b,'i1',p['n']*4,p['r']).reshape(-1,4)[:,:3]/127.;u=np.frombuffer(_b,'<f4',p['n']*2,p['u']).reshape(-1,2);x=np.frombuffer(_b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int);o.append((p['m'],np.concatenate([q,n,u],1)[x].reshape(-1,3,8).astype(float)))
    return o
def loco_usine(B): A=mod('loco_jaune',B);A[...,:3]*=.8;met(B,A,mat('loco_jaune'),dz=.15);B.pres and bl(B,[(-5.9,5.9,-1.25,1.25,.3,3.7)])
def voie(B):
    for m,A in lis('gm_voie','near' if B.pres else 'moyen' if B.moyen else 'far','ballast'):
        MATT[m]=_g['mats'][m];met(B,A,m)
        if B.pres: B.col.extend(list(A[...,:3]))
    k=mat('rail');A=mod('rail',B);[met(B,A,k,dx=x,dz=.04) for x in(-4.,4.)]
    if B.pres: bl(B,[(-8,8,s*.80-.05,s*.80+.05,0,.34) for s in(-1,1)])
def plateau(B):
    """the flat wagon alone (its two tanks taken away) with a true container"""
    k=mat('wagon_citerne');A=mod('wagon_citerne',B);A=A[A[...,2].max(1)<1.28];met(B,A,k,dz=.31);C1=mod('conteneur',B).copy();C1[...,2]*=2.59/2.64;met(B,C1,mat('conteneur_orange','conteneur_bleu'),dx=-2.2,dz=1.55);B.pres and bl(B,[(-5.4,5.4,-1.2,1.2,.31,1.55),(-5.2,.8,-1.21,1.21,1.55,4.14)])
F2={'entrepot_pr_cargo','br_loco','gm_loco','gm_auto','gm_couvert','gm_couvert2','gm_plat','gm_plat2','gm_tomb','br_wagon_charbon','br_wagon_citerne','gm_voie'}
F.update({'entrepot_pr_cargo':navire,'br_loco':loco_usine,'gm_loco':wagon('loco_jaune',0.,4.4),'gm_auto':wagon('loco_rouge',.31,4.1),'gm_couvert':wagon('wagon_couvert',.31),'gm_couvert2':wagon('wagon_bois',.31),'gm_plat':wagon('wagon_citerne',.31),'gm_plat2':plateau,'gm_tomb':wagon('wagon_charbon',.31),'br_wagon_charbon':wagon('wagon_charbon',.15),'br_wagon_citerne':wagon('wagon_citerne',.15),'gm_voie':voie})
# memes formes, autre matiere : rien de plus a telecharger
ALIAS={'gm_voiture2':('gm_voiture',{'gm_voiture':'gm_voiture2'}),'br_wagon_charbon_b':('br_wagon_charbon',{}),'br_wagon_citerne_b':('br_wagon_citerne',{}),'cf_car2':('cf_car',{'cf_car':'cf_car2'}),'cf_car3':('cf_car',{'cf_car':'cf_car3'}),'br_camion_b':('br_camion',{'br_camion':'br_camion_b'}),'ht_camion':('br_camion',{'br_camion':'ht_camion'})}
for c in('bleu','creme','orange','vert'):
    for s in('','_b','_ouvert','_traversant','_plie'):
        n='tf_conteneur_%s%s'%(c,s);b='tf_conteneur_bleu'+(s if s in('_ouvert','_traversant') else '')
        if n!=b and not(s=='_plie' and c in('orange','vert')): ALIAS[n]=(b,{'conteneur_bleu':'conteneur_'+c,'boite_bleu':'boite_'+c})
if __name__=='__main__':
    P=BATIS.Paquet();import kit31
    KIT='tv_kit'+('2' if LOT=='2' else '')      # fab_tv.py 1 : voitures, conteneurs, rue ; fab_tv.py 2 : porte-conteneurs, trains, rails
    for n,f in F.items():
        if (n in F2)==(LOT=='2'): BATIS.fab(P,n,f,12)
    for n,(b,r) in ALIAS.items():
        if (b in F2)!=(LOT=='2'): continue
        a=copy.deepcopy(P.assets[b]);[matb(v[6:]) if v.startswith('boite_') else mat(v,'gm_voiture' if v.startswith('gm_') else 'conteneur_bleu' if v.startswith('cont') else None) for v in r.values()]
        for L in a['parts'].values():
            for p in L: p['m']='ind_tv_'+r.get(p['m'].replace('ind_tv_',''),p['m'].replace('ind_tv_',''))
        P.assets[n]=a
    [q.pop('vieux',None) for q in P.assets.values()]
    import batir as b,kit_bf;P.ecrit(D+'pret/'+KIT,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT})
    j=json.load(open(D+'pret/'+KIT+'.json'));j['mats'].update({m:MATT[m] for x in j['assets'].values() for L in x['parts'].values() for m in {p['m'] for p in L} if m in MATT});json.dump(j,open(D+'pret/'+KIT+'.json','w'),ensure_ascii=False,separators=(',',':'));manque={p['m'] for x in j['assets'].values() for L in x['parts'].values() for p in L}-set(j['mats']);assert not manque,manque
    print(len(j['assets']),'objets',len(j['mats']),'matieres',{k:v for k,v in list(j['mats'].items())[:1]},round(os.path.getsize(D+'pret/'+KIT+'.bin')/1e6,2),'Mo ; images',round(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret') if f.endswith('.webp'))/1e6,2),'Mo')
