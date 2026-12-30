"""bat5.py : pour chaque coffre ou bot dans une piece fermee, la porte battante (que le joueur ouvre) la plus proche du bord de la piece"""
import sys,os
exec(open('enferme.py').read().split("J=json.load(open(MES))")[0])
import glob
R=[r for f in sorted(glob.glob('enferme_*.json')) for r in json.load(open(f)) if r[1]!='sort' and (r[0][3]<2 or r[2]>40)];B=[]
for m,I in INST.items():
    for b in (KIT[m][1]['assets'][m].get('battants') or []) if m in KIT else []:
        for q in I: w=tourne(np.array([[[*b['d'],b['z']]]],float),q)[0,0];B.append((*w,m,b['w'],b['h']))
print('battants',len(B));BB=np.array([b[:3] for b in B])
for p,q,n,nv,c in R:
    z=appui(p[0],p[1],p[2]+.5,A[0],A[2],A[3],A[4],MT);a,s_,Q=fuite(p[0],p[1],z,*A[:5],MT,ro,2.0,9000)
    if s_ or a>900: print('SORT avec 2 m',p[:4]);continue
    d=cKDTree(Q).query(BB)[0];i=int(d.argmin());print(int(p[3]),[round(v,1) for v in p[:3]],'cases',a,'porte a',round(float(d[i]),2),B[i][3] if d[i]<3 else '-')
