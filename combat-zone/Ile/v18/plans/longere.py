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
        n = len(M.extra); K = {k: len(T) for k, T in M.L.items() if k == ('meuble', m)}; M.box((u0, v0, z0), (u1, v1, z1), m, layer='meuble', col=False, k=.9); T = M.L[('meuble', m)][K.get(('meuble', m), 0):]
        P = turn(T[..., :3], an) + np.array([x, y, 0.]); N = turn(T[..., 3:6], an); M.L[('meuble', m)][K.get(('meuble', m), 0):] = np.concatenate([P, N, T[..., 6:]], 2)
    w, l, h = .40 * s[0], .90 * s[1], .44 * s[2]; bloc(-w, -l, z + h, w, l, z + h + .13, 'Rideau lin'); bloc(-w * .72, l - .40, z + h + .13, w * .72, l - .06, z + h + .23, 'Rideau lin'); bloc(-w - .02, -l + .02, z + h - .08, w + .02, l - .55, z + h + .16, couverture)
M = Maison('longere')
Z, G = .76, 4.15                                                  # ground floor, attic
YR, ZR, P, E = 1.85, 8.32, .984, .17                              # ridge of the roof, its slope, how far below it the boards are
zi = lambda y: ZR - E - abs(y - YR) * P
T = M.trou_escalier(-2.15, -.5, 'n', G - Z, 1., 4.05)
por = M.piece(-6.8, -5.2, -2.06, -1.8, z=Z, h=2.98, mur='Planches blanches', sol='Carreaux uses', plafond='Plafond bois', nom='véranda')
sej = M.piece(-6.8, -1.55, -1.6, 5.2, z=Z, h=3.27, mur='Papier raye vert', sol='Vieux plancher', plafond='Plafond bois', plinthe='Bois sombre', tremie_h=T, nom='salle')
cui = M.piece(-1.48, -1.55, 2.1, 5.2, z=Z, h=3.27, mur='Mur blanc', sol='Tomettes', nom='cuisine')
ch = M.piece(2.22, 1.07, 6.38, 5.2, z=Z, h=3.27, mur='Papier fleurs', sol='Parquet clair', nom='chambre')
sdb = M.piece(2.22, -1.55, 6.38, .95, z=Z, h=3.27, mur='Mur bleu', sol='Carreaux', nom='salle de bain')
gre = M.piece(-6.8, -1., 4.1, 4.7, z=G, h=2.7, mur='Planches de mur', sol='Plancher brut', plafond='', sans='snew', vide=False, plinthe='', tremie=T, nom='grenier')
# doors
M.porte('e', -3.455, 1.42, 2.93, z=Z, style='sienne', cadre='Bois peint', marches=Z)
M.porte('n', -.75, 1.0, 2.2, z=Z, style='panneaux', bois='Peinture verte', cadre='Bois peint', marches=Z)
# windows
for a, b in ((-1.03, -.145), (.5, 1.38)): M.fenetre('s', a, b, 2.02, 3.83)
for a, b in ((2.93, 3.81), (4.46, 5.34)): M.fenetre('s', a, b, 2.02, 3.83)
for a, b in ((-3.2, -2.32), (.48, 1.33)): M.fenetre('n', a, b, 2.02, 3.83)
M.fenetre('n', 3.78, 4.63, 2.02, 3.83, rideaux=True)
M.fenetre('e', -.65, .21, 2.02, 3.83); M.fenetre('e', 1.43, 2.29, 2.02, 3.83, rideaux=True); M.fenetre('e', 3.46, 4.32, 2.02, 3.83, rideaux=True)
for a, b in ((-.65, .21), (1.43, 2.3), (3.46, 4.32)): M.fenetre('w', a, b, 2.02, 3.83, rideaux=.9)
M.fenetre('e', -5.1, -4.42, 1.98, 3.66); M.fenetre('e', -2.58, -1.95, 1.98, 3.66)
# between the rooms
M.ote((-3.75, -1.84, .7), (-2.7, -1.5, Z + 2.25)); M.passage('x', -1.8, -1.55, -3.75, -2.7, z=Z, h=2.25, bois='Bois peint')
M.passage('y', -1.6, -1.48, 3.75, 4.85, z=Z, h=2.2); M.passage('y', 2.1, 2.22, 1.25, 2.2, z=Z); M.passage('y', 2.1, 2.22, -.35, .6, z=Z)
# ----- the attic: boards under the roof, two gables -----
def face(pts, vers, m, layer='in', **k):
    q = [np.array(p, float) for p in pts]; n = np.cross(q[1] - q[0], q[2] - q[0]); M.poly(q if n @ np.array(vers, float) > 0 else q[::-1], m, layer, **k)
x0, x1, y0, y1 = -6.8, 4.1, -1., 4.7; zk, zt = zi(y0), zi(YR)
for y, s in ((y0, 1), (y1, -1)):
    face([(x0, y, G), (x1, y, G), (x1, y, zk), (x0, y, zk)], (0, s, 0), 'Planches de mur')
    for k in range(2): a, b = y + (YR - y) * k / 2, y + (YR - y) * (k + 1) / 2; face([(x0, a, zi(a)), (x1, a, zi(a)), (x1, b, zi(b)), (x0, b, zi(b))], (0, s, -1), 'Planches de mur')
FA, FB, FL, FH = 1.4, 2.3, 5.35, 6.75                             # the little window of the west gable
def pignon(x, s, trou):
    Y = sorted(set([y0 + (y1 - y0) * i / 12 for i in range(13)] + [YR] + ([FA, FB] if trou else [])))
    for a, b in zip(Y, Y[1:]):
        if trou and FA - .01 <= a and b <= FB + .01: face([(x, a, G), (x, b, G), (x, b, FL), (x, a, FL)], (s, 0, 0), 'Planches de mur'); face([(x, a, FH), (x, b, FH), (x, b, zi(b)), (x, a, zi(a))], (s, 0, 0), 'Planches de mur')
        else: face([(x, a, G), (x, b, G), (x, b, zi(b)), (x, a, zi(a))], (s, 0, 0), 'Planches de mur')
M.fenetre('w', FA, FB, FL, FH, cadre='Bois peint', croisillons=1)
pignon(x0, 1, True); pignon(x1, -1, False)
for i in range(9):                                                # rafters and tie beams
    x = x0 + .12 + (x1 - x0 - .24) * i / 8
    for y in (y0, y1): M.bar((x, y, zk - .05), (x, YR, zt - .05), .055, 'Bois sombre', 'meuble')
    if i % 2 == 0: M.box((x - .06, .32, 6.72), (x + .06, 3.38, 6.87), 'Bois sombre', layer='meuble', col=False)
M.bar((x0, YR, zt - .1), (x1, YR, zt - .1), .09, 'Bois sombre', 'meuble')
# ----- the chimney of the roof goes down through the attic; downstairs the hood of the fire reaches the ceiling -----
M.box((-5.87, 2.25, G), (-5.11, 2.86, 7.6), 'Brique brune', 'snwe', 'meuble'); M.box((-5.93, 2.19, G), (-5.05, 2.92, G + .14), 'Brique brune', 'snwet', 'meuble', False); M.trap.append((-5.9, 2.2, -5.1, 2.9, G))
M.box((-5.42, 4.60, Z + 2.52), (-4.76, 5.2, Z + 3.27), 'Mur de pierre', 'swe', 'meuble', False)
# ----- the veranda: boots, coats, tools, reserves -----
M.r = por; M.au_mur('banc', 'n', -5.0); M.au_mur('portemanteau', 'n', -5.0, z=1.6); M.au_mur('rack', 'w', -4.55); M.au_mur('vivres', 'w', -4.55, z=1.42, e=.22, col=False); M.au_mur('conserves', 'w', -4.3, z=.92, e=.2, col=False); M.au_mur('casier_b', 'w', -4.55, z=.44, e=.1, col=False)
M.au_mur('rayon_b', 'w', -3.4); M.au_mur('boite_outils', 'w', -3.4, z=1.14, e=.1, col=False); M.au_mur('bidon', 'w', -3.4, z=.14, e=.08, col=False)
M.meuble('tonneau', -5.6, -4.75, 20); M.meuble('seau', -4.85, -4.9, 40); M.au_mur('table_g', 's', -3.9); M.au_mur('vase_a', 's', -3.7, z=.53, e=.1, col=False); M.au_mur('conserves', 's', -4.1, z=.53, e=.18, col=False); M.meuble('tapis_16', -3.1, -3.4, 0, s=(.55, .6, .5)); M.au_mur('bac_fleurs', 'w', -2.45, e=.05, s=.85); M.au_mur('caisse_b', 's', -2.78, e=.05, s=.9); M.au_mur('lanterne', 's', -2.95, z=.42, e=.2, col=False); M.au_mur('horloge_mur', 's', -3.9, z=1.85); M.au_mur('chaise_c', 'n', -6.35, e=.06); M.lampe('plafonnier', -4.2, -3.5)
# ----- the big room -----
M.r = sej; M.escalier(-2.15, -.5, 'n', Z, G - Z, 1., 4.05, rampe='g')
M.au_mur('cheminee_c', 'n', -5.1); M.meuble('tapis_3', -5.1, 2.9, 0, s=.85); M.meuble('canape_c', -5.1, 1.75, 180, s=.88); M.meuble('table_basse_b', -5.3, 2.95, 0); M.meuble('bol', -5.5, 2.95, 30, z=.39, col=False); M.meuble('bascule', -3.5, 3.6, 250)
M.au_mur('gueridon', 'w', 2.85); M.au_mur('radio', 'w', 2.85, z=.56, e=.1, col=False)
M.meuble('table_e', -5.0, -.05, 0); M.meuble('cruche', -4.8, .05, 40, z=.77, col=False); M.meuble('bol', -5.4, -.1, 10, z=.77, col=False); M.meuble('bougeoir', -5.05, .1, 0, z=.77, col=False)
for x, y, a in ((-5.45, .62, 0), (-4.55, .6, 8), (-5.5, -.72, 180), (-4.5, -.74, 172)): M.meuble('chaise_c', x, y, a)
M.au_mur('buffet_a', 's', -6.1); M.au_mur('vase_a', 's', -6.35, z=1.18, e=.15, col=False); M.au_mur('livres_a', 's', -5.9, z=1.18, e=.12, col=False); M.au_mur('horloge', 's', -4.35); M.au_mur('cadre_b', 'w', .82, z=1.45); M.au_mur('cadre_a', 'n', -3.7, z=1.55, s=.9)
M.meuble('tonneau', -2.1, 2.9, 0, s=.95); M.meuble('caisse_b', -2.1, 1.95, 90); M.lampe('lustre_c', -4.9, .0, long=.45); M.lampe('lustre_c', -4.6, 3.1, long=.15)
# ----- the kitchen -----
M.r = cui; M.au_mur('cuisine_evier', 's', .2); M.au_mur('marmite', 's', -.55, z=.9, e=.25, col=False); M.au_mur('vivres', 's', 1.0, z=.9, e=.1, col=False)
M.au_mur('cuisine_plan', 'w', .55); M.au_mur('bouilloire', 'w', .25, z=.9, e=.25, col=False); M.au_mur('bol', 'w', 1.0, z=.9, e=.18, col=False); M.au_mur('gaziniere', 'w', 1.72, e=.06); M.au_mur('poele_cuivre', 'w', 1.72, z=.87, e=.1, col=False); M.au_mur('frigo_b', 'w', 2.45); M.au_mur('etagere_c', 'w', 3.2, col=True)
M.meuble('table_a', .28, 2.3, 90); M.meuble('service_the', .28, 2.1, 90, z=.75, col=False); M.meuble('bol', .33, 2.9, 0, z=.75, col=False)
for x, y, a in ((.95, 1.8, 270), (.97, 2.75, 266), (.28, 3.42, 0), (.26, 1.16, 180)): M.meuble('chaise_b', x, y, a)
M.au_mur('buffet_b', 'n', 1.70); M.au_mur('cruche', 'n', 1.70, z=.95, e=.15, col=False); M.au_mur('tabouret_a', 'n', .88, e=.06, s=.9); M.au_mur('cadre_a', 'e', 3.2, z=1.5); M.au_mur('horloge_mur', 'e', .95, z=2.2); M.lampe('lampe_indus', .4, 2.3)
# ----- the bedroom -----
M.r = ch; M.meuble('tapis_4', 4.4, 3.3, 90, s=.9); M.au_mur('lit_b', 's', 4.78); M.au_mur('chevet_b', 's', 3.70, s=(.9, .9, 1)); M.au_mur('chevet_b', 's', 5.86, s=(.9, .9, 1)); M.au_mur('reveil', 's', 5.82, z=.62, e=.15, col=False); M.au_mur('lanterne', 's', 3.70, z=.62, e=.15, col=False); M.au_mur('armoire_a', 'w', 3.55); M.au_mur('commode_b', 'n', 4.2); M.au_mur('vase_b', 'n', 4.62, z=.82, e=.22, col=False); M.au_mur('cadre_a', 's', 4.78, z=1.75); M.au_mur('malle', 'n', 5.75); M.au_mur('miroir', 'e', 2.88, z=1.2); M.au_mur('chaise_b', 'e', 2.9, e=.05); M.lampe('lustre_c', 4.3, 3.3, long=.25)
# ----- the bathroom -----
M.r = sdb; M.au_mur('baignoire', 's', 4.4, e=.06); M.au_mur('toilettes', 'e', .5); M.au_mur('lavabo', 'n', 4.7, z=.24); M.au_mur('lave_linge', 's', 2.65); M.au_mur('etagere_c', 'n', 3.7); M.meuble('tapis_8', 4.1, -.05, 90, s=.5); M.au_mur('tabouret_b', 's', 5.75, e=.1); M.lampe('plafonnier', 4.2, -.3)
# ----- the attic: a bed for the children under the window, and all that was put away -----
M.r = gre; M.garde_corps((T[0], T[1], G), (T[0], T[3], G), .95); M.garde_corps((T[2], T[1], G), (T[2], T[3], G), .95); M.garde_corps((T[0], T[1], G), (T[2], T[1], G), .95)
M.meuble('tapis_2', -4.9, 1.15, 90, s=.80); M.meuble('lit_c', -5.35, -.17, 90, s=.92); M.meuble('divan', -5.55, 4.22, 0); M.meuble('chevet_b', -6.5, 1.0, 90); M.lampe('lanterne', -6.5, 1.0, z=.62); M.meuble('malle', -3.9, 4.35, 0); M.meuble('coussins', -4.9, 1.2, 60, col=False); M.meuble('table_g', -6.5, 2.9, 90); M.meuble('livres_a', -6.5, 2.9, 90, z=.53, s=.8, col=False)
M.meuble('biblio_a', 3.75, .6, 270, s=.9); M.meuble('livres_a', 3.72, .4, 270, z=.61, col=False); M.meuble('livres_a', 3.72, .75, 270, z=1.15, s=.9, col=False); M.meuble('commode_a', 3.75, 2.6, 270); M.meuble('buste', 3.75, 2.45, 290, z=1.21, col=False); M.meuble('bascule', 1.9, .9, 60); M.meuble('horloge', 3.8, 3.6, 262, s=.8)
for x, y, a, n in ((2.6, 4.3, 5, 'carton'), (2.15, 4.35, 80, 'carton'), (1.2, 4.3, 0, 'caisse_a'), (.1, 4.35, 0, 'valise'), (-.75, -.6, 176, 'caisse_b'), (.6, -.62, 180, 'caisse_a'), (1.7, -.55, 30, 'carton')): M.meuble(n, x, y, a)
M.meuble('carton', 2.35, 4.32, 40, z=.34, col=False); M.meuble('tonneau', 2.7, -.45, 0, s=.85); M.meuble('tapis_13', .9, 2., 90, s=.8); M.meuble('fauteuil_a', .4, 2.9, 200); M.lampe('lampadaire', 1.2, 3.35, z=0)
M.lampe('lampe_indus', 1.4, YR); M.lampe('lampe_indus', -4.75, YR)
# no chest and no weapon under the stairs (M.trap: places the game leaves empty)
M.trap.append((-2.69, -.8, -1.6, 2.2, Z))
M.fini()
