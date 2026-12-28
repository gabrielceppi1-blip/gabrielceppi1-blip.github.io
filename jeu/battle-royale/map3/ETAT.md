# ÉTAT DU CHANTIER DE LA MAP (28 déc., 11 h 15). À lire en premier après un compact, à tenir à jour.
S = /tmp/claude-0/s/676820219990/scratchpad (peut disparaître avec la machine : scripts sauvés dans `map3/lieux/`).
**Règles du joueur** : 5 équipes au maximum ; une équipe = un lieu = un mémo (NOTE_FIN.md), puis une équipe NEUVE ; plus aucun essai en jeu par lieu (gros essais à la fin, map entière) ; envois groupés ; dire au joueur quand faire /compact.

**RÈGLE N° 1 du joueur (28 déc., 13 h 10) : NE PAS SURCHARGER.** « Tu surcharges trop le terrain, ça sert à rien, ça fait trop brouillon », « on s'en fout de voir à combien de mètres ». La règle des 45 m est supprimée partout (elle avait fait semer des centaines d'objets). Texte complet en haut de `MISSION_LIEU.md`. `range_lieux.py` (appelé par chaque `pose.py`) ôte les objets semés, `nettoie_map` a retiré les 11 900 caisses, épaves et tas semés entre les lieux ; `pose_vite.py` + `dessus.py` = un lieu vu du ciel en 30 s : **regarder cette image pour CHAQUE lieu avant de l'accepter**. Une équipe qui rend un `ajouts_*.json` : l'ignorer.

## Lieux (24 grands)
- **En ligne (V2.8.9)** : TÔLE-FROIDE (`temoin`, à poser EN DERNIER : son kit `tf_*` neuf remplace l'ancien partout), BÉTON-FRAIS (`beton`), PORT-ROUILLE (`port`), FORT-SILENCE (`fort`), VERTIGE (`vertige`), BRAISE-NOIRE (`braise`), GARE-MINUIT (`gare`) : `pose_lieux.py beton port fort vertige braise gare temoin` (6 min).
- **Rendus, à poser au prochain envoi** : COUP-FRANC (`stade`, très beau), HAUTE-TENSION (`centrale` ; 21,9 % des places voient à plus de 45 m, intérieurs gris ; cantine, atelier, accueil jamais regardés). Commande : `pose_lieux.py beton port fort vertige braise gare stade centrale temoin`.
- À voir au gros essai : portes de l'usine et de la gare, intérieur de la halle, train ; 38 % des places de l'usine voient à plus de 45 m ; « chutes sous le sol » de `lieu_bots` = très probablement l'outil (il écrit maintenant le mode) ; photos noires d'essai (cause inconnue).
- En construction depuis 11 h 15 : CENT-MARCHES (`place_cm`), GRAND-FRISSON (`fete`), VENT-DEBOUT (`aerodrome`), MORTE-LUNE (`manoir`).
- **CORRECTIONS DEMANDÉES PAR LE JOUEUR (photos du 28 déc., midi), à faire APRÈS les lieux, « il y a le temps, mets pas tout en pause »** : `corrections/VILLE_DEDANS.md`, `corrections/VILLE_DEHORS.md`, `corrections/STATION.md` (station-service + garage + restaurant dans le champ au sud du centre-ville, sa demande de « roleplay »). Ce sont des missions prêtes à donner à une équipe neuve. Ses refus sont ajoutés à `MISSION_LIEU.md`. Ne jamais arrêter une équipe de lieu pour des corrections.
- SANG-FROID (`hopital`) et MORTE-LUNE (`manoir`) : repris par des équipes neuves à 12 h 25.
- À faire ensuite : SANG-FROID hôpital, PLEIN-PHARE station-service, DERNIER-RANG école, COUDE-À-COUDE hameau de bois, BONNE-AFFAIRE marché couvert, MARÉE-BASSE bord de mer, BOIS-DEBOUT scierie, GARDE-À-VOUS caserne, CLAIR-ALLÉE lotissement, BOTTE-D'OR serres et ferme, PIERRE-FENDUE carrière.
- Les 28 petits lieux : une seule équipe avec un kit commun, quand il reste une place.
- Prompt d'une équipe : « lis S/equipes/MISSION_LIEU.md », le lieu, son dossier, son plan s'il existe.
- Limite de mémoire : 2 Go et UN calcul par équipe (le mettre dans chaque prompt).

- **Au gros essai, à regarder partout** : aucun bot jamais vu dans les étages (points bien là : 522 au centre-ville) ; `lieu_bots` dit « portes sur 0 » quand `W.PL.bat` manque ; coffre déjà ouvert par un bot compté comme raté ; crépis et murs trop « brique ».

- **Mémoire de la machine** : une seule page de jeu à la fois et un seul calcul par équipe, sinon le système tue la page (« Target crashed », 4 fois le 28 au matin). `final/avant_envoi.sh NOM vues visite butin br59` prend un verrou Blender et joue tout sur la version exacte.

## Chaîne
`final/pose_lieux.py LIEUX…` (reprend la map nue, pose, `flotte.py` sur toute la carte, `butin_lieux.py`, fichiers du site) → `outils/construire.sh --attente --interieurs` → `publier.py --normal --retirer ../place/donnees --liste fichiers.json` à blanc → UNE partie entière `br59` → `--en-ligne` avec le bon numéro (`--version`, un ajout = +.1). `ma_verif.sh NOM LIEUX…` = tout ça + mes photos + butin.

## Programme : prochaine version
- **Mode test (touche O) au Battle Royale**, demandé par lui le 28 déc. à 12 h 35 (`zombies/code/triche.js`, fonction `carte`) : voler (`vole` dans `jeu.js` ; Espace monte, C descend, Maj très vite, à travers les murs), aller à chaque lieu ou au repère de la carte, ennemis à travers les murs (`perce`), remettre ou enlever les bots et la zone (`window.CZ_SANS`), relancer en solo, duo, trio. Seul seulement. Essai : étape `test_o`.
- **VISITE LIBRE en ligne depuis la V2.8.9** (ordre du 28 déc.) : Battle Royale sans bots ni zone. Un seul mot : `VISITE` dans `regles.js` (`window.CZ_VISITE??true`) ; `false` = retour des bots et de la zone, quand il le dit. Pendant la visite : toujours seul (même en duo ou trio), on ne peut pas mourir, la partie ne finit pas, son colis stratégique tombe après 4 min au sol. Essais : étape `visite` ; la partie entière `br59` se lance avec `AVANT='window.CZ_VISITE=false'`.
- **Contrats** (`contrats.js`, images `contrats_img.js` faites par `map3/img_ct.py`), **colis stratégique par équipe** (`largages.js`), **atouts seulement avec ses armes** (`ars`), **shop sur une page** (`marche.js`) : code dans `S/equipes/final/jeu` et dans le dépôt. Copie d'essai : `S/equipes/contrats` (`sync.sh`, étapes `contrats`, `shop`, `images_ct`). Solo et TRIO essayés : 0 erreur, bonnes sommes, un colis par équipe, coffre ×3. Reste à revoir : couleur de la fusée (passée en doré), images en retard du shop, duo.
- **Ménage du site** prêt (`--retirer ../place/donnees` : environ 824 Mo). **Ménage du code** RENDU (`S/equipes/menage/appliquer.py <dossier jeu>`, `--essai` pour contrôler ; -1,37 Mo, 13 fichiers et la surcouche `en-attente` supprimés). À poser JUSTE APRÈS l'envoi de la visite libre, puis essayer : br59 avec bots, survie:ligne, survie:valbrune, esc, stand. Encore 7,7 Mo à gagner dans `m2_murs.bin`. Détail : `map3/lieux/menage/`.
- 80 joueurs : À LA FIN seulement.
