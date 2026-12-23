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
M = Maison('maison_russe')
Z, H = .51, 2.95
ent = M.piece(2.12, -1.33, 3.93, 1.63, z=Z, h=H, mur='Planches de mur', sol='Plancher brut', plafond='Plafond bois', plinthe='Bois sombre', nom='entrée')
cel = M.piece(2.12, 1.87, 3.93, 3.59, z=Z, h=H, mur='Planches de mur', sol='Plancher brut', plafond='Plafond bois', plinthe='Bois sombre', nom='cellier')
cui = M.piece(-.93, 1.07, 1.88, 3.59, z=Z, h=H, mur='Planches blanches', sol='Carreaux uses', plafond='Planches blanches', nom='cuisine')
sal = M.piece(-.93, -3.63, 1.88, .83, z=Z, h=H, mur='Papier fleurs', sol='Vieux plancher', plafond='Planches blanches', nom='salle')
ch2 = M.piece(-3.93, -1.48, -1.17, 3.59, z=Z, h=H, mur='Papier damas brun', sol='Vieux plancher', plafond='Planches blanches', nom='grande chambre')
ch1 = M.piece(-3.93, -3.63, -1.17, -1.72, z=Z, h=H, mur='Papier fleurs bleu', sol='Vieux plancher', plafond='Planches blanches', nom='petite chambre')
M.porte('s', 3.066, .98, 2.56, z=Z, style='planches', bois='Peinture verte', cadre='Bois sombre', marches=Z, seuil='Plancher brut')
M.porte('n', 2.78, .9, 2.1, z=Z, style='planches', bois='Peinture verte', cadre='Bois sombre', marches=Z, seuil='Plancher brut')
for s in 'sn':
    M.fenetre(s, -3.08, -1.83, 1.48, 3.03, cadre='Bois sombre', croisillons=1, rideaux=.85); M.fenetre(s, .02, 1.29, 1.48, 3.03, cadre='Bois sombre', croisillons=1, rideaux=.85 if s == 's' else None)
M.fenetre('w', 1.89, 3.1, 1.48, 3.03, cadre='Bois sombre', croisillons=1); M.fenetre('w', -.73, .47, 1.48, 3.03, cadre='Bois sombre', croisillons=1, rideaux=.85); M.fenetre('w', -3.24, -2.06, 1.48, 3.03, cadre='Bois sombre', croisillons=1)
M.fenetre('e', -.69, 1.35, 1.71, 3.04, cadre='Bois sombre', croisillons=1, vantaux=3)
def passe(ax, c0, c1, a, b, h=2.1):
    lo, hi = ((a - .08, c0 - .02, Z), (b + .08, c1 + .02, Z + h + .08)) if ax == 'x' else ((c0 - .02, a - .08, Z), (c1 + .02, b + .08, Z + h + .08)); M.ote(lo, hi); M.passage(ax, c0, c1, a, b, z=Z, h=h, bois='Bois sombre')
passe('y', 1.88, 2.12, -.3, .65); passe('x', 1.63, 1.87, 2.5, 3.4); passe('y', 1.88, 2.12, 1.98, 2.85); passe('x', .83, 1.07, .35, 1.3); passe('y', -1.17, -.93, -1.2, -.32); passe('x', -1.72, -1.48, -2.65, -1.72)
# ----- the porch: boots off, coats, firewood -----
M.r = ent; M.au_mur('banc', 'e', .6, e=.05); M.au_mur('seau', 'e', -.35, e=.05); M.meuble('tapis_16', 2.9, .35, 0, s=(.42, .5, .5)); M.au_mur('caisse_a', 'w', 1.2, e=.04); M.au_mur('lanterne', 'w', 1.05, z=.34, e=.12, col=False); M.au_mur('portemanteau', 'w', 1.2, z=1.55, s=.8); M.lampe('lampe_indus', 3.0, .3, s=.7)
# ----- the pantry -----
M.r = cel; M.au_mur('rayon_b', 'e', 2.4); M.au_mur('vivres', 'e', 2.4, z=1.14, e=.18, col=False); M.au_mur('conserves', 'e', 2.3, z=.64, e=.18, col=False); M.au_mur('casier_b', 'e', 2.4, z=1.66, e=.06, col=False); M.au_mur('bidon', 'e', 2.4, z=.14, e=.08, col=False); M.au_mur('tonneau', 'e', 3.15, e=.02, s=.74); M.lampe('plafonnier', 3.0, 2.7, s=.7)
# ----- the kitchen -----
M.r = cui; M.au_mur('cuisine_evier', 'n', .7); M.au_mur('marmite', 'n', 0., z=.9, e=.25, col=False); M.au_mur('bouilloire', 'n', 1.45, z=.9, e=.22, col=False); M.au_mur('gaziniere', 'w', 1.55, e=.06); M.au_mur('poele_cuivre', 'w', 1.55, z=.87, e=.12, col=False); M.au_mur('buffet_b', 'w', 2.3); M.au_mur('cruche', 'w', 2.3, z=.95, e=.14, col=False)
M.au_mur('table_g', 'e', 1.5, s=.95); M.au_mur('panier', 'e', 1.5, z=.5, e=.06, col=False); M.au_mur('tabouret_a', 'w', 3.2, e=.1); M.au_mur('horloge_mur', 's', -.3, z=2.); M.lampe('lampe_indus', .55, 2.1, s=.8)
# ----- the living room: stove, round table, sofa bed -----
M.r = sal; M.meuble('poele_masse', -.42, .2, 0, s=.78); M.bar((-.342, .574, Z + 1.8), (-.342, .574, Z + H), .075, 'Fer', 'meuble')
M.au_mur('divan', 'w', -2.25, s=.95); M.meuble('coussins', -.5, -2.6, 80, z=.42, s=.7, col=False); M.meuble('table_b', .6, -2.4, 0, s=.95); M.meuble('service_the', .6, -2.4, 60, z=.75, s=.75, col=False); M.meuble('chaise_c', .66, -1.62, 4); M.meuble('chaise_c', 1.4, -2.45, 270); M.meuble('chaise_c', .64, -3.2, 180)
M.au_mur('buffet_c', 'e', -1.15); M.meuble('tapis_1', .35, -1.35, 0, s=(.62, .62, 1)); M.au_mur('gueridon', 's', -.6, s=(1, .8, 1)); M.au_mur('tele_b', 's', -.6, z=.56, e=.02, s=.9, col=False); M.au_mur('cadre_b', 'w', -2.25, z=1.55); M.au_mur('cadre_a', 'e', -2.7, z=1.5); M.au_mur('pendule', 'e', -1.15, z=2.05, e=.2, col=False); M.lampe('lustre_c', .45, -2.0)
# ----- the big bedroom -----
M.r = ch2; M.au_mur('lit_gothique', 'n', -2.45, e=.06); M.au_mur('chevet_a', 'n', -3.55, s=.95); M.au_mur('bougeoir', 'n', -3.55, z=.67, e=.15, col=False); M.au_mur('chevet_a', 'n', -1.42, s=.85); M.au_mur('reveil', 'n', -1.42, z=.6, e=.15, col=False)
M.au_mur('armoire_a', 'e', .62); M.au_mur('commode_a', 'w', 1.15); M.au_mur('miroir', 'w', 1.15, z=1.35); M.au_mur('vase_a', 'w', .85, z=1.22, e=.18, col=False); M.meuble('tapis_3', -2.6, .35, 0, s=(.62, .62, 1)); M.au_mur('bascule', 'w', -.75, e=.12, tourne=-25); M.au_mur('cadre_a', 'e', 2.1, z=1.5); M.lampe('lustre_c', -2.7, .8)
# ----- the small bedroom -----
M.r = ch1; lit_garni(M, -3.44, -2.68, 0, s=(.95, .92, .95), couverture='Papier raye vert'); M.au_mur('pupitre', 's', -1.75); M.meuble('chaise_ecole', -1.74, -2.80, 172); M.au_mur('livres_a', 's', -1.7, z=.89, e=.12, s=.7, col=False); M.au_mur('chevet_b', 's', -2.68, s=.85); M.au_mur('lampe_tuyau', 's', -2.68, z=.53, e=.1, col=False); M.meuble('tapis_5', -2.35, -2.6, 90, s=(.42, .45, 1)); M.au_mur('cadre_a', 'e', -2.7, z=1.4, s=.8); M.lampe('plafonnier', -2.3, -2.6, s=.7)
M.fini()
