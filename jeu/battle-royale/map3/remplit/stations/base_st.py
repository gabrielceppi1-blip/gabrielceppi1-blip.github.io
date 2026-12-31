"""base_st.py : la map prete pour choisir (arbres ignores, routes a niveau marquees), sur le moteur de scenes/pose_scenes.py"""
import os,sys,json,math,gzip,time,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[ICI,ICI+'../scenes',ICI+'../routes',ICI+'..']
import pose_scenes as PS;from pose_scenes import R,rep,coin,rad,DUR,edt,JX,JY,JR
from outil import Map
from scipy.spatial import cKDTree
VEG=('arbre','sapin','buisson','ca_buisson','rocher_0','souche','dt_herbe','dt_feuilles')
def prepare():
    X=Map(ICI+'essai/pret',ICI+'essai/data')
    for n in list(X.C['inst']):
        if n.startswith(VEG): X.C['inst'][n]=[]
    a=R.A(X);J=json.load(open(X.P+'m2_voies.json'));B=gzip.open(X.P+'m2_voies.bin.gz').read();M=[]
    for f in J:
        if f['n'] in('mur','maconnerie','couronne','taille','socle','pylone','acier'):
            v=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);M.append(np.c_[v[:,0],-v[:,2]])
    K=cKDTree(np.concatenate(M));s=PS.Choix.__new__(PS.Choix);s.X,s.a=X,a
    for w,q in zip(a.W,X.W):      # depart d'acces seulement la ou la route est au niveau du champ, sans mur
        p=w['p'];n=np.gradient(p,axis=0);n=np.c_[-n[:,1],n[:,0]]/(np.hypot(*n.T)[:,None]+1e-9);h=np.array(q['h'],float);b=K.query(p)[0]<w['h']+4
        for k in(-1,1): z=p+n*k*(w['h']+3);b|=np.abs(h-a.sols(np.clip(z,-1278,1278)))>.55
        w['f']=w['f']|b
    return X,a,s
STATIONS=[(-217,160),(281,-16),(-217,744),(-389,-500),(875,-268)]
