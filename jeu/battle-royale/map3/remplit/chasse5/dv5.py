import sys,os,json,math
W=os.getcwd()+'/';sys.path[:0]=[W+'../chasse3'];F=W+'../../final/etat/';os.environ.update(SORT=W+'tmp_f',PRET=F+'pret',CARTE=F+'pret',DATA=F+'data')
from marche import *;from voies_t import voies
S=json.load(open(PR+'m2_reseau.json'))['solides'];cl=tuple(sorted({v['n'].split()[0] for v in json.load(open(PR+'m2_voies.json'))}-{'cable','marquage'}));v=[voies(PR,cl)[0].astype(float)]
for a,b,c,e,z,f1,f2,*_ in C.get('soutiens') or []: v.append(np.array([[[a,b,f1],[c,e,f2],[c,e,z]],[[a,b,f1],[c,e,z],[a,b,z]]],float))
Z=np.load('fant5.npz');P,I,d=Z['P'],Z['I'],Z['d'];dv=cKDTree(seme(np.concatenate(v),.25)[0]).query(P[:,:3],distance_upper_bound=20)[0];O=[]
for k in range(len(S)):
    m=dv[I==k].min()
    if m>1.: O.append(k)
print('loin de tout ouvrage',len(O))
for k in O:
    x,y=(S[k][0]+S[k][2])/2,-(S[k][1]+S[k][3])/2;z=(S[k][4]+S[k][5])/2;print(k,[round(q,1) for q in S[k]],'ouvrage',round(float(dv[I==k].min()),1),'tout',round(float(d[I==k].min()),1),[m for _,m in sorted((math.hypot(q[0]-x,q[1]-y),m) for m,J in INST.items() for q in J if math.hypot(q[0]-x,q[1]-y)<6)[:3]])
json.dump(O,open('loin.json','w'))
