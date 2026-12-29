# LE VIEUX MOULIN, LA BERGERIE, LE KIOSQUE : NOTE DE FIN (29 déc.)
1. BÂTI, tout par nous. MOULIN : tour ronde en pierre (3 niveaux, escaliers tournants, meule, balcon, toit de bardeaux, 4 ailes entoilées, queue), maison du meunier (étage, cheminée, four rond). BERGERIE : 26 x 8 m, 5 arches, fenil (escalier dedans et escalier de pierre dehors), colombier rond, enclos de murets, 6 bottes, auge. KIOSQUE : octogone en fer vert, 4 volées de marches, toit à lanternon, place ronde, 6 bancs, 4 lanternes, 4 murets à haie, buvette où l'on entre.
2. UN SEUL SOL (règle 11) : une nappe par lieu, tout à z = 0, sans superposition, jusqu'au pied des murs ; seuils à +4 cm ; murs descendus sous le sol ; la nappe va à 2 m devant chaque porte du bas (mesuré). Restent les marches et le socle du kiosque.
3. VU dans la visionneuse : planche.jpg (une colonne par lieu).
4. CONTRÔLE hors jeu sur une copie : toutes les portes et tous les étages se marchent (ligne PORTES de verifie_pt.py) ; bots 91 / 89 / 82, un seul groupe par lieu ; flotte.py : 0 ligne à nous ; 2 poses : 6 sommes identiques.
5. PIÈGE : portes_libres.py ne voit AUCUNE porte ici (0 porte, pareil pour la scierie et la ferme) : il ne prouve rien. C'est PORTES dans plan_pt.py + verifie_pt.py qui le fait.
6. PAS PROUVÉ : rien en jeu. Raccord des chemins de terre avec la route (peints sur le terrain, jamais vus), pentes autour (le kiosque a une butte de 4 m au sud-ouest), arbres, herbe, sens des coffres, fluidité. Le contrôle est fait sur la map nue, pas sur la map réduite.
7. COFFRES : posés par pose.py (5 / 5 / 3), car butin_lieux.py ne regarde que les grands quartiers, pas la liste « petits » : pas d'autre butin au sol.
8. RESTE LAID : grande cour nue au moulin et à la bergerie ; murs blancs unis aux étages du moulin ; pierre très claire au soleil ; fenil et étages peu meublés ; légumes dans la charrette du moulin.
9. POIDS de près / milieu / loin : moulin 33 700 / 14 100 / 3 000 ; bergerie 14 700 / 7 300 / 1 800 ; kiosque 20 900 / 8 300 / 2 000.
10. REFAIRE (donnees/) : `bash suite.sh` fait tout (modèles, planche, bots, 2 poses, contrôles ; effacer ensuite essai/etat et avant_pt_*.npz). Un bâtiment : `PT=moulin bash py.sh bat_pt.py tour`. Places dans plan_pt.py ; plan changé = relancer verifie_pt.py avant de poser.
11. POSER : ajouter « petits1 » avant « transport » dans les arguments de pose_lieux.py ET aux noms lancés avec le python de Blender (PYB). Un seul pose.py pour les trois.
12. IMAGES ind_peint et ind_toile introuvables chez nous : déjà au jeu, comme pour la scierie.
