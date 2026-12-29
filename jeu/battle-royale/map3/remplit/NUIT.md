# LA NUIT DU 29 AU 30 : une seule version, prête à 7 h 30 (Paris = 6 h 30 UTC), jouable, bots et zone de retour
Ses mots : `remplit/DEMANDE_NUIT.md` (cherche ton sujet avec grep, ne lis pas tout). Le cap : **vivant comme Warzone (Verdansk, 2020-2024) et Combat Master**, cohérent, « RP », fini. On s'inspire de l'ambiance et de la densité, **on ne copie aucun lieu ni aucun modèle d'un autre jeu**.
Règles de qualité (ses reproches) : pas de blocs carrés faits à la main quand un vrai modèle libre existe ; pas d'objets semés au hasard ni de « pâté » ; jamais deux fois le même côte à côte ; tout a une raison d'être là ; un lieu habité est relié à la route ; rien ne flotte, rien dans un mur, aucun fil électrique à travers un bâtiment, aucun trottoir qui déborde sur la route ; portes, couloirs et escaliers restent libres (1,2 m).

## Équipes de la MAP
Lis d'abord `remplit/COMMUN.md` (sauf son tableau). Différences cette nuit :
- **Map de départ** = la V3.4 déjà remplie : copie `final/etat/pret/{m2_carte,m2_reseau}.json` et `final/etat/data/m2_placements.json` dans ton `essai/`. Ta `pose(X)` passe APRÈS toutes les autres et ne fait qu'ajouter. Tu trouves ta place autour de ce qui existe.
- Hauteurs des toits, balcons et étages : `final/flotte.py` sait lire les vrais triangles (`g['CO'][modèle]`, `g['tourne']`), modèle d'emploi court dans `S/col.py` (S = `/tmp/claude-0/s/676820219990/scratchpad`).
- Modèles : `plein/dims.json` (1 106) + `remplit/modeles/dims_rp.json` (84, `rp_`) + `remplit/idees/dims_id.json` ; ceux de cette nuit arrivent dans `remplit/modeles2/dims_nu.json` (`nu_…`) au fil de l'eau : regarde-le au début, et prévois un remplaçant s'il manque.
- Compte chaque kilo : le jeu dessine déjà beaucoup. Petits objets d'intérieur et de balcon : 1 à 3 par pièce, jamais un modèle de plus de 5 000 triangles répété.

## Équipes du CODE
- Dépôt : `/home/user/gabrielceppi1-blip.github.io`, code dans `jeu/<métier>/code/`. **Graphify d'abord** (`~/.local/bin/graphify def|callers|outline|query`), puis seulement les lignes données ; lis le `MEMO.md` du métier (10 lignes).
- **Travaille sur des copies** dans `nuit/<nom>/` ; quand `node --check` passe et que ton petit essai est bon, copie d'un coup dans le dépôt et écris dans `nuit/<nom>/MEMO.md` la liste exacte des fichiers et fonctions changés. Aucun commit : c'est le chef.
- Ponytail : le plus petit changement complet. Pas de dépendance neuve. Ne change pas l'en-tête des autres modules.
- Un petit contrôle qui tourne sous node (une minute au plus) pour toute logique neuve. Aucun navigateur : le chef joue la partie.
- Téléphone un jour (iPhone X, Galaxy S10) : rien qui coûte à chaque image.

## Pour tous
35 étapes au plus, 200 000 de mémoire au plus, 4 images au plus, `MEMO.md` tenu dès l'étape 12, compte rendu final de 10 lignes. Calculs lourds par `flock /tmp/claude-0/s/676820219990/scratchpad/equipes/calcul.lock timeout 58 …`. Efface tes téléchargements bruts une fois convertis (disque : 4 Go libres). Aucun message au joueur, il dort. Jamais ElevenLabs. Modèles : CC0 ou CC Attribution seulement, auteur noté dans `CREDITS_AJOUT.txt`.
