"""vues34.py a1,a2,... : photos A PIED du remplissage (V3.4), 2 vues par lot ; memes aides que vues33.py."""
import sys as _s,re;_k=_s.argv[1].split(',') if len(_s.argv)>1 else None;_s.argv=_s.argv[:1]
exec(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/vues33.py').read().split("pied('v1_")[0]);O.clear()
pour={a['nom']:a for a in json.load(open(S+'remplit/scenes/sites.json'))}
def scene(nom,cle,d=20,haut=2.4,az=None):              # l'oeil du cote de la route, ou a l'angle demande
    a=pour[cle];x,y=a['x'],a['y']
    if az is None:
        b=min((float(np.hypot(*(np.array(w['P'])*[1,-1]-[x,y]).T).min()),n) for n,w in W.items());q=np.array(W[b[1]]['P'])*[1,-1];q=q[np.hypot(*(q-[x,y]).T).argmin()];az=math.degrees(math.atan2(q[1]-y,q[0]-x))+25
    ciel(nom,x,y,d,haut,az,1.2)
vu('a1_foret',610,700,1.5,14,40);vu('a2_foret2',690,640,1.5,14,40);vu('a3_douce_camp',-507,417,1.2,5,30);ciel('a4_douce_loin',-507,417,190,-34,100,0)
g=json.load(open(S+'remplit/scenes/../montagnes/plan.json')) if __import__('os').path.exists(S+'remplit/montagnes/plan.json') else None
ciel('a5_tours_loin',394,-78,330,6,215,45);ciel('a6_parvis',400,-70,46,2.2,215,14)
scene('b1_police','controle de police',22);scene('b2_barrage','barrage de police',22);scene('b3_depanneuse','depanneuse au travail',20);scene('b4_convoi','le convoi detruit',24);scene('b5_basket','terrain de basket',24);scene('b6_jeux','aire de jeux',22);scene('b7_eau','chateau d eau',34)
for i,n in enumerate(('station du port','station des champs','station de la grande route','grosse citerne','le camp de toile','l helico pose','la batterie','accident','poste militaire','hopital de campagne','voiture en feu, pompiers','le largage')):
    if n in pour: scene('c%d_%s'%(i+1,n.replace(' ','').replace(',','')[:14]),n,34 if 'station' in n or 'camp' in n else 26)
for i,(n,x,y) in enumerate((('aqueduc',-140,-496),('lac',290,330),('cinema',330,-540))): vu('d%d_%s'%(i+1,n),x,y,2,18,45)
for i,(n,x,y,d,ht,dz) in enumerate((('antenne',333,-521,70,2.5,24),('phare',-541,-180,55,2.5,14),('eoliennes',51,764,75,2.5,20),('train',282,462,34,5,3),('canon',600,-45,30,2.2,2),('sousmarin',262,-716,42,3,3),('tour',714,219,24,2.2,5),('ange',-128,190,22,2.2,6),('bombe',55,11,24,2.4,2),('peniche',-130,-185,40,5,1),('camion',338,728,24,4,1))): ciel('e%d_%s'%(i+1,n),x,y,d,ht,(250,300,210,120,60,200,250,270,290,320,140)[i],dz)
for i,(n,x,y,d,ht,az) in enumerate((('basevie',18,405,34,3,300),('stadeparking',-475,-2,34,3,40),('terminal',-425,-362,36,4,60),('stationecran',143,-557,30,2.4,200),('garagiste',-187,-262,30,2.4,30),('stationbrulee',128,-217,30,2.4,90),('travaux',0,-184,24,2.2,10),('accident1',-30,-318,18,2.2,200),('accident2',686,-335,18,2.2,120),('accident3',-258,118,18,2.2,60),('depot',27,355,34,4,200),('tole',772,117,34,3,150))): ciel('f%d_%s'%(i+1,n),x,y,d,ht,az,1.5)
ciel('m4_trou',30.5,195.5,4.5,3.2,205,-1.2);ciel('m5_trou2',-57,248,5,3.2,100,-1.);ciel('p1_port',-330,-300,55,9,250,3);ciel('p2_ville',210,-20,60,14,200,3);ciel('m6_bouche',28.1,188.5,8,1.2,137,.3);ciel('m7_bouche',28.1,188.5,6,3.5,145,-1.2);libre('m1_quai',62.1,195.3,11.85,19.5,221.6,12.9);libre('m2_tunnel',12.7,218.,10.95,-21.4,239.,12.);ciel('m3_bouche',29,195,9,.8,20,.8)
for i,(n,x,y,d,ht,az) in enumerate((('bois_douce',-559,347,14,1.,30),('bois_guetteurs',795,-216,14,1.,200),('shop0',0,0,0,0,0))[:2]): ciel('g%d_%s'%(i+1,n),x,y,d,ht,az,1.5)
for i,q in enumerate(P['shops'][:9]): ciel('h%d_shop'%(i+1),q[0],q[1],13,1.2,(q[3] if len(q)>3 else 0)-90,1.)
_V=[('pickup',v) for v in P['quads']][:3]
for i,(n,v) in enumerate(_V): ciel('i%d_auto'%(i+1),v[1] if isinstance(v[0],str) else v[0],v[2] if isinstance(v[0],str) else v[1],9,1.2,40,1.)
if _k and any(q[0]=='k' for q in _k):      # chaque lieu, a pied
    _d=set()
    for i,q in enumerate([*P['quartiers'],*P['petits']]):
        if q['nom'] in _d: continue
        _d.add(q['nom'])
        if 'k%d'%i in _k: vu('k%d_%s'%(i,re.sub('[^A-Z]','',q['nom'].upper())),q['centre'][0],q['centre'][1],3,22,48)
L=[l for l in O if not _k or l.split('|')[0].split('_')[0] in _k]
open('jeu/sortie/v34.vues','w').write(';'.join(L));print([l.split('|')[0] for l in L])
