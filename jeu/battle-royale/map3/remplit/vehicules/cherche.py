"""cherche.py <pret> <places.json> [combien] : trouve des places au bord des routes, loin des véhicules déjà là, et les écrit [genre, x, y, angle, lieu]."""
import sys;from terrain import *
pret,sortie=sys.argv[1].rstrip('/')+'/',sys.argv[2];N=int(sys.argv[3]) if len(sys.argv)>3 else 24;g=ouvre(pret);prepare(g,pret);J=json.load(open(pret+'m2_jeu.json'))
la=[v[1:3] for v in J['vehicules']]+[h[:2] for h in J['helis']];ANC=[(n[0],n[1],n[2]) if isinstance(n,list) else (n['n'],n['x'],n['y']) for n in J['noms']]
for m,O in g['C']['inst'].items():
    if any(s in m for s in('tv_station','pp_station','sol_station','br_pompes','ht_pompes')): ANC+=[('STATION',q[0],q[1]) for q in O]
GROS=('FORT','HAUTE','BRAISE','PORT','CASSE','BOIS-','TÔLE','GARE','BÉTON','COUP');NATURE=('PIERRE','VIEUX MOULIN','BERGERIE','LAC','OBSERV','ANTENNE','AQUEDUC','KIOSQUE','POTAGER','CITERNE','TUYAUX','CENT','VENT')
out=[]
while ANC and len(out)<N:
    k=max(range(len(ANC)),key=lambda i:min(math.hypot(ANC[i][1]-x,ANC[i][2]-y) for x,y in la));n,ax,ay=ANC.pop(k);loin=min(math.hypot(ax-x,ay-y) for x,y in la)
    if loin<38: break
    kind='gros' if any(s in n for s in GROS) and sum(q[0]=='gros' for q in out)<5 else 'quad' if any(s in n for s in NATURE) else 'pickup';hw,hl=GAB[kind];L=[]
    for w,p,h in g['R']:
        if w['rail'] or w['genre']=='rue': continue
        for i in np.where(np.hypot(p[:,0]-ax,p[:,1]-ay)<100)[0]:
            if i<3 or i>len(p)-4: continue
            d=p[i+2]-p[i-2];d/=np.linalg.norm(d)+1e-9;u=(p[i+3]-p[i]);u/=np.linalg.norm(u)+1e-9;v=(p[i]-p[i-3]);v/=np.linalg.norm(v)+1e-9
            if u@v<.995: continue
            for c in(1,-1):
                q=p[i]+c*np.array([d[1],-d[0]])*(w['l']/2+w['acc']*.5+hw+.15);h_=float(g['sol'](*q))
                if abs(h_-h[i])>.5 or min(math.hypot(q[0]-x,q[1]-y) for x,y in la)<32: continue
                f=d*c # on roule à droite : le nez suit la route, prêt à partir
                L.append((abs(math.hypot(q[0]-ax,q[1]-ay)-22),q[0],q[1],round(math.degrees(math.atan2(-f[0],f[1])))))
    L.sort();O=None;L=L[::3]
    if L: O=pris(g,ax,ay,112)
    for s,x,y,a in L:
        if not libre(g,O,kind,x,y,a): out.append([kind,round(float(x),2),round(float(y),2),a,n]);la.append([x,y]);break
    else: print('rien',n,len(L))
print(len(out));json.dump(out,open(sortie,'w'),ensure_ascii=False,indent=0)
for q in out:print(q)
