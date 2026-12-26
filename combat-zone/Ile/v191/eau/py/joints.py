from lire import *
def coarse(l,st):
    k=np.arange(len(l)); return np.interp(k,k[::st],l[::st])
def joints(H,verb=1):
    """how far the border of a coarse tile stands from the fine ground: what the skirt must hide"""
    out={}
    for a,b in((1,2),(1,4),(2,4)):
        worst=[]
        for t in range(0,15):
            for ax in(0,1):
                l=H[t*64] if ax==0 else H[:,t*64]
                for s in range(14):
                    p=l[s*64:s*64+65]; d=np.abs(coarse(p,a)-coarse(p,b)); k=int(d.argmax()); c=s*64+k-448; o=t*64-448; worst.append((d[k],(c,o) if ax==0 else (o,c)))
        worst.sort(reverse=True); out[a,b]=worst
        if verb: print('niveaux',a,b,'ecart max %.2f'%worst[0][0],'bords de carreau au dela de 1.6 m:',sum(w[0]>1.6 for w in worst),'de 1 m:',sum(w[0]>1 for w in worst),[(round(float(w[0]),1),w[1]) for w in worst[:8]])
    return out
if __name__=='__main__':
    H=H0(); joints(H)
    h=np.load('hor.npz'); X,Z,Y=h['X'],h['Z'],h['Y']
    at=lambda x,z:H[np.clip(np.round(z+448).astype(int),0,896),np.clip(np.round(x+448).astype(int),0,896)]
    for r in(0,1,2): d=Y[r]-at(X[r],Z[r]); print('anneau',r,'horizon - sol: min %.2f max %.2f moyenne %.2f'%(d.min(),d.max(),d.mean()),'sol plus bas que horizon >1 m:',(d>1).sum(),' horizon plus bas >1.6:',(d<-1.6).sum()); 
    # along the edge: chord of the horizon (800 points) against the fine border
    from math import hypot
    n=800; g=[]
    for i in range(n):
        j=(i+1)%n; m=int(max(abs(X[1][j]-X[1][i]),abs(Z[1][j]-Z[1][i])))+1
        for k in range(m):
            t=k/m; x=X[1][i]+(X[1][j]-X[1][i])*t; z=Z[1][i]+(Z[1][j]-Z[1][i])*t; g.append((float(Y[1][i]+(Y[1][j]-Y[1][i])*t-at(np.array(x),np.array(z))),round(float(x)),round(float(z))))
    g.sort(); print('corde anneau 1 - sol: ',g[:5],g[-5:]); print('points anneau 1',X[1][:5],Z[1][:5])
