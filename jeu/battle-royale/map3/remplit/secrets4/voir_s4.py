"""voir_s4.py : 8 vues des secrets sans navigateur (outil de rendu du metro), sur la copie essai/ -> vue1.jpg vue2.jpg"""
import sys,json,math,os,numpy as np
I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[I+'../metro'];os.chdir(I)
src=open('../metro/voir.py').read();a=src.index("j=json.load");z=src.index("w=lambda u,v,z");t=src[:a]+src[src.index("ET=S+"):z];t=t.replace("'kit/pret/'+str(c),ET+str(c)","I+'essai/pret/'+str(c),ET+str(c)").replace("M=[q for q in PM.places()[0] if q[0].startswith('mt_')]","M=[]")
t=t.replace("c=j['mats'][m].get('couleur')","c=j['mats'].get(m,{}).get('couleur')");exec(t);P_=I+'essai/pret/';PQ=json.load(open(P_+'m2_paquets.json'));C=json.load(open(P_+'m2_carte.json'));Q=json.load(open('places4.json'));j={'assets':{},'mats':{}};b=b'';KI={}
def prend(n):
    global b
    if n in j['assets'] or n not in PQ: return n in j['assets']
    f=PQ[n][0]
    if f not in KI: k=json.load(open(P_+f+'.json'));b+=b'\0'*(-len(b)%8);KI[f]=(k,len(b));b+=open(P_+f+'.bin','rb').read();j['mats'].update({m:v for m,v in k['mats'].items() if m not in j['mats']})
    k,o=KI[f];A=json.loads(json.dumps(k['assets'][n]))
    for L in A['parts'].values():
        for p in L:
            for c in('p','r','u','x','k','c'):
                if c in p and isinstance(p[c],int): p[c]+=o
    j['assets'][n]=A;return True
def scene(o,r,h=(-1,6),plus=()):
    global M
    M=[(n,*q[:4]) for n,L in C['inst'].items() for q in L if math.hypot(q[0]-o[0],q[1]-o[1])<(r if not n.startswith('entrepot_ml') else 40) and (h[0]<q[2]-o[2]<h[1] or n.startswith(('entrepot_ml_man','entrepot_br_bur','entrepot_lc_ch'))) and not n.startswith(('arbre','sapin','buisson'))]+list(plus);M=[q for q in M if prend(q[0]) and 'taille' in j['assets'][q[0]]];return M
def mo(q,u,v,w=0): c,s=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));return q[0]+u*c-v*s,q[1]+u*s+v*c,q[2]+w
i=lambda n:C['inst'][n][-1];s=i('entrepot_s4_station');l=i('entrepot_s4_labo');W_,H_=W,H
scene(s,24,(-1.5,4),[('s4_porte_fer',*mo(s,-.95,7.15),s[3])]);L=[vue(mo(s,11.5,3.2,2.75),mo(s,-6,-1.2,1.9),78),vue(mo(s,4.8,9.6,1.7),mo(s,-.4,8.0,1.45),72)]
scene(l,9,(-1,4),[('s4_porte_casier',*mo(l,-2.8,-1.65),l[3]+90)]);L+=[vue(mo(l,-1.9,-2.1,1.75),mo(l,1.6,.9,1.),84),vue(mo(l,-3.75,3.9,1.75),mo(l,-3.0,-1.6,1.1),74)]
Image.fromarray((np.vstack([np.hstack(L[:2]),np.hstack(L[2:])])*255).astype('u1')).save('vue1.jpg',quality=84)
k=i('entrepot_qt_coffre');scene(k,11,(-1,3));L=[vue(mo(k,1.3,-2.6,1.7),mo(k,-.1,0,.8),78)];g=i('s4_tableau');scene(g,11,(-1,4));L+=[vue(mo(g,.9,-2.9,1.7),mo(g,0,0,1.4),70)]
r=[q for q in C['inst']['s4_relais']][1];scene(r,30,(-6,8));L+=[vue(mo(r,-2.2,-4.2,1.8),mo(r,0,0,1.6),66)];f=Q['labo']['livres'][0];m=(*f['pied'],f['p'][3]);scene(m,12,(-1,4));L+=[vue(mo(m,1.5,-2.2,1.6),mo(m,-.2,.8,1.3),74)]
Image.fromarray((np.vstack([np.hstack(L[:2]),np.hstack(L[2:])])*255).astype('u1')).save('vue2.jpg',quality=84);print('ok',len(j['assets']))
