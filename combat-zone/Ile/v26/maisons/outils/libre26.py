"""V2.6: v22/maisons/outils/libre.py with several wings (annexes), an attic one walks in (combles), a hall with its stairs, clapboards, light papers, boarded windows.
Any building from its footprint: floors cut by rules (plan.py), shell from the pieces of the kit, rooms and furniture of V1.8. All designs are ours.
A house is a dict: pied (outer rectangle), s0 (floor), portes [(side, x or y, width)], hs (height of the floors), ouvert (how many floors one walks in, 0 = shut), usage, and the manner of the shell."""
import sys, time; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/outils"); sys.path.insert(0, __file__.rsplit("/", 1)[0]); sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
import plan as PL, kit, corps, maisons as V18
from familles import *
from pieces26 import meuble
from plan import croise, bord, OUT, OPP
from faire import MATS, Paquet
V18.PACK = SORTIE + "/dedans"; V18.CUIT = ICI + "/cuisson"; [os.makedirs(d, exist_ok=True) for d in (V18.PACK, V18.CUIT)]
DALLE = .16
def ep(e): kit.EP = corps.EP = e
# ---------- walls that are not flat ----------
def mur_rondins(B, r, x0, x1, y0, y1, trous, plans, t=0, h=.25, bois="kit_poutre"):
    """Trunks lying one on the other, their ends crossed at the corners."""
    if B.loin: return mur(B, r, x0, x1, y0, y1, bois, t, trous, plans)
    n = max(1, round((y1 - y0) / h)); h = (y1 - y0) / n; R_ = h * .56
    for i in range(n):
        y = y0 + h * (i + .5); X = [x0 - (.26 if y0 + h * i < y1 - .01 else 0), x1 + .26]
        for a, b, c in plans:
            if abs(a) < 1e-6: 
                if b * y > c: X = [1, 0]
                continue
            v = (c - b * y) / a; X = [X[0], min(X[1], v)] if a > 0 else [max(X[0], v), X[1]]
        S_ = [tuple(X)] if X[1] - X[0] > .2 else []
        for a, b, c, d in trous: S_ = [q for u, v in S_ for q in (((u, min(v, a)), (max(u, c), v)) if b < y + h * .4 and d > y - h * .4 and a < v and c > u else ((u, v),)) if q[1] - q[0] > .06]
        for u, v in S_:
            rr = B.r.uniform(-.008, .008); m = 1 if B.moyen else max(1, round((v - u) / 1.6)); B.tube([r.p(u + (v - u) * k / m, y, -R_ * .62 + rr) for k in range(m + 1)], R_, bois, 7 if not B.moyen else 6, t, False, -.35, math.pi + .35 - .7, r.y); 
            for e, g in ((u, -1), (v, 1)):
                if B.moyen: continue
                A = [r.p(e, y + math.cos(k * math.pi / 4) * R_, -R_ * .62 + rr + math.sin(k * math.pi / 4) * R_) for k in range(8)]; B.tri(bois, A[::-1] if g > 0 else A, r.x * g, [(.1 * math.cos(k), .1 * math.sin(k)) for k in range(8)], t)
    mur(B, r.a(0, 0, -R_ * .9), x0, x1, y0, y1, bois, t, trous, plans, 2.)
def mur_tole(B, r, x0, x1, y0, y1, trous, plans, t=0, pas=.19):
    """Corrugated sheets in rows, one over the other, screws and rust."""
    if B.loin or B.moyen: return mur(B, r, x0, x1, y0, y1, "kit_zinc", t, trous, plans)
    n = round((x1 - x0) / pas); L = sorted({round(v, 3) for v in [y0, y1, *np.arange(y0 + .95, y1 - .3, .95), *[c for q in trous for c in (q[1], q[3]) if y0 < c < y1]]})
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; m = (a + b) / 2
        for lo, hi in zip(L, L[1:]):
            for u, v, z0, z1 in ((a, a + pas * .3, .0, .028), (a + pas * .3, a + pas * .6, .028, .028), (a + pas * .6, b, .028, .0)):
                c = ((u + v) / 2, (lo + hi) / 2)
                if any(q[0] < c[0] < q[2] and q[1] < c[1] < q[3] for q in trous): continue
                q = [(u, lo), (v, lo), (v, hi), (u, hi)]
                for p in plans: q = coupe(q, *p) if q else q
                if len(q) > 2: B.face(r, [(x, y, z0 + (z1 - z0) * (x - u) / (v - u)) for x, y in q], "kit_zinc", t)
def mur_clins(B, r, x0, x1, y0, y1, trous, plans, t=0, h=.21):
    """Painted boards lying one over the other, each leaning a little."""
    if B.loin or B.moyen: return mur(B, r, x0, x1, y0, y1, "kit_bois_peint", t, trous, plans)
    L = [y0]; C_ = sorted({round(c, 3) for q in trous for c in (q[1], q[3]) if y0 < c < y1}); n = max(1, round((y1 - y0) / h)); L = sorted({round(y0 + (y1 - y0) * i / n, 3) for i in range(n + 1)} | set(C_)); base = [y0 + (y1 - y0) * i / n for i in range(n + 1)]; hh = (y1 - y0) / n
    for lo, hi in zip(L, L[1:]):
        if hi - lo < .004: continue
        i = min(n - 1, int(((lo + hi) / 2 - y0) / hh)); z = lambda y: .004 + .022 * (1 - (y - base[i]) / hh); S_ = [(x0, x1)]
        for a, b, c, d in trous: S_ = [q for u, v in S_ for q in (((u, min(v, a)), (max(u, c), v)) if b < hi - .002 and d > lo + .002 and a < v and c > u else ((u, v),)) if q[1] - q[0] > .01]
        for u, v in S_:
            m = max(1, round((v - u) / 3.2))
            for k in range(m):
                q = [(u + (v - u) * k / m, lo), (u + (v - u) * (k + 1) / m, lo), (u + (v - u) * (k + 1) / m, hi), (u + (v - u) * k / m, hi)]
                for p in plans: q = coupe(q, *p) if q else q
                if len(q) > 2: B.face(r, [(x, y, z(y)) for x, y in q], "kit_bois_peint", t, "x", (.13 * i, .31 * i)); abs(lo - base[i]) < .002 and abs(q[0][1] - lo) < 1e-6 and abs(q[1][1] - lo) < 1e-6 and B.face(r, [(q[0][0], lo, .0), (q[1][0], lo, .0), (q[1][0], lo, .026), (q[0][0], lo, .026)], "kit_bois_peint", t, "x")
RELIEF = dict(rondins=mur_rondins, rondins_peints=lambda *a, **k: mur_rondins(*a, **k, bois="kit_bois_peint"), tole=mur_tole, clins=mur_clins); PLAT = dict(rondins="kit_poutre", rondins_peints="kit_bois_peint", tole="kit_zinc", clins="kit_bois_peint")
def murs(C, bandes, sans=(), percees={}):
    """bandes: [(from which height, material, tint)]; 'rondins' and 'tole' are walls in relief. percees: {side: [holes seen and walked through]}; sans: sides against another body."""
    B = C.B
    for side, f in C.F.items():
        w = C.lg[side] / 2; pl = C.pignon(side, .12) if side in C.G and not C.plat else []; top = C.HA if C.plat else (C.he(side) + .12) if side in (C.A, C.Bs) else C.Z + .12; H = C.H[side] + percees.get(side, [])
        for i, (y, m, t) in enumerate(bandes):
            y0 = C.bas if i == 0 else y; y1 = min(top, bandes[i + 1][0]) if i + 1 < len(bandes) else top
            if y1 - y0 < .05 or side in sans: continue
            RELIEF.get(m, None) and RELIEF[m](B, f, -w, w, y0, y1, H, pl, t) or m in RELIEF or mur(B, f, -w, w, y0, y1, m, t, H, pl)
        if side in sans: continue
        P = [(-w, C.bas, w, top)]
        for a, b, c, d in [h for h, v in C.ouvert[side] if v] + percees.get(side, []): P = [q for x0, y0, x1, y1 in P for q in (((x0, y0, a, y1), (c, y0, x1, y1), (max(a, x0), d, min(c, x1), y1), (max(a, x0), y0, min(c, x1), b)) if a < x1 and c > x0 and b < y1 and d > y0 else ((x0, y0, x1, y1),)) if q[2] - q[0] > .01 and q[3] - q[1] > .01]
        for x0, y0, x1, y1 in P:
            q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            for p in pl: q = coupe(q, *p) if q else q
            if len(q) > 2: B.bute(f.P(np.array([(*v, 0) for v in q])))
# ---------- things that hang on a front ----------
def porche(C, side, x, w, prof, haut, bas, toit, s0, sol=True, poteaux=2, garde_=False, t=0, x_porte=None):
    """A small roof on posts, a wooden floor under it: the porch of a cabin or of a chalet."""
    B, f = C.B, C.F[side]; k = (haut - bas) / prof; c = 1 / math.hypot(1, k); r = R(f.p(x, bas + .08, prof), f.x, -f.z * c + f.y * (k * c)); L = prof / c; q = [(-w / 2 - .25, -.28), (w / 2 + .25, -.28), (w / 2 + .25, L), (-w / 2 - .25, L)]; tuiles(B, r, q, toit, 1., t); nappe(B, r, q, -.05, "kit_planches", False, 2.); B.boite(r, -w / 2 - .25, w / 2 + .25, -.29, -.26, -.14, .02, "kit_planches", "yYzZxX", 0, "x")
    B.boite(f, x - w / 2, x + w / 2, bas - .20, bas - .02, prof - .16, prof, "kit_poutre", "xXyYzZ", 0, "x", .012)
    for i in range(poteaux):
        X = x - w / 2 + .08 + (w - .16) * i / max(1, poteaux - 1); B.boite(f, X - .075, X + .075, (s0 if sol else -.5), bas - .18, prof - .15, prof, "kit_poutre", "xXzZ", 0, "y", .015); B.bloc(f, X - .08, X + .08, -.4, bas, prof - .16, prof)
        if not B.loin and not B.moyen:
            for g in (-1, 1):
                if (g < 0 and i == 0) or (g > 0 and i == poteaux - 1): continue
                u = (f.x * g + f.y) / math.sqrt(2); q_ = R(f.p(X, bas - .75, prof - .08), u, np.cross(f.z, u), f.z); B.boite(q_, 0, .8, -.04, .04, -.04, .04, "kit_poutre", "yYzZ", 0, "x")
            B.boite(r, X - x - .045, X - x + .045, -.24, L, -.16, -.05, "kit_poutre", "xXyz", 0, "y")
    if sol: plancher(C, side, x, w, prof, s0, garde_, x_porte, t)
def plancher(C, side, x, w, prof, s0, garde_, xp, t=0):
    """A wooden floor in front of a door, with its steps and its rail."""
    B, f = C.B, C.F[side]; n = max(1, round(prof / .16)) if not (B.loin or B.moyen) else 1
    for i in range(n): B.boite(f, x - w / 2, x + w / 2, s0 - .05, s0 - .004, prof * i / n + .003, prof * (i + 1) / n - .003, "kit_planches", "xXyYzZ" if i in (0, n - 1) else "Yy", 0, "x")
    B.boite(f, x - w / 2 + .05, x + w / 2 - .05, C.bas, s0 - .05, prof - .22, prof - .10, "kit_poutre" if s0 < .5 else "kit_moellon", "xXzZ", 0, "x"); [B.boite(f, X - .06, X + .06, C.bas, s0 - .05, 0, prof - .2, "kit_planches", "xXZ", 0, "x") for X in (x - w / 2 + .1, x + w / 2 - .1)]
    B.bloc(f, x - w / 2, x + w / 2, C.bas, s0, 0, prof, "xXyYZ"); a, b = xp - .8, xp + .8; marches(B, f.a(0, 0, prof - .60), xp, 1.6, s0 - .03, "kit_planches" if s0 < .8 else "kit_pierre_seuil", sous=getattr(C, "sous", 3))
    if garde_:
        for u, v in ((x - w / 2 + .03, a - .05), (b + .05, x + w / 2 - .03)):
            if v - u > .3: garde(B, f, u, v, s0, prof - .05, .95, "bois", t); B.bloc(f, u, v, s0, s0 + .95, prof - .08, prof)
        for g, X in ((-1, x - w / 2 + .05), (1, x + w / 2 - .05)): q = R(f.p(X, 0, 0), f.z * g, f.y); garde(B, q, *((.02, prof - .06) if g > 0 else (-prof + .06, -.02)), s0, 0, .95, "bois", t); B.bloc(f, X - .03, X + .03, s0, s0 + .95, 0, prof)
def clocheton(C, x, y, w=1.7, h=2.6, toit="kit_ardoise", horloge="s"):
    """A little bell turret on the ridge, with a clock of ours."""
    B = C.B; z = C.Z - .5; r = R((C.cx + x, C.cy + y, z), (1, 0, 0), (0, 0, 1)); F = [r.ry(k * math.pi / 2) for k in range(4)]
    for k, q in enumerate(F):
        q = q.a(0, 0, w / 2); B.boite(q, -w / 2, w / 2, 0, 1.5, -.02, .0, "kit_planches", "Z"); [B.boite(q, a, a + .16, 1.5, h, -.16, 0, "kit_poutre", "xXzZ", 0, "y", .01) for a in (-w / 2, w / 2 - .16)]; B.boite(q, -w / 2 - .06, w / 2 + .06, 1.44, 1.56, -.1, .08, "kit_poutre", "xXyYZ", 0, "x", .015); B.boite(q, -w / 2 - .1, w / 2 + .1, h - .06, h + .1, -.1, .12, "kit_poutre", "xXyYZz", 0, "x", .02)
        d = w * .5 + .16; H_ = w * 1.25; s = math.hypot(H_, d); u = (q.y * H_ - q.z * d) / s; rt = R(q.p(0, h + .05, .16), q.x, u); tuiles(B, rt, [(-d, 0), (d, 0), (0, s)], toit)
        if horloge: d_ = .48; A = [(math.cos(i * math.pi / 10) * d_, .82 + math.sin(i * math.pi / 10) * d_) for i in range(20)]; B.tri("kit_enseigne", [q.p(a, b, .03) for a, b in A], q.z, [(.5 + .125 + a / d_ * .118, .75 + .125 - (b - .82) / d_ * .118) for a, b in A]); B.tube([q.p(a, b, .03) for a, b in A + A[:1]], .035, "kit_fer", 5)
    o = np.array([C.cx + x, C.cy + y, z]); B.tour(o + [0, 0, h - .78], [(.0, .62), (.10, .60), (.17, .45), (.20, .2), (.30, .0), (.28, -.02)], "kit_fer", 10); B.tube([o + [0, 0, h + w * 1.2], o + [0, 0, h + w * 1.25 + .9]], .02, "kit_fer", 5); B.loin or B.tour(o + [0, 0, h + w * 1.25 + .45], [(0, .1), (.07, 0), (0, -.1)], "kit_fer", 8)
def antenne(C, x, h=1.7):
    if C.B.loin or C.B.moyen: return
    f = C.F[C.A]; p = f.o - f.z * C.runA + f.x * x; o = np.array([p[0], p[1], C.Z]); C.B.tube([o, o + [0, 0, h]], .016, "kit_fer", 5); [C.B.tube([o + [0, 0, h - .1 - .22 * k] - f.z * (.42 - .06 * k), o + [0, 0, h - .1 - .22 * k] + f.z * (.42 - .06 * k)], .007, "kit_fer", 4) for k in range(4)]
# ---------- the plan of a house ----------
def decoupe(et, L):
    """Partitions given by hand: (axis, place, a point of the room to cut)."""
    for ax, c, p in L:
        r = next(r for r in et.pieces if r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]); e = .06; q = (c - e, r[1], c + e, r[3]) if ax == "x" else (r[0], c - e, r[2], c + e)
        if any(croise(q, v) for v in et.bloque) or any(croise(q, v) for t in et.escs for v in t): et.rate = True; return
        et.pieces.remove(r); et.pieces += [(r[0], r[1], c - e, r[3]), (c + e, r[1], r[2], r[3])] if ax == "x" else [(r[0], r[1], r[2], c - e), (r[0], c + e, r[2], r[3])]; et.cloisons.append((ax, c, r))
    et.ouvre()
def Etage_vide(vide, R0, z, h, portes, *a):
    """A floor with a place no partition crosses and no furniture fills (a site of the small maps)."""
    if not vide: return PL.Etage(R0, z, h, portes, *a)
    zo = PL.zone; PL.zone = lambda sd, r, x, w, *k: x if sd == "vide" else zo(sd, r, x, w, *k)
    try: e = PL.Etage(R0, z, h, [*portes, ("vide", vide, 0)], *a)
    finally: PL.zone = zo
    e.portes = list(portes); return e
class Maison:
    def __init__(s, nom, d):
        s.nom, s.d = nom, d; s.g = random.Random(d.get("graine", nom)); s.EP = d.get("ep", .35); s.x0, s.y0, s.x1, s.y1 = d["pied"]; s.W, s.D = s.x1 - s.x0, s.y1 - s.y0; s.cx, s.cy = (s.x0 + s.x1) / 2, (s.y0 + s.y1) / 2; s.s0 = d["s0"]; s.hs = d["hs"]; s.portes = d["portes"]; s.ouvert = d.get("ouvert", 1); s.esc2 = None; s.montees = []; s.jard = []; s.zs = [s.s0 + sum(s.hs[:i]) for i in range(len(s.hs) + 1)]; s.etages = []; s.fen = {k: [] for k in "snew"}; s.esc = None; s.annexes = []
        e = s.EP; R0 = (s.x0 + e, s.y0 + e, s.x1 - e, s.y1 - e); ans = s.ans = d.get("annexes") or ([d["annexe"]] if d.get("annexe") else []); s.trous_an = []; P0 = [(q[0], q[1], q[2]) for q in s.portes]
        for an in ans:                                       # a wing against one side: its own door way through the wall
            a = an["pied"]; side = an["cote"]; k = 0 if side in "sn" else 1; lo, hi = max(a[k], R0[k]) + .3, min(a[k + 2], R0[k + 2]) - .3; tr = (side, an.get("xt", (lo + hi) / 2), min(1.1, hi - lo)); s.trous_an.append(tr); P0 = P0 + [tr] if s.ouvert else P0
        if s.ouvert:
            s.esc2 = None; axe = d.get("axe", "x")
            if d.get("combles"):                             # the attic: a flat ceiling at 2.2 m, as wide as the slopes allow
                T = d["toit"]; hc = d["combles"].get("h", 2.2); demi = (s.D if axe == "x" else s.W) / 2; b = demi - (hc + DALLE + .1 - d.get("genou", .3)) / T.get("pente", .85) - .08; rc = b * 0 + (demi - b if T.get("croupe") == "plein" else 0); s.R2 = (R0[0] + rc, s.cy - b, R0[2] - rc, s.cy + b) if axe == "x" else (s.cx - b, R0[1] + rc, s.cx + b, R0[3] - rc)
            if d.get("pile"): s.empile(R0, P0)
            for essai in range(0 if d.get("pile") else 4000 if d.get("combles") or d.get("hall") else 30):
                g = random.Random(f"{nom}{essai}{d.get('graine', 0)}"); E = PL.escalier(R0, s.hs[0], P0, g) if s.ouvert > 1 else None; box = [(E["box"], E["pied"])] if E else []; e0 = PL.Etage(R0, s.s0, s.hs[0] - DALLE, P0, box, d.get("pieces") if not d.get("plan0") else 1, g); L = [e0]; d.get("plan0") and decoupe(e0, d["plan0"])
                if E and E["mur"] in d.get("esc_sauf", "") and essai < 3900: continue
                if d.get("hall") and essai < 3900:
                    z_ = PL.zone(s.portes[0][0], R0, *s.portes[0][1:3]); e_ = next((p for p in e0.pieces if croise(z_, p, .3)), None)
                    if not E or not e_ or not croise(E["pied"], e_, .3) or (e_[2] - e_[0]) * (e_[3] - e_[1]) < d["hall"]: continue
                if d.get("combles") and len(s.hs) == 1:      # one floor, then the attic
                    E = PL.escalier(s.R2, s.hs[0], [q for q in P0], g, .95, d["combles"].get("k", 1.12))
                    if not E: continue
                    dq = [PL.zone(q[0], R0, q[1], q[2], 1.4, .2) for q in P0]
                    if any(croise(u, v) for u in (E["box"], E["pied"]) for v in dq): continue
                    L = [PL.Etage(R0, s.s0, s.hs[0] - DALLE, P0, [(E["box"], E["pied"])], d.get("pieces"), g), PL.Etage(s.R2, s.zs[1], hc, [], [(E["trou"], E["palier"])], d["combles"].get("pieces", 2), g)]
                    if not any(v.rate for v in L): break
                    continue
                E2 = None; esc1 = [(E["trou"], E["palier"])] if E else []
                if E and d.get("combles"):
                    for _ in range(30):
                        E2 = PL.escalier(s.R2, s.hs[1], [], g, .95, d["combles"].get("k", 1.12)); m_ = .75
                        if E2 and not any(croise(u, (v[0] - m_, v[1] - m_, v[2] + m_, v[3] + m_)) for u in (E2["box"], E2["pied"]) for v in (E["trou"], E["palier"])): break
                        E2 = None
                    if not E2: continue
                    esc1.append((E2["box"], E2["pied"]))
                if E and s.ouvert > 1: L.append(PL.Etage(R0, s.zs[1], s.hs[1] - DALLE, [], esc1, d.get("pieces2"), g))
                if E2: L.append(PL.Etage(s.R2, s.zs[2], hc, [], [(E2["trou"], E2["palier"])], d["combles"].get("pieces", 2), g)); s.esc2 = E2
                if not any(v.rate for v in L) and (E or s.ouvert < 2): break
            if not d.get("pile"): s.esc, s.etages = E, L; s.ouvert = len(L); s.essais = essai; s.montees = [e_ for e_ in (E, s.esc2) if e_]
        s.fenetres()
    def empile(s, R0, P0):
        """Any number of floors one over the other, each flight in its own place; d['terrasse']: a last flight to the flat roof."""
        d = s.d; N = s.ouvert; nb = d.get("pile"); nf = N - 1 + bool(d.get("terrasse")); large = lambda v, m: (v[0] - m, v[1] - m, v[2] + m, v[3] + m)
        for essai in range(6000):
            g = random.Random(f"{s.nom}p{essai}{d.get('graine', 0)}"); E = []; ok = True
            for i in range(nf):
                e = PL.escalier(R0, s.hs[i], P0 if i == 0 else [], g, .95 if i else 1., 1.32 if i == 0 else 1.24)
                if not e or (e["mur"] in d.get("esc_sauf", "") and essai < 5000) or i and any(croise(u, large(v, .7)) for u in (e["box"], e["pied"]) for v in (E[-1]["trou"], E[-1]["palier"])): ok = False; break
                E.append(e)
            if not ok: continue
            L = []
            for i in range(N): esc = ([(E[i - 1]["trou"], E[i - 1]["palier"])] if i else []) + ([(E[i]["box"], E[i]["pied"])] if i < nf else []); L.append(Etage_vide(d.get("vide") if i == 0 else None, R0, s.zs[i], s.hs[i] - DALLE, P0 if i == 0 else [], esc, nb[min(i, len(nb) - 1)] if isinstance(nb, (list, tuple)) else None, g))
            if not any(v.rate for v in L): break
        s.montees = E; s.esc = E[0]; s.etages = L; s.essais = essai
    def face(s, side, v): return dict(s=v - s.cx, n=s.cx - v, e=v - s.cy, w=s.cy - v)[side]
    def fenetres(s):
        d, g = s.d, s.g; f = d.get("fen", {}); w, h = d.get("fw", .95), d.get("fh", 1.35); pas = d.get("pas", 2.5); ans = s.ans; dv = d.get("devanture")
        for side in "snew":
            a, b = (s.x0, s.x1) if side in "sn" else (s.y0, s.y1); k = 0 if side in "sn" else 1; n = max(1, round((b - a - .8) / (pas * (1.12 if side in "ew" else 1)))); grille = [a + (b - a) / n * (i + .5) for i in range(n)]; prob = d.get("cotes", .85) if side in "ew" else 1.
            if side in d.get("aveugle", ""): continue
            jeu = [g.random() for _ in range(3 * n + 3)]
            for i in range(len(s.hs)):
                z = s.zs[i]; bloc = [(q[1] - q[2] / 2 - .42, q[1] + q[2] / 2 + .42) for q in s.portes if q[0] == side] if i == 0 else []; bloc += s.etages[i].touche(side) if i < len(s.etages) else []
                for an in ans:
                    if an["cote"] == side and z < s.s0 + an.get("haut", 9): bloc.append((an["pied"][k] - .3, an["pied"][k + 2] + .3))
                if dv and side == dv["cote"] and i == 0: bloc.append((dv["de"] - .3, dv["a"] + .3))
                for q in d.get("sans_fen", []):
                    if q[0] == side and q[3] == i: bloc.append((q[1], q[2]))
                bal = d.get("balcon"); bx = None
                hh = min(h, s.hs[i] - 1.28) if i or h < 1.6 else min(h, s.hs[i] - 1.1); L = PL.fenetres(a, b, bloc, w, pas, d.get("bordf", .72), grille)
                if bal and bal[0] == side and bal[1] == i and L: m = bal[2] if bal[2] is not None else (a + b) / 2; bx = min(L, key=lambda v: abs(v - m)); s.xbal = bx
                for j, x in enumerate(L):
                    if side in "ew" and jeu[(i * n + j) % len(jeu)] > prob: continue
                    y = z + (.92 if h < 1.6 else .70); s.fen[side].append(dict(x=x, y=z + .12 if x == bx else y, w=w, h=min(2.15, s.hs[i] - .45) if x == bx else hh, i=i, vrai=i < len(s.etages), pf=x == bx, de=jeu[(i * n + j) % len(jeu)]))
    # ----- the shell -----
    def coque(s, B, near=True):
        d = s.d; ep(s.EP); s.jard = [] if near else s.jard; T = d["toit"]; HA = s.zs[-1] + d.get("genou", .3); cr = d.get("croupes"); G = "ew" if d.get("axe", "x") == "x" else "sn"; ct = T.get("croupe", ""); ZP = (s.D if d.get("axe", "x") == "x" else s.W) / 2 * T.get("pente", .85); cr = None if not ct else {k: ((HA, min(ZP / T.get("pente", .85), (s.W if G == "ew" else s.D) * .42)) if ct == "plein" else (HA + ZP * .5, ZP * .5 / T.get("pente", .85) * .8)) for k in G}
        M = d["murs"]; C = Corps(B, s.W, s.D, d.get("axe", "x"), HA, T.get("HB") and HA + T["HB"], pente=T.get("pente", .85), ry=T.get("ry", 0.), ov=T.get("ov", .45), og=T.get("og", .35), croupes=cr, mur=M[0][1] if M[0][1] not in RELIEF else PLAT[M[0][1]], t=M[0][2], toit=T.get("mat", "kit_tuile"), tb=d.get("tb", 8), tv=d.get("tv", 1), tpo=d.get("tpo", 3), pierre=d.get("pierre", "kit_pierre_taille"), sag=T.get("sag", .06), usure=T.get("usure", 1.), cx=s.cx, cy=s.cy, bas=d.get("bas", -1.4), g=random.Random(3), plat=T.get("plat", False)); C.sous = d.get("sous", 3); C.vrais = []; s.C = C; C.trou_toit = T.get("trous"); fo = {**dict(tour="pierre", bars=2), **d.get("fen", {})}; ans = s.ans
        matf = lambda y: next(((m, t) for z, m, t in reversed(M) if y >= z - .01), M[0][1:]); vol = d.get("volets"); bf = {i: {**fo, **d.get("fen2", {})} if i else fo for i in range(len(s.hs))}
        for side in "snew":
            for q in s.fen[side]:
                m, t = matf(q["y"]); m = PLAT.get(m, m); o = {**bf[q["i"]], "mur": m, "t": t, "volets": vol, "genre": int(q["de"] * 50) % 5}; de = q["de"]
                if q["pf"]: o.update(volets=vol, imposte=1)
                elif de < .06: o.update(perdu=1)
                elif de < .12: o.update(penche=-1)
                elif q["i"] and de > 1 - d.get("fleurs", .2): o.update(jardiniere=1 if de < .92 else 2)
                if d.get("cloue") and not q["pf"] and (de * 7.3) % 1 < d["cloue"]: o.update(planches=1, volets=None, jardiniere=0)
                if q["i"] == 0 and d.get("grille") and not q["vrai"]: o.update(grille=1, volets=None)
                if q["i"] == 0 and d.get("fleurs0", 0) > (de * 3.7) % 1 and not o.get("planches"): o.update(jardiniere=1)
                near and o.get("jardiniere") and s.jard.append((side, s.face(side, q["x"]), q["y"], q["w"]))
                o["leger"] = q["i"] > (0 if getattr(s, "eco", 0) else 1) or getattr(s, "eco", 0) > 2 or (not q["vrai"] and len(s.fen["s"]) > 9) or s.W > 25
                v = near and q["vrai"]; H = fenetre(B, C.F[side], s.face(side, q["x"]), q["y"], q["w"], q["h"], C.opt(**o), v); C.H[side].append(H); v and C.vrais.append((side, H))
        dv = d.get("devanture"); po = d.get("porte", {})
        for i, q in enumerate(s.portes):
            side, x, w = q[:3]; t_ = s.face(side, x); v = near and s.ouvert > 0; bt = 2 if w > 1.35 else 1; mm, tt = matf(1.); mm = PLAT.get(mm, mm)
            if dv and side == dv["cote"] and i == dv.get("porte", 0): lo, hi = dv["de"], dv["a"]; u = sorted((s.face(side, lo), s.face(side, hi))); devanture(C, side, *u, s.s0, min(2.72, s.hs[0] - .42), t_, w, v, dv.get("num", 0), dv.get("t", 1), dv.get("t", 1), dv.get("store")); continue
            o = {**dict(tour=fo["tour"], porte="panneaux"), **po, **(d.get("porte2", dict(porte="planches", imposte=0)) if i else {}), "mur": mm, "t": tt, "sous": d.get("sous", 3), "sansm": any(p["cote"] == side and abs(p["x"] - x) < p["w"] / 2 and p.get("sol", True) for p in d.get("porches", []))}; o["tour"] = "bloc" if mm == "kit_brique" and o["tour"] == "brique" and i == 0 else o["tour"]
            C.por(side, t_, s.s0, w, min(2.2 if v or not o.get("imposte") else 2.55, s.hs[0] - .3), v, bt, **o)
        # windows high in the gables
        if not T.get("plat") and not (d.get("combles") and s.ouvert > len(s.hs)) and not d.get("sans_pignon"):
            for side in C.G:
                hp = C.haut(side, 0 if abs(T.get("ry", 0)) < .4 else 0) - HA
                if hp > 2.0 and side not in ({} if ct != "plein" else cr): m, t = matf(HA + .6); m = PLAT.get(m, m); grand = hp > 3.; C.H[side].append(fenetre(B, C.F[side], 0, HA + .42, .85 if grand else .6, 1.15 if grand else .75, C.opt(**{**fo, "mur": m, "t": t, "volets": vol if grand else None, "genre": 1}), False)); s.haut_pignon = 1
        if d.get("combles") and s.ouvert > len(s.hs):                # true windows of the attic, one in each gable
            for side in C.G:
                if side in ({} if ct != "plein" else cr): continue
                m, t = matf(HA + .6); m = PLAT.get(m, m); H = fenetre(B, C.F[side], d["combles"].get("dx", 0.) * (1 if side in "se" else -1), s.zs[-1] + .85, .95, 1.1, C.opt(**{**fo, "mur": m, "t": t, "volets": vol, "genre": 1, "imposte": 0}), near); C.H[side].append(H); near and C.vrais.append((side, H))
        per = {}; sans = ()
        if s.ouvert and near:
            if d.get("breche") and d.get("terrasse"): sd, u_, w_ = d["breche"]; u_, w_ = sorted((s.face(sd, u_), s.face(sd, w_))); per.setdefault(sd, []).append((u_, s.zs[-1] + .02, w_, C.HA + .3))
            for side, x, w in s.trous_an: t_ = s.face(side, x); per.setdefault(side, []).append((t_ - w / 2, s.s0, t_ + w / 2, s.s0 + 2.05))
        murs(C, M, sans, per)
        if d.get("coins"): c = d["coins"]; C.coins(mat=c[0], h=c[1] if len(c) > 1 else .31, haut=c[2] if len(c) > 2 else None)
        if d.get("soub"): c = d["soub"]; C.soubassement(c[1], c[0])
        for y, m, h in d.get("bandeaux", []): bande(C, s.zs[1] + y if y < 5 and len(s.hs) > 1 else y, h, .05, m)
        if d.get("corniche"): corniche(C, HA - .46, d["corniche"], s=.16, sides="snew" if ct == "plein" else ("sn" if d.get("axe", "x") == "x" else "ew"))
        if d.get("ossature"):                                # posts and beams on a wooden floor
            y2 = d["ossature"]
            for side, F in C.F.items():
                w = C.lg[side] / 2; L = [(-w - .05, w + .05)]
                for a, b, c, z in C.H[side]:                 # never across a door nor a window
                    if b < y2 + .06 and z > y2 - .18: L = [q for u, v in L for q in ((u, min(v, a - .02)), (max(u, c + .02), v)) if q[1] - q[0] > .12]
                for u, v in L: B.boite(F, u, v, y2 - .16, y2 + .04, -.02, .07, "kit_poutre", "xXyYZ" if not B.loin else "Z", 0, "x", .015)
                if not B.loin: [B.boite(F, x, x + .17, y2 + .04, C.haut(side, w) + .05, -.02, .055, "kit_poutre", "xXZ", 0, "y", .012) for x in (-w - .02, w - .15)]
        bal = d.get("balcon")
        if bal: side = bal[0]; w = bal[3]; balcon(B, C.F[side], s.face(side, s.xbal if bal[2] is None or w < 3.2 else bal[2]), s.zs[bal[1]] + .10, w, bal[4] if len(bal) > 4 else .95, d.get("balgenre", "fer"), d.get("tbal", 0), bras=min(w / 2 - .1, C.lg[side] / 2 - .12))
        for p in d.get("porches", []): porche(C, p["cote"], s.face(p["cote"], p["x"]), p["w"], p["prof"], p.get("haut", s.zs[1] - .05), p.get("bas", s.s0 + 2.2), p.get("toit", C.toit_), s.s0, p.get("sol", True), p.get("poteaux", 2), p.get("garde", False), d.get("tbal", 0), s.face(p["cote"], p.get("xp", p["x"])))
        for a in d.get("auvents", []) if HA - s.s0 > 3.7 else []: side, x = s.portes[a[0]][:2]; auvent(B, C.F[side], s.face(side, x), s.s0 + 2.95, 1.9, 1.05, a[1], C.o)
        for a in d.get("appentis", []): appentis(C, a[0], *a[1:])
        for x in d.get("lucarnes", []): C.lucarne(C.A if d.get("axe", "x") == "x" else C.Bs, x, HA + .45, .8, 1., tour="rien", volets=None, bars=1, croix=1, ml=d.get("mluc", "kit_planches"), tl=d.get("tl", 0)); d.get("lucn") and C.lucarne(C.Bs if d.get("axe", "x") == "x" else C.A, x, HA + .45, .8, 1., tour="rien", volets=None, bars=1, croix=1, ml=d.get("mluc", "kit_planches"), tl=d.get("tl", 0))
        if d.get("terrasse") and s.ouvert: s.terrasse(B, C, near)
        elif T.get("plat"): corniche(C, HA - .20, s=.22); rambarde_plate(C, .5); [cheminee(B, s.cx + x, s.cy + y, HA - .5, HA + 1.5, .9, .5, C.mur_, C.t, 2) for x, y in ((-s.W * .3, s.D * .2), (s.W * .3, -s.D * .12))]
        else: C.toit(descentes={C.A: d.get("desc", [1]), C.Bs: [-1], **{k: [] for k in "snew" if k not in (C.A, C.Bs)}}, casse=C.A if d.get("casse") else 0, rive=T.get("rive", "kit_bois_peint"), pannes=T.get("pannes", not ct), gout=T.get("gout", True))
        for c in d.get("chem", []): C.chem(c[0] * C.L, c[1], c[2], c[3], .5, c[4], 0, c[5])
        F = C.F["s"]; dv0 = s.portes[0]
        if d.get("lanterne", 1) and not dv: side, x = dv0[:2]; lanterne(B, C.F[side], s.face(side, x) + (dv0[2] / 2 + .42) * (1 if s.face(side, x) < 0 else -1), s.s0 + 2.0)
        if d.get("rond") is not None: side = dv0[0]; enseigne(B, C.F[side], C.lg[side] / 2 - .4, s.zs[1] + .75 if len(s.hs) > 1 else s.zs[1] - .1, d["rond"])
        if d.get("panneau"): p = d["panneau"]; enseigne(B, C.F[p[0]], s.face(p[0], p[1]), p[2], p[3], p[4], p[4] * .125, False)
        if d.get("clocheton"): clocheton(C, *d["clocheton"])
        d.get("antenne") and antenne(C, C.L * -.18)
        if d.get("cables", 1) and not B.loin and not B.moyen and M[-1][1] not in ("rondins",): side, x = dv0[:2]; f = C.F[side]; w = C.lg[side] / 2; ph = min(C.haut(side, w - .3) if not T.get("plat") else HA, HA) - .32; xc = -w + .32; B.tube([f.p(-w + .3, ph, .03), f.p(w - .3, ph - .04, .03)], .012, "kit_fer", 5); dv or B.boite(f, xc, xc + .3, s.s0 + .9, s.s0 + 1.36, 0, .13, "kit_bois_peint", "xXyYZ", 8, ch=.01)
        s.Cans = [s.aile(B, near, C, an) for an in ans]
        for extra in d.get("plus", []): extra(s, B, C, near)
        return C
    def aile(s, B, near, C0, an):
        """The wing: a lower body with its own roof."""
        a = an["pied"]; W, D = a[2] - a[0], a[3] - a[1]; side = an["cote"]; axe = an.get("axe", "y" if side in "sn" else "x"); m = an.get("murs", s.d["murs"]); T = {**s.d["toit"], **an.get("toit", {})}; h = an.get("h", 2.7); C = Corps(B, W, D, axe, s.s0 + h + .12, pente=T.get("pente", .8), ov=T.get("ov", .4), og=T.get("og", .3), mur=m[0][1] if m[0][1] not in RELIEF else PLAT[m[0][1]], t=m[0][2], toit=T.get("mat", "kit_tuile"), tb=s.d.get("tb", 8), tv=s.d.get("tv", 1), tpo=s.d.get("tpo", 3), sag=.03, usure=T.get("usure", 1.), cx=(a[0] + a[2]) / 2, cy=(a[1] + a[3]) / 2, bas=s.d.get("bas", -1.4), g=random.Random(4)); C.vrais = C0.vrais; fo = {**dict(tour="pierre", bars=2), **s.d.get("fen", {})}; s.fen_an = []; mm, tt = m[0][1:]; mm = PLAT.get(mm, mm); fc = lambda sd, v: dict(s=v - C.cx, n=C.cx - v, e=v - C.cy, w=C.cy - v)[sd]
        for sd in "snew":
            if sd == OPP[side]: continue
            u, v = (a[0], a[2]) if sd in "sn" else (a[1], a[3]); P = [q for q in an.get("portes", []) if q[0] == sd]
            for x in PL.fenetres(u, v, [(q[1] - q[2] / 2 - .4, q[1] + q[2] / 2 + .4) for q in P], .85, 2.6, .62): vr = near and s.ouvert > 0; H = fenetre(B, C.F[sd], fc(sd, x), s.s0 + .95, .85, min(1.15, h - 1.35), C.opt(**{**fo, "mur": mm, "t": tt, "volets": s.d.get("volets") if v - u > 3 else None}), vr); C.H[sd].append(H); vr and C0.vrais.append((sd, H, C))
            for q in P: C.por(sd, fc(sd, q[1]), s.s0, q[2], 2.1, near and s.ouvert > 0, tour=fo["tour"], porte="planches", mur=mm, t=tt, sous=3)
        murs(C, m, (OPP[side],)); s.d.get("coins") and C.coins(mat=s.d["coins"][0]); C.toit(descentes={C.A: [1], C.Bs: [], **{k: [] for k in "snew" if k not in (C.A, C.Bs)}}, rive=T.get("rive", "kit_bois_peint"), gout=T.get("gout", True)); [C.chem(c[0] * C.L, c[1], c[2], c[3], .5, c[4], 0, c[5]) for c in an.get("chem", [])]; an.get("soub") and C.soubassement(an["soub"][1], an["soub"][0]); return C
    def cabane(s):
        """The hut over the last flight: its outline, and the side one leaves it by."""
        E = s.montees[-1]; q = E["trou"]; k = .16; v = E["vers"]; b = [q[0] - k, q[1] - k, q[2] + k, q[3] + k]; i = dict(w=0, s=1, e=2, n=3)[v]; b[i] = q[i] + (.05 if i > 1 else -.05); return b, v
    def terrasse(s, B, C, near):
        """A flat roof one walks on: slab with its hole, wall all round, hut of the stairs."""
        z = s.zs[-1]; e = .28; w = s.d.get("mur_terrasse", 1.0); F = C.F; W, D = s.W, s.D; x0, y0, x1, y1 = s.x0, s.y0, s.x1, s.y1; M_ = s.d["murs"][-1]
        for side, f in F.items():
            l = C.lg[side] / 2; br_ = s.d.get("breche"); S_ = [(-l, l)]
            if br_ and br_[0] == side: u, v = sorted((s.face(side, br_[1]), s.face(side, br_[2]))); S_ = [(p, q_) for p, q_ in ((-l, u), (v, l)) if q_ - p > .05]; B.face(f, [(u, z + .01, 0), (v, z + .01, 0), (v, z + .01, -e), (u, z + .01, -e)], "kit_pierre_seuil"); [B.boite(f, p - .02, p + .02, z, C.HA, -e, 0, C.mur_, "xX", C.t) for p in (u, v)]; B.bute(f.P(np.array([(u, z, .1), (v, z, .1), (v, z, -e - .1), (u, z, -e - .1)], float)))
            for p, q_ in S_:
                B.boite(f, p - .05, q_ + .05, C.HA, C.HA + .1, -e - .05, .08, C.pierre, "xXyYzZ" if not B.loin else "xXYZ", 0, "x", .02); g_ = R(f.p(0, 0, -e), -f.x, f.y); mur(B, g_, max(-q_, -l + e), min(-p, l - e), z, C.HA, C.mur_, C.t, (), (), 1.4); B.bute(g_.P(np.array([(-q_, z, 0), (-p, z, 0), (-p, C.HA + .1, 0), (-q_, C.HA + .1, 0)], float))); B.bute(f.P(np.array([(p, C.HA + .1, 0), (q_, C.HA + .1, 0), (q_, C.HA + .1, -e), (p, C.HA + .1, -e)], float)))
        if s.montees and s.d.get("terrasse") != "dehors": q = s.montees[-1]["trou"]; P = [(x0, y0, q[0], y1), (q[2], y0, x1, y1), (q[0], y0, q[2], q[1]), (q[0], q[3], q[2], y1)]
        else: q = None; P = [(x0, y0, x1, y1)]
        for a, b, c, d_ in P:
            if c - a > .02 and d_ - b > .02: nx, ny = (1, 1) if B.loin else (max(1, round((c - a) / 2)), max(1, round((d_ - b) / 2))); [B.face(SOL.a(0, 0, z), [(a + (c - a) * i / nx, b + (d_ - b) * j / ny), (a + (c - a) * (i + 1) / nx, b + (d_ - b) * j / ny), (a + (c - a) * (i + 1) / nx, b + (d_ - b) * (j + 1) / ny), (a + (c - a) * i / nx, b + (d_ - b) * (j + 1) / ny)], s.d.get("sol_terrasse", "kit_pierre_seuil")) for i in range(nx) for j in range(ny)]; B.bute([(a, b, z), (c, b, z), (c, d_, z), (a, d_, z)])
        if q is None: return
        b, v = s.cabane(); H = z + 2.35; cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; G = dict(s=(R((cx, b[1], 0), (1, 0, 0), (0, 0, 1)), b[2] - b[0]), n=(R((cx, b[3], 0), (-1, 0, 0), (0, 0, 1)), b[2] - b[0]), e=(R((b[2], cy, 0), (0, 1, 0), (0, 0, 1)), b[3] - b[1]), w=(R((b[0], cy, 0), (0, -1, 0), (0, 0, 1)), b[3] - b[1]))
        for side, (f, l) in G.items():
            l /= 2
            if side == v: B.boite(f, -l, l, z + 2.12, H, -.1, .0, "kit_poutre", "yYzZ", 0, "x"); [B.boite(f, *x, z, H, -.12, .02, "kit_poutre", "xXzZ", 0, "y") for x in ((-l, -l + .1), (l - .1, l))]; continue
            mur(B, f, -l, l, z, H, M_[1] if M_[1] not in PLAT else PLAT[M_[1]], M_[2], (), (), 1.2); B.bute(f.P(np.array([(-l, z, 0), (l, z, 0), (l, H, 0), (-l, H, 0)], float)))
        B.boite(SOL.a(0, 0, H), b[0] - .22, b[2] + .22, b[1] - .22, b[3] + .22, 0, .1, "kit_zinc", "xXyYzZ"); B.bute([(b[0], b[1], H + .1), (b[2], b[1], H + .1), (b[2], b[3], H + .1), (b[0], b[3], H + .1)]); B.bute([(b[0], b[1], H), (b[0], b[3], H), (b[2], b[3], H), (b[2], b[1], H)])
    def gaine(s, M, E, z):
        """The inner faces of the hut and of the hole of the roof."""
        q = E["trou"]; v = E["vers"]; lo, hi = z - DALLE, z + 2.35; F = dict(s=[(q[2], q[1]), (q[0], q[1])], n=[(q[0], q[3]), (q[2], q[3])], w=[(q[0], q[1]), (q[0], q[3])], e=[(q[2], q[3]), (q[2], q[1])])
        for side, (a, b) in F.items(): h = z if side == v else hi; M.poly([(*a, lo), (*b, lo), (*b, h), (*a, h)], "Planches blanches", "meuble", True)
        M.poly([(q[0], q[1], hi), (q[0], q[3], hi), (q[2], q[3], hi), (q[2], q[1], hi)], "Planches blanches", "meuble", True)
    # ----- the rooms -----
    def interieur(s):
        """The furnished rooms; gives the V1.8 house back, ready for fini()."""
        d = s.d; B = Bati(1); s.coque(B, True); C = s.C; M = V18.Maison.__new__(V18.Maison); M.garder = False; M.mats = {}; M.kind = s.nom; M.quads = []; M.rooms = []; M.open = []; M.portes = []; M.hulls = []; M.lamps = []; M.assets = {}; M.sweep = []; M.trap = []; M.note = []; M.items = []; M.extra = []; M.src = {}; s.B = B
        M.L = {k: np.concatenate(v)[..., :8] for k, v in B.T.items()}; c = np.array(B.col); M.col = np.concatenate([c, np.zeros((len(c), 3, 5))], 2); e = s.EP; g = random.Random(s.nom); T = V18.taille; J = V18.meubles()[0]; F = []
        for v in C.vrais:
            side, H, c_ = v if len(v) > 2 else (*v, C); a, b, c, h = H; f = c_.F[side]; q = f.p(0, 0); k = 0 if side in "sn" else 1; sg = 1 if f.x[k] > 0 else -1; u, w = sorted((q[k] + sg * a, q[k] + sg * c)); z = q[1 - k]; M.open.append(dict(ax="x" if k == 0 else "y", c0=z, c1=z - f.z[1 - k] * e, a=u, b=w, lo=b, hi=h, side=side, r=None)); F.append((side, u, w, b, h, c_ is C))
        dv = d.get("devanture"); dv and M.open.append(dict(ax="x" if dv["cote"] in "sn" else "y", c0=bord((s.x0, s.y0, s.x1, s.y1), dv["cote"]), c1=bord((s.x0 + e, s.y0 + e, s.x1 - e, s.y1 - e), dv["cote"]), a=dv["de"], b=dv["a"], lo=s.s0 - .02, hi=s.s0 + min(2.72, s.hs[0] - .42), side=dv["cote"], r=None))
        roles = s.roles(g); bois = d.get("bois", "Bois sombre"); s.rooms = []; E = s.esc
        for i, et in enumerate(s.etages):
            for p, role in zip(et.pieces, roles[i]):
                mur_, sol, pla = s.papiers(role, g); tr = E and E["trou"]; dans = lambda: tr and croise(tr, p, .02)
                bas_ = s.montees[i - 1]["trou"] if i else None; hau = s.montees[i]["trou"] if i < len(s.montees) else None; r = M.piece(*p, z=et.z, h=et.h, mur=mur_, sol=sol, plafond=pla, vide=False, nom=role, tremie=bas_ if bas_ and croise(bas_, p, .02) else None, tremie_h=hau if hau and croise(hau, p, .02) else None); s.rooms.append((r, et, role, p))
            for ax, c, a, b, p, q in et.passages: M.passage("y" if ax == "x" else "x", c - .06, c + .06, a, b, z=et.z, bois=bois)
        for E, z0_, z1_ in [(e_, s.zs[k_], s.zs[k_ + 1]) for k_, e_ in enumerate(s.montees)]:
            m = OUT[E["mur"]]; v = OUT[E["vers"]]; gauche = (-v[1], v[0]) == m; ramp = "d" if gauche else "g"; M.escalier(E["x"], E["y"], E["vers"], z0_, E["h"], E["larg"], E["long"], bois if bois.startswith("Bois") else "Bois sombre", ramp); L, h, u0 = E["long"], E["h"], (-1 if gauche else 1) * (E["larg"] / 2); P = lambda t, u, z: (E["x"] + v[0] * t - v[1] * u, E["y"] + v[1] * t + v[0] * u, z0_ + z)
            t0 = L * .22; M.poly([P(t0, u0, 0), P(L, u0, 0), P(L, u0, h - .18), P(t0, u0, h * t0 / L - .08)], "Lambris", "meuble", True, two=True); M.poly([P(L, -E["larg"] / 2 - .03, 0), P(L, E["larg"] / 2 + .03, 0), P(L, E["larg"] / 2 + .03, h - .16), P(L, -E["larg"] / 2 - .03, h - .16)], "Lambris", "meuble", True, two=True)
            if E is s.montees[-1] and d.get("terrasse"): s.gaine(M, E, z1_); continue
            q = E["trou"]; z = z1_; k = 0 if E["vers"] in "ew" else 1; o = OPP[E["mur"]]; c = bord(q, o); a, b = q[k], q[k + 2]; mk = (lambda t, y_: (t, y_, z)) if k == 0 else (lambda t, y_: (y_, t, z)); M.garde_corps(mk(a, c), mk(b, c), 1., "Bois sombre"); st = a if E["vers"] in "en" else b; M.garde_corps(mk(st, q[1 - k]), mk(st, q[3 - k]), 1., "Bois sombre")
        E = s.esc
        # leaves of the true doors
        bp = d.get("bporte", ["Porte verte", "Porte brune"]); st = d.get("sporte", ["panneaux", "planches"])
        for i, q in enumerate(s.portes):
            side, x, w = q[:3]; H = [h for h, v in C.ouvert[side] if v and abs((h[0] + h[2]) / 2 - s.face(side, x)) < .1][0]; dvi = dv and side == dv["cote"] and i == dv.get("porte", 0); M.porte_la(side, x, bord((s.x0, s.y0, s.x1, s.y1), side), w=w - (.10 if dvi else 0), h=H[3] - H[1] - (.02 if dvi else 0), z=s.s0, style="vitree" if dvi else st[min(i, 1)], bois=bp[0] if dvi or i == 0 else bp[-1], battants=2 if w > 1.35 else 1, e=e, dp=.20 if dvi else min(.17, e * .5), vieille=False, seuil="Pierre de taille")
        s.etages_an = []
        for an, tr_ in zip(s.ans, s.trous_an):
            a = an["pied"]; side, x, w = tr_; q = [a[0] + e, a[1] + e, a[2] - e, a[3] - e]; k = dict(s=3, n=1, w=2, e=0)[side]; q[k] = a[k] + (.02 if k < 2 else -.02) * (1 if k < 2 else 1); role = an.get("usage", "cuisine"); et = PL.Etage(tuple(q), s.s0, an.get("h", 2.7) - .1, [(OPP[side], x, w)] + [(p[0], p[1], p[2]) for p in an.get("portes", [])], [], 1, g); mur_, sol, pla = s.papiers(role, g); r = M.piece(*q, z=s.s0, h=an.get("h", 2.7) - .1, mur=mur_, sol=sol, plafond=pla, vide=False, nom=role); s.rooms.append((r, et, role, tuple(q))); s.etages_an.append(et)
            c0, c1 = bord((s.x0, s.y0, s.x1, s.y1), side), bord((s.x0 + e, s.y0 + e, s.x1 - e, s.y1 - e), side); s0_ = OUT[side][1 if side in "sn" else 0] * .02; M.passage("x" if side in "sn" else "y", min(c0 + s0_, c1), max(c0 + s0_, c1), x - w / 2, x + w / 2, z=s.s0, bois=bois)
            for p in an.get("portes", []): M.porte_la(p[0], p[1], bord(a, p[0]), w=p[2], h=2.1, z=s.s0, style="planches", bois=bp[-1], e=e, dp=.17, vieille=False, seuil="Pierre de taille")
        # furniture: first on paper, then what blocks a way is taken off, then for good
        for n, (r, et, role, p) in enumerate(s.rooms):
            rec = Releve(T, J); meuble(PL.Meubleur(rec, r, et, [f[:5] for f in F if f[3] < r["z"] + r["h"] and f[4] > r["z"]], random.Random(f"{s.nom}{n}{role}{d.get('gm', 0)}"), lambda q: T(q)), role); s.degage(rec, et, p); rec.joue(M)
        for i, (r, et, role, p) in enumerate(s.rooms):
            if d.get("poutres", 1) and r["plafond"] == "Plafond bois" and not any(e_ and croise(e_["trou"], p, .02) for e_ in s.montees): M.poutres(r, max(2, round((p[3] - p[1]) / 1.4)), sens="x")
        return M
    def degage(s, rec, et, p):
        """Every doorway, door and foot of the stairs of a room must see the others: a man of 0.6 m."""
        q = .1; W, H = int((p[2] - p[0]) / q) + 1, int((p[3] - p[1]) / q) + 1; X, Y = np.meshgrid(p[0] + np.arange(W) * q, p[1] + np.arange(H) * q); but = [((v[0] + v[2]) / 2, (v[1] + v[3]) / 2) for v in et.bloque if croise(v, p, .1)] + [((t[1][0] + t[1][2]) / 2, (t[1][1] + t[1][3]) / 2) for t in et.escs if croise(t[1], p, .1)]
        but = [(min(max(x, p[0] + .35), p[2] - .35), min(max(y, p[1] + .35), p[3] - .35)) for x, y in but]
        if not but: return
        while True:
            L = np.zeros((H, W), bool); L[(X > p[0] + .29) & (X < p[2] - .29) & (Y > p[1] + .29) & (Y < p[3] - .29)] = 1
            for t in et.escs: b = t[0]; L[(X > b[0] - .3) & (X < b[2] + .3) & (Y > b[1] - .3) & (Y < b[3] + .3)] = 0
            m_ = s.d.get("aise", .3); [L.__setitem__((X > b[0] - m_) & (X < b[2] + m_) & (Y > b[1] - m_) & (Y < b[3] + m_), 0) for b in rec.boites()]
            I = [(int(round((y - p[1]) / q)), int(round((x - p[0]) / q))) for x, y in but]; V = np.zeros_like(L); near = lambda i, j: L[max(0, i - 3):i + 4, max(0, j - 3):j + 4].any()
            if not near(*I[0]): bad = 0
            else:
                a, b = np.argwhere(L[max(0, I[0][0] - 3):I[0][0] + 4, max(0, I[0][1] - 3):I[0][1] + 4])[0]; V[max(0, I[0][0] - 3) + a, max(0, I[0][1] - 3) + b] = 1
                while True:
                    N = V.copy(); N[1:] |= V[:-1]; N[:-1] |= V[1:]; N[:, 1:] |= V[:, :-1]; N[:, :-1] |= V[:, 1:]; N &= L
                    if (N == V).all(): break
                    V = N
                bad = next((k for k, (i, j) in enumerate(I) if not V[max(0, i - 3):i + 4, max(0, j - 3):j + 4].any()), None); libre = L.sum() and V.sum() / L.sum()
                if bad is None and libre > .82: return
            if not rec.retire(): return
    def papiers(s, role, g):
        T = lambda *L: L[g.randrange(len(L))]; st = s.d.get("dedans", "bourg")
        if st == "bois": return T("Lambris", "Bois clair", "Lambris", "Planches blanches", "Rondins"), T("Parquet clair", "Vieux plancher", "Parquet use", "Plancher brut"), T("Plafond bois", "Planches blanches")
        if st == "brut": return T("Mur de pierre", "Brique peinte", "Planches blanches", "Mur creme"), T("Dalle", "Vieux plancher", "Plancher brut"), T("Planches blanches", "Plafond bois")
        if role in ("bain", "cuisine", "coiffeur", "pharmacie"): return T("Mur blanc", "Mur creme", "Mur bleu", "Planches blanches"), T("Carrelage", "Tomettes", "Carreaux"), "Plafond"
        if role in ("atelier", "remise", "grange", "etable", "garage"): return T("Brique peinte", "Mur de pierre", "Mur creme"), T("Dalle", "Beton"), "Planches blanches"
        if role in ("boutique", "cafe", "guichet", "classe", "boulangerie", "librairie", "relais"): return T("Mur creme", "Planches blanches", "Papier raye creme", "Mur bleu"), T("Carreaux", "Parquet clair", "Tomettes"), T("Plafond", "Planches blanches")
        if role in ("palier", "entree"): return T("Mur creme", "Papier raye creme", "Papier raye vert"), T("Parquet clair", "Vieux plancher", "Tomettes", "Parquet"), "Plafond"
        return T("Papier raye vert", "Papier raye creme", "Papier fleurs", "Papier fleurs bleu", "Papier damas bleu", "Mur creme", "Mur bleu", "Planches blanches"), T("Parquet", "Parquet clair", "Parquet use", "Vieux plancher"), T("Plafond", "Plafond", "Plafond bois")
    def roles(s, g):
        """Who does what in which room."""
        out = []; u = s.d.get("usage", "maison"); aire = lambda p: (p[2] - p[0]) * (p[3] - p[1]); fixe = s.d.get("roles")
        for i, et in enumerate(s.etages):
            P = et.pieces; r = [None] * len(P); side, x, w = s.portes[0][:3]; z = PL.zone(side, et.r, x, w); i0 = next((k for k, p in enumerate(P) if croise(z, p, .3)), 0) if i == 0 else next((k for k, p in enumerate(P) if croise(et.escs[0][1], p, .1)), 0); O = sorted([k for k in range(len(P)) if k != i0], key=lambda k: -aire(P[k]))
            if fixe: L = list(fixe[i]) if i < len(fixe) else ["chambre"] * 9; r[i0] = L[0]; [r.__setitem__(k, L[min(1 + n, len(L) - 1)]) for n, k in enumerate(O)]
            elif i == 0: r[i0] = "sejour" if aire(P[i0]) > 13 or len(P) == 1 else "entree"; L = (["cuisine", "chambre", "bureau", "remise", "chambre"] if r[i0] == "sejour" else ["sejour", "cuisine", "chambre", "remise", "bureau"]); [r.__setitem__(k, L[min(n, 4)]) for n, k in enumerate(O)]; O and aire(P[O[-1]]) < 8 and len(O) > 1 and r.__setitem__(O[-1], "bain")
            else: r[i0] = "palier" if len(P) > 1 or aire(P[i0]) < 12 else "chambre"; L = ["chambre", "chambre", "bureau", "enfant", "remise"]; [r.__setitem__(k, L[min(n, 4)]) for n, k in enumerate(O)]; O and len(O) > 1 and aire(P[O[-1]]) < 10 and r.__setitem__(O[-1], "bain")
            out.append(r)
        return out
class Releve:
    """Remembers what is to be placed, so that what blocks a way can still be taken off."""
    def __init__(s, T, J): s.T, s.J, s.L = T, J, []
    def boite(s, n, x, y, a, sc):
        B = s.J[n]["box"]; k = (sc,) * 3 if np.isscalar(sc) else sc; an = math.radians(a); C, S_ = math.cos(an), math.sin(an); P = [(x + u * k[0] * C - v * k[1] * S_, y + u * k[0] * S_ + v * k[1] * C) for u in (B[0], B[3]) for v in (B[1], B[4])]; return min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)
    def dur(s, n, z, col, sc): h = (s.J[n]["box"][5] - s.J[n]["box"][2]) * (sc if np.isscalar(sc) else sc[2]); return col if col is not None else h > .22 and (z or 0) < 1.2 and not n.startswith(("tapis", "rideaux", "lustre", "lampe_cage", "lampe_indus", "plafonnier", "cadre", "miroir", "ventilo", "coussins", "horloge_mur", "flechettes", "portemanteau"))
    def meuble(m, n, x, y, a=0, z=None, s=1., col=None, r=None): m.L.append(("meuble", (n, x, y, a), dict(z=z, s=s, col=col, r=r), m.boite(n, x, y, a, s) if m.dur(n, z, col, s) else None, n, (x, y)))
    def au_mur(m, n, side, t, z=None, s=1., e=.03, r=None, col=None):
        d = m.J[n]["box"][4] * s + e; x, y = dict(n=(t, r["y1"] - d), s=(t, r["y0"] + d), w=(r["x0"] + d, t), e=(r["x1"] - d, t))[side]; a = dict(n=0, s=180, w=90, e=270)[side]; m.L.append(("au_mur", (n, side, t), dict(z=z, s=s, e=e, r=r, col=col), m.boite(n, x, y, a, s) if m.dur(n, z, col, s) else None, n, (x, y)))
    def lampe(m, n, x, y, r=None, s=1.): m.L.append(("lampe", (n, x, y), dict(r=r, s=s), None, n, (x, y)))
    def boites(s): return [v[3] for v in s.L if v[3]]
    def retire(s):
        """The last big piece goes, and what lay on it."""
        k = next((i for i in range(len(s.L) - 1, -1, -1) if s.L[i][3]), None)
        if k is None: return False
        b = s.L.pop(k)[3]; s.L = [v for v in s.L if v[3] or v[0] == "lampe" or not (b[0] < v[5][0] < b[2] and b[1] < v[5][1] < b[3]) or v[2].get("z") in (None, 0) or v[2]["z"] > 1.3]; return True
    def joue(s, M): [getattr(M, f)(*a, **k) for f, a, k, *_ in s.L]
