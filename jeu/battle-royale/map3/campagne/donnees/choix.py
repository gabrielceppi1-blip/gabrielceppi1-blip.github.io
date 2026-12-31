"""choix.py : donne a chaque scene sa place (90 m d'ecart, voisines d'un autre type) -> places.json"""
from sol_ca import *
import scenes;CA=json.load(open(D+'essai/candidats.json'));P=[]
def pose(s,q,**k): P.append(dict(q,nom=s['nom'],fam=s['fam'],**k))
def meilleur(fam,L,ec=92,score=lambda q:0,filtre=lambda q:True):
    b=None
    for q in L:
        if not filtre(q): continue
        d=sorted((math.hypot(q['x']-p['x'],q['y']-p['y']),p['fam']) for p in P)
        if d and d[0][0]<ec or d and d[0][1]==fam and d[0][0]<(230 if fam!='cab' else 170): continue
        v=min(d[0][0] if d else 250,250)-900*q['pente']-60*q['re']-35*q['na']+score(q)
        if b is None or v>b[0]: b=(v,q)
    return b and b[1]
N_={f:[s for s in scenes.SC if s['fam']==f and not s.get('secours')] for f in('station','pont','cab','panneau','aire','haie')}
loin=lambda q:min(math.hypot(q['x']+189,q['y']-288),math.hypot(q['x']-228,q['y']+63))
for s in N_['station']: q=meilleur('station',CA['station'],420,lambda q:.25*min(loin(q),500)+20*(q['l']>6)-200*q['re'],lambda q:loin(q)>260);q and pose(s,q)
E=D+'essai/etat/';C=json.load(open(E+'pret/m2_carte.json'));H,_=lis_sol(E+'pret/m2_sol.bin.gz',C);G=json.load(open(E+'pret/m2_jeu.json'));QP=json.load(open(E+'data/m2_placements.json'));RI=np.array(C['riviere'],float);bz=np.concatenate([np.array(r)[:,:2] for r in G['routes']]);CO_=np.concatenate([np.array(q['contour'],float)[:,:2] for k in('quartiers','petits') for q in QP.get(k,[]) if len(q.get('contour') or [])>2]);BP=np.array([p[:2] for p in G['bots']['points']]);best=[]
for LP in(12.,16.,20.):
    for i in range(4,len(RI)-4):
        x,y,z=RI[i];t=RI[i+3,:2]-RI[i-3,:2];t/=np.linalg.norm(t);n=np.array([-t[1],t[0]]);s_=np.arange(-18,18.1,.25)
        if math.hypot(x-120,y-50)>930 or math.hypot(x-320,y+130)<75 or math.hypot(x-290,y-330)<178: continue
        w=haut(H,x+n[0]*s_,y+n[1]*s_)<z-.02
        if not w[72]: continue
        a=b=72
        while a>0 and w[a-1]: a-=1
        while b<len(w)-1 and w[b+1]: b+=1
        if a==0 or b==len(w)-1: continue
        L=(b-a)*.25;m=(s_[a]+s_[b])/2;X,Y=x+n[0]*m,y+n[1]*m;hL=LP/2;h1,h2=(haut(H,X+n[0]*e,Y+n[1]*e) for e in(-hL-.3,hL+.3));cl=[haut(H,X+n[0]*e,Y+n[1]*e) for e in(-hL-6,-hL-3,hL+3,hL+6)];pire=max(abs(cl[1]-h1),abs(cl[2]-h2),.6*abs(cl[0]-h1),.6*abs(cl[3]-h2),abs(h1-h2)*1.2);dr=np.hypot(bz[:,0]-X,bz[:,1]-Y).min();dl=np.hypot(CO_[:,0]-X,CO_[:,1]-Y).min();db=np.hypot(BP[:,0]-X,BP[:,1]-Y).min()
        if pire>1.35 or L>LP-2 or min(h1,h2)<z+.1 or max(h1,h2)>z+2.6 or dr<11 or dl<44 or db>70 or any(math.hypot(X-p['x'],Y-p['y'])<95 for p in P): continue
        best.append((float(pire+.02*dr),LP,round(float(X),2),round(float(Y),2),round(math.degrees(math.atan2(t[1],t[0]))%360,1),float(z)))
    if best: break
best.sort();print('pont',len(best),best[:1]);json.dump(dict(LP=best[0][1] if best else 12.),open(D+'donnees/pont.json','w'))
if best: pose(N_['pont'][0],dict(x=best[0][2],y=best[0][3],a=best[0][4],eau=best[0][5],pente=0,re=0,arb=0,na=0,riv=0,l=0,route='chemin'))
else: N_['aire'].append(next(s for s in scenes.SC if s.get('secours')))
eau=[s for s in N_['cab'] if s.get('eau')];q=meilleur('cab',CA['cab'],92,lambda q:-1.5*q['riv'],lambda q:q['riv']<70);pose(eau[0],q) if q else print('rien pres de l eau')
R_ST=[s for f in('cab','panneau','aire','haie') for s in N_[f] if s['nom'] not in {p['nom'] for p in P}];O=[];L_={f:[s for s in R_ST if s['fam']==f] for f in('cab','panneau','aire','haie')}
while any(L_.values()):
    for f in('cab','panneau','aire','haie'):
        if L_[f]: O.append(L_[f].pop(0))
O.sort(key=lambda s:s['fam']!='cab')           # les cabanons ont le moins de places : d'abord
for s in O:
    q=meilleur(s['fam'],CA[s['fam']],92,lambda q:6*min(q['arb'],5) if s['fam']!='panneau' else 15*(q['l']>6.4)-4*q['arb'],(lambda q:q['route']=='route') if 'bus' in s['nom'] else (lambda q:True))
    if q is None: print('PAS DE PLACE',s['nom']);continue
    pose(s,q)
def pr(i,Q): return min((math.hypot(Q[i]['x']-q['x'],Q[i]['y']-q['y']),q['fam']) for j,q in enumerate(Q) if j!=i)
for _ in range(12):            # deux voisines du meme type : l'une demenage
    bad=[i for i in range(len(P)) if pr(i,P)[1]==P[i]['fam'] and P[i]['fam'] in('cab','panneau','aire','haie')]
    if not bad: break
    p=P.pop(bad[0]);b=None
    for q in CA[p['fam']]:
        if 'bus' in p['nom'] and q['route']!='route': continue
        Q=P+[dict(q,fam=p['fam'])];d=pr(len(P),Q)
        if d[0]<92 or d[1]==p['fam'] or sum(pr(i,Q)[1]==Q[i]['fam'] for i in range(len(P)))>=len(bad): continue
        v=min(d[0],200)-900*q['pente']-35*q['na']
        if b is None or v>b[0]: b=(v,q)
    if b is None: P.append(p);break
    P.append(dict(b[1],nom=p['nom'],fam=p['fam']))
for i,p in enumerate(P): p['voisin']=min((round(math.hypot(p['x']-q['x'],p['y']-q['y'])),q['fam']) for j,q in enumerate(P) if j!=i)
print(len(P),'scenes ; ecart mini',min(p['voisin'][0] for p in P),'; voisine du meme type',[(p['nom'],p['voisin']) for p in P if p['voisin'][1]==p['fam']],'; pente maxi',max(p['pente'] for p in P))
print([(p['nom'][:14],round(p['x']),round(p['y']),p['pente'],p['arb']) for p in P if p['fam'] in('station','cab')])
json.dump(P,open(D+'donnees/places.json','w'),ensure_ascii=False,indent=0)
