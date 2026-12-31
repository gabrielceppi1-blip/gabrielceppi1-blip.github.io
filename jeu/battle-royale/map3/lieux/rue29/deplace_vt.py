"""deplace_vt.py : les derniers objets qui avaient un coin en l'air vont a la place plate la plus proche"""
import sys,json,math,numpy as np;sys.path.insert(0,'.')
import plan_vt as PB,lieu_vt as LB
from scipy import ndimage as nd
P='../essai/pret/';C=json.load(open(P+'m2_carte.json'));H,_=LB.lis_sol(P+'m2_sol.bin.gz',C);h=json.load(open('hauts.json'));a=json.load(open('ajouts_vt.json'));b=json.load(open('bots_vt.json'));T=b['garde']+a
def pente(q,u,v):
    A,B=PB.HAUTS[q[0]];t=math.radians(q[4]);X,Y=np.meshgrid(np.linspace(-A,A,9),np.linspace(-B,B,5));U,V=u+X*math.cos(t)-Y*math.sin(t),v+X*math.sin(t)+Y*math.cos(t);x,y=PB.W(U,V);z=nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1);return float(np.ptp(z)),U,V
def libre(q,U,V):
    if min(float(PB.dpoly(U,V,PB.contour_b(n)).min()) for n in PB.BAT)<2.8 or float(PB.drue(U,V).min())<.5: return False
    for o in T:
        if o is q or o[0] not in PB.HAUTS or o[3] is not None: continue
        A,B=PB.HAUTS[o[0]];t=math.radians(o[4]);x,y=(U-o[1])*math.cos(t)+(V-o[2])*math.sin(t),-(U-o[1])*math.sin(t)+(V-o[2])*math.cos(t)
        if ((abs(x)<A+.9)&(abs(y)<B+.9)).any(): return False
    return all(math.hypot(q0[0]-u_,q0[1]-v_)>2.2 for q0 in PB.portes() for u_,v_ in((float(U.mean()),float(V.mean())),))
for X,Y in((180.3,-120.3),(189.6,-133.7)):
    u0,v0=PB.L(X,Y);q=min((o for o in T if o[0] in('vt_etals','vt_camion_glace') and o[3] is None),key=lambda o:math.hypot(o[1]-u0,o[2]-v0));K=[]
    for r in np.arange(0,14,.5):
        for g in range(0,360,20):
            u,v=q[1]+r*math.cos(math.radians(g)),q[2]+r*math.sin(math.radians(g));p,U,V=pente(q,u,v)
            if p<.22 and libre(q,U,V): K.append((r,p,u,v))
    print(q[0],[round(t,1) for t in q[1:3]],'pente avant %.2f'%pente(q,q[1],q[2])[0],'->',[round(t,2) for t in min(K)] if K else 'AUCUNE PLACE : retire');n=min(K) if K else None
    for L,k in((h,3),(a,4)):
        i=next((i for i,o in enumerate(L) if math.hypot(o[1]-q[1],o[2]-q[2])<.06),None)
        if i is not None:
            if n: L[i][1],L[i][2]=round(float(n[2]),1),round(float(n[3]),1)
            elif L is a: a.pop(i)
            print('  ecrit dans','hauts' if L is h else 'ajouts');break
json.dump(h,open('hauts.json','w'));json.dump(a,open('ajouts_vt.json','w'))
