# MOBILIER DE RUE : rendre la ville vivante (demande du joueur, 29 déc., midi)
Ses mots : « rajoute en modèles 3D des vrais trucs cohérents : des lampadaires, des bancs, des panneaux, des feux de circulation ; rendre la ville vraiment plus vivante ; n'hésite pas ».
Ses règles, toujours vraies : vrais modèles gratuits (CC0 ou CC Attribution, auteur cité), aucune vraie marque, rien au milieu du trottoir, rien de semé au hasard, tout rangé en lignes le long des rues, et on ne surcharge pas : une rue doit rester facile à lire et à traverser.
**Ses précisions (vers 12 h 30) : « des bouches d'égout, des poubelles ; juste, tu mets pas 50 fois le même truc l'un à côté de l'autre, faut pas abuser ; une poubelle, une grosse poubelle, des poteaux, des lampadaires ».** Donc :
- **Jamais deux fois le même objet côte à côte.** Entre deux objets identiques : 15 m au moins (seules exceptions : les lampadaires, tous les 20 à 25 m, et une rangée de 4 à 5 parcmètres).
- **De la variété** : 3 sortes de poubelles (corbeille, poubelle ronde, grosse benne de ruelle : une seule benne par ruelle, contre un mur), 2 sortes de bancs, 2 sortes de lampadaires selon le quartier, 2 couleurs de bornes ; chaque coin de rue a son petit groupe à lui (par exemple une corbeille, une boîte aux lettres et un banc).
- **Bouches d'égout** : plaque ronde sur la chaussée tous les 30 m environ et avant les carrefours, grille le long de la bordure ; à plat dans la rue, sans collision.
- **Poteaux** : quelques poteaux électriques ou de téléphone avec leurs fils dans les rues secondaires et les ruelles, pas dans la rue principale.
- Une rue de 100 m porte environ 12 à 16 objets en tout, les deux côtés compris, lampadaires compris. Au-delà, on enlève.
S = /tmp/claude-0/s/676820219990/scratchpad. Dossier : D = S/equipes/mobilier.

## Modèles choisis par le chef (vignettes : S/equipes/libres/planche_ville1.jpg et planche_ville2.jpg)
| clé | nom | auteur | licence | identifiant Sketchfab | rôle |
|---|---|---|---|---|---|
| stop1 | Street and City Props Dumpster Traffic Light | Spookyghostboo | CC Attribution | 27a6775c51e44bfda8e1ac8725eb3e9e | LE LOT PRINCIPAL, tout assorti : feu sur potence, feu sur poteau, lampadaire, STOP, plaque de rue, bornes à incendie, corbeille, benne |
| panneau3 | Modular Russian Road Signs Pack (URBAN) | Unka II | CC Attribution | 5d6e2672d73c44b3b0f7bf62e43fad55 | panneaux européens : P, passage piéton, sens interdit, priorité, direction (retirer tout texte en russe) |
| borne1 | Street Asset Pack | vmatthew | CC Attribution | f3eb47d02e2e4ab290e66752fa354b48 | barrières, cônes, sens interdit, danger (petites touches seulement) |
| reverbere3 | Vintage lamp post | dasmodal | CC Attribution | 56f6dcb3865144cd84e049ca6a736fae | réverbère à deux boules, places et parcs |
| reverbere6 | Street Lamp / Victorian Lamp Post - Low Poly | wallstreetgoat | CC Attribution | adeab5f156bf4f77b3732065e7abfe8e | réverbère victorien simple |
| horloge3 | Clock Street Lamp - Vintage | gozdemrl | CC Attribution | 043dfbe13d8041289e277e175df2f279 | réverbère à horloge : UN par place, le repère |
| cabine2 | Phone Booth | Mouch | CC Attribution | 94fca8c5ac9f4974bd4a02e8f571f493 | cabine téléphonique vitrée |
| lettres4 | Large Mailbox | Raphael Escamilla | CC Attribution | d3efdb58cce44aa78446f8c620e49738 | boîte aux lettres, à repeindre en jaune ou rouge |
| parcmetre2 | Goldfinger Parking Meter (Q's Lab) | Mattyew | CC Attribution | d039718acc6842cc9ae40de0740716b4 | parcmètre ancien, effacer le texte |
| velos1 | CC0 - Bicycle Stand 4 | plaggy | CC Attribution | 597656d383f94bca8fa098905a126ee1 | range-vélos, avec velo_a déjà pris dans libres/sk |
| potelet4 | London Street Objects | Pukka Films | CC Attribution | 286fbd6933c0411a9808db6cf815bbd3 | bancs ronds et bacs de pierre pour les places |
| journaux5 | Newspaper Box With Mat | neverfollow81 | CC Attribution | e4dd34bb4e384dee82d80889fa3742b9 | distributeur de journaux, effacer les titres |
Déjà téléchargés dans S/equipes/libres/sk : banc6 (banc de parc), poubelle2, abribus3, tablepique2 (table de jardin en métal), tablepique4, velo_a, jardiniere3. Télécharger : S/equipes/libres/prend_libres.py ; alléger et mettre à l'échelle : S/equipes/transport/outils (table.py, fab_tv.py ; note dans map3/transport/NOTE.md du dépôt).
Vraies tailles : lampadaire 4,5 à 6 m ; feu sur poteau 3,2 m ; feu sur potence 5,5 m, au-dessus de la file ; panneau 2,4 m ; borne 0,8 m ; boîte aux lettres 1,2 m ; cabine 2,4 m ; horloge 5 m.
Les trois lampes de chaque feu gardent trois matières séparées `feu_rouge`, `feu_orange`, `feu_vert` : le chef les fera changer dans le programme.

**Panneaux d’hôpital** (demandé par lui) : flèches « HÔPITAL », « URGENCES », croix rouge et H bleu sur les routes qui y mènent et devant l’entrée, faits avec les supports des panneaux du lot. **Affiches** : 10 en ville, dans des cadres, sur des murs aveugles, aux abribus et sur 2 colonnes.
**Les affiches** (« fais-les pas toi-même que ça se voit ») : 24 VRAIES affiches imprimées des années 1936 à 1943, libres de droits (Bibliothèque du Congrès, collection WPA Posters, « No known restrictions on publication »), choisies par le chef : `S/equipes/campagne/affiches/retenues.json` (planche : `affiches/planche.jpg`). Couper les bords noirs et les bandes de couleur, garder le grain du papier, 512 x 768 au plus, un peu passées au soleil. Jamais une affiche écrite par nous. Citer : « WPA Posters, Library of Congress, domaine public ».

## Où (lire les rues, trottoirs et passages déjà dessinés par chaque lieu, ne rien redessiner)
1. **VERTIGE (rue29)** : le plus soigné. Feux aux 2 ou 3 vrais carrefours (un par arrivée, devant le passage piéton), STOP aux rues secondaires, passages piétons signalés, plaque de rue à chaque coin avec un nom inventé en français, lampadaires tous les 20 à 25 m en quinconce, bancs et corbeilles par deux sur la place, une horloge, une cabine, 2 boîtes aux lettres, une rangée de parcmètres devant les places de stationnement, 2 range-vélos, bornes à incendie, 2 terrasses de café devant les cafés.
2. **CENT-MARCHES (place29), SANG-FROID (hopital29), GARE-MINUIT (gare30), COUP-FRANC (stade29), DERNIER-RANG (ecole)** : lampadaires réguliers, bancs, corbeilles, panneaux utiles (P, hôpital, école, passage), un abribus, une horloge à la gare.
3. **CLAIR-ALLÉE, BONNE-AFFAIRE, PLEIN-PHARE, MARÉE-BASSE** : 4 à 8 objets chacun, pas plus.
4. **Routes de campagne** : à chaque embranchement, un poteau de direction en bois ou en métal fait par nous avec le nom du lieu et sa distance ; à l'entrée de chaque grand lieu, un panneau à son nom ; STOP aux croisements. Rien d'autre.
Les lampadaires déjà posés qui plaisent restent ; ne jamais en mettre deux au même endroit.

## Règles de pose
- À 0,35 m de la bordure de rue, côté trottoir, tourné vers la rue ; jamais devant une porte (2 m libres), jamais dans un passage de moins de 1,4 m, jamais sur un point de bot, un coffre ou une place de voiture.
- Un poteau a une vraie collision fine (0,2 m) ; bancs, bornes, boîtes et bacs servent d'abri bas.
- Tout en objets répétés : 25 modèles au plus, 1 500 triangles de près par objet courant, version légère de loin, disparaît au-delà de 120 m (lampadaires et feux 200 m). 6 Mo au plus en tout.
- Un seul `pose.py <pret> <data>`, qui passe APRÈS tous les lieux et avant « transport », relançable sans doubler.
- Contrôles : pose deux fois sur une copie (même résultat), flotte.py sans ligne à nous, un seul groupe de bots par lieu comme avant, toutes les portes libres.
