"""plan_hb.py : COUDE-A-COUDE, vieux hameau de montagne en bois (29 dec.). Repere (u, v) en metres, u vers la droite, v vers l'eglise ; z = 0 = sol du hameau (altitude du plan3).
STYLE : chalets serres, soubassement de pierre, etages de bois, toits tres pentus qui debordent. TROIS COULEURS : bois brun chaud, pierre claire, ardoise gris chaud ; touches : volets rouges, fleurs aux balcons.
Soleil du jeu dans ce repere : il vient de la droite et un peu du bas (0.89,-0.39,0.46) : les facades qui regardent +u et -v sont eclairees.
UNE PHRASE PAR LIEU : l'eglise sur sa terrasse commande la place ; l'auberge regarde la place ; le moulin et son canal ferment l'est ; la grange ferme l'ouest ; dix maisons tiennent les ruelles."""
import json,math
_S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';_p=[l for l in json.load(open(_S+'terrain3/donnees/plan3.json'))['lieux'] if l['nom']=='COUDE-À-COUDE'][0]
O=(_p['x'],_p['y']);ZH=_p['z'];TOUR=_p['tour']+180.;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c);CONT=[L(*q) for q in _p['contour']]
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];ce=lambda w,d:rc(-w/2,w/2,-d/2,d/2)
# nom : place u, v, tour a, contour au sol local (facade = cote y mini)
BAT=dict(
 eglise=dict(u=0.,v=0.,a=0,P=rc(-9.9,5.5,17.,36.)),          # dessinee dans le repere du hameau, avec sa terrasse
 auberge=dict(u=-21.,v=1.,a=90,P=ce(11,14)),
 moulin=dict(u=34.,v=-4.,a=0,P=ce(9,12)),
 grange=dict(u=-23.2,v=-16.8,a=90,P=ce(16,13)),
 m1=dict(u=-20.5,v=15.2,a=90,P=ce(9.6,10.4)),m2=dict(u=-21.6,v=29.2,a=97,P=ce(10,9.6)),
 m3=dict(u=20.,v=5.8,a=-90,P=ce(10,9.6)),m4=dict(u=17.6,v=19.6,a=-90,P=ce(10.4,10)),m5=dict(u=18.6,v=33.4,a=-99,P=ce(9.4,10.6)),
 m6=dict(u=19.4,v=-8.6,a=180,P=ce(10.6,10)),m7=dict(u=5.2,v=-13.6,a=180,P=ce(10,10.4)),m8=dict(u=-7.8,v=-13.6,a=180,P=ce(9.2,10.4)),
 m9=dict(u=1.8,v=-28.8,a=173,P=ce(11,9.8)),m10=dict(u=17.8,v=-23.4,a=80,P=ce(9.6,9.8)),
 lavoir=dict(u=9.6,v=4.,a=-90,P=ce(6.4,3.6)))
PONTS=dict(pont1=dict(u=-20.5,v=(6.5+10.4)/2,a=90,l=3.9),pont2=dict(u=(.2-3.2)/2,v=-13.6,a=0,l=3.4))   # passerelles couvertes a l'etage : auberge <-> m1 ; m8 <-> m7
TERRASSE=(-12.,8.6,10.,38.,1.8);MARCHES=(-2.,5.,5.8,10.)       # u0,u1,v0,v1,hauteur ; grand escalier de l'eglise
CANAL=(39.1,42.1,-21.,16.)                                      # canal du moulin, murets de pierre au-dessus du sol
PLACE=[(-9.5,-8.2),(12.6,-8.2),(13.,-3.),(14.6,1.),(14.6,10.),(8.6,10.),(-12.,10.),(-13.8,8.),(-13.8,-4.4)]
RUES=[([(-60.,-6.4),(-13.,-6.4),(28.,-1.4)],3.9),([(-13.9,-3.),(-13.9,44.)],3.7),([(-30.,8.5),(-12.,8.5)],3.4),([(-30.,22.3),(-12.,22.3)],3.4),([(10.6,8.),(10.6,44.)],3.6),([(10.,12.6),(27.,12.6)],3.4),([(10.,26.7),(27.,26.7)],3.6),
 ([(-14.6,-6.),(-14.6,-36.)],3.6),([(-1.5,-7.),(-1.5,-21.)],3.3),([(-15.,-21.4),(13.,-21.4),(26.,-15.2)],3.4),([(11.9,-7.),(11.9,-24.)],3.2),([(27.2,-1.4),(27.2,-17.),(24.6,-34.)],4.2),([(27.2,-1.),(27.2,13.),(24.8,24.),(27.,44.)],3.8),([(-14.6,-35.),(-4.,-36.)],3.4)]
# places pour l'equipe suivante (vrais modeles gratuits) : sorte, u, v, z, tour, raison
PLACES=[('tables et bancs (4)',-11.6,1.,.6,90,'terrasse de l auberge, en rang'),('comptoir, etageres, tonneaux',-25.,4.4,.15,0,'salle de l auberge, mur du fond'),('tables (4)',-18.,1.,.15,0,'salle de l auberge'),('lits, armoires',-24.,1.,3.25,0,'chambres de l auberge'),
 ('bancs d eglise (2 x 6 rangs)',.5,26.,1.95,0,'nef, allee centrale libre de 2 m'),('autel et chandeliers',.5,34.4,1.95,0,'fond de l eglise'),('cloche',-7.2,19.7,13.,0,'chambre du clocher'),
 ('meules, sacs de farine',34.,-2.,.15,0,'salle du moulin'),('foin, charrette, outils',-25.,-17.,.05,90,'grange, au fond ; passage libre au milieu'),('stere de bois (3)',-14.,27.,0,90,'sous les toits de m1 et m2'),
 ('banc',-6.,8.8,0,0,'place, contre la terrasse'),('banc',7.,-7.6,0,180,'place, contre m7'),('lampadaire de fer (3)',-9.,9.,0,0,'angles de la place'),('poele, table, buffet',20.,6.,.15,0,'m1, m3, m7, m8 : une piece a vivre, une chambre en haut')]
def monde(n):
    b=BAT[n];c,s=math.cos(math.radians(b['a'])),math.sin(math.radians(b['a']));return [(b['u']+x*c-y*s,b['v']+x*s+y*c) for x,y in b['P']]
if __name__=='__main__':
    import sys;sys.path.insert(0,_S+'aerodrome/pylib');import shapely as sh
    P={n:sh.Polygon(monde(n)) for n in BAT};C=sh.Polygon(CONT);tr=[]
    N=list(P);[print('SE TOUCHENT',a,b,round(P[a].distance(P[b]),2)) for i,a in enumerate(N) for b in N[i+1:] if P[a].distance(P[b])<2.4 and not('eglise' in(a,b) and 0)]
    te=sh.box(TERRASSE[0],TERRASSE[2],TERRASSE[1],TERRASSE[3]);[print('terrasse pres de',n,round(te.distance(p),2)) for n,p in P.items() if n!='eglise' and te.distance(p)<3];[print('HORS CONTOUR',n) for n,p in P.items() if not C.contains(p)]
    al=sh.union_all(list(P.values())+[te]).buffer(3).buffer(-3);print('contour',[round(v) for v in C.bounds],'aire',round(C.area),'bati',round(sum(p.area for p in P.values())),'hameau',[round(v) for v in al.bounds])
    import gzip,numpy as np
    try:
        sys.path.insert(0,_S+'terrain3/donnees');from PIL import Image,ImageDraw
        k=7;w=int(C.bounds[2]-C.bounds[0]+10)*k;h=int(C.bounds[3]-C.bounds[1]+10)*k;f=lambda q:((q[0]-C.bounds[0]+5)*k,h-(q[1]-C.bounds[1]+5)*k);im=Image.new('RGB',(w,h),(120,150,90));d=ImageDraw.Draw(im);d.line([f(q) for q in CONT+CONT[:1]],fill=(255,255,255),width=3)
        for l,g in RUES: q=sh.LineString(l).buffer(g/2,cap_style='flat',join_style='round');d.polygon([f(p) for p in q.exterior.coords],fill=(200,190,170))
        d.polygon([f(p) for p in PLACE],fill=(215,205,185));d.polygon([f(p) for p in te.exterior.coords],fill=(180,170,150));x0,x1,y0,y1=CANAL;d.polygon([f(p) for p in rc(x0,x1,y0,y1)],fill=(80,130,170))
        for n,p in P.items(): d.polygon([f(q) for q in p.exterior.coords],fill=(140,90,55));d.text(f(p.centroid.coords[0]),n,fill=(255,255,255))
        im.save(_S+'hameau/plan.png')
    except Exception as e: print(e)
