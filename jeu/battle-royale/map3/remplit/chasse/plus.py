"""plus.py AVANT : arbres et rochers dans les murs ou les toits, petits objets l'un dans l'autre, routes bouchees, vehicules et helicos"""
from mesure import *;import collections
nom=sys.argv[1];FI=json.load(open(nom+'.json'));T,K,OB=fait();c,L=range_(T);bon=np.array([not NAT.match(n) for n,_ in OB]);F={}
rang={(n,round(q[0],2),round(q[1],2),round(q[2],2)):i for i,(n,q) in enumerate(OB)}
# nature contre le bati : T sans nature
k=bon[K];T1,K1=T[k],K[k];c1,L1=range_(T1);NA=[(n,q) for n,Q in INST.items() if re.match(r'^(arbre|sapin|souche|rocher)',n) for q in Q];P=np.array([q[:3] for _,q in NA],float)
d,w=gene(P,T1,K1,c1,L1,.5,1.8);h=P.copy();h[:,2]+=1.2
@njit
def toit(P,T,c,L,hmax):
    o=np.full(len(P),99.);w=np.full(len(P),-1,np.int32)
    for q in range(len(P)):
        x,y,z=P[q];i,j=int((x-O0)/G),int((y-O0)/G)
        for u in range(c[i*N+j],c[i*N+j+1]):
            t=L[u];ax,ay,az=T[t,0];bx,by,bz=T[t,1];cx,cy,cz=T[t,2];d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
            if abs(d)<1e-9: continue
            l1=((by-cy)*(x-cx)+(cx-bx)*(y-cy))/d;l2=((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/d;l3=1-l1-l2
            if l1<0 or l2<0 or l3<0: continue
            h=l1*az+l2*bz+l3*cz-z
            if .3<h<o[q]: o[q]=h;w[q]=t
    return o,w
u,wt=toit(P,T1,c1,L1,30.)
F['nature']=[[n,*q[:4],round(float(a),2),OB[b][0] if a<.3 else '',round(float(e),1),OB[K1[g]][0] if e<99 else ''] for (n,q),a,b,e,g in zip(NA,d,w,u,wt) if (a<.12 and not n.startswith('rocher') and not n.startswith('souche')) or (e<(12 if n[0] in 'as' and not n.startswith('souche') else 2.5))]
# petits objets l'un dans l'autre (centre a l'interieur d'un autre)
A=[];gros=np.ones(len(OB),bool);gros&=bon;O=[]
for f in FI:
    if max(f[6:9])<7 and f[8]>.35 and f[13]>1:
        F_=forme(f[0]);b0,b1=F_[1:];m=(b0+b1)/2;q=[f[1],f[2],f[3],f[4],f[5]];ct=[];bt=[]
        for a in range(8): v=np.array([math.cos(a*math.pi/4),math.sin(a*math.pi/4)]);r=min((b1-b0)[0]/2/max(abs(v[0]),1e-6),(b1-b0)[1]/2/max(abs(v[1]),1e-6));z=b0[2]+(b1-b0)[2]*.4;ct.append([m[0],m[1],z]);bt.append([m[0]+v[0]*r,m[1]+v[1]*r,z])
        s,w=rayons(tourne(np.array(ct),q),tourne(np.array(bt),q),rang.get((f[0],round(f[1],2),round(f[2],2),round(f[3],2)),-1),T,K,c,L,gros);j=int(s.argmin())
        if s[j]<.45: O.append(f[:5]+[f[8],round(float(s[j]),2),OB[w[j]][0]])
F['objets']=O
# routes : l'axe de chaque voie laisse-t-il passer une voiture ? largeur libre
W=json.load(open(DA+'m2_reseau.json'))['W'];O=[]
for v in W:
    p=np.array(v['P'],float)*[1,-1];z=np.array(v['h'],float);t=np.gradient(p,axis=0);t/=np.maximum(np.linalg.norm(t,axis=1),1e-9)[:,None];no=np.stack([-t[:,1],t[:,0]],-1);l=v['l']/2 if not v['rail'] else 1.2;S=np.arange(-l,l+.01,.4);Q=np.concatenate([np.c_[p+no*s,z] for s in S]);d,w=gene(Q,T,K,c,L,.45,1.5);d=d.reshape(len(S),-1);w=w.reshape(len(S),-1);li=(d>(1.05 if not v['rail'] else .2)).any(0) if not v['rail'] else (d[len(S)//2]>.6);i=0
    while i<len(li):
        if not li[i]:
            j=i
            while j<len(li) and not li[j]: j+=1
            m=(i+j)//2;g=collections.Counter(OB[x][0] for x in w[:,i:j].ravel() if x>=0).most_common(4);O.append([v['nom'],*p[m].round(1).tolist(),round(float(z[m]),1),round((j-i)*v['ds'],1),v['l'],g]);i=j
        i+=1
F['voie']=O
json.dump(F,open(nom+'_plus.json','w'))
print('nature',len(F['nature']),' '.join('%s(%.0f,%.0f mur%.2f %s toit%.1f %s)'%(o[0],o[1],o[2],o[5],o[6][:16],o[7],o[8][:16]) for o in F['nature'])[:3500])
print('objets',len(F['objets']),' '.join('%s(%.0f,%.0f %.2f %s)'%(o[0],o[1],o[2],o[6],o[7]) for o in F['objets'])[:6000])
print('voies',len(O));[print(' ',*o) for o in sorted(O,key=lambda o:-o[4])[:60]]
