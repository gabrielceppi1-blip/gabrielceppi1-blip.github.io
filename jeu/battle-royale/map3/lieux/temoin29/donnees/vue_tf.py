"""vue_tf.py <image.jpg> "bat@x,y,z>x,y,z,champ" | "u,v,z>u,v,z,champ" … : TOLE-FROIDE entier (sols, objets, vrai relief autour), vraies matieres. Hauteurs locales du plan (cour nord 7.2). PRES=noms : seulement ceux-la de pres ; OBJ=0 sans objets."""
import sys,json,math,os,subprocess
A=sys.argv[:];sys.argv=['x'];sys.dont_write_bytecode=True;Q_S=S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'temoin29/';sys.path.insert(0,D+'donnees');import plan31 as P
from PIL import Image
Z0=4.0;cache=D+'essai/objets.json'
if not os.path.exists(D+'essai/tf_relief.json') or not os.path.exists(cache):
    import numpy as np;from bat31 import *;r=np.random.default_rng(1);im=r.normal(0,1,(256,256,1))*9+np.array([96,104,66]);Image.fromarray(np.clip(im,0,255).astype('u1')).resize((512,512),Image.BICUBIC).save(D+'essai/tf_herbe_col.webp');MATS31['ind_tf_herbe']=dict(couleur='tf_herbe_col.webp',rugosite=1.,metal=0.,verre=False);COTE['ind_tf_herbe']=3.
    MATS31['ind_tf_route']=dict(couleur='tf_route_col.webp',rugosite=1.,metal=0.,verre=False);COTE['ind_tf_route']=3.;Image.fromarray(np.clip(im*0+r.normal(0,1,(256,256,1))*7+np.array([82,82,84]),0,255).astype('u1')).resize((512,512),Image.BICUBIC).save(D+'essai/tf_route_col.webp')
    def relief(B):
        U=np.arange(-80,81,2.);V=np.arange(-70,71,2.);u,v=np.meshgrid(U,V,indexing='ij');z=LT.lit(HH,*LT.W(u,v))-LT.DZ;d=LT.axe(u+1,v+1)[0]
        for i in range(len(U)-1):
            for j in range(len(V)-1): Q_=np.array([(U[i],V[j],z[i,j]),(U[i+1],V[j],z[i+1,j]),(U[i+1],V[j+1],z[i+1,j+1]),(U[i],V[j+1],z[i,j+1])]);n=np.cross(Q_[1]-Q_[0],Q_[3]-Q_[0]);B.tri('ind_tf_route' if d[i,j]<3.9 else 'ind_tf_herbe',Q_,n/np.linalg.norm(n),Q_[:,:2]/3.)
    K=Paquet();fab(K,'tf_relief',relief,6);K.ecrit(D+'essai/tf_relief',{**__import__('batir').MATS,**MATS31});sys.path.insert(0,Q_S+'final');import range_lieux as RL_;json.dump(RL_.trie_temoin(LT.objets(HH)),open(cache,'w'))
m=['tf_relief:tf_relief:near:0,0,%g,0'%-Z0];pr=[x for x in os.environ.get('PRES','').split(',') if x];BA={b[0]:b for b in P.BAT}
for n,u,v,z,a in P.BAT: m.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(n,n,'near' if not pr or n in pr or '_sol_' in n else 'moyen',u,v,z-Z0,a))
if os.environ.get('OBJ','1')!='0': m+=['tf_kit:%s:moyen:%.2f,%.2f,%.3f,%.1f'%(n,u,v,z-Z0,a) for n,u,v,z,a in json.load(open(cache)) if not n.startswith(('tf_grille_seule',))]
def loc(v):
    b=(0,0,0,0,0)
    if '@' in v: n,v=v.split('@');b=BA[n]
    t=math.radians(b[4]);p,q=[[float(x) for x in s.split(',')] for s in v.split('>')];f=lambda s:'%.2f,%.2f,%.2f'%(b[1]+s[0]*math.cos(t)-s[1]*math.sin(t),b[2]+s[0]*math.sin(t)+s[1]*math.cos(t),b[3]+s[2]-Z0);return f(p)+'>'+f(q)+',%g'%(q[3] if len(q)>3 else 74)
V=[loc(v) for v in A[2:]];W,H=int(os.environ.get('L','960')),int(os.environ.get('H','580'));T=D+'essai/_w'
F=['%s_%d.jpg'%(T,k) for k in range(len(V))]
for essai in range(5):      # la visionneuse plante parfois au demarrage : on efface les vieilles photos et on recommence, jamais d'image d'avant
    [os.remove(f) for f in F if os.path.exists(f)]
    r=subprocess.run(['node',S+'batir/vue/photo.cjs',T+'.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','-0.6,-0.66,0.46')],env=dict(os.environ,DOS=','.join((D+'pret',D+'essai',S+'vertige/pret',S+'batir/pret'))),capture_output=True,text=True)
    if all(os.path.exists(f) for f in F): break
    print('essai',essai,'rate :',[l for l in (r.stderr+r.stdout).split('\n') if 'rror' in l][:2])
else: sys.exit('AUCUNE PHOTO')
print(len(m),'modeles, photos neuves')
I=[Image.open(f) for f in F];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(A[1],quality=88)
