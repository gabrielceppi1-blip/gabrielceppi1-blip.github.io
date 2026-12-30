"""corrige_nu.py : UNE fois apres une conversion neuve des noms de FIX : tourne (degres) et met a l'echelle, ote le sol colle dessous (z)"""
import numpy as np,sys,math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/mod/'
FIX={'tracteur_r':(0,1,0),'trott':(90,.45,0),'linge':(90,1,0),'plateau':(0,.51,0),'porteur':(-90,.435,0),'remorque':(-90,.2,0),'transpal':(90,.36,0),'blinde':(-90,.384,0),'laveuse':(90,1,0),'distrib':(-90,1,0),'lettres':(0,.36,0),'betonniere':(0,1,.03),'vespa':(0,1.35,.03)}
def sigle():
    """tracteur routier : petites pieces claires au milieu de la calandre (vraie marque) otees"""
    from PIL import Image
    I=np.asarray(Image.fromarray(np.load(D+'tracteur_r_img.npz')['co']).convert('L'));Z=dict(np.load(D+'tracteur_r.npz'))
    for k,A in Z.items():
        c=A[...,:3].mean(1);u=(A[...,6:8].mean(1)*len(I)).astype(int).clip(0,len(I)-1);ar=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1)/2
        w=(c[:,1]<A[...,1].min()+.35)&(abs(c[:,0])<.45)&(c[:,2]>1.)&(c[:,2]<2.3)&(ar<.004)&(I[u[:,1],u[:,0]]>140);print(k,'sigle ote',int(w.sum()));Z[k]=A[~w]
    np.savez_compressed(D+'tracteur_r.npz',**Z)
for n in(sys.argv[1:] or FIX):
    a,e,z=FIX[n];f=D+n+'.npz';Z=dict(np.load(f));g=math.radians(a);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]])
    for k,A in Z.items():
        if z: A=A[A[...,2].max(1)>z]
        A=A.astype(float).copy();A[...,:3]=A[...,:3]@R*e;A[...,3:6]=A[...,3:6]@R
        if z: p=A[...,:3].reshape(-1,3);A[...,:3]-=[*(p.min(0)+p.max(0))[:2]/2,0]
        Z[k]=A.astype('f4')
    np.savez_compressed(f,**Z)
    if n=='tracteur_r': sigle()
