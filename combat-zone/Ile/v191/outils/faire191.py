"""python3 faire191.py [part …] : v191/Tout = the delivered 1.9 (v191/Base) + the work of each workshop, in order. Tells what no longer fits."""
import json, os, shutil, subprocess, sys, glob
S = '/tmp/claude-0/s/676820219990/scratchpad/'; N = S + 'v191/'; T = N + 'Tout.n/'
ORDRE = ['corps', 'touche', 'amis', 'mouvement', 'pose', 'eau', 'gilet', 'combats', 'cerveaux', 'pause', 'femme', 'tenues', 'menus', 'etabli', 'classes', 'stand', 'charge']
lit = lambda p: json.load(open(p, encoding='utf8')) if os.path.exists(p) else []
shutil.rmtree(T, ignore_errors=True); shutil.copytree(N + 'Base', T); de = {}; mal = 0
def applique(nom, L):
    global mal
    n = 0
    for f, o, w in L:
        if not os.path.exists(T + f): print('SANS OBJET', nom, f); mal += 1; continue
        t = open(T + f, encoding='utf8').read(); k = t.count(o)
        if k != 1: print('À REPRENDRE', nom, f, k, 'fois :', o[:190].replace('\n', '⏎')); mal += 1; continue
        open(T + f, 'w', encoding='utf8').write(t.replace(o, w)); n += 1
    print(nom, n, 'sur', len(L))
for d in sys.argv[1:] or ORDRE:
    for f in sorted(glob.glob(N + d + '/neuf/*')):
        b = os.path.basename(f)
        if not os.path.isfile(f): continue
        if b in de: print('DEUX FOIS LE MÊME FICHIER', b, de[b], d)
        de[b] = d; shutil.copy(f, T + b)
    L = lit(N + 'moi/' + d + '.json') or lit(N + d + '/corr.json')
    if d == 'pose': L = lit(N + d + '/corr_avec_corps.json')          # what « corps » already does is left out
    if d == 'stand': L = [(f, "function press(c){if(/^Shift/.test(c))MV.course();if(c==='KeyH')", w.replace("return;if(c==='KeyH')", "return;if(/^Shift/.test(c))MV.course();if(c==='KeyH')")) if o == "function press(c){if(c==='KeyH')" else (f, o, w) for f, o, w in L]          # after « mouvement »
    if d == 'charge': L = [(f, o.replace('return{affiche,ratio:', 'affiche,ratio:'), w.replace('return{affiche,get', 'affiche,get')) if o.startswith('return{affiche,ratio:') else (f, o, w) for f, o, w in L]
    applique(d, L)          # moi/<part>.json: the same work fitted again by hand after the others
    if os.path.exists(N + 'moi/apres_' + d + '.json'): applique('après ' + d, lit(N + 'moi/apres_' + d + '.json'))
applique('moi', lit(N + 'moi/corr.json'))
q = T + 'ordre.py'          # what the menu shows is read before it: the new bodies, the bench
if os.path.exists(q): s = open(q, encoding='utf8').read(); open(q, 'w', encoding='utf8').write(s.replace('p_soldat2|p_raid)', 'p_soldat|p_raid|p_homme|p_femme|corps_|etabli)').replace('"arsenal_scene", "affiche"', '"arsenal_scene", "affiche", "corps", "montre3", "etabli", "ecussons", "classes_page", "liste", "feuilles", "halte"'))
from concurrent.futures import ThreadPoolExecutor
def juge(f):
    r = subprocess.run(['node', '--input-type=module', '--check'], stdin=open(f), capture_output=True, text=True)
    if r.returncode: print('SYNTAXE', os.path.basename(f), r.stderr[:300])
    return r.returncode != 0
with ThreadPoolExecutor(4) as p: bad = sum(p.map(juge, sorted(glob.glob(T + '*.js'), key=os.path.getsize, reverse=True)))
shutil.rmtree(N + 'Tout', ignore_errors=True); os.rename(N + 'Tout.n', N + 'Tout'); print('fini', bad, 'fichier(s) faux,', mal, 'correction(s) à reprendre')
