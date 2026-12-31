"""essai.py [neuf] : copie d'essai de final/etat, terrain simule (lit + terrasses) ou, avec TERRAIN=fichier.npz, le vrai ; pose. Resultat pour controle_g4.py : essai/mis.json"""
import sys,os,shutil,subprocess,time;sys.path[:0]=['..','.']
from outil import *;from terrasses4 import *
P,Da=S+'final/etat/pret/',S+'final/etat/data/'
for f in('m2_carte.json','m2_reseau.json','m2_paquets.json','m2_voies.json','m2_voies.bin.gz'): shutil.copyfile(P+f,'essai/pret/'+f)
for f in('m2_placements.json','fichiers.json'): shutil.copyfile(Da+f,'essai/data/'+f)
print(subprocess.run([sys.executable,'kit/ajoute.py','essai/pret','essai/data'],capture_output=True,text=True).stdout[-200:].strip())
W=json.load(open('essai/pret/m2_reseau.json'))['W'];t=os.environ.get('TERRAIN')
if t: H1=np.load(t)['H'].astype(float);H=terrasse(H1,W);yy,xx=np.mgrid[0:H.shape[0],0:H.shape[1]];H=np.where(np.hypot(xx-1280-V[3316,0],1280-yy-V[3316,1])<9,H,H1);print('bout de FORT-SILENCE refait sur le vrai terrain :',int((abs(H-H1)>.05).sum()),'m2 changes, au plus',round(float(abs(H-H1).max()),2),'m')
else: H1=lit(np.load(S+'serre/sol_neuf.npz')['H'],W);H=terrasse(H1,W)
np.save('essai/H.npy',H.astype('f4'));X=Map('essai/pret','essai/data');X.H=H;import pose_gares4 as G;loc={g:G.Pose(X).loc(g)[0] for g in GARES};fr={g:(np.array(L(0,0)),np.array(L(1,0))-L(0,0),np.array(L(0,1))-L(0,0)) for g,L in loc.items()}
# final/etat contient deja la pose d'avant : on l'ote de la copie (places de essai/mis.json et de la pose refaite a vide)
VM=cKDTree(np.array(json.load(open(S+'train/ancienne.json')))[550:1751][:,:2]);ME=set(json.load(open('essai/deja.json'))) if os.path.exists('essai/deja.json') else set()
for I in(X.C['inst'],X.PL['inst']):
    for n in list(I): I[n]=[q for q in I[n] if not n.startswith('g4_') and '%s %.1f %.1f'%(n,q[0],q[1]) not in ME and not (n.startswith(('buisson','br_wagon','gm_buttoir')) and VM.query(q[:2])[0]<4)]
X.ecris();J_=json.load(open('essai/pret/m2_voies.json'));[f.update(lieu='VIEUX4') for f in J_ if f.get('lieu')=='GARES4'];json.dump(J_,open('essai/pret/m2_voies.json','w'))      # nos nappes d'avant restent dessinees, inertes
X=Map('essai/pret','essai/data');X.H=H;t=time.time();J=G.pose(X);X.ecris();import collections
print('batiments dans une cour',[(q['n'],g) for q in X.C['bat'] for g,(o,ex,ey) in fr.items() if abs((np.array([q['x'],q['y']])-o)@ex)<22 and -4<(np.array([q['x'],q['y']])-o)@ey<22])
print(round(time.time()-t,1),'s,',len(J.P),'objets');print(J.rap);json.dump(dict(P=J.P,ch={g:list(l.coords) for g,l in X.ch4.items()}),open('essai/mis.json','w'))
print(collections.Counter(p[0] for p in J.P if p[0].startswith('g4_')))
