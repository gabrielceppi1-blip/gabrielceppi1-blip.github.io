import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/juge.py').read().split("if __name__")[0])
import zlib
j=json.loads(open(M+'/etude/par_map.txt').read().split('\nERREURS')[0])
mats={};
for p,q in packs.items(): mats.update(q['mats'])
def mt(n):
    a=packs[last[n]]['assets'][n]; return {q['m'] for l in a['parts'].values() for q in l if 'm' in q}
bats=set(inst['inst'])|{v[0] for v in inst['vehicules']}
R=re.compile
grp={'multi17':[k for k,v in j.items() if not v['zom'] and not v['esc']],'zombies':[k for k,v in j.items() if v['zom']],'esc':[k for k,v in j.items() if v['esc']]}
ens={g:set().union(*[set(j[k]['A'])|set(j[k]['G']) for k in L]) for g,L in grp.items()}
ens['montambre']=set(x for x in bats if x in last)
print({g:len(v) for g,v in ens.items()})
def seuls(g): 
    s=set(ens[g])
    for h in ens:
        if h!=g: s-=ens[h]
    return {n for n in s if n not in cw or True}
binc={p:open(P+p+'.bin','rb').read() for p in packs if os.path.exists(P+p+'.bin')}
def zpoids(n):
    a=packs[last[n]]['assets'][n]; b=binc[last[n]]; o=b''
    for l in a['parts'].values():
        for q in l:
            if 'p' not in q: continue
            o+=b[q['p']:q['p']+q['n']*8]+b[q['r']:q['r']+q['n']*4]+b[q['u']:q['u']+q['n']*8]+b[q['x']:q['x']+q['i']*(4 if q.get('w') else 2)]
            if 'l' in q:o+=b[q['l']:q['l']+q['n']*8]
            if 'k' in q:o+=b[q['k']:q['k']+q['n']*4]
    if isinstance(a.get('col'),dict) and a['col'].get('n'): o+=b[a['col']['p']:a['col']['p']+a['col']['n']*36]
    g=a.get('garni')
    if g and g.get('k',-1)>=0:
        k=sum(pp['n']*3 for it in g['l'] if it[0] in last for pp in packs[last[it[0]]]['assets'][it[0]]['parts']['near']); o+=b[g['k']:g['k']+k]
    return len(zlib.compress(o,6))*1.03
for g in ['multi17','zombies','esc','montambre']:
    s=seuls(g); W=sorted(((zpoids(n),n) for n in s),reverse=True); others=set()
    for n in last:
        if n not in s: others|=mt(n)
    pics=lambda L:{mats[m][k] for m in L if m in mats for k in('couleur','relief','rugosite_metal') if k in mats[m]}
    mine=set()
    for n in s: mine|=mt(n)
    im=pics(mine-others)-pics(others|set(m for m in mats if m not in mine)); lum=[f'lum_{n}.webp' for n in s if f'lum_{n}.webp' in T]
    print(g,len(s),'objets seuls',round(sum(w for w,_ in W)/1e6,1),'Mo de formes ;',len(im),'images',round(sum(T[f][0] for f in im if f in T)/1e6,1),'; lum',round(sum(T[f][0] for f in lum)/1e6,2),'|',' '.join(f'{n}:{w/1e6:.2f}' for w,n in W[:22]))
