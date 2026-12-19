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
