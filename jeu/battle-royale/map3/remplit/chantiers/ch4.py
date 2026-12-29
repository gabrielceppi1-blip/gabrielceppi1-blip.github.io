from base import *
import re
X=Map('essai/pret','essai/data');O=occupe(X);dur=O[0]|O[2]|O[3];SI=[(s['x'],s['y']) for s in json.load(open('../scenes/sites.json'))];bp=np.array([p[:2] for p in X.PL['bots']['points']]);TB=cKDTree(bp)
print('acces main',[ (a['nom'],a.get('hb'),a['l'],round(X.TV.query(a['pts'][0])[0],1)) for a in json.load(open('../scenes/acces.json'))][3:9]);print('portes ca',[n for n in X.PL['portes_m'] if n.startswith('ca_')])
MES=[(18,405),(27,355),(-475,-2),(-387,72),(66,-396),(-425,-362),(772,117),(0,-184),(608,365),(563,-319)]
rng=np.random.default_rng(7)
def libre(x,y,cap,L,l,pm):
    c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap));U,V=np.meshgrid(np.arange(-L/2,L/2+.1,1.),np.arange(-l/2,l/2+.1,1.));dx,dy=(U*c-V*s).ravel(),(U*s+V*c).ravel();j=np.rint(x+dx+R_).astype(int);i=np.rint(R_-y-dy).astype(int)
    if dur[i,j].any(): return None
    A=np.c_[dx,dy,np.ones(len(dx))];h=X.H[i,j];p=np.linalg.lstsq(A,h,rcond=None)[0];g=math.hypot(p[0],p[1]);b=float(np.abs(A@p-h).max())
    return None if g>pm or b>.6 else (g,b,float(O[1][i,j].mean()))
R=[]
for w in X.W:
    if w.get('rail') or w['l']<4 or w['nom'].startswith('acces'): continue
    p=np.array(w['P'])*[1,-1];d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    for s in np.arange(10,d[-1]-10,6.):
        m=np.array([np.interp(s,d,p[:,0]),np.interp(s,d,p[:,1])]);q=np.array([np.interp(s+3,d,p[:,0]),np.interp(s+3,d,p[:,1])]);c=(q-m)/max(np.hypot(*(q-m)),1e-6);n=np.array([-c[1],c[0]]);cap=math.degrees(math.atan2(c[1],c[0]))
        no=min((math.hypot(m[0]-k[1],m[1]-k[2]),k[0]) for k in X.PL['noms'])
        if no[0]>135 or math.hypot(m[0]-JX,m[1]-JY)>JR-30: continue
        for sg in(1,-1):
            z=m+n*sg*(w['l']/2+6.3);r=libre(z[0],z[1],cap,15,10,.09)
            if r and min(math.hypot(z[0]-a,z[1]-b) for a,b in SI)>60 and min(math.hypot(z[0]-a,z[1]-b) for a,b in MES)>75: R.append((round(r[0]*200+r[1]*15+r[2]*40+no[0]*.1,1),round(z[0],1),round(z[1],1),round(cap if sg>0 else cap+180,0)%360,w['nom'],w['l'],no[1],round(no[0])))
R.sort();G=[];vu={}
for r in R:
    if all(math.hypot(r[1]-g[1],r[2]-g[2])>115 for g in G) and vu.get(r[6],0)<1: G.append(r);vu[r[6]]=1
print('ACCIDENTS',len(R),len(G));[print('  ',*g) for g in G[:24]]
AN=[(q[0],q[1],n) for n in('ca_choux','ca_salades','ca_haricots','bo_ble','bo_botte','botte_ronde','bo_ballots','ca_ruche_a','ca_linge','ca_abreuvoir') for q in X.C['inst'].get(n,[]) if q[2]>-100]+[(b['x'],b['y'],b['n']) for b in X.C['bat'] if re.search('maison|ferme|berger|grange|potager|cabane|cm_|pt_',b['n'])]
CB=[(q[0],q[1]) for n,l in X.C['inst'].items() if n.startswith(('ca_caban','ev_cabane')) for q in l if q[2]>-100]+[(g[1],g[2]) for g in G[:14]]
K=[]
for x,y,n in AN:
    for r_ in(10,14,19,25):
        for t in range(0,360,45):
            a,b=x+r_*math.cos(math.radians(t)),y+r_*math.sin(math.radians(t))
            if math.hypot(a-JX,b-JY)>JR-20 or min(math.hypot(a-u,b-v) for u,v in CB)<45 or min(math.hypot(a-u,b-v) for u,v in MES+SI)<45: continue
            g=libre(a,b,t,12,11,.1)
            if g: K.append((round(g[0]*150+g[1]*15+g[2]*40+r_*.3,1),round(a,1),round(b,1),(t+180)%360,n,min((round(math.hypot(a-k[1],b-k[2])),k[0]) for k in X.PL['noms'])))
K.sort(key=lambda k:k[:4]);C=[]
for k in K:
    if all(math.hypot(k[1]-c[1],k[2]-c[2])>75 for c in C): C.append(k)
print('CABANONS',len(K),len(C));[print('  ',*c) for c in C[:18]]
