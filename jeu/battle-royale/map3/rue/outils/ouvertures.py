"""trouve les vitres et portes en retrait de la facade (cote -y) : boites x0,x1,z0,z1,profondeur"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/outils')
import imp_ as I,numpy as np
def groupes(T,plan=None):
    A=np.concatenate(list(T.values()));n=np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]);ar=np.linalg.norm(n,axis=1)/2;n/=ar[:,None]*2+1e-12;f=n[:,1]<-.9;y=A[...,1].mean(1);h,e=np.histogram(y[f],bins=np.arange(y.min()-.1,y.max()+.1,.05),weights=ar[f]);o=np.argsort(-h)[:6];return [(round(float(e[i]),2),round(float(h[i]),1)) for i in o],A,f,y,ar
for src,ga,sa,bo,to,ec in(('eu6',None,None,(-14.5,-1,.6,9),0,1.65),('facade2','FlatFacade_5_',None,None,0,1.),('facade2','FlatFacade_3_',None,None,0,1.),('facade2','FlatFacade_7_Br|FlatFacade_7_Mask|FlatFacade_7_[A-Z][a-z]',None,None,0,1.),('usine5',None,None,None,0,5.5),('sov6',None,None,None,0,15.),('immeuble5',None,'SIGNS',None,0,1.),('ville5',None,None,None,0,1.05)):
    I.ouvre(src);O=I.choisis(ga,sa,bo);T=I.tout(O);F=I.repere(T,to,ec);T=I.applique(T,F);P=np.concatenate([a[...,:3].reshape(-1,3) for a in T.values()]);pl,A,f,y,ar=groupes(T)
    print('G',src,ga,'boite',P.min(0).round(1).tolist(),P.max(0).round(1).tolist(),{k[:26]:(len(v),v[...,6:8].reshape(-1,2).min(0).round(1).tolist(),v[...,6:8].reshape(-1,2).max(0).round(1).tolist()) for k,v in T.items()});print('G   plans -y',pl)
    if src in('eu6','facade2'):
        y0=pl[0][0]
        from collections import defaultdict
        # triangles en retrait de plus de 8 cm derriere le plan principal, colles entre eux
        k=np.nonzero(f&(y>y0+.12)&(y<y0+1.6))[0];B=np.stack([A[k][...,0].min(1),A[k][...,0].max(1),A[k][...,2].min(1),A[k][...,2].max(1),y[k]],1).tolist();G=[]
        for b in B:
            m=[g for g in G if b[0]<g[1]+.02 and b[1]>g[0]-.02 and b[2]<g[3]+.02 and b[3]>g[2]-.02]
            for g in m: G.remove(g);b=[min(b[0],g[0]),max(b[1],g[1]),min(b[2],g[2]),max(b[3],g[3]),max(b[4],g[4])]
            G.append(b)
        G=[g for g in G if (g[1]-g[0])*(g[3]-g[2])>.5];G.sort(key=lambda g:(round(g[2]),g[0]));print('G   retraits',len(G),[[round(v,1) for v in g] for g in G][:44])
