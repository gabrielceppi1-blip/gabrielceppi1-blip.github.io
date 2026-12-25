"""python petits.py [vite|lum] <name> … : the ten small buildings of the small maps that no finished model could stand for. Same footprint, same doors, same floors as the old thing they replace. maison_pet_01..08 through batir26.py, halle_pet and serre_pet by hand."""
import sys, os; O = os.path.dirname(os.path.abspath(__file__)); M26 = O + "/../../maisons/outils"; sys.path.insert(0, M26)
import libre26, liste26, montambre
from liste26 import *; from extras26 import *
from montambre2 import BASE
b = lambda k, **d: {**{q: v for q, v in BASE[k].items()}, **d}
H3 = lambda a, b_, c: [a, b_, c]
def escalier_dehors(cote, a, b_, z, larg=1.2):
    """Iron stairs outside, along a front from a up to b, to a landing at z level with the terrace (the way up of the old garage)."""
    def f(s, B, C, near):
        r = C.F[cote]; u0, u1 = s.face(cote, a), s.face(cote, b_); sg = 1 if u1 > u0 else -1; L = abs(u1 - u0); n = round(z / .19); e0, e1 = .4, .4 + larg
        for i in range(n if not (B.loin or B.moyen) else 0): x = u0 + sg * L * i / n; x2 = u0 + sg * L * (i + 1) / n; B.boite(r, min(x, x2), max(x, x2) + .02, z * (i + 1) / n - .04, z * (i + 1) / n, e0, e1, BP, "xXyYzZ", 10)
        for e in (e0, e1): B.tube([r.p(u0, .02, e), r.p(u1, z - .1, e)], .07, BP, 6, 10); B.tube([r.p(u0, 1.0, e), r.p(u1, z + .95, e)], .03, BP, 5, 10); k = 7 if not (B.loin or B.moyen) else 2; [B.tube([r.p(u0 + (u1 - u0) * i / k, z * i / k, e), r.p(u0 + (u1 - u0) * i / k, z * i / k + .98, e)], .022, BP, 4, 10) for i in range(k + 1)]
        p = lambda *q: r.P(np.array(q, float)); q = p((u0 - sg * .2, 0, e0), (u0 - sg * .2, 0, e1), (u1, z, e1), (u1, z, e0)); B.bute(q); B.bute(q[::-1]); B.bloc(r, *sorted((u1, u1 + sg * 1.5)), z - .12, z, -.3, e1); B.boite(r, *sorted((u1, u1 + sg * 1.5)), z - .1, z, .0, e1, BP, "xXyYzZ", 10); [B.boite(r, *sorted((v, v + sg * .08)), -.5, z - .1, e1 - .1, e1, BP, "xXzZ", 10) for v in (u1 + sg * 1.35, u1)]
        for c, d in (((u1 + sg * 1.5, e0), (u1 + sg * 1.5, e1)), ((u1, e1), (u1 + sg * 1.5, e1))): B.tube([r.p(c[0], z + .95, c[1]), r.p(d[0], z + .95, d[1])], .03, BP, 5, 10); [B.tube([r.p(*w[:1], z, w[1]), r.p(*w[:1], z + .95, w[1])], .022, BP, 4, 10) for w in (c, d)]; B.bute(p((c[0], z, c[1]), (d[0], z, d[1]), (d[0], z + .95, d[1]), (c[0], z + .95, c[1])))
    return f
R3 = [["entree", "sejour", "cuisine", "bureau"], ["palier", "chambre", "chambre", "bain"], ["palier", "chambre", "sejour", "bureau"]]
im = b("immeuble", vide=(-1.7, -.7, 1.7, 2.7), hs=(3.0, 2.95, 2.9), ouvert=3, pile=[4, 4, 4], terrasse=1, genou=1.0, roles=R3, coins=(PT, .32), soub=(PT, .5), toit=dict(mat=Z_, pente=.5, plat=True), fw=1.0, fh=1.5, pas=3.0, cotes=.6, tb=0, porte=pt("panneaux", tour="bloc", imposte=1), corniche=None, chem=[])
rs = b("residence", hs=(3.0, 2.85, 2.8), ouvert=3, pile=[3, 3, 3], roles=R3, fw=1.0, fh=1.45, pas=2.8, cotes=.7, porte=pt("panneaux", tour="bloc", imposte=1))
ca = dict(vide=(-4.7, -4.7, -1.3, -1.3), pied=(-6., -6., 6., 6.), s0=.15, portes=[("s", 1.5, 1.16), ("n", 1.5, 1.16)], hs=(3.0, 2.95, 2.9), ouvert=3, pile=[3, 3, 3], terrasse=1, genou=1.0, bas=-1.4, soub=(PT, .5), toit=dict(mat=Z_, pente=.5, plat=True), fen=bl(croix=1), volets=None, tb=10, tpo=10, porte=pt("panneaux", tour="bloc"), porte2=dict(porte="planches", tpo=10), roles=[["entree", "cafe", "dortoir"], ["palier", "dortoir", "bureau"], ["palier", "dortoir", "conseil"]], bporte=["Porte verte", "Porte verte"], cotes=.8, chem=[], auvents=[(0, "zinc")])
ga = b("garage", hs=(4.5,), genou=.95, terrasse="dehors", breche=("e", -3.4, -4.55), soub=(PT, .4), toit=dict(mat=Z_, pente=.5, plat=True), fen=bl(croix=1, bars=2), fw=1.5, fh=1.4, pas=3.2, volets=None, porte=pt("vitree", imposte=0), panneau=("s", -2.4, 3.25, 2, 3.2), ens26=1, chem=[], roles=[["garage", "garage", "bureau", "remise"]], sporte=["planches", "planches"])
ga["portes"] = [("s", 3.15, 1.16), ("s", -2.4, 2.6), ("n", 3.8, 1.16)]
liste26.D.update(
    maison_pet_01={**im, **dict(murs=[(0, BR, 0), (3.3, CR, 12)], fen=pi(clef=1, croix=1, imposte=1), volets="panneaux", tv=10, tpo=10, bandeaux=[(-.1, PT, .14)], fleurs=.5, balcon=("s", 1, 0., 4.2, .95), bporte=["Porte bleue", "Porte bleue"], plus=[fl(3, 11, 0)])},
    maison_pet_11={**im, **dict(murs=[(0, BC, 0)], fen=br(BR, croix=1), volets=None, tpo=4, bandeaux=[(-.1, PT, .14), (2.85, PT, .14)], fleurs=.3, coins=(BR, .3), bporte=["Porte verte", "Porte verte"], plus=[fl(12, 0)], graine=3)},
    maison_pet_02=b("maison_bardage", ep=.3, murs=[(0, MO, 0), (.65, CL, 11)], toit=dict(mat=Z_, pente=.7, ov=.5, og=.5, rive=BP), fen=bl(croix=1, pierre=BP, tp=0), volets=None, tb=0, tpo=0, chem=[(-.3, .3, .9, .7, BR, 1)], porches=[dict(cote="s", x=2.4, w=3.4, prof=1.6, bas=2.75, garde=True, xp=3.1)], porte=pt("vitree"), fleurs0=.5, bporte=["Porte blanche", "Porte brune"], plus=[fl(12, 0)]),
    maison_pet_03=b("isba", murs=[(0, MO, 0), (.75, RP, 5)], toit=dict(mat=P_, pente=1.0, ov=.6, og=.6), fen=bo(croix=1), volets="planches", tv=10, tb=0, tpo=10, chem=[(-.2, .3, 1., .8, MO, 1)], porches=[dict(cote="s", garde=True, x=.69, w=2.8, prof=1.5, bas=2.9, xp=.69)], porte=pt("panneaux"), fleurs0=.7, bporte=["Porte bleue", "Porte brune"], plus=[fl(3, 12)]),
    maison_pet_04=b("cabane_tole", ep=.2, murs=[(0, MO, 0), (.55, CL, 10)], toit=dict(mat=Z_, pente=.42, ov=.35, og=.35, rive=BP), fen=bl(croix=1, pierre=BP, tp=0), volets=None, tb=0, tpo=0, chem=[(-.3, .2, .8, .6, BR, 1)], porte=pt("planches"), bporte=["Porte blanche"], sporte=["planches"], dedans="bois", plus=[]),
    maison_pet_05={**ga, **dict(murs=[(0, BR, 0), (1.1, CR, 12)], coins=(PT, .3), tb=0, tpo=2, porte2=dict(porte="planches", tpo=2), bporte=["Porte bleue", "Porte bleue"], plus=[escalier_dehors("e", 4.75, -3.25, 4.56)])},
    maison_pet_15={**ga, **dict(murs=[(0, CR, 0), (3.2, CR, 10)], coins=(BR, .3), tb=11, tpo=11, porte2=dict(porte="planches", tpo=11), bporte=["Porte rouge", "Porte rouge"], graine=2, plus=[escalier_dehors("e", 4.75, -3.25, 4.56)])},
    maison_pet_06=dict(pied=(-15.0, -5.1, 15.0, 5.1), s0=.22, portes=[("w", -1.12, 2.0), ("e", -3.0, 1.2)], hs=(5.95, 3.6), ouvert=2, genou=.6, bas=-1.2, pieces=2, pieces2=4, murs=[(0, BR, 0), (6.1, BC, 0)], coins=(PT, .36), soub=(PT, .6), toit=dict(mat=Z_, pente=.5, ov=.4, og=.35, rive=BP), fen=br(BC, croix=0, bars=3), fw=1.6, fh=2.6, pas=5.2, cotes=.5, volets=None, tb=10, tpo=10, bandeaux=[(-.12, PT, .16)], chem=[(-.36, .4, 2.4, .9, BR, 1), (.2, .4, 1.2, .9, BR, 2)], porte=pt("planches"), porte2=dict(porte="planches", tpo=10), dedans="brut", cables=1, roles=[["garage", "atelier"], ["grange", "atelier", "bureau", "remise"]], bporte=["Porte bleue", "Porte bleue"], sporte=["planches", "planches"]),
    maison_pet_07={**ca, **dict(murs=[(0, MO, 0), (1.1, CR, 5)], coins=(PT, .32), tv=7, volets="planches", tpo=7)},
    maison_pet_17={**ca, **dict(murs=[(0, BC, 0), (3.2, CR, 1)], coins=(BR, .3), fen=br(BR, croix=1), bandeaux=[(-.1, PT, .14)], graine=4)},
    maison_pet_08=dict(pied=(-1.8, -1.75, 1.9, 1.75), s0=.08, portes=[("e", -.4, 1.05)], hs=(2.5,), ouvert=1, ep=.14, bas=-1., cables=0, lanterne=0, murs=[(0, CL, 11), (.95, CL, 0)], toit=dict(mat=Z_, pente=.55, croupe="plein", ov=.4, rive=BP), fen=bl(croix=0, bars=0, pierre=BP, tp=11), fw=1.5, fh=1.15, pas=2.4, bordf=.4, volets=None, tb=11, tpo=11, porte=pt("vitree"), roles=[["kiosque"]], sporte=["vitree"], bporte=["Porte rouge"], dedans="bois"),
    maison_pet_09={**rs, **dict(murs=[(0, BR, 0), (3.25, CR, 8)], coins=(PT, .33), soub=(PT, .5), fen=bl(corniche=1, croix=1, imposte=1), toit=dict(mat=A_, pente=.8, croupe="plein", ov=.5), volets="persiennes", tv=4, tb=0, tpo=10, fleurs=.4, chem=[(-.12, .6, 1.1, .9, BR, 3)], balcon=("s", 1, None, 2.1), corniche=PT, bporte=["Porte bleue", "Porte brune"], plus=[fl(3, 0)])},
    maison_pet_19={**rs, **dict(murs=[(0, CR, 4)], coins=(PT, .33), soub=(MO, .6), fen=pi(croix=1), toit=dict(mat=P_, pente=.75, ov=.5), volets="panneaux", tv=0, tb=0, tpo=11, fleurs=.5, chem=[(.3, .4, 1., .9, BR, 2)], balcon=("s", 2, 0., 2.4, .9), bporte=["Porte rouge", "Porte brune"], graine=7, plus=[fl(11, 12)])},
    maison_pet_10=b("longere", combles=dict(h=2.1, pieces=2, k=1.1), genou=.35, murs=[(0, CR, 0)], coins=(PT, .3), soub=(MO, .9), toit=dict(mat=P_, pente=1.2, ov=.45), fen=pi(clef=1, croix=1), volets="panneaux", tv=11, tb=0, tpo=11, lucarnes=[1.0, 4.4], mluc=CR, chem=[(.4, .1, 1., .9, BR, 2)], porte=pt("panneaux"), fleurs0=.5, bporte=["Porte rouge", "Porte brune"], roles=[["sejour", "chambre", "chambre"], ["chambre", "grenier"]], plus=[fl(3, 0)]),
)
import pieces26
_m = pieces26.meuble_
def meuble_(F, role):
    if role != "kiosque": return _m(F, role)
    F.mur("etagere_c", devant=.4); F.mur("etagere_b", devant=.4); F.sur(F.mur("table_h", devant=.3), "poste_radio"); F.mur("tabouret_b", devant=.1); F.mur("caisse_a", coin=True, devant=.1); F.mur("cadre_b", z=1.5); F.lampe("plafonnier")
pieces26.meuble_ = meuble_
import cours26; from cours26 import *
def halle_pet(B):
    """A goods hall of pale brick, shut like the old one: tall iron windows between piers, sliding doors, zinc roof with its glass ridge."""
    from familles import atelier
    C = atelier(B, 3, W=19.2, D=15.8, mur=BC, n=5, ip=4, id=1, HA=5.3, pente=.36, ens=0, tpo=10, tg=10, toit=Z_)
def serre_pet(B):
    """A glass house: low walls of brick, white bars, a table of plants on each side, a way through the middle and a door at each end."""
    W, L, h, z = 2.65, 5.4, 2.5, .85; near = not (B.loin or B.moyen); vm = "Vitrage glass" if near else "kit_vitre"; top = 4.0
    F = [(R((0, -L, 0), (1, 0, 0), (0, 0, 1)), W, 1), (R((0, L, 0), (-1, 0, 0), (0, 0, 1)), W, 1), (R((W, 0, 0), (0, 1, 0), (0, 0, 1)), L, 0), (R((-W, 0, 0), (0, -1, 0), (0, 0, 1)), L, 0)]
    for r, w, bout in F:
        S_ = [(-w, -.6), (.6, w)] if bout else [(-w, w)]
        for a, c in S_:
            B.boite(r, a, c, -.6, z, -.2, 0, BR, "xXzZ"); B.boite(r, a - .03, c + .03, z, z + .07, -.24, .05, "kit_pierre_seuil", "xXyYzZ", 0, "x", .01); B.bloc(r, a, c, -.6, h, -.2, 0); vitre(B, r, a, c, z + .07, h, -.1, 120, mat=vm); n = max(1, round((c - a) / .8))
            for i in range(n + 1): x = a + (c - a) * i / n; B.boite(r, x - .03, x + .03, z + .07, h, -.14, -.06, BP, "xXzZ", 0, "y")
        B.boite(r, -w - .04, w + .04, h, h + .1, -.18, .02, BP, "xXyYzZ", 0, "x", .01); B.boite(r, -w, w, 1.7, 1.75, -.13, -.07, BP, "yYzZ", 0, "x") if not bout else None
        if bout:
            [B.boite(r, x - .05, x + .05, -.1, h, -.16, .02, BP, "xXzZ", 0, "y") for x in (-.6, .6)]; B.boite(r, -.6, .6, 2.15, 2.25, -.14, 0, BP, "yYzZ", 0, "x"); vitre(B, r, -.55, .55, 2.25, h, -.1, 120, mat=vm)
            q = [(-w, h + .1, -.1), (w, h + .1, -.1), (0, top, -.1)]; B.tri(vm, r.P(np.array(q)), r.z, [(0, 0), (1, 0), (.5, 1)]) if near else B.face(r, q, BP, 0); near and B.tri(vm, r.P(np.array(q))[::-1], -r.z, [(0, 0), (1, 0), (.5, 1)]); [B.tube([r.p(g * w, h + .1, -.1), r.p(0, top, -.1)], .045, BP, 5, 0) for g in (-1, 1)]; B.boite(r, -.65, .65, -.3, .06, -.4, .5, "kit_pierre_seuil", "xXYzZ", 0, "x"); d = R(r.p(-.55, .06, -.06), r.x * math.cos(1.45) + r.z * math.sin(1.45), r.y); [B.boite(d, x, x + .07, 0, 2.05, -.02, .02, BP, "xXyYzZ", 4, "y") for x in (0, .98)]; [B.boite(d, .05, 1.0, y, y + .08, -.02, .02, BP, "yYzZ", 4, "x") for y in (0, .9, 1.97)]; vitre(B, d, .06, .98, .95, 1.97, 0, 120, mat=vm)
    p = (top - h - .1) / W; k = 1 / math.hypot(1, p)
    for g in (1, -1):
        s_ = R((g * W, 0, h + .1), (0, g, 0), np.array([-g * k, 0, p * k])); H_ = W / k; vitre(B, s_, -L - .1, L + .1, 0, H_, 0, 120, mat=vm); n = 13 if near else 4; [B.boite(s_, -L + 2 * L * i / n - .025, -L + 2 * L * i / n + .025, 0, H_, -.03, .04, BP, "xXzZ", 0, "y") for i in range(n + 1)]; B.boite(s_, -L - .1, L + .1, H_ * .5 - .025, H_ * .5 + .025, -.03, .03, BP, "yYzZ", 0, "x")
        q = R((g * (W - .8), 0, 0), (0, 1, 0), (0, 0, 1)); B.boite(q, -L + 1.2, L - 1.2, .82, .9, -.55, .55, PL_, "xXyYzZ", 0, "x"); [B.boite(q, v - .05, v + .05, 0, .82, -.45, .45, "kit_poutre", "xXzZ", 0, "y") for v in np.linspace(-L + 1.4, L - 1.4, 5)]; B.bloc(q, -L + 1.2, L - 1.2, 0, 1.15, -.58, .58); gg = random.Random(5 + g); m = 8
        for i in range(m): v = -L + 1.2 + (2 * L - 2.4) * (i + .5) / m; B.boite(q, v - .4, v + .4, .9, 1.06, -.42, .42, BP, "xXzZY", (9, 11, 4)[i % 3], "x"); touffe(B, q.p(v, 1.05, 0), .75, .75, (.35, .55)[i % 2], gg, ((3, 0), (12, 11), (15, 0))[i % 3], 16, 7)
    B.boite(R((0, 0, top), (0, 1, 0), (0, 0, 1)), -L - .15, L + .15, -.03, .08, -.07, .07, BP, "xXyYzZ", 0, "x"); B.boite(SOL, -W, W, -L, L, -.3, .05, "kit_pierre_seuil", "Z")
    B.bute([(-W, -L, .06), (W, -L, .06), (W, L, .06), (-W, L, .06)])
    for g in (1, -1): q = [(g * W, -L, h), (g * W, L, h), (0, L, top), (0, -L, top)]; B.bute(q); B.bute(q[::-1])
def chantier_pet(B):
    """The house going up, drawn anew on the very shapes that stop people in the old one: concrete slabs and posts, walls of brick, stairs of steps, wooden rails, scaffold boards."""
    import json
    D = O + "/../data/"; a = json.load(open(D + "solides.json"))["chantier"]; T = np.fromfile(D + "solides.bin", np.float32).reshape(-1, 3, 3)[a["col"][0]:sum(a["col"])].astype(float); i = 0; G = "kit_crepi"; g = random.Random(4)
    B.col = [list(t) for t in T]; proche = not (B.loin or B.moyen)
    def rail(p, q, z, h=1.0):
        r, L = fr(p, q); r = r.a(0, z, 0); n = max(1, round(L / 1.6)); [B.boite(r, -L / 2 + L * k / n - .045, -L / 2 + L * k / n + .045, 0, h, -.03, .03, PL_, "xXzZ", 0, "y") for k in range(n + 1)] if not B.loin else None; [B.boite(r, -L / 2, L / 2, h * y - .07, h * y + .07, .03, .06, BP, "yYzZ", (12, 11)[k], "x") for k, y in enumerate((.95, .5))]
    while i < len(T):
        for n in (12, 10, 8, 6, 2, 1):
            q = T[i:i + n].reshape(-1, 3)
            if len(q) < n * 3: continue
            lo, hi = q.min(0), q.max(0)
            if n <= 2 or (((np.abs(q - lo) < 2e-3) | (np.abs(q - hi) < 2e-3)).all() and len(np.unique(q.round(2), axis=0)) == 8): break
        i += n; d = hi - lo; c = (lo + hi) / 2; r = SOL.a(0, 0, 0); bx = lambda m, f="xXyYzZ", t=0, ch=0: B.boite(r, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], m, f, t, "x", ch)
        if n <= 2:
            if d[2] > 2 and d[0] > 2 and d[1] > 1:           # stairs
                bas = q[np.argmin(q[:, 2])]; k = round(d[2] / .175); sg = 1 if bas[0] < c[0] else -1
                for j in range(k if proche else 6): m = k if proche else 6; x0, x1 = sorted((bas[0] + sg * d[0] * j / m, bas[0] + sg * d[0] * (j + 1) / m)); z1 = lo[2] + d[2] * (j + 1) / m; B.boite(r, x0, x1, lo[1] + .05, hi[1] - .05, z1 - d[2] / m, z1, G, "xXyYZ", 13)
                p = [(bas[0], lo[1] + .05, lo[2] - .12), (bas[0], hi[1] - .05, lo[2] - .12), (bas[0] + sg * d[0], hi[1] - .05, hi[2] - .2), (bas[0] + sg * d[0], lo[1] + .05, hi[2] - .2)]; [B.face(r, u, G, 13) for u in (p, p[::-1])]
            elif d[2] > .5: rail((lo[0], lo[1]), (hi[0], hi[1]), lo[2], d[2])
            continue
        if d[2] < .3 and d[0] > 2.5: bx(G if d[2] > .1 else PL_, t=13 if d[2] > .1 else 0); d[2] > .1 and not B.loin and [B.boite(r, lo[0] - .02, hi[0] + .02, y0, y1, lo[2] - .02, lo[2] + .05, PL_, "xXyYzZ", 0, "x") for y0, y1 in ((lo[1] - .03, lo[1]), (hi[1], hi[1] + .03))]
        elif abs(d[2] - 1) < .12 and d[0] > 4 and d[1] > 1.5: L = [(lo[0] + .06, lo[1] + .06), (hi[0] - .06, lo[1] + .06), (hi[0] - .06, hi[1] - .06), (lo[0] + .06, hi[1] - .06)]; [rail(L[j], L[(j + 1) % 4], lo[2], d[2]) for j in range(4)]
        elif max(d[0], d[1]) < .5 and d[2] > 2: bx(G, "xXyY" + ("Z" if hi[2] > 9 else ""), 7, .02); hi[2] > 9 and proche and [B.tube([(c[0] + u, c[1] + v, hi[2]), (c[0] + u, c[1] + v, hi[2] + .75)], .014, "kit_fer", 5) for u in (-.12, .12) for v in (-.12, .12)]
        elif min(d[0], d[1]) < .25 and d[2] > 1: bx((BR, BC)[g.randrange(2)], "xXyYzZ")
        elif d[2] > 1.5 and n == 10: bx("kit_pierre_seuil", "xXyYZ")
        else: bx((PL_, BR, PL_)[g.randrange(3)], ch=.02)
    for x, y, z in ((-9.6, -4.4, 3.4), (8.6, 4.8, 6.7), (4.4, -4.6, 10.0)):              # bricks on a pallet, bags: things to see, low
        for k in range(3 if not B.loin else 1): B.boite(SOL.a(x, y, z), -.5, .5, -.4, .4, .12 + .1 * k * 0, .14, PL_, "xXyYzZ", 0, "x") if k == 0 else None
    B.boite(SOL.a(0, 0, 0), -12.35, 12.35, -7.85, 7.85, -.3, .02, "kit_moellon", "xXyY")
def phare_pet(B):
    """The lighthouse behind the port, never reached: the old one brought 55 MB of houses with it."""
    n = 16 if not B.loin else 8
    def tour_(r0, r1, z0, z1, mat, t):
        for k in range(n):
            a = 2 * math.pi * (k + .5) / n; z = np.array([math.cos(a), math.sin(a), 0]); x = np.array([-z[1], z[0], 0]); w = math.tan(math.pi / n); m = 1 if B.loin else max(1, round((z1 - z0) / 1.6))
            for j in range(m): u0, u1 = j / m, (j + 1) / m; a0, a1 = r0 + (r1 - r0) * u0, r0 + (r1 - r0) * u1; h0, h1 = z0 + (z1 - z0) * u0, z0 + (z1 - z0) * u1; q = R((0, 0, 0), x, (0, 0, 1), z); B.face(q, [(-a0 * w, h0, a0), (a0 * w, h0, a0), (a1 * w, h1, a1), (-a1 * w, h1, a1)], mat, t)
    tour_(3.1, 3.1, -2.4, .9, MO, 0); H = [(.9, 4.4, 0), (4.4, 7.9, 11), (7.9, 11.4, 0), (11.4, 14.9, 11), (14.9, 17.4, 0)]; ray = lambda z: 2.75 - (z - .9) * .055
    for a, b_, t in H: tour_(ray(a), ray(b_), a, b_, BP if t else "kit_crepi", t)
    for z in (17.4,): B.tour((0, 0, z - .5), [(1.85, 0), (2.7, .5), (2.7, .72), (0, .74)], PT, n)
    for k in range(n if not B.loin else 0): a = 2 * math.pi * k / n; c_ = (math.cos(a) * 2.6, math.sin(a) * 2.6); d_ = (math.cos(a + 2 * math.pi / n) * 2.6, math.sin(a + 2 * math.pi / n) * 2.6); B.tube([(*c_, 17.6), (*c_, 18.65)], .03, BP, 4, 0); [B.tube([(*c_, z), (*d_, z)], .028, BP, 4, 0) for z in (18.1, 18.65)]
    tour_(1.45, 1.45, 17.6, 18.3, BP, 11); tour_(1.4, 1.4, 18.3, 20.2, "kit_vitre", 0) if 0 else tour_(1.4, 1.4, 18.3, 20.2, BP, 12); B.loin or [B.tube([(math.cos(a) * 1.45, math.sin(a) * 1.45, 18.3), (math.cos(a) * 1.45, math.sin(a) * 1.45, 20.2)], .05, BP, 4, 0) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]; B.tour((0, 0, 20.2), [(1.85, 0), (1.6, .25), (.9, .9), (.15, 1.35), (.12, 1.7), (0, 1.75)], BP, n, 11); B.boite(R((0, -2.95, 0), (1, 0, 0), (0, 0, 1)), -.6, .6, .2, 2.5, -.3, .22, BP, "xXYZ", 10, "y")
    r = SOL.a(0, 0, 0); B.bloc(R((0, 0, 0), (1, 0, 0), (0, 0, 1)), -2.6, 2.6, -2, 18, -2.6, 2.6)
cours26.COURS.update(halle_pet=halle_pet, serre_pet=serre_pet, chantier_pet=chantier_pet, phare_pet=phare_pet)
if __name__ == "__main__":
    A = sys.argv[1:]; main = [a for a in A if a.startswith("maison_")]; [cours26.fais(a) for a in A if a.endswith("_pet")]
    if main: sys.argv = [sys.argv[0]] + [a for a in A if not a.endswith("_pet")]; f = M26 + "/batir26.py"; exec(compile(open(f).read().replace("sys.path.insert(0, __file__.rsplit(\"/\", 1)[0])", ""), f, "exec"))
