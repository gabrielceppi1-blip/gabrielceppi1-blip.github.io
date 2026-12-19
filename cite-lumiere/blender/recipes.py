# Cité Lumière : recettes des bâtiments (une fonction = un modèle). Lancer : python build_models.py OUTDIR nom1 nom2…
# Les noms de matière sont des « rôles » : le jeu choisit la vraie matière et la couleur selon la variante
# (wall = mur enduit/brique/pierre, roof = tuiles/ardoise, shut = volets, trim = encadrements, frame = menuiseries…).
import math, random
from mathutils import Vector
from blib import *

FHH = 2.9  # hauteur d'étage d'une maison

def house_body(x0, x1, y0, y1, floors, front_door=True, door_a=None, plinth=.45, wallm='wall', shut=True, sides=1, back=2, front=None, z00=0.0):
    """corps de maison : soubassement, murs percés, fenêtres à volets, porte"""
    H = plinth + floors * FHH
    box('base', x0 - .05, x1 + .05, y0 - .05, y1 + .05, z00, z00 + plinth)
    for name, F in facades(x0, x1, y0, y1):
        F.o.z += 0
        n = (front if front is not None else max(1, round(F.L / 2.6))) if name == 'front' else back if name == 'back' else sides
        if F.L < 2.5: n = 0
        ops, kinds = [], []
        for f in range(floors):
            zf = z00 + plinth + f * FHH
            for i in range(n):
                c = (i + .5) * F.L / n
                if name == 'front' and f == 0 and front_door and i == (door_a if door_a is not None else n // 2):
                    ops.append((c - .5, c + .5, zf, zf + 2.25, False)); kinds.append('door')
                else:
                    ww = .55 if F.L / n > 2.0 else .45
                    ops.append((c - ww, c + ww, zf + .85, zf + 2.25, False)); kinds.append('win')
        wall(F, wallm, z00 + plinth, z00 + H, ops)
        for (a0, a1, b0, b1, _), k in zip(ops, kinds):
            if k == 'door':
                e = -REV + .06; F.box('door', a0, a1, b0, b1, e - .06, e, back=True)
                F.box('frame', a0 + .1, a1 - .1, b1 - .55, b1 - .12, e, e + .015)  # imposte
                F.box('trim', a0 - .25, a1 + .25, b0 - .02, b0 + .03, 0, .5)        # marche
                F.box('trim', a0 - .25, a1 + .25, b0 - .45, b0 - .02, 0, .5)
            else:
                casement(F, a0, a1, b0, b1, 'frame', transom=False)
                F.box('trim', a0 - .06, a1 + .06, b0 - .08, b0, 0, .1)   # appui
                if shut: shutters(F, a0, a1, b0, b1)
    return H

def gutters(x0, x1, y0, y1, z, over):
    """gouttières sous les deux égouts (avant / arrière) + descentes aux angles"""
    for yy, s in ((y0, -1), (y1, 1)):
        ye = yy + s * (over - .02)
        box('gutter', x0 - over + .05, x1 + over - .05, ye - .07, ye + .07, z - .16, z - .04)
        for xx in (x0 + .12, x1 - .12):
            box('gutter', xx - .045, xx + .045, min(yy, yy + s * .09), max(yy, yy + s * .09), .1, z - .1)
            box('gutter', xx - .045, xx + .045, min(yy + s * .05, ye), max(yy + s * .05, ye), z - .16, z - .08)

# ---------------- maisons ----------------
def house(W=6.0, D=5.0, floors=1, roof='gable', garage=False, porch=True, chim=True, dormer=False):
    x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    nf = 3 if W < 8 else 5
    H = house_body(x0, x1, y0, y1, floors, front=nf, door_a=nf // 2, sides=1 if D < 7 else 2, back=2 if W < 8 else 3)
    pitch = math.radians(38); over = .5
    if roof == 'gable':
        h = (D / 2) * math.tan(pitch)
        gable_roof(x0, x1, y0, y1, H, h, over, .14, 'roof', 'fascia', gable_wall='wall')
        gutters(x0, x1, y0, y1, H - over * math.tan(pitch), over)
        top = H + h
        if dormer:
            for xx in ((-W / 4, W / 4) if W > 8 else (0,)):
                yb = y0 + .9; zb = H + (yb - y0) * math.tan(pitch)
                box('wall', xx - .65, xx + .65, yb, yb + 1.6, zb - .6, zb + 1.1, cull=((0, -1, 0),))
                Fd = Fac((xx - .65, yb, 0), (1, 0, 0), (0, -1, 0), 1.3)
                wall(Fd, 'wall', zb - .6, zb + 1.1, [(.3, 1.0, zb + .12, zb + .95, False)], rev=.16)
                casement(Fd, .3, 1.0, zb + .12, zb + .95, 'frame', transom=False, rev=.16)
                gable_roof(xx - .65, xx + .65, yb - .0, yb + 2.2, zb + 1.1, .55, .15, .08, 'roof', 'fascia', gable_wall='wall', axis='y')
    else:
        h = min(W, D) / 2 * math.tan(math.radians(32))
        hip_roof(x0, x1, y0, y1, H, h, over, .14, 'roof', 'fascia'); top = H + h
        gutters(x0, x1, y0, y1, H - over * math.tan(math.radians(32)), over)
    if chim:
        cx = x1 - 1.1 if W > 5 else 0
        chimney(cx, y1 - 1.3, H, top + .5, .55, .7, 'chim', 'trim', 2)
    if porch:  # auvent sur deux poteaux devant la porte
        dc = 0.0; pz = .45 + 2.25 + .12
        slab('roof', [(dc - 1.0, y0 - 1.25, pz - .3), (dc + 1.0, y0 - 1.25, pz - .3), (dc + 1.0, y0, pz), (dc - 1.0, y0, pz)], .1)
        box('fascia', dc - 1.02, dc + 1.02, y0 - 1.3, y0 - 1.22, pz - .52, pz - .36)
        for s in (-1, 1): box('post', dc + s * .9 - .07, dc + s * .9 + .07, y0 - 1.2, y0 - 1.06, .45, pz - .38)
        box('base', dc - 1.05, dc + 1.05, y0 - 1.35, y0, 0, .45)
    if garage:  # garage accolé à droite
        gx0, gx1, gy0, gy1 = x1, x1 + 3.0, y0 + .6, y0 + .6 + 5.4
        box('base', gx0, gx1 + .05, gy0 - .05, gy1, 0, .15)
        for name, F in facades(gx0, gx1, gy0, gy1):
            if name == 'left': continue
            ops = [(.35, 2.65, .15, 2.35, False)] if name == 'front' else []
            wall(F, 'wall', .15, 2.75, ops)
            if name == 'front':
                e = -REV + .05
                for k in range(6): F.box('garage', .35, 2.65, .15 + k * .367, .15 + k * .367 + .34, e - .05, e, back=True)
        h = (gy1 - gy0) / 2 * math.tan(math.radians(25))
        gable_roof(gx0 + .0, gx1, gy0, gy1, 2.75, h, .3, .12, 'roof', 'fascia', gable_wall='wall', axis='y')
    return H

def townrow(n=2, Wu=4.0, D=6.2, floors=3, seed=0):
    """maisons de ville mitoyennes, chacune avec sa façade (enduit / brique), lucarnes, cheminées"""
    tot = n * Wu; x = -tot / 2
    for i in range(n):
        x0, x1 = x + i * Wu, x + (i + 1) * Wu
        wm = 'render' if i % 2 == 0 else 'wall2'; dz = (.0, .35, -.2)[i % 3]
        H = .5 + floors * FHH + dz
        box('base', x0, x1, -D / 2 - .05, D / 2 + .05, 0, .5)
        for name, F in facades(x0, x1, -D / 2, D / 2):
            if (name == 'left' and i > 0) or (name == 'right' and i < n - 1):
                F.quad(wm, 0, F.L, .5, H); continue
            nb = 2 if name in ('front', 'back') else 1
            if name in ('left', 'right'): nb = 0
            ops, kinds = [], []
            for f in range(floors):
                zf = .5 + f * FHH
                for j in range(nb):
                    c = (j + .5) * F.L / nb
                    if name == 'front' and f == 0 and j == (i % 2):
                        ops.append((c - .48, c + .48, .5, 2.75, True)); kinds.append('door')
                    else:
                        ops.append((c - .48, c + .48, zf + .7, zf + 2.4, False)); kinds.append('win')
            wall(F, wm, .5, H, ops)
            for (a0, a1, b0, b1, ar), k in zip(ops, kinds):
                if k == 'door':
                    e = -REV + .06; top = b1 - (a1 - a0) / 2
                    F.box('door', a0, a1, b0, top, e - .06, e, back=True); poly('door', half_disc(F, a0, a1, top, e))
                    F.box('trim', a0 - .2, a1 + .2, .3, .5, 0, .45)
                    F.box('trim', (a0 + a1) / 2 - .12, (a0 + a1) / 2 + .12, b1 - .08, b1 + .2, 0, .06)
                else:
                    casement(F, a0, a1, b0, b1, 'frame')
                    surround(F, a0, a1, b0, b1, 'trim', w=.12, p=.04)
                    if wm == 'render': shutters(F, a0, a1, b0, b1)
            if name in ('front', 'back'):
                for f in range(1, floors): F.box('trim', 0, F.L, .5 + f * FHH - .1, .5 + f * FHH + .06, 0, .06)
        # corniche + toit
        box('trim', x0 - (.0 if i else .12), x1 + (.12 if i == n - 1 else .0), -D / 2 - .12, D / 2 + .12, H, H + .22)
        h = D / 2 * math.tan(math.radians(40))
        gable_roof(x0, x1, -D / 2, D / 2, H + .22, h, .0 if 0 < i < n - 1 else 0, .12, 'roof' if i % 2 == 0 else 'roof2', None, gable_wall=wm, ends=True)
        # lucarne
        yb = -D / 2 + .7; zb = H + .22 + .7 * math.tan(math.radians(40)); xc = (x0 + x1) / 2
        box(wm, xc - .6, xc + .6, yb, yb + 1.5, zb - .5, zb + 1.0, cull=((0, -1, 0),))
        Fd = Fac((xc - .6, yb, 0), (1, 0, 0), (0, -1, 0), 1.2)
        wall(Fd, wm, zb - .5, zb + 1.0, [(.28, .92, zb + .08, zb + .85, False)], rev=.16); casement(Fd, .28, .92, zb + .08, zb + .85, 'frame', transom=False, rev=.16)
        gable_roof(xc - .6, xc + .6, yb, yb + 2.0, zb + 1.0, .5, .12, .07, 'roof' if i % 2 == 0 else 'roof2', None, gable_wall=wm, axis='y')
        chimney(x0 + .45 if i % 2 else x1 - .45, .3, H, H + .22 + h + .6, .5, .9, 'chim', 'trim', 2)
    return 0

# ---------------- immeuble en pierre de taille, toit mansardé (léger : pas de chanfreins sur les petites pièces) ----------------
def haussmann(W=8.6, D=7.2, nfl=4, bf=3, bs=2, pedi=True, shops=True, balc=None, GH=3.9, FHM=3.2, dormers=True, chims=2):
    """façade à travées, rez-de-chaussée à refends et arcades, balcons filants, corniche, mansarde à lucarnes"""
    H = GH + nfl * FHM; balc = (0, nfl - 1) if balc is None else balc
    for name, F in facades(-W / 2, W / 2, -D / 2, D / 2):
        main = name in ('front', 'back'); nb = bf if main else bs; bay = F.L / nb
        ops = []
        for i in range(nb):
            c = (i + .5) * bay; w2 = min(1.0, bay * .36); ops.append((c - w2, c + w2, 0.0, GH - .55, True))
        wall(F, 'rustic', 0, GH, ops, ARC=8)
        for i, (a0, a1, b0, b1, ar) in enumerate(ops):
            top = b1 - (a1 - a0) / 2
            if name == 'front' and i == nb // 2:  # porte cochère en bois
                e = -REV + .05; F.box('door', a0, a1, 0, top, e - .08, e, back=True); poly('door', half_disc(F, a0, a1, top, e, 8))
            elif shops or name == 'front':
                F.box('shop', a0, a1, 0, .5, -REV + .02, -REV + .12, back=True); casement(F, a0, a1, .5, b1, 'shop', arch=True, transom=False)
            else:
                casement(F, a0, a1, .9, b1, 'frame', arch=True)
                F.box('rustic', a0, a1, 0, .9, -REV, -REV + .01, back=True)
            F.box('stone', (a0 + a1) / 2 - .14, (a0 + a1) / 2 + .14, b1 - .1, b1 + .28, 0, .07)  # clé d'arc
        band(F, GH - .05, GH + .22, .14, 'stone')
        for f in range(nfl):
            z = GH + f * FHM; noble = f == 0 and pedi; filant = f in balc
            ops = [((i + .5) * bay - .62, (i + .5) * bay + .62, z + .22, z + .22 + (2.45 if f == 0 else 2.3), False) for i in range(nb)]
            wall(F, 'stone', z, z + FHM, ops)
            for (a0, a1, b0, b1, _) in ops:
                casement(F, a0, a1, b0, b1, 'frame')
                surround(F, a0, a1, b0, b1, 'stone', w=.16, p=.045, sill=False)
                if noble:  # fronton sur consoles
                    F.box('stone', a0 - .3, a1 + .3, b1 + .16, b1 + .3, 0, .22)
                    for a in (a0 - .26, a1 + .16): F.box('stone', a, a + .1, b1 - .1, b1 + .16, 0, .16)
                else: F.box('stone', a0 - .22, a1 + .22, b1 + .16, b1 + .26, 0, .12)
                if not (filant and main):  # balconnet
                    F.box('stone', a0 - .08, a1 + .08, b0 - .12, b0, 0, .18); railing(F, a0 - .05, a1 + .05, b0, .16, .85, .14)
            if filant and main:  # balcon filant sur consoles
                F.box('stone', -.25, F.L + .25, z + .05, z + .22, 0, .85)
                for i in range(nb + 1):
                    a = min(max(i * bay, .3), F.L - .3); F.box('stone', a - .06, a + .06, z - .35, z + .05, 0, .6)
                railing(F, -.25, F.L + .25, z + .22, .83, .95, .0)
            band(F, z + .02, z + .22, .07, 'stone')
        par = 0 if abs(F.u.x) > .5 else 1  # chaînes d'angle
        for k in range(int((H - GH - .3) / .55)):
            z0 = GH + .24 + k * .55; lng = .62 if (k + par) % 2 else .4
            F.quad('stone', 0, lng, z0, z0 + .5, .03); F.quad('stone', F.L - lng, F.L, z0, z0 + .5, .03)
    for (ov, z0, z1) in [(.06, H, H + .14), (.16, H + .14, H + .24), (.34, H + .24, H + .36), (.42, H + .36, H + .52)]:
        box('stone', -W / 2 - ov, W / 2 + ov, -D / 2 - ov, D / 2 + ov, z0, z1)
    for name, F in facades(-W / 2, W / 2, -D / 2, D / 2):  # modillons
        n = int(F.L / 1.0)
        for k in range(n): a = (k + .5) * F.L / n; F.box('stone', a - .07, a + .07, H + .02, H + .24, 0, .3)
    # mansarde
    ZB = H + .52; I0 = .12; MH, MI, TH, TI = 2.9, .95, .9, min(1.9, D / 2 - .95 - .3)
    ring = lambda z, ins: [(-W / 2 + ins, -D / 2 + ins, z), (W / 2 - ins, -D / 2 + ins, z), (W / 2 - ins, D / 2 - ins, z), (-W / 2 + ins, D / 2 - ins, z)]
    r0, r1, r2 = ring(ZB, I0), ring(ZB + MH, MI), ring(ZB + MH + TH, MI + TI)
    for k in range(4):
        j = (k + 1) % 4; poly('mansard', [r0[k], r0[j], r1[j], r1[k]]); poly('mansard', [r1[k], r1[j], r2[j], r2[k]])
    poly('mansard', r2)
    for k in range(4):
        j = (k + 1) % 4; a, b = Vector(r1[k]), Vector(r1[j])
        box('metal', min(a.x, b.x) - .05, max(a.x, b.x) + .05, min(a.y, b.y) - .05, max(a.y, b.y) + .05, ZB + MH - .06, ZB + MH + .06)
    if dormers:
        for name, F in facades(-W / 2, W / 2, -D / 2, D / 2):
            main = name in ('front', 'back'); nb = bf if main else bs; bay = F.L / nb
            for i in range(nb):
                c = (i + .5) * bay; w2 = .55; e = -(I0 + .03); z0, z1 = ZB + .25, ZB + 2.05
                Fl = Fac(F.P(c - w2, 0, e), F.u, F.n, 2 * w2)
                wall(Fl, 'stone', z0, z1, [(w2 - .36, w2 + .36, z0 + .25, z1 - .15, True)], ARC=6)
                casement(Fl, w2 - .36, w2 + .36, z0 + .25, z1 - .15, 'frame', arch=True, transom=False)
                F.box('mansard', c - w2 - .04, c - w2, z0, z1, e - 1.7, e); F.box('mansard', c + w2, c + w2 + .04, z0, z1, e - 1.7, e)
                F.box('stone', c - w2 - .1, c + w2 + .1, z1, z1 + .14, e - 1.7, e + .1)
                pa, pb = F.P(c - w2 - .12, 0, e + .12), F.P(c + w2 + .12, 0, e - 1.7)
                gable_roof(min(pa.x, pb.x), max(pa.x, pb.x), min(pa.y, pb.y), max(pa.y, pb.y), z1 + .14, .45, 0, .06, 'mansard', None, gable_wall='mansard', axis='y' if abs(F.u.x) > .5 else 'x')
                F.box('stone', c - .45, c + .45, z0 + .15, z0 + .25, e, e + .12)
    for sx in (-1, 1):  # souches de cheminée sur les murs mitoyens
        for k in range(chims):
            yy = -D / 2 + D * (k + .5) / chims; x0 = sx * (W / 2 - .75); zt = ZB + MH + TH + .45
            box('chim', x0 - .24, x0 + .24, yy - .62, yy + .62, ZB + 1.2, zt)
            box('stone', x0 - .29, x0 + .29, yy - .67, yy + .67, zt, zt + .12)
            for q in range(4): cyl('pot', x0, yy - .45 + q * .3, zt + .12, zt + .45 + random.random() * .12, .085, 6, caps=False)
    box('metal', -.6, .6, -.4, .4, ZB + MH + TH, ZB + MH + TH + .45)

# ---------------- tours en modules empilables (le jeu empile socle + N étages + couronnement, et étire en largeur) ----------------
TL = 12.0   # côté du module (m) ; le jeu l'étire pour chaque tour
TFH = 3.2   # hauteur d'étage = celle du jeu

def tower_res_mid():
    """étage courant d'une tour d'habitation : nez de dalle, baies, balcons en saillie avec garde-corps vitré"""
    L = TL / 2
    for name, F in facades(-L, L, -L, L):
        nb = 4; bay = F.L / nb; ops, kinds = [], []
        for i in range(nb):
            c = (i + .5) * bay
            if name in ('front', 'back') and i % 2 == 1: ops.append((c - .8, c + .8, .25, 2.75, False)); kinds.append('door')
            else: ops.append((c - .8, c + .8, .95, 2.75, False)); kinds.append('win')
        wall(F, 'wallt', .25, TFH, ops, rev=.16)
        F.box('conc', -.02, F.L + .02, 0, .25, 0, .06)  # nez de dalle
        for (a0, a1, b0, b1, _), k in zip(ops, kinds):
            casement(F, a0, a1, b0, b1, 'frame', transom=False, rev=.16, t=.06)
            if k == 'door':  # balcon
                F.box('conc', a0 - .55, a1 + .55, .02, .2, 0, 1.3)
                F.box('balg', a0 - .55, a1 + .55, .2, 1.2, 1.26, 1.3)
                for a in (a0 - .55, a1 + .51): F.box('balg', a, a + .04, .2, 1.2, 0, 1.3)
                F.box('metal', a0 - .57, a1 + .57, 1.2, 1.25, 1.24, 1.32)
            else: F.box('conc', a0 - .05, a1 + .05, b0 - .08, b0, 0, .08)

def tower_res_base():
    """socle d'une tour d'habitation : hall vitré, piliers, auvent d'entrée"""
    L = TL / 2; H0 = 4.6
    box('base', -L - .05, L + .05, -L - .05, L + .05, 0, .3)
    for name, F in facades(-L, L, -L, L):
        nb = 4; bay = F.L / nb
        ops = [((i + .5) * bay - 1.15, (i + .5) * bay + 1.15, .3, 3.6, False) for i in range(nb)]
        wall(F, 'conc', .3, H0, ops, rev=.3)
        for (a0, a1, b0, b1, _) in ops: casement(F, a0, a1, b0, b1, 'shop', transom=True, rev=.3, t=.08)
        F.box('conc', -.05, F.L + .05, H0 - .35, H0, 0, .12)
        if name == 'front':
            F.box('metal', bay * 1.2, bay * 2.8, 3.75, 3.9, 0, 2.2); F.box('shop', bay * 1.3, bay * 2.7, 3.9, 4.3, 1.9, 2.0)
            for a in (bay * 1.25, bay * 2.75): F.box('metal', a - .06, a + .06, .3, 3.75, 2.0, 2.12)

def tower_top(office=False):
    """couronnement : toit, acrotère, local technique, climatiseurs, réservoir / antennes"""
    L = TL / 2
    flat_roof(-L, L, -L, L, 0, 'roofm', 'conc' if not office else 'mull', ph=.9 if office else .55, pt=.25)
    box('wallt' if not office else 'mull', -2.2, 1.8, -1.0, 2.4, 0, 3.0)
    box('roofm', -2.35, 1.95, -1.15, 2.55, 3.0, 3.15)
    for (x, y) in ((3.2, -3.2), (3.2, -1.6), (-3.6, -3.4)): ac_unit(x, y, 0)
    if office:
        for k in range(2): cyl('metal', 3.5 + k * .9, 3.3, 0, 6 + k * 2, .06, 6, caps=False)
    else:
        cyl('metal', 3.4, 3.2, 0, 2.4, .9, 12); cyl('roofm', 3.4, 3.2, 2.4, 2.7, .95, 12, r2=.2)
        for (dx, dy) in ((.6, .6), (-.6, .6), (.6, -.6), (-.6, -.6)): box('metal', 3.4 + dx - .04, 3.4 + dx + .04, 3.2 + dy - .04, 3.2 + dy + .04, 0, .3)

def office_mid():
    """étage de bureaux : mur-rideau (vitrage pleine largeur), allège sombre, meneaux verticaux en saillie"""
    L = TL / 2; n = 8
    for name, F in facades(-L, L, -L, L):
        F.quad('spand', 0, F.L, 0, .85, -.08)
        for i in range(n):
            a0, a1 = i * F.L / n, (i + 1) * F.L / n
            glass(F, a0, a1, .85, TFH, -.12)
        quad('spand', F.P(0, .85, -.08), F.P(0, .85, -.12), F.P(F.L, .85, -.12), F.P(F.L, .85, -.08))
        for i in range(n + 1):
            a = i * F.L / n; w = .09 if 0 < i < n else .2
            a0, a1 = max(0, a - w), min(F.L, a + w)
            F.quad('mull', a0, a1, 0, TFH, .1)
            if a0 > 0: quad('mull', F.P(a0, 0, -.12), F.P(a0, 0, .1), F.P(a0, TFH, .1), F.P(a0, TFH, -.12))
            if a1 < F.L: quad('mull', F.P(a1, 0, .1), F.P(a1, 0, -.12), F.P(a1, TFH, -.12), F.P(a1, TFH, .1))
        F.quad('mull', 0, F.L, -.0, .1, .1)

def office_base():
    """hall de bureaux double hauteur : grands vitrages, piliers, marquise"""
    L = TL / 2; H0 = 4.6
    box('base', -L - .05, L + .05, -L - .05, L + .05, 0, .3)
    for name, F in facades(-L, L, -L, L):
        n = 4
        for i in range(n):
            a0, a1 = i * F.L / n + .25, (i + 1) * F.L / n - .25
            glass(F, a0, a1, .3, H0 - .5, -.6)
            for k in range(1, 3): F.quad('mull', a0 + (a1 - a0) * k / 3 - .04, a0 + (a1 - a0) * k / 3 + .04, .3, H0 - .5, -.58)
            F.quad('mull', a0, a1, 2.9, 2.98, -.58)
        for i in range(n + 1):
            a = i * F.L / n; F.box('conc', max(0, a - .25), min(F.L, a + .25), .3, H0, -.6 if 0 < i < n else -.6, .05)
        F.box('spand', 0, F.L, H0 - .5, H0, -.6, .05)
        quad('spand', F.P(0, H0 - .5, -.6), F.P(F.L, H0 - .5, -.6), F.P(F.L, H0 - .5, .05), F.P(0, H0 - .5, .05))
        if name == 'front':
            F.box('metal', F.L * .3, F.L * .7, 3.6, 3.75, 0, 2.6)
    box('conc', -L + .5, L - .5, -L + .5, L - .5, .3, H0 - .5, cull=((0, 0, 1), (0, 0, -1)))

# ---------------- commerces ----------------
def shopfront(F, a0, a1, z0=0.0, GH=3.7, door=True):
    """devanture : piliers et bandeau d'enseigne de la couleur de la boutique, vitrine sur soubassement, porte"""
    F.box('shopc', a0, a0 + .35, z0, GH - .6, 0, .12); F.box('shopc', a1 - .35, a1, z0, GH - .6, 0, .12)
    F.box('shopc', a0 - .05, a1 + .05, GH - .65, GH, 0, .2)   # bandeau (l'enseigne du jeu se pose dessus)
    F.box('shopc', a0 + .35, a1 - .35, z0, z0 + .55, -.12, 0)  # soubassement
    w = a1 - a0 - .7; m = (a0 + a1) / 2
    if door:
        F.box('door', m - .5, m + .5, z0, z0 + 2.4, -.2, -.14, back=True)
        F.quad('shopc', m - .55, m + .55, z0 + 2.4, z0 + 2.5, -.12)
        for (x0, x1) in ((a0 + .35, m - .55), (m + .55, a1 - .35)):
            F.quad('shopc', x0, x1, z0 + .55, z0 + .62, -.12); glass(F, x0 + .03, x1 - .03, z0 + .62, GH - .7, -.16)
            F.quad('shopc', (x0 + x1) / 2 - .03, (x0 + x1) / 2 + .03, z0 + .62, GH - .7, -.12)
        F.quad('shopc', m - .55, m + .55, z0 + 2.5, GH - .65, -.12)
    else:
        glass(F, a0 + .38, a1 - .38, z0 + .62, GH - .7, -.16)
    F.quad('wall', a0 + .35, a1 - .35, GH - .7, GH - .65, -.14)

def shop(W=7.6, D=6.2, up=1, roof='gable'):
    """boutique de quartier : rez-de-chaussée commerçant, logement au-dessus, toit à deux pans ou terrasse"""
    GH = 3.7; H = GH + up * FHH; x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    for name, F in facades(x0, x1, y0, y1):
        if name == 'front':
            wall(F, 'shopw', GH, H, [((i + .5) * F.L / 3 - .55, (i + .5) * F.L / 3 + .55, GH + f * FHH + .8, GH + f * FHH + 2.25, False) for f in range(up) for i in range(3)])
            shopfront(F, 0, F.L, 0, GH)
            for f in range(up):
                for i in range(3):
                    c = (i + .5) * F.L / 3; a0, a1, b0, b1 = c - .55, c + .55, GH + f * FHH + .8, GH + f * FHH + 2.25
                    casement(F, a0, a1, b0, b1, 'frame'); surround(F, a0, a1, b0, b1, 'trim', w=.12, p=.04); shutters(F, a0, a1, b0, b1)
        else:
            n = 2 if F.L > 6 else 1
            ops = [((i + .5) * F.L / n - .5, (i + .5) * F.L / n + .5, GH + f * FHH + .8, GH + f * FHH + 2.2, False) for f in range(up) for i in range(n)]
            ops += [((i + .5) * F.L / n - .5, (i + .5) * F.L / n + .5, 1.0, 2.6, False) for i in range(n)] if name == 'back' else []
            wall(F, 'shopw', 0, H, ops)
            for (a0, a1, b0, b1, _) in ops: casement(F, a0, a1, b0, b1, 'frame', transom=False); F.box('trim', a0 - .06, a1 + .06, b0 - .08, b0, 0, .1)
        band(F, GH, GH + .14, .06, 'trim')
    box('base', x0 - .03, x1 + .03, y0 - .03, y1 + .03, 0, .12, cull=((0, -1, 0),))
    if roof == 'gable':
        box('trim', x0 - .1, x1 + .1, y0 - .1, y1 + .1, H, H + .18)
        h = D / 2 * math.tan(math.radians(36)); gable_roof(x0, x1, y0, y1, H + .18, h, .25, .12, 'roof', 'fascia', gable_wall='shopw')
        chimney(x1 - 1.0, .6, H, H + h + .6, .5, .7, 'chim', 'trim', 2)
    else:
        box('trim', x0 - .12, x1 + .12, y0 - .12, y1 + .12, H, H + .2)
        flat_roof(x0, x1, y0, y1, H + .2, 'roofm', 'trim', ph=.6, pt=.22)
        ac_unit(1.6, 1.2, H + .2); ac_unit(-1.8, 1.6, H + .2)
        box('shopw', -1.0, .4, .4, 2.2, H + .2, H + 2.4); box('roofm', -1.1, .5, .3, 2.3, H + 2.4, H + 2.5)

def store(W=15.0, D=11.0, big=False):
    """grand magasin 2x2 : longue devanture ou boîte commerciale bardée avec entrée vitrée"""
    x0, x1, y0, y1 = -W / 2, W / 2, -D / 2, D / 2
    if big:
        H = 5.6
        for name, F in facades(x0, x1, y0, y1):
            F.quad('clad', 0, F.L, .3, H)
            for k in range(1, int(F.L / 1.2)): F.quad('mull', k * F.L / int(F.L / 1.2) - .02, k * F.L / int(F.L / 1.2) + .02, .3, H, .02)
            F.box('shopc', -.05, F.L + .05, H - .9, H, 0, .15)
            if name == 'front':
                a0, a1 = F.L * .3, F.L * .7
                F.box('base', a0 - .1, a1 + .1, .3, 4.0, 0, .05)
                glass(F, a0, a1, .3, 3.9, .06)
                for k in range(1, 6): F.quad('mull', a0 + (a1 - a0) * k / 6 - .03, a0 + (a1 - a0) * k / 6 + .03, .3, 3.9, .08)
                F.quad('mull', a0, a1, 2.6, 2.66, .08)
                F.box('shopc', a0 - .3, a1 + .3, 3.95, 4.25, 0, 1.6)
        box('base', x0 - .05, x1 + .05, y0 - .05, y1 + .05, 0, .3)
        flat_roof(x0, x1, y0, y1, H, 'roofm', 'shopc', ph=.5, pt=.2)
        for (x, y) in ((-4, 2), (-1, 3), (3, 2.5), (5, -2)): ac_unit(x, y, H)
        return
    GH = 3.7; H = GH + FHH
    for name, F in facades(x0, x1, y0, y1):
        if name == 'front':
            n = 4; bw = F.L / n
            wall(F, 'shopw', GH, H, [((i + .5) * bw - .7, (i + .5) * bw + .7, GH + .8, GH + 2.3, False) for i in range(n)])
            for i in range(n): shopfront(F, i * bw + .05, (i + 1) * bw - .05, 0, GH, door=(i in (1, 2)))
            for i in range(n):
                c = (i + .5) * bw; casement(F, c - .7, c + .7, GH + .8, GH + 2.3, 'frame'); surround(F, c - .7, c + .7, GH + .8, GH + 2.3, 'trim', w=.12, p=.04)
        else:
            n = max(1, int(F.L / 3.6))
            ops = [((i + .5) * F.L / n - .55, (i + .5) * F.L / n + .55, GH + .8, GH + 2.2, False) for i in range(n)]
            wall(F, 'shopw', 0, H, ops)
            for (a0, a1, b0, b1, _) in ops: casement(F, a0, a1, b0, b1, 'frame', transom=False)
        band(F, GH, GH + .14, .06, 'trim')
    box('base', x0 - .03, x1 + .03, y0 - .03, y1 + .03, 0, .12, cull=((0, -1, 0),))
    box('trim', x0 - .12, x1 + .12, y0 - .12, y1 + .12, H, H + .2)
    flat_roof(x0, x1, y0, y1, H + .2, 'roofm', 'trim', ph=.6, pt=.22)
    for (x, y) in ((-4, 2), (2, 3), (5, -1.5)): ac_unit(x, y, H + .2)

# ---------------- industrie ----------------
# rôles : cladi = bardage en tôle (teinté par le jeu), roofi = couverture en tôle, rdoor/rdoor2 = portes sectionnelles,
# band = bandeau de couleur, socle = béton, offw = enduit des bureaux, brickw = brique d'usine, skyl = lanterneaux, silo = tôle claire
STEEL = 'c_2d3238'

def steelwin(F, a0, a1, b0, b1, nx=3, nz=2, mat=STEEL, t=.07, rev=.18):
    """fenêtre d'atelier : grille de profilés acier devant une seule vitre"""
    e = -rev + .05
    for k in range(nx + 1):
        a = a0 + (a1 - a0) * k / nx; F.quad(mat, max(a0, a - t / 2), min(a1, a + t / 2), b0, b1, e)
    for k in range(nz + 1):
        z = b0 + (b1 - b0) * k / nz; F.quad(mat, a0, a1, max(b0, z - t / 2), min(b1, z + t / 2), e + .006)
    glass(F, a0, a1, b0, b1, e - .03)

def roller(F, a0, a1, b0, b1, mat='rdoor', rev=.3, coffre=True):
    """porte sectionnelle : panneau à lames en relief, coffre au-dessus"""
    e = -rev + .02
    F.quad(mat, a0, a1, b0, b1, e)
    n = max(3, int((b1 - b0) / .5))
    for k in range(1, n):
        z = b0 + (b1 - b0) * k / n; F.box(mat, a0, a1, z - .03, z + .03, e, e + .03)
    if coffre: F.box('c_3a3f45', a0 - .12, a1 + .12, b1, b1 + .32, 0, .14)

def pdoor(F, a0, a1, b0, b1, rev=.2):
    e = -rev + .04; F.box('pdoor', a0, a1, b0, b1, e - .04, e, back=True)
    F.box('c_3a3f45', a0 - .3, a1 + .3, b1 + .05, b1 + .15, 0, .9)  # petit auvent

def plinth_segs(F, gaps, h=.4, mat='socle', p=.05):
    """soubassement en béton le long de la façade, interrompu aux portes"""
    a = 0.0
    for g0, g1 in sorted(gaps) + [(F.L, F.L)]:
        if g0 - a > .05: F.box(mat, a, g0, 0, h, 0, p)
        a = max(a, g1)

def sawtooth(x0, x1, y0, y1, zb, n, h, roof='roofi', endw='cladi', t=.12, over=.15):
    """toit en sheds : pans de tôle qui montent vers l'arrière (visibles depuis la rue), verrières verticales tournées vers +y, noues avec chéneau"""
    tw = (y1 - y0) / n; W = x1 - x0
    for i in range(n):
        ya, yb = y0 + i * tw, y0 + (i + 1) * tw; zh = zb + h
        slab(roof, [(x0 - over, ya, zb), (x1 + over, ya, zb), (x1 + over, yb, zh), (x0 - over, yb, zh)], t)
        glass_poly([(x1, yb, zb), (x0, yb, zb), (x0, yb, zh - t), (x1, yb, zh - t)])
        nm = max(2, int(W / 1.2))
        for k in range(1, nm): xx = x0 + W * k / nm; quad(STEEL, (xx + .04, yb + .03, zb), (xx - .04, yb + .03, zb), (xx - .04, yb + .03, zh - t), (xx + .04, yb + .03, zh - t))
        zm = zb + (h - t) * .5
        quad(STEEL, (x1, yb + .035, zm - .035), (x0, yb + .035, zm - .035), (x0, yb + .035, zm + .035), (x1, yb + .035, zm + .035))
        poly(endw, [(x0, ya, zb), (x0, yb, zh), (x0, yb, zb)]); poly(endw, [(x1, ya, zb), (x1, yb, zb), (x1, yb, zh)])
        if i < n - 1: box('gutter', x0 - over, x1 + over, yb - .12, yb + .12, zb - .02, zb + .08)

def office_block(x0, x1, y0, y1, floors, FHo=3.1, wallm='offw', winf=('front', 'right'), door=None, skip=(), plinth=.3, roof='roofm', cap='trim'):
    """petits bureaux : bandeaux de fenêtres, porte vitrée avec auvent, toit plat"""
    H = plinth + floors * FHo
    box('socle', x0 - .03, x1 + .03, y0 - .03, y1 + .03, 0, plinth)
    for name, F in facades(x0, x1, y0, y1):
        if name in skip: continue
        ops = []
        if name in winf:
            for f in range(floors):
                z = plinth + f * FHo
                segs = [(.35, F.L - .35)]
                if door and name == door[0] and f == 0:
                    ops.append((door[1], door[2], plinth, plinth + 2.3, False)); segs = [(.35, door[1] - .4), (door[2] + .4, F.L - .35)]
                for s0, s1 in segs:
                    if s1 - s0 > .7: ops.append((s0, s1, z + .9, z + 2.3, False))
        wall(F, wallm, plinth, H, ops, rev=.16)
        for (a0, a1, b0, b1, _) in ops:
            if b0 <= plinth + .01:
                e = -.12; glass(F, a0 + .08, a1 - .08, b0, b1 - .08, e - .02)
                for (p0, p1, q0, q1) in ((a0, a0 + .08, b0, b1), (a1 - .08, a1, b0, b1), (a0, a1, b1 - .08, b1), ((a0 + a1) / 2 - .03, (a0 + a1) / 2 + .03, b0, b1)): F.quad(STEEL, p0, p1, q0, q1, e)
                F.box('c_3a3f45', a0 - .5, a1 + .5, b1 + .25, b1 + .4, 0, 1.3)
            else:
                steelwin(F, a0, a1, b0, b1, nx=max(1, round((a1 - a0) / 1.2)), nz=1, mat='c_3b4046', rev=.16)
        band(F, H - .02, H + .0, .0, cap)
    flat_roof(x0, x1, y0, y1, H, roof, cap, ph=.45, pt=.18)
    return H

def ind_gutters(x0, x1, ys, z, pipes=()):
    for yy, s in ys:
        box('gutter', x0 - .2, x1 + .2, yy + s * .05, yy + s * .25, z - .18, z - .04) if s > 0 else box('gutter', x0 - .2, x1 + .2, yy - .25, yy - .05, z - .18, z - .04)
    for (x, y) in pipes: box('gutter', x - .06, x + .06, y - .06, y + .06, .1, z - .1)

def workshop():
    """petit atelier (1 case) : hangar à deux pans en tôle, grande porte, bureau accolé"""
    x0, x1, y0, y1, H = -4.2, 2.0, -1.0, 4.2, 3.4
    for name, F in facades(x0, x1, y0, y1):
        if name == 'front':
            ops = [(.6, 3.8, 0, 3.0, False), (4.5, 5.4, 0, 2.2, False)]
            wall(F, 'cladi', 0, H, ops, rev=.3)
            roller(F, .6, 3.8, 0, 3.0); pdoor(F, 4.5, 5.4, 0, 2.2)
            plinth_segs(F, [(.6, 3.8), (4.5, 5.4)])
        elif name == 'right':
            ops = [(3.0, 4.6, 2.0, 2.9, False)]; wall(F, 'cladi', 0, H, ops, rev=.18); steelwin(F, 3.0, 4.6, 2.0, 2.9, 2, 1); plinth_segs(F, [])
        elif name == 'left':
            ops = [(.8, 2.3, 2.0, 2.9, False), (2.9, 4.4, 2.0, 2.9, False)]; wall(F, 'cladi', 0, H, ops, rev=.18)
            for o in ops: steelwin(F, o[0], o[1], o[2], o[3], 2, 1)
            plinth_segs(F, [])
        else:
            ops = [(1.0, 2.6, 2.0, 2.9, False), (3.6, 5.2, 2.0, 2.9, False)]; wall(F, 'cladi', 0, H, ops, rev=.18)
            for o in ops: steelwin(F, o[0], o[1], o[2], o[3], 2, 1)
            plinth_segs(F, [])
        F.box('band', -.05 if name in ('front', 'back') else 0, F.L + (.05 if name in ('front', 'back') else 0), H - .35, H - .05, 0, .05)
    h, over = 1.25, .35
    gable_roof(x0, x1, y0, y1, H, h, over, .12, 'roofi', 'c_3b4046', gable_wall='cladi')
    zl = H - over * h / ((y1 - y0) / 2); ym = (y0 + y1) / 2
    ind_gutters(x0, x1, [(y0 - over, -1), (y1 + over, 1)], zl, [(x0 + .15, y0 - .1), (x1 - 2.6, y0 - .1)])
    # lanterneaux translucides sur le pan avant
    nrm = Vector((0, -h, ym - y0)).normalized() * .03
    for xa in (-3.4, -1.2):
        pts = []
        for (xx, s) in ((xa, .2), (xa + 1.0, .2), (xa + 1.0, .8), (xa, .8)):
            pts.append(Vector((xx, y0 + s * (ym - y0), H + s * h)) + nrm)
        poly('skyl', pts)
    cyl('metal', -2.8, 3.0, 3.7, 4.9, .2, 10); cyl('c_3b4046', -2.8, 3.0, 4.9, 5.05, .3, 10)
    # bureau accolé à droite
    office_block(2.45, 4.75, -1.9, 1.3, 1, FHo=3.0, winf=('front', 'right'), door=('front', 1.2, 2.0))
    ac_unit(3.7, .2, 3.3)

def warehouse():
    """entrepôt (1 case) : grand volume en tôle, quai de chargement, lanterneaux, bureaux sur deux niveaux"""
    x0, x1, y0, y1, H = -4.4, 2.4, -1.6, 4.4, 4.4
    for name, F in facades(x0, x1, y0, y1):
        if name == 'front':
            ops = [(.6, 3.0, 1.1, 3.9, False), (3.4, 5.8, 1.1, 3.9, False), (6.0, 6.7, 0, 2.2, False)]
            wall(F, 'cladi', 0, H, ops, rev=.3)
            for (a0, a1, b0, b1, _) in ops[:2]:
                roller(F, a0, a1, b0, b1, coffre=False)
                for (p0, p1, q0, q1) in ((a0 - .18, a0, b0, b1 + .2), (a1, a1 + .18, b0, b1 + .2), (a0, a1, b1, b1 + .2)): F.box('c_1f2124', p0, p1, q0, q1, 0, .22)
                for aa in (a0 + .25, a1 - .45): F.box('c_1f2124', aa, aa + .2, .7, 1.05, -.0, .2)
            pdoor(F, 6.0, 6.7, 0, 2.2)
            F.box('socle', .2, 6.2 - .4, 0, 1.1, 0, 1.2)  # quai
        elif name == 'left':
            ops = [(.4, 5.6, 2.9, 3.7, False)]; wall(F, 'cladi', 0, H, ops, rev=.18); steelwin(F, .4, 5.6, 2.9, 3.7, 5, 1); plinth_segs(F, [])
        else:
            wall(F, 'cladi', 0, H, [], rev=.18); plinth_segs(F, [])
        F.box('band', -.06 if name in ('front', 'back') else 0, F.L + (.06 if name in ('front', 'back') else 0), H - .9, H - .25, 0, .06)
    flat_roof(x0, x1, y0, y1, H, 'roofi', 'cladi', ph=.35, pt=.15)
    for xa in (-3.4, -1.3, .8):
        box('skyl', xa - .5, xa + .5, -.2, 3.2, H, H + .35)
    ind_gutters(x0, x1, [], H, [(x0 + .1, y0 - .1), (x1 - .2, y0 - .1)])
    for (x, y) in ((x0 + .1, y0 - .1), (x1 - .2, y0 - .1)): box('gutter', x - .06, x + .06, y - .06, y + .06, .1, H + .2)
    office_block(2.4, 4.6, -1.6, 2.0, 2, FHo=3.0, winf=('front', 'right'), door=('front', .55, 1.45), skip=('left',))
    ac_unit(3.5, .8, .3 + 6.0)

def factory(brick=True, H=3.8, h=1.5, silos=False):
    """usine à sheds (1 case) : murs en brique ou en tôle, verrières, porte de quai ; bureaux ou silos à droite"""
    x0, x1, y0, y1 = -4.4, 2.8, -2.0, 4.4
    W = 'brickw' if brick else 'cladi'
    for name, F in facades(x0, x1, y0, y1):
        if name == 'front':
            if brick:
                ops = [(.6, 3.4, 0, 3.2, False), (4.0, 5.2, .9, 3.0, False), (5.6, 6.8, .9, 3.0, False)]
            else:
                ops = [(.5, 3.3, .4, 3.4, False), (3.8, 6.9, 1.8, 2.8, False)]
            wall(F, W, 0, H, ops, rev=.3)
            roller(F, ops[0][0], ops[0][1], ops[0][2], ops[0][3])
            for o in ops[1:]: steelwin(F, o[0], o[1], o[2], o[3], 3 if o[1] - o[0] < 2 else 6, 2 if brick else 1, rev=.3)
            if not brick: F.box('socle', .2, 3.6, 0, .4, 0, 1.0)
            plinth_segs(F, [(ops[0][0], ops[0][1])] if brick else [(.2, 3.6)], h=.5)
        else:
            n = 3 if name in ('left', 'right') else 2
            spots = [(.6 + i * 2.0, 1.8 + i * 2.0) for i in range(n)]
            if name == 'right' and not silos: spots = [(2.6, 3.8), (4.6, 5.8)]
            ops = [(a, b, 1.0, 3.0, False) for a, b in spots] if brick else [(a, b, 2.0, 3.0, False) for a, b in spots]
            wall(F, W, 0, H, ops, rev=.25)
            for o in ops: steelwin(F, o[0], o[1], o[2], o[3], 2, 2 if brick else 1, rev=.25)
            plinth_segs(F, [], h=.5)
        if brick: F.box('socle', -.08, F.L + .08, H - .35, H, 0, .08)
        else: F.box('band', -.06 if name in ('front', 'back') else 0, F.L + (.06 if name in ('front', 'back') else 0), H - .8, H - .25, 0, .06)
    sawtooth(x0, x1, y0, y1, H, 3, h, endw=W)
    for (x, y) in ((x0 + .1, y0 - .12), (x1 - .1, y0 - .12)): box('gutter', x - .06, x + .06, y - .06, y + .06, .1, H + .1)
    box('gutter', x0 - .15, x1 + .15, y1 - .02, y1 + .22, H - .1, H + .05)
    if silos:
        silo(3.75, -.4, .85, 5.2); silo(3.75, -2.75, .7, 4.2)
        box('metal', 3.6, 3.9, -2.75, -.4, 4.1, 4.2)  # passerelle
        tube('c_d0a030', (x1, -.4, 3.0), (2.95, -.4, 3.0), .14); tube('c_7d848b', (3.75, -.4, 5.5), (2.0, -.4, H + h * .4), .1)
        tube('c_7d848b', (x1, -1.6, 2.4), (3.75, -2.1, 2.4), .09)
    else:
        office_block(2.8, 4.8, -2.4, -.2, 1, FHo=3.0, winf=('front', 'right'), door=('front', .9, 1.7), skip=('left',))
        ac_unit(3.8, -1.3, 3.3)

def silo(x, y, r, h, mat='silo'):
    """silo en tôle : socle béton, cerclages, toit conique, trappe, échelle"""
    cyl('socle', x, y, 0, .35, r + .18, 16)
    cyl(mat, x, y, .35, h, r, 16, caps=False)
    for k in (.3, .55, .8): cyl('c_5c636b', x, y, h * k, h * k + .1, r + .04, 16, caps=False)
    cyl(mat, x, y, h, h + r * .55, r + .06, 16, r2=.14)
    cyl('c_3a3f45', x, y, h + r * .55, h + r * .55 + .2, .16, 8)
    box('c_3a3f45', x - .15, x + .15, y - r - .08, y - r + .02, .5, h + .1)

def usine_big():
    """grande usine (2x2 cases) : atelier à sheds, quais, bureaux sur deux étages, trois silos reliés par des tuyaux"""
    x0, x1, y0, y1, H = -9.2, 3.2, -2.4, 8.4, 4.2
    for name, F in facades(x0, x1, y0, y1):
        if name == 'front':
            docks = [(1.0, 3.0), (3.8, 5.8), (6.6, 8.6)]
            ops = [(a, b, .5, 2.8, False) for a, b in docks] + [(9.4, 10.3, 0, 2.2, False)] + [(.6, 12.0, 3.25, 3.85, False)]
            wall(F, 'cladi', 0, H, ops, rev=.3)
            for i, (a, b) in enumerate(docks):
                roller(F, a, b, .5, 2.8, 'rdoor2' if i == 2 else 'rdoor', coffre=False)
                for (p0, p1, q0, q1) in ((a - .18, a, .5, 3.0), (b, b + .18, .5, 3.0), (a, b, 2.8, 3.0)): F.box('c_1f2124', p0, p1, q0, q1, 0, .22)
            pdoor(F, 9.4, 10.3, 0, 2.2)
            steelwin(F, .6, 12.0, 3.25, 3.85, 10, 1)
            F.box('socle', .5, 9.1, 0, .5, 0, 1.0)  # quai
        elif name == 'left':
            ops = [(.6, 10.2, 2.6, 3.4, False)]; wall(F, 'cladi', 0, H, ops, rev=.2); steelwin(F, .6, 10.2, 2.6, 3.4, 8, 1)
        elif name == 'right':
            ops = [(.6, 4.6, 2.6, 3.4, False)]; wall(F, 'cladi', 0, H, ops, rev=.2); steelwin(F, .6, 4.6, 2.6, 3.4, 4, 1)
        else:
            wall(F, 'cladi', 0, H, [], rev=.2)
        F.box('socle', -.1 if name in ('front', 'back') else 0, F.L + (.1 if name in ('front', 'back') else 0), 0, .8 if name != 'front' else .5, 0, .1) if name != 'front' else plinth_segs(F, [(.5, 9.1), (9.4, 10.3)], h=.5)
        F.box('band', -.06 if name in ('front', 'back') else 0, F.L + (.06 if name in ('front', 'back') else 0), H - .45, H - .05, 0, .06)
    sawtooth(x0, x1, y0, y1, H, 4, 1.7)
    for (x, y) in ((x0 + .1, y0 - .12), (x1 - .1, y0 - .12)): box('gutter', x - .07, x + .07, y - .07, y + .07, .1, H + .1)
    # bureaux
    Ho = office_block(3.3, 9.1, -6.1, -1.5, 2, FHo=3.2, wallm='conc', winf=('front', 'left', 'right'), door=('front', 1.4, 2.4))
    for (x, y) in ((5.0, -4.6), (7.4, -3.0)): ac_unit(x, y, Ho)
    # silos, passerelle et tuyaux
    for (x, y, r, h) in ((5.0, 7.2, 1.3, 7.8), (8.0, 7.2, 1.3, 7.8), (6.5, 4.2, 1.1, 6.2)): silo(x, y, r, h)
    box('metal', 5.0, 8.0, 7.0, 7.4, 7.6, 7.75); box('metal', 6.3, 6.7, 4.2, 7.2, 6.0, 6.15)
    tube('c_7d848b', (5.0, 7.2, 9.0), (2.7, 5.0, 6.0), .22)
    tube('c_d0a030', (x1, 6.2, 3.0), (5.0 - 1.25, 6.4, 3.0), .2); tube('c_5a7f9a', (x1, 6.6, 2.4), (8.0 - 1.25, 6.8, 2.4), .16)
    box('c_3a3f45', 4.9, 5.1, 5.1, 5.3, 0, 8.8)
