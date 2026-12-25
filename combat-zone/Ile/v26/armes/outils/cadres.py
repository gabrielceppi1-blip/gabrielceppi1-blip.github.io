import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/armes/outils')
from armurier import *
def pca(P):
    c=P.mean(0);w,v=np.linalg.eigh(np.cov((P-c).T));return c,w,v
def cadre(L,tube,gach,sens,k,cote=None,haut=(0,0,1),axe=None):
    """Barrel along +y at x=z=0, trigger at y=0, true size. tube: islands of the bare barrel; sens: rough way it points; cote: islands whose thinnest direction is the side (when the model leans)."""
    P=np.concatenate([L[i][0] for i in tube]);sens=P.mean(0)-L[sens][0].mean(0) if isinstance(sens,int) else sens;haut=P.mean(0)-np.concatenate([L[i][0] for i in gach]).mean(0) if haut is None else haut;c,w,v=pca(P if axe is None else L[axe][0]);f=v[:,2];f=f if f@np.array(sens)>0 else -f;h=np.array(haut,float)
    # centre of the tube: middle of the circle, from the two ends
    if cote:
        Q=np.concatenate([L[i][0] for i in cote]);r=pca(Q)[2][:,0];r=r-(r@f)*f;r/=np.linalg.norm(r);u=np.cross(r,f)
        if u@h<0:r=-r;u=-u
    else:u=h-(h@f)*f;u/=np.linalg.norm(u);r=np.cross(f,u)
    q=np.stack([P@r,P@u],1);m=(q.min(0)+q.max(0))/2;G=np.concatenate([L[i][0] for i in gach]);y=(G@f).mean();R=np.stack([r,f,u]);M=np.eye(4);M[:3,:3]=R*k;M[:3,3]=-k*np.array([m[0],y,m[1]]);return M
DEF={
 'kp':dict(u='a73b6193',tube=[1],gach=[32],sens=(0,-1,0),k=1.),
 'akm':dict(u='dc581444',tube=[21],gach=[30],sens=(1,0,0),k=1.),
 'revolver':dict(u='3b81c991',tube=[14,15,16,17,18,19],gach=[9],sens=4,k=.335,cote=[1],haut=None,axe=14),
 'pompe':dict(u='7e9700e7',tube=[16],gach=[18],sens=(1,0,0),k=.176,cote=[1]),
 'm4':dict(u='1b858701',tube=[93],gach=[161],sens=(0,-1,0),k=.0081),
 'ax':dict(u='62ca412c',tube=[1],gach=[33],sens=(1,0,0),k=.0094),
 'sa':dict(u='a4cb85eb',tube=[6],gach=[14],sens=(0,1,0),k=.186),
 'mg':dict(u='631d0a61',tube=[122],gach=[97],sens=(0,-1,0),k=.52),
 'ksr':dict(u='9931c4b2',tube=[80],gach=[77],sens=(0,1,0),k=.117),
 'bl':dict(u='f73982bd',tube=[26],gach=[6],sens=(0,1,0),k=.178)}
if __name__=='__main__':
    for n in sys.argv[1:]:
        d=DEF[n];L=ouvre(d['u']);M=cadre(L,d['tube'],d['gach'],d['sens'],d['k'],d.get('cote'),d.get('haut',(0,0,1)),d.get('axe'));print('==',n,len(L))
        for i,(P,N,U,m) in enumerate(L):
            q=P@M[:3,:3].T+M[:3,3];a,b=q.min(0)*100,q.max(0)*100
            if len(P)//3>=8:print(i,m[:14],len(P)//3,'x %.1f %.1f y %.1f %.1f z %.1f %.1f'%(a[0],b[0],a[1],b[1],a[2],b[2]))
