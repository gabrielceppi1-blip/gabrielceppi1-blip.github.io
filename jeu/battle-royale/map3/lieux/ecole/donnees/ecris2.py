S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'ecole/';A=S+'aerodrome/donnees/'
open(D+'donnees/plan_er29.py','w').write('''"""plan_er29.py : plan_er.py dans la forme que lisent lieu_er.py, verifie_er.py et pose.py"""
import json,math,os,sys,glob,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/ecole/'
import plan_er as P9
from plan_er import W,L,O,TOUR,pente
NOM='DERNIER-RANG';_t=open(S+'equipes/aerodrome/donnees/plan_vd.py',encoding='utf8').read();exec(_t[_t.index('def tourne('):_t.index('def drue(')]);exec(_t[_t.index('def routes('):_t.index('def contour_l(')])
BAT={n:dict(b,zf=0.,Z=[0.]) for n,b in P9.BAT.items()};FERMES=('internat','gardien')
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
def coeur(G,U,V):
    d=np.full(np.shape(U),1e6)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<150: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(d>4)
KITS_=dict(er_kit='ecole',ml_kit_meubles='manoir',sf_meubles='hopital',tv_kit='transport');BOX={}
for k,e in KITS_.items():
    f=S+'equipes/%s/pret/%s.json'%(e,k)
    if os.path.exists(f):
        for n,a in json.load(open(f))['assets'].items(): P=a['parts']['near'];BOX[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0),k)
OBJ=P9.objets();HAUTS={q[0]:(float(max(-BOX[q[0]][0][0],BOX[q[0]][1][0])),float(max(-BOX[q[0]][0][1],BOX[q[0]][1][1]))) for q in OBJ if q[0] in BOX};HZ,CREUX,ENTRE={},{},{}
def cloture(): return []
GR=P9.GRILLE;CL=[((GR[0],GR[2]),(GR[1],GR[2])),((GR[1],GR[2]),P9.COIN_NE[0]),P9.COIN_NE,(P9.COIN_NE[1],P9.COIN_NO[0]),P9.COIN_NO,(P9.COIN_NO[1],(GR[0],GR[2]))]
def clos(u,v): return (GR[0]-1<u<GR[1]+1 and GR[2]-1.5<v<GR[3]+1) or (37<u<87 and -63<v<2) or (5<u<34 and -63<v<-40)
''')
open(D+'donnees/lieu_er.py','w').write('''"""lieu_er.py : terrain, matieres du sol et objets de DERNIER-RANG. z = 0 : la cour ; rues, dalles et terrains de sport sont le modele entrepot_er_sol, le terrain passe 7 cm dessous."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_er29 as PB').replace('from plan_vd import W','from plan_er29 import W').replace("D+'pylib'","SC+'equipes/aerodrome/pylib'").replace('VENT-DEBOUT','DERNIER-RANG'))
from shapely import affinity as AF
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:0. for n in PB.BAT};I=[];ARB=[];BUI=[];SHOP=[-14.,12.,None,0]
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
Z_=P9.surfaces(sh,AF);BIT_=Z_['ru'];AIRE_=sh.union_all([Z_[k] for k in('da','al','bk','sp')]);PAV=sh.union_all([BIT_,AIRE_]);BAT_=Z_['bat'];_p=sh.points(U,V);dPA=sh.distance(PAV,_p);dBI=sh.distance(BIT_,_p);dBA=sh.distance(BAT_,_p);dED=sh.distance(PAV.boundary,_p);dCL=np.minimum.reduce([PB.dseg(U,V,a,b) for a,b in PB.CL])
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();dr=droutes(G,_x,_y);ZL=P9.ZL;h=h0-ZL;d=np.minimum(dPA,np.maximum(dBA-1.,0.));n1,n2=bruit(5.,1),bruit(2.2,2);pe=PB.pente(U,V);clo=np.array([[PB.clos(a,b) for a,b in zip(x,y)] for x,y in zip(U,V)])
    # flat inside the fence, joins the land around in 14 m ; under the paving 7 cm lower
    lis=np.where(clo&(U<17),0.,1.);lis=nd.gaussian_filter(lis,1.);cible=h*s01((d-2.)/14.)*lis+(.05*n1+.02*n2)*s01((d-1.5)/4.)-.02
    k=1-s01((dCL-1.)/3.);cible=cible*(1-k)-.02*k;cible=np.where((dPA<.05)&(dED>.75),-.07+pe,cible);cible=np.where((dPA<.05)&(dED<=.75),-.05+pe,cible);cible=np.where((dBA<.05),-.12,cible)
    m=np.where((d<16.)|clo,1.,0.)*s01((dr-3.0)/2.4);m=np.maximum(nd.gaussian_filter(m,1.)*(dr>3.),((d<.6)|(dCL<1.4)|clo&(dCL<30))*(dr>3.3));HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0);w=(dBI<.5)&(dr>1.2);lim=np.maximum(pe,np.where(U<-60,-.55,-.25));HB[w]=np.minimum(HB[w],(ZL+lim-.05)[w]);H[I0:I1,J0:J1]=HB
    FO.clear();FO.update(rue=BIT_,trot=sh.Polygon(),place=AIRE_,routes=None);NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));BATS[:]=[['entrepot_er_'+n,b['u'],b['v'],0.,b['a']] for n,b in PB.BAT.items()]+[['entrepot_er_'+n,0.,0.,0.,0.] for n in('sol','grille_sud','grille_nord','grille_est','grille_ouest')]
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(clo|(d<9.)|(dCL<2.))&(dr>3.4);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.4);f=lambda D_,l:1-s01((D_-.1)/l);voie=f(np.minimum(dPA,dBA),.7);nu=1-voie
    te=t(3.,24,1.3,2.2);ga=t(2.4,25,1.5,2.3);ha=t(2.6,23,.9,1.6);use=np.exp(-((np.minimum(dPA,dBA)-.6)/.7)**2)*t(1.8,31,-.2,.9);te=np.maximum(te,use*.7);ga=np.maximum(ga,use*.5)       # worn earth in the last metre before the paving
    for k_,v in {0:nu*(20+165*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*np.where(ha>.5,150+55*ha,112+16*n2)*(1-.75*te),11:nu*190*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    ton=np.where(dBI<.5,236,51);K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);I.extend([list(o) for o in PB.OBJ]);ARB.extend([P9.ARBRE[n],float(u),float(v),round(q.uniform(0,360))] for u,v,n in P9.ARBRES)
''')
def tr(src,dst,L_):
    t=open(src,encoding='utf8').read()
    for a,b in L_: assert a in t,a[:90];t=t.replace(a,b)
    open(dst,'w',encoding='utf8').write(t)
tr(A+'verifie29.py',D+'donnees/verifie_er.py',[('equipes/aerodrome/','equipes/ecole/'),('import lieu29 as LB,plan_vd29 as PB','import lieu_er as LB,plan_er29 as PB'),('avant_vd29','avant_er'),('U0,V0,Z0=-144.,-72.,-6.;NU,NV,NZ=1152,576,166','U0,V0,Z0=-94.,-74.,-6.;NU,NV,NZ=760,592,130'),
 ("(D+'pret/vd_kit',","(D+'pret/er_kit',D+'../manoir/pret/ml_kit_meubles',D+'../hopital/pret/sf_meubles',"),("D+'pret/entrepot_vd_sol',*[D+'pret/entrepot_vd_'+n for n in PB.BAT]","*[D+'pret/entrepot_er_'+n for n in[*PB.BAT,'sol','grille_sud','grille_nord','grille_est','grille_ouest']]"),
 ('s0=(0.,-28.)','s0=(-26.,-20.)'),("NB={'hangar':3,'aerogare':3,'atelier':2,'pompiers':2,'hangar2':2,'hangar3':2}","NB={'principal':5,'gymnase':2,'cantine':2,'internat':0,'gardien':0}"),("'entrepot_vd_'+n","'entrepot_er_'+n"),('coffres_vd29','coffres_er'),('bots_vd29','bots_er')])
P=open(A+'pose.py',encoding='utf8').read();a=P.index('# modeles, images, formes de loin');b=P.index("LJ=js('m2_loin.json')");c=P.index('    P9=PB.P9;pg=lambda');d_=P.index('    im.save(m,quality=88)');e=P.index('for q in list(C[\'inst\'].get(\'vt_bac\',[])):');f_=P.index("if os.environ.get('COFFRES')")
P=P[:e]+P[f_:a]+'''# modeles, images, formes de loin
KT=PB.KITS_;UT={q[0] for q in LB.I};SRC=[D+'pret/']+[D+'../%s/pret/'%k for k in('manoir','hopital','transport','batir','vertige','beton','temoin','gare','fort','aerodrome')];trouve=lambda n:next((d+n for d in SRC if os.path.exists(d+n)),None)
FI=[*KT,*[q[0] for q in LB.BATS]];IM=set()
for k in FI:
    mt=json.load(open(trouve(k+'.json')))['mats'];IM|={v for m in mt.values() for v in(m.get('couleur'),m.get('relief'),m.get('rugosite_metal')) if v}
    for x in('.json','.bin'):
        if k.startswith(('er_','entrepot_er_')) or not os.path.exists(PR+k+x): shutil.copyfile(trouve(k+x),PR+k+x)
MQ=[n for n in sorted(IM) if not os.path.exists(PR+n) and not trouve(n)];[shutil.copyfile(trouve(n),PR+n) for n in sorted(IM) if trouve(n) and (n.startswith('er_') or not os.path.exists(PR+n))];print('images',len(IM),'introuvables',MQ[:8])
for k in('er_kit','ml_kit_meubles','sf_meubles'): PQ.update({n:[k] for n in json.load(open(PR+k+'.json'))['assets']})
[PQ.setdefault(n,['tv_kit']) for n in UT if PB.BOX.get(n,(0,0,''))[2]=='tv_kit'];PQ.update({q[0]:[q[0]] for q in LB.BATS})
'''+P[b:c]+'''    pg=lambda G_,c:[d.polygon([p(*q) for q in g.exterior.coords],fill=c) for g in sh.get_parts(G_) if g.geom_type=='Polygon'];Z_=LB.Z_
    pg(Z_['sp'],(196,110,84));pg(Z_['da'],(206,204,196));pg(Z_['al'],(190,120,100));pg(Z_['bk'],(112,120,124));pg(Z_['ru'],(122,124,128));[d.line([p(*a),p(*b)],fill=(236,232,220),width=max(1,round(.8*k))) for a,b in PB.CL]
    for n in PB.BAT: d.polygon([p(*z) for z in PB.contour_b(n)],fill=(240,150,96) if n=='principal' else (150,196,170) if n=='gymnase' else (236,206,160),outline=(96,92,86))
'''+P[d_:]
open(D+'essai/pose_tmp.py','w',encoding='utf8').write(P)
tr(D+'essai/pose_tmp.py',D+'donnees/pose.py',[('met VENT-DEBOUT','met DERNIER-RANG'),('import lieu29 as LB,plan_vd29 as PB','import lieu_er as LB,plan_er29 as PB'),("NOM='VENT-DEBOUT'","NOM='DERNIER-RANG'"),('avant_vd29','avant_er'),('bots_vd29','bots_er'),('ajouts_vd29','ajouts_er'),('coffres_vd29','coffres_er'),('bots_vd.json','bots_er.json'),
 ("json.load(open(D+'pret/vd_kit.json'))['assets']","json.load(open(D+'pret/er_kit.json'))['assets']"),("'bf_','vt_','gm_','vd_','pr_'))","'bf_','vt_','gm_','vd_','pr_','er_','ml_','sf_','cf_','tv_','break_'))"),('PB.P9.PISTE[0]-8<u<PB.P9.PISTE[1]+8 and PB.P9.GRILLE_V-3<v<62.','PB.clos(u,v)'),
 ("n=='entrepot_vd_sol' or","n[12:] not in PB.BAT or"),("('bf_','tf_','vt_','gm_','vd_')","('bf_','tf_','vt_','gm_','vd_','er_','ml_','sf_','cf_','tv_','break_')"),('vd_loin_marque','er_loin_marque'),("['vd_kit','tv_kit']+NOMU","FI"),("chaque image de l'aerodrome","chaque image de l'ecole")])
print('restes',[w for w in('vd_kit','P9.PISTE','aerodrome/don') if w in open(D+'donnees/pose.py').read()])
open(D+'donnees/tout_er.sh','w').write('''#!/bin/bash
# tout_er.sh : pose d'essai sur une copie de la map nue (deux fois), puis controle de ce qui flotte
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/ecole;cd $D/donnees;T=$D/essai/etat
rm -rf $T $D/donnees/avant_er.npz;mkdir -p $T;cp -r $E/final/avant_lieux/pret3 $T/pret;cp -r $E/final/avant_lieux/data3 $T/data
bash py.sh verifie_er.py $T/pret | cut -c1-600
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | tail -6 | cut -c1-420;md5sum $T/pret/m2_carte.json $T/pret/m2_jeu.json $T/pret/m2_sol.bin.gz $T/pret/m2_loin.bin.gz | cut -c1-8 | tr '\\n' ' ';echo;done
MAX=60 bash py.sh $E/final/flotte.py $T/pret DERNIER-RANG > $D/essai/flotte.log;grep -c . $D/essai/flotte.log;cut -c1-150 $D/essai/flotte.log | tail -${1:-14}
''')
# la visionneuse avec les objets
v=open(D+'donnees/vue_er.py').read()
if 'PB.OBJ' not in v:
    v=v.replace("for o in glob.glob(D+'essai/%s_*.jpg'%nom)","import plan_er29 as PB\nM+=['%s:%s:%s:%s,%s,%s,%s'%(PB.BOX[q[0]][2],q[0],lv,q[1],q[2],round((q[3] or 0)+.08,3),q[4]) for q in PB.OBJ]\nfor o in glob.glob(D+'essai/%s_*.jpg'%nom)",1).replace("S+'fort/pret'])","S+'fort/pret',S+'manoir/pret',S+'hopital/pret',S+'temoin/pret'])")
    open(D+'donnees/vue_er.py','w').write(v)
