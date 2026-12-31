"""plan_couloirs.py : (hors chaine, une fois) les couloirs de couvert entre les 3 montagnes, les bois et la grande foret -> couloirs.json, lu par pose_foret2."""
import sys,os,time;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../foret',D+'/..',D]
from outil import *
import pose_foret as F
from interdits import interdit
t0=time.time();X=Map(D+'/essai/pret',D+'/essai/data');Z=(-660,985,-560,880);o=F.fenetre(X,*Z);o['x0'],o['y1']=Z[0],Z[3];x0,x1,y0,y1=Z
L=np.load(S+'remplit/routes/lieu.npz')['L'][R_-y1:R_-y0+1,x0+R_:x1+R_+1];cour=interdit(Z)
A=np.array([q[:2] for n,l in X.C['inst'].items() if n.startswith(('arbre','sapin','buisson')) for q in l if q[2]>-100]);h=np.histogram2d(A[:,1],A[:,0],bins=[np.arange(y0,y1+2)-.5,np.arange(x0,x1+2)-.5])[0][::-1];vert=F.gaussian_filter(h,6)
c=1+1.2*np.exp(-vert/.004)+25*(o['dur']<3)+7*(o['voie']<3)+20*(o['pente']>.75)+40*(o['eau']<1.5)+7*L+40*(o['cercle']<8)+20*(cour<2)-.5*((o['voie']>5)&(o['voie']<14))
print('grille',c.shape,round(time.time()-t0,1),'s',flush=True)
ET=dict(douce_foret=[(-520,395),(-490,530),(-255,747),(8,727),(210,700),(452,700)],chalet_foret=[(876,352),(765,420)],chalet_bois=[(905,318),(925,150),(838,-138)],bois_grande=[(735,-200),(612,-388)],bergerie=[(-520,300),(-470,405)])
R={}
for k,P in ET.items():
    s=[F.chemin(o,c,a,b) for a,b in zip(P[:-1],P[1:])];s=np.concatenate([q if i==0 else q[1:] for i,q in enumerate(s)]);l=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))];u=np.arange(0,l[-1],8.);Q=np.c_[np.interp(u,l,s[:,0]),np.interp(u,l,s[:,1])];ok=(o['voie']>3)&(o['dur']>3)&(o['eau']>2)&(L==0)&(o['pente']<.8);b=[float(F.at(o,ok,*q)) for q in Q]
    R[k]=np.round(Q,1).tolist();print(k,round(l[-1]),'m, libre',round(np.mean(b),2),[tuple(int(v) for v in q) for q in Q[::9]])
json.dump(R,open(D+'/couloirs.json','w'));print(round(time.time()-t0,1),'s')
