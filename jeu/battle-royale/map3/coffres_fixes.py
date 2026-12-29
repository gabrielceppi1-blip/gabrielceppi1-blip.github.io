"""coffres_fixes.py <pret> <data> : les coffres poses a la main par les equipes (cachettes, campagne, evasion, petits lieux ; m2_carte.json « coffres ») -> data/m2_placements.json « coffres_fixes » [x,y,z,r,b].
Chacun : au sol exact, dos au mur le plus proche, place libre, sinon dit et laisse. Python de Blender (numba). A lancer apres butin_lieux.py."""
import sys,json,math,numpy as np
A_=sys.argv[:];DA=A_[2].rstrip('/')+'/';PR=A_[1].rstrip('/')+'/';F='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/'
S1=open(F+'butin_lieux.py').read();SRC=open(F+'flotte.py').read().split('\nout=[]')[0].replace('@njit(cache=True)','@njit')
from numba import njit
S2=S1.replace('@njit(cache=True)\ndef','@njit\ndef');exec(compile(S2[S2.index('@njit\ndef dtri'):S2.index('P_=np.array')],'b','exec'))
C=json.load(open(PR+'m2_carte.json'));PL=json.load(open(DA+'m2_placements.json'));SCENES={'GUERRE','CAMPAGNE',"L'ÉVASION",'ÉVASION'};Qt={q['nom'] for q in PL['quartiers']};L=[q for q in C['coffres'] if q[4] not in Qt];print(len(L),'coffres a la main hors des grands lieux',{n:sum(q[4]==n for q in L) for n in {q[4] for q in L}})
sys.argv=['flotte',PR,'0,0','1275'];g={'__name__':'x'};exec(compile(SRC,'flotte','exec'),g);nd,H=g['nd'],g['H'];XY=np.array([q[:2] for q in L])
TV=[]
for n,q in g['IN']:
    if np.hypot(XY[:,0]-q[0],XY[:,1]-q[1]).min()<(75 if n.startswith('entrepot') else 14): TV.append(g['tourne'](g['CO'][n],q))
TV=np.concatenate(TV);m=TV.mean(1);k=np.zeros(len(TV),bool)
for x,y in XY: k|=(abs(TV[:,:,0].min(1)-3<x)&(TV[:,:,0].min(1)-3<x)&(TV[:,:,0].max(1)+3>x)&(TV[:,:,1].min(1)-3<y)&(TV[:,:,1].max(1)+3>y))
TV=TV[k];e=np.minimum.reduce([np.linalg.norm(TV[:,i]-TV[:,(i+1)%3],axis=1) for i in range(3)]);TV=TV[e>1e-3];print(len(TV),'triangles autour')
cv,Lv=g['compte'](TV,g['ox'],g['oy'],2.,g['n_']);lb=lambda Q,h:libre(Q,TV,cv,Lv,g['ox'],g['oy'],2.,g['n_'],np.array(h));T2=TV
def sol(x,y,z):
    """le dessus le plus haut entre z-.9 et z+.45 : terrain ou modele"""
    b=float(nd.map_coordinates(H,[[1280-y],[x+1280]],order=1)[0]);b=b if b<z+.45 else -99.
    a=T2[(T2[:,:,0].min(1)<=x)&(T2[:,:,0].max(1)>=x)&(T2[:,:,1].min(1)<=y)&(T2[:,:,1].max(1)>=y)]
    for p in a:
        u,v=p[1]-p[0],p[2]-p[0];d=u[0]*v[1]-u[1]*v[0]
        if abs(d)<1e-7: continue
        s=((x-p[0][0])*v[1]-(y-p[0][1])*v[0])/d;t=(u[0]*(y-p[0][1])-u[1]*(x-p[0][0]))/d
        if s<-1e-6 or t<-1e-6 or s+t>1+1e-6: continue
        h=p[0][2]+s*u[2]+t*v[2]
        if h<z+.45 and h>b: b=float(h)
    return b
O=[];ko=[]
for x,y,z,a,n in L:
    zs=sol(x,y,z);P=[];D=[]
    if zs<z-.9: ko.append((n,x,y,z,'pas de sol',round(zs,2)));continue
    for i in range(4): t=math.radians(a+90*i);d=(-math.sin(t),math.cos(t));D.append(d)
    f=[lb(np.array([[x+d[0]*.45,y+d[1]*.45,zs]]),[.35,.8])[0] for d in D];av=[lb(np.array([[x-d[0]*.9,y-d[1]*.9,zs]]),[.45,.9,1.4])[0] for d in D];i=max(range(4),key=lambda i:min(av[i],.6)-.5*min(f[i],.5)-(.01 if i else 0));d=D[i];l=float(lb(np.array([[x,y,zs]]),[.35,.8])[0]);devant=float(av[i]);r=math.atan2(-d[0],d[1])%6.2832
    if l<.22 or devant<.25: ko.append((n,x,y,z,'libre %.2f devant %.2f'%(l,devant)))
    if l<.02 and n not in('GUERRE','EVASION') or l<.12 and devant<.15 and n not in('GUERRE','EVASION'): continue
    b=2 if n in('GUERRE','EVASION') or n=='LES GÉANTES' and zs>55 else 1
    O.append([round(x,2),round(y,2),round(zs,2),round(r,2),b])
PL['coffres_fixes']=O;json.dump(PL,open(DA+'m2_placements.json','w'),ensure_ascii=False,separators=(',',':'));print(len(O),'coffres fixes ; a regarder :',*ko,sep='\n  ')
