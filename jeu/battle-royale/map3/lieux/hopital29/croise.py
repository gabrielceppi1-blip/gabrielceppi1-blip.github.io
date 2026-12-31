"""croise.py : objets hauts poses sur une rue, et leur angle avec elle"""
import json,math,numpy as np,plan_sf as PB
H=json.load(open('hauts.json'))
def pire(n,u,v,a):
    hx,hy=PB.HAUTS.get(n,(.8,.8))[:2];t=math.radians(a);best=(-9,0,0)
    for P,w in PB.RUES:
        for p,q in zip(P,P[1:]):
            L=math.dist(p,q);e=np.array([(q[0]-p[0])/L,(q[1]-p[1])/L])
            for i in np.linspace(-1,1,13):
                for j in(-1,0,1):
                    x=u+i*hx*math.cos(t)-j*hy*math.sin(t);y=v+i*hx*math.sin(t)+j*hy*math.cos(t);s=(x-p[0])*e[0]+(y-p[1])*e[1]
                    if -0.5<s<L+.5:
                        d=w-abs((x-p[0])*-e[1]+(y-p[1])*e[0])
                        if d>best[0]: best=(d,(a-math.degrees(math.atan2(e[1],e[0]))+90)%180-90,w)
    return best
if __name__=='__main__':
    print(len(H),{k:PB.HAUTS[k] for k in PB.HAUTS if k in {q[0] for q in H}})
    for n,u,v,a in H:
        d,g,w=pire(n,u,v,a)
        if d>.25: print('%-18s %6.1f %6.1f %5.0f  entre de %.1f m sur la rue (demi-largeur %.1f), angle %.0f'%(n,u,v,a,d,w,g))
