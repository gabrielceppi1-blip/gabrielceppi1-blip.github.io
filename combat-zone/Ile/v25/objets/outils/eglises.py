"""The inside of the five churches. python3 eglises.py <name> [vite] [samples]"""
import sys, os, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mlib import *; import sortie as SO
from anciens import lire, morceaux
from base import Paquet
from PIL import Image
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
FEU = (1., .62, .28); E_ = "mag_eglise"
class Eg:
    def __init__(s, nom): s.nom = nom; s.o, s.C, s.a, s.mats, s.b = lire(nom); s.F = Forme(hash(nom) % 97 + 3 if False else sum(map(ord, nom))); s.vitres = []; s.points = []; s.ote = {}; s.neuf = {}; s.garde_c = np.ones(len(s.C), bool); s.occ = [t[..., :3] for k, t in s.o.items() if k[0] in ("near", "in", "meuble") and "itra" not in k[1]]; s.sol = None
    def enleve(s, m, f, l="near"):
        """Throws away the loose bodies of a material whose box (low, high) says f."""
        T = s.o[(l, m)]; k = np.ones(len(T), bool)
        for i in morceaux(T): P = T[i][..., :3].reshape(-1, 3); k[i] = not f(P.min(0), P.max(0))
        s.o[(l, m)] = T[k]; s.neuf[(l, m)] = 1; return int((~k).sum())
    def enleve_col(s, lo, hi): m, M = s.C.min(1), s.C.max(1); q = ((m >= np.array(lo) - 1e-3) & (M <= np.array(hi) + 1e-3)).all(1); s.garde_c &= ~q; return int(q.sum())
    def mur(s, p, d):
        """How far the first wall is, from p along d."""
        p, d = np.array(p, float), np.array(d, float); T = np.concatenate(s.occ); a, u, v = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; h = np.cross(d, v); q = (u * h).sum(1); k = np.abs(q) > 1e-9; f = np.where(k, 1 / np.where(k, q, 1), 0); w = p - a; x = f * (w * h).sum(1); g = np.cross(w, u); y = f * (g @ d); t = f * (v * g).sum(1); t = t[k & (x >= 0) & (y >= 0) & (x + y <= 1) & (t > .02)]; return float(t.min()) if len(t) else 99.
    # ----- pieces, front to the south, foot at 0 -----
    def bougie(s, x, y, z, h=.22, r=.018, allume=True, pied=True):
        F = s.F
        with F(x, y, z):
            if pied: F.tour([(.055, 0), (.05, .012), (.014, .03), (.022, .07), (.012, .10), (.03, .125)], "dore", 8, (70, 230, 10), E_)
            z0 = .125 if pied else 0; F.tour([(r, z0), (r * .95, z0 + h)], "cire", 7, (120, 0, 0), E_, lid="cire")
            if allume: F.tour([(.0, z0 + h + .004), (.010, z0 + h + .02), (.0, z0 + h + .055)], "flamme", 5, (190, 200, 0), "mag_vitrail"); s.points.append([*F.P((0, 0, z0 + h + .06)).tolist(), 5., FEU])
    def banc(s, w=1.95):
        """A pew, whoever sits looks to the south."""
        F = s.F; c = (105, 0, 25); B = lambda a, b, f="xXyYZ": F.boite(a, b, "bois_c", f, c, 1.4, E_)
        for q in (-w / 2, w / 2 - .05):
            B((q, -.24, 0), (q + .05, .20, .46)); B((q, -.02, .46), (q + .05, .22, .98)); F.tour([(.05, -.026), (.05, .026)], "bois_c", 8, c, E_, o=(0, 0, 0)) if False else None; B((q - .008, -.25, .60), (q + .058, .23, .635)); B((q, .05, .98), (q + .05, .19, 1.04))
        B((-w / 2 + .05, -.22, .41), (w / 2 - .05, .16, .45), "yYZz"); B((-w / 2 + .05, .14, .52), (w / 2 - .05, .17, .96), "yYZ"); B((-w / 2 + .05, .17, .66), (w / 2 - .05, .30, .685), "yYZz"); B((-w / 2 + .05, .24, .08), (w / 2 - .05, .40, .12), "yYZ")
        for k in range(3):
            if F.r.random() < .75: x = F.r.uniform(-w / 2 + .2, w / 2 - .2); F.boite((x - .06, .19, .685), (x + .06, .285, .72), F.r.choice(["rouge", "vert", "brun", "bleu"]), "xXyYZ", (150, 0, 20), 1)
        F.boite((-w / 2 + .12, -.20, .45), (w / 2 - .12, .10, .475), "rouge", "xXyYZ", (210, 0, 40), 2.5); F.bute((-w / 2, -.25, 0), (w / 2, .22, .98))
    def autel(s, w=2.7, p=1.0, h=.98, n=3):
        F = s.F; F.boite((-w / 2, -p / 2, 0), (w / 2, p / 2, h - .05), "pierre", "xXyY", (180, 0, 30), 1.6, E_); F.boite((-w / 2 - .08, -p / 2 - .08, h - .05), (w / 2 + .08, p / 2 + .08, h), "pierre", "xXyYZz", (160, 0, 10), 1.6, E_); F.boite((-w / 2 - .05, -p / 2 - .05, 0), (w / 2 + .05, p / 2 + .05, .12), "pierre", "xXyYZ", (180, 0, 50), 1.6, E_); s.nappe(w, p, h); R = EGLISE
        for k in range(3): x = -w / 2 + w * (k + .5) / 3; F.quad(E_, [(x - .26, -p / 2 - .004, .22), (x + .26, -p / 2 - .004, .22), (x + .26, -p / 2 - .004, .74), (x - .26, -p / 2 - .004, .74)], [R["frise"][0] + .0313 * (k * 2 + 1) - .0156, R["frise"][1] + .004, .0313, R["frise"][3] - .008], (170, 0, 10))
        for k in range(n): d = w / 2 - .22 - k * .24; [s.bougie(q * d, .12 + .05 * k, h + .006, .20 + .07 * k) for q in (-1, 1)]
        with F(.0, -.08, h + .01, 0, 28): F.boite((-.22, -.16, 0), (.22, .16, .03), "rouge", "xXyY", (140, 0, 0), 1); F.quad(E_, [(-.21, -.15, .032), (.21, -.15, .032), (.21, .15, .032), (-.21, .15, .032)], R["livre"], (210, 0, 0))
        F.bute((-w / 2 - .08, -p / 2 - .08, 0), (w / 2 + .08, p / 2 + .08, h))
    def nappe(s, w, p, h, tombe=.42):
        """The cloth: over the top, falling in front and at both ends."""
        F = s.F; u, v, a, b = EGLISE["nappe"]; e = .012; c = (225, 0, 5); m = lambda t: u + a * min(1, max(0, t)); y0, y1, x0, x1 = -p / 2 - .085, p / 2 + .02, -w / 2 - .085, w / 2 + .085; z = h + e
        F.quad(E_, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [u, v + .001, a, b * .2], c); F.quad(E_, [(x0, y0 - .004, z - tombe), (x1, y0 - .004, z - tombe), (x1, y0 - .004, z), (x0, y0 - .004, z)], [u, v + b * .30, a, b * .62], c)
        for x, g in ((x0 - .004, 1), (x1 + .004, -1)): q = [(x, y1, z - tombe * 1.2), (x, y0, z - tombe * 1.2), (x, y0, z), (x, y1, z)]; F.quad(E_, q if g > 0 else [q[1], q[0], q[3], q[2]], [u, v + b * .2, a * .36, b * .72], c)
    def orgue(s, w=3.3, h=3.7):
        F = s.F; R = EGLISE["orgue"]; B = lambda a, b, f="xXyYZ", c=(105, 0, 25): F.boite(a, b, "bois_c", f, c, 1.6, E_)
        B((-w / 2, 0, 0), (w / 2, .95, 1.15)); B((-w / 2 - .06, -.05, 1.15), (w / 2 + .06, 1.0, 1.24), "xXyYZz"); B((-w / 2, .10, 1.24), (w / 2, .95, h), "xXYZ"); F.quad(E_, [(-w / 2, .10, 1.24), (w / 2, .10, 1.24), (w / 2, .10, h), (-w / 2, .10, h)], R, (90, 40, 10)); n = 15
        for i in range(n):                                   # the front pipes stand out
            c = abs(i - n // 2); L = [1.95, 1.75, 1.6, 1.45, 1.6, 1.78, 1.5, 1.35][c]; x = (i - n // 2) * w / (n + 1); r_ = .085 - .003 * c; F.tour([(.03, 1.25), (r_, 1.42), (r_, 1.25 + L)], "gris", 8, (60, 220, 10), o=(x, .10, 0), lid="noir"); F.boite((x - .035, .10 - r_ - .004, 1.50), (x + .035, .10 - r_ + .01, 1.545), "noir", "yZz", (120, 0, 0), 1)
        B((-w / 2 - .07, -.08, h - .16), (w / 2 + .07, 1.0, h), "xXyYZz"); [B((q - .07, -.02, 1.24), (q + .07, .16, h - .16), "xXy") for q in (-w / 2 + .07, w / 2 - .07)]
        F.boite((-.72, -.34, .74), (.72, 0, .80), "noir", "xXyYZz", (60, 0, 10), 2); [F.boite((-.68, -.32 + k * .13, .80 + k * .07), (.68, -.20 + k * .13, .825 + k * .07), "blanc", "xXyYZ", (70, 0, 0), 2) for k in range(2)]; [F.boite((-.66 + j * .0585, -.25 + k * .13, .825 + k * .07), (-.63 + j * .0585, -.20 + k * .13, .84 + k * .07), "noir", "xXyZ", (60, 0, 0), 1) for k in range(2) for j in range(23) if j % 7 not in (2, 6)]; [B((q - .03, -.32, 0), (q + .03, -.02, .74), "xXyY") for q in (-.70, .70)]
        with F(0, -.03, 1.02, 0, -18): F.quad(E_, [(-.24, 0, 0), (.24, 0, 0), (.24, 0, .32), (-.24, 0, .32)], EGLISE["livre"], (210, 0, 0))
        B((-.55, -.98, .46), (.55, -.68, .50), "xXyYZz"); [B((q - .03, -.96, 0), (q + .03, -.70, .46), "xXyY") for q in (-.48, .48)]; F.bute((-w / 2 - .06, -.05, 0), (w / 2 + .06, 1., h)); F.bute((-.72, -.34, 0), (.72, 0, .9)); F.bute((-.55, -.98, 0), (.55, -.68, .5)); [s.bougie(q, -.02, 1.245, .12) for q in (-1.2, 1.2)]
    def harmonium(s):
        F = s.F; B = lambda a, b, f="xXyYZ": F.boite(a, b, "bois_c", f, (100, 0, 25), 1.4, E_); B((-.62, -.02, 0), (.62, .36, 1.02)); B((-.66, -.06, 1.02), (.66, .38, 1.06), "xXyYZz"); B((-.62, -.28, .62), (.62, -.02, .70), "xXyYZz"); F.boite((-.54, -.26, .70), (.54, -.06, .722), "blanc", "xXyYZ", (70, 0, 0), 2); [F.boite((-.52 + j * .0585, -.16, .722), (-.49 + j * .0585, -.06, .738), "noir", "xXyZ", (60, 0, 0), 1) for j in range(18) if j % 7 not in (2, 6)]; [B((q - .03, -.26, 0), (q + .03, -.20, .62), "xXyY") for q in (-.56, .56)]; [B((q - .11, -.10, .10), (q + .11, .06, .13), "xXyYZ") for q in (-.16, .16)]
        with F(0, -.03, 1.06, 0, -14): F.quad(E_, [(-.2, 0, 0), (.2, 0, 0), (.2, 0, .27), (-.2, 0, .27)], EGLISE["livre"], (210, 0, 0))
        F.quad(E_, [(-.5, -.024, .76), (.5, -.024, .76), (.5, -.024, .98), (-.5, -.024, .98)], [EGLISE["orgue"][0], EGLISE["orgue"][1] + .04, EGLISE["orgue"][2], .05], (90, 60, 0)); F.bute((-.66, -.28, 0), (.66, .38, 1.06)); F.boite((-.2, -.80, .46), (.2, -.46, .50), "rouge", "xXyYZz", (190, 0, 10), 1); [F.tube([(a, b, 0), (a * .7, b + .06, .46)], .016, "brun", 5, (130, 0, 10)) for a in (-.17, .17) for b in (-.76, -.56)]
    def confessionnal(s, w=1.25, p=1.0):
        F = s.F; B = lambda a, b, f="xXyYZ": F.boite(a, b, "bois_c", f, (105, 0, 25), 1.6, E_); F.pile.append((F.A, F.o)); F.A = F.A @ np.diag([1, p, 1.]); B((-w, .95, 0), (w, 1.0, 2.35), "xXyYZ")
        for q in (-w, -.42, .37, w - .05): B((q, 0, 0), (q + .05, .96, 2.35), "xXy")
        B((-w - .05, -.05, 2.35), (w + .05, 1.02, 2.47), "xXyYZz"); B((-w, 0, 0), (w, .95, .10), "xXyZ"); B((-.42, 0, .10), (.42, .04, .95), "xXyYZ"); B((-.55, -.02, 2.47), (.55, .10, 2.72), "xXyYZ")
        for a, b in ((-w + .05, -.44), (.44, w - .05)): u, v, l, h = EGLISE["rideau_v"]; F.quad(E_, [(a, .04, .28), (b, .04, .28), (b, .04, 2.30), (a, .04, 2.30)], (u, v, l, h), (235, 0, 10)); F.tube([(a, .02, 2.30), (b, .02, 2.30)], .012, "dore", 5, (70, 230, 0), E_); B((a, .5, .42), (b, .95, .46), "yZ")
        F.quad(E_, [(-.42, .10, .95), (.42, .10, .95), (.42, .10, 2.30), (-.42, .10, 2.30)], EGLISE["rideau_v"], (235, 0, 40)); F.quad(E_, [(-.16, -.022, 2.50), (.16, -.022, 2.50), (.16, -.022, 2.69), (-.16, -.022, 2.69)], [EGLISE["dore"][0], EGLISE["dore"][1], .03, .02], (80, 220, 0)); F.bute((-w, -.02, 0), (w, 1.0, 2.7)); F.A, F.o = F.pile.pop()
    def fonts(s, r=.46):
        F = s.F; F.tour([(r * .8, 0), (r * .8, .10), None, (r * .45, .16), (r * .36, .30), (r * .36, .58), (r * .62, .70), None, (r, .78), (r * 1.02, .98), None, (r * .86, .985), (r * .78, .90)], "pierre", 8, (170, 0, 30), E_); F.tri("mag_fiche", [(math.cos(k * .7854) * r * .8, math.sin(k * .7854) * r * .8, .92) for k in range(8)], (0, 0, 1), [(FICHE["bleu"][0] + .02, FICHE["bleu"][1] + .02)] * 8, None, (8, 60, 40)); F.bute((-r * .8, -r * .8, 0), (r * .8, r * .8, .98))
    def benitier(s): F = s.F; F.tour([(.03, -.22), (.12, -.10), (.20, 0), None, (.17, .005), (.10, -.05)], "pierre", 10, (160, 0, 20), E_, o=(0, -.10, 0))
    def cantiques(s, k=0): F = s.F; F.boite((-.24, -.035, 0), (.24, 0, .74), "bois_c", "xXZz", (110, 0, 10), 1, E_); F.quad(E_, [(-.24, -.036, 0), (.24, -.036, 0), (.24, -.036, .74), (-.24, -.036, .74)], EGLISE[f"cantiques{k}"], (130, 0, 5))
    def herse(s, n=11):
        """Rows of small candles on an iron frame."""
        F = s.F; [F.tube([(q, 0, 0), (q, 0, .86)], .015, "noir", 6, (120, 160, 20)) for q in (-.42, .42)]; [F.tube([(q, -.16, .01), (q, .16, .01)], .014, "noir", 5, (120, 160, 20)) for q in (-.42, .42)]
        for k in range(3): z = .80 + k * .09; y = -.10 + k * .10; F.boite((-.50, y - .035, z), (.50, y + .035, z + .012), "noir", "xXyYZz", (120, 160, 20), 1); [s.bougie(-.45 + i * .9 / (n - 1), y, z + .012, F.r.uniform(.04, .13), .013, F.r.random() < .72, False) for i in range(n) if F.r.random() < .82]
        F.boite((-.12, -.30, .55), (.12, -.14, .72), "dore", "xXyYZz", (80, 200, 10), 1, E_); F.bute((-.5, -.16, 0), (.5, .16, 1.05))
    def candelabre(s, h=1.35): F = s.F; F.tour([(.16, 0), (.14, .03), (.03, .07), (.022, h * .5), (.05, h * .55), (.02, h * .6), (.018, h - .08), (.07, h)], "dore", 9, (70, 230, 15), E_); s.bougie(0, 0, h, .34, .028, True, False); F.bute((-.09, -.09, 0), (.09, .09, h))
    def pupitre(s):
        F = s.F; F.tour([(.20, 0), (.17, .04), (.035, .09), (.03, 1.05)], "bois_c", 8, (100, 0, 20), E_)
        with F(0, -.02, 1.08, 0, 32): F.boite((-.27, -.20, -.02), (.27, .20, .01), "bois_c", "xXyYZz", (100, 0, 10), 1, E_); F.quad(E_, [(-.22, -.17, .014), (.22, -.17, .014), (.22, .16, .014), (-.22, .16, .014)], EGLISE["livre"], (210, 0, 0))
        F.bute((-.14, -.14, 0), (.14, .14, 1.2))
    def chaire(s, x, y, z0, z1, a):
        """The bowl of a pulpit with eight sides, its hood and its cloth, on the pillar that carries it."""
        F = s.F
        with F(x, y, 0, a):
            F.tour([(.16, z0 - .62), (.34, z0 - .32), (.74, z0), None, (.78, z0 + .03), (.78, z0 + .09), None, (.72, z0 + .10), (.72, z1 - .08), None, (.80, z1 - .06), (.80, z1)], "bois_c", 8, (100, 0, 25), E_); F.tour([(.66, z1), (.66, z0 + .1)], "bois_c", 8, (120, 0, 80), E_); [F.tube([(math.cos(k * .7854 + .39) * .745, math.sin(k * .7854 + .39) * .745, z0 + .1), (math.cos(k * .7854 + .39) * .745, math.sin(k * .7854 + .39) * .745, z1 - .06)], .03, "dore", 5, (80, 220, 10), E_) for k in range(8)]
            F.tour([(.95, z1 + 1.42), (.98, z1 + 1.50), (.92, z1 + 1.60), None, (.80, z1 + 1.64), (.20, z1 + 1.98), (.05, z1 + 2.2)], "bois_c", 8, (100, 0, 15), E_); F.tri(E_, [(math.cos(-k * .7854) * .95, math.sin(-k * .7854) * .95, z1 + 1.42) for k in range(8)], (0, 0, -1), [(EGLISE["bois_c"][0] + .02 + .01 * k, EGLISE["bois_c"][1] + .03) for k in range(8)], None, (120, 0, 40))
            R = EGLISE["rideau_v"]; F.quad(E_, [(-.24, -.80, z1 - .52), (.24, -.80, z1 - .52), (.24, -.82, z1 + .02), (-.24, -.82, z1 + .02)], R, (230, 0, 0))
    def bouquet(s, x, y, z):
        F = s.F; r = F.r
        with F(x, y, z):
            F.tour([(.06, 0), (.10, .10), (.055, .22), (.075, .26)], "dore", 9, (60, 230, 10), E_)
            for i in range(15):
                a, t, h = r.uniform(0, 360), r.uniform(.02, .12), r.uniform(.12, .30)
                with F(0, 0, .24, a):
                    F.quad("mag_fiche", [(0, 0, 0), (t * .6 + .02, .012, h * .5), (t, 0, h), (t * .4, -.012, h * .5)], F.coupe(FICHE["herbe_f"], .1, .1, 1), (220, 0, 0)); F.quad("mag_fiche", [(t * .4, -.012, h * .5), (t, 0, h), (t * .6 + .02, .012, h * .5), (0, 0, 0)], F.coupe(FICHE["herbe_f"], .1, .1, 1), (220, 0, 0)); c = r.choice(["blanc", "blanc", "rouge", "jaune"])
                    for k in range(5): b = k * 1.2566; F.quad("mag_fiche", [(t, 0, h + .012), (t + math.cos(b - .5) * .02, math.sin(b - .5) * .02, h + .018), (t + math.cos(b) * .04, math.sin(b) * .04, h + .008), (t + math.cos(b + .5) * .02, math.sin(b + .5) * .02, h + .018)], F.coupe(FICHE[c], .05, .05, 1), (190, 0, 0))
    # ----- stained glass -----
    def vitraux(s, mats, vers, choix, soleil=None, force=62, sol=0., e=2.):
        """Lays our glass on the inner side of every window. vers(centre) -> inward normal or None. soleil: (direction of the light, windows that receive it) draws the colours on the floor and the beams."""
        F = s.F; n = 0; noms = ["v_monts", "v_ble", "v_riviere", "v_nuit"]; moy = {}; im = np.asarray(Image.open(O + "/images/eglise.png").convert("RGB"), np.float32) / 255
        for m in mats:
            T = s.o[("near", m)]; G = {}
            for i in morceaux(T): P = T[i][..., :3].reshape(-1, 3); G.setdefault(tuple(np.round((P.min(0) + P.max(0)) / 2 / .9).astype(int)), []).append(i)
            for g in sorted(G):
                Q = T[np.concatenate(G[g])][..., :3]; P = Q.reshape(-1, 3); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; N = vers(c, lo, hi)
                if N is None: continue
                N = np.array([*N, 0.]) / np.linalg.norm(N); X = np.array([-N[1], N[0], 0.]); w = [(P @ X).min(), (P @ X).max()]; h = [lo[2], hi[2]]; k = choix(c) if choix else noms[n % 4]; n += 1; u, v, a, b = EGLISE[k]; nz = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0]); Z = Q[(nz @ N) > 1e-7]; Z = Z if len(Z) else Q[(nz @ N) < -1e-7][:, ::-1]
                pl = float((P @ N).max()) + .015; Z = Z + N * (pl - Z @ N)[..., None] if False else Z + N * .02; q = Z.reshape(-1, 3); uv = np.stack([u + a * np.clip((q @ X - w[0]) / (w[1] - w[0]), 0, 1), v + b * np.clip(1 - (q[:, 2] - h[0]) / (h[1] - h[0]), 0, 1)], 1); A = np.concatenate([q, np.broadcast_to(N, q.shape), uv, np.broadcast_to([force, 0, 0, 255.], (len(q), 4))], 1).reshape(-1, 3, 12); F.T.setdefault(("near", "mag_vitrail"), []).append(A)
                if k not in moy: r_ = (np.array([u, v, a, b]) * 2048).astype(int); z = im[r_[1]:r_[1] + r_[3], r_[0]:r_[0] + r_[2]].reshape(-1, 3) ** 2.2; z = z[z.sum(1) > .08].mean(0); moy[k] = z / z.max()
                col = np.clip(moy[k] * .55 + .45, 0, 1); W, H_ = w[1] - w[0], h[1] - h[0]; s.vitres.append([*(c + N * .12).tolist(), float(W), float(H_), float(W * H_ * 26 * e), col.tolist(), N.tolist()])
                if soleil and soleil[1](c, N):
                    d = np.array(soleil[0]); d = d / -d[2]; ct = [np.array([0, 0, 0.]) + X * a_ + N * (c @ N + .05) + np.array([0, 0, z_]) for a_, z_ in ((w[0], h[0]), (w[1], h[0]), (w[1], h[1]), (w[0], h[1]))]; st = lambda p, zz: p + d * (p[2] - zz); f = [st(p, sol + .012) for p in ct]; UV = [(u, v + b), (u + a, v + b), (u + a, v), (u, v)]; nx, ny = 4, 6                      # the pool of colours, faded at its edges
                    bi = lambda L, i, j: (np.array(L[0]) * (1 - i) + np.array(L[1]) * i) * (1 - j) + (np.array(L[3]) * (1 - i) + np.array(L[2]) * i) * j
                    fd = lambda i, j: 255 * min(1, 5 * min(i, 1 - i)) * min(1, 6 * min(j, 1 - j)); V = [(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; X_ = [t for j in range(ny) for i in range(nx) for t in ((j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1), (j * (nx + 1) + i, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i))]
                    if soleil[2](c): F.tri("mag_rais", [bi(f, i, j) for i, j in V], (0, 0, 1), [bi(UV, i, j) for i, j in V], X_, np.array([[250, fd(i, j), 0, 255] for i, j in V]))
                    for t in (.25, .5, .75):                  # three thin sheets make the beam
                        A0, A1 = bi(ct, t, 0), bi(ct, t, 1); L_ = soleil[3](c); B0, B1 = [p + d * min((p[2] - sol), L_) for p in (A0, A1)]; F.tri("mag_rais", [A0, B0, B1, A1, (A0 + A1) / 2, (B0 + B1) / 2], (0, 0, 1), [bi(UV, t, 0), bi(UV, t, .1), bi(UV, t, .9), bi(UV, t, 1), bi(UV, t, .5), bi(UV, t, .5)], [(0, 1, 5), (0, 5, 4), (4, 5, 2), (4, 2, 3)], np.array([[34, 0, 255, 255], [34, 0, 255, 255], [34, 0, 255, 255], [34, 0, 255, 255], [38, 235, 255, 255], [38, 60, 255, 255]]))
        return n
# ==================================================================== the five places
def tourne180(T, cx, cy):
    Q = T.copy(); Q[..., 0] = 2 * cx - T[..., 0]; Q[..., 1] = 2 * cy - T[..., 1]
    if T.shape[-1] > 3: Q[..., 3:5] = -T[..., 3:5]
    return Q
def dalles(F, rect, z, uid, dens=16., pas=1.6):
    x0, y0, x1, y1 = rect; R = EGLISE["dalles"]; g = dict(o=np.array([x0, y0, z]), ax=np.array([1., 0, 0]), ay=np.array([0, 1., 0]), w=x1 - x0, h=y1 - y0, d=dens, id=uid); y = y0; j = 0
    while y < y1 - 1e-6:
        x = x0; i = 0; yb = min(y1, y + pas)
        while x < x1 - 1e-6:
            xb = min(x1, x + pas); a, b = (xb - x) / pas, (yb - y) / pas; u, v, w, h = R; fx = (i * 7 + j * 3) % 2; q = [(0, 0), (a, 0), (a, b), (0, b)]; F.face(E_, [(x, y, z), (xb, y, z), (xb, yb, z), (x, yb, z)], uv=[(u + w * (1 - p if fx else p), v + h * (1 - t)) for p, t in q], c=(150, 0, 90)); F.quads[-1]["g"] = g; x = xb; i += 1
        y = yb; j += 1
def eglise():
    E = Eg("eglise"); F = E.F; z = .42; b = lambda lo, hi, t: np.allclose(hi - lo, t, atol=.09)
    # out: pews, red strip, old floor, altar and its things, old pulpit
    n = E.enleve("Planches", lambda lo, hi: hi[2] < 1.6 and abs((lo[0] + hi[0]) / 2) < 3.3 and lo[1] > -8.3); n += E.enleve("Planches grises", lambda lo, hi: hi[2] < 1.6 and abs((lo[0] + hi[0]) / 2) < 3.3); E.enleve("Velours rouge", lambda lo, hi: True); E.enleve("Carreaux nef", lambda lo, hi: True)
    E.enleve("Planches", lambda lo, hi: lo[0] > -4 and hi[0] < -1.8 and lo[1] > 4.3 and hi[1] < 6.6 and lo[2] > 1.5 and hi[2] < 5.2); al = lambda lo, hi: lo[1] > 9.2 and hi[1] < 11 and hi[2] < 2.7 and max(abs(lo[0]), abs(hi[0])) < 1.6; [E.enleve(m, al) for m in ("Panneau clair", "Dore", "Lumiere flamme", "Pierre de taille")]; print("bancs otes", n, "chocs", E.enleve_col((-3.2, -7.75, .38), (3.2, 2.3, 1.6)) + E.enleve_col((-1.5, 9.4, .7), (1.5, 10.8, 2.2)))
    for r, i in (((-6, -9, 6, 4), "sol"), ((-9.3, 4, 9.3, 7.7), "t1"), ((-9.3, 7.7, -3.8, 9.9), "t2"), ((3.8, 7.7, 9.3, 9.9), "t3"), ((-3.4, -15.4, 3.4, -9), "t4"), ((-3.9, 7.7, 3.9, 14.6), "t5")): dalles(F, r, z, i)
    with F(0, 0, z):
        for i in range(10):
            for q in (-1, 1):
                with F(q * 2.05, -7.36 + 1.02 * i, 0, 180): E.banc(1.98)
        for k in range(5): R = EGLISE["tapis"]; y = -14.2 + k * 4.3; F.quad(E_, [(.72, y, .012), (.72, y + 4.28, .012), (-.72, y + 4.28, .012), (-.72, y, .012)], R, (235, 0, 60))
        with F(0, 10.15, .32, 180 - 180): E.autel(2.7, 1.0, .98, 3); E.bouquet(-1.75, .1, 0); E.bouquet(1.75, .1, 0)
        for x in (-2.3, 2.3):
            with F(x, 9.6, .32): E.candelabre()
        E.chaire(-2.9, 5.4, 1.62, 2.62, -60)
        with F(1.9, 7.0, 0, 0): E.pupitre()
        # the organ stands on a loft above the great door: both ends of the crossing are ways in and stay free
        yb = -5 - E.mur((1.8, -5, 6.3), (0, -1, 0)); lx = E.mur((0, yb + .6, 5.2), (1, 0, 0)); zt = 4.72; print("tribune : mur du fond", round(yb, 2), "demi-largeur", round(lx, 2)); B_ = lambda lo, hi, f="xXyYZz": F.boite(lo, hi, "bois_c", f, (110, 0, 25), 1.6, E_); prof = 1.75
        B_((-lx, yb, zt - .16), (lx, yb + prof, zt)); B_((-lx, yb + prof - .10, zt - .34), (lx, yb + prof + .02, zt - .10)); B_((-lx, yb + prof - .06, zt + .86), (lx, yb + prof + .03, zt + .94)); n_ = 17
        for k in range(n_ + 1): x = -lx + .05 + (2 * lx - .1) * k / n_; F.tour([(.022, 0), (.034, .10), (.020, .22), (.040, .45), (.020, .66), (.030, .80), (.022, .87)], "bois_c", 6, (110, 0, 20), E_, o=(x, yb + prof - .015, zt))
        for q in (-1, 1):                                    # carved brackets against the walls
            for y in (yb + .25, yb + prof - .2): F.tri(E_, [(q * lx, y - .07, zt - .16), (q * (lx - .85), y - .07, zt - .16), (q * lx, y - .07, zt - 1.05)][::q], (0, -1, 0), [(EGLISE["bois_c"][0] + .01, EGLISE["bois_c"][1] + .01), (EGLISE["bois_c"][0] + .1, EGLISE["bois_c"][1] + .01), (EGLISE["bois_c"][0] + .01, EGLISE["bois_c"][1] + .1)], None, (110, 0, 30)); F.tri(E_, [(q * lx, y + .07, zt - 1.05), (q * (lx - .85), y + .07, zt - .16), (q * lx, y + .07, zt - .16)][::q], (0, 1, 0), [(EGLISE["bois_c"][0] + .01, EGLISE["bois_c"][1] + .1), (EGLISE["bois_c"][0] + .1, EGLISE["bois_c"][1] + .01), (EGLISE["bois_c"][0] + .01, EGLISE["bois_c"][1] + .01)], None, (110, 0, 30)); q_ = [(q * lx, y - .07, zt - 1.05), (q * lx, y + .07, zt - 1.05), (q * (lx - .85), y + .07, zt - .16), (q * (lx - .85), y - .07, zt - .16)]; F.quad(E_, q_ if q < 0 else q_[::-1], F.coupe(EGLISE["bois_c"], .14, 1.2, 1.6), (110, 0, 30))
        F.bute((-lx, yb, zt - .16), (lx, yb + prof, zt), "yYZz"); F.bute((-lx, yb + prof - .06, zt), (lx, yb + prof + .03, zt + .94), "yYZ")
        with F(0, yb + 1.02, zt, 180): E.orgue(min(3.4, 2 * lx - 1.2), 3.75)
        for q in (-1, 1):                                    # a painted band along the nave, between the arches and the ledge
            for k in range(7): R = EGLISE["frise"]; y0_ = -8.9 + k * 1.82; p_ = [(q * (lx - .014), y0_, 5.02), (q * (lx - .014), y0_ + 1.82, 5.02), (q * (lx - .014), y0_ + 1.82, 5.50), (q * (lx - .014), y0_, 5.50)]; F.quad(E_, p_ if q < 0 else [p_[1], p_[0], p_[3], p_[2]], R, (225, 0, 30))
        xm = 4.4 + E.mur((4.4, -5.5, 1.5), (1, 0, 0)); print("mur du bas-cote", round(xm, 2))
        with F(xm - .82, -5.5, 0, 270): E.confessionnal(.96, .80)
        with F(-4.65, -7.9, 0): E.fonts()
        for x, y in ((4.7, 8.6), (-4.75, 8.6)):
            with F(x, y, 0): E.herse()
        for x, a in ((-2.76, 90), (2.76, 270)):
            with F(x, -10.4, 1.05, a): E.benitier()
        for k, (x, a) in enumerate(((-2.77, 90), (2.77, 270))):
            with F(x, 3.35, 2.1, a): E.cantiques(k)
        m = F.marque; m("poussiere", 3.5, -8.0, 3, None, 20, .014); m("poussiere", -4.4, 5.2, 3, None, 80, .014); m("platras", 4.6, 2.9, 1.8, None, 10, .014); m("pas", .1, -11.5, 2.2, None, 90, .016); m("eau", -4.7, -5.6, 1.6, .8, 60, .014)
        for k in range(7):
            with F(F.r.uniform(-2.6, 2.6), F.r.uniform(-8.6, 6.5), .018, F.r.uniform(0, 360)): F.quad(E_, [(-.11, -.08, 0), (.11, -.08, 0), (.11, .08, 0), (-.11, .08, 0)], EGLISE["livre"], (225, 0, 20))
    def vers(c, lo, hi):
        if abs(c[1] - 14.13) < .2: return (0, -1)
        if c[1] > 13: return (-np.sign(c[0]) * .62, -.78)
        if c[1] < -14.9: return (0, 1)
        if hi[0] - lo[0] < .1 or (abs(c[0]) > 8.5): return (-np.sign(c[0]), 0)
        return (0, 1) if c[1] < 5 else (0, -1)
    so = ((-1.30, .26, -.98), lambda c, N: c[0] > 2 and N[0] < -.9 and c[1] > -9.5, lambda c: c[2] < 4, lambda c: 9. if c[2] < 4 else 6.)
    ros = lambda c: "v_rose" if (abs(c[0]) > 8.5 or c[1] < -14.9) else ["v_monts", "v_ble", "v_riviere", "v_nuit"][int(abs(c[1] * 1.3 + c[2] + (c[0] > 0) * 2)) % 4]
    print("vitraux", E.vitraux(("Vitrail 2", "Vitrail 3", "Vitrail rosace"), vers, ros, so, 58, z)); E.sol = "sol"; E.cible = .55; return E
def eglise_creuse():
    E = Eg("eglise_creuse"); F = E.F; F.couche = "near"; T = E.o[("near", "Ruine plancher")]; n = 0
    for i in morceaux(T):
        P = T[i][..., :3].reshape(-1, 3)
        if P[:, 2].max() < 1.0: continue                      # knocked over on purpose
        lo, hi = P.min(0), P.max(0); cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2; T[i] = tourne180(T[i], cx, cy); n += 1; m, M = E.C.min(1), E.C.max(1); q = ((m >= [lo[0] - .1, lo[1] - .1, -.2]) & (M <= [hi[0] + .1, hi[1] + .1, 1.4])).all(1); E.C[q] = tourne180(E.C[q], cx, cy)
    # the ends of the same pews are of another matter: whatever belongs to the pew turns with it
    E.neuf[("near", "Ruine plancher")] = 1; print("bancs tournes", n); z = .1; zc = E.mur((0, 8.5, 3), (0, 0, -1)); print("dessus de l'autel", round(3 - zc, 2))
    with F(0, 0, z):
        with F(-4.6, -11.2, 0): E.fonts(.42)
        with F(4.9, 6.2, 0, 250): E.harmonium()
        with F(4.4, -11.6, .02, 200, -88): E.cantiques(1)
        with F(-4.8, 6.9, 0, 40): E.herse(7)
        for k in range(16):
            with F(F.r.uniform(-4.6, 4.6), F.r.uniform(-11, 5), .012, F.r.uniform(0, 360)): F.quad(E_, [(-.11, -.08, 0), (.11, -.08, 0), (.11, .08, 0), (-.11, .08, 0)], EGLISE["livre"], (235, 0, 90))
        for x, y in ((-5.2, -9.0), (5.1, -6.4), (-5.1, 2.0), (5.2, 3.6), (-4.9, -2.6)): F.marque("verre", x, y, 1.3, None, F.r.uniform(0, 360), .012)
    E.sol = None; E.points = []; return E
def petite(nom):
    """The three small ones keep their rooms: what was missing is added."""
    E = Eg(nom); F = E.F; A = next(g for g in E.a["garni"]["l"] if g[0] == "d_autel"); a = A[4]; z = E.a["sols"][0][4]; E.sol = None; return E, F, A, z
def dessus_autel(E, A, w, p, h):
    F = E.F
    with F(A[1], A[2], A[3], A[4]): E.nappe(w, p, h, .34)
def chapelle():
    E, F, A, z = petite("chapelle")
    dessus_autel(E, A, *TAILLE["chapelle"])
    with F(0, 0, z):
        with F(5.05, -1.55, 0, 270): E.pupitre()
        with F(-3.55, 2.02, 0, 180 + 180): E.harmonium()
        with F(5.0, 1.95, .0, 0): E.herse(9)
        with F(4.45, 2.38, 1.55, 0): E.cantiques(0)
        with F(-7.62, -.2, 1.0, 90): E.benitier()
        with F(-5.2, 1.55, 0): pass
        R = EGLISE["tapis"]
        for k in range(2): x = -4.6 + k * 4.9; F.quad(E_, [(x, -.36, .012), (x + 4.88, -.36, .012), (x + 4.88, .36, .012), (x, .36, .012)], None, (235, 0, 60), uv=[(R[0], R[1] + R[3]), (R[0] + R[2], R[1] + R[3]), (R[0] + R[2], R[1]), (R[0], R[1])])
        F.marque("poussiere", -4.6, -.9, 2.4, None, 0, .014); F.marque("pas", -1.6, .1, 2., None, 0, .02)
        for q in (-1.25, 1.25):
            with F(6.35, q, .16): E.candelabre(1.2)
    print("vitraux", E.vitraux(("Vitrage glass",), lambda c, lo, hi: (0, 1), lambda c: "v_monts", None, 70, z)); return E
def chapelle_lierre():
    E, F, A, z = petite("chapelle_lierre"); dessus_autel(E, A, *TAILLE["chapelle_lierre"])
    with F(0, 0, z):
        with F(-2.15, .85, 0, 90): pass
        with F(1.35, -3.75, 0, 90): E.fonts(.34)
        with F(-1.75, 1.05, .0, 0): pass
        with F(-2.38, -3.0, 0, 90): E.herse(8)
        with F(1.72, .1, 1.5, 270): E.cantiques(1)
        with F(-2.68, -4.0, 1.0, 90): E.benitier()
        for q in (-1.55, .62):
            with F(q, 4.2, .17): E.candelabre(1.1)
        R = EGLISE["tapis"]; F.quad(E_, [(-.16, -4.2, .012), (-.16, 1.1, .012), (-.82, 1.1, .012), (-.82, -4.2, .012)], R, (235, 0, 60))
    def vers(c, lo, hi): return (0, 1) if hi[1] - lo[1] < .06 else (-1, 0)
    print("vitraux", E.vitraux(("Vitrage glass",), vers, None, ((-.80, .10, -.95), lambda c, N: N[0] < -.9 and c[0] < 2.5, lambda c: c[2] < 3, lambda c: 6.), 66, z, 5.)); return E
def eglise_ruine():
    E, F, A, z = petite("eglise_ruine"); dessus_autel(E, A, *TAILLE["eglise_ruine"])
    with F(0, 0, z):
        with F(3.2, 9.4, 0, 0): E.pupitre()
        with F(-10.95, -1.0, 0, 90): E.harmonium()
        with F(11.25, 4.6, 0, 270): E.confessionnal()
        with F(-2.9, -10.7, 0): E.fonts()
        for x in (-2.4, 2.4):
            with F(x, 10.4, 0): E.herse()
        for x in (-1.55, 1.55):
            with F(x, 11.9, .16): E.candelabre()
        R = EGLISE["tapis"]
        for k in range(4): y = -8.2 + k * 4.2; F.quad(E_, [(.66, y, .012), (.66, y + 4.18, .012), (-.66, y + 4.18, .012), (-.66, y, .012)], R, (240, 0, 110))
    def vers(c, lo, hi):
        if c[2] > 9 or (c[1] < -11 and c[2] > 5): return None
        if hi[0] - lo[0] < .1: return (-np.sign(c[0]), 0)
        return (0, 1) if c[1] < 0 else (0, -1)
    print("vitraux", E.vitraux(("Vitrage glass",), vers, None, ((-.80, .12, -.95), lambda c, N: N[0] < -.9, lambda c: True, lambda c: 8.), 60, z, 2.4)); return E
TAILLE = dict(chapelle=(1.9, .62, 1.09), chapelle_lierre=(1.9, .62, 1.09), eglise_ruine=(2.1, .66, 1.09))
def mesure_autel():
    """The true size of the altar of V1.8 (d_autel), where the cloth goes."""
    j = json.load(open(S + "/v18/meubles/f/plus_dedans_meubles.json")); b = np.fromfile(S + "/v18/meubles/f/plus_dedans_meubles.bin", np.uint8); P = []
    for p in j["assets"]["d_autel"]["parts"]["near"]: P.append(b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]))
    P = np.concatenate(P); t = P[np.abs(P[:, 2] - .96) < .18]; h = np.unique(P[:, 2].round(2)); print("d_autel", P.min(0).round(2), P.max(0).round(2), "etages", h.tolist()[:40]); return P
def fend(T, L=.42):
    """Cuts long triangles in two at the middle of their longest side, until none is longer than L: the light is kept at the corners."""
    fini = []; T = T.copy()
    for _ in range(14):
        P = T[..., :3]; e = np.stack([np.linalg.norm(P[:, (i + 1) % 3] - P[:, i], axis=1) for i in range(3)], 1); k = e.max(1) > L; fini.append(T[~k]); T, e = T[k], e[k]
        if not len(T): break
        i = e.argmax(1); r = np.arange(len(T)); a, b, c = T[r, i], T[r, (i + 1) % 3], T[r, (i + 2) % 3]; m = (a + b) / 2; T = np.concatenate([np.stack([a, m, c], 1), np.stack([m, b, c], 1)])
    return np.concatenate(fini + [T])
def ecrit(E, args):
    """The building again, with its new inside: what did not change is copied byte for byte."""
    F, nom = E.F, E.nom; CU = O + "/cuisson"; spp = next((a for a in args if a.isdigit()), "48"); G = SO.rects(F) if F.quads else {}; K = {k: SO.compact(fend(np.concatenate(v)) if k[0] == "meuble" and k[1] in (E_, "mag_fiche") else np.concatenate(v)) for k, v in F.T.items()}; dg = json.load(open(S + "/v18/meubles/f/plus_dedans_meubles.json"))["assets"]; mb = [k for k in K if k[0] == "meuble"]
    if "vite" not in args and (mb or F.quads):
        P, N = [np.zeros((0, 3))], [np.zeros((0, 3))]
        for k in mb: A, inv, C = K[k]; v = C - A[:, :3]; d = np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9); P.append(A[:, :3] + v * np.minimum(.12, .03 / d) + A[:, 3:6] * .008); N.append(A[:, 3:6])
        import maisons as V18
        occ = [t[..., :3].reshape(-1, 3) for k, t in E.o.items() if k[0] in ("near", "in", "meuble") and not k[1].startswith(("Vitr", "Lumiere"))] + [K[k][0][K[k][1]][:, :3] for k in K if k[1] not in ("mag_vitrail", "mag_rais", "mag_traces", "Vitrage glass")]
        for it in E.a.get("garni", {}).get("l", []): occ += [q[1][q[3].ravel()] for q in V18.pose(it)]
        Q = np.array([q["p"] for q in F.quads], np.float32) if F.quads else np.array([[(0, 0, -50), (1, 0, -50), (1, 1, -50), (0, 1, -50)]], np.float32); L = np.array([SO.leg(q, G) for q in F.quads], np.float32) if F.quads else np.array([[(0, 0), (.02, 0), (.02, .02), (0, .02)]], np.float32)
        np.savez(f"{CU}/{nom}.npz", P=np.concatenate(P).astype(np.float32), N=np.concatenate(N).astype(np.float32), O=np.concatenate(occ).astype(np.float32), Q=Q, L=L)
        la = [[*l, 60, (1, .74, .46)] for l in E.a.get("lamps", [])]; json.dump(dict(sol=next((i for i, k in enumerate(G) if k == "sol"), 0), S=1024, rects=[[v["x"], v["y"], v["w"], v["h"]] for v in G.values()] or [[0, 0, 20, 20]], lampes=[], frigos=[], vitres=E.vitres, points=E.points + la, ciel=3.), open(f"{CU}/{nom}.json", "w"))
        r = subprocess.run(["flock", S + "/v16/blender.lock", S + "/blender/env/bin/python", O + "/outils/cuire_mag.py", nom, spp], capture_output=True, text=True); print("\n".join(l for l in (r.stdout + r.stderr).split("\n") if "LUM" in l or "rror" in l)[-1500:])
    e = None
    if mb or F.quads:
        D = np.load(f"{CU}/{nom}_hdr.npz"); k_ = D["k"].astype(np.float32); A_ = D["a"].astype(np.float32); J = json.load(open(f"{CU}/{nom}.json"))
        if F.quads: r = J["rects"][J["sol"]]; q = A_[r[1]:r[1] + r[3], r[0]:r[0] + r[2]].mean(-1); g = E.cible / float(np.median(q[q > .005]))
        else:                                                   # as bright as the furniture that was already there
            v = [E.b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4)[:, :3] for p in E.a["parts"].get("meuble", []) if "k" in p]; old = (np.concatenate(v) / 255.) ** 2 * 9; g = float(np.median(old.mean(1)) / max(1e-4, np.median(k_.mean(1)))) * 1.15
        dou = lambda q: np.where(q > 2.2, 2.2 + 1.6 * np.tanh((q - 2.2) / 3.2), q); w = lambda q: (np.sqrt(np.clip(dou(q * g) / 9, 0, 1)) * 255).round().astype(np.uint8); e = w(k_); print("force", round(g, 2))
        if F.quads: Image.fromarray(w(A_)).save(f"{O}/sortie/lum_{nom}.webp", quality=95)
    if not F.quads and os.path.exists(f"{O}/sortie/lum_{nom}.webp"): os.remove(f"{O}/sortie/lum_{nom}.webp")      # these rooms keep the light picture of the game
    P_ = Paquet(); cp = lambda o, n: P_.store(E.b[o:o + n].copy()); a = {k: v for k, v in E.a.items() if k not in ("parts", "col", "garni")}; a["parts"] = {}
    for l, L in E.a["parts"].items():
        for p in L:
            if (l, p["m"]) in E.neuf:
                T = E.o[(l, p["m"])]
                if len(T): a["parts"].setdefault(l, []).append(P_.part(p["m"], T))
                continue
            d = dict(p); n = p["n"]; d["p"] = cp(p["p"], n * 8); d["r"] = cp(p["r"], n * 4); d["u"] = cp(p["u"], n * 8); d["x"] = cp(p["x"], p["i"] * (4 if p["w"] else 2)); "l" in p and d.__setitem__("l", cp(p["l"], n * 8)); "k" in p and d.__setitem__("k", cp(p["k"], n * 4)); "c" in p and d.__setitem__("c", cp(p["c"], n * 4)); a["parts"].setdefault(l, []).append(d); P_.mats[p["m"]] = 1
    e0 = 0; dern = lambda m: m in ("mag_rais", "mag_traces")
    for (l, m), (A, inv, C) in K.items():
        T = A[inv].reshape(-1, 3, 12); mn, mx = A[:, :3].min(0), A[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5); ps = np.zeros((len(A), 4), np.uint16); ps[:, :3] = np.round((A[:, :3] - mn) / sz * 65535); nn = np.zeros((len(A), 4), np.int8); nn[:, :3] = np.round(np.clip(A[:, 3:6], -1, 1) * 127); ix = inv.astype(np.uint32 if len(A) > 65535 else np.uint16)
        p = dict(m=m, n=len(A), i=len(ix), w=int(ix.dtype == np.uint32), p=P_.store(ps), r=P_.store(nn), u=P_.store(A[:, 6:8].astype(np.float32)), x=P_.store(ix), mn=[round(float(v), 5) for v in mn], sz=[round(float(v), 5) for v in sz], c=P_.store(np.clip(np.round(A[:, 8:12]), 0, 255).astype(np.uint8)))
        if l == "meuble": k = np.full((len(A), 4), 255, np.uint8); k[:, :3] = e[e0:e0 + len(A)]; e0 += len(A); p["k"] = P_.store(k)
        a["parts"].setdefault(l, []).append(p); P_.mats[m] = 1
    if F.quads:
        Q = F.quads; A = np.array([[*p, *SO.normale(q["p"]), *u, *l, *q["c"], 255] for q in Q for p, u, l in zip(q["p"], q["uv"], SO.leg(q, G))]); X = np.array([[4 * i + j for j in (0, 1, 2, 0, 2, 3)] for i in range(len(Q))]).ravel(); mn, mx = A[:, :3].min(0), A[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5); ps = np.zeros((len(A), 4), np.uint16); ps[:, :3] = np.round((A[:, :3] - mn) / sz * 65535); nn = np.zeros((len(A), 4), np.int8); nn[:, :3] = np.round(A[:, 3:6] * 127)
        a["parts"].setdefault("in", []).append(dict(m=E_, n=len(A), i=len(X), w=0, p=P_.store(ps), r=P_.store(nn), u=P_.store(A[:, 6:8].astype(np.float32)), x=P_.store(X.astype(np.uint16)), mn=[round(float(v), 5) for v in mn], sz=[round(float(v), 5) for v in sz], l=P_.store(A[:, 8:10].astype(np.float32)), c=P_.store(np.clip(A[:, 10:14], 0, 255).astype(np.uint8))))
    for l in a["parts"]: a["parts"][l].sort(key=lambda p: dern(p["m"]))
    c = np.concatenate([E.C[E.garde_c], np.array(F.col, np.float32).reshape(-1, 3, 3)]).astype(np.float32); a["col"] = dict(n=len(c), p=P_.store(c))
    if "garni" in E.a: g = E.a["garni"]; n = sum(p["n"] * 3 for it in g["l"] for p in dg[it[0]]["parts"]["near"]); a["garni"] = dict(l=g["l"], k=cp(g["k"], n) if g["k"] >= 0 else -1)
    P_.assets[nom] = a; M_ = {**E.mats, **SO.MATS, **{m: SO.mg("", "mag_eglise_col.webp") for m in ("mag_eglise", "mag_vitrail", "mag_rais")}}; P_.ecrit(f"{O}/sortie/{nom}", M_); tr = lambda L: sum(p["i"] // 3 for p in L); print(nom, f"{len(P_.blob) / 1e6:.2f} Mo", {l: tr(L) for l, L in a["parts"].items()}, "avant", {l: tr(L) for l, L in E.a["parts"].items()}, "ajoute", {k[1]: len(v[1]) // 3 for k, v in K.items()}, "col", len(E.C), "->", len(c))
if __name__ == "__main__":
    Image.open(O + "/images/eglise_p.png").convert("RGB").resize((2048, 1192)).save("/dev/null", "PNG") if False else None
    if sys.argv[1] == "mesure": mesure_autel()
    else: ecrit(globals()[sys.argv[1]](), sys.argv[2:])
