# what is left must be exactly what was there: shapes byte for byte, pictures by their content
import json,os,hashlib,collections
M='/tmp/claude-0/s/676820219990/scratchpad/v2/menage/'; P=M+'etude/page/'; F=M+'f/'; O=set(open(M+'otes.txt').read().split())
O|={l for l in open(M+'otes.txt').read().split('\n') if l}; H={}
def h(n):
    p=F+n if os.path.exists(F+n) else P+n
    if n in O and not os.path.exists(F+n): return 'OTE '+n
    if n not in H: H[n]=hashlib.md5(open(p,'rb').read()).hexdigest() if os.path.exists(p) else 'ABSENT'
    return H[n]
h0=lambda n:hashlib.md5(open(P+n,'rb').read()).hexdigest() if os.path.exists(P+n) else 'ABSENT'
S=dict(p=8,r=4,u=8,l=8,k=4); ecarts=collections.Counter(); nb=0; formes=0
for f in sorted(os.listdir(F)):
    if not f.endswith('.json'): continue
    a=json.load(open(P+f)); b=json.load(open(F+f)); n=f[:-5]; A=open(P+n+'.bin','rb').read(); B=open((F if os.path.exists(F+n+'.bin') else P)+n+'.bin','rb').read()
    print(f,'objets',len(a['assets']),'->',len(b['assets']),'matières',len(a['mats']),'->',len(b['mats']))
    for k,x in b['assets'].items():
        y=a['assets'][k]; assert set(x['parts'])==set(y['parts'])
        for l in x['parts']:
            assert len(x['parts'][l])==len(y['parts'][l])
            for q,r in zip(x['parts'][l],y['parts'][l]):
                assert q['m']==r['m'] and q['n']==r['n'] and q['i']==r['i']; assert q['m'] in b['mats'] or any(q['m'] in json.load(open(P+g))['mats'] for g in os.listdir(P) if g.endswith('.json') and open(P+g,'rb').read(9)==b'{"assets"'),q['m']
                for c,z in S.items():
                    if c in r and not isinstance(r[c],list): assert B[q[c]:q[c]+q['n']*z]==A[r[c]:r[c]+r['n']*z]; assert q[c]%4==0 or q[c]==r[c]; formes+=1
                z=q['i']*(4 if q.get('w') else 2); assert B[q['x']:q['x']+z]==A[r['x']:r['x']+z]
        if isinstance(x.get('col'),dict) and x['col'].get('n'): z=x['col']['n']*36; assert B[x['col']['p']:x['col']['p']+z]==A[y['col']['p']:y['col']['p']+z] and x['col']['p']%4==0
    for k,m in b['mats'].items():
        for c in('couleur','relief','rugosite_metal'):
            o,w=a['mats'][k].get(c),m.get(c); nb+=1
            if o==w: 
                if w and h(w).startswith('OTE'): print('!! ôtée et demandée',k,w)
                continue
            if w is None: ecarts['jamais vue : '+c]+=1; continue
            assert not h(w).startswith('OTE') and h(w)!='ABSENT',(k,w)
            if h0(o)!=h(w): ecarts[f'{o} -> {w}']+=1
            else: ecarts['même image, autre nom']+=1
print('formes comparées',formes,'images',nb); [print(' ',v,k) for k,v in ecarts.items()]
