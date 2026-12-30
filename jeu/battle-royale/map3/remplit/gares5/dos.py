"""voir_g4.py sortie.jpg : planche des modeles g4_ (rendu de metro/voir.py)"""
import os,sys,json;I='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/gares4/';os.chdir(I+'../metro');sys.path.insert(0,'.');s=open('voir.py').read().split('\nw=lambda')[0].replace("'kit/pret/mt_kit","'../gares4/kit/pret/g4_kit").replace("'plan' not in str(c)","'plan' not in str(c) and 'signes' not in str(c)").replace("'kit/pret/'","'../gares4/kit/pret/'").replace('W,H=720,430','W,H=640,400');exec(s)


for n in('cl_chaise','ml_mb_chaisebureau','gm_banc','sf_m_casier','ml_mb_bureau','nu_distrib_b','nu_cabine','gu_table_carte'):
    try:
        T=np.concatenate([t[...,:3].reshape(-1,3) for m,t in tris(n,0,0,0,0)]);h=T[T[:,2]>T[:,2].max()*.8];b=T[(T[:,2]>T[:,2].max()*.35)&(T[:,2]<T[:,2].max()*.6)];print(n,'haut : y moyen',h[:,1].mean().round(2),'x',h[:,0].mean().round(2),'| milieu y',b[:,1].mean().round(2) if len(b) else '-','| y',T[:,1].min().round(2),T[:,1].max().round(2))
    except Exception as e: print(n,repr(e)[:80])

