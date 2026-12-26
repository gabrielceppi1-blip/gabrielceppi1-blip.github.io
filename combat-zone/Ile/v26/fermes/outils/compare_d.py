import json,sys
S='/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/atelier/log/'
def lis(f):return {q[0]:{k:[float(x) for x in v.split()] for k,v in q[1].items()} for q in (json.loads(l) for l in open(S+f) if l.startswith('["'))}
a,b=lis(sys.argv[1]),lis(sys.argv[2])
for v in a:
    if v not in b:continue
    print('==',v,'avant',a[v]['TOTAL'],'après',b[v]['TOTAL']);D=[(b[v].get(k,[0,0,0])[0]-a[v].get(k,[0,0,0])[0],b[v].get(k,[0,0,0])[1]-a[v].get(k,[0,0,0])[1],k,a[v].get(k),b[v].get(k)) for k in set(a[v])|set(b[v]) if k!='TOTAL'];D.sort(key=lambda q:-abs(q[0])-abs(q[1])/10)
    for d in D[:18]:print('  ',d[0],round(d[1],1),*d[2:])
