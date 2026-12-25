# Passage de R2 (assemblage de la V2.5), 25 déc. S=/tmp/claude-0/s/676820219990/scratchpad
À lire après `S/v25/PASSAGE_R.md` et `S/v25/ASSEMBLAGE.md` ; ici, ce qui a changé. Tout est notre propre dessin.
## Assemblage
- `python3 S/v25/assemble.py` (11 s) → `S/v25/Final25/`, `S/plus25/`. Dernier passage 03:29 : 0 faute, 189 fichiers de code, 2 286 de données, 852 Mo ; corps, doigts et exécutions finals (N1) dedans.
- Ordre : R, T2, O, D, U, W, P2, V, X exécutions, S skins, copie des fichiers, X après corps, liaisons, relecture, **`S/v25/dernier.json`** (ce que le jeu assemblé a montré : distances, vitesse). Skins : dès que `S/v25/pret/skins/` existe (`corr.json`, `neuf/*.js`, `data/`), il est pris tout seul ; `sans=S` ou `sans=X` pour assembler sans.
- Verrou `S/v25/assemble.lock` : une page qui se charge le tient, l'assemblage attend. Fini les 404 en plein chargement (passe.sh et lance.sh le prennent).
- M2 : 177 places lues (164 posées, 3 laissées à D, 4 aux boutiques de O, 6 églises gardées de O), `butin_ajout`, `portes_ajout`, `oter.json`. `poste_route_ind` reculé de 2 m. `S/v25/oter_assemblage.json` : 7 petits objets pris dans un mur neuf, ôtés.
## Ce que j'ai écrit
- `S/v25/neuf/fond.js` : les maisons au loin ne font plus qu'un objet par matière. Chaque point porte la place de sa maison sous les noms `instanceMatrix` / `instanceColor` (attributs par point, pas par copie) : les peaux ne changent pas. Repliée ou dépliée seulement quand une maison change de distance.
- `dernier.json` (monde.js) : forme proche d'une maison jusqu'à 46 m, moins si elle est lourde (jusqu'à 28 m au-dessus de 60 000 triangles) et selon le niveau ; couche `lourd` (matières de plus de 30 000 triangles dans une pièce) montrée à moins de 14 m des murs ; grande ombre dessinée avec la forme `moyen` ; `flush` saute ce qui est vide.
## Commandes nouvelles (dans S/v22/rue)
- `bash monts/lancer.sh '<ligne>'` : détaché. `bash monts/file.sh '<ligne>' …` : l'une après l'autre, fin = `monts/log/file.fini`.
- `bash monts/r2.sh 25|0 <journal> 'essai.js={…}' …` : page aveugle, V2.5 ou 2.1 ; `atelier<n>/log/<journal>.log`. Essais : `br.js` (Battle Royale entier), `zomb.js`, `robot_m.js`, `lieux.js`, `c_portes.js` (toutes les portes, à pied), `c_poses.js` / `c_dans.js` (en l'air, enfoncé, l'un dans l'autre), `mesure4.js` (cinq lieux, niveau Équilibré), `temps2.js`, `cpu25.js` (profil), `carte.js` (mémoire de carte).
- `bash monts/tour.sh <suffixe> A B C` : vraies images de plusieurs quartiers en une page (30 s d'ouverture, 25 à 45 s l'image) ; `PLUS=avant=1` : la même vue en 2.1 ; feuilles `monts/vues/{A3,B3,C6}.jpg`.
- `bash monts/finale.sh <journal>` : derniers essais. `bash monts/vrai.sh <n>` : vraie page du jeu (pick-up dehors et du siège, Vieux Bourg).
## Pièges
- Une vraie page pleine du jeu prend 8 à 9 Go ici et plus de 4 min à s'ouvrir (2.1 aussi) : deux à la fois = une tuée. `FIN=.2` réduit les images.
- Une forme dont les points sont rendus à la carte (`onUpload`) doit avoir sa `boundingSphere` avant : three la demande même si `frustumCulled` est faux.
- Ne jamais réécrire un script bash en cours d'exécution ; pas d'accolades JSON avec virgules sans guillemets simples (`file.sh`).
## Prouvé (assemblage de 03:29 ; 04:01 n'y change que la mesure des chargeurs)
- Battle Royale entier, 59 robots, 692 s, `ERR {}`, 0,6 ms par pas (pire 614) ; 54 bâtiments visités. Match entier : usine, gare, bourg (quai7 sur l'assemblage de 01:52). Zombies 1 à 10, 0 erreur. 353 portes sur 353 passées à pied (03:25). Les robots atteignent 78 lieux sur 78 (01:57).
- Images regardées : Clervallon (église 01:26, marché dehors et dedans, maison dedans), Riveverte, Port-Méral, Blanchecombe, L'Anse-Grise, aciérie, camp Valtour, station : ni rose, ni noir, ni terrain dans une pièce. Les deux voitures « en l'air » sont sur les ponts élévateurs des garages, exprès.
## Mesures, niveau Équilibré (2.1 → V2.5, page seule, sans carte)
| Lieu | dessins | triangles |
|---|---|---|
| Clervallon, rue | 951 → 813 | 1,34 → 1,23 M |
| Clervallon, sud | 903 → 749 | 1,10 → 1,23 M |
| Port-Méral | 790 → 694 | 1,03 → 1,04 M |
| Aciérie | 877 → 740 | 1,15 → 1,25 M |
| Station | 762 → 677 | 1,00 → 1,21 M |
- Travail de la page pour une image : 1,6 → 2,5 ms (profil 2,04 → 3,05), sans compter les appels de dessin en moins. Carte logicielle, même vue, même taille : de 0 à 50 % plus lent (machine partagée, peu sûr) ; l'agrandissement à 77 % n'y est pas compté.
- Mémoire de carte, comptée depuis la page : images 794 Mo + formes 333 Mo = 1,13 Go (2.1 : 584 Mo), plus les tampons d'image, non comptés. Sous 2,6 Go : images des armes laissées entières.
## Reste à faire
1. **Un nombre faux (NaN) de temps en temps** : une fois sur plusieurs parties, pendant une image, quelque chose au-dessus de l'arme (groupe des mains ?) n'est plus un nombre ; la lampe du tir (`glow`, jeu.js) le garde jusqu'au tir suivant. Les chargeurs, eux, ne le gardent plus (recharges.js, munitions.js). Pour l'attraper : `monts/nan4.sh` et `nan5.sh`, essais `nanvoit.js` puis `nandit.js` ; vu 1 fois sur 3 passages, pas vu en 2.1 (4 matchs).
2. Vraie page du jeu jamais ouverte ici (850 s ne suffisent pas, 2.1 non plus en 200 s) : pick-up conduit, vue du siège, lumière du soir et lampes : pas vus dans l'assemblage. `monts/vrai.sh` est prêt (`DELAI`, `FIN`).
3. Vitesse sur une vraie carte graphique : à mesurer chez le joueur. Si trop lent : réglage Équilibré, `W.detail` (jeu.js:510).
4. Dans la vallée, soleil haut : les lampes ne s'allument pas (`nuit.js` mood) ; seules les cartes sombres.
5. Skins de l'équipe suivante ; `c_maisons.js` dépasse la mémoire ici, pas fait.
