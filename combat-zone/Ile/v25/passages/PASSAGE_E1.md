# Passage de E1 (dernier essai de la V2.5), 25 déc. S=/tmp/claude-0/s/676820219990/scratchpad
Outils, S/v25/e1 : `bash lance.sh a <journal> 'essai.js={…}'` (page aveugle), `NP=2 bash amis.sh <journal> 'n_….js={…}'` (amis par le relais local, prend `lourd.lock`), `photos.sh` + `etapes25/cartes.cjs` (vraie page, vues par carte). Journaux : e1/a/log, e1/b/log. (F) = rejoué sur l'assemblage final de 08:00 ; le reste sur celui de 05:04.
## Passé : fin de partie, retour au menu, partie suivante, 0 erreur
- 17 cartes multi et 8 d'escarmouche, match entier avec robots : personne de bloqué, aucune naissance dans un mur ((F) usine, gare, cale, ruines, serre). 50 vues, feuilles e1/photos/f1.jpg et f2.jpg : ni trou, ni rose, ni noir, rien en l'air.
- Équipe ×15, 24/7 ×2, mêlée ×2, recherche et destruction ×3, Kill confirmé ×3, Infecté ×3, tournoi perdu et gagné (finale), hardcore ×3 modes.
- Battle Royale seul, Duo, Trio avec robots (F Trio), gagné et perdu. Le duel n'existe que seul ; en Duo et Trio l'équipe ramène le joueur (règle du jeu).
- Zombies Ligne 13 et Valbrune : manches 1, 2, 20, 21 avec 15 alliés (F Ligne 13), mort, deuxième partie. Manche 100 sautée par le menu d'essai puis finie, les deux grandes fins jusqu'au dernier bouton sur les deux cartes (F : Valbrune, cz_fin 1), « Continuer » mène à la 101.
- 35 armes × 2 jeux d'accessoires (F) : prises, tirées, touchent, rechargées (RPG avec accessoires : touche dans un passage sur deux, à 4 m).
- Menus : plus de 1 100 clics (boutique, opérateurs, arsenal, caserne…), 0 erreur, 0 texte faux.
## Amis, deux pages
- Équipe, Kill confirmé, escarmouche, Infecté : même score, fin des deux côtés, robots à 1,3 m près, jamais vivants d'un seul côté. Hôte ou invité qui part : l'autre continue. (F) équipe, Trio à deux + robot (portes, coffres, largages, relèves, victoire, relance), zombies 2 à 16.
- Exécutions : hôte sur ami, invité sur ami, invité sur robot : en phase.
- Quad (F) : passager à 0,1 m du siège ; pick-up conduit vu par l'ami.
- Mémoire (F) : zombies à deux, manches 2 à 21, 12 min 38 de jeu en 170 s réelles : hôte 138 → 149 Mo (haut 156), invité 128 → 132 Mo à la 16. Aucun zombie de trop chez l'invité, 6 absents sur 5 439 relevés. L'hôte parti pendant la 21 : la partie de l'invité finit, c'est la règle des grands événements.
## Réparé
1. L'ami ne voyait jamais la tenue choisie (depuis toujours). 16 textes dans `dernier.json` (reseau.js, jeu.js, menu.js) : la tenue passe par la salle et le départ. Vu des deux côtés pour braise, rivemorte, vieuxgivre, escarbille, neige. Dans le lien de 08:00. Pas regardé avec le dessin à deux.
2. Quad : si le conducteur fermait le jeu, son passager restait derrière sans pouvoir rouler (0 m ; il pouvait seulement descendre). 1 texte dans `dernier.json` (quad.js, ajouté à 08:37). Après : il roule, 29 m en 3 s, 0 erreur. **PAS dans le lien de 08:00 : il faut réassembler et reconstruire.**
## Reste
1. Trois joueurs : PAS essayé en entier. Trois pages dépassent la mémoire d'ici (4 à 4,5 Go chacune, une tuée).
2. Pick-up : pas de place pour un ami (seul le quad en a une).
3. Trio : une voiture parfois à une autre place chez l'invité (4 relevés, 6 en V2).
4. Menus : une page aveugle est restée figée 25 min (06:46), quand la machine manquait de mémoire ; pas revu en une dizaine de passages ; cause pas prouvée.
5. Page aveugle, prête : tampons 2,49 Go à 05:04, 3,26 Go à 08:00 (rien n'est envoyé à la carte dans cette page : la mesure de R4 en vraie page compte, pas celle-ci).
6. Croissance d'environ 24 Mo par match : formes pour les balles faites en fond, une par sorte d'objet, donc bornée.
7. Serveur 8741 (e1/serveur.pid) laissé en marche : R4 s'en sert. 
