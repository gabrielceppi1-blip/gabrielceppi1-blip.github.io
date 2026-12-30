"""place.py <pret> <data> [total] : ajoute les véhicules de places.json à m2_jeu.json et m2_placements.json, APRÈS la pose de la map.
Chaque place est revérifiée sur la map du moment (objets, arbres, pente, eau, route) ; une place devenue mauvaise est sautée, une de réserve la remplace. Écrit aussi « stations » (où l'on répare). Se relance sans rien doubler.
À lancer avec /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python (numba)."""
import re;from terrain import *
pret,data=[a.rstrip('/')+'/' for a in sys.argv[1:3]];TOTAL=int(sys.argv[3]) if len(sys.argv)>3 else 40
g=ouvre(pret);prepare(g,pret);lis=lambda f:json.load(open(f,encoding='utf8'));J=lis(pret+'m2_jeu.json');P=lis(data+'m2_placements.json');L=lis(os.path.dirname(os.path.abspath(__file__))+'/places.json')
V=[v for v in J['vehicules'] if not any(math.hypot(v[1]-q[1],v[2]-q[2])<.5 for q in L)];av=len(V)
for i,(k,x,y,a) in enumerate(V):
    if k=='helico': continue
    k='gros' if k=='pickup' and i%10 in(3,8) else k;r=libre(g,pris(g,x,y,12),k,x,y,a,False)
    if r:      # la map a change sous lui (voie, gare, arbre) : la place libre la plus proche, a 25 m au plus
        m=next(((X,Y,A) for d in np.arange(3,25,1.5) for t in range(16) for A in(a,a+90) for X,Y in[(round(x+d*math.cos(t*math.pi/8),2),round(y+d*math.sin(t*math.pi/8),2))] if not libre(g,pris(g,X,Y,12),k,X,Y,A,False)),None)
        if m: V[i]=[V[i][0],*m]
        print('déjà là,',r,':',i,k,x,y,'->',m or 'laisse, a regarder')
bon=[]
for q in L:
    r=libre(g,pris(g,q[1],q[2],12),q[0],*q[1:4]) or ('véhicule' if any(math.hypot(v[1]-q[1],v[2]-q[2])<6 for v in V) else '')
    print('sautée :',q[4],r) if r else bon.append(q)
while bon and len(V)<TOTAL:
    # le jeu fait un camion ou un blindé des numéros finissant par 3 et 8 (modele() dans conduite2.js) : il faut une grande place
    gros=len(V)%10 in(3,8);q=next((b for b in bon if (b[0]=='gros')==gros),None) or (None if gros else next((b for b in bon if b[0]!='quad'),bon[0]))
    if q is None: q=next((b for b in bon if b[0]=='quad'),None)
    if q is None: break
    bon.remove(q);V.append(['quad' if q[0]=='quad' else 'pickup',*q[1:4]])
st=[]
for m,O in g['C']['inst'].items():
    if re.search(r'(tv|pp|sol)_station|pompes?$',m) and not re.search('incendie|eau',m):
        for q in O:
            if all(math.hypot(q[0]-x,q[1]-y)>8 for x,y in st): st.append([round(q[0],1),round(q[1],1)])
for f,j in((pret+'m2_jeu.json',J),(data+'m2_placements.json',P)):
    j['vehicules']=V;j['stations']=st
    if 'quads' in j: j['quads']=[v[1:] for v in V if v[0]=='quad']
    json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
pl=[(i,j) for i in range(len(V)) for j in range(i) if math.hypot(V[i][1]-V[j][1],V[i][2]-V[j][2])<6];assert not pl,pl
print(f"{av} véhicules + {len(V)-av} = {len(V)} ({sum(v[0]=='quad' for v in V)} quads), {len(st)} stations")
