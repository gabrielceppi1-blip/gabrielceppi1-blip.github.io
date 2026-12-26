import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('maison', garder=True)
M.sans_anciens()
Z = .15
O = M.espace(-4.28, -2.78, .9, 2.78, Z, 2.86, nom='pièce à vivre', mur='Papier raye creme', sol='Parquet use')
C = M.espace(1.03, -2.78, 4.28, 2.78, Z, 2.86, nom='chambre', mur='Papier fleurs', sol='Vieux plancher')
M.porte_la('s', 0., -3., z=Z, style='panneaux', bois='Porte verte'); M.porte_la('n', 3., 3., z=Z, style='panneaux', bois='Porte peinte')
M.r = O
M.meuble('tapis_0', -2.7, -.9, 0, s=.62); M.meuble('canape_c', -2.7, .15, 0, s=.75); M.meuble('table_basse_b', -2.7, -.95, 0); M.au_mur('meuble_tv', 's', -3.0, s=.7); M.au_mur('tele_b', 's', -3., z=.48, e=.08, col=False); M.au_mur('lampadaire', 'w', -1.75); M.au_mur('cadre_a', 'w', .1, z=1.5)
M.au_mur('cuisine_blanche', 'n', -.1); M.au_mur('frigo_b', 'n', -1.3); M.meuble('table_f', -3.3, 1.9, 0); M.meuble('chaise_b', -3.3, 1.35, 180); M.meuble('chaise_b', -2.5, 1.95, 270); M.meuble('bol', -3.3, 1.95, 0, z=.8, col=False); M.au_mur('horloge_mur', 'e', 1.6, z=1.9); M.au_mur('portemanteau', 'e', -1.7, z=1.55)
M.lampe('lustre_c', -2.4, -.4); M.lampe('lampe_indus', -.6, 1.6, s=.7)
M.r = C
M.au_mur('lit_a', 'e', -1.0, s=.92); M.au_mur('chevet_b', 'e', -2.35); M.au_mur('lampe_tuyau', 'e', -2.35, z=.62, e=.12, col=False); M.au_mur('armoire_a', 'w', -1.75); M.meuble('tapis_7', 2.2, -1., 0, s=.6); M.au_mur('commode_b', 'e', 1.); M.au_mur('miroir', 'e', 1., z=1.05); M.au_mur('cadre_b', 's', 2.6, z=1.4)
M.lampe('plafonnier', 2.6, .2)
M.fini()
