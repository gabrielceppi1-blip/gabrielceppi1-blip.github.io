"""vues31.py > jeu/sortie/v31.vues : mes photos de controle de la V3.1 (place, distance) ; l'oeil sur un point de bot dehors, vue degagee par le terrain."""
import sys,json,math,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=S+'final/etat/'
C=json.load(open(F+'pret/m2_carte.json'));_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();N,R_=2561,1280
import gzip
exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);H,_=lis_sol(F+'pret/m2_sol.bin.gz',C)
h=lambda x,y:float(nd.map_coordinates(H,[[1280-y],[x+1280]],order=1)[0])
P=json.load(open(F+'data/m2_placements.json'));B=np.array([p[:3] for p in P['bots']['points']],float);O=[]
sol=np.array([abs(z-h(x,y))<.4 for x,y,z in B])
def vu(nom,x,y,dz,d0,d1,az=None):
    d=np.hypot(B[:,0]-x,B[:,1]-y);zc=h(x,y)+dz;b=None
    for j in np.nonzero(sol&(d>d0)&(d<d1))[0]:
        px,py,pz=B[j];e=pz+1.7;t=np.linspace(.08,.92,14);m=min(e+(zc-e)*k-h(px+(x-px)*k,py+(y-py)*k) for k in t);a=math.degrees(math.atan2(py-y,px-x))%360;s=min(m,1.2)*4-(0 if az is None else abs((a-az+180)%360-180)/30)-abs(d[j]-(d0+d1)/2)/20
        if b is None or s>b[0]: b=(s,px,py,e)
    if b is None: print('rien',nom,file=sys.stderr);return
    O.append('%s|11|clair|%.1f,%.1f|%.1f,%.1f,%.1f|%.2f'%(nom,b[1],b[2],x,y,dz,b[3]))
def ciel(nom,x,y,d,haut,az,dz=2): a=math.radians(az);X,Y=x+d*math.cos(a),y+d*math.sin(a);O.append('%s|11|clair|%.1f,%.1f|%.1f,%.1f,%.1f|%.2f'%(nom,X,Y,x,y,dz,h(x,y)+haut))
def libre(nom,x,y,z,tx,ty,tz): O.append('%s|11|clair|%.1f,%.1f|%.1f,%.1f,%.1f|%.2f'%(nom,x,y,tx,ty,tz-h(tx,ty),z))
ciel('geantes_ciel',394,-78,95,48,235,20);vu('geantes_sol',385,-60,24,28,48,250);libre('geantes_toit',378,-58,74.2,411,-98,62)
ciel('lac_ciel',290,330,85,42,250);vu('lac_rive',297,338,5,38,62)
ciel('aqueduc_ciel',-140,-496,90,40,280,8);vu('aqueduc_sol',-140,-496,9,35,60)
vu('observatoire',456,416,6,24,40);ciel('cinema_ciel',330,-540,62,32,250);vu('cinema_sol',330,-540,3,26,45)
vu('epave',-528,-160,4,18,45);vu('cabane',685,-273,6,14,30);vu('camp',-298,-284,1.5,9,24);vu('ballon',634,164,9,18,40)
vu('station',929,-383,2,14,28);vu('potager',-683,324,1.2,8,20);vu('barrage',13,-214,1.2,9,22);vu('avion',-645,-104,1.5,14,30);vu('char',-197,-322,2,7,16)
vu('cave6',510,-729,.5,5,13);vu('abri',-292,646,1.5,8,18);vu('helico',45,207,1.5,9,20)
print(';'.join(O))
