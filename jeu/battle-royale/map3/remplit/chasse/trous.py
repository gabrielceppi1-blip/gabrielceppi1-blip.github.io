"""trous.py : endroits de chaque voie (hors rail) sans bitume dessous, sur l'axe et a 35 % de la largeur -> trous.json [voie,x,y,long, combien des 5 files, z, i0,i1]"""
from mesure import *;from voies_t import voies
V,M=voies(PR,('chaussee','dalle','platelage','maconnerie','ballast'));c,L=range_(V);K=np.zeros(len(V),np.int32);O=[]
def couvert(P): 
    o=dessous(P,-1,V,K,c,L,.8)[0];return o>P[:,2]-.8
if __name__=='__main__':
    for iv,w in enumerate(json.load(open(DA+'m2_reseau.json'))['W']):
        if w['rail']: continue
        p=np.array(w['P'],float)*[1,-1];z=np.array(w['h'],float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];t=np.arange(0,s[-1],.2);q=np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])];h=np.interp(t,s,z);d=np.gradient(q,axis=0);d/=np.maximum(np.linalg.norm(d,axis=1),1e-9)[:,None];no=np.c_[-d[:,1],d[:,0]]
        f=np.array([couvert(np.c_[q+no*e*w['l'],h]) for e in(-.38,-.2,0,.2,.38)]);n=(~f).sum(0);b=n>=1;i=0
        while i<len(b):
            if b[i]:
                j=i
                while j<len(b) and b[j]: j+=1
                O.append([w['nom'],*q[(i+j)//2].round(1).tolist(),round((j-i)*.2,1),int(n[i:j].max()),round(float(h[(i+j)//2]),2),round(float(n[i:j].sum()*.2*w['l']/5),1)]);i=j
            i+=1
    O.sort(key=lambda o:-o[6]);json.dump(O,open('trous.json','w'));print(len(O),'trous ; aire',round(sum(o[6] for o in O)),'m2');[print(*o) for o in O[:32]]
