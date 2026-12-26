import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
def marches(self, side, x, w, c, z, bas, m="Pierre de taille", pas=.17, giron=.30):          # full steps (those of the tool are thin slabs)
    n = max(1, math.ceil((z - bas) / pas - .01)); h = (z - bas) / n; f = self.local(side, c)
    for i in range(n): self.box(f(x - w / 2, -.35 - (i + 1) * giron, bas - .4), f(x + w / 2, -.35 - i * giron if i else 0, z - i * h - (0 if i else .01)), m, "snwet")
    q = [f(x - w / 2, -.35 - n * giron - .12, bas), f(x + w / 2, -.35 - n * giron - .12, bas), f(x + w / 2, -.34, z), f(x - w / 2, -.34, z)]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[2] > 0 else q[::-1]; self.poly(q, m, "", True)
Maison.marches = marches
M = Maison('maison_bardage')
Z, H = .51, 2.95
gr = M.piece(-3.93, -3.63, 1.88, .62, z=Z, h=H, mur='Lambris', sol='Parquet use', plafond='Plafond bois', plinthe='Bois sombre', nom='grande pièce')
ch = M.piece(-3.93, .74, -.3, 3.59, z=Z, h=H, mur='Papier raye creme', sol='Parquet use', plafond='Planches blanches', nom='chambre')
sdb = M.piece(-.18, .74, 1.88, 3.59, z=Z, h=H, mur='Planches blanches', sol='Carreaux', plafond='Planches blanches', nom='salle de bain')
at = M.piece(2.0, -1.33, 3.93, 3.59, z=Z, h=H, mur='Planches de mur', sol='Beton', plafond='Plafond bois', plinthe='', nom='atelier')
D = ('near', 'maison_bardage Door1'); T = M.L[D]; c = T[..., :3].mean(1); M.L[D] = T[~((np.ptp(T[..., :3], 1).max(1) < .15) & (c[:, 0] < 2.66) & (c[:, 2] > 1.6) & (c[:, 2] < 1.9))]       # its old knob was on the side of the hinges
M.porte('s', 3.097, 1.236, 2.55, z=Z, style='sienne', cadre='Bois sombre')
M.porte('n', 3.2, .95, 2.15, z=Z, style='planches', bois='Planches de mur', cadre='Bois sombre', marches=Z, seuil='Plancher brut')
for s in 'sn':
    M.fenetre(s, -3.04, -1.88, 1.54, 3.0, cadre='Bois clair', croisillons=1, rideaux=.85); M.fenetre(s, .05, 1.22, 1.54, 3.0, cadre='Bois clair', croisillons=1, rideaux=.85 if s == 's' else None)
M.fenetre('w', 1.86, 3.03, 1.54, 3.0, cadre='Bois clair', croisillons=1, rideaux=.85); M.fenetre('w', -.77, .43, 1.54, 3.0, cadre='Bois clair', croisillons=1); M.fenetre('w', -3.25, -2.07, 1.54, 3.0, cadre='Bois clair', croisillons=1, rideaux=.85)
M.fenetre('e', -.67, 1.37, 1.72, 3.05, cadre='Bois clair', croisillons=1, vantaux=3)
def rampe(x0, y0, z0, x1, y1, z1, a, b, sens):
    """An unseen slope over the steps the model has, so that one goes up without a jolt: from (z0) to (z1) along sens ('x' or 'y'), between a and b on the other axis."""
    q = [(x0, a, z0), (x1, a, z1), (x1, b, z1), (x0, b, z0)] if sens == 'x' else [(a, y0, z0), (a, y1, z1), (b, y1, z1), (b, y0, z0)]; n = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); M.poly(q if n[2] > 0 else q[::-1], 'Bois sombre', '', True)
K = ('near', 'Pierre de mur'); BL, BH = (2.215, -3.8, .03), (4.3, -1.66, .8); E = [clip(T, BL, BH)[1] for (l, m), T in M.L.items() if l == 'near' and m != 'Pierre de mur']; M.L[K] = clip(M.L[K], BL, BH)[0]; M.col = clip(M.col, BL, BH)[0]; M.extra += [T for T in E if len(T)]      # stone posts of the foundation stood in front of the steps
for a, b, c, d in ((2.23, -2.95, 3.98, -1.66), (2.23, -3.68, 2.48, -2.95), (2.48, -3.43, 2.73, -2.95)): M.poly([(a, b, .03), (c, b, .03), (c, d, .03), (a, d, .03)], 'Pierre de mur')
rampe(0, -3.02, .03, 0, -2.27, .455, 2.3, 3.7, 'y'); rampe(0, -1.95, .455, 0, -1.48, .52, 2.48, 3.71, 'y')
def passe(ax, c0, c1, a, b, h=2.1):
    lo, hi = ((a - .08, c0 - .02, Z), (b + .08, c1 + .02, Z + h + .08)) if ax == 'x' else ((c0 - .02, a - .08, Z), (c1 + .02, b + .08, Z + h + .08)); M.ote(lo, hi); M.passage(ax, c0, c1, a, b, z=Z, h=h, bois='Bois clair')
M.ote((1.6, -1.2, .5), (2.35, .85, 3.4)); passe('y', 1.88, 2.0, -.4, .55); passe('x', .62, .74, -1.45, -.52); passe('x', .62, .74, .35, 1.25)
M.poutres(gr, 4, sens='y'); M.poutres(at, 4, sens='x', s=.12)
# ----- the big room: kitchen along the wall, table under the windows, fire and sofa -----
M.r = gr; M.au_mur('frigo_b', 'n', -3.53); M.au_mur('cuisine_blanche', 'n', -2.35); M.au_mur('bouilloire', 'n', -1.85, z=.87, e=.2, col=False); M.au_mur('vivres', 'n', -2.75, z=.87, e=.06, s=.9, col=False)
M.meuble('table_e', -2.6, -2.25, 0); M.meuble('panier', -2.9, -2.2, 15, z=.77, col=False); M.meuble('bol', -2.2, -2.35, 0, z=.77, col=False); M.meuble('lanterne', -2.5, -2.15, 0, z=.77, col=False)
for x, y, a in ((-3.1, -1.6, 0), (-2.1, -1.58, 6)): M.meuble('chaise_b', x, y, a)
M.meuble('banc', -2.6, -2.98, 180)
M.au_mur('cheminee_a', 'e', -2.2); M.au_mur('pendule', 'e', -2.2, z=1.24, e=.12, col=False); M.au_mur('bougeoir', 'e', -2.8, z=1.24, e=.15, col=False); M.au_mur('cadre_a', 'e', -2.2, z=1.6)
M.meuble('tapis_0', .5, -2.2, 0, s=(.68, .68, 1)); M.meuble('canape_b', -.6, -2.2, 90); M.meuble('coussins', -.62, -2.75, 100, z=.4, s=.7, col=False); M.meuble('table_basse_b', .5, -2.2, 90, s=.95); M.meuble('livres_a', .5, -2.3, 100, z=.37, s=.5, col=False); M.lampe('lampadaire', -.55, -3.3, z=0, s=.95)
M.au_mur('table_g', 'w', -.62, s=.95); M.au_mur('radio', 'w', -.62, z=.5, e=.05, col=False); M.au_mur('cadre_b', 'n', -.1, z=1.5, s=.85); M.au_mur('flechettes', 'e', -.85, z=1.55); M.au_mur('chaise_b', 'n', -.1, e=.06); M.au_mur('caisse_a', 'e', -1.05, e=.04, s=.8)
M.lampe('lustre_c', -2.6, -1.95, long=.1); M.lampe('plafonnier', .5, -1.6, s=.8)
# ----- the bedroom -----
M.r = ch; M.au_mur('lit_a', 'w', 2.66, e=.06); M.au_mur('chevet_b', 'w', 1.45, s=.95); M.au_mur('reveil', 'w', 1.45, z=.59, e=.18, col=False); M.au_mur('commode_a', 's', -2.35); M.au_mur('vase_b', 's', -2.7, z=1.21, e=.2, col=False); M.au_mur('miroir', 's', -2.35, z=1.35); M.au_mur('commode_c', 'n', -.93); M.au_mur('livres_a', 'n', -1.05, z=1.44, e=.1, s=.8, col=False); M.au_mur('panier', 'n', -.75, z=1.12, e=.08, s=.9, col=False); M.au_mur('cadre_b', 'e', 2.0, z=1.45, s=.9); M.au_mur('chaise_b', 'e', 1.75, e=.05); M.meuble('tapis_12', -1.55, 1.95, 0, s=(.5, .5, 1)); M.au_mur('tabouret_a', 's', -3.55, e=.06); M.lampe('plafonnier', -1.9, 1.95, s=.8)
# ----- the bathroom -----
M.r = sdb; M.au_mur('baignoire', 'e', 2.65, e=.06); M.au_mur('toilettes', 'n', .3); M.au_mur('lavabo', 'w', 1.75, z=.24); M.au_mur('lave_linge', 'w', 2.62, s=.95); M.au_mur('chevet_b', 'e', 1.3, s=.8); M.au_mur('cruche', 'e', 1.3, z=.5, e=.08, col=False); M.meuble('tapis_10', .62, 2.0, 0, s=(.36, .42, 1)); M.lampe('plafonnier', .75, 2.1, s=.7)
# ----- the workshop -----
M.r = at; M.au_mur('etabli', 'w', 2.05, s=(1, 1, 1)); M.au_mur('coffre_outils', 'e', 1.08, s=.9); M.au_mur('caisse_b', 'e', .10, e=.04); M.au_mur('boite_outils', 'e', -.12, z=.46, e=.1, col=False); M.au_mur('bidon', 'e', .42, z=.46, e=.1, col=False); M.au_mur('rayon_b', 'e', 1.95); M.au_mur('casier_a', 'e', 1.95, z=.14, e=.08, s=.95, col=False); M.au_mur('conserves', 'e', 1.9, z=1.14, e=.18, col=False); M.au_mur('carton', 'e', 1.95, z=1.66, e=.02, s=.9, col=False)
M.lampe('lampe_indus', 3.0, .3, s=.8); M.lampe('lampe_indus', 3.05, 2.2, s=.8)
M.fini()
