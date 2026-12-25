"""Big places of the valley (V2.6): what the four families share. Walls and floors with openings, steep ladders one walks, drawn letters, things of a building site. All our own design."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils")
from halles import *
from objets import *
FACE = "xXyYzZ"; OUV = []; RAIDES = []; NEUF = ("ind_bois", 14)
def quad(B, P, n, mat, t=0, fil=None, bute=False):
    """A flat face, turned so that it looks towards n."""
    P = [V3(*p) for p in P]; m = np.cross(P[1] - P[0], P[2] - P[0]); m = m if np.linalg.norm(m) > 1e-9 else np.cross(P[2] - P[0], P[-1] - P[0]); P = P if m @ V3(*n) > 0 else P[::-1]; m = N3(np.cross(P[1] - P[0], P[2] - P[0]) if len(P) < 4 or np.linalg.norm(np.cross(P[1] - P[0], P[2] - P[0])) > 1e-9 else np.cross(P[2] - P[0], P[3] - P[0])); u = N3(np.cross((0, 0, 1), m)) if abs(m[2]) < .9 else V3(1, 0, 0); v = np.cross(m, u); k = COTE.get(mat, 1)
    U = np.array([(p @ u / k, -(p @ v) / k) for p in P]); U = U[:, ::-1] if fil else U; B.tri(mat, np.array(P), m, U, t); bute and B.bute(P)
def prisme(B, S_, y0, y1, mat, t=0, r=SOL, bute=True, bouts=True):
    """A section [(x, z)] turning left (seen from -y), drawn from y0 to y1 of the frame r (convex)."""
    n = len(S_); c = V3(sum(q[0] for q in S_) / n, 0, sum(q[1] for q in S_) / n); p = lambda q, y: r.p(q[0], y, q[1])
    for i in range(n): a, b = S_[i], S_[(i + 1) % n]; e = r.x * (b[1] - a[1]) - r.z * (b[0] - a[0]); quad(B, [p(a, y0), p(b, y0), p(b, y1), p(a, y1)], e, mat, t, bute=bute)
    if bouts: quad(B, [p(q, y0) for q in S_], -r.y, mat, t, bute=bute); quad(B, [p(q, y1) for q in S_], r.y, mat, t, bute=bute)
def repere(p0, p1): d = N3(V3(p1[0] - p0[0], p1[1] - p0[1], 0)); return R((p0[0], p0[1], 0), d, (0, 0, 1)), math.hypot(p1[0] - p0[0], p1[1] - p0[1])
def mur(B, p0, p1, z0, z1, ep=.2, me=BE, mi=None, te=0, ti=0, trous=(), prof="plat", bouts="", sommet=False, bute=True, mt=None, fen=None):
    """A wall from p0 to p1, its outside on the right hand. trous: openings (a0, a1, z0, z1). fen: colour of the frames of windows put in the openings that have a sill."""
    r, L = repere(p0, p1); mi = mi or me; mt = mt or me; T = sorted(trous)
    if B.loin:
        B.nappe(r, 0, L, z0, z1, me, te); B.nappe(r, 0, L, z0, z1, mi, ti, dz=-ep, envers=True); [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T if (q[1] - q[0]) * (q[3] - q[2]) > 1.6]
    else:
        B.nappe(r, 0, L, z0, z1, me, te, prof, T, rangs=(z0, z0 + 1.2)); B.nappe(r, 0, L, z0, z1, mi, ti, "plat", T, rangs=(z0, z0 + 1.2), dz=-ep, envers=True, pas=1.6); [B.tableau(r, *q, ep, mt, te, q[2] > z0 + .04) for q in T]
        if fen is not None: [(B.fenetre(r, *q, max(2, round((q[1] - q[0]) / .7)), 1 if q[3] - q[2] < 1.1 else 2, t=fen, prof=ep * .5, casse=.05, appui=None, ep=.06), bute and B.bloc(r, *q, -ep * .5 - .02, -ep * .5 + .02, "zZ")) for q in T if q[2] > z0 + .3]
    OUV.extend((round(q[1] - q[0], 2), round(q[3] - q[2], 2)) for q in T if q[2] <= z0 + .04)
    f = bouts + ("Y" if sommet else "")
    if f: B.boite(r, 0, L, z0, z1, -ep, 0, me, f, te)
    if bute:
        x = 0.
        for q in T:
            if q[0] > x + .01: B.bloc(r, x, q[0], z0, z1, -ep, 0)
            if q[2] > z0 + .04: B.bloc(r, q[0], q[1], z0, q[2], -ep, 0, "YzZ")
            if q[3] < z1 - .02: B.bloc(r, q[0], q[1], q[3], z1, -ep, 0, "yzZ")
            x = q[1]
        if x < L - .01: B.bloc(r, x, L, z0, z1, -ep, 0)
    return r
def plancher(B, x0, x1, y0, y1, z, ep=.2, m=DA, t=0, mb=None, tb=0, trous=(), bords="xXyY", bute=True, pas=1.6):
    """A floor of any thickness, its top at z, with rectangular holes (x0, x1, y0, y1)."""
    r = R((0, 0, z), (1, 0, 0), (0, 1, 0)); mb = mb or m; T = [q for q in trous]
    B.nappe(r, x0, x1, y0, y1, m, t, "plat", T, rangs=tuple(np.linspace(y0, y1, max(2, round((y1 - y0) / 2.2) + 1))) if B.pres else (y0,), pas=pas)
    if ep > .01: B.nappe(r, x0, x1, y0, y1, mb, tb, "plat", T, rangs=(y0,), pas=3., dz=-ep, envers=True); B.boite(SOL, x0, x1, y0, y1, z - ep, z, mb, bords, tb)
    for a, b, c, d in T:
        if ep > .01: [quad(B, [(*p, z - ep), (*q, z - ep), (*q, z), (*p, z)], n, mb, tb, bute=bute) for p, q, n in (((a, c), (b, c), (0, 1, 0)), ((a, d), (b, d), (0, -1, 0)), ((a, c), (a, d), (1, 0, 0)), ((b, c), (b, d), (-1, 0, 0)))]
    if bute:
        Y = sorted({y0, y1, *[min(max(v, y0), y1) for q in T for v in q[2:]]})
        for c, d in zip(Y[:-1], Y[1:]):
            x = x0
            for q in sorted([q for q in T if q[2] < (c + d) / 2 < q[3]]) + [(x1, x1, 0, 0)]:
                if q[0] > x + .01: B.bute([(x, c, z), (q[0], c, z), (q[0], d, z), (x, d, z)]); B.bute([(x, d, z - max(ep, .05)), (q[0], d, z - max(ep, .05)), (q[0], c, z - max(ep, .05)), (x, c, z - max(ep, .05))])
                x = max(x, q[1])
        if bords: B.bloc(SOL, x0, x1, y0, y1, z - max(ep, .05), z, bords)
def raide(B, p0, d, H, w=1.15, t=JAUNE, pente=53., gardes=(1, 1), dessous=True, ts=GRIS):
    """A ship's ladder: steep, but one walks it. p0: middle of the foot. Gives back the length on the ground."""
    L = H / math.tan(math.radians(pente)); RAIDES.append((pente, w)); B.escalier(p0, d, L, H, w, t, ts, marche=.24, gardes=gardes, dessous=dessous); return L
def echelle(B, p, a, H, t=JAUNE, crin=True, crosse=.95, w=.5):
    """An upright ladder with its hoops, seen (its place is also given in the sheet of the piece). a: the way one looks when climbing."""
    if B.loin: return
    g = math.radians(a); f = V3(math.cos(g), math.sin(g), 0); s_ = V3(-f[1], f[0], 0); p = V3(*p); [B.tube([p + s_ * e * w / 2, p + s_ * e * w / 2 + V3(0, 0, H + crosse)], .025, PE, 6, t) for e in (-1, 1)]
    if B.pres:
        [B.tube([p + s_ * -w / 2 + V3(0, 0, z), p + s_ * w / 2 + V3(0, 0, z)], .014, PE, 4, t) for z in np.arange(.25, H + .02, .30)]
        if crin and H > 3: [B.tube([p + V3(0, 0, z) - f * (.36 + math.cos(k) * .36) + s_ * math.sin(k) * .36 for k in np.linspace(-2.6, 2.6, 7)], .014, PE, 4, t) for z in np.arange(2.3, H + .9, .8)]
# ---------- drawn letters ----------
FONTE = {k: [[(int(c[0]), int(c[1])) for c in l.split()] for l in v.split("|")] for k, v in dict(A="00 26 40|12 32", B="00 06 36 45 44 33 03|33 42 41 30 00", C="45 36 16 05 01 10 30 41", D="00 06 26 44 42 20 00", E="46 06 00 40|03 33", F="46 06 00|03 33", G="45 36 16 05 01 10 30 41 43 23", H="00 06|40 46|03 43", I="10 16", J="46 41 30 10 01", K="00 06|46 03 40", L="06 00 40", M="00 06 23 46 40", N="00 06 40 46", O="10 01 05 16 36 45 41 30 10", P="00 06 36 45 44 33 03", Q="10 01 05 16 36 45 41 30 10|22 40", R="00 06 36 45 44 33 03|23 40", S="45 36 16 05 04 13 33 42 41 30 10 01", T="06 46|26 20", U="06 01 10 30 41 46", V="06 20 46", W="06 10 23 30 46", X="00 46|06 40", Y="06 23 46|23 20", Z="06 46 00 40").items()}
FONTE.update({k: [[(int(c[0]), int(c[1])) for c in l.split()] for l in v.split("|")] for k, v in {"0": "10 01 05 16 36 45 41 30 10", "1": "15 26 20|10 30", "2": "05 16 36 45 44 00 40", "3": "05 16 36 45 44 33 42 41 30 10 01|13 33", "4": "30 36 02 42", "5": "46 06 03 33 42 41 30 10 01", "6": "45 36 16 05 01 10 30 41 42 33 03", "7": "06 46 10", "8": "13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33", "9": "01 10 30 41 45 36 16 05 04 13 43", "-": "13 33", "É": "46 06 00 40|03 33|27 38", "È": "46 06 00 40|03 33|18 27", "'": "16 15", ".": "10 11", "/": "00 46"}.items()})
def larg(s): return sum(2.4 if c in "I'." else 3. if c == " " else 5.2 for c in s) - 1.2
def texte(B, r, s, x, y, h, t=CREME, dz=.012, mat=PE, gras=.95):
    """Words drawn with strokes, middle at x, foot at y, letters h high."""
    if B.loin or B.moyen and h < .45: return
    k = h / 6; u = x - larg(s) * k / 2
    for c in s:
        for l in FONTE.get(c, []):
            for a, b in zip(l[:-1], l[1:]):
                p, q = V3(*a), V3(*b); e = N3(q - p) * gras / 2; n = V3(-e[1], e[0]); B.face(r, [(u + v[0] * k, y + v[1] * k, dz) for v in (p - e * .6 - n, q + e * .6 - n, q + e * .6 + n, p - e * .6 + n)], mat, t)
        u += (2.4 if c in "I'." else 3. if c == " " else 5.2) * k
def ecriteau(B, r, L, x, y, w, h, t=BLEU, tt=CREME, ht=None, ep=.04):
    """A board with one or several lines of drawn letters; x, y: its middle."""
    B.boite(r, x - w / 2, x + w / 2, y - h / 2, y + h / 2, 0, ep, PE, FACE, t); B.loin or [B.boite(r, *q, ep, ep + .008, PE, "xXyYZ", tt) for q in ((x - w / 2 + .03, x + w / 2 - .03, y + h / 2 - .06, y + h / 2 - .035), (x - w / 2 + .03, x + w / 2 - .03, y - h / 2 + .035, y - h / 2 + .06))]
    n = len(L); H = ht or min((h - .16) / (n * 1.45), min((w - .16) * 6 / larg(s) for s in L)); [texte(B, r, s, x, y + (n / 2 - i - .5) * H * 1.45 - H / 2, H, tt, ep + .008) for i, s in enumerate(L)]
# ---------- things of a building site ----------
def cone(B, x, y, z=0.):
    if B.loin or B.moyen: return
    B.boite(SOL, x - .17, x + .17, y - .17, y + .17, z, z + .03, PE, "xXyYZ", ORANGE); B.tour((x, y, z + .03), [(.13, 0), (.09, .22)], PE, 9, ORANGE); B.tour((x, y, z + .25), [(.09, 0), (.062, .16)], PE, 9, CREME); B.tour((x, y, z + .41), [(.062, 0), (.03, .22), (0, .22)], PE, 9, ORANGE)
def tas(B, x, y, r=1.6, h=.9, mat="ind_enduit", t=OCRE, z=0., bute=True):
    """A heap (sand, gravel), one can walk over it."""
    q = B.loc((x, y, 0)); n = 16 if B.pres else 8 if B.moyen else 6; A = [2 * math.pi * i / n for i in range(n)]; K = [q.uniform(.88, 1.1) for _ in range(16)]; prof = [(1., -.05), (.80, .22), (.52, .62), (.24, .92)] if B.pres else [(1., -.05), (.5, .62)]; P = [[(x + math.cos(a) * r * f * K[i * 16 // n], y + math.sin(a) * r * f * K[i * 16 // n], z + h * g * (1 + .05 * (K[(i * 16 // n + k * 3) % 16] - 1) * 6)) for i, a in enumerate(A)] for k, (f, g) in enumerate(prof)]; top = V3(x, y, z + h); V = [V3(*p) for l in P for p in l] + [top]; X = [c for k in range(len(P) - 1) for i in range(n) for j in [(i + 1) % n] for c in ((k * n + i, k * n + j, (k + 1) * n + j), (k * n + i, (k + 1) * n + j, (k + 1) * n + i))] + [((len(P) - 1) * n + i, (len(P) - 1) * n + (i + 1) % n, len(V) - 1) for i in range(n)]
    V = np.array(V); N = np.array([N3(V3((p[0] - x), (p[1] - y), r * r / h * .55)) for p in V]); B.tri(mat, V, N, V[:, :2] / COTE.get(mat, 1), t, X)
    if bute:
        c = lambda i, f, g: (x + math.cos(i * math.pi / 4) * r * f * K[(i * 2) % 16], y + math.sin(i * math.pi / 4) * r * f * K[(i * 2) % 16], z + h * g)
        for i in range(8): B.bute([c(i, .98, -.03), c(i + 1, .98, -.03), c(i + 1, .52, .62), c(i, .52, .62)]); B.bute([c(i, .52, .62), c(i + 1, .52, .62), (x, y, z + h)])
@M
def parpaings(B, x, y, z=0., a=0, nx=3, ny=2, nz=4, t=0, mat=BU):
    """Building blocks on a pallet."""
    if B.loin: return
    r = sols(x, y, z, a); w, d, h = .40, .40, .20; palette(B, x, y, z, a, nx * w + .04, ny * d + .04, simple=True); W, D = nx * w, ny * d; q = B.loc((x, y, z)); 
    if B.moyen: B.boite(r, -W / 2, W / 2, -D / 2, D / 2, .144, .144 + nz * h, mat, "xXyYZ", t)
    else: [B.boite(r, -W / 2 + i * w + .006, -W / 2 + (i + 1) * w - .006, -D / 2 + j * d + .006, -D / 2 + (j + 1) * d - .006, .144 + k * h, .144 + (k + 1) * h - .008, mat, ("x" if i == 0 else "") + ("X" if i == nx - 1 else "") + ("y" if j == 0 else "") + ("Y" if j == ny - 1 else "") + ("Z" if k == nz - 1 else ""), t) for i in range(nx) for j in range(ny) for k in range(nz) if k < nz - 1 or (i + j) % 3 or q.random() < .6]
    B.bloc(r, -W / 2, W / 2, -D / 2, D / 2, 0, .144 + nz * h - .02, "xXyYZ")
@M
def briques(B, x, y, z=0., a=0, h=.95):
    if B.loin: return
    r = sols(x, y, z, a); palette(B, x, y, z, a, 1.1, .9, simple=True); B.boite(r, -.5, .5, -.4, .4, .144, .144 + h, BR, "xXyYZ"); [B.boite(r, *q, .144, .15 + h, PE, "xXyYZ", BLEU) for q in ((-.27, -.24, -.405, .405), (.24, .27, -.405, .405))] if B.pres else None; B.bloc(r, -.5, .5, -.4, .4, 0, .144 + h, "xXyYZ")
@M
def betonniere(B, x, y, z=0., a=0, t=ORANGE):
    """A site mixer: frame on two wheels, tilted drum, handwheel, motor."""
    if B.loin: return
    r = sols(x, y, z, a); d = N3(r.x * .72 + V3(0, 0, .69)); c = r.p(0, 0, .95); B.tube([c - d * .46, c - d * .34, c - d * .05, c + d * .14, c + d * .52, c + d * .54, c + d * .50], [.16, .36, .44, .44, .24, .26, .20], PE, 14, t); B.tube([c - d * .02, c + d * .03], [.47, .47], FE, 14); B.tube([c + d * .49, c + d * .10], [.22, .40], PE, 12, GRIS) if B.pres else None
    for s_ in (-1, 1): B.barre(r.p(-.45, s_ * .46, .05), r.p(0, s_ * .50, .95), r.x, .06, .06, PE, t); B.barre(r.p(.45, s_ * .46, .02), r.p(0, s_ * .50, .95), r.x, .06, .06, PE, t); B.tube([r.p(-.45, s_ * .52, .20), r.p(-.45, s_ * .60, .20)], .20, TI, 12, GRIS, bouts=True)
    B.barre(r.p(-.45, -.5, .2), r.p(-.45, .5, .2), (0, 0, 1), .05, .05, PE, t); B.barre(r.p(.45, -.5, .05), r.p(.45, .5, .05), (0, 0, 1), .05, .05, PE, t); B.boite(r, -.62, -.2, -.72, -.5, .55, .95, PE, "xXyYzZ", BLEU); K = np.linspace(0, 6.283, 13); B.pres and (B.tube([r.p(math.cos(k) * .26, .62, .95 + math.sin(k) * .26) for k in K], .018, PE, 5, ROUGE), [B.tube([r.p(0, .62, .95), r.p(math.cos(k) * .26, .62, .95 + math.sin(k) * .26)], .012, PE, 4, ROUGE) for k in (0, 2.1, 4.2)])
    B.bloc(r, -.5, .5, -.62, .62, 0, 1.35, "xXyYZ")
@M
def pile_planches(B, x, y, a=0, L=3.2, n=6, m=5, z=0.):
    """Boards stacked on bearers."""
    if B.loin: return
    r = sols(x, y, z, a); w = .21; W = n * w; q = B.loc((x, y, z)); [B.boite(r, u - .05, u + .05, -W / 2, W / 2, 0, .10, PO, "xXyY") for u in (-L * .38, 0, L * .38)]
    if B.moyen: B.boite(r, -L / 2, L / 2, -W / 2, W / 2, .10, .10 + m * .065, PL, "xXyYZ", fil="x")
    else: [B.boite(r, -L / 2 + e, L / 2 + e, -W / 2 + i * w + .006, -W / 2 + (i + 1) * w - .006, .10 + k * .065, .10 + k * .065 + .055, NEUF[0], "xX" + ("y" if i == 0 else "") + ("Y" if i == n - 1 else "") + ("Z" if k == m - 1 else ""), NEUF[1]) for k in range(m) for i in range(n) for e in [q.uniform(-.07, .07)]]
    B.bloc(r, -L / 2, L / 2, -W / 2, W / 2, 0, .10 + m * .065, "xXyYZ")
@M
def brouette(B, x, y, z=0., a=0, t=VERT):
    if not B.pres: return
    r = sols(x, y, z, a); q = lambda u, v, w: r.p(u, v, w); [quad(B, P, n, PE, t) for P, n in (([q(-.35, -.22, .3), q(.25, -.22, .3), q(.25, .22, .3), q(-.35, .22, .3)], (0, 0, 1)), ([q(-.35, -.22, .3), q(.25, -.22, .3), q(.5, -.33, .62), q(-.45, -.33, .58)], -r.y), ([q(-.35, .22, .3), q(.25, .22, .3), q(.5, .33, .62), q(-.45, .33, .58)], r.y), ([q(.25, -.22, .3), q(.25, .22, .3), q(.5, .33, .62), q(.5, -.33, .62)], r.x), ([q(-.35, -.22, .3), q(-.35, .22, .3), q(-.45, .33, .58), q(-.45, -.33, .58)], -r.x), ([q(-.36, -.24, .46), q(.36, -.24, .46), q(.36, .24, .46), q(-.36, .24, .46)], (0, 0, 1)))]
    B.tube([q(.52, -.05, .18), q(.52, .05, .18)], .18, TI, 12, GRIS, bouts=True); [(B.tube([q(.52, s_ * .08, .18), q(-.2, s_ * .24, .28), q(-1.0, s_ * .30, .52)], .018, PO, 5), B.tube([q(-.3, s_ * .22, .28), q(-.38, s_ * .22, 0)], .015, FE, 5)) for s_ in (-1, 1)]
def benne(B, x, y, z=0., a=0, t=JAUNE, L=3.4, W=1.75, H=1.25, plein=True):
    """A skip with sloping ends, half full."""
    r = sols(x, y, z, a); p = lambda u, v, w: r.p(u, v, w); e = .55
    for s_ in (-1, 1): quad(B, [p(-L / 2 + e, s_ * W / 2, .12), p(L / 2 - e, s_ * W / 2, .12), p(L / 2, s_ * W / 2, H), p(-L / 2, s_ * W / 2, H)], r.y * s_, PE, t); quad(B, [p(-L / 2 + e, s_ * (W / 2 - .05), .14), p(L / 2 - e, s_ * (W / 2 - .05), .14), p(L / 2, s_ * (W / 2 - .05), H), p(-L / 2, s_ * (W / 2 - .05), H)], r.y * -s_, PE, t); quad(B, [p(s_ * (L / 2 - e), -W / 2, .12), p(s_ * (L / 2 - e), W / 2, .12), p(s_ * L / 2, W / 2, H), p(s_ * L / 2, -W / 2, H)], r.x * s_, PE, t); B.loin or (quad(B, [p(s_ * (L / 2 - e - .05), -W / 2, .14), p(s_ * (L / 2 - e - .05), W / 2, .14), p(s_ * (L / 2 - .05), W / 2, H), p(s_ * (L / 2 - .05), -W / 2, H)], r.x * -s_, PE, t), B.barre(p(-L / 2, s_ * W / 2, H), p(L / 2, s_ * W / 2, H), (0, 0, 1), .09, .07, PE, t), B.barre(p(s_ * L / 2, -W / 2, H), p(s_ * L / 2, W / 2, H), (0, 0, 1), .07, .07, PE, t))
    B.pres and [B.barre(p(u, s_ * (W / 2 + .025), .14), p(u, s_ * (W / 2 + .025), H - .04), r.y, .07, .05, PE, t, False) for u in (-.9, -.3, .3, .9) for s_ in (-1, 1)]; B.pres and [B.tube([p(u, s_ * W / 2, .55), p(u, s_ * (W / 2 + .14), .55)], .045, FE, 7, bouts=True) for u in (-.6, .6) for s_ in (-1, 1)]
    if plein: B.loin or quad(B, [p(-L / 2 + .25, -W / 2, H * .62), p(L / 2 - .25, -W / 2, H * .62), p(L / 2 - .25, W / 2, H * .66), p(-L / 2 + .25, W / 2, H * .66)], (0, 0, 1), BU); q = B.loc(r.o); B.pres and [B.boite(r.a(q.uniform(-L / 2 + .6, L / 2 - .6), q.uniform(-W / 2 + .3, W / 2 - .3), H * .66).rz(q.uniform(0, 3)).rx(q.uniform(-.5, .5)), -.45 * k, .45 * k, -.07, .07, -.05, .06, m, FACE) for k, m in ((1, PL), (1.1, PL), (.5, BR), (.35, BR), (.4, BE), (.3, BR))]
    B.bloc(r, -L / 2 + .1, L / 2 - .1, -W / 2, W / 2, 0, H * .97, "xXyYZ")
def cloture(B, P, t=GRIS, H=2.0, bache=(), pas=3.4, mat=GR):
    """Site fence: frames filled with mesh standing in concrete feet. bache: numbers of the panels that carry a coloured sheet {number: colour}."""
    bache = dict(bache); k = 0
    for a, b in zip(P[:-1], P[1:]):
        r, L = repere(a, b); n = max(1, round(L / pas)); B.bloc(r, 0, L, 0, H, -.03, .03, "zZxX")
        for i in range(n):
            u0, u1 = L * i / n + .03, L * (i + 1) / n - .03
            if B.loin: k += 1; continue
            [B.tube([r.p(u, .0, 0), r.p(u, H, 0)], .021, PE, 5, t) for u in (u0, u1)]; [B.tube([r.p(u0, v, 0), r.p(u1, v, 0)], .018, PE, 4, t) for v in ((.15, H - .01) if B.moyen else (.15, 1.1, H - .01))]; f = [(u0, .15), (u1, .15), (u1, H), (u0, H)]; q = bache.get(k)
            if q is not None: g = [(u0 + .05, .35), (u1 - .05, .35), (u1 - .05, H - .1), (u0 + .05, H - .1)]; B.face(r.a(0, 0, .03), g, TI, q); B.face(r.a(0, 0, -.03), g[::-1], TI, q)
            B.face(r, f, mat); B.pres and [B.boite(r, u - .11, u + .11, 0, .13, -.33, .33, BE, "xXyYzZ") for u in ((u0, u1) if i == 0 else (u1,))]; k += 1
def toilettes(B, x, y, z=0., a=0, t=BLEU):
    if B.loin: B.boite(sols(x, y, z, a), -.55, .55, -.55, .55, 0, 2.3, PE, "xXyYZ", t); return
    r = sols(x, y, z, a); B.boite(r, -.55, .55, -.55, .55, .08, 2.15, PE, "xXyY", t); B.boite(r, -.6, .6, -.6, .6, 0, .08, PE, "xXyYZ", GRIS); B.boite(r, -.59, .59, -.59, .59, 2.12, 2.24, PE, FACE, CREME); f = R(r.p(0, -.55, 0), r.x, (0, 0, 1)); B.boite(f, -.4, .4, .14, 2.05, 0, .025, PE, "xXyYZ", CIEL); B.pres and (B.boite(f, .26, .33, 1.0, 1.12, .025, .06, FE, "xXyYZ"), [B.boite(f, -.25, .25, 1.75 + i * .07, 1.78 + i * .07, .025, .035, PE, "xXyYZ", GRIS) for i in range(3)], texte(B, f, "LIBRE", 0, 1.3, .10, CREME, .028)); B.bloc(r, -.57, .57, -.57, .57, 0, 2.2)
def rebars(B, x, y, z, h=.8, n=4, e=.12):
    if B.pres: [B.tube([(x + i * e, y + j * e, z), (x + i * e * .96, y + j * e * .96, z + h + .06 * (i + j))], .011, FE, 4, OCRE) for i in (-1, 1) for j in (-1, 1)]; B.boite(SOL, x - e - .015, x + e + .015, y - e - .015, y + e + .015, z + h * .55, z + h * .55 + .015, FE, "xXyY")
def etai(B, x, y, z0, z1, t=ROUGE):
    """A steel prop."""
    if B.loin: return
    m = z0 + (z1 - z0) * .55; B.tube([(x, y, z0), (x, y, m)], .036, PE, 6, t); B.tube([(x, y, m), (x, y, z1)], .026, FE, 6); B.pres and (B.boite(SOL, x - .07, x + .07, y - .07, y + .07, z0, z0 + .01, FE, "xXyYZ"), B.boite(SOL, x - .07, x + .07, y - .07, y + .07, z1 - .01, z1, FE, "xXyYz"), B.tube([(x - .09, y, m), (x + .09, y, m)], .012, FE, 4)); B.bloc(SOL, x - .035, x + .035, y - .035, y + .035, z0, z1, "xXyY")
def echaf(B, x0, x1, y0, y1, niv, haut, t=GRIS, axe="x", dehors=1, trous={}, z0=0., pas=2.4, tl=ORANGE, ouvre={}, bache={}):
    """Scaffold: standards, ledgers, braces, decks of planks at the heights niv. dehors: +1 / -1, the side (y or x) that looks outside and carries the rails. ouvre: {level: [(a0, a1)]} gaps in the outside rail. trous: {level: rectangles left open}."""
    L0, L1 = (x0, x1) if axe == "x" else (y0, y1); n = max(1, round((L1 - L0) / pas)); pt = lambda u, v, z: (u, v, z) if axe == "x" else (v, u, z); V = (y0, y1) if axe == "x" else (x0, x1); ve = V[1] if dehors > 0 else V[0]; U = [L0 + (L1 - L0) * i / n for i in range(n + 1)]
    for u in U:
        for v in V:
            if B.loin: B.barre(pt(u, v, z0), pt(u, v, haut), (1, 0, 0), .06, .06, PE, t, False); continue
            B.tube([pt(u, v, z0), pt(u, v, haut)], .028, PE, 6, t); B.pres and B.boite(SOL, *[c for q in zip(pt(u, v, 0)[:2]) for c in (q[0] - .10, q[0] + .10)], z0, z0 + .03, PL, "xXyYZ"); q = pt(u, v, 0); B.bloc(SOL, q[0] - .035, q[0] + .035, q[1] - .035, q[1] + .035, z0, haut, "xXyY")
        if not B.loin: [B.tube([pt(u, V[0], z), pt(u, V[1], z)], .022, PE, 5, t) for z in [q - .09 for q in niv]]
    for z in niv:
        T = trous.get(z, []); a = (x0, x1, y0, y1); plancher(B, *a, z, .05, PL, 0, trous=T, bords="xXyY")
        if B.pres:
            w = (V[1] - V[0]); m = max(2, round(w / .32)); [B.boite(SOL, *((x0, x1, y0 + w * i / m - .006, y0 + w * i / m + .006) if axe == "x" else (x0 + w * i / m - .006, x0 + w * i / m + .006, y0, y1)), z, z + .003, PO, "Z") for i in range(1, m)] if not T else None
        if not B.loin: [B.tube([pt(L0, v, z - .09), pt(L1, v, z - .09)], .022, PE, 5, t) for v in V]
        G = sorted(ouvre.get(z, [])); s_ = L0
        for q in G + [(L1, L1)]:
            if q[0] > s_ + .1: B.garde([pt(s_, ve, z), pt(q[0], ve, z)], 1.0, tl, pas=2.4)
            s_ = max(s_, q[1])
    if B.pres: [B.tube([pt(U[i], ve, z0 + .2), pt(U[i + 1], ve, niv[0] - .1)], .02, PE, 5, t) for i in range(0, n, 2)]
    for (i, za, zb), c in bache.items():
        if not B.loin: v = ve + dehors * .05; P_ = [pt(U[i] + .05, v, za), pt(U[i + 1] - .05, v, za), pt(U[i + 1] - .05, v, zb), pt(U[i] + .05, v, zb)]; e = pt(0, dehors, 0); quad(B, P_, e, TI, c); quad(B, [[k - m * .02 for k, m in zip(p, e)] for p in P_], [-k for k in e], TI, c); B.bute(P_); B.bute(P_[::-1])
def abri(B, x, y, z=0., a=0, L=5.0, W=2.4, t=CREME, tc=ORANGE, nom=None, H=2.45, meuble=True):
    """A site hut one can enter: door in the long side, windows on three sides, desk, plans, lockers. a: 0 or 90 degrees steps."""
    r = sols(x, y, z, a); c = lambda u, v: tuple(r.p(u, v)[:2]); C = [c(-L / 2, -W / 2), c(L / 2, -W / 2), c(L / 2, W / 2), c(-L / 2, W / 2)]; f = z + .18; h = f + H; B.boite(r, -L / 2, L / 2, -W / 2, W / 2, -.5, .18, PE, "xXyYZ", tc); B.bloc(r, -L / 2, L / 2, -W / 2, W / 2, -.5, .18, "xXyYZ")
    T = [[(L / 2 - .55, L / 2 + .55, f, f + 2.05), (.5, L / 2 - 1.1, f + .95, f + 1.85)], [], [(.9, L - 1.4, f + .95, f + 1.85)], [(.7, W - .7, f + 1.0, f + 1.8)]]
    for i in range(4): g = mur(B, C[i], C[(i + 1) % 4], f, h, .07, PE, PE, t, CREME, T[i], fen=tc, mt=PE); l = math.dist(C[i], C[(i + 1) % 4]); B.loin or [B.boite(g, *q, -.02, .03, PE, "xXyYZ", tc) for q in ((0, l, h - .16, h), (0, .10, f, h), (l - .10, l, f, h))]; i == 0 and not B.loin and (B.porte(g, *T[0][0], tc, 105, 1), nom and ecriteau(B, g, [nom], L - 1.25, h - .42, 2.0, .34, BLEU, ep=.045)); i == 0 and B.pres and B.signe(g, "casque", L - .75, L - .25, f + 1.2, f + 1.7, .012)
    B.boite(r, -L / 2 - .08, L / 2 + .08, -W / 2 - .08, W / 2 + .08, .18 + H, .28 + H, PE, FACE, GRIS); B.bloc(r, -L / 2 - .08, L / 2 + .08, -W / 2 - .08, W / 2 + .08, .18 + H, .28 + H); q = [r.p(-L / 2, -W / 2), r.p(L / 2, W / 2)]; B.dedans.append((min(q[0][0], q[1][0]), min(q[0][1], q[1][1]), max(q[0][0], q[1][0]), max(q[0][1], q[1][1]), f - .02, h)); p = r.p(0, 0, .18 + H - .25); B.lampes.append((*p, (1.3, 1.0, .65), 6., False)); B.pres and B.tour(p + V3(0, 0, .22), [(0, -.09), (.13, -.07), (.16, 0)], LA_, 10)
    if meuble and not B.loin: p = r.p(L / 2 - .95, W / 2 - .48); table(B, p[0], p[1], f, a, 1.5, .7); p = r.p(L / 2 - 1.0, W / 2 - 1.15); chaise(B, p[0], p[1], f, a + 180); p = r.p(-L / 2 + .75, W / 2 - .35); casiers(B, p[0], p[1], f, a, 3, tc); B.pres and B.signe(R(r.p(0, W / 2 - .075, 0), r.x, (0, 0, 1)), "tableau", -L / 2 + 1.45, -L / 2 + 2.2, f + 1.1, f + 1.5, .004)
# ---------- rooms ----------
def quatre(B, x0, x1, y0, y1, z0, z1, T={}, **k):
    """Four walls. T: openings by side (s, e, n, w) with their true x or y: (a, b, z0, z1)."""
    k.setdefault("ep", .10); c = lambda q, f: (min(f(q[0]), f(q[1])), max(f(q[0]), f(q[1])), q[2], q[3]); g = {}
    for s_, p, q, f in (("s", (x0, y0), (x1, y0), lambda v: v - x0), ("e", (x1, y0), (x1, y1), lambda v: v - y0), ("n", (x1, y1), (x0, y1), lambda v: x1 - v), ("w", (x0, y1), (x0, y0), lambda v: y1 - v)):
        if s_ in k.get("sauf", ""): continue
        t = [c(o, f) for o in T.get(s_, [])]; g[s_] = (mur(B, p, q, z0, z1, trous=t, **{a: b for a, b in k.items() if a not in ("sauf", "cadre")}), t)
        if k.get("cadre") is not None and not B.loin: [B.cadre(g[s_][0], *o, .06, .03, PE, k["cadre"], bas=o[2] > z0 + .1) for o in t]
    return g
def cloison(B, axe, v, a0, a1, z0, z1, portes=(), ep=.08, m="ind_enduit", t=CREME, tc=GRIS, H=2.05, **k):
    """A partition on the line x = v (axe 'x') or y = v (axe 'y'), its doorways given by their middle or (a, b)."""
    if B.loin: return
    P = [((q - .55, q + .55) if not isinstance(q, tuple) else q[:2]) for q in portes]; T = [(p[0] - a0, p[1] - a0, z0, z0 + H) for p in P]; r = mur(B, *(((v, a0), (v, a1)) if axe == "x" else ((a0, v), (a1, v))), z0, z1, ep, m, m, t, t, T, mt=PE, **k); B.pres and [(B.cadre(r, *q, .05, .02, PE, tc), B.cadre(R(r.p(0, 0, -ep), -r.x, r.y), -q[1], -q[0], q[2], q[3], .05, .02, PE, tc)) for q in T]
def globe(B, x, y, z, col=(1.4, 1.08, .70), port=7., t=GRIS): B.lampes.append((x, y, z - .28, col, port, False)); B.pres and (B.tour((x, y, z), [(0, -.10), (.12, -.08), (.15, -.01)], LA_, 9), B.tour((x, y, z), [(.17, -.02), (.17, 0)], PE, 9, t))
def coffre(B, x, y, z=0., a=0, t=ROUGE, L=6.06, ouv=3, k="c_fret", W=2.44, H=2.59):
    """A container of ribbed sheet one walks through. ouv: 1 end -x open, 2 end +x, 3 both, 0 closed."""
    r = sols(x, y, z, a); c = lambda u, v: tuple(r.p(u, v)[:2]); w = W / 2; l = L / 2
    if not ouv: B.boite(r, -l, l, -w, w, 0, H, PE, "xXyYZ", t); B.bloc(r, -l, l, -w, w, 0, H, "xXyYZ")
    for p, q, o in ((c(-l, -w), c(l, -w), 0), (c(l, w), c(-l, w), 0)) + (((c(l, -w), c(l, w), 2),) if not ouv & 2 else ()) + (((c(-l, w), c(-l, -w), 1),) if not ouv & 1 else ()):
        if ouv or B.loin: g = mur(B, p, q, z, z + H, .05, TO, TO, t, t, prof="tole") if ouv else None
        else: g, n = repere(p, q); B.nappe(g, .1, n - .1, z + .12, z + H - .12, TO, t, "tole", dz=.0, amp=.02, rangs=(z,))
        if g is not None and not B.loin and o == 0: n = L; [B.boite(g, *q_, -.058, .035, PE, FACE, t) for q_ in ((.01, n - .01, z, z + .14), (.01, n - .01, z + H - .12, z + H), (-.006, .12, z, z + H), (n - .12, n + .006, z, z + H))]; B.signe(g, k, .8, L - .8, z + H - .75, z + H - .75 + (L - 1.6) * 96 / (960 if k == "c_lignes" else 600), .045)
    if ouv: B.boite(r, -l, l, -w, w, H, H + .05, PE, FACE, t); B.bloc(r, -l, l, -w, w, H, H + .05); B.boite(r, -l, l, -w, w, .0, .06, PL, "xXyYZ", fil="x"); B.bute([r.p(-l, -w, .06), r.p(l, -w, .06), r.p(l, w, .06), r.p(-l, w, .06)]); B.loin or [quad(B, [r.p(s_ * l, w * v, .06), r.p(s_ * (l + .10 + abs(v - 1) * .0), w * v + v * 1.15, .06), r.p(s_ * (l + .10), w * v + v * 1.15, H), r.p(s_ * l, w * v, H)], n, PE, t) for s_, b in ((-1, 1), (1, 2)) if ouv & b for v in (1, -1) for n in (r.x, -r.x)] if 0 else None
def _tableau(s, r, a0, a1, b0, b1, ep, mat, t=0, seuil=True):
    """The thickness of the wall in an opening. In kiti.py (V2.5) these four faces look INTO the wall, so the game does not draw them; here they look at the opening."""
    for q in ([(a0, b0, 0), (a0, b0, -ep), (a0, b1, -ep), (a0, b1, 0)], [(a1, b0, -ep), (a1, b0, 0), (a1, b1, 0), (a1, b1, -ep)], [(a0, b1, 0), (a0, b1, -ep), (a1, b1, -ep), (a1, b1, 0)]) + (([(a0, b0, -ep), (a0, b0, 0), (a1, b0, 0), (a1, b0, -ep)],) if seuil else ()): s.face(r, q, mat, t)
Kit.tableau = _tableau
