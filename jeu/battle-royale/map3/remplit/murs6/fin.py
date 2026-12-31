"""fin.py modele x y z : sort-on de ce point (repere du modele) au vrai corps (28 cm), par pas de 10 cm ? -> pour chaque marche tmp_*"""
import sys;sys.path[:0]=['../chasse3']
import marche;from marche import *
@njit
def fuit(x0,y0,z0,T,K,c,L,H,tr,ro,p,r,saut):
    W=241;m=120;vu=np.zeros((W,W,40),np.bool_);Q=[(m,m,z0)];n=0;bas=z0
    while len(Q):
        i,j,z=Q.pop();n+=1;bas=min(bas,z)
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):
            k,l=i+u,j+v
            if k<0 or l<0 or k>=W or l>=W: return n,1,bas
            x,y=x0+(k-m)*p,y0+(l-m)*p;f=appui(x,y,z+saut,T,c,L,H,tr)
            if f<-1e8 or z-f>3: continue
            e=min(39,max(0,int((f-z0)/1.+25)))
            if vu[k,l,e]: continue
            vu[k,l,e]=True
            if touche(x,y,f+.5,f+1.65,r,T,K,c,L,ro,-1)[0]>=r: Q.append((k,l,f))
    return n,0,bas
a=sys.argv[1:];
for d in(os.environ.get('DOSSIERS','tmp_avant/ tmp_p2/').split()):
    marche.S_='./'+d;A=charge();ro=len(json.load(open(d+'OB.json')))-1
    for k in range(0,len(a),4):
        n=a[k];q=INST[n][0];p=tourne(np.array([[[float(v) for v in a[k+1:k+4]]]]),q)[0,0];z=appui(p[0],p[1],p[2]+.5,A[0],A[2],A[3],A[4],A[5]);print(d,n,a[k+1:k+4],{s:tuple(round(float(v),1) for v in fuit(p[0],p[1],z,*A,ro,.1,.28,s)) for s in(.5,1.1,2.)})
