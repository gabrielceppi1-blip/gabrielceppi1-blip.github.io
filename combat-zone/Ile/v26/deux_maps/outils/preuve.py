"""preuve.py : what stops bodies and bullets, the floors, the moving things, the objects, the starts and the places of the modes are the same as in the version whose matches were played (sauve/)."""
import json,collections,sys
D=sys.path[0]+'/../'
def lit(f):
    t=open(D+f,encoding='utf8').read();return json.loads(t.split('DEUX=',1)[1].split(';\nexport')[0]),json.loads(t.split('FICHES=',1)[1].strip().rstrip(';'))
def dur(P):return collections.Counter(json.dumps([p[0]]+[round(v,3) if isinstance(v,(int,float)) else v for v in p[2:-1]]) for p in P if p[-1]&1)
(a,fa),(b,fb)=lit('sauve/neuf/deux_data.js'),lit('neuf/deux_data.js');tout=True
for k in a:
    x,y=dur(a[k]['P']),dur(b[k]['P']);r={'formes qui arrêtent':x==y,'sols':[s[:5] for s in a[k]['sol']]==[s[:5] for s in b[k]['sol']],'objets posés':a[k]['o']==b[k]['o'],'mouvements':[{c:g[c] for c in g if c!='P'} for g in a[k]['G']]==[{c:g[c] for c in g if c!='P'} for g in b[k]['G']],'formes mobiles':[dur(g['P']) for g in a[k]['G']]==[dur(g['P']) for g in b[k]['G']]}
    tout&=all(r.values());print(k,sum(x.values()),'formes qui arrêtent avant,',sum(y.values()),'après ;',', '.join(f"{c} {'identiques' if v else 'DIFFÉRENTS'}" for c,v in r.items()))
    if x!=y:print('  en moins',list((x-y).items())[:4],'\n  en plus',list((y-x).items())[:4])
c=[{i:v for i,v in f.items() if i!='s'} for f in fa]==[{i:v for i,v in f.items() if i!='s'} for f in fb];print('départs, limites, bombes',"identiques" if c else 'DIFFÉRENTS');sys.exit(not(tout and c))
