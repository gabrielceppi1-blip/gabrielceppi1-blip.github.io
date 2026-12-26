# crosses what the pages used (etude/vus*.txt) with what the code says. Objects, matters, pictures.
import json,os,re,glob,collections,sys
S='/tmp/claude-0/s/676820219990/scratchpad'; M=S+'/v2/menage'; P=M+'/etude/page/'; T=json.load(open(M+'/etude/tailles.json')); SRC=S+'/v2/Tout192/'
V=collections.defaultdict(set)
for f in glob.glob(M+'/etude/vus*.txt'):
    j=json.loads(open(f).read().split('\nERREURS')[0])
    for k,l in j.items(): V[k]|=set(l)
packs={}
for f in sorted(os.listdir(P)):
    if f.endswith('.json'):
        d=open(P+f,'rb').read()
        if d.startswith(b'{"assets"'): packs[f[:-5]]=json.loads(d)
code='\n'.join(open(f,encoding='utf8').read() for f in glob.glob(SRC+'*.js'))+open(SRC+'page.html',encoding='utf8').read()
cw=set(re.findall(r'[A-Za-z0-9_]+',code)); pl=open(P+'placements_2.json',encoding='utf8').read(); inst=json.loads(pl); pw=set(inst['inst'])|{v[0] for v in inst.get('vehicules',[])}
last={}
for p,j in packs.items():
    for n in j['assets']: last[n]=p
used=V['A']|V['G']|V['parts']
def poids(p,a):
    s=0
    for l in a['parts'].values():
        for q in l:
            if 'n' in q: s+=q['n']*20+(q['n']*8 if 'l' in q else 0)+(q['n']*4 if 'k' in q else 0)+q['i']*(4 if q.get('w') else 2)
    if isinstance(a.get('col'),dict): s+=a['col'].get('n',0)*36
    if a.get('garni') and a['garni'].get('k',-1)>=0: s+=0
    return s
if __name__=='__main__':
    R=collections.defaultdict(list)
    for n,p in last.items():
        if n in used: continue
        R[p].append((n,round(poids(p,packs[p]['assets'][n])/1e3),'code' if n in cw else '', 'pose' if n in pw else ''))
    for p,l in R.items(): print(p,len(l),'/',len(packs[p]['assets']),' '.join(n+':'+str(w)+('*' if c else '')+('!' if q else '') for n,w,c,q in l)[:2500])
    print('montrés',len(used),'sur',len(last))
