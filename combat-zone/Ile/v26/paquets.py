"""Bundles for the link: files that are always wanted together travel as one (GitHub: a few requests instead of thousands). A bundle is their bytes end to end, under the name of its content.
paquets(L, OUT, groupe) : L the entries of lien25.py, groupe(name, entry) -> (order, key, most bytes) or None (alone). Returns [[bundle, [file, weight, file, weight…]]…]; a file that is in a bundle and that nobody asks for alone leaves OUT/f."""
import hashlib, json, os, re
MENU = re.compile(r"police_|aff_|menu_|film_fixe"); # what only the maps wear or are built of, all of them: asked for with the first one
CARTES = re.compile(r"(plus_dedans|lieux|village|rues\d|plus_ville|plus_supermarche|plus_aire|plus_rue|plus_rue_vraie|plus_zz_\w+|plus_maison_\w+|plus_carte2|train)\.bin$|sol_(paves|bordure)\w*\.webp$|murs_traces2\.webp$|esc_\w+_lum\.webp$")
FILM = re.compile(r"film(_tel)?\.webm"); ARMES = re.compile(r"(plus_)?armes\w*\.(bin|json)$")
def ordre(L):
    """4th: 1 what the menu shows at once, 2 what its 3D needs, 0 the rest. The film comes last."""
    for x in L: x[4] = 1 if MENU.match(x[0]) else 0 if FILM.match(x[0]) else 2 if x[4] or ARMES.match(x[0]) else 0
    for x in L:
        if x[4] == 0 and x[6] == 0 and CARTES.match(x[0]): x[6] = 4
        if x[6] == 3: x[6] = 1  # the skins of the small maps: with their map, nothing of a map behind the menu
    return sorted(L, key=lambda x: (3 if FILM.match(x[0]) else {1: 0, 2: 1, 0: 2}[x[4]]))
def groupe(n, x):
    if FILM.match(n): return None
    if x[4] == 1: return 0, 'menu', 9e6
    if x[4] == 2: return 1, 'vitrine', 4e6
    if x[6] == 2: return 3, 'vallee', 7e6
    if x[6] == 4: return 4, 'cartes', 7e6
    if x[6]: return None
    return 2, 'sons' if n.endswith(('.mp3', '.glb')) else 'commun', 8e6
ENLIGNE = '/tmp/claude-0/s/676820219990/scratchpad/enligne/combat'; PLEIN = 950e6
def anciens(OUT, veut):
    """What the page that is on line now may still ask for while somebody has it open: the files of its maps (on demand), then the small ones of its phones. They stay in OUT/f for one sending; never more than PLEIN in all (GitHub Pages: 1 GB)."""
    try: l = json.load(open(ENLIGNE + '/f/liste.json'))
    except OSError: return set()
    L, P = (l['f'], l['p']) if isinstance(l, dict) else (l, []); D = {f: q[0] for q in P for f in q[1][::2]}; w = lambda f: os.path.getsize(f'{ENLIGNE}/f/{f}')
    A = [[D.get(h, h) for x in L if x[6] for h in [x[3], *x[8:9]]], [D.get(x[8], x[8]) for x in L if not x[6] and len(x) > 8]]
    n = sum(os.path.getsize(f'{OUT}.f/{f}') if os.path.exists(f'{OUT}.f/{f}') else os.path.getsize(f'{OUT}/f/{f}') for f in veut if f != 'liste.json'); r = set()
    for B in A:
        B = {f for f in B if f not in veut and f not in r}; k = sum(map(w, B))
        if n + k < PLEIN: r |= B; n += k
        else: print('anciens fichiers : pas de place pour', len(B), 'fichiers,', round(k / 1e6, 1), 'Mo')
    print('anciens fichiers gardés pour la page en ligne :', len(r), ';', round(n / 1e6), 'Mo en tout'); return r
def publie(L, P, OUT):
    """OUT/f: the bundles, and the files that somebody may ask for alone (hard links of OUT.f)."""
    en = {f for h, B, k in P for f in B[::2]}; seuls = {x[3] for x in L if x[3] not in en} | {x[8] for x in L if len(x) > 8 and x[8] not in en}
    la = set(os.listdir(OUT + '/f')); veut = seuls | {q[0] for q in P} | {'liste.json'}; vieux = anciens(OUT, veut)
    for f in la - veut - vieux: os.remove(f'{OUT}/f/{f}')
    for f in seuls - la: os.link(f'{OUT}.f/{f}', f'{OUT}/f/{f}')
    for f in vieux - la: os.link(f'{ENLIGNE}/f/{f}', f'{OUT}/f/{f}')
    c = {}
    for h, B, k in P: c.setdefault(k, []).append(sum(B[1::2]) / 1e6)
    print('paquets', {k: f'{len(v)} : {sum(v):.1f} Mo' for k, v in c.items()}, '; seuls', len(seuls))
def entete(OUT, L, P, l, js):
    """The three first things are asked for with the first line of the page: the list, the menu's bundle, the program."""
    p = OUT + '/index.html'; t = open(p, encoding='utf8').read(); H = lambda d: hashlib.sha1(d).hexdigest()[:10]
    m = [q[0] for q in P if q[2] == 'menu']; a = '<meta charset="utf-8">'; assert t.count(a) == 1
    t = t.replace(a, a + f'<link rel="preload" as="fetch" crossorigin href="f/liste.json?{H(l)}">' + ''.join(f'<link rel="preload" as="fetch" crossorigin href="f/{h}">' for h in m) + f'<link rel="preload" as="script" href="jeu.js?{H(js)}">'); open(p, 'w', encoding='utf8').write(t)
def paquets(L, OUT, groupe):
    G = {}
    for x in L:
        g = groupe(x[0], x)
        if not g: continue
        o, k, m = g; tel = (x[8], x[7]) if len(x) > 8 else (x[3], x[1]); pc = tel if len(x) > 9 else (x[3], x[1])
        # what a phone and a computer both take, then what only one of them takes
        if x[5]: V = [('p', pc)]
        elif x[0] == 'film_tel.webm': V = [('t', tel)]
        elif pc == tel: V = [('', pc)]
        else: V = [('p', pc), ('t', tel)]
        for c, b in V: G.setdefault((o, k, c), [m, []])[1].append(b)
    P, vu = [], set()
    for (o, k, c), (m, B) in sorted(G.items(), key=lambda t: t[0]):
        lot, z = [], 0
        def ferme():
            nonlocal lot, z
            if not lot: return
            if len(lot) > 1:
                d = b''.join(open(f'{OUT}.f/{f}', 'rb').read() for f, _ in lot); h = 'p' + hashlib.sha1(d).hexdigest()[:13]; p = f'{OUT}/f/{h}'
                if not os.path.exists(p): open(p, 'wb').write(d)
                P.append([h, [q for b in lot for q in b], k + c])
            lot, z = [], 0
        for b in B:
            if b in vu: continue
            if z and z + b[1] > m: ferme()
            vu.add(b); lot.append(b); z += b[1]
        ferme()
    return P
