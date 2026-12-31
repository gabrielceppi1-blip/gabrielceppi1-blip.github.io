"""vues_lieux.py <pret> <data> LIEU[:n] ... : pour chaque lieu, une vue du ciel et n vues au sol (points de bots dehors, au niveau du terrain, regard vers le coeur du lieu a travers l'axe le plus degage). Affiche la chaine VUES de l'etape vues."""
import sys,json,math,random,numpy as np
P=json.load(open(sys.argv[2].rstrip('/')+'/m2_placements.json'));Q={q['nom']:q for q in P['quartiers']};B=np.array([p[:3] for p in P['bots']['points']],float);O=[]
bas=np.full(len(B),False);cel={}
for x,y,z in B: k=(int(x//6),int(y//6));cel[k]=min(cel.get(k,1e9),z)
bas=np.array([z-cel[(int(x//6),int(y//6))]<.4 for x,y,z in B])
def seul(j): return (np.hypot(B[:,0]-B[j,0],B[:,1]-B[j,1])<5).sum()
for a in sys.argv[3:]:
    n,_,k=a.partition(':');q=Q[n];c=np.array(q['centre'][:2],float);d=np.hypot(B[:,0]-c[0],B[:,1]-c[1]);r=min(95.,np.percentile(d[d<170],85));z=np.median(B[d<r][:,2]);s=n.lower().encode('ascii','ignore').decode().replace("'",'').replace('-','')[:9]
    g=random.Random(n).choice([200,235,160]);O.append(f'{s}_ciel|11|clair|{c[0]+math.cos(math.radians(g))*(r+45):.1f},{c[1]+math.sin(math.radians(g))*(r+45):.1f}|{c[0]:.1f},{c[1]:.1f},0|{z+48:.1f}')
    J=np.nonzero(bas&(d<min(r,72)))[0];deja=[]
    # degagement : points de bots alignes devant (couloir de 2 m sur 30 m) = on voit loin sans etre colle a un mur
    F=[]
    for j in random.Random(1).sample(list(J),min(260,len(J))):
        for t in range(0,360,20):
            u=np.array([math.cos(math.radians(t)),math.sin(math.radians(t))]);v=B[J][:,:2]-B[j,:2];w=v@u;l=np.abs(v@np.array([-u[1],u[0]]));m=(w>2)&(w<34)&(l<2.2)&(np.abs(B[J][:,2]-B[j,2])<1.6);F.append((len(set((w[m]//4).astype(int))),j,t))
    F.sort(key=lambda e:-e[0])
    for e,j,t in F:
        if all(np.hypot(*(B[j,:2]-B[i,:2]))>38 for i in deja):
            deja.append(j);u=math.radians(t);O.append(f'{s}_{len(deja)}|11|clair|{B[j,0]:.1f},{B[j,1]:.1f}|{B[j,0]+22*math.cos(u):.1f},{B[j,1]+22*math.sin(u):.1f},2.2|{B[j,2]:.2f}')
        if len(deja)>=int(k or 2): break
print(';'.join(O))
