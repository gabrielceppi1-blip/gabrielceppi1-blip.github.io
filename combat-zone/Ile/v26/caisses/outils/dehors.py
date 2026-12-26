"""python3 dehors.py [map…] : the low crates that lie outside on the small maps and LIGNE 13: gap to what stands beside, alone or in a pile. → tmp/dehors.json"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from coffres import *
import glob,collections
RX=re.compile(r'^(caisse|carton|vie_caisse|vie_bac_[ab]|casiers|munitions$)');RIEN=re.compile(r'^(dalle|sol|pave|route|marquage|flaque|herbe|tapis|feuill|fil|guirlande|linge|poteau_fil|tache|rue_sol|aire_.*sol|caniveau|trottoir)')
def boite(k):
    a=modeles()[k][0];P=a['parts'].get('near') or a['parts'].get('far') or [];return [min(p['mn'][i] for p in P) for i in range(3)]+[max(p['mn'][i]+p['sz'][i] for p in P) for i in range(3)] if P and 'mn' in P[0] else None
_C={}
def murs(k):
    """Triangles of a thing one bumps into; when the file has none, its box."""
    if k in _C:return _C[k]
    T=col(k) if k in modeles() else np.zeros((0,3,3))
    if not len(T) and k in modeles() and boite(k) and not RIEN.match(k):
        b=boite(k);P=lambda i,j,l:(b[0 if i==0 else 3],b[1 if j==0 else 4],b[2 if l==0 else 5]);T=[]
        for (i,j),(u,v) in(((0,0),(1,0)),((1,0),(1,1)),((1,1),(0,1)),((0,1),(0,0))):T+=[[P(i,j,0),P(u,v,0),P(u,v,1)],[P(i,j,0),P(u,v,1),P(i,j,1)]]
        T=np.array(T,float)
    _C[k]=T;return T
class Carte:
    def __init__(s,f):
        j=json.load(open(f));s.id=j['id'];s.inst=j['inst'];s.routes=j.get('routes') or [];s.O=[]
        for k,L in s.inst.items():
            if k not in modeles() or k.startswith(('sapin','arbre')) :continue
            T=murs(k);b=boite(k)
            if not b:continue
            r=math.hypot(max(-b[0],b[3]),max(-b[1],b[4]))
            for n,m in enumerate(L):s.O.append((k,n,m,r*(m[4] if len(m)>4 else 1),b))
    def seg(s,x,y,z,sauf,R=5.):
        """Segments of all that stands within R metres at the height z."""
        out=[]
        for k,n,m,r,b in s.O:
            if (k,n) in sauf or math.hypot(m[0]-x,m[1]-y)>r+R:continue
            e=m[4] if len(m)>4 else 1;h=(z-m[2])/e
            if h<b[2] or h>b[5]:continue
            q=tranche(murs(k),h)
            if not len(q):continue
            a=math.radians(m[3]);c,s_=math.cos(a),math.sin(a);X=q*e;w=np.stack([m[0]+X[...,0]*c-X[...,1]*s_,m[1]+X[...,0]*s_+X[...,1]*c],-1);out.append((k,n,w))
        return out
def cotes(C,k,n,m,sauf=()):
    b=boite(k);e=m[4] if len(m)>4 else 1;hx,hy=(b[3]-b[0])/2*e,(b[4]-b[1])/2*e;a=math.radians(m[3]);u=np.array([math.cos(a),math.sin(a)]);v=np.array([-u[1],u[0]]);o=np.array(m[:2])+u*(b[0]+b[3])/2*e+v*(b[1]+b[4])/2*e;H=(b[5]-b[2])*e;S_=C.seg(o[0],o[1],m[2]+b[2]*e+min(.2,H*.4),{(k,n),*sauf});O={}
    for c,d,h,w,l in(('n',v,hy,u,hx),('s',-v,hy,u,hx),('e',u,hx,v,hy),('w',-u,hx,v,hy)):
        g=(9,None)
        for q,i,sg in S_:
            for f in(-.7,0,.7):
                t=rayon(sg,o+w*l*f+d*(h*.5),d)-h*.5
                if t<g[0]:g=(t,q)
        O[c]=g
    return O,H,(hx,hy)
if __name__=='__main__':
    R={};L=sys.argv[1:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(S+'v26/caisses/tmp/cartes/*.json'))]
    for i in L:
        C=Carte(f'{S}v26/caisses/tmp/cartes/{i}.json');out=[]
        for k,n,m,r,b in C.O:
            if not RX.match(k):continue
            G,H,h=cotes(C,k,n,m);g=min(G,key=lambda c:G[c][0]);dessus=[q for q,j,w,rr,bb in C.O if (q,j)!=(k,n) and math.hypot(w[0]-m[0],w[1]-m[1])<rr+.2 and abs(w[2]-(m[2]+H))<.12 and RX.match(q)];dessous=[q for q,j,w,rr,bb in C.O if (q,j)!=(k,n) and math.hypot(w[0]-m[0],w[1]-m[1])<max(h)+.3 and .2<m[2]-w[2]<1.6 and bb[5]>.2];out.append((k,n,[round(v,2) for v in m],round(H,2),round(G[g][0],2),G[g][1],len(dessus),dessous[:2]))
        R[i]=out;seul=[q for q in out if q[4]>.35 and not q[6] and not q[7]];pres=[q for q in out if .03<q[4]<=.35 and not q[7]];print(i,len(out),'caisses ; seules',len(seul),'; à moins de 35 cm sans toucher',len(pres),'; mal orientées ou seules :',[(q[0],q[2][0],q[2][1],q[2][3],q[3],q[4],q[5]) for q in seul][:6])
    json.dump(R,open(S+'v26/caisses/tmp/dehors.json','w'))
