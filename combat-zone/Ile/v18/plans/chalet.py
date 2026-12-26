import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('chalet')
sej = M.piece(-3.38, -2.68, 3.38, 1.55, z=.63, h=3.3, mur='Lambris', sol='Vieux plancher', plafond='Plafond bois', plinthe='Bois sombre', nom='séjour')
ch = M.piece(-3.38, 1.67, .95, 5.62, z=.63, h=3.3, mur='Planches de mur', sol='Vieux plancher', plafond='Plafond bois', plinthe='Bois sombre', nom='chambre')
sdb = M.piece(1.07, 1.67, 3.38, 5.62, z=.63, h=3.3, mur='Planches blanches', sol='Carreaux uses', plafond='Plafond', nom='salle de bain')
M.porte('s', .27, 1.38, 2.92, style='sienne', cadre='Bois sombre', seuil='Bois sombre')
M.fenetre('s', -2.5, -1.28, 2.04, 3.80, cadre='Bois sombre', croisillons=2, rideaux=True)
M.fenetre('e', -1.9, -.17, 2.85, 3.5, cadre='Bois sombre', croisillons=0)
M.fenetre('w', 1.85, 3.63, 2.83, 3.48, cadre='Bois sombre', croisillons=0)
M.passage('x', 1.55, 1.67, -.55, .35, bois='Bois sombre')
M.passage('x', 1.55, 1.67, 1.75, 2.6, bois='Bois sombre')
M.poutres(sej, 3, sens='y'); M.poutres(ch, 2, sens='y')
# living room: fire, sofa, table, kitchen in the corner
M.r = sej
M.au_mur('cheminee_a', 'w', -.55); M.meuble('canape_c', -1.05, -.15, 270, s=.8); M.meuble('tapis_1', -2.05, -.35, 90, s=.8); M.meuble('table_basse_b', -2.0, -.45, 0, s=.9)
M.au_mur('buffet_a', 'n', -2.4); M.meuble('radio', -2.4, 1.25, 0, z=1.18, col=False)
M.au_mur('cuisine_blanche', 'e', .55); M.au_mur('frigo_b', 's', 2.95); M.meuble('table_f', 1.9, -1.6, 0); M.meuble('chaise_b', 1.55, -1.1, 0); M.meuble('chaise_b', 2.3, -2.12, 180); M.meuble('marmite', 1.75, -1.55, 20, z=.8, col=False); M.meuble('bol', 2.15, -1.65, 0, z=.8, col=False)
M.lampe('lustre_c', -1.2, -.6, long=.3); M.lampe('lustre_c', 1.9, -1.4, long=.5)
# bedroom
M.r = ch
M.au_mur('lit_b', 'n', -1.6); M.au_mur('chevet_b', 'n', -2.75); M.au_mur('chevet_b', 'n', -.4); M.meuble('lanterne', -.4, 5.3, 0, z=.62, col=False); M.au_mur('armoire_a', 'e', 4.3); M.meuble('tapis_4', -1.6, 3.2, 90, s=.75); M.au_mur('malle', 's', -1.8); M.au_mur('cadre_a', 'n', -1.6, z=1.75)
M.lampe('lustre_c', -1.3, 3.5, long=.3)
# bathroom
M.r = sdb
M.au_mur('baignoire', 'n', 2.25); M.au_mur('toilettes', 'e', 3.6); M.au_mur('lavabo', 'w', 3.9); M.au_mur('lave_linge', 'e', 2.65)
M.lampe('plafonnier', 2.2, 3.6)
M.fini()
