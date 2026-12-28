# BUGS : à réparer À LA FIN (décision du joueur, 28 décembre). On note ici, on ne répare pas avant.
| Bug | Ce qu'on sait déjà | Où chercher |
|---|---|---|
| ~~La carte graphique lâche pendant l'échauffement~~ **réparé, confirmé par le joueur (3 h 09)** (RTX 4070, V2.7 du 28 déc. 2 h 40, 3 fois sur 3 ; « CONTEXT_LOST », 57 programmes d'un coup) | cause très probable : la fabrication des programmes repoussée dans la partie, jusqu'à 30 à la fois. Réparé : tout sous l'écran de chargement, 8 à la fois, 2 en jeu, moitié moins après une perte (`places()`). Le cadre TÉMOIN écrit ce qui se passait (`cz_perte`). **Ne jamais repousser cette fabrication dans la partie** ; mesure : étape `file` avec `froid.js` + `compte.js` | `menus/code/avant.js`, `en-attente/code/{jeu,ile_m2}.js`, `armes/code/etabli.js` |
| L'établi d'armes ne finit pas sa préparation si on clique vite (« m2p_objets.bin : pas encore là ») | déjà là avant ; il manque alors la table sous l'arme | `armes/code/etabli.js` (`pret`) |
| **VIDÉO DU JOUEUR, 28 déc. 3 h 08 (« c'est une bêta, beaucoup de choses ne vont pas »)** | images : `S/joueur/video_0308/{p,p1,p2,r}.jpg` | |
| Après RELANCER : vie, plaques, armes, munitions, viseur cachés toute la partie | **réparé** (`neuf` retirait « fini », pas « spec »), à vérifier : étape à écrire | `en-attente/code/jeu.js` |
| Le duel se passe sur l'île, en plein village | il doit être sur un **bateau**, loin en mer, comme une autre map : `PL.duel` pointe un village, le code (`ship`, `deckArea`) attend un pont | `regles.js`, données `duel` |
| Le shop est dans une maison, et s'ouvre à travers le mur | place des 9 shops, et ne proposer E que si on le voit | données `shops`, `magasin.js` |
| On traverse la voiture bleue au capot ouvert | | équipe île |
| Arbres regroupés au même endroit ; sapins blancs au milieu du vert ; pavés qui ondulent | | placements, `terrain27.js` |
| Toits pas faits, façades arrière vides (grand mur, une porte), porte bleue à moitié enterrée, garage violet | | modèles `m2p_*` |
| Meubles faux : bordeaux sombre, plateaux noirs, vitrines transparentes, commodes sans corps, fenêtres en pierre | | `dedans.js`, `en-attente/interieurs` |
| **Il manque des choses que l'ancienne Montambre avait** | **Décision du joueur (28 déc.) : 9 shops et 2 hélicos, on n'en rajoute pas**, « ça fait pas trop ». **Aucun ancien modèle** : des neufs seulement ; et **toutes ses demandes sur le Battle Royale depuis le début** : liste et état dans `battle-royale/DEMANDES_BR.md` (équipe « demandes ») | `m2_placements.json` contre `fichiers/modeles-3d/batiments/placements_2.json` |
| Première visite sur l'île : sol tout blanc, ciel noir, pas d'arbres pendant l'échauffement (3 photos du 28, 0 h 45). À la deuxième visite tout est là (0 refus, RTX 4070). **À réparer avant d'ouvrir la V2.7 à tout le monde.** | Pas la carte ni les 16 images. Piste : à la première visite les images arrivent petites puis sont remplacées (`grandit`), ou pas encore arrivées. **Déjà essayé, tout s'affiche bien ici** : carte à 16 images, programmes compilés en arrière-plan comme sous Windows (`froid.js`), réglage pauvre (« prudence » 2) avec les 207 images remplacées une à une (étape `grandes`). Pas essayé : connexion lente (`DEBIT=2.2 RETARD=0.04 python3 serveur.py 8798` puis `tot`). Le plus sûr : lui demander d'ouvrir le lien en **navigation privée** (= première visite) et de photographier le cadre TÉMOIN | `moteur/code/presse.js` (`grandit`, `change`), `battle-royale/code/ile_m2.js` (`prepare`), page `index.html` (`petit`) |
| Barrière de bois en travers d'un trottoir, poteaux dans la bordure ou au-dessus de l'herbe (près de l'horlogerie et d'un shop) | règle à écrire pour toutes les clôtures : jamais sur une voie, chaque poteau au sol | `battle-royale/` données de l'île |
| Image du menu devant la partie quand on clique avant la fin de la préparation | réparé en V2.7 ; le jeu normal (V2.6) l'a encore, il sera remplacé par la V2.7 | `FA.fond()` dans `jeu.js` |
| Île, on se cogne encore dans le vide (jusqu'à 1,60 m) : `eglise`, `maison_san_01`, `chateau_sud`, `chateau_logis`, une berline épave. On traverse encore : cloisons de `gare_est`, objets au rez-de-chaussée des immeubles | mesuré par calcul sur 275 modèles ; 141 voitures, des clôtures, des bancs et des bidons déjà réparés | `battle-royale/code/corrige27.js` (boîtes par modèle) |
| Une porte sur 152 (2e battant d'une porte double) ne s'ouvre pas | cas connu | étape `porte161` |
| Murs invisibles, objets traversés, maisons qui changent d'un coup, gels, caisses contre les murs, jeu à trois | liste d'avant | |
| Le Moulin, au début de la partie (robot, `pub_multi`, 28 déc.) : 38 avertissements « Framebuffer is incomplete: Attachments are not all the same size », une seule fois, parties finies normalement | dessins groupés (`glMultiDraw`) dans une image dont la profondeur n'a pas la même taille ; peut-être une ombre dessinée après avoir rendu sa profondeur (2 s) sur machine lente. Pas vu à l'œil, pas vérifié | `moteur/code/econome.js` (`grandeOmbre`), `en-attente/code/g2.js` |

- **TÔLE-FROIDE (essai bots, 28 déc. 9 h)** : aucune porte posée sur la nouvelle map, 3 coffres hors d'atteinte (776,58 · 802,-8 · 797,-1). À reprendre par une équipe quand un créneau se libère.
- **Nom « NORDAL » des conteneurs (kit TÔLE-FROIDE)** : sans doute une vraie marque, à remplacer par un nom à nous.

## TÔLE-FROIDE, photos du joueur (28 déc., 10 h, V2.8.1) : à réparer en priorité
1. Conteneurs ouverts : parois et toit invisibles vus de l'intérieur, on voit le ciel à travers.
2. Butin (caisses de munitions, armes) qui flotte à 3 à 5 m du sol, au-dessus des allées.
3. Quai de béton et dalles : vide visible dessous (roche et herbe), bords coupés net dans l'herbe, poutre blanche posée au hasard.
4. Lettres coupées et noms de conteneurs (NORDAL à changer), « TF 12 » abîmé, rouille en taches toutes pareilles.
5. Panneaux noirs (dos des palissades) au loin ; bout des piles de planches en gros pixels.
