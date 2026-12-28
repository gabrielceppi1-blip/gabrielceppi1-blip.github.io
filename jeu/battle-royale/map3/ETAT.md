# ÉTAT DU CHANTIER DE LA MAP (28 déc., 11 h 15). À lire en premier après un compact, à tenir à jour.
S = /tmp/claude-0/s/676820219990/scratchpad (peut disparaître avec la machine : scripts sauvés dans `map3/lieux/`).
**Règles du joueur** : 5 équipes au maximum ; une équipe = un lieu = un mémo (NOTE_FIN.md), puis une équipe NEUVE ; plus aucun essai en jeu par lieu (gros essais à la fin, map entière) ; envois groupés ; dire au joueur quand faire /compact.

## Lieux (24 grands)
- En ligne (V2.8.1) : TÔLE-FROIDE (`temoin`, réparation des 6 photos en cours), BÉTON-FRAIS (`beton`).
- Finis, posés dans `S/equipes/final/etat` (`pose_lieux.py beton port fort`) : PORT-ROUILLE (`port`, 24 wagons remplacés par des cabanes), FORT-SILENCE (`fort`).
- En train de rendre, sans essai : VERTIGE (`vertige`), BRAISE-NOIRE (`braise`), GARE-MINUIT (`gare`).
- Plan coté prêt : HAUTE-TENSION (`centrale/PLAN.md`), COUP-FRANC (`stade/PLAN.md`), VENT-DEBOUT aérodrome (`aerodrome/PLAN.md`).
- À faire ensuite : MORTE-LUNE manoir, SANG-FROID hôpital, GRAND-FRISSON fête foraine, CENT-MARCHES grande place, PLEIN-PHARE station-service, DERNIER-RANG école, COUDE-À-COUDE hameau de bois, BONNE-AFFAIRE marché couvert, MARÉE-BASSE bord de mer, BOIS-DEBOUT scierie, GARDE-À-VOUS caserne, CLAIR-ALLÉE lotissement, BOTTE-D'OR serres et ferme, PIERRE-FENDUE carrière.
- Les 28 petits lieux : une seule équipe avec un kit commun, quand il reste une place.
- Prompt d'une équipe : « lis S/equipes/MISSION_LIEU.md », le lieu, son dossier, son plan s'il existe.

## Chaîne
`final/pose_lieux.py LIEUX…` (reprend la map nue, pose, `flotte.py` sur toute la carte, `butin_lieux.py`, fichiers du site) → `outils/construire.sh --attente --interieurs` → `publier.py --normal --retirer ../place/donnees --liste fichiers.json` à blanc → UNE partie entière `br59` → `--en-ligne` avec le bon numéro (`--version`, un ajout = +.1). `ma_verif.sh NOM LIEUX…` = tout ça + mes photos + butin.

## Programme : prochaine version
- **Contrats** (`contrats.js`, images `contrats_img.js` faites par `map3/img_ct.py`), **colis stratégique par équipe** (`largages.js`), **atouts seulement avec ses armes** (`ars`), **shop sur une page** (`marche.js`) : code dans `S/equipes/final/jeu` et dans le dépôt. Copie d'essai : `S/equipes/contrats` (`sync.sh`, étapes `contrats`, `shop`, `images_ct`). 1er essai : toutes les règles marchent en solo, 0 erreur. Reste : revoir panneau à droite, fusée, moment du colis (bots), photos du shop, vraies images des cartes, duo et trio.
- **Ménage du site** prêt (`--retirer ../place/donnees` : environ 824 Mo). **Ménage du code** (`menage`) : à rendre avec `appliquer.py`.
- 80 joueurs : À LA FIN seulement.
