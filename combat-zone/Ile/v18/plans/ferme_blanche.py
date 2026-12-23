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
M = Maison('ferme_blanche')
Z, H = 1.25, 4.1                                                  # ground floor, first floor
T = M.trou_escalier(.74, -1.5, 'n', H - Z, 1., 3.7)
sal = M.piece(-2.85, -2.83, 1.24, 3.8, z=Z, h=2.7, mur='Papier damas bleu', sol='Parquet', plafond='Planches blanches', tremie_h=T, nom='salon')
cui = M.piece(-5.4, -2.83, -2.97, 3.8, z=Z, h=2.7, mur='Planches blanches', sol='Carreaux uses', plafond='Plafond', nom='cuisine')
cel = M.piece(1.66, -2.1, 3.04, 3.1, z=Z, h=2.52, mur='Planches blanches', sol='Plancher brut', plafond='Planches blanches', nom='cellier')
gal = M.piece(-.9, -.98, 1.24, 3.8, z=H, h=2.75, mur='Papier raye creme', sol='Vieux plancher', plafond='Planches blanches', tremie=T, nom='galerie')
ch1 = M.piece(-5.4, .5, -1.02, 3.8, z=H, h=2.75, mur='Papier fleurs bleu', sol='Parquet clair', plafond='Planches blanches', nom='chambre 1')
ch2 = M.piece(-5.4, -2.83, -1.02, .38, z=H, h=2.75, mur='Papier raye vert', sol='Vieux plancher', plafond='Planches blanches', nom='chambre 2')
sdb = M.piece(-.9, -2.83, 1.24, -1.1, z=H, h=2.75, mur='Planches blanches', sol='Carrelage', plafond='Planches blanches', nom='salle de bain')
M.porte('s', -2.2, .97, 1.8, z=Z, style='sienne', cadre='Bois peint')
M.porte('w', .463, .96, 1.78, z=Z, style='sienne', cadre='Bois peint', marches=Z)
M.porte('e', 1.45, .95, 1.79, z=Z, style='sienne', cadre='Bois peint', battants=2)
M.ote((-.6, -3.9, 4.6), (.16, -3.08, 5.12))                       # the air conditioner that hung in the window
M.fenetre('s', -4.72, -4.07, 1.86, 3.04, croisillons=1, rideaux=.8); M.fenetre('s', -.77, .46, 1.79, 3.05, croisillons=1, rideaux=True)
M.fenetre('w', 1.63, 2.84, 1.8, 3.03, croisillons=1); M.fenetre('w', -1.65, -1.06, 1.88, 3.02, croisillons=1, rideaux=.8)
M.fenetre('n', -4.62, -3.4, 1.79, 3.04, croisillons=1); M.fenetre('n', -.03, .55, 1.89, 3.02, croisillons=1, rideaux=.8)
M.fenetre('e', -1.17, -.55, 2.02, 3.15, croisillons=1)
M.fenetre('s', -4.73, -4.12, 4.77, 5.9, croisillons=1, rideaux=True); M.fenetre('s', -.53, .09, 4.77, 5.9, croisillons=1)
M.fenetre('w', 2.14, 2.75, 4.76, 5.9, croisillons=1, rideaux=True); M.fenetre('w', -1.67, -1.06, 4.76, 5.9, croisillons=1, rideaux=True)
M.fenetre('n', -.06, .56, 4.76, 5.9, croisillons=1, rideaux=True); M.fenetre('n', -4.27, -3.63, 4.76, 5.9, croisillons=1, rideaux=True)
M.fenetre('e', -1.79, -1.18, 4.76, 5.9, croisillons=1); M.fenetre('e', 2.02, 2.64, 4.76, 5.9, croisillons=1)
M.passage('y', -2.97, -2.85, -1.05, -.1, z=Z); M.ote((1.2, 1.55, Z - .02), (1.7, 2.75, Z + 2.15)); M.passage('y', 1.24, 1.66, 1.55, 2.75, z=Z, h=2.12)
M.passage('y', -1.02, -.9, 2.65, 3.55, z=H); M.passage('y', -1.02, -.9, -.86, .04, z=H); M.passage('x', -1.1, -.98, -.8, .08, z=H)
# ----- the living room -----
M.r = sal; M.escalier(.74, -1.5, 'n', Z, H - Z, 1., 3.7, rampe='g')
M.au_mur('cheminee_a', 'w', 1.55); M.au_mur('pendule', 'w', 1.55, z=1.24, e=.15, col=False); M.au_mur('vase_a', 'w', 1.05, z=1.24, e=.15, col=False); M.au_mur('cadre_b', 'w', 1.55, z=1.52, s=.9)
M.meuble('tapis_6', -1.25, 2.1, 90, s=(.72, .72, 1)); M.au_mur('canape_a', 'n', -1.45, e=.06); M.meuble('table_basse_a', -1.3, 2.15, 0, s=.72); M.meuble('bol', -1.4, 2.15, 30, z=.38, col=False); M.meuble('fauteuil_a', -.75, .55, 205); M.meuble('lampadaire', -2.5, 3.4, 0)
M.au_mur('gueridon', 'w', .3); M.au_mur('tele_b', 'w', .3, z=.56, e=.06, col=False); M.au_mur('horloge', 'e', -2.45); M.au_mur('portemanteau', 's', -1.24, z=1.55, s=.75); M.au_mur('chaise_b', 's', -1.25, e=.05); M.au_mur('bac_fleurs', 's', -.15, e=.05, s=.9); M.meuble('malle', .74, .75, 270); M.meuble('carton', .8, 1.5, 12)
M.au_mur('cadre_a', 'w', -1.6, z=1.45); M.lampe('lustre_a', -1.3, 1.6, long=.0, s=.9); M.lampe('plafonnier', -1.3, -1.7, s=.8)
# ----- the kitchen -----
M.r = cui; M.au_mur('cuisine_evier', 'e', 1.2); M.au_mur('gaziniere', 'e', 2.6, e=.08); M.au_mur('poele_cuivre', 'e', 2.6, z=.87, e=.12, col=False); M.au_mur('frigo_a', 'e', 3.28, s=(.8, .9, .9)); M.au_mur('marmite', 'e', .6, z=.9, e=.2, col=False); M.au_mur('vivres', 'e', 2.1, z=.9, e=.1, col=False)
M.meuble('table_f', -4.95, 2.3, 90); M.meuble('service_the', -4.95, 2.25, 90, z=.8, s=.9, col=False)
for x, y, a in ((-4.32, 2.25, 270), (-4.95, 3.18, 0)): M.meuble('chaise_b', x, y, a)
M.au_mur('cuisine_vaisselier', 'e', -1.95); M.meuble('table_b', -4.7, -1.95, 0, s=.85); M.meuble('chaise_c', -4.0, -1.9, 268); M.meuble('chaise_c', -4.72, -1.15, 0); M.meuble('vase_b', -4.7, -1.95, 0, z=.66, col=False); M.au_mur('tabouret_a', 'w', -.55); M.au_mur('horloge_mur', 'e', .0, z=2.05)
M.lampe('lampe_indus', -4.4, 1.9, s=.8); M.lampe('plafonnier', -4.2, -1.7, s=.8)
# ----- the back porch: coats, boots, reserves -----
M.r = cel; M.au_mur('rayon_b', 's', 2.02); M.au_mur('vivres', 's', 2.02, z=1.14, e=.15, col=False); M.au_mur('conserves', 's', 1.95, z=1.66, e=.15, col=False); M.au_mur('casier_b', 's', 2.02, z=.64, e=.05, col=False); M.meuble('tonneau', 2.62, -1.65, 20, s=.85); M.au_mur('lave_linge', 'w', -.75); M.au_mur('boite_outils', 'w', -.75, z=.88, e=.1, col=False)
M.au_mur('banc', 'n', 2.4, s=.9); M.au_mur('portemanteau', 'n', 2.4, z=1.55, s=.9); M.meuble('seau', 2.75, -.95, 30); M.meuble('tapis_17', 2.35, .5, 0, s=(.5, .5, 1)); M.lampe('plafonnier', 2.35, .3, s=.7)
# ----- the gallery upstairs -----
M.r = gal; M.garde_corps((T[0], T[1], H), (T[0], T[3], H), .95); M.garde_corps((T[0], T[1], H), (1.24, T[1], H), .95)
M.au_mur('commode_a', 'e', 3.18, s=(.88, .85, .9)); M.au_mur('buste', 'e', 3.18, z=1.09, e=.1, col=False); M.au_mur('plante_a', 'n', .27, e=.05, s=.9); M.au_mur('cadre_b', 'w', 1.6, z=1.45, s=.8); M.meuble('tapis_7', -.35, .55, 0, s=(.4, .75, 1)); M.au_mur('miroir', 'w', .5, z=1.3); M.au_mur('cadre_a', 'w', 2.35, z=1.5, s=.8); M.lampe('plafonnier', -.3, 2.9, s=.8); M.lampe('plafonnier', -.3, .2, s=.8, eclaire=False)
# ----- the two bedrooms, the bathroom -----
M.r = ch1; M.au_mur('lit_a', 'w', 1.5, e=.06); M.au_mur('chevet_b', 'w', 2.62, s=(.9, .9, 1)); M.au_mur('lanterne', 'w', 2.62, z=.62, e=.15, col=False); M.meuble('tapis_14', -3.1, 1.75, 0, s=.85); M.au_mur('armoire_c', 's', -2.0, s=(.95, 1, 1)); M.au_mur('bureau_bois', 'n', -2.62, s=(.78, .72, .8), tourne=180, e=.0); M.au_mur('cadre_a', 'w', 1.5, z=1.5); M.au_mur('livres_a', 'n', -2.85, z=.53, e=.2, s=.8, col=False); M.lampe('lustre_c', -3.1, 2.1)
M.r = ch2; lit_garni(M, -4.87, -1.80, 180, s=(1.05, 1, 1)); M.au_mur('chevet_a', 's', -4.0, s=.9); M.au_mur('reveil', 's', -4.0, z=.63, e=.15, col=False); M.au_mur('divan', 'n', -4.2, s=.9); M.meuble('tapis_5', -3.0, -1.35, 0, s=.8); M.au_mur('commode_b', 'n', -2.3); M.au_mur('tele_a', 'n', -2.3, z=.82, e=.12, s=.85, col=False); M.au_mur('valise', 'e', -1.95, s=.9); M.au_mur('cadre_b', 'e', -1.9, z=1.4, s=.9); M.lampe('lustre_c', -3.2, -1.2)
M.r = sdb; M.au_mur('baignoire', 's', .3, e=.05); M.au_mur('lavabo', 'w', -1.75, z=.24); M.au_mur('toilettes', 'e', -1.45); M.meuble('tapis_8', -.1, -1.55, 90, s=(.28, .32, 1)); M.lampe('plafonnier', .2, -1.8, s=.7)
M.fini()
