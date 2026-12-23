import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
# The shack of a poacher: workshop and kitchen below, his bedroom above (the stairs are outside).
M = Maison('cabanon', garder=True)
B, H = .68, 3.51
bas = M.espace(-2.91, -.76, 4.87, 2.53, B, 2.72, nom='atelier et cuisine')
haut = M.espace(-2.92, -.80, 4.90, 2.56, H, 3.15, nom='chambre')          # the roof goes down to the north: 3.14 to 2.83
M.abrite(maille=.45)
M.porte_la('s', 3.30, -.83, 1.30, 2.19, B, style='planches', bois='Planches grises', e=.10, dp=.03, vieille=False, seuil='Bois sombre')
M.porte_la('w', .83, -3.0, 1.33, 2.12, H, style='planches', bois='Porte verte', e=.10, dp=.03, vieille=False, seuil='Bois sombre')
# ---- below
M.r = bas
M.au_mur('etabli', 'e', 1.30); M.au_mur('boite_outils', 'e', .85, z=.92, e=.12, col=False); M.au_mur('coffre_outils', 'n', 3.75, e=.05); M.au_mur('rack', 'n', 2.55)
M.au_mur('caisse_mil', 'n', 1.05, s=.8, e=.05); M.au_mur('bidon', 'n', 2.85, z=1.93, e=.1, col=False)
M.au_mur('poele_masse', 'n', -.35, s=.85); M.au_mur('buffet_a', 'n', -1.65); M.au_mur('marmite', 'n', -1.45, z=1.19, e=.2, col=False); M.au_mur('bouilloire', 'n', -1.95, z=1.19, e=.18, col=False)
M.au_mur('frigo_b', 'n', -2.52, s=.9)
M.meuble('table_f', -1.75, .35, 0); M.meuble('chaise_c', -1.75, 1.05, 0); M.meuble('chaise_c', -.92, .30, 260); M.meuble('vivres', -1.95, .45, 15, z=.80, col=False); M.meuble('bol', -1.45, .30, 0, z=.80, col=False)
M.au_mur('caisse_b', 's', -.1); M.au_mur('poste_radio', 's', -.1, z=.46, e=.05, col=False); M.au_mur('tonneau', 's', 1.05); M.au_mur('portemanteau', 's', 1.75, z=1.55); M.au_mur('seau', 's', 1.75)
M.au_mur('flechettes', 'n', 1.35, z=1.45)
M.lampe('lampe_indus', 1.6, .9, s=.8); M.lampe('lampe_indus', -1.75, .5, s=.7)
# ---- above
M.r = haut
M.au_mur('lit_c', 'e', 1.55, s=.92, e=.02); M.au_mur('chevet_b', 'e', .35); M.lampe('lanterne', 4.6, .35, z=.62)
M.au_mur('armoire_a', 's', 3.4, s=.92); M.au_mur('commode_b', 's', 1.75, s=.9); M.au_mur('miroir', 's', 1.75, z=1.05); M.au_mur('radio', 's', 1.55, z=.74, e=.14, col=False)
M.meuble('tapis_2', .75, 1.25, 90, s=.8); M.au_mur('malle', 'n', -.75); M.meuble('bascule', 1.75, 1.75, 330); M.meuble('table_b', -.75, .45, 0, s=.8); M.meuble('chaise_b', -.75, -.25, 180); M.meuble('service_the', -.75, .5, 20, z=.62, s=.7, col=False)
M.au_mur('biblio_a', 'n', .75, s=.9); M.au_mur('livres_a', 'n', .72, z=.72, e=.12, s=.9, col=False); M.au_mur('cadre_b', 'n', 1.75, z=1.2); M.au_mur('caisse_a', 's', .4); M.au_mur('valise', 's', -2.2, s=.7)
haut['h'] = 3.0; M.lampe('lampe_indus', -.75, .55, s=.7, long=.12); haut['h'] = 3.15
# one small hidden face (between the two floors): without a baked face the light is not made
M.poly([(0, 1, 3.435), (.2, 1, 3.435), (.2, 1.2, 3.435), (0, 1.2, 3.435)], 'Plafond', 'in', col=False)
M.fini(lum=32)
