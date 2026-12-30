"""fant5.py : murs du reseau (m2_reseau « solides ») dont la partie a hauteur d'homme est a plus de 50 cm de tout ce qui se voit -> reseau_oter.json (candidats)"""
import sys,os,json,math
W=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[W+'../chasse3'];F=W+'../../final/etat/';os.environ.update(SORT=W+'tmp_f',PRET=F+'pret',CARTE=F+'pret',DATA=F+'data')
from marche import *;from voies_t import voies
S=json.load(open(PR+'m2_reseau.json'))['solides'];H=np.load(E+'serre/sol_neuf.npz')['H'];cl=sorted({v['n'].split()[0] for v in json.load(open(PR+'m2_voies.json'))}-{'cable','marquage'});P=[];I=[]
for k,(a,b,c,e,z0,z1) in enumerate(S):
    L=max(2,int(math.hypot(c-a,e-b)/.4)+1)
    for t in np.linspace(0,1,L):
        x,y=a+(c-a)*t,-(b+(e-b)*t);h=max(z0,min(z1,H[int(1280-y),int(1280+x)]))
        for z in np.arange(z0,z1+.01,.4): P.append([x,y,z,h]);I.append(k)
P=np.array(P);I=np.array(I);d=np.full(len(P),9.);v=[voies(PR,tuple(cl))[0].astype(float)]
for a,b,c,e,z,f1,f2,*_ in C.get('soutiens') or []: v.append(np.array([[[a,b,f1],[c,e,f2],[c,e,z]],[[a,b,f1],[c,e,z],[a,b,z]]],float))
d=np.minimum(d,cKDTree(seme(np.concatenate(v),.25)[0]).query(P[:,:3],distance_upper_bound=3)[0]);TP=cKDTree(P[:,:2])
for m in INST:
    if m not in KIT: continue
    r=rayon(m);TR=None
    for q in INST[m]:
        k=np.array(TP.query_ball_point(q[:2],r*(q[4] if len(q)>4 and q[4] else 1)+1),int)
        if not len(k): continue
        if TR is None:
            w=vis(m)[0]
            if not len(w): break
            TR=cKDTree(seme(w,.2)[0])
        p,s=local(P[k,:3],q);d[k]=np.minimum(d[k],TR.query(p)[0]*s)
np.savez(W+'fant5.npz',P=P,I=I,d=d);O=[]
for k in range(len(S)):
    j=I==k;h=P[j,2]-P[j,3];o=(h>.3)&(h<2.2)
    if o.any() and np.median(d[j][o])>.5 and d[j].min()>.35: O.append(k)
import collections;print(len(S),'candidats',len(O),'m',round(sum(math.hypot(S[k][2]-S[k][0],S[k][3]-S[k][1]) for k in O)))
for k in O: j=I==k;print(k,[round(v,1) for v in S[k]],'dmin',round(float(d[j].min()),2),'med',round(float(np.median(d[j])),2),'sol',round(float(P[j,3].mean()),1))
json.dump([S[k] for k in O],open(W+'reseau_oter.json','w'),separators=(',',':'))
