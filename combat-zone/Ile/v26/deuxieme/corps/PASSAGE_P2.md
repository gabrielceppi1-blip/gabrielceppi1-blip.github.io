# Passage P2 (corps) — 25/12
Dossier `C=S/v25/corps`. Livraison lue par `v25/assemble.py` : `corr.json`, `neuf/*.js`, `jeu/data/*` (30 Mo). Les 51 corrections se posent sur les autres équipes (recette d'assemblage rejouée dans `essai/Ile` : « tout se pose », syntaxe vue).

## Prouvé dans le jeu entier (page aveugle, code et données V2.5 complets, 01:15-01:17)
- mme, rd, inf, esc train, solo, trio, survie ligne, duo : 20 s chacun, 0 erreur. mme et rd dessinés : aucune faute, aucun nombre faux, 3,4 et 2,3 ms par image.
- ATTENTION, ajouté APRÈS cette tournée : corps lointains refaits, marche accroupie des robots (ia.js, humains.js, `own` de perso.js), ombre ronde ôtée sur pente, crédit 100STYLE. Leur preuve est la tournée « finale » : voir tout en bas.

## Temps par personne (banc, machine chargée, donc à 50 % près)
- 18 personnes proches : 0,67 à 1,03 ms avant ; 1,34 à 1,91 ms maintenant (0,04-0,06 -> 0,08-0,11 ms chacun). C'est environ 2 fois : AU-DESSUS de la limite de 1,5 pour la préparation des proches.
- 60 personnes : 1,40 à 2,00 ms avant ; 1,38 à 1,45 ms maintenant.
- Le dessin sur vraie carte n'est pas mesuré (carte logicielle ici, chiffres trop variables). Mémoire carte : calculée (67 Mo pour 3 soldats), pas mesurée ; corps des menus non comptés.

## Où en est chaque chose
- **Doigts** (`neuf/mains25.js`, squelette.js, corps.js) : faits. Vrais doigts à moins de 16 m, main fermée au-delà. Index à 19 mm ou moins de la détente : 33 armes sur 34, homme et femme. La 34e, Scorpion EVO, n'a pas de forme sur le banc ; elle en a une dans le jeu : la mesure est `essai/essais/index25.js`. Recharge : le chargeur est dans la main gauche (`chargeur` dans perso.js). RPG avancé de 24 cm sur l'épaule.
- **M870** : doigts à 60-70 mm de l'axe de la poignée (crosse droite), regardé, acceptable.
- **Lointains moins souvent** : au-delà de 16 m, squelette une image sur deux (`RANG` dans squelette.js).
- **Marche accroupie** (`jeu/anim25.*`, 4 sens) : vue sur le banc. CHANGE UNE RÈGLE : un robot accroupi avance à 1 m/s au lieu de 0. Pour l'ôter : les deux lignes `v=a.low?1` de `outils/fais_corr.py`.
- **Chocs des 4 côtés** (`choc`, `secoue`) et **4 chutes** (`couche` dans perso.js) : vus sur le banc ; chutes vues de profil sur plat, pente 24° et escalier, le corps repose partout.
- **Menus** (heros.js, `outils/menu25.py`) : 3 corps avec doigts, 125 000 triangles, 4 portraits neufs. Vus en lumière de studio, JAMAIS dans le vrai hall ni les écrans de fin.
- **Glissade, saut, retombée, souffle** : laissés comme avant (ordre). **Ourlets de la couche de base** : pas faits (toutes les tenues les cachent).

## Fichiers
- `outils/fais_corr.py` : LA source des corrections. Ne jamais éditer `corr.json` à la main.
- `neuf/corps25.js` : `REMPLACE` (ancien nom -> notre corps), chargement. `neuf/mains25.js` : les mains.
- `outils/match25.py` + `loin.py` : 4 niveaux. `outils/menu25.py` : corps des menus. `OS68.json` : os -> colonnes, pour l'équipe X (noms et ordre inchangés).
- `SKINS.md` : guide des tenues, menus compris. `licences.txt` : crédits.

## Commandes (depuis C)
1. `python3 outils/fais_corr.py` : refait `corr.json` et `Essai/` (doit dire « 51 remplacements »).
2. `bash outils/niveaux.sh <corps>` (1 min chacun), puis `$PY outils/paquet.py garde_vert rouille sentinelle braise_h braise_f </dev/null`. `PY=S/blender/env/bin/python`, `export CORPS_OU=$C/jeu/`.
3. `$PY outils/menu25.py garde_vert rouille sentinelle` : corps des menus.
4. Banc : `NEUFS=1 SRC=Essai KINDS=soldat2,femme node banc/corps.cjs banc/index.js` (détentes) ; `banc/seuils.js` (distances) ; `banc/bouge.js` (chocs, chutes) ; `banc/heros.cjs banc/tenir.js` (menus). Images dans `vues/`.
5. Jeu entier : `SANS=1 bash outils/finale.sh` en arrière-plan ; résultat dans `essai/log/finale.log`, dernière ligne FINI.

## Pièges
- La page entière demande 4,6 Go libres (`MINI=4600`) ; avec moins, « Target crashed ». Pas de banc pendant qu'elle s'ouvre.
- `fais_corr.py` part de `Base25` (v21/Final + armes de W). Partir de v21/Final seul fausse les prises (AK-47 à 9 cm).
- Un `.bin` de plus de 300 ko doit s'appeler `perso_…` ou `anim…`, sinon il est oublié après une lecture.
- Image des mouvements : 4 059 lignes, 4 096 au plus. Données = liens partagés : effacer puis copier, jamais écrire dedans.
- Ne pas réduire un corps par `fast_simplification` avec ses coutures : motifs brouillés ou trous.

## Reste, dans l'ordre
1. Tournée finale passée au 3e essai : 8 modes, 0 erreur, les ajouts listés en haut sont donc prouvés. MAIS la page est morte deux fois avant (« Target crashed » : une fois pendant la tournée des modes à 01:30, une fois à l'ouverture). Mémoire de la machine probable (d'autres pages ouvertes), pas prouvé : refaire une tournée seul sur la machine.
2. Ramener les proches sous 1,5 fois (piste : ne pas écrire les 30 colonnes de doigts au-delà de 16 m).
3. Voir les nouveaux corps dans le vrai hall, la page Opérateurs et les écrans de fin.
4. Équipe O : « Ombre » et « Garrigue » portent le même Garde vert, il faut des couleurs à « Ombre ».
5. Ménage : effacer `Avant/`, `log/corps_*`, `vues/` inutiles.

## Tournée finale (journal relu après la fin)
FINIE
ERREURS 0
== index25.js 01:37:16
garde_vert : index sur la detente 34/34
sentinelle : index sur la detente 34/34
aucune faute
ERREURS 0
== menus25.js 01:37:17
ombre ok, points 45978, tete a 1.62 m
sable ok, points 45978, tete a 1.62 m
raid ok, points 48557, tete a 1.62 m
louve ok, points 44015, tete a 1.53 m
foret ok, points 30393, tete a 1.58 m
banquise ok, points 55326, tete a 1.49 m
ombre ok, points 45978, tete a 1.62 m
ERREURS 0
== corps.js 01:37:25
PP true images 4201
mme  : dessin 4.71 ms, squelettes au plus 10, doigts vus 3672, chutes posees 2803, nombres faux 0, faute aucune, clips saut accmarche accroupi accgauche accdroite recharge accrecule mort1 glisse mort6
rd  : dessin 2.65 ms, squelettes au plus 6, doigts vus 2407, chutes posees 1386, nombres faux 0, faute aucune, clips accmarche accroupi accrecule glisse mort3 mort1 accdroite accgauche recharge mort4 
inf  : dessin 2.22 ms, squelettes au plus 10, doigts vus 3462, chutes posees 0, nombres faux 0, faute aucune, clips saut accmarche accrecule accroupi accgauche accdroite recharge
ERREURS 0
== tour.js 01:38:11
mme  ici port mode sol acteurs 13 vivants 6 1.4 ms, haut : 3NOUS9:442EUX
rd  ici marche mode sol acteurs 9 vivants 9 0.6 ms, haut : 0ATTAQUE1:310EUX5 contre 5 · Tu as la bombe
inf  ici base mode sol acteurs 11 vivants 10 0.7 ms, haut : 10SURVIVANTS2:562INFECTÉSSurvis. Deux coups et tu changes de camp
esc train ici train mode sol acteurs 3 vivants 3 0.6 ms, haut : 20000:380200
solo  ici Montambre mode voile acteurs 59 vivants 59 2.4 ms, haut : 20000:380200
trio  ici Montambre mode chute acteurs 59 vivants 59 1.5 ms, haut : 20000:380200
duo  ici Montambre mode chute acteurs 59 vivants 59 0.8 ms, haut : 20000:380200
survie ligne ici ligne mode sol acteurs 0 vivants 0 0.5 ms, haut : 20000:380200
ERREURS 0
fermé
FINI 01:40:01
