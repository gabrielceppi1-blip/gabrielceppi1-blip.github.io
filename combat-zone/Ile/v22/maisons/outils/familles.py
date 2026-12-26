"""The six families. Each function builds one house in B from a seed; the same call with B.loin gives the shape seen from far away."""
from corps import *
def tire(g, *L): return L[g.randrange(len(L))]
def village(B, seed, W=None, D=None, **f):
    """House of the mountain town: stone or old plaster, two floors and an attic, never square."""
    g = random.Random(seed); W = W or g.uniform(7.2, 10.5); D = D or g.uniform(6.8, 8.2); axe = f.get("axe") or tire(g, "x", "x", "y"); st = f.get("mur") or tire(g, "kit_moellon", "kit_crepi_use", "kit_moellon", "kit_crepi"); t = f.get("t", 0 if st == "kit_moellon" else tire(g, 1, 2, 3, 5, 7, 8, 12)); toit = f.get("toit") or tire(g, "kit_tuile", "kit_tuile_vieille", "kit_ardoise"); h1 = f.get("h1", g.uniform(2.75, 3.05)); s0 = f.get("seuil", tire(g, .18, .34, .5)); HA = f.get("HA", s0 + h1 * 2 + g.uniform(-.35, .25)); tv = f.get("tv") or tire(g, 1, 2, 3, 7, 4, 10, 9); tb = f.get("tb", tire(g, 8, 0, 9, 14))
    cr = f.get("croupes"); cr = {k: (HA + v[0], v[1]) for k, v in cr.items()} if cr else None
    C = Corps(B, W, D, axe, HA, f.get("HB"), pente=f.get("pente", g.uniform(.78, 1.02)), ry=f.get("ry", g.uniform(-.5, .5)), ov=f.get("ov", g.uniform(.4, .6)), og=f.get("og", g.uniform(.25, .45)), croupes=cr, mur=st, t=t, toit=toit, tb=tb, tv=tv, tpo=f.get("tpo") or tire(g, 3, 1, 2, 9, 5), sag=g.uniform(.05, .13), g=g)
    tour = f.get("tour") or tire(g, "pierre", "pierre", "bois", "bloc"); vol = f.get("volets") or tire(g, "persiennes", "planches", "panneaux"); arc_ = f.get("arc", tire(g, 0, 0, .12)) if tour != "bois" else 0; clef = g.random() < .5; bars = tire(g, 2, 2, 1, 3); croix = g.random() < .45
    base = dict(tour=tour, arc=arc_, clef=clef, bars=bars, croix=croix); w, h = f.get("fw", g.uniform(.85, 1.05)), f.get("fh", g.uniform(1.3, 1.5)); vrai = f.get("vrai", False)
    xp = f.get("xp", tire(g, -1, 0, 1) * W * .27); C.xp = xp; C.s0 = s0; C.h1 = h1; C.vrais = []; pl = f.get("porte") or tire(g, "panneaux", "planches", "cloutee")
    hp = 2.2; C.por("s", xp, s0, 1.16 if vrai else 1.08, hp if vrai or tour != "pierre" else 2.3, vrai, tour=tour if tour != "bloc" else "pierre", porte=pl, imposte=not vrai and h1 > 2.85 and g.random() < .6, corniche=g.random() < .4)
    X = f.get("xs") or ([-W * .30, 0, W * .30] if W > 8.4 else [-W * .25, W * .25]); y1 = s0 + .95; perdu = [g.random() for _ in range(24)]; i = 0
    def fe(side, x, y, w_=w, h_=h, **k):
        nonlocal i; i += 1; p = perdu[i % 24]; e = dict(base); e.update(volets=vol)
        if p < .09: e.update(perdu=1)
        elif p < .16: e.update(penche=-1)
        elif p > .95 and not vrai: e.update(volets=None, planches=1)
        if .3 < p < .5 and y > 3: e.update(jardiniere=1 if p < .4 else 2)
        e["genre"] = int(p * 5) % 5; e.update(k); v = vrai and y < s0 + h1 * .8; H = C.fen(side, x, y, w_, h_, v, **e); v and C.vrais.append((side, H)); return H
    for x in X:
        if abs(x - xp) > 1.45: fe("s", x, y1, jardiniere=None, **(dict(grille=1, volets=None) if f.get("grille") else {}))
    y2 = s0 + h1 + .82; fh2 = min(h, HA - y2 - .28) if axe == "x" else h
    for x in f.get("xs2") or X: fe("s", x, y2, h_=fh2)
    if axe == "y": yg = HA + .55; C.haut("s", 0) - yg > 1.5 and fe("s", 0, yg, .7, .95, volets=None)
    xe = [-D * .24, D * .22] if D > 7.2 else [.3]
    for side in f.get("cotes", "ew"):
        for x in xe[:1 + (g.random() < .6)]: fe(side, x, y1 if not vrai else y1)
        for x in xe: fe(side, x, y2, h_=fh2 if axe == "y" else h)
        if axe == "x" and C.haut(side, 0) - HA > 2.2 and side not in (cr or {}): fe(side, 0, HA + .5, .62, .8, volets=None)
    C.por("n", -xp if abs(xp) > .5 else W * .27, s0, 1.16 if vrai else 1., 2.2 if vrai else 2.1, vrai, tour="bois" if tour != "pierre" else "pierre", porte="planches", tpo=tire(g, 9, 5, 1)); xb = xp if abs(xp) > .5 else -W * .22
    fe("n", xb, y1); [fe("n", x, y2, h_=min(h, C.he("n") - y2 - .28) if axe == "x" else h) for x in (-W * .26, W * .26)]
    C.murs()
    if f.get("coins", tour != "bois" or st != "kit_moellon"): C.coins(h=g.uniform(.27, .35))
    if f.get("soub", st != "kit_moellon"): C.soubassement(g.uniform(.45, .75), tire(g, "kit_moellon", "kit_pierre_taille") if st != "kit_moellon" else "kit_pierre_taille")
    if axe == "x":
        for x in f.get("lucarnes", tire(g, [], [0.], [-W * .24, W * .24])): C.lucarne("s", x, HA + .55, .8, .95, tour="rien", volets=None, bars=1, croix=1, ml="kit_planches" if g.random() < .5 else st, tl=0 if st == "kit_moellon" else t)
    d = tire(g, 1, -1); C.toit(descentes={C.A: [d], C.Bs: [-d]}, casse=C.A if g.random() < .35 else 0)
    C.chem(C.L * tire(g, .30, -.32, .22), tire(g, 0, .5), h=g.uniform(.7, 1.3), w=g.uniform(.65, 1.), mat=f.get("chem") or tire(g, "kit_brique", "kit_moellon"), pots=tire(g, 1, 2, 3)); g.random() < .5 and C.chem(-C.L * .33, 0, h=.6, w=.6, mat="kit_brique", pots=1)
    F = C.F["s"]
    if f.get("auvent", g.random() < .6) and tour != "pierre" or f.get("auvent"): auvent(B, F, xp, s0 + hp + .62, 1.9, 1.05, f.get("auvent") or tire(g, "zinc", "tuiles"), C.o)
    lanterne(B, F, xp + (.95 if xp <= 0 else -.95), s0 + 2.05)
    if not B.loin:
        ph = min(HA - .3, C.haut("s", W / 2 - .3) - .3); B.tube([F.p(-W / 2 + .4, ph, .03), F.p(W / 2 - .4, ph - .05, .03)], .012, "kit_fer", 5); B.boite(F, xp + 1.0, xp + 1.32, s0 + .9, s0 + 1.38, 0, .13, "kit_bois_peint", "xXyYZ", 8, ch=.01); B.tube([F.p(xp + 1.16, s0 + 1.38, .05), F.p(xp + 1.16, ph - .03, .03)], .011, "kit_fer", 5)
    return C

def immeuble(B, seed, W=None, D=None, **f):
    """Town building of three floors in brick: stone foot, bands between the floors, tall windows, a balcony."""
    g = random.Random(seed); W = W or g.uniform(9.5, 12.5); D = D or g.uniform(8, 9.5); m = f.get("mur") or tire(g, "kit_brique", "kit_brique_claire"); t = f.get("t", 0); hs = f.get("hs", (3.35, 3.05, 2.85)); s0 = f.get("seuil", .48); HA = s0 + sum(hs) + .25; plat = f.get("plat", False); toit = f.get("toit", "kit_ardoise"); hc = f.get("hc", 2.4)
    axe = f.get("axe", "x"); cr = None if plat or f.get("pignon") else ({k: (HA, hc) for k in (("e", "w") if axe == "x" else ("s", "n"))}); C = Corps(B, W, D, axe, HA + (.6 if plat else 0), pente=f.get("pente", .95), ov=.42, og=.42 if cr else .22, croupes=cr, mur=m, t=t, toit=toit, tb=f.get("tb", 0), tv=f.get("tv", 1), tpo=f.get("tpo", 3), sag=.03, usure=.6, g=g, plat=plat, tp=0); C.s0 = s0; C.vrais = []; autre = "kit_brique_claire" if m == "kit_brique" else "kit_brique"
    n = f.get("n") or max(3, round(W / 2.6)); X = [(-W / 2 + W / n * (i + .5)) for i in range(n)]; ip = f.get("ip", n // 2); y1 = s0; y2 = s0 + hs[0]; y3 = y2 + hs[1]; vol = f.get("volets"); G = [g.random() for _ in range(60)]; k = 0
    dv = f.get("devanture")
    if dv: devanture(C, "s", -W / 2 + .55, W / 2 - .55, s0, 2.95, X[ip], num=dv[0], t=dv[1], tpo=dv[1], store=f.get("store"))
    else:
        C.por("s", X[ip], s0, 1.35, 2.75, battants=2, tour="bloc", porte="panneaux", imposte=1)
        for i, x in enumerate(X):
            if i != ip: C.fen("s", x, s0 + .85, 1.05, 1.75, tour="bloc", bars=1, imposte=1, croix=0, genre=int(G[i] * 5), grille=f.get("grille", 1))
    bal = f.get("balcon", [ip])
    for i, x in enumerate(X):
        pf = i in bal
        C.fen("s", x, y2 + (.12 if pf else .78), 1.08, 2.3 if pf else 1.62, tour="bloc", corniche=1, bars=2 if pf else 1, imposte=1, croix=1, volets=vol, genre=int(G[i + 9] * 5)); C.fen("s", x, y3 + .74, 1.0, 1.42, tour="brique", arc=.13, brique=autre, bars=2, croix=1, volets=vol if f.get("volhaut", 1) else None, jardiniere=(1 if G[i + 20] < .3 else 0), genre=int(G[i + 14] * 5))
    for i in bal: 
        if i == bal[0]: xs = [X[j] for j in bal]; balcon(B, C.F["s"], sum(xs) / len(xs), y2 + .10, xs[-1] - xs[0] + 1.9, .95, "fer")
    for side in f.get("cotes", "ew"):
        for q, x in enumerate((-D * .24, D * .24)):
            for y, h_ in ((s0 + .9, 1.6), (y2 + .8, 1.55), (y3 + .74, 1.42)):
                k += 1
                if G[k + 25] > .24: C.fen(side, x, y, .95, h_, tour="brique", arc=.12, brique=autre, bars=2, croix=1, genre=int(G[k + 25] * 5), volets=vol if y > 3 else None)
    if axe == "y" and not plat:
        for sd in "sn": C.fen(sd, 0, HA + .7, .95, 1.35, tour="brique", arc=.13, brique=autre, bars=2, croix=1, genre=1); [C.fen(sd, x, HA + .75, .5, .62, tour="brique", arc=.08, brique=autre, bars=1) for x in (-1.55, 1.55)]
    C.por("n", X[0], s0, 1.05, 2.15, tour="brique", brique=autre, porte="planches", tpo=9)
    for i, x in enumerate(X):
        for y in (s0 + .9, y2 + .8, y3 + .74): (i or y > 2) and C.fen("n", x, y, .95, 1.45, tour="brique", arc=.12, brique=autre, bars=2, croix=1, genre=i % 5)
    C.murs(); C.soubassement(.55, "kit_pierre_taille"); bande(C, y2 - .22, .16); bande(C, y3 - .10, .10, .04)
    if f.get("chaines", 1): C.coins(h=.34, haut=HA - .15, mat=f.get("mcoin"))
    if plat: corniche(C, HA - .18, s=.24); rambarde_plate(C, .55)
    else:
        corniche(C, HA - .46, s=.18, sides="snew" if cr else ("sn" if axe == "x" else "ew"))
        for x in f.get("lucarnes", [X[0] + .3, X[-1] - .3]): axe == "x" and C.lucarne("s", x, HA + .62, .85, 1.1, tour="rien", bars=2, croix=1, ml="kit_bois_peint", tl=0)
        C.toit(descentes={C.A: [1, -1] if W > 11 else [1], C.Bs: [-1], "e": [], "w": []}, rive="kit_zinc" if not cr else "kit_bois_peint")
    if plat: [cheminee(B, x, y, HA, HA + 1.6, .9, .5, m, t, 3) for x, y in ((-W * .3, D * .2), (W * .33, -D * .1))]
    else: C.chem(-(C.L / 2 - hc) * .75 if cr else C.L * .3, .7, 1.0, 1.0, .5, m, t, 3); C.chem((C.L / 2 - hc) * .8 if cr else -C.L * .35, -.9, .7, .8, .5, m, t, 2)
    F = C.F["s"]; dv or [lanterne(B, F, X[ip] + s * 1.02, s0 + 2.35) for s in (-1, 1)]
    if not B.loin:
        x = -W / 2 + .75; F_ = F; F = C.F["w"] if dv else F; x = D / 2 - .9 if dv else x; B.tube([F.p(x, .3, .05), F.p(x, HA - .5, .05)], .016, "kit_fer", 5); B.boite(F, x - .2, x + .22, s0 + .7, s0 + 1.3, 0, .16, "kit_zinc", "xXyYZ", ch=.01); F = F_; dv or [B.tube([F.p(x, y, .05), F.p(X[ip] - 1.6, y - .02, .05)], .010, "kit_fer", 4) for y in (y2 - .30,)]
        e = C.F["e"]; [B.boite(e, .35, .75, y, y + .34, 0, .05, "kit_fer", "xXyYZ") for y in (y2 - .5,)]
    if f.get("bois_pignon"): pass
    return C
def commerce(B, seed, W=None, D=None, **f):
    """A shop with its painted front, the home of the keeper above."""
    g = random.Random(seed); W = W or g.uniform(6.8, 9.2); D = D or g.uniform(7, 8.5); m = f.get("mur") or tire(g, "kit_crepi", "kit_crepi_use", "kit_moellon"); t = f.get("t", tire(g, 1, 5, 8, 12)); s0 = f.get("seuil", .16); h1 = 3.25; h2 = f.get("h2", 2.8); HA = s0 + h1 + h2; vrai = f.get("vrai", False); axe = f.get("axe", "x"); cr = f.get("croupes"); cr = {k: (HA + v[0], v[1]) for k, v in cr.items()} if cr else None
    C = Corps(B, W, D, axe, HA, pente=f.get("pente", g.uniform(.8, 1.)), ry=f.get("ry", 0.), ov=f.get("ov", .5), og=f.get("og", .35), croupes=cr, mur=m, t=t, toit=f.get("toit", "kit_tuile_vieille"), tb=f.get("tb", 8), tv=f.get("tv", 7), tpo=f.get("tpo", 9), sag=.08, g=g); C.s0 = s0; C.h1 = h1; C.vrais = []
    x0, x1 = f.get("vx", (-W / 2 + .55, W / 2 - .55)); xd = f.get("xd", (x0 + x1) / 2); C.xd = xd; C.vx = (x0, x1); devanture(C, "s", x0, x1, s0, 2.72, xd, 1.16 if vrai else 1.04, vrai, f.get("num", 0), f.get("td", 1), f.get("td", 1), f.get("store"))
    if f.get("xporte") is not None: C.por("s", f["xporte"], s0, .98, 2.15, tour=f.get("tour", "bois"), porte="planches")
    n = f.get("n", 3 if W > 7.6 else 2); X = [-W / 2 + W / n * (i + .5) for i in range(n)]; y2 = s0 + h1 + .72; hf = min(1.45, HA - y2 - .22) if axe == "x" else 1.45; o = dict(tour=f.get("tour", "bois"), volets=f.get("volets", "panneaux"), bars=f.get("bars", 2), croix=f.get("croix", 0), clef=1, arc=f.get("arc", 0))
    G = [g.random() for _ in range(20)]
    for i, x in enumerate(X): C.fen("s", x, y2, f.get("fw", .95), hf, **o, genre=int(G[i] * 5), jardiniere=1 if G[i + 5] < .5 else 0)
    if axe == "y": yg = HA + .5; C.haut("s", 0) - yg > 1.4 and C.fen("s", 0, yg, .75, 1.0, **{**o, "volets": None})
    for side in "ew":
        for i, x in enumerate((-D * .22, D * .24)):
            C.fen(side, x, y2, .85, hf, **o, genre=i + 1)
            if i or side == "e": v = vrai; H = C.fen(side, x, s0 + 1.0, .85, 1.2, v, **{**o, "volets": o["volets"]}, genre=i + 2, grille=0 if v else 1); v and C.vrais.append((side, H))
    C.por("n", W * .26, s0, 1.16 if vrai else 1., 2.2 if vrai else 2.1, vrai, tour=f.get("tour", "bois"), porte="planches", tpo=9); H = C.fen("n", -W * .2, s0 + 1., .9, 1.25, vrai, **o); vrai and C.vrais.append(("n", H)); [C.fen("n", x, y2, .9, hf, **o, genre=3) for x in (-W * .24, W * .24)]
    C.murs()
    if f.get("coins", 1): C.coins(mat=f.get("mcoin"), h=.32)
    f.get("soub", m != "kit_moellon") and C.soubassement(.4, "kit_moellon" if m != "kit_moellon" else None)
    for x in f.get("lucarnes", []): C.lucarne("s", x, HA + .5, .8, 1., tour="rien", bars=1, croix=1, ml="kit_planches")
    C.toit(descentes={C.A: [1], C.Bs: [-1], "e": [], "w": []}); C.chem(C.L * f.get("uc", .28) * (.6 if cr else 1), .4, 1., .8, .5, "kit_brique", 0, 2); F = C.F["s"]; ye = s0 + h1 + .55
    if f.get("rond") is not None: enseigne(B, F, W / 2 - .4 if f.get("rg", 1) > 0 else -W / 2 + .4, ye + .35, f["rond"])
    if not B.loin:
        [B.tube([F.p(x, ye + .12, .02), F.p(x, ye + .30, .25), F.p(x, ye + .22, .42)], .010, "kit_fer", 5) or B.tour(F.p(x, ye + .06, .44), [(.0, .17), (.05, .16), (.13, .02), (.125, .0), (.04, .12)], "kit_fer", 9) for x in np.linspace(x0 + .8, x1 - .8, 3)] if not f.get("store") else 0
        ph = min(HA - .35, C.haut("s", W / 2 - .3) - .3); B.tube([F.p(-W / 2 + .3, ph, .03), F.p(W / 2 - .3, ph - .04, .03)], .012, "kit_fer", 5)
    return C
def ferme(B, seed, W=None, D=None, **f):
    """A long farm: the home at one end, the barn at the other, a lean-to full of wood."""
    g = random.Random(seed); W = W or g.uniform(13, 16); D = D or g.uniform(7.4, 8.4); m = f.get("mur", "kit_moellon"); t = f.get("t", 0); s0 = .16; HA = f.get("HA", 5.0); xs = W * f.get("part", .02); C = Corps(B, W, D, "x", HA, f.get("HB", HA - .9), faite=f.get("faite", HA + 3.5), ry=-.3, ov=.75, og=.6, croupes=f.get("croupes") and {k: (HA + v[0], v[1]) for k, v in f["croupes"].items()}, mur=m, t=t, toit=f.get("toit", "kit_tuile_vieille"), tb=9, tv=f.get("tv", 9), tpo=f.get("tpo", 9), sag=.16, usure=1.8, g=g); C.s0 = s0; C.vrais = []; o = dict(tour="bois", volets="planches", bars=2, croix=1)
    xd = -W * .22; C.por("s", xd, s0, 1.1, 2.1, tour="bois", porte="planches"); [C.fen("s", x, s0 + .95, .9, 1.15, **o, genre=2, jardiniere=i == 0) for i, x in enumerate((xd - 1.75, xd + 1.75))]; [C.fen("s", x, s0 + 3.05, .85, 1.05, **o, genre=i) for i, x in enumerate((xd - 1.75, xd + 1.75))]
    xb = W * .27; C.por("s", xb, .06, 2.9, 3.0, battants=2, tour="bois", porte="planches", sansm=1, seuilm="kit_pierre_seuil", tpo=f.get("tb2", 5))
    C.por("s", xb, 3.62, 1.3, 1.15, battants=2, tour="bois", porte="planches", sansm=1, tpo=f.get("tb2", 5)) if HA > 4.9 else 0
    C.fen("s", xb - 2.55, 1.7, .5, .5, tour="bois", bars=1, croix=1); C.fen("w", -.9, s0 + .95, .85, 1.1, **o); C.fen("w", 1.4, s0 + 3.0, .8, 1., **o); C.fen("w", 0, HA + .9, .6, .75, tour="bois", bars=1); C.fen("e", -1., HA + .5, .7, .9, tour="bois", bars=1, planches=1)
    C.por("n", -W * .1, s0, 1., 2.05, tour="bois", porte="planches", tpo=9); [C.fen("n", x, s0 + 1., .8, 1.0, **o) for x in (W * .12, W * .32)]
    if f.get("bardage", 1): C.murs(etage=(HA - .25, "kit_planches", 0))
    else: C.murs()
    if f.get("coins", 1): C.coins(h=.33, haut=min(C.HA, C.HB) - .3 if f.get("bardage", 1) else None)
    if not B.loin and f.get("bardage", 1): [B.boite(C.F[s_], -C.lg[s_] / 2 - .03, C.lg[s_] / 2 + .03, HA - .36, HA - .18, -.02, .06, "kit_poutre", "xXyYZ", 0, "x", .015) for s_ in "ew"]
    C.toit(descentes={"s": [-1], "n": [1]}, casse="s"); C.chem(-W * .24, .3, 1.1, .95, .6, "kit_moellon", 0, 1); F = C.F["s"]
    if not B.loin:                                           # the beam that lifts the hay, its pulley and its rope
        x = xb + .95; y = 4.62; B.boite(F, x - .035, x + .035, y - .75, y + .08, 0, .03, "kit_fer", "xXyYZ"); q = lambda a, b, c: F.p(x - a * .45, y + b, a + c); B.tube([q(0, 0, .03), q(.62, 0, .0)], .018, "kit_fer", 6, 0, True); B.tube([q(0, -.62, .03), q(.5, -.02, 0)], .013, "kit_fer", 5); B.tube([q(.6, -.13, -.025), q(.6, -.13, .025)], .08, "kit_fer", 12, 0, True); B.tube([q(.6, 0, 0), q(.6, -.13, 0)], .009, "kit_fer", 4); B.tube([q(.68, -.13, 0), q(.68, -1.9, 0), q(.69, -2.3, .01)], .010, "kit_planches", 5); B.tube([q(.69, -2.3, .01), q(.69, -2.42, .01), q(.74, -2.44, .01), q(.75, -2.36, .01)], .010, "kit_fer", 5)
        for x in (xb - 1.62, xb + 1.62): B.boite(F, x - .14, x + .14, -.3, .55, 0, .30, C.pierre, "xXyYZ", 0, "x", .06)          # stones that keep the wheels off
    lanterne(B, F, xd + .85, s0 + 1.95); f.get("appentis", 1) and appentis(C, f.get("ca", "e"), -D * .42, D * .36, 3.0, 2.3)
    return C
def chalet(B, seed, W=None, D=None, **f):
    """Chalet of the slopes: stone below, dark wood above, a long balcony under a very wide roof."""
    g = random.Random(seed); W = W or g.uniform(8.2, 10); D = D or g.uniform(8, 9.5); s0 = f.get("seuil", .34); h1 = 2.75; HA = s0 + h1 + f.get("h2", 2.35); tv = f.get("tv", 3); C = Corps(B, W, D, "y", HA, pente=f.get("pente", .56), ov=f.get("ov", 1.05), og=f.get("og", 1.35), mur=f.get("mur", "kit_crepi_use"), t=f.get("t", 8), toit=f.get("toit", "kit_ardoise"), tb=f.get("tb", 9), tv=tv, tpo=f.get("tpo", 9), sag=.07, g=g); C.s0 = s0; C.h1 = h1; C.vrais = []; vrai = f.get("vrai", False); y2 = s0 + h1; vb = f.get("volets", "panneaux"); o = dict(tour="bois", volets=vb, bars=2, croix=1); G = [g.random() for _ in range(20)]
    xp = f.get("xp", -W * .22); C.xp = xp; C.por("s", xp, s0, 1.16 if vrai else 1.05, 2.2 if vrai else 2.1, vrai, tour="bois", porte=f.get("porte", "cloutee")); fe = lambda side, x, y, w, h, **k: (lambda v, H: v and C.vrais.append((side, H)))(vrai and y < y2 - .6, C.fen(side, x, y, w, h, vrai and y < y2 - .6, **{**o, **k}))
    for x in f.get("xs", (W * .10, W * .34)): fe("s", x, s0 + .92, .95, 1.15, genre=2)
    for i, x in enumerate((-W * .32, 0, W * .32)): C.fen("s", x, y2 + (.12 if i == 1 else .75), 1.05 if i == 1 else .95, 1.95 if i == 1 else 1.2, tour="bloc", pierre="kit_planches", volets=vb if i != 1 else None, bars=2, croix=1, genre=int(G[i] * 5), appui="kit_poutre", jardiniere=0)
    C.fen("s", 0, HA + .35, .85, .95, tour="bloc", pierre="kit_planches", volets=vb, bars=1, croix=1, appui="kit_poutre", jardiniere=1)
    for side in "ew":
        for i, x in enumerate((-D * .25, D * .22)): fe(side, x, s0 + .95, .85, 1.05, genre=i); C.fen(side, x, y2 + .7, .85, 1.1, tour="bloc", pierre="kit_planches", volets=vb, bars=2, croix=1, genre=i + 2, appui="kit_poutre")
    C.por("n", W * .22, s0, 1.16 if vrai else 1., 2.2 if vrai else 2.05, vrai, tour="bois", porte="planches"); fe("n", -W * .2, s0 + .95, .9, 1.1); [C.fen("n", x, y2 + .7, .85, 1.1, tour="bloc", pierre="kit_planches", bars=2, croix=1, appui="kit_poutre", volets=vb) for x in (-W * .25, W * .25)]
    C.murs(etage=(y2 - .02, "kit_planches", 0)); f.get("coins", 0) and C.coins(haut=y2 - .2)
    C.soubassement(.55, "kit_moellon")
    for side, F in C.F.items():                              # the frame of the wooden floor: sills, corner posts, crossed ends
        w = C.lg[side] / 2; B.boite(F, -w - .05, w + .05, y2 - .16, y2 + .06, -.02, .07, "kit_poutre", "xXyYZ" if not B.loin else "Z", 0, "x", .015)
        if B.loin: continue
        for x in (-w - .02, w - .16): B.boite(F, x, x + .18, y2 + .06, C.haut(side, w) + .05, -.02, .055, "kit_poutre", "xXZ", 0, "y", .012)
        if side in "sn":
            for x in (-w * .55, w * .55): B.boite(F, x - .07, x + .07, y2 + .06, C.haut(side, x), -.02, .045, "kit_poutre", "xXZ", 0, "y", .012)
            y = HA + .12; ww = w - .3; B.boite(F, -ww, ww, y - .16, y, -.02, .06, "kit_poutre", "yYZ", 0, "x", .015)
            for sg in (-1, 1): L = 1.35; q = R(F.p(sg * w * .55, HA + .06, .02), (F.x * -sg * .72 + F.y * .69), F.y); q = R(q.o, q.x, np.cross(F.z, q.x), F.z); 
    balcon(B, C.F["s"], 0, y2 + .06, W + .5, 1.15, "bois", f.get("tbal", 0), bras=W / 2 - .12); C.lucarnes_ = 0
    C.toit(chevrons=.75, descentes={"e": [-1], "w": [1]}); C.chem(-D * .12, 1.2, .9, .9, .6, "kit_moellon", 0, 1); F = C.F["s"]
    if not B.loin:                                           # big brackets under the edge of the roof
        for sg in (-1, 1):
            x = sg * (W / 2 - .12); y = C.haut("s", x); B.boite(F, x - .08, x + .08, y - 1.0, y + .02, 0, .14, "kit_poutre", "xXyYZ", 0, "y", .015); q = R(F.p(x, y - .92, .1), F.x, (F.y * .85 + F.z * 1.0) / math.hypot(.85, 1.)); B.boite(q, -.06, .06, 0, math.hypot(.85, 1.), -.06, .06, "kit_poutre", "xXzZ", 0, "y")
    lanterne(B, F, xp + .9, s0 + 2.0)
    if f.get("rond") is not None: enseigne(B, F, W / 2 - .5, y2 - .35, f["rond"])
    return C
def atelier(B, seed, W=None, D=None, **f):
    """A workshop: brick piers, tall windows of thin iron, a zinc roof with its long skylight, a big sliding door."""
    g = random.Random(seed); W = W or g.uniform(11, 14); D = D or g.uniform(8, 10); m = f.get("mur", "kit_brique"); HA = f.get("HA", 4.9); axe = f.get("axe", "x"); C = Corps(B, W, D, axe, HA, pente=f.get("pente", .42), ov=.35, og=.28, mur=m, toit=f.get("toit", "kit_zinc"), tb=6, tv=6, tpo=f.get("tpo", 10), sag=.02, usure=.6, g=g); C.s0 = .06; C.vrais = []; F = C.F["s"]; n = f.get("n", 4); X = [-W / 2 + W / n * (i + .5) for i in range(n)]; id_ = f.get("id", 0); autre = "kit_brique_claire" if m == "kit_brique" else "kit_brique"; bw = W / n - 1.0
    for i, x in enumerate(X):
        if i == id_: continue
        if i == f.get("ip", n - 1): C.por("s", x, .12, 1.05, 2.2, tour="brique", brique=autre, porte="vitree", tpo=f.get("tpo", 10)); verriere(C, "s", x, 3.0, min(bw, 1.7), 1.25, .16, brique=autre)
        else: verriere(C, "s", x, 1.15, min(bw, 2.3), 2.95, .24, brique=autre)
    grande_porte(C, "s", X[id_], 2.5, 3.1, f.get("tg", 10)); 
    for side in "ew":
        for x in (-D * .25, D * .25): verriere(C, side, x, 1.3, 1.7, 2.4, .2, brique=autre)
    C.por("n", X[0], .12, 1.05, 2.15, tour="brique", brique=autre, porte="planches", tpo=6); [verriere(C, "n", x, 1.5, 1.7, 2.2, .2, brique=autre) for x in X[1:]]
    C.murs(); C.soubassement(.5, "kit_pierre_taille", e=.04); ht = HA - .45
    for side in "snew":
        w = C.lg[side] / 2; k = n if side in "sn" else 2
        for i in range(k + 1): x = -w + 2 * w * i / k; x += .24 if i == 0 else -.24 if i == k else 0; pilastre(C, side, x, .48, -.3, ht, .13, m)
        if not B.loin:                                       # teeth of brick under the gutter
            q = C.F[side]; nb = round(2 * w / .24); [B.boite(q, -w + .24 * i, -w + .24 * i + .12, HA - .36, HA - .22, 0, .10, m, "xXyZ") for i in range(nb)]
        B.boite(C.F[side], -w - .13, w + .13, HA - .22, HA - .06, 0, .13, m, "xXyYZ", 0, None, 0, (0, 0))
    C.toit(chevrons=1., descentes={C.A: [1], C.Bs: [-1]}, casse=C.A, rive="kit_zinc", pannes=False)
    # the skylight along the ridge
    q = R((0, 0, 0), (1, 0, 0), (0, 0, 1)) if axe == "x" else R((0, 0, 0), (0, 1, 0), (0, 0, 1)); L = C.L * .30; yb, yt = C.Z - .35, C.Z + .95
    for g_ in (1, -1):
        r = q if g_ > 0 else R(q.o, -q.x, q.y); B.boite(r, -L, L, yb, yb + .55, .62, .70, "kit_zinc", "xXyYZ"); vitre(B, r, -L, L, yb + .55, yt, .66, 120)
        if not B.loin: [B.boite(r, x - .02, x + .02, yb + .55, yt, .65, .70, "kit_fer", "xXZ") for x in np.linspace(-L + .02, L - .02, 9)]
        B.face(r, [(L, yb, 0), (L, yb, -.66), (L, yt, -.66), (L, yt + .28, 0), (L, yt, .66), (L, yb, .66)][::-1], "kit_zinc") if g_ > 0 else B.face(r, [(L, yb, 0), (L, yb, -.66), (L, yt, -.66), (L, yt + .28, 0), (L, yt, .66), (L, yb, .66)][::-1], "kit_zinc"); s_ = R(r.p(0, yt - .06, .86), r.x, (-r.z * .86 + r.y * .36) / math.hypot(.86, .36)); tuiles(B, s_, [(-L - .15, 0), (L + .15, 0), (L + .15, .94), (-L - .15, .94)], "kit_zinc"); B.face(s_, [(-L - .15, .94, -.03), (L + .15, .94, -.03), (L + .15, 0, -.03), (-L - .15, 0, -.03)], "kit_zinc"); B.loin or B.boite(s_, -L - .15, L + .15, -.01, .01, -.06, .01, "kit_zinc")
    C.chem(-C.L * .40, .9, 2.6, .75, .75, m, 0, 1); a = f.get("num", 5); enseigne(B, F, X[id_], 3.78, a, 2.5, .3125 + .06, False) if f.get("ens", 1) else 0
    if not B.loin:                                           # pipe, fan, wall lamps
        e = C.F["e"]; B.tube([e.p(.0, 2.2, .0), e.p(.0, 2.2, .28), e.p(.0, 2.35, .34), e.p(.0, HA + 2.6, .34)], .10, "kit_zinc", 10, 0, True); B.tour(e.p(0, HA + 2.66, .34), [(.19, 0), (.12, .07), (0, .12)], "kit_zinc", 10); [B.boite(e, -.13, .13, y, y + .04, 0, .45, "kit_fer") for y in (3., HA + .3)]
        for x in (X[id_] - W / n / 2, X[f.get("ip", n - 1)] - W / n / 2): B.tube([F.p(x, 3.42, .13), F.p(x, 3.62, .4), F.p(x, 3.55, .6)], .012, "kit_fer", 5); B.tour(F.p(x, 3.36, .62), [(0, .2), (.06, .19), (.19, .02), (.18, .0), (.05, .14)], "kit_zinc", 12)
    return C
FAMILLES = dict(village=village, immeuble=immeuble, commerce=commerce, ferme=ferme, chalet=chalet, atelier=atelier)
