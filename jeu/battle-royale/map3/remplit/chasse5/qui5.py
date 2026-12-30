import sys,os,json,math
W=os.getcwd()+'/';sys.path[:0]=[W+'../chasse3'];F=W+'../../final/etat/';os.environ.update(SORT=W+'tmp_f',PRET=F+'pret',CARTE=F+'pret',DATA=F+'data')
from marche import *;from voies_t import voies
S=json.load(open(PR+'m2_reseau.json'))['solides'];N=sorted({v['n'].split()[0] for v in json.load(open(PR+'m2_voies.json'))}-{'cable','marquage'});TR={}
for n in N: v=voies(PR,(n,))[0].astype(float);TR[n]=cKDTree(seme(v,.25)[0])
PY=cKDTree(np.concatenate([TR['pylone'].data,TR['socle'].data]));O=[]
for k,s in enumerate(S):
    if abs(s[5]-s[4]-5.5)<.02 and .8<math.hypot(s[2]-s[0],s[3]-s[1])<.9:
        x,y=(s[0]+s[2])/2,-(s[1]+s[3])/2;d=min(PY.query([x,y,z])[0] for z in np.arange(s[4],s[5]+.1,.5))
        if d>.6: O.append(k);print(k,round(x,1),round(y,1),'pylone le plus pres',round(d,1))
print('pieds sans pylone',len(O))
for x,y,z in((49.5,3.5,14),(49.5,3.5,18),(167.2,354.5,29),(167.4,353,35),(-544.5,-91,-1.)):
    print((x,y,z),{n:round(float(TR[n].query([x,y,z])[0]),2) for n in N if TR[n].query([x,y,z])[0]<8},[(m,round(math.hypot(q[0]-x,q[1]-y),1)) for m,I in INST.items() for q in I if math.hypot(q[0]-x,q[1]-y)<7][:8])
json.dump(O,open('pieds.json','w'))
