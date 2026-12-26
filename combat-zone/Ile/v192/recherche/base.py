"""python3 base.py : recherche/Base = the delivered 1.9.1 + pose + manche + trio + bots + atouts + moi without its two lines of entree.js (what my corrections come after)."""
import json, os, shutil, glob
S = '/tmp/claude-0/s/676820219990/scratchpad/'; N = S + 'v192/'; T = N + 'recherche/Base/'
shutil.rmtree(T, ignore_errors=True); shutil.copytree(S + 'v191/Tout', T, symlinks=True, ignore=shutil.ignore_patterns('__pycache__')); mal = 0
for d in ('pose', 'manche', 'trio', 'bots', 'atouts', 'moi', 'mur'):
    for f in sorted(glob.glob(N + d + '/neuf/*')):
        if os.path.isfile(f): shutil.copy(f, T + os.path.basename(f))
    n = 0; p = N + 'moi/' + d + '.json'; p = p if os.path.exists(p) else N + d + '/corr.json'; L = json.load(open(p, encoding='utf8'))
    if d == 'moi': L = [q for q in L if not (q[0] == 'entree.js' and ('rejoint' in q[2]))]
    for f, o, w in L:
        t = open(T + f, encoding='utf8').read(); k = t.count(o)
        if k != 1: print('À REPRENDRE', d, f, k, o[:120].replace(chr(10), ' ')); mal += 1; continue
        open(T + f, 'w', encoding='utf8').write(t.replace(o, w)); n += 1
    print(d, n, 'sur', len(L))
print('base', mal, 'à reprendre')
