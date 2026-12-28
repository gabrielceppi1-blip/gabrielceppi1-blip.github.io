import json,os,sys,gzip,zlib
L='/tmp/claude-0/s/676820219990/scratchpad/web/v27_livrable1/f/'
j=json.load(open(L+'liste.json')); FS={}
for f in os.listdir(L): FS[f.split('.')[0]]=L+f
PK={}
for n,l in j['p']:
    o=0
    for i in range(0,len(l),2): PK[l[i]]=(n,o,l[i+1]); o+=l[i+1]
N={e[0]:e for e in j['f']}
def lire(n):
    e=N[n]; h=e[3]
    if h in FS: b=open(FS[h],'rb').read()
    else:
        p,o,t=PK[h]; b=open(FS[p],'rb').read()[o:o+t]
    try: 
        if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    except Exception as x: print('gz',n,x)
    return b
if __name__=='__main__':
    tr=[]
    for n in N:
        if not n.endswith('.json') or n.startswith('m2p_'): continue
        try: d=json.loads(lire(n))
        except Exception as x: continue
        if isinstance(d,dict) and 'assets' in d:
            for a in d['assets']:
                if a in('quad','pickup','helico'): tr.append((n,a,d['assets'][a].get('col')))
    print(tr)
    import re
    for n,a,c in tr:
        b=lire(n[:-5]+'.bin'); print(n,len(b),b[:4]); open(a+'.bin','wb').write(b); json.dump(json.loads(lire(n))['assets'][a],open(a+'.json','w'))
