"""vue_skin.py <skin>… : textured pictures of whole persons: standing front, three quarters, back, and bust"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,numpy as np,pickle
from PIL import Image
C=mh.C
def charge(n):
    d=np.load(C+f'jeu/sortie/plein_{n}.npz');P=d['P'];r=np.asarray(Image.open(C+f'jeu/sortie/relief_{n}.png')).copy();nz=r.copy();nz[...,2]=np.clip(np.sqrt(np.clip(1-((r[...,:2]/127.5-1)**2).sum(-1),.05,1))*127.5+127.5,0,255);Image.fromarray(nz).save(C+f'jeu/sortie/nor_{n}.png');Image.fromarray(r[...,2]).save(C+f'jeu/sortie/rug_{n}.png')
    F=d['F'];return dict(nom=n,P=np.stack([P[:,0],-P[:,2],P[:,1]],1).astype('f4'),F=F.tolist(),UV=(d['T']*[1,-1]+[0,1])[F].reshape(-1,2),mat=dict(genre='perso',img=C+f'jeu/sortie/page_{n}.png',normale=C+f'jeu/sortie/nor_{n}.png',rug=C+f'jeu/sortie/rug_{n}.png'),lisse=False),d
if __name__=='__main__':
    J=[]
    for n in sys.argv[1:]:
        r,d=charge(n);R=[r];J+=[dict(out=C+f'rendus/s_{n}_1.png',w=1100,h=900,sujets=[(R,-.62,0,.35),(R,.52,0,2.65)],de=(0,-9,1.35),vise=(0,0,.95),champ=13,samples=14),dict(out=C+f'rendus/s_{n}_2.png',w=800,h=900,sujets=[(R,0,0,-.4)],de=(0,-2.4,1.66),vise=(0,0,1.50),champ=20,samples=16)]
    pickle.dump(J,open(C+'sortie/vs.pkl','wb'))
