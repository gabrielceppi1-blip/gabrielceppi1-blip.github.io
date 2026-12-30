"""fab_cedez.py : ru_cedez (cedez-le-passage) = le mat de mo_s_enfants, son panneau remplace par un triangle pointe en bas (bord rouge, fond blanc pris dans mo_signes_col.webp). Ecrit pret/ru_kit.* et dims_ru.json"""
import json,os,copy,numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/';P=D+'../../../final/etat/pret/';K=json.load(open(P+'mo_kit.json'));B=open(P+'mo_kit.bin','rb').read();a=copy.deepcopy(K['assets']['mo_s_enfants'])
deb=lambda q:min(p['p'] for l in q['parts'].values() for p in l);d=deb(a);f=min([deb(q) for q in K['assets'].values() if deb(q)>d]+[len(B)]);O=bytearray(B[d:f])
for l in a['parts'].values():
    for p in l:
        for k in 'pruxc': p[k]-=d
a['col']['p']-=d;assert 0<=a['col']['p']<len(O)
im=np.array(Image.open(P+'mo_signes_col.webp').convert('RGB')).astype(int);h,w,_=im.shape
def uni(c):      # le centre du carre de 9 pixels le plus proche de la couleur c
    e=np.abs(im-np.array(c)).sum(2);best=min((e[y-4:y+5,x-4:x+5].max(),x,y) for y in range(6,h-6,5) for x in range(6,w-6,5));print(c,best,im[best[2],best[1]]);return[(best[1]+.5)/w,(best[2]+.5)/h]
ro,bl=uni((190,25,30)),uni((235,235,232));Z,H=2.62,.62;tri=lambda s,y:[(-.36*s,y,Z-H*(1-s)/3),(.36*s,y,Z-H*(1-s)/3),(0,y,Z-H+H*(1-s)*2/3)]
V=tri(1,-.062)+tri(.66,-.066)+tri(1,-.05);U=[ro]*3+[bl]*3+[bl]*3;N=[(0,-127,0,0)]*6+[(0,127,0,0)]*3;I=[0,2,1,3,5,4,6,7,8];v=np.array(V);mn=v.min(0);sz=v.max(0)-mn
t=v[I].reshape(-1,3,3);n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);assert (n[:2,1]<0).all() and n[2,1]>0,'sens des triangles'
def met(b):
    while len(O)%4: O.append(0)
    r=len(O);O.extend(b);return r
q=np.zeros((9,4),'<u2');q[:,:3]=np.round((v-mn)/sz*65535)
p=dict(m='ind_mo_signes',n=9,i=9,w=0,p=met(q.tobytes()),r=met(np.array(N,'i1').tobytes()),u=met(np.array(U,'<f4').tobytes()),x=met(np.array(I,'<u2').tobytes()),mn=[round(float(e),4) for e in mn],sz=[round(float(e),4) for e in sz],c=met(b'\xff'*36))
for k,l in a['parts'].items(): a['parts'][k]=[e for e in l if e['m']!='ind_mo_signes']+[dict(p)]
j={k:({} if isinstance(v,dict) else []) for k,v in K.items()};j['assets']={'ru_cedez':a};j['mats']={m:K['mats'][m] for m in{e['m'] for l in a['parts'].values() for e in l}}
json.dump(j,open(D+'pret/ru_kit.json','w'),separators=(',',':'));open(D+'pret/ru_kit.bin','wb').write(bytes(O));DI=json.load(open(P+'../../../plein/dims.json'));json.dump({'ru_cedez':DI['mo_s_enfants']},open(D+'dims_ru.json','w'));print(len(O),'octets',DI['mo_s_enfants'],'butin/portes d origine',type(K['butin']).__name__,type(K['portes']).__name__)
