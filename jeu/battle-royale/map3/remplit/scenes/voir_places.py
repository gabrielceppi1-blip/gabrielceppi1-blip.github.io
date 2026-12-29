"""voir_places.py L P : les meilleurs emplacements d'une cour L x P au bord d'une route, arbres et buissons ignores (la pose les enterre), sol aplani compris"""
import sys;from pose_scenes import *
from outil import Map
VEG=('arbre','sapin','buisson','ca_buisson','rocher_0','souche','dt_herbe','dt_feuilles')
def prepare():
    X=Map(ICI+'essai/autres/pret',ICI+'essai/autres/data')
    for n in list(X.C['inst']):
        if n.startswith(VEG): X.C['inst'][n]=[]
    a=R.A(X);PY=np.array([p[:2] for v in json.load(open(ICI+'../../voies/t/voies.json')) if 'lignes' in v for l in v['lignes'] for p in l]);a.disques(PY,3.2,R.OBJ);W={t['nom']:t for t in T};J=json.load(open(ICI+'sites.json'))
    for s in J:
        if s.get('cour'): aplat(X.H,s['cour']);a.disques(np.array([[s['x'],s['y']]]),13,R.OBJ)
    for v in json.load(open(ICI+'acces.json')): a.disques(np.array(v['pts']),v['l']/2+1.5,R.ROUTE)
    for s in J:
        o=place(a,W[s['nom']],s['x'],s['y'],s['cap'],s['mi'],False,s.get('main',0));met(a,W[s['nom']],o)
    return X,a,J
if __name__=='__main__':
    L,P=map(float,sys.argv[1:3]);X,a,J=prepare();bad=(a.G&(DUR|R.ROUTE))!=0;D=edt(~bad)*R.RES;o=[];u,v=(q.ravel() for q in np.meshgrid(np.linspace(-L/2,L/2,int(L)),np.linspace(-P/2,P/2,int(P))))
    for x in np.arange(JX-JR+20,JX+JR-19,4.):
        for y in np.arange(JY-JR+20,JY+JR-19,4.):
            if math.hypot(x-JX,y-JY)>JR-24 or D[int((y-R.Y0)/R.RES),int((x-R.X0)/R.RES)]<P/2-1: continue
            d,c0,n,co=X.route(x,y);w=n
            if not P/2<d<P/2+34 or n.startswith(('entree','rue','tole')): continue
            c0+=0 if co>0 else 180
            for dc in(0,20,-20):
                c=rad(c0+dc);p=np.c_[x+u*math.cos(c)-v*math.sin(c),y+u*math.sin(c)+v*math.cos(c)];jj=((p-[R.X0,R.Y0])/R.RES).astype(int)
                if bad[jj[:,1],jj[:,0]].any(): continue
                h=a.sols(p);M=np.c_[p-p.mean(0),np.ones(len(p))];q,*_=np.linalg.lstsq(M,h,rcond=None);pe=math.hypot(q[0],q[1]);r=float(np.abs(h-M@q).max());o.append((round(float(h.max()-h.min()),2),round(pe*100,1),round(r,2),float(x),float(y),round((c0+dc)%360),n,round(d-P/2)))
    o.sort();k=[]
    for q in o:
        if all(math.hypot(q[3]-z[3],q[4]-z[4])>55 for z in k): k.append(q)
    print(len(o),'places');[print(*q[:3],'|',int(q[3]),int(q[4]),q[5],q[6],q[7],end='   ') for q in k[:44]]
