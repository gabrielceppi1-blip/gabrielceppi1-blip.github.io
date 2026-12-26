"""python3 faire19.py : v19/Tout = the 1.8 + everything the testers repaired (houses, bots, playing with a friend) + base 1.9 (names, places for new weapons) + the work of each workshop, in order. Tells what no longer fits."""
import json, os, shutil, subprocess, sys, glob
S = '/tmp/claude-0/s/676820219990/scratchpad/'; V = S + 'v18/'; N = S + 'v19/'
sys.path.insert(0, N + 'outils')
def applique(T, nom, L, sauf=()):
    n = 0
    for f, o, w in L:
        if any(x in o or x in w for x in sauf): continue
        if not os.path.exists(T + f): print('sans objet', nom, f); continue
        t = open(T + f, encoding='utf8').read(); k = t.count(o)
        if k != 1: print('À REPRENDRE', nom, f, k, 'fois :', o[:150].replace('\n', '⏎')); continue
        open(T + f, 'w', encoding='utf8').write(t.replace(o, w)); n += 1
    print(nom, n, 'sur', len(L)); return n
lit = lambda p: json.load(open(p, encoding='utf8')) if os.path.exists(p) else []
# 1. the 1.8, repaired
F = V + 'Final19/'; shutil.rmtree(F, ignore_errors=True); shutil.copytree(V + 'Tout_nu', F)
applique(F, 'maisons', lit(V + 'verif/corr.json'), ('const r=BR.offer();if(r)return r;', 'function offer(yaw){', 'devant:!b.open'))
applique(F, 'bots', lit(V + 'verif2/corr.json')); CARS = "&&!a.seat_&&!a.quad)"; AVEC = CARS + ",cars.filter(c=>!c.dead&&c.kind!=='helico')"          # the doors also know the cars now
applique(F, 'à deux', [(f, o.replace(CARS, AVEC), w.replace(CARS, AVEC)) if 'PT.tick(dt,AI.actors' in o else (f, o, w) for f, o, w in lit(V + 'duo/corr.json')])
for f in glob.glob(V + 'duo/neuf/*.js'): shutil.copy(f, F); print('fichier de duo', os.path.basename(f))
# 2. names and places of the 1.9
import base19
base19.fait(F, N + 'Tout.n/')
# 3. the workshops
T = N + 'Tout.n/'
for d in sys.argv[1:] or ['armes_a', 'armes_b', 'armes_c', 'ia', 'modes', 'profil', 'menu', 'prestige', 'eclats', 'entree', 'style_socle', 'style_arsenal', 'style_pages', 'style_vie', 'style_autour']:
    for f in sorted(glob.glob(N + d + '/neuf/*')):
        if os.path.isfile(f) and not (d in ('style_arsenal', 'style_pages', 'style_vie', 'style_autour') and os.path.basename(f) in ('affiche.js', 'jouer.js', 'arsenal.js', 'pages.js') and not (d == 'style_arsenal' and os.path.basename(f) == 'arsenal.js') and not (d == 'style_pages' and os.path.basename(f) == 'pages.js')): shutil.copy(f, T + ('pages_vie.js' if d == 'style_vie' and os.path.basename(f) == 'vie.js' else os.path.basename(f)))          # the ground of the look has one owner; vie.js was already the name of another file
    L = lit(N + d + ('/corr_propre.json' if d == 'style_arsenal' else '/corr.json'))
    if d == 'modes': L = [(f, o.replace('return{V,mate,', 'return{V,releve,mate,'), w.replace('V,mate,', 'V,releve,mate,') if o == 'return{V,mate,' else w) for f, o, w in L]          # the match taken over by the one who stays
    if d == 'style_arsenal': L = [x for x in L if 'BQ.clic(d,{tab,sous}))return;' not in x[1]]          # this one is in moi/
    if d == 'style_vie': L = [(f, o, w.replace("'./vie.js'", "'./pages_vie.js'")) for f, o, w in L]
    applique(T, d, L)
applique(T, 'moi', lit(N + 'moi/corr.json'))
from concurrent.futures import ThreadPoolExecutor
def juge(f):
    r = subprocess.run(['node', '--input-type=module', '--check'], stdin=open(f), capture_output=True, text=True)
    if r.returncode: print('SYNTAXE', os.path.basename(f), r.stderr[:300])
    return r.returncode != 0
with ThreadPoolExecutor(4) as p: bad = sum(p.map(juge, sorted(glob.glob(T + '*.js'), key=os.path.getsize, reverse=True)))
shutil.rmtree(N + 'Tout', ignore_errors=True); os.rename(N + 'Tout.n', N + 'Tout'); print('fini', bad, 'fichier(s) faux')
