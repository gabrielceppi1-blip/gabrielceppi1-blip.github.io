"""v19/BaseP = Base + the work of « profil » and « menu » as it is now: the ground of the prestige workshop, and a first look at what does not fit together."""
import glob, json, os, shutil, subprocess
N = '/tmp/claude-0/s/676820219990/scratchpad/v19/'; T = N + 'BaseP.n/'; shutil.rmtree(T, ignore_errors=True); shutil.copytree(N + 'Base', T)
for d in ('profil', 'menu'):
    for f in glob.glob(N + d + '/neuf/*'): shutil.copy(f, T)
    L = json.load(open(N + d + '/corr.json', encoding='utf8')); n = 0
    for f, o, w in L:
        t = open(T + f, encoding='utf8').read(); k = t.count(o)
        if k != 1: print('À REPRENDRE', d, f, k, '|', o[:160].replace('\n', '⏎')); continue
        open(T + f, 'w', encoding='utf8').write(t.replace(o, w)); n += 1
    print(d, n, 'sur', len(L))
bad = [os.path.basename(f) for f in glob.glob(T + '*.js') if subprocess.run(['node', '--input-type=module', '--check'], stdin=open(f), capture_output=True).returncode]
print('syntaxe fausse :', bad); shutil.rmtree(N + 'BaseP', ignore_errors=True); os.rename(T, N + 'BaseP')
