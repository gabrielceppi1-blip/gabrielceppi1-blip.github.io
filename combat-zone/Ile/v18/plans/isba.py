import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
def marches(self, side, x, w, c, z, bas, m="Pierre de taille", pas=.17, giron=.30):          # full steps (those of the tool are thin slabs)
    n = max(1, math.ceil((z - bas) / pas - .01)); h = (z - bas) / n; f = self.local(side, c)
    for i in range(n): self.box(f(x - w / 2, -.35 - (i + 1) * giron, bas - .4), f(x + w / 2, -.35 - i * giron if i else 0, z - i * h - (0 if i else .01)), m, "snwet")
    q = [f(x - w / 2, -.35 - n * giron - .12, bas), f(x + w / 2, -.35 - n * giron - .12, bas), f(x + w / 2, -.34, z), f(x - w / 2, -.34, z)]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[2] > 0 else q[::-1]; self.poly(q, m, "", True)
Maison.marches = marches
def lit_garni(M, x, y, a, s=(1, 1, 1), couverture='Papier damas rouge'):                                        # the iron bed with a mattress, a pillow and a blanket
    M.meuble('lit_fer', x, y, a, s=s); r = M.r; an = math.radians(a); z = r['z']
    def bloc(u0, v0, z0, u1, v1, z1, m):
        k = ('meuble', m); n = len(M.L[k]) if k in M.L else 0; M.box((u0, v0, z0), (u1, v1, z1), m, layer='meuble', col=False, k=.9); T = M.L[k][n:]
        P = turn(T[..., :3], an) + np.array([x, y, 0.]); N = turn(T[..., 3:6], an); M.L[k][n:] = np.concatenate([P, N, T[..., 6:]], 2)
    w, l, h = .40 * s[0], .90 * s[1], .44 * s[2]; bloc(-w, -l, z + h, w, l, z + h + .13, 'Rideau lin'); bloc(-w * .72, l - .40, z + h + .13, w * .72, l - .06, z + h + .23, 'Rideau lin'); bloc(-w - .02, -l + .02, z + h - .08, w + .02, l - .55, z + h + .16, couverture)
M = Maison('isba')
Z, H = .80, 2.365                                                 # the real logs, floor and ceiling of the model are kept: they only get the light of the rooms
sal = M.piece(-3.42, -1.88, -.38, 2.94, z=Z, h=H, sol='', plafond='', sans='snew', vide=False, nom='salle au poêle')
cui = M.piece(-.05, -1.88, 3.78, 2.94, z=Z, h=H, sol='', plafond='', sans='snew', vide=False, nom='entrée et cuisine')
JOURS = [(-3.55, -.65), (-3.55, 1.82), (-2.02, -2.), (2.45, -2.), (3.95, -.64), (3.95, 1.82), (2.5, 3.1), (.62, 3.1), (.69, -2.)]
def interieur(lo, hi, pas):
    """What is inside goes to the layer that is lit by the lamps, cut in small pieces (smaller round the windows) so that the light has places to stand on."""
    for k in [k for k in M.L if k[0] == 'near' and not k[1].startswith(('Vitrage', 'Pierre'))]:
        T = M.L[k]; c = T[..., :3].mean(1); i = ((c > lo) & (c < hi)).all(1)
        if not i.any(): continue
        M.L[k] = T[~i]; D = T[i]
        if 'board' in k[1]:                                       # floor and ceiling of the model look the wrong way: turned towards the room
            n = np.cross(D[:, 1, :3] - D[:, 0, :3], D[:, 2, :3] - D[:, 0, :3]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); z = D[..., 2].mean(1); f = ((n[:, 2] < -.9) & (z < 1.1)) | ((n[:, 2] > .9) & (z > 3.)); D[f] = D[f][:, ::-1]
            g = (abs(n[:, 2]) > .9) & ((z < 1.1) | (z > 3.)); D[g, :, 3:6] = 0; D[g, :, 5] = np.where(z[g] < 1.1, 1., -1.)[:, None]
        for tour in range(2):
            for _ in range(12):
                e = np.linalg.norm(D[:, [1, 2, 0], :3] - D[..., :3], axis=2); j = e.argmax(1); c = D[..., :3].mean(1); p = np.full(len(D), pas if tour == 0 else 9.)
                if tour: near = np.min([np.hypot(c[:, 0] - x, c[:, 1] - y) for x, y in JOURS], 0); p[(near < .95) & (c[:, 2] > 1.3)] = pas * .45
                big = e.max(1) > p
                if not big.any(): break
                B, j = D[big], j[big]; n = np.arange(len(B)); a, b, o = B[n, j], B[n, (j + 1) % 3], B[n, (j + 2) % 3]; m = (a + b) / 2; D = np.concatenate([D[~big], np.stack([a, m, o], 1), np.stack([m, b, o], 1)])
        M.tri('meuble', k[1], D)
M.porte('s', .685, .93, 1.93, z=Z, style='sienne', cadre='Bois sombre', seuil='Bois sombre')
M.porte('n', .62, .88, 1.95, z=Z, style='planches', bois='Planches grises', cadre='Bois sombre', marches=Z, seuil='Bois sombre')
interieur(np.array([-3.66, -2.12, .70]), np.array([4.02, 3.10, 3.25]), .62)
def rampe(x0, y0, z0, x1, y1, z1, a, b, sens):
    """An unseen slope over the steps the model has, so that one goes up without a jolt: from (z0) to (z1) along sens ('x' or 'y'), between a and b on the other axis."""
    q = [(x0, a, z0), (x1, a, z1), (x1, b, z1), (x0, b, z0)] if sens == 'x' else [(a, y0, z0), (a, y1, z1), (b, y1, z1), (b, y0, z0)]; n = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); M.poly(q if n[2] > 0 else q[::-1], 'Bois sombre', '', True)
rampe(-1.26, 0, 0, -.10, 0, .80, -3.42, -2.2, 'x'); M.poly([(-3.66, -2.3, Z - .005), (4.02, -2.3, Z - .005), (4.02, 3.2, Z - .005), (-3.66, 3.2, Z - .005)], 'Bois sombre', '', True)      # the floor of the model held nobody
# ----- the white stove: body, sleeping place above, chimney, mouth and fire -----
M.r = sal
def four(a, b, faces='snwet', m='Mur blanc', col=True): M.box(a, b, m, faces, layer='in', col=col)
X0, X1, Y0, Y1 = -1.72, -.40, 1.32, 2.92; A0, A1, ZB, ZS, ZH = -1.40, -.72, Z + .36, Z + .72, Z + 1.42                                    # its mouth looks at the room, under an arch
four((X0, Y0, Z), (X1, Y1, ZB), 'snwt'); four((X0, Y0, ZB), (X1, Y1, ZH), 'wnt'); four((X0, Y0, ZB), (A0, Y0 + .01, ZH), 's'); four((A1, Y0, ZB), (X1, Y0 + .01, ZH), 's'); four((X0 + .62, Y0 + .30, ZH), (X1, Y1 - .3, Z + H), 'snw')
arc = [((A0 + A1) / 2 - (A1 - A0) / 2 * math.cos(math.pi * i / 8), ZS + .20 * math.sin(math.pi * i / 8)) for i in range(9)]
for (x, z), (u, v) in zip(arc, arc[1:]): M.poly([(x, Y0, z), (u, Y0, v), (u, Y0, ZH), (x, Y0, ZH)], 'Mur blanc', 'in'); M.poly([(u, Y0, v), (x, Y0, z), (x, Y0 + .62, z), (u, Y0 + .62, v)][::-1], 'Brique brune', 'meuble', False)
M.poly([(A1, Y0 + .62, ZB), (A1, Y0 + .62, ZS + .22), (A0, Y0 + .62, ZS + .22), (A0, Y0 + .62, ZB)][::-1], 'Brique brune', 'meuble', False, two=True); M.poly([(A0, Y0, ZB + .004), (A1, Y0, ZB + .004), (A1, Y0 + .62, ZB + .004), (A0, Y0 + .62, ZB + .004)], 'Brique brune', 'meuble', False)
for x in (A0, A1): M.poly([(x, Y0, ZB), (x, Y0 + .62, ZB), (x, Y0 + .62, ZS + .02), (x, Y0, ZS + .02)], 'Brique brune', 'meuble', False, two=True)
M.box((X0 - .03, Y0 - .03, Z), (X1, Y0, Z + .13), 'Brique brune', 'swet', 'meuble', False); M.box((X0 - .03, Y0, Z), (X0, Y1, Z + .13), 'Brique brune', 'wnt', 'meuble', False)
M.box((A0 - .10, Y0 - .22, ZB - .06), (A1 + .10, Y0, ZB), 'Pierre de taille', layer='meuble', col=False); M.box((X0 - .05, Y0 - .05, ZH - .07), (X1, Y0, ZH + .05), 'Bois sombre', layer='meuble', col=False); M.box((X0 - .05, Y0, ZH - .07), (X0, Y1, ZH + .05), 'Bois sombre', layer='meuble', col=False)
for x, z in ((-1.58, Z + 1.02), (-.55, Z + 1.02)): M.box((x - .08, Y0 - .004, z), (x + .08, Y0 + .02, z + .22), 'Noir', 's', 'meuble', False)        # two niches to dry the mittens
for d in (0, .14, .28): M.bar((-1.28 + d, Y0 + .12, ZB + .05), (-1.2 + d * .8, Y0 + .5, ZB + .12), .038, 'Bois sombre', 'meuble')
M.lamps.append([-1.06, Y0 + .22, ZB + .28]); M.meuble('marmite', -.80, Y0 - .12, 30, z=.36, s=.9, col=False); M.meuble('coussins', X0 + .45, Y0 + .5, 100, z=1.52, s=.8, col=False); M.box((X0 + .02, Y0 + .02, ZH), (X0 + .6, Y1 - .05, ZH + .09), 'Papier damas rouge', layer='meuble', col=False, k=.8)
for i, (dx, dz) in enumerate(((0, 0), (.12, 0), (.24, 0), (.06, .10), (.18, .10), (.12, .20))): M.bar((-1.72 + dz * 0, 1.24 - dx, Z + .055 + dz), (-1.36 - .02 * (i % 3), 1.24 - dx, Z + .055 + dz), .05, 'Bois clair', 'meuble')
# ----- the room: bed, table under the windows, benches, trunk -----
M.meuble('lit_b', -2.62, 1.86, 0, s=(.92, .92, .92)); M.au_mur('malle', 'w', .28, e=.02); M.meuble('tapis_1', -2.0, .1, 90, s=(.6, .62, .8))
M.meuble('table_f', -2.45, -1.0, 0, s=(1.05, .95, .95)); M.au_mur('banc', 's', -2.45, s=(1.05, .8, .9)); M.meuble('chaise_c', -2.75, -.4, 6); M.meuble('chaise_c', -1.62, -1.0, 268); M.meuble('service_the', -2.5, -1.0, 0, z=.76, s=.8, col=False); M.meuble('bougeoir', -2.0, -.88, 0, z=.76, col=False)
M.au_mur('commode_b', 'e', -1.05, s=(.95, .8, .95)); M.au_mur('radio', 'e', -1.05, z=.78, e=.1, s=.9, col=False); M.au_mur('cadre_b', 's', -1.2, z=1.3, s=.8, e=.05); M.au_mur('cadre_a', 'w', .55, z=1.35, s=.8, e=.05); M.au_mur('panier', 's', -.75, e=.08, col=False)
M.lampe('lanterne', -2.0, -.1, long=.32, s=1.35); M.lampe('lanterne', -2.6, .95, long=.12, s=1.2)
# ----- the entrance and the kitchen -----
M.r = cui; M.au_mur('buffet_b', 'n', 1.62, e=.06); M.au_mur('cruche', 'n', 1.62, z=.95, e=.15, col=False); M.au_mur('gaziniere', 'n', 3.42, e=.08); M.au_mur('bouilloire', 'n', 3.42, z=.87, e=.16, col=False); M.meuble('table_d', 2.5, 2.62, 0, s=(.8, .85, .95)); M.meuble('bol', 2.3, 2.62, 0, z=.8, col=False); M.meuble('vivres', 2.68, 2.66, 0, z=.8, s=.9, col=False)
M.au_mur('tabouret_a', 'e', 1.62, e=.1); M.meuble('seau', 3.52, 1.2, 30, col=True)
M.au_mur('portemanteau', 'w', -1.35, z=1.45, s=.75, e=.05); M.meuble('caisse_a', 1.13, -.75, 270, s=.85); M.meuble('lanterne', 1.13, -.62, 0, z=.29, col=False); M.meuble('banc', 1.95, 1.33, 180, s=(.95, .9, 1)); M.meuble('cadre_b', 1.95, 1.09, 180, z=1.35, s=.8); M.meuble('tapis_9', 1.75, 1.95, 90, s=(.42, .42, .8)); M.meuble('tapis_16', .68, -.85, 0, s=(.42, .45, .5))
# ----- the small room -----
lit_garni(M, 3.22, -.92, 180, s=(.92, .92, .95), couverture='Papier fleurs bleu'); M.meuble('chevet_b', 2.48, -1.6, 180, s=.9); M.meuble('lanterne', 2.48, -1.6, 0, z=.56, col=False); M.meuble('tabouret_a', 1.98, -1.62, 0); M.meuble('tapis_13', 2.45, -.55, 0, s=(.3, .4, .8))
M.lampe('lanterne', .68, .9, long=.3, s=1.35); M.lampe('lanterne', 2.7, 1.85, long=.2, s=1.2); M.lampe('lanterne', 2.5, -.7, long=.15, s=1.2)
M.trap.append((X0 - .05, Y0 - .25, X1, Y1, Z))                         # nothing to pick up inside the stove
M.fini()
