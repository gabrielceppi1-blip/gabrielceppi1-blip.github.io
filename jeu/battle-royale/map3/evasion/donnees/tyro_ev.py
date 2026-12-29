"""tyro_ev.py : place libre autour du corps (2,25 m sous le cable) tout le long de la tyrolienne : cabane, sol, arbres poses"""
from sol_ev import *
import scenes_ev as SE
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,_=lis_sol(P+'m2_sol.bin.gz',C);H=np.array(H,float);t=next(q for q in G['tyroliennes'] if q['n']==SE.TY['n']);p=json.load(open(D+'PLACES.json'))[1];g=math.radians(p['a']);c,s=math.cos(g),math.sin(g);zo=C['inst']['ev_cabane'][0][2]
j=json.load(open(D+'pret/ev_kit.json'));b=open(D+'pret/ev_kit.bin','rb').read();O=[]
import sys
for q in j['assets']['ev_cabane']['parts']['near']:
    if 'bois' in sys.argv and 'buisson' in str(j['mats'][q['m']].get('couleur')): continue
    V=np.frombuffer(b,'<u2',q['n']*4,q['p']).reshape(-1,4)[:,:3]/65535*np.array(q['sz'])+np.array(q['mn']);X=np.frombuffer(b,'<u4' if q['w'] else '<u2',q['i'],q['x']).reshape(-1,3).astype(int)
    for a in V[X]:
        m=min(60,int(max(np.linalg.norm(a[1]-a[0]),np.linalg.norm(a[2]-a[0]),np.linalg.norm(a[2]-a[1]))/.12)+1);i,k=np.meshgrid(np.arange(m+1),np.arange(m+1));w=i+k<=m;O.append(a[0]+(i[w]/m)[:,None]*(a[1]-a[0])+(k[w]/m)[:,None]*(a[2]-a[0]))
NF=[];Q=np.concatenate(O);Q=np.stack([Q[:,0]*c-Q[:,1]*s+p['x'],Q[:,0]*s+Q[:,1]*c+p['y'],Q[:,2]+zo],1);a,b_=np.array(t['de']),np.array(t['a']);pire=(9,)
for k in np.linspace(0,1,300):
    x=a+(b_-a)*k;w=(np.abs(Q[:,:2]-x[:2]).max(1)<2)&(Q[:,2]>x[2]-2.2)&(Q[:,2]<x[2]+.1)
    if w.any(): d=np.hypot(*(Q[w][:,:2]-x[:2]).T);i=d.argmin();pire=min(pire,(round(float(d[i]),2),'a %.1f m du depart'%(k*np.linalg.norm(b_-a)),(Q[w][i]-x).round(2).tolist()),key=lambda r:r[0])
A=[(n,q) for n,L in C['inst'].items() if n.startswith(('arbre','sapin','rocher')) for q in L if abs(q[0]-a[0])<70 and abs(q[1]-a[1])<70];f=lambda q:min(math.hypot(*(a+(b_-a)*k)[:2]-np.array(q[:2])) for k in np.linspace(0,1,80));d=sorted((round(f(q),1),n) for n,q in A)
print('notre cabane',pire,'| arbres les plus pres',d[:3],'| depart au-dessus du plancher',round(a[2]-zo-7,2),'arrivee au-dessus du sol',round(b_[2]-float(haut(H,*b_[:2])),2))
