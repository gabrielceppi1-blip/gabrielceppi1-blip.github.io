"""python3 depot191.py : the sources of the 1.9.1 into the repository (code, tools of each workshop, changed data)."""
import os, shutil, hashlib
S = '/tmp/claude-0/s/676820219990/scratchpad/'; N = S + 'v191/'; R = '/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile/'; V = R + 'v191/'
OK = ('.py', '.sh', '.js', '.cjs', '.mjs', '.json', '.html', '.md', '.txt')
def copie(a, b, exts=None, maxi=None, neuf=False):
    for d, D, F in os.walk(a):
        D[:] = [x for x in D if x not in ('node_modules', '__pycache__', 'f', 'Ile', 'Essai', 'Plan', 'vues', 'log', 'tmp') and not os.path.islink(os.path.join(d, x))]
        for f in F:
            p = os.path.join(d, f)
            if os.path.islink(p) or exts and not f.endswith(exts) or maxi and os.path.getsize(p) > maxi or neuf and f.startswith('_'): continue
            q = os.path.join(b, os.path.relpath(p, a)); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy(p, q)
copie(N + 'Tout', R[:-1]); shutil.rmtree(V, ignore_errors=True); os.makedirs(V + 'donnees')
for f in ('LISEZMOI.md', 'ETABLI.md', 'CORPS.md'):
    if os.path.exists(N + f): shutil.copy(N + f, V + f)
copie(N + 'outils', V + 'outils', OK, 400000)
for d in 'corps touche amis mouvement pose eau gilet combats cerveaux pause femme menus etabli classes stand charge moi ensemble ensemble2 vue'.split():
    if not os.path.isdir(N + d): continue
    for f in os.listdir(N + d):
        p = N + d + '/' + f
        if os.path.isfile(p) and not os.path.islink(p) and f.endswith(OK) and os.path.getsize(p) < 900000: os.makedirs(V + d, exist_ok=True); shutil.copy(p, V + d + '/' + f)
    for q in ('neuf', 'outils', 'banc', 'py', 'fab'):
        if os.path.isdir(N + d + '/' + q): copie(N + d + '/' + q, V + d + '/' + q, OK, 400000)
    if os.path.isdir(N + d + '/essais'):
        for f in os.listdir(N + d + '/essais'):
            p = N + d + '/essais/' + f; b = S + 'v19/ensemble/essais/' + f
            if f.startswith('_') or not f.endswith('.js') or os.path.getsize(p) > 200000 or os.path.exists(b) and open(b, 'rb').read() == open(p, 'rb').read(): continue
            os.makedirs(V + d + '/essais', exist_ok=True); shutil.copy(p, V + d + '/essais/' + f)
A = S + 'plus19/'; B = S + 'plus191/'; h = lambda f: hashlib.md5(open(f, 'rb').read()).digest(); n = 0
for f in sorted(os.listdir(B)):
    if os.path.isfile(B + f) and not (os.path.exists(A + f) and os.path.getsize(A + f) == os.path.getsize(B + f) and h(A + f) == h(B + f)): shutil.copy(B + f, V + 'donnees/' + f); n += 1
ot = [f for f in os.listdir(A) if not os.path.exists(B + f)]; open(V + 'otes.txt', 'w').write('\n'.join(ot) + '\n'); print(n, 'fichiers de données,', len(ot), 'ôtés')
