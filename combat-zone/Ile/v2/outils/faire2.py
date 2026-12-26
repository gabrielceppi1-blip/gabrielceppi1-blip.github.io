"""python3 faire2.py <out folder> part part… : v2/Base (1.9.2 cleaned) + the parts, in the order given. Tells what no longer fits."""
import json, os, shutil, subprocess, glob, sys
S = '/tmp/claude-0/s/676820219990/scratchpad/v2/'; O = S + sys.argv[1] + '/'; T = O[:-1] + '.n/'; mal = 0
shutil.rmtree(T, ignore_errors=True); shutil.copytree(S + 'Base', T, ignore=shutil.ignore_patterns('__pycache__'))
for d in sys.argv[2:]:
    for f in sorted(glob.glob(S + d + '/neuf/*')):
        if os.path.isfile(f) and os.path.basename(f) != 'otes.txt': shutil.copy(f, T)
    L = json.load(open(S + d + '/corr.json', encoding='utf8')); n = 0
    for f, a, b in L:
        t = open(T + f, encoding='utf8').read(); k = t.count(a)
        if k != 1: print('À REPRENDRE', d, f, k, 'fois :', a[:170].replace('\n', '⏎')); mal += 1; continue
        open(T + f, 'w', encoding='utf8').write(t.replace(a, b)); n += 1
    if os.path.exists(S + d + '/otes.txt'):
        for x in open(S + d + '/otes.txt', encoding='utf8').read().split():
            if x.endswith('.js') and os.path.exists(T + x): os.remove(T + x); print('ôté', x)
    print(d, n, 'sur', len(L))
bad = 0
for f in glob.glob(T + '*.js'):
    r = subprocess.run(['node', '--input-type=module', '--check'], stdin=open(f), capture_output=True, text=True)
    if r.returncode: print('SYNTAXE', os.path.basename(f), r.stderr[:300]); bad += 1
shutil.rmtree(O, ignore_errors=True); os.rename(T[:-1], O[:-1]); print('fini', bad, 'faux,', mal, 'à reprendre')
