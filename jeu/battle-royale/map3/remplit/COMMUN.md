# REMPLIR LA MAP : consigne commune (29 déc., 22 h 25)
Le joueur : « la map est vide », « fais un maximum de choses pour la rendre vivante ». Carte blanche, mais **rien de semé au hasard, rien en double côte à côte, bâtiments faits par nous, objets = modèles déjà dans le jeu**. Ambiance : champ de guerre européen de jour, naturel ; jamais violet, sombre, désert, néon, futuriste ; aucune vraie marque.

**Ses mots exacts : `remplit/DEMANDE.md` (10 lignes).**

## Travailler sans gaspiller (ordre du joueur)
- **Un seul sujet : le tien.** Ne lis, ne cherche, ne répare rien d'autre. 35 étapes d'outils au plus, 4 images regardées au plus, sorties courtes (`| tail`, `| cut -c`).
- À 35 étapes ou au bout de ton sujet : écris `MEMO.md` dans TON dossier (12 lignes : fait et vu, pas prouvé, reste, prochaine commande exacte, pièges) et ARRÊTE-toi. Une équipe neuve reprendra. Compte rendu final : 10 lignes.
- **Le chef surveille ta consommation.** Tu démarres à environ 80 000 de mémoire ; si tu dépasses 200 000 avant 35 étapes, écris ton mémo tout de suite et arrête-toi : tiens `MEMO.md` à jour dès l'étape 12, pour qu'une équipe neuve puisse reprendre à tout moment. Lis par morceaux (`sed -n`, `grep`), jamais un gros fichier entier.
- **Graphify avant de lire** (si `graphify-out/graph.json` existe dans le dépôt) : `cd /home/user/gabrielceppi1-blip.github.io; ~/.local/bin/graphify def NOM`, `callers NOM`, `outline FICHIER` donnent la ligne exacte ; ne lis ensuite que ces lignes.
- **Mode Ponytail pour ton code** : réutilise un outil qui existe avant d'en écrire un, le plus petit script qui fait tout le travail, pas d'options « pour plus tard », un petit contrôle à la fin. (Pour la map, lui, il veut le maximum d'objets.)
- Aucun navigateur, aucun essai en jeu, aucune mise en ligne, aucun commit ; n'arrête aucun programme. Un essai du jeu occupe presque toute la mémoire : **chaque calcul passe par `flock /tmp/claude-0/s/676820219990/scratchpad/equipes/calcul.lock <commande>`, reste sous 900 Mo et dure moins d'une minute.**
- N'écris que dans ton dossier `remplit/<nom>/`. Pas de grande recherche de modèles : il y en a 1106 dans `plein/dims.json` (`{modèle:[[xmin,ymin,zmin],[xmax,ymax,zmax],…]}`), c'est assez.

## Comment on pose
E=/tmp/claude-0/s/676820219990/scratchpad/equipes ; Python : `$E/../blender/env/bin/python`. Repère : x est, y nord, z hauteur, **places actuelles (map serrée)**. Jeu : cercle centre 165,70 rayon 822.
- `remplit/outil.py` : classe `Map` (`sol`, `pente`, `eau`, `route`, `libre`, `met`, `scene`, `C`, `PL`, `neufs`, `refus`) : lis-la une fois, elle est courte. On n'ajoute qu'à la fin des listes, on n'enlève et ne déplace JAMAIS un objet existant (d'autres tables s'y réfèrent par leur rang).
- Ton travail = `remplit/<nom>/pose_<nom>.py` avec `def pose(X):`, déterministe (mêmes places à chaque fois), moins de 30 s. `remplit/pose.py <pret> <data>` appelle toutes les équipes après la pose de la map.
- Essai : copie `final/etat/pret/{m2_carte,m2_reseau}.json` et `final/etat/data/m2_placements.json` (lecture seule) dans ton dossier `essai/pret`, `essai/data`, puis `SEULS=<nom> python remplit/pose.py …`.
- Angle : degrés, sens trigo ; vérifie le sens d'un modèle (où est son devant) sur un exemple déjà posé avant d'en mettre vingt.
- `remplit/vides.png` et `python remplit/vides.py` : les 26 plus grands vides, numérotés (x, y, rayon).
- Modèles neufs `rp_…` : `remplit/modeles/planche.jpg` et `dims_rp.json` ; le chef lance `modeles/ajoute.py` avant `remplit/pose.py`, et `outil.py` charge leurs tailles tout seul. Devant vers -y.
- 34 scènes prêtes à l'emploi : `campagne/donnees/scenes.py`.

## Qui prend quoi (ne sors pas de ta part)
| Équipe | Sujet | Vides réservés |
|---|---|---|
| montagnes | trois montagnes, chalet, camping, tyrolienne | 0, 19, 24 (la très grande) ; 4, 7 (douce + camping) ; 8 (chalet) |
| routes | bord des routes, carrefours, entrées de ville, et les champs vides (PAS les stations) | 5, 11, 17, 21, 22, 23, 25, 3, 14 |
| foret | la grosse forêt dense, haies et bosquets | 1, 2, 6, 16 |
| lieux | l'intérieur des lieux pauvres, un par un | aucun |
| modeles | trouver et alléger 45 à 60 modèles neufs (`rp_`), ne pose rien | aucun |
| scenes | contrôle de police, stations avec leurs accès, bases de l'armée, citerne, tri… | 9, 10, 12, 13, 15, 18, 20 (l'équipe routes les laisse) |
| geantes | refaire les deux gratte-ciel | leur parvis |
| idees | 10 à 12 grands repères, idées du chef | l'îlot, et des points de vue hors des vides des autres |
