"""verifie_qt.py <pret> : marche controlee (corps de 1,7 m de haut, 50 cm de large, marches de 40 cm) jusqu'au fond de la cave, de l'abri et devant le coffre, portes ouvertes puis fermees ; cartes et cles atteintes par les bots"""
import sys;from plan_qt import *
PR=sys.argv[1].rstrip('/')+'/';C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,_=lis_sol(PR+'m2_sol.bin.gz',C);P=json.load(open(D+'donnees/places.json'));I=C['inst'];m=I[MAISON][0];a=I['entrepot_qt_abri'][0];b=I[BANQUE][0]
def planche(inst,nom):
    q=json.load(open(PR+nom+'.json'))['assets'][nom]['battants'][0];x0,x1=q['x'],q['x']+q['w'];z0,z1=q['z'],q['z']+q['h'];c=[W(inst,x,q['y'],z) for x,z in((x0,z0),(x1,z0),(x1,z1),(x0,z1))];return np.array([[c[0],c[1],c[2]],[c[0],c[2],c[3]]],float)
def essai(nom,q,ray,z0,z1,dep,buts,porte):
    r={}
    for o in('ouverte','fermee'):
        M=Monde(PR,C,H,q[0],q[1],q[2]+z0,q[2]+z1,ray,plus=[planche(I[porte][0],porte)] if o=='fermee' else []);V=M.marche(*dep);r[o]={k:bool(M.atteint(*p[:3],.5,.45)) for k,p in buts.items()};r[o]['cases']=len(V)
    print(nom,r)
c=P['cave'];essai('CAVE',m,14,-4.5,4.,W(m,-1.75,6.,.1),dict(haut=W(m,7.6,5.3,.05),bas=W(m,1.8,5.3,ZF),milieu=W(m,-1.8,.3,ZF),fond=W(m,-2.,-1.75,ZF),etabli=W(m,-2.6,-.6,ZF),**{'b%d'%i:p for i,p in enumerate(c['butin']) if i}),'entrepot_qt_cave')
c=P['abri'];essai('ABRI',a,14,-3.,6.,W(a,.0,-9.,float(haut(H,*W(a,0,-9.)[:2]))-a[2]),dict(porte=W(a,0,-2.8,0),milieu=W(a,0,.3,.02),fond=W(a,.6,1.2,.02),**{'b%d'%i:p for i,p in enumerate(c['butin'])}),'entrepot_qt_abri')
M=Monde(PR,C,H,b[0],b[1],b[2]-1,b[2]+5,12);M.marche(*W(b,-.7,1.3,.3));print('COFFRE atteint',{'devant':M.atteint(*P['coffre']['devant'],.4,.4),**{'b%d'%i:M.atteint(*p,.4,.4) for i,p in enumerate(P['coffre']['butin'])}})
Q=np.array([q[:3] for q in G['bots']['points']]);
for q in P['cartes']+P['cles']: d=np.linalg.norm(Q-np.array(q['p']),axis=1);k=d.argmin();print(q.get('ville') or q['ou'],q['p'],'point de bot a %.1f m'%d[k],Q[k].tolist(),'coffre a %.1f m'%min([math.dist(q['p'],c[:3]) for c in C['coffres']] or [99]))
LJ=json.load(open(PR+'m2_loin.json'));e=[n for n in I if n.startswith('entrepot') and n not in LJ];print('batiments sans forme de loin',len(e),e[:12])
