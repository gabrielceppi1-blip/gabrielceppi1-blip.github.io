"""python3 depot192.py : the sources of the 1.9.2 into the repository (assembled code, what each workshop made, new data). Never ref/ (his own videos and photos)."""
import os, shutil, hashlib
S = '/tmp/claude-0/s/676820219990/scratchpad/'; N = S + 'v192/'; R = '/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile/'; V = R + 'v192/'
OK = ('.py', '.sh', '.js', '.cjs', '.mjs', '.json', '.html', '.md', '.txt')
def copie(a, b, exts=None, maxi=None):
    for d, D, F in os.walk(a):
        D[:] = [x for x in D if x not in ('node_modules', '__pycache__', 'f', 'Ile', 'Ile_ref', 'Essai', 'Plan', 'vues', 'log', 'tmp', 'ref', 'images', 'sortie', 'essais', '.n', 'prof', 'avant') and not os.path.islink(os.path.join(d, x))]
        for f in F:
            p = os.path.join(d, f)
            if os.path.islink(p) or exts and not f.endswith(exts) or maxi and os.path.getsize(p) > maxi: continue
            q = os.path.join(b, os.path.relpath(p, a)); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy(p, q)
copie(N + 'Tout', R[:-1], None, None)
for d in ('outils', 'pose', 'manche', 'trio', 'bots', 'atouts', 'recherche', 'moi', 'mur', 'vise', 'zoom', 'juge', 'ensemble', 'cartes'):
    if os.path.isdir(N + d): copie(N + d, V + d, OK, 400000)
for d in ('pose', 'manche', 'ensemble', 'bots', 'atouts', 'recherche', 'trio'):
    e = N + d + '/essais'
    if os.path.isdir(e) and not os.path.islink(e):
        for f in os.listdir(e):
            p = e + '/' + f; b = S + 'v19/ensemble/essais/' + f
            if f.startswith(('_', '.')) or not f.endswith('.js') or os.path.getsize(p) > 200000 or os.path.exists(b) and open(b, 'rb').read() == open(p, 'rb').read(): continue
            os.makedirs(V + d + '/essais', exist_ok=True); shutil.copy(p, V + d + '/essais/' + f)
A = S + 'plus191/'; B = S + 'plus192/'; h = lambda f: hashlib.md5(open(f, 'rb').read()).digest(); n = 0; shutil.rmtree(V + 'donnees', ignore_errors=True); os.makedirs(V + 'donnees')
for f in sorted(os.listdir(B)):
    if os.path.isfile(B + f) and not (os.path.exists(A + f) and (os.stat(A + f).st_ino == os.stat(B + f).st_ino or os.path.getsize(A + f) == os.path.getsize(B + f) and h(A + f) == h(B + f))): shutil.copy(B + f, V + 'donnees/' + f); n += 1
print(n, 'fichiers de données')
