"""sieges.py : « Plastic Bench » (cguick, CC BY) -> sieges.npz et kit/pret/mt_siege_col.webp ; dos vers +y"""
import sys;sys.argv=['x'];src=open('fab_rame.py').read();i=src.index("D={}\nfor _,m,t in O");exec(compile(src[:i].replace("j,O=G.lit(SK)","j,O=G.lit(I+'essai/sk/bancq')"),'f','exec'))
T=np.concatenate([t for _,_,t in O]);b=T[...,:3].reshape(-1,3);a,c=b.min(0),b.max(0);d=c-a;print(d.round(2),len(T))
k=2.05/d[0];T[...,:3]=(T[...,:3]-[(a[0]+c[0])/2,(a[1]+c[1])/2,a[2]])*k
h=T[...,2].max();up=T[(T[...,2].min(1)>h*.8)];print('haut du dossier y',up[...,1].mean().round(3),'uv',T[...,6:8].min(),T[...,6:8].max())
if up[...,1].mean()<0: T[...,0]*=-1;T[...,1]*=-1;T[...,3]*=-1;T[...,4]*=-1
np.savez_compressed('sieges.npz',n0=maigre(T,.2).astype('f4'),n1=maigre(T,.05).astype('f4'),n2=maigre(T,.015).astype('f4'));z=np.load('sieges.npz');print({k:len(z[k]) for k in z})
im=glob.glob(I+'essai/sk/bancq/textures/*baseColor*')[0];A=np.asarray(Image.open(im).convert('RGB').resize((256,256)),float)/255;Image.fromarray(((A*.95).clip(0,1)*255).astype('u1')).save('kit/pret/mt_siege_col.webp',quality=84);b=z['n0'][...,:3].reshape(-1,3);print(b.min(0).round(2),b.max(0).round(2))
