from base import *
def asc(X,O,cx,cy,Rx,Ry,sx=2.5,sy=5.,z0=None):
    ys=np.arange(cy+Ry,cy-Ry-.1,-sy);xs=np.arange(cx-Rx,cx+Rx+.1,sx);z0=X.sol(cx,cy)-5 if z0 is None else z0
    print('z0=%.1f x de %d a %d'%(z0,xs[0],xs[-1]),'pas',sx,sy)
    print('     '+''.join(('%-8d'%x) for x in xs[::8]))
    for y in ys:
        s=''
        for x in xs:
            a=slice(int(round(R_-y-sy/2)),int(round(R_-y+sy/2)));b=slice(int(round(x+R_-sx/2)),int(round(x+R_+sx/2)));w=X.route(x,y)[0]
            s+='=' if w<1 else '#' if O[0][a,b].mean()>.25 else '~' if O[3][a,b].any() else 't' if O[1][a,b].mean()>.3 else '0123456789ABCDEFGHIJKLMNOP'[int(np.clip(X.sol(x,y)-z0,0,25))]
        print('%5d'%y+s)
if __name__=='__main__':
    X=Map('essai/pret','essai/data');O=occupe(X)
    for a in sys.argv[1:]: q=a.split(',');print('##',q[0]);asc(X,O,*map(float,q[1:]))
