import re
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'ecole/'
# ---- modeles : table + convertisseur
open(D+'outils/table_er.py','w').write('''"""table_er.py : vrais modeles de l'ecole (Sketchfab, CC Attribution). tour amene l'avant vers +x ; la taille juste est donnee par fab_er.py"""
M=dict(pupitre=dict(src='pupitre1',L=1.1,tour=-133,n=(1500,420,60),cote=512),panier=dict(src='panier1',L=2.1,tour=90,n=(2600,600,80),cote=512),panier_mur=dict(src='panier5',L=3.6,tour=-90,n=(3400,700,90),cote=512),
 tapis=dict(src='tapis1',garde='^Object_14$',L=2.0,tour=90,n=(300,100,12),cote=512),barre=dict(src='tapis1',garde='^Object_1[012]$',L=.95,tour=0,n=(1200,300,40),cote=512),but=dict(src='but24',garde='^Object_2$',L=1.4,tour=-90,n=(2200,600,90),cote=256),
 velos=dict(src='velos1',L=2.6,tour=0,n=(2400,600,80),cote=256),velo=dict(src='velo_a',L=1.75,tour=90,n=(4200,1000,120),cote=512),four=dict(src='cuisine1',L=.8,tour=-90,n=(2600,600,60),cote=512),
 tablecantine=dict(src='cantine1',L=3.4,tour=0,n=(2600,700,90),cote=512),banc=dict(src='banclong1',garde='^Object_6$',L=1.7,tour=0,n=(700,220,30),cote=512))
''')
t=open(S+'hopital/outils/convertit.py').read();t=t.replace('from table import M','from table_er import M').replace("D=Q+'hopital/'","D=Q+'ecole/'").replace("Q+'hopital/libres/sk/'","Q+'ecole/libres/sk/'");assert 'hopital' not in t.split('import bpy')[1],[l for l in t.split('\n') if 'hopital' in l][:3]
open(D+'outils/convertit_er.py','w').write(t)
# ---- plan : surfaces, pentes, meubles
p=open(D+'donnees/plan_er.py').read().split('# ==== 2e morceau')[0]
p+='''# ==== 2e morceau : sols communs au modele et au terrain, bouts de rue en pente, tout ce qui habite le lieu
import numpy as np
def pente(u,v):
    """the two ends of the street go down to the real road, then dive just under it"""
    u,v=np.asarray(u,float),np.asarray(v,float);c=lambda t:np.clip(t,0,1);return -.50*c((-60.-u)/13.)-.25*c((-73.-u)/3.)-np.where(u>20.95,.22*c((v-1.)/4.5)+.25*c((v-5.5)/2.5),0.)
def surfaces(sh,AF):
    bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);bat=sh.union_all([AF.translate(AF.rotate(sh.Polygon(b['P']),b['a'],origin=(0,0)),b['u'],b['v']) for b in BAT.values()]+[sh.box(-31.5,23.6,-20.5,28)])
    ru=sh.union_all([sh.LineString(RUE).buffer(RUE_L,cap_style='round',join_style='round',quad_segs=6),bo(CARS)]).buffer(2.5).buffer(-2.5);bk,al,sp=bo(BASKET),bo(ALLEE),bo(SPORT)
    da=sh.union_all([sh.box(-53.2,-3,1.6,28),bat.buffer(1.3,join_style='mitre').intersection(sh.box(-53.6,2.5,1.6,41.6)),sh.box(-53.9,-33.8,-51.5,-3),sh.box(-51.6,-33.8,-29,-32.4),sh.box(-17.4,-24,-14,-3),sh.box(-23.1,-32.1,-19.7,-29.9),sh.box(1.5,-1.9,21.2,.9),sh.box(26.8,-17,37,-13),sh.box(-27.4,41,-24.6,52.),sh.box(40.,-27.,66.,-25.),sh.box(51,-32,57,-26)]).difference(bat.buffer(-.3,join_style='mitre')).difference(sh.union_all([al,bk,ru]))
    return dict(bat=bat,ru=ru,bk=bk,al=al,sp=sp,da=da,bouts=sh.union_all([sh.box(-80,-60,-59,-30),sh.box(20.9,.9,30,12)]),jonc=sh.union_all([sh.Point(RUE[0]).buffer(4.),sh.Point(RUE[-1]).buffer(3.4)]))
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
DEDANS=[];DEHORS=[]          # DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
def _a(n,L_): DEDANS.extend((n,*q) for q in L_)
R0,R1,R2=.45,4.65,8.65
def _classe(s,ya,z): X=20.4*s;_a('principal',[('er_rangee',X,ya+4.5+2.0*k,z,-90) for k in range(3)]+[('ml_mb_bureau',X,ya+2.35,z,0),('ml_mb_chaise',X,ya+1.5,z,180)])
for s_,y_,z_ in((-1,-23.76,R0),(-1,-12.,R0),(-1,0.,R0),(1,-23.76,R0),(-1,-23.76,R1),(-1,-12.,R1),(-1,0.,R1)): _classe(s_,y_,z_)
_a('principal',[('sf_m_casier',s*16.83,ya+4.2+.76*k,R0,0 if s<0 else 180) for s,ya in((-1,-23.76),(-1,-12.),(1,-23.76)) for k in range(4)])
_a('principal',[('er_banc',-5.08,5.7,R0,90),('er_banc',5.08,5.7,R0,90),('ml_mb_horloge',2.9,11.47,R0,0),('ml_mb_bureau',-2.9,10.25,R0,180),('ml_mb_chaise',-2.9,11.1,R0,0),('sf_m_plante',-4.85,11.25,R0,0),('sf_m_plante',4.85,11.25,R0,40),
 ('ml_mb_bureau',-8.6,10.2,R0,180),('ml_mb_chaisebureau',-8.6,11.1,R0,0),('ml_mb_biblio_h',-10.5,5.4,R0,90),('ml_mb_club',-6.35,4.4,R0,-90),
 ('sf_m_bureau',8.6,10.2,R0,90),('sf_m_chaise_b',8.6,11.05,R0,-90),('sf_m_pc',8.6,10.2,R0+.72,90),('ml_mb_armoire_b',10.35,5.4,R0,-90)])
_a('principal',[('ml_mb_grandbiblio',17.5,-6.5+2.6*k,R0,90) for k in range(5)]+[('ml_mb_grandbiblio',24.35,y+d,R0,a) for y in(-6.,0.,6.) for d,a in((-.23,0),(.23,180))]+[('ml_mb_table',20.4,y,R0,0) for y in(-6.,0.,6.)]+[('ml_mb_chaise',20.4+dx,y+d,R0,a) for y,dx,d,a in((-6.,-.55,-.95,180),(-6.,.55,-.95,180),(-6.,0.,.95,0),(0.,.5,-.95,180),(0.,-.5,.95,0),(0.,.55,.95,0),(6.,0.,-.95,180),(6.,-.4,.95,0))]+[('ml_mb_globe',20.4,9.1,R0,0)])
_a('principal',[('ml_mb_piano',3.6,5.5,R1,-90),('er_banc',-2.6,5.6,R1,90),('er_banc',-3.9,5.6,R1,90),('ml_mb_chester',25.05,-17.5,R1,-90),('ml_mb_club',21.4,-16.5,R1,90),('ml_mb_club',21.4,-18.5,R1,90),('ml_mb_table',23.3,-17.5,R1,90)]+[('sf_m_lit_vieux',24.6,-9.4+2.2*k,R1,180) for k in range(4)]+[('ml_mb_armoire',17.75,-6.,R1,90),('ml_mb_table',21.2,6.,R1,90),('ml_mb_chaise',20.15,6.,R1,90),('ml_mb_chaise',22.25,6.,R1,-90)])
_a('principal',[('ml_mb_lit_fer',-23.75,y,R2,90) for y in(-16.5,-10.5,-4.5,1.5)]+[('ml_mb_malle',-22.3,y,R2,90) for y in(-16.5,-10.5,-4.5)]+[('ml_mb_armoire',23.9,-10.5,R2,-90),('ml_mb_malle',23.9,-4.5,R2,90),('ml_mb_malle',23.9,1.5,R2,90)])
_a('cantine',[('er_tablecantine',x,y,.13,0) for y in(-7.6,-4.8,-2.) for x in(-2.75,2.75)]+[('er_banc',-8.02,y,.10,90) for y in(-4.4,4.4)]+[('er_four',-3.5,9.25,.13,-90),('er_four',-2.05,9.25,.13,-90),('sf_m_lavabo',2.6,9.5,.13,-90),('sf_m_lavabo',3.5,9.5,.13,-90),('ml_mb_table',-2.6,6.2,.13,0)])
_a('gymnase',[('er_panier_mur',0.,-13.72,.13,90),('er_panier_mur',0.,10.56,.13,-90)]+[('er_tapis',8.1,2.6+1.3*k,.14,0) for k in range(4)]+[('er_barre',8.1,-3.4,.13,90),('er_barre',8.1,-5.2,.13,90),('er_banc',9.2,-8.4,.13,90),('er_banc',9.2,-10.8,.13,90),('er_banc',-9.2,-4.6,.13,90),('sf_m_casier',-13.7,3.2,.13,-90),('sf_m_casier',-13.7,-4.0,.13,90),('sf_m_casier',-13.7,-4.82,.13,-90)])
DEHORS+=[('cf_car',12.2,-53.9,0.,90),('cf_car2',16.8,-53.9,0.,90),('break_bleu',21.4,-50.6,0.,90),('er_panier',-44.,-31.9,.03,90),('er_panier',-44.,-5.1,.03,-90),('er_but',42.,-46.,.02,0),('er_but',82.,-46.,.02,180)]
DEHORS+=[('vt_banc',u,v,None,a) for u,a in((-29.9,90),(-22.1,-90)) for v in(-24.,-14.5,-5.5)]+[('vt_poubelles',.8,-16.5,None,90),('vt_poubelles',38.6,-20.5,None,90),('er_velos',10.9,-20.,None,90)]+[('er_velo',10.35,-20.9+.6*k,None,0) for k in range(4)]
ARBRE=dict(tilleul='arbre_erable',platane='arbre_hetre',peuplier='arbre_peuplier')
def objets():
    """everything in place coordinates: name, u, v, z (or None), turn"""
    return [(n,*[round(k,3) for k in _loc(b,x,y)],z,(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES);assert TOTAL<=180,TOTAL
'''
open(D+'donnees/plan_er.py','w').write(p)
# ---- batiments : plafonds clairs, dalles deux fois plus petites, chocs des meubles, bouts de rue
q=open(D+'donnees/bat_er.py').read();open(D+'essai/bat_er_avant.py','w').write(q)
def ch(a,b,k=1):
    global q;assert q.count(a)==k,(q.count(a),a[:80]);q=q.replace(a,b)
if 'ind_im_enduit_er_plaf' not in q:
    ch("import plan_er as PL\n","import plan_er as PL\nPLAF='ind_im_enduit_er_plaf';MATL[PLAF]=dict(couleur='er_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5      # plafonds clairs ; dalles deux fois plus petites\n")
    a=q.index("    bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);bat=sh.union_all(");b_=q.index("    p=5. if B.pres else 10. if B.moyen else 40.\n")
    q=q[:a]+"    bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);Z_=PL.surfaces(sh,AF);bat,ru,bk,al,sp,da,bouts,jonc=[Z_[k] for k in('bat','ru','bk','al','sp','da','bouts','jonc')];pe=lambda c:float(PL.pente(*c[:2]));fin=1.5 if B.pres else 3. if B.moyen else 8.\n"+q[b_:]
    ch("quad(B,[(*c,z) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)","quad(B,[(*c[:2],z+pe(c)) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)")
    ch("quad(B,[(*a,z-.4),(*b_,z-.4),(*b_,z),(*a,z)],","quad(B,[(*a[:2],z-.4+pe(a)),(*b_[:2],z-.4+pe(b_)),(*b_[:2],z+pe(b_)),(*a[:2],z+pe(a))],")
    ch("pose_(ru,BIT,0.);","pose_(ru.difference(bouts),BIT,0.);pose_(ru.intersection(bouts),BIT,0.,pas=fin);")
    ch("for g,z in((ru,0.),","for g,z in((ru.segmentize(3.),0.),")
    ch("pose_(ru.buffer(.16,join_style='mitre').difference(ru).difference(tout),PIE,.05,0,True,20.)","bd=ru.buffer(.16,join_style='mitre').difference(ru).difference(tout).difference(jonc);pose_(bd.difference(bouts),PIE,.05,0,True,20.);pose_(bd.intersection(bouts),PIE,.05,0,True,fin)")
    ch("TOUS=dict(principal=principal,","""BX_={}
def boites():
    \"\"\"collision box of every piece of furniture that has none of its own (kits of the manor and the hospital)\"\"\"
    import json
    for f in('manoir/pret/ml_kit_meubles','hopital/pret/sf_meubles'):
        for n,a in json.load(open(D+'../'+f+'.json'))['assets'].items(): P=a['parts']['near'];BX_[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        BX_ or boites()
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or o not in BX_ or o=='sf_m_pc': continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_chaisebureau':.48,'sf_m_chaise_b':.48,'ml_mb_club':.55,'ml_mb_chester':.55,'ml_mb_lit_fer':.62,'sf_m_lit_vieux':.62,'ml_mb_globe':.9}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(principal=principal,""")
    ch("rentre(TOUS.get(n,herbe))","rentre(avec(n,TOUS.get(n,herbe)))")
open(D+'donnees/bat_er.py','w').write(q)
# ---- image du plafond
import numpy as np
from PIL import Image
r=np.random.default_rng(4);o=np.zeros((512,512))
for n,k in((4,1.),(9,.6),(24,.35)): z=r.random((n,n));z=np.pad(z,1,mode='wrap');o+=k*np.asarray(Image.fromarray(z.astype('f4')).resize((int(512*(n+2)/n),)*2,Image.BICUBIC))[int(512/n):int(512/n)+512,int(512/n):int(512/n)+512]
o=(o-o.mean())/o.std();Image.fromarray(np.clip(np.array([250,248,241])*(1+.008*o[...,None]+.006*r.standard_normal((512,512,1))),0,255).astype('u1')).save(D+'pret/er_plafond_col.webp',quality=86)
import sys;sys.path.insert(0,D+'donnees');import plan_er as PL;print('TOTAL',PL.TOTAL,'dedans',len(PL.DEDANS),'dehors',len(PL.DEHORS),'arbres',len(PL.ARBRES))
