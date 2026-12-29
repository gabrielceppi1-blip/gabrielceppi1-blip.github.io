import pickle,struct,collections
from base import *
R_=pickle.load(open('inv.pkl','rb'));o=[]
for n,z,s,w,h,p in R_:
    if '+A' in s and n.endswith('_arm.webp'):
        b=brut(E[n][3]);i=12;q={}
        while i+8<=len(b): t=b[i:i+4].decode('latin1');l=struct.unpack('<I',b[i+4:i+8])[0];q[t]=l;i+=8+l+(l&1)
        o.append((n,z,q.get('ALPH',0),q.get('VP8 ',0),w))
print('ALPH',sum(x[2] for x in o)/1e6,'VP8',sum(x[3] for x in o)/1e6);print(sorted(o,key=lambda x:-x[2])[:5]);print(collections.Counter(x[0].split('_')[0] for x in o))
