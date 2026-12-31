"""fils.py : 5. chaque travee de PL.fils (3 fils, meme courbe que monde.js l.269) et chaque cable des voies contre les solides (batiments, objets) et la tete des arbres. -> fils_oter.json [x1,y1,x2,y2,raison]"""
from monde import *;import gzip,collections
b={n:L for n,L in INST.items() if not re.match(r'arbre|sapin|buisson|rocher|souche|rp_poteau|vt_fils|mo_fils',n)};T,K,OB=fait(b);c,L=range_(T)
AR=np.array([[q[0],q[1],q[2],q[4] if len(q)>4 and q[4] else 1] for n,l in INST.items() if n.startswith(('arbre','sapin')) for q in l]);from scipy.spatial import cKDTree;kd=cKDTree(AR[:,:2])
def juge(P,sauf_arbre=False):
    d,w=gene(P,T,K,c,L,-.25,.25);m=[(round(float(d[i]),2),OB[w[i]][0]) for i in np.where(d<.3)[0]];A=[]
    for p in P:
        for i in kd.query_ball_point(p[:2],2.6):
            a=AR[i];h=(p[2]-a[2])/a[3]
            if 2.5<h<13 and math.dist(p[:2],a[:2])<.6+1.9*a[3]*min(1,(13.5-h)/8): A.append(i)
    return m,sorted(set(A))
O=[];arb=set()
for a,b_,*k in PL['fils']:
    k=k[0] if k else 1.1;P=[]
    for s in(-.46,0,.46):
        f=lambda p:np.array([p[0]-math.sin(math.radians(p[3]))*s,p[1]+math.cos(math.radians(p[3]))*s,p[2]+5.75]);p,q=f(a),f(b_)
        for t in np.linspace(.04,.96,max(12,int(math.dist(a,b_)/.4))): w=p+(q-p)*t;w[2]-=k*4*t*(1-t);P.append(w)
    m,A=juge(np.array(P));lg=math.dist(a[:2],b_[:2])
    if m or A: print('travee',[round(v) for v in(*a[:2],*b_[:2])],'long %.0f'%lg,'touche',collections.Counter(n for _,n in m).most_common(3),'arbres',len(A))
    if m: O.append([a[0],a[1],b_[0],b_[1],'traverse '+m[0][1]])
    else: arb|=set(A)
json.dump(O,open('fils_oter.json','w'));json.dump([AR[i][:3].round(2).tolist() for i in arb],open('arbres_fils.json','w'));print(len(PL['fils']),'travees ;',len(O),'a oter ;',len(arb),'arbres dans les fils')
V=json.load(open(PR+'m2_voies.json'));B=np.frombuffer(gzip.open(PR+'m2_voies.bin.gz').read(),np.uint8);nb=0;R=collections.Counter()
for v in V:
    if v['n'].split()[0]!='cable' or not v['nv']: continue
    q=np.frombuffer(B[v['p']:v['p']+v['nv']*6].tobytes(),'<u2').reshape(-1,3)/65535.*np.array(v['sz'])+np.array(v['mn']);P=np.stack([q[:,0],-q[:,2],q[:,1]],-1);nb+=1;m,A=juge(P[::max(1,len(P)//400)])
    for d,n in m: R[(n,round(P[0][0]),round(P[0][1]))]+=1
    if A: R[('arbre',len(A),tuple(AR[A[0]][:2].round()))]+=1
print('cables des voies',nb,'touchent',R.most_common(12))
