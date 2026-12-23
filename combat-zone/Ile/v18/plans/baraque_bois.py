import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
def lit_garni(M, x, y, a, s=(1, 1, 1), couverture='Papier damas rouge', dz=0.):                                 # the iron bed with a mattress, a pillow and a blanket
    M.meuble('lit_fer', x, y, a, s=s, z=dz, col=dz == 0); r = M.r; an = math.radians(a); z = r['z'] + dz
    def bloc(u0, v0, z0, u1, v1, z1, m):
        k = ('meuble', m); n = len(M.L[k]) if k in M.L else 0; M.box((u0, v0, z0), (u1, v1, z1), m, layer='meuble', col=False, k=.9); T = M.L[k][n:]
        P = turn(T[..., :3], an) + np.array([x, y, 0.]); N = turn(T[..., 3:6], an); M.L[k][n:] = np.concatenate([P, N, T[..., 6:]], 2)
    w, l, h = .40 * s[0], .90 * s[1], .44 * s[2]; bloc(-w, -l, z + h, w, l, z + h + .13, 'Rideau lin'); bloc(-w * .72, l - .40, z + h + .13, w * .72, l - .06, z + h + .23, 'Rideau lin'); bloc(-w - .02, -l + .02, z + h - .08, w + .02, l - .55, z + h + .16, couverture)
M = Maison('baraque_bois')
Z = .48
r = M.piece(-2.66, -2.0, 2.5, 3.2, z=Z, h=2.62, mur='Planches de mur', sol='Plancher brut', plafond='Plafond bois', plinthe='', nom='baraque')
M.porte('s', -1.46, .94, 1.98, z=Z, style='sienne', cadre='Bois sombre')
M.ote((.79, 2.9, .44), (1.80, 4.2, 2.50)); M.porte('n', 1.297, .95, 2.0, z=Z, style='planches', bois='Planches', cadre='Bois sombre')
M.fenetre('n', -1.85, -1.09, 1.22, 2.65, cadre='Bois sombre', croisillons=1)
M.poutres(r, 4, sens='x', s=.12)
# ----- two bunk beds and a crate between them, under the window -----
for x, t in ((-2.16, 'Peinture verte'), (-.53, 'Peinture verte')):
    lit_garni(M, x, 2.17, 0, s=(.95, .98, .82), couverture=t); lit_garni(M, x, 2.17, 0, s=(.95, .98, .82), couverture=t, dz=1.12)
    for u in (-.43, .43):
        for v in (-.96, .96): M.bar((x + u, 2.17 + v, Z), (x + u, 2.17 + v, Z + 1.75), .022, 'Fer', 'meuble')
M.meuble('caisse_b', -1.35, 2.9, 0, s=(.55, .9, 1)); M.meuble('lanterne', -1.42, 2.9, 0, z=.46, col=False); M.meuble('livres_a', -1.22, 2.92, 5, z=.46, s=.42, col=False); M.meuble('malle', -2.2, .85, 4, s=.85); M.meuble('tapis_11', -1.35, 1.75, 0, s=(.28, .45, .7))
# ----- the stove under its pipe, the wood -----
M.meuble('poele', 2.14, .27, 0); M.bar((2.2, .27, Z + .84), (2.2, .27, Z + 2.62), .065, 'Metal rouille', 'meuble'); M.box((1.76, -.12, Z), (2.5, .66, Z + .035), 'Brique brune', 'snwet', 'meuble', False); M.meuble('bouilloire', 2.05, .22, 200, z=.86, s=.9, col=False)
for i, (dx, dz) in enumerate(((0, 0), (.13, 0), (.26, 0), (.39, 0), (.065, .11), (.195, .11), (.325, .11), (.13, .22), (.26, .22))): M.bar((2.46, -.75 + dx * 1.2, Z + .06 + dz), (1.98 - .03 * (i % 3), -.74 + dx * 1.2, Z + .06 + dz), .055, 'Bois clair', 'meuble')
M.extra.append(fan([np.array([*p, 0, 0, 1, 0, 0]) for p in ((1.98, -.82, Z + .36), (2.5, -.82, Z + .36), (2.5, -.2, Z + .36), (1.98, -.2, Z + .36))])); M.extra.append(fan([np.array([*p, 0, 0, 1, 0, 0]) for p in ((1.98, -.2, Z), (1.98, -.82, Z), (1.98, -.82, Z + .36), (1.98, -.2, Z + .36))][::-1]))
# ----- the radio, the table, the reserves -----
M.au_mur('bureau', 's', 1.35, s=(.8, .8, 1)); M.au_mur('poste_radio', 's', 1.1, z=.79, e=.14, col=False); M.au_mur('lampe_tuyau', 's', 1.85, z=.79, e=.2, col=False); M.meuble('chaise_ecole', 1.3, -.95, 12)
M.meuble('table_f', -.35, -.5, 90, s=(1, .95, .95)); M.meuble('conserves', -.3, -.75, 30, z=.76, col=False); M.meuble('bol', -.42, -.25, 0, z=.76, s=.8, col=False); M.meuble('bougeoir', -.25, -.4, 0, z=.76, col=False); M.meuble('tabouret_a', .3, -.35, 0); M.meuble('tabouret_b', -1.02, -.5, 20)
M.au_mur('rack', 'w', -.25); M.au_mur('vivres', 'w', -.35, z=1.42, e=.2, col=False); M.au_mur('boite_outils', 'w', -.3, z=.92, e=.12, col=False); M.au_mur('bidon', 'w', -.05, z=.44, e=.12, col=False); M.au_mur('bidon', 'w', -.42, z=.44, e=.1, col=False); M.au_mur('casier_b', 'w', -.25, z=1.9, e=.08, col=False)
M.meuble('caisse_mil', 2.08, 1.62, 90, s=(.8, .8, .95)); M.meuble('caisse_a', 2.2, 1.3, 85, z=.31, s=.8, col=False); M.meuble('tonneau', 2.16, 2.82, 0, s=.8); M.au_mur('portemanteau', 's', -.25, z=1.55, s=.85); M.au_mur('seau', 's', .15, e=.08, s=.9); M.au_mur('flechettes', 'e', -1.2, z=1.55); M.au_mur('horloge_mur', 'e', 1.75, z=1.75, s=.9)
M.lampe('lampe_cage', -.35, -.45, long=.1, s=.9); M.lampe('lampe_indus', .75, 1.6, s=.7)
M.fini()
