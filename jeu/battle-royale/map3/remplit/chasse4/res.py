from marche import *;from voies_t import voies;import voies_t,collections
v=json.load(open(PR+'m2_voies.json'));print(collections.Counter(x['n'].split()[0] for x in v).most_common(40))
J=json.load(open('marche_avant.json'));I=[r for r in J['invisibles'] if r[1]=='RESEAU'];TT={}
for m in sorted({x['n'].split()[0] for x in v}):
    try: t=voies(PR,(m,))[0]
    except Exception as e: continue
    if len(t): TT[m]=cKDTree(seme(t.astype(float),.4)[0])
for r in I[:14]:
    p=r[2:5];print(p,r[0],sorted((round(float(T.query(p)[0]),1),m) for m,T in TT.items())[:5],'obj',sorted((round(math.dist(q[:2],p[:2])-rayon(n),1),n) for n in INST if n in KIT for q in INST[n] if math.dist(q[:2],p[:2])<rayon(n)+1)[:4])
