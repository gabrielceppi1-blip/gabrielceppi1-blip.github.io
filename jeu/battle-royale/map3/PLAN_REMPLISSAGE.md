# LE PLAN DE TOUT CE QUI A ÉTÉ DEMANDÉ (29 déc., 22 h 30 ; « go » du joueur à 22 h 23, 3 ou 4 équipes)
**D'abord la V3.3** : la map serrée bien correcte, pour qu'il la voie. **Puis la V3.4** : la map remplie.
1. **V3.3** : routes et rails neufs, 77 entrées de ville en courbe douce, ponts ouverts, quai du port entier, carte qui montre toute l'île. Deux équipes de contrôle : objets contre les routes (`voies/NOTE_OBJETS.md`), terrain contre routes et eau (`voies/NOTE_SOL.md`).
2. **Routes vivantes** (`remplit/routes/`) : lampadaires, bancs, arrêts de bus, panneaux, poubelles, 2 stations de plus, scènes de bord de route et de champ (densité ×3 ou 4).
3. **Trois montagnes** (`remplit/montagnes/`) : la très grande ; la douce qu'on monte à pied, avec camping (tentes, tronc, 2 ou 3 coffres) et tyrolienne de l'autre côté ; celle du petit chalet.
4. **Grosse forêt dense** (`remplit/foret/`) : arbres, buissons, herbe, clairières, sentiers, entre HAUTE-TENSION et BOIS-DEBOUT ; haies et bosquets ailleurs.
5. **Lieux pauvres, un par un** (`remplit/lieux/`) : LE VIEIL AQUEDUC, LE LAC, LE PONT CASSÉ, LES GÉANTES, PIERRE-FENDUE, FORT-SILENCE, MARÉE-BASSE, LE GRAND ÉCRAN, BOTTE-D'OR, PLEIN-PHARE, COUP-FRANC.
6. **Le chef** : tout poser ensemble, partie entière avec 59 bots, photos À PIED partout, réparer, envoyer la V3.4.
7. **Ses précisions de 22 h 32** (`remplit/DEMANDE.md`, mot pour mot) : 45 à 60 modèles gratuits neufs avec crédits (`remplit/modeles/`) ; scènes de vie (contrôle de police, stations AVEC entrée et sortie goudronnées, grosse citerne, tri à la campagne, bases de l'armée laissées, petits bâtiments reliés à la route : `remplit/scenes/`) ; les deux gratte-ciel LES GÉANTES refaits (`remplit/geantes/`).
**Ordre des équipes** : montagnes, routes, modèles, gratte-ciel d'abord ; dès qu'une s'arrête : forêt, scènes, lieux pauvres. Jamais deux au même endroit (tableau des vides dans `remplit/COMMUN.md`).
**V3.5 (accord du joueur, 29 déc., 22 h 40) : REMETTRE LES BOTS ET LA ZONE** (`VISITE` dans `regles.js`), petites retouches, bugs et réglages (avion, parachute, duel, shop, fin de partie), ses retours sur V3.3 et V3.4 d'abord. La V3.3 et la V3.4 restent en visite libre.
**Plus tard, dans l'ordre** : mots des contrats par-dessus les noms sur la carte, fond du menu, parking de l'école, meubles des cabanons, puis `jeu/FEUILLE_DE_ROUTE.md`.
**Équipes** : 4 au plus, un sujet chacune, 35 étapes ou 200 000 de mémoire, mémo, arrêt, équipe neuve (`remplit/conso.py` lit les compteurs). Consigne commune : `remplit/COMMUN.md`.
