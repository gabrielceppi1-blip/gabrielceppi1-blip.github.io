# ÉTAT DU CHANTIER DE LA MAP (28 déc., 11 h 15). À lire en premier après un compact, à tenir à jour.
S = /tmp/claude-0/s/676820219990/scratchpad (peut disparaître avec la machine : scripts sauvés dans `map3/lieux/`).
**Règles du joueur** : 5 équipes au maximum ; une équipe = un lieu = un mémo (NOTE_FIN.md), puis une équipe NEUVE ; plus aucun essai en jeu par lieu (gros essais à la fin, map entière) ; envois groupés ; dire au joueur quand faire /compact.

## Lieux (24 grands)
- En ligne (V2.8.1) : TÔLE-FROIDE (`temoin`, réparée, à poser EN DERNIER : son kit `tf_*` neuf remplace l'ancien partout), BÉTON-FRAIS (`beton`).
- Finis, posés dans `S/equipes/final/etat` (`pose_lieux.py beton port fort`) : PORT-ROUILLE (`port`, 24 wagons remplacés par des cabanes), FORT-SILENCE (`fort`).
- Rendu, à poser au prochain envoi : GARE-MINUIT (`gare`), VERTIGE (`vertige`, effacer `donnees/avant_vt.npz` avant ; retouches haies et roues pas revues en jeu), BRAISE-NOIRE (`braise`). À voir au gros essai : 4 portes, intérieur de la halle, train ; 38 % des places voient à plus de 45 m. Ses « chutes sous le sol » viennent très probablement de l'outil (hors du mode « sol », le jeu ne retient plus le joueur ; BÉTON-FRAIS : 27 puis 0 sur la même map) : `lieu_bots` écrit maintenant le mode.
- En construction depuis 11 h 15 : HAUTE-TENSION (`centrale`), COUP-FRANC (`stade`), VENT-DEBOUT (`aerodrome`), MORTE-LUNE (`manoir`).
- Plan coté prêt d'avance : aucun.
- À faire ensuite : SANG-FROID hôpital, GRAND-FRISSON fête foraine, CENT-MARCHES grande place, PLEIN-PHARE station-service, DERNIER-RANG école, COUDE-À-COUDE hameau de bois, BONNE-AFFAIRE marché couvert, MARÉE-BASSE bord de mer, BOIS-DEBOUT scierie, GARDE-À-VOUS caserne, CLAIR-ALLÉE lotissement, BOTTE-D'OR serres et ferme, PIERRE-FENDUE carrière.
- Les 28 petits lieux : une seule équipe avec un kit commun, quand il reste une place.
- Prompt d'une équipe : « lis S/equipes/MISSION_LIEU.md », le lieu, son dossier, son plan s'il existe.

- **Au gros essai, à regarder partout** : aucun bot jamais vu dans les étages (points bien là : 522 au centre-ville) ; `lieu_bots` dit « portes sur 0 » quand `W.PL.bat` manque ; coffre déjà ouvert par un bot compté comme raté ; crépis et murs trop « brique ».

- **Mémoire de la machine** : une seule page de jeu à la fois et un seul calcul par équipe, sinon le système tue la page (« Target crashed », 4 fois le 28 au matin). `final/avant_envoi.sh NOM vues visite butin br59` prend un verrou Blender et joue tout sur la version exacte.

## Chaîne
`final/pose_lieux.py LIEUX…` (reprend la map nue, pose, `flotte.py` sur toute la carte, `butin_lieux.py`, fichiers du site) → `outils/construire.sh --attente --interieurs` → `publier.py --normal --retirer ../place/donnees --liste fichiers.json` à blanc → UNE partie entière `br59` → `--en-ligne` avec le bon numéro (`--version`, un ajout = +.1). `ma_verif.sh NOM LIEUX…` = tout ça + mes photos + butin.

## Programme : prochaine version
- **PROCHAIN ENVOI (ordre du 28 déc., 11 h 20)** : dès que DEUX lieux de plus sont finis après l'ordre (la gare = 1, les entrepôts réparés ou un autre = 2), tout mettre en ligne, **Battle Royale SANS BOTS NI ZONE** pour qu'il visite tranquille. Un seul mot : `VISITE` dans `regles.js` (`window.CZ_VISITE??true`) ; `false` = retour des bots et de la zone, quand il le dit. Pendant la visite : toujours seul (même en duo ou trio), on ne peut pas mourir, la partie ne finit pas, son colis stratégique tombe après 4 min au sol. Essais : étape `visite` ; la partie entière `br59` se lance avec `AVANT='window.CZ_VISITE=false'`.
- **Contrats** (`contrats.js`, images `contrats_img.js` faites par `map3/img_ct.py`), **colis stratégique par équipe** (`largages.js`), **atouts seulement avec ses armes** (`ars`), **shop sur une page** (`marche.js`) : code dans `S/equipes/final/jeu` et dans le dépôt. Copie d'essai : `S/equipes/contrats` (`sync.sh`, étapes `contrats`, `shop`, `images_ct`). Solo et TRIO essayés : 0 erreur, bonnes sommes, un colis par équipe, coffre ×3. Reste à revoir : couleur de la fusée (passée en doré), images en retard du shop, duo.
- **Ménage du site** prêt (`--retirer ../place/donnees` : environ 824 Mo). **Ménage du code** RENDU (`S/equipes/menage/appliquer.py <dossier jeu>`, `--essai` pour contrôler ; -1,37 Mo, 13 fichiers et la surcouche `en-attente` supprimés). À poser JUSTE APRÈS l'envoi de la visite libre, puis essayer : br59 avec bots, survie:ligne, survie:valbrune, esc, stand. Encore 7,7 Mo à gagner dans `m2_murs.bin`. Détail : `map3/lieux/menage/`.
- 80 joueurs : À LA FIN seulement.
