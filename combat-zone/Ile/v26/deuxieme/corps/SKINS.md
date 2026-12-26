# Faire un nouveau skin (garde-robe V2.5)

Tout se passe dans `S/v25/corps`. Un skin = une recette `skins/<nom>.json` + des pièces rangées dans `garde/`.
Règle : tout est de nous (nom, formes, couleurs, visages). Rien d'un jeu, d'un film, d'une BD, d'une vraie unité ou d'une vraie personne.

## La base
- `h` = homme 1,82 m, `f` = femme 1,72 m (recette du choix 5 : `outils/base25.py`, fonction `corps_nu()` ; un autre choix ne change que ça).
- La base porte une couche de sport unie qui couvre (pièce `dessous` : débardeur + short à mi-cuisse). C'est un dessous de travail : jamais proposée comme tenue, jamais visible en partie.

## Les places
| Place | Pièces prêtes |
|---|---|
| tête | casque_a (ouvert aux oreilles), casque_b (couvrant), radio_tete, lunettes |
| cheveux, visage | chignon ; 3 visages par sexe (`"visage": 1, 2 ou 3`) ; cheveux ras et barbe peints |
| cou | col, cache_cou |
| torse | chemise, porte_plaque, poches_avant, cuirasse |
| épaules | epaules (poches), epaulieres |
| dos | sac_dos |
| ceinture | ceinture |
| jambes | pantalon, genouilleres, jambieres |
| pieds, mains | bottes, gants |
| points de fixation | cornes (crâne : `CA.pt`), queue (bas du dos : `TO.pt`), masque et oreilles (`CA.pt`, `peau`), ailes (dos : `TO.pose` à l'angle pi) |

Toute la tête et le cou sont montrés ; le reste de la peau n'est jamais monté sous les habits, donc rien ne traverse. Un skin doit donc toujours avoir chemise, pantalon, gants et bottes (ou des pièces qui couvrent autant).

## En 5 étapes
1. Copier `skins/braise_h.json` sous un nouveau nom. Changer `nom`, `base`, `visage`.
2. Choisir les pièces. Chaque pièce a : `part` (0 tissu, 1 gilet et armure, 2 gants, 3 bottes, 4 casque et cornes, 5 lunettes, 6 cagoule, 7 radio, 8 peau et cheveux), `place` [x, y, taille] dans la grande image 4096 x 2048 (deux pièces ne se chevauchent pas), `teintes`.
3. Couleurs : `teintes` relie chaque zone (0 à 6) à une couleur de `couleurs` ou à un motif de `camo` (4 couleurs). `"image": "chemin.png"` met une image à nous sur une pièce. `"braises"` dessine des fissures lumineuses.
4. Peau : `peau.teinte` (couleur), `sature`, `gain` ; `tete.iris`, `sourcils`, `poils`, `cicatrices`, `fard`.
5. Nouvelle forme seulement si besoin : une fonction dans `outils/pieces.py` (boîte, bande, tube, plaque posée sur le corps), puis `python outils/pieces.py h <piece>` et `f <piece>`.

Monter : `bash outils/chaine.sh <nom>` (2 à 5 minutes selon la charge). Sortie : `jeu/sortie/corps_<nom>.json/.bin` (4 niveaux), `f/p_<nom>.webp` (couleur), `f/p_<nom>_n.webp` (relief).
Mettre dans le jeu : `python outils/paquet.py garde_vert rouille sentinelle braise_h braise_f <nom>` (écrit `jeu/data/`), puis ajouter `<nom>` à la liste `HOMMES` de `corps.js` (dernière ligne de `corr.json`).
Menus : `chaine.sh` écrit aussi le corps des menus, avec tous ses doigts (`outils/menu25.py <nom>` -> `jeu/data/heros_<nom>.json`, `perso_heros_<nom>.bin`, six images). Pour qu'une tenue des menus porte ce corps, deux moyens :
- elle remplace une ancienne tenue : une ligne dans `REMPLACE` (`neuf/corps25.js`), par exemple `foret:'<nom>'` ; le même mot sert aux parties et aux menus ;
- c'est une tenue neuve : `g:'<nom>'` dans `TEINTES` (heros.js) et `TENUES` (vitrine.js).
Portrait de la boutique : `banc/portraits.js` (mettre le nom de la tenue dans la liste), 300 x 380, `jeu/data/heros_buste_<tenue>.webp`.
À faire en premier : « Ombre » et « Garrigue » portent aujourd'hui le même Garde vert ; il faut une recette de couleurs à elle pour « Ombre ».

Voir : `NEUFS=1 SRC=Essai KINDS=<nom> node banc/corps.cjs banc/skin.js '{"f":"x.jpg","p":[["Nom","<nom>","M4A1"]]}'` -> `vues/x.jpg`.
Toujours regarder l'image avant de livrer : coudes, entrejambe, bottes, cou.

## L'exemple : « Braise », notre diable
`skins/braise_h.json` et `skins/braise_f.json` : mêmes pièces, deux corps. Cuirasse à lames fermée jusqu'au col, épaulières à pointes, jambières, cornes annelées, queue à lame, peau rouge sombre fissurée, marque des trois éclats. Rien de dénudé.

## Coût
Même recette de couleurs = seulement une image de couleur de plus (0,7 Mo sur le disque). Pièces nouvelles = 1,2 à 1,4 Mo de formes et 1,3 Mo de relief en plus.
