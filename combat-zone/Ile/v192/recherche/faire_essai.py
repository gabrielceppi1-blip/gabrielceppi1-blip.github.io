"""python3 faire192.py : v192/Tout = the delivered 1.9.1 (v191/Tout) + pose + manche + moi. Tells what no longer fits."""
import json, os, shutil, subprocess, glob
S = '/tmp/claude-0/s/676820219990/scratchpad/'; N = S + 'v192/'; T = N + 'recherche/essai192/Tout.n/'
lit = lambda p: json.load(open(p, encoding='utf8')) if os.path.exists(p) else []
shutil.rmtree(T, ignore_errors=True); shutil.copytree(S + 'v191/Tout', T, ignore=shutil.ignore_patterns('__pycache__')); mal = 0; de = {}
for d in ('pose', 'manche', 'trio', 'bots', 'atouts', 'moi', 'mur', 'recherche'):
    for f in sorted(glob.glob(N + d + '/neuf/*')):
        b = os.path.basename(f)
        if os.path.isfile(f):
            if b in de: print('DEUX FOIS LE MÊME FICHIER', b, de[b], d)
            de[b] = d; shutil.copy(f, T + b)
    n = 0; L = lit(N + 'moi/' + d + '.json') or lit(N + d + '/corr.json')
    for f, o, w in L:
        t = open(T + f, encoding='utf8').read(); k = t.count(o)
        if k != 1: print('À REPRENDRE', d, f, k, 'fois :', o[:190].replace('\n', '⏎')); mal += 1; continue
        open(T + f, 'w', encoding='utf8').write(t.replace(o, w)); n += 1
    print(d, n, 'sur', len(L))
bad = 0
for f in sorted(glob.glob(T + '*.js')):
    r = subprocess.run(['node', '--input-type=module', '--check'], stdin=open(f), capture_output=True, text=True)
    if r.returncode: print('SYNTAXE', os.path.basename(f), r.stderr[:300]); bad += 1
shutil.rmtree(N + 'recherche/essai192/Tout', ignore_errors=True); os.rename(N + 'recherche/essai192/Tout.n', N + 'recherche/essai192/Tout'); print('fini', bad, 'fichier(s) faux,', mal, 'correction(s) à reprendre')
