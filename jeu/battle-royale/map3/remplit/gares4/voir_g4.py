"""voir_g4.py sortie.jpg : planche des modeles g4_ (rendu de metro/voir.py)"""
import os,sys,json;I=os.path.dirname(os.path.abspath(__file__))+'/';os.chdir(I+'../metro');sys.path.insert(0,'.');s=open('voir.py').read().split('\nw=lambda')[0].replace("'kit/pret/mt_kit","'../gares4/kit/pret/g4_kit").replace("'plan' not in str(c)","'plan' not in str(c) and 'signes' not in str(c)").replace("'kit/pret/'","'../gares4/kit/pret/'").replace('W,H=720,430','W,H=640,400');exec(s)
def quais(g,k,n=2): return [('g4_quai',x,-3.5,0,0) for x in np.arange(-n*5+5,n*5,10.)]+[('g4_gare_'+g,0,0,0,0),('g4_mur_%d'%k,0,0,3.04,0),('g4_mur_%d'%k,0,7.2,3.1,180),('g4_abri',9.6 if n>1 else 40,-3.5,0,0),('g4_nom_%d'%k,-9.2,-1.,0,0),('g4_horloge',8.4,-1.2-1.6,0,0)]
C=[(quais('p',0),(-13,-13,3.4),(0,0,3.6),62),(quais('b',1),(12,-12,2.6),(0,0,3.6),62),(quais('w',2),(-12,-12,2.6),(0,0,3.2),62),(quais('b',1),(11,21,1.4),(0,7,2.6),62),(quais('p',0),(-1.2,6.6,1.7),(3.,.6,1.5),82),(quais('p',0),(4.5,6.,5.3),(-5.5,2.6,4.),80),
 ([('g4_tete_tunnel',0,0,0,0)]+[('g4_anneau',5+10*i,0,0,180*(i%2)) for i in range(5)],(-17,-5,2.2),(0,0,3.8),64),([('g4_anneau',5+10*i,0,0,180*(i%2)) for i in range(5)]+[('g4_planche',9,0,0,0)],(2,-1,1.6),(20,.6,2.),74),([('g4_wagon',0,0,0,0),('g4_draisine',-7.,-.6,0,20),('g4_poste',3,10.5,0,0)],(-7,-12,3.2),(0,2,1.6),62)]
if len(sys.argv)>2:      # vues en place : terrain d'essai et vrai soleil
    sys.path[:0]=['../gares4'];from terrasses4 import *;H_=np.load(I+'essai/H.npy').astype(float);mis=json.load(open(I+'essai/mis.json'))['P'];_t=tris;SO=np.array([.45,-.55,.7]);SO/=np.linalg.norm(SO)
    for k,c in(('SOL',(.36,.42,.2)),('RAIL',(.35,.3,.26)),('ind_tuile',(.62,.33,.22))): IM[k]=np.tile(np.array(c,'f4'),(4,4,1))
    A_=np.array(json.load(open(S+'train/ancienne.json')))[550:1751]
    def bande(L):
        t=np.gradient(L[:,:2],axis=0);o=[]
        for d,w,z in((0,1.35,.12),(-.72,.05,.33),(.72,.05,.33)): a,b_=[np.c_[L[:,0]-t[:,1]*e,L[:,1]+t[:,0]*e,L[:,2]+z] for e in(d-w,d+w)];o+=[np.stack([a[:-1],a[1:],b_[1:]],1),np.stack([a[:-1],b_[1:],b_[:-1]],1)]
        return np.concatenate(o)
    def tris(n,x,y,z,a,niv='near'):
        if n in('SOL','RAIL'):
            if n=='SOL': X_,Y_=np.meshgrid(np.arange(int(x)-90,int(x)+91),np.arange(int(y)-90,int(y)+91));q=np.stack([X_,Y_,H_[1280-Y_,X_+1280]],-1).astype(float);g=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],2).reshape(-1,3,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],2).reshape(-1,3,3)])
            else: g=np.concatenate([bande(l[np.hypot(*(l[:,:2]-(x,y)).T)<110]) for l in(V,A_) if (np.hypot(*(l[:,:2]-(x,y)).T)<110).sum()>2])
            L=[(n,np.concatenate([g,np.zeros((len(g),3,5))],2))]
        else: L=list(_t(n,x,y,z,a,niv))
        for m,T in L: T=T.copy();N=np.cross(T[:,1,:3]-T[:,0,:3],T[:,2,:3]-T[:,0,:3]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;l=(.34+.85*np.clip(N@SO,0,1))[:,None,None]*(T[...,5:8]/np.maximum(T[...,5:8].max(-1,keepdims=True),.05) if n not in('SOL','RAIL') else 1);T[...,5:8]=np.maximum(l,T[...,5:8]);yield m,T
    for k in('SOL','RAIL'): j['assets'][k]=dict(taille=[-90]*3+[90]*3)
    def lieu(m,s,u,d,h,vise=(0,8,2),fov=62,L=V):
        x,y,z=L[m];t=L[m+2,:2]-L[m-2,:2];t/=np.hypot(*t);f=lambda u,v,w:(x+t[0]*u-t[1]*v*s,y+t[1]*u+t[0]*v*s,z+w);return ([('SOL',x,y,0,0),('RAIL',x,y,0,0)]+[tuple(p[:5]) for p in mis if p[0].startswith('g4_') and math.dist(p[1:3],(x,y))<90],f(u,d,h),f(*vise),fov)
    g=lambda n:(GARES[n][3],GARES[n][0]);w=[p for n in('g4_poste','g4_wagon') for p in mis if p[0]==n];mo=[int(np.hypot(*(A_[:,:2]-p[1:3]).T).argmin()) for p in w]
    C=[lieu(*g('CLAIR-ALLÉE'),-34,-13,9),lieu(*g('VENT-DEBOUT'),20,-9,2.8),lieu(*g('FORT-SILENCE'),30,36,17),lieu(*g('HAUTE-TENSION'),-22,30,4),lieu(772,1,-26,-7,4.5,(8,0,4)),lieu(mo[0],1,-19,-11,4.,(0,2,1.8),66,A_)]
if len(sys.argv)>3: C=[lieu(k,1,-16,-12,5.,(0,2,1.8),66,A_) for k in mo]+[lieu(*g(n),22,30,6) for n in("BOTTE-D'OR",'TÔLE-FROIDE','FORT-SILENCE')]      # morte : la voie morte et trois cours
O=[]
for M,o,c,f in C: O.append(vue(o,c,f))
Image.fromarray((np.concatenate([np.concatenate(O[i:i+3],1) for i in range(0,len(O),3)])*255).clip(0,255).astype('u1')).save(I+sys.argv[1],quality=82);print('vu')
