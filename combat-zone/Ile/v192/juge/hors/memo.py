import json,sys,glob
f=sorted(glob.glob(sys.argv[1]))[-1];P=json.load(open(f));L={}
def va(n,ch):
    s=sum(x for x in [n.get('selfSize',0)]);c=n['callFrame'];k=(c['functionName'] or '?')+':'+str(c['lineNumber']+1)
    if s: L.setdefault((k),[0,None]);L[k][0]+=s;L[k][1]=ch[-3:]
    for q in n['children']: va(q,ch+[k])
sys.setrecursionlimit(10000);va(P['head'],[])
for k,(s,c) in sorted(L.items(),key=lambda x:-x[1][0])[:14]: print(f'{s/1e6:8.1f} Mo',k,'<',' < '.join(reversed(c)))
