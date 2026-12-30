"""audit.py : ce qui n'est pas a nous dans l'emprise des gares, dans final/etat (lecture seule)"""
import sys,os;G4='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/gares4/';sys.path[:0]=[G4,G4+'..'];os.chdir(G4)
from outil import *;from terrasses4 import *;import pose_gares4 as G,collections
P=S+'final/etat/';X=Map(P+'pret',P+'data');inst={n:[tuple(q) for q in l] for n,l in X.C['inst'].items()};bat=list(X.C['bat'])
J=G.Pose(X);J.oter=json.load(open('a_oter.json'))
nous=set()
for g in GARES:
    try: G.gare(J,g)
    except Exception as e: print('gare',g,repr(e))
for p in J.P: nous.add((p[0],round(p[1],1),round(p[2],1)))
print('terrain : cour',{g:round(float(np.median([X.sol(*J.loc(g)[0](u,y))-J.loc(g)[2]-GARES[g][5] for u in(-14,-7,7,14) for y in(12,15)])),2) for g in GARES})
near=lambda n,q:any((n,round(q[0],1)+a*.1,round(q[1],1)+b*.1) in nous or (n,round(round(q[0],1)+a*.1,1),round(round(q[1],1)+b*.1,1)) in nous for a in(-1,0,1) for b in(-1,0,1))
if __name__=='__main__':
    for g in GARES:
        L,t,zr=J.loc(g);o=np.array(L(0,0));ex=np.array(L(1,0))-o;ey=np.array(L(0,1))-o;c,a,b=GARES[g][:3];R=[]
        for n,l in inst.items():
            for q in l:
                if q[2]<-100 or abs(q[0]-o[0])>90 or abs(q[1]-o[1])>90 or near(n,q): continue
                u,y=(np.array(q[:2])-o)@ex,(np.array(q[:2])-o)@ey;m,v=(float(w[0]) for w in mv(q[:2]));r=min(X.rayon(n),2)
                if (abs(u)<17.8 and -2<y<17.6) or (a-13<m<b+13 and 0<c*v<9.5+r): R.append((n,round(float(u),1),round(float(y),1),round(q[2]-X.sol(*q[:2]),1)))
        R=[r for r in R if not r[0].startswith('g4_')];print(g,len(R),sorted(R)[:45])
        print('   bat',[(q['n'],round(float((np.array([q['x'],q['y']])-o)@ex)),round(float((np.array([q['x'],q['y']])-o)@ey))) for q in bat if abs((np.array([q['x'],q['y']])-o)@ex)<40 and -8<(np.array([q['x'],q['y']])-o)@ey<40])
