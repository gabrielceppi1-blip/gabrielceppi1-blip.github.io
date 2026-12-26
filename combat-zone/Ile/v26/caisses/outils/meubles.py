"""python3 meubles.py : the chests, trunks, boxes and crates that furnish the houses: how far their back is from what stands behind; and in each room the ways narrower than one metre."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from coffres import *
import collections
CA=re.compile(r'^d_(carton|malle|caisse|coffre|casier)')
def dos(k,it,T,lat=None):
    """Gap behind each side of a crate: {side: metres}. Sides: n (its back, +y), s, e, w."""
    a=modeles()[it[0]][0];b=a['box'];hx,hy=(b[3]-b[0])/2*it[5],(b[4]-b[1])/2*it[6];g=math.radians(it[4]);u=np.array([math.cos(g),math.sin(g)]);v=np.array([-math.sin(g),math.cos(g)]);o=np.array(it[1:3])+u*(b[0]+b[3])/2*it[5]+v*(b[1]+b[4])/2*it[6];O={}
    seg=tranche(T,it[3]+min(.2,b[5]*it[7]*.5))
    for n,d,h,w,l in(('n',v,hy,u,hx),('s',-v,hy,u,hx),('e',u,hx,v,hy),('w',-u,hx,v,hy)):
        e=[]
        for f in(-.6,0,.6):
            p=o+w*l*f+d*(h+.012);e.append(rayon(seg,p,d)+.012)
        O[n]=min(e)
    return O,(hx,hy)
if __name__=='__main__':
    A=modeles();c=collections.Counter();mal=[]
    for k,(a,f) in A.items():
        G=[i for i in (a.get('garni') or {}).get('l',[]) if CA.match(i[0])]
        if not G:continue
        T=col(k)
        for it in G:
            O,h=dos(k,it,T);m=min(O.values());best=min(O,key=O.get);c['collée (≤3 cm)' if m<=.03 else '3 à 10 cm' if m<=.10 else 'plus de 10 cm']+=1;c['dos '+('ok' if O['n']<=.03 else 'loin')]+=1
            if m>.03:mal.append((round(m,2),k,it[0],[round(v,2) for v in it[1:5]],{n:round(v,2) for n,v in O.items()}))
    print(c);mal.sort(reverse=True,key=lambda q:q[0])
    for q in mal[:30]:print(q)
