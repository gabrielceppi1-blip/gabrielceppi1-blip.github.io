# Collisions V2.6, constats (mesures par programme, pas à l'œil)

## Comment on a mesuré
- Chaque objet seul, sol plat, échelle 1, avec le code de collision du jeu (monde.js, solide.js, jeu.js) chargé dans Node. 499 objets placés sur les deux fichiers de placement (Île 1 et Montambre).
- « passe à travers » : surface dessinée (0,5 à 1,6 m, sans feuillage) où le corps peut entrer d'au moins 13 cm. « mur invisible » : arrêt à plus de 45 cm de tout dessin. « enfoncés » : dessus d'une marche/dalle (10 à 50 cm) sans appui à moins de 17 cm.
- Colonnes : exemplaires touchés (avant → après), m² de défaut cumulés.

## Tableau (le pire d'abord)
| sorte | défaut | exemplaires | m² | exemple |
|---|---|---|---|---|
| arbres/rochers/plantes | passe à travers | 1584 → 0 | 176 → 0 | arbre_b @ile1 108,47 |
| maisons/bâtiments | passe à travers | 247 → 79 | 155 → 14 | serre @ile1 163,-69 |
| clôtures/murets | passe à travers | 32 → 10 | 92 → 1 | balise @ile1 392,-150 |
| maisons/bâtiments | pieds enfoncés | 124 → 63 | 90 → 25 | serre @ile1 163,-69 |
| machines/industrie | pieds enfoncés | 41 → 21 | 40 → 18 | heliport @ile1 286,60 |
| conteneurs/bennes/bacs | pieds enfoncés | 13 → 4 | 28 → 7 | citerne_couchee @ile2 295,-64 |
| machines/industrie | passe à travers | 34 → 7 | 27 → 1 | balisage @ile1 184,200 |
| jeux/marché/camp | passe à travers | 16 → 3 | 17 → 0 | tente_ind_1 @ile2 -360,-222 |
| arbres/rochers/plantes | pieds enfoncés | 23 → 14 | 14 → 7 | terre_planches @ile2 346,76 |
| conteneurs/bennes/bacs | passe à travers | 51 → 0 | 14 → 0 | sac @ile1 267,127 |
| escaliers/marches/quais | pieds enfoncés | 2 → 2 | 13 → 4 | quai_ind_1 @ile2 120,-291 |
| jeux/marché/camp | pieds enfoncés | 11 → 6 | 9 → 2 | tente_ind_2 @ile2 -372,-229 |
| clôtures/murets | pieds enfoncés | 19 → 9 | 7 → 3 | balise @ile1 392,-150 |
| véhicules garés | pieds enfoncés | 22 → 19 | 5 → 4 | cartons @ile1 104,252 |
| véhicules garés | passe à travers | 8 → 0 | 4 → 0 | wagon_voyageurs @ile2 80,-98 |
| bancs/mobilier | pieds enfoncés | 2 → 2 | 3 → 1 | cuisine_camp @ile2 -14,-292 |
| escaliers/marches/quais | passe à travers | 10 → 2 | 3 → 0 | quai @ile1 338,-170 |
| supermarché/étals | pieds enfoncés | 7 → 4 | 2 → 1 | etal_a @ile1 17,22 |
| supermarché/étals | passe à travers | 3 → 1 | 2 → 0 | supermarche @ile2 141,-30 |
| mâts/panneaux/lampes | passe à travers | 4 → 0 | 1 → 0 | pylone @ile2 84,335 |
| bancs/mobilier | passe à travers | 1 → 0 | 1 → 0 | cuisine_camp @ile2 -14,-292 |
| mâts/panneaux/lampes | pieds enfoncés | 1 → 1 | 0 → 0 | poteau_couche @ile2 -286,336 |
| maisons/bâtiments | mur invisible | 1 → 1 | 0 → 0 | isba @ile1 -324,132 |
| mâts/panneaux/lampes | mur invisible | 1 → 1 | 0 → 0 | borne_incendie @ile2 173,92 |
| clôtures/murets | mur invisible | 0 → 10 | 0 → 6 | - |
| arbres/rochers/plantes | mur invisible | 0 → 4 | 0 → 0 | - |

## Marche contre chaque objet (8 directions, 3 décalages, 3,5 / 5,7 / 9 m/s ; avant → après)
- coincé sans pouvoir repartir : 1 objets/1 courses → 0 objets/0 courses
- hauteur qui fait le yo-yo en poussant : 152 objets/662 courses → 157 objets/668 courses
- finit à plus de 70 cm sans sauter (les maisons à étage/plancher comptent aussi) : 80 objets/289 courses → 90 objets/297 courses

## Réparé (partie 1)
1. On passe à travers : boîtes ajoutées là où le dessin les demande, dans un arbre à part (collision_formes.js) ; balles et vue des robots ne les lisent pas.
2. Pieds enfoncés dans marches, dalles, seuils : dessus ajoutés (même fichier).
3. Objets sans aucune collision (arbres bois_arbre, balises, cônes du balisage) : en ont une.
4. Arme qui entre dans les murs : reculée et baissée près d'un mur, sauf en visée (collision_arme.js). Image seulement.
5. Robot/zombie poussé dans un mur par le joueur : il glisse le long, ou reste (ia.js).

## À DÉCIDER (règles du jeu)
- Couvert : balles et vue des robots inchangées (les boîtes ajoutées sont dans un arbre à part qu'elles ne lisent pas). En revanche des choses qu'on traversait arrêtent maintenant le corps (toiles de tente, filets de but, hérissons, troncs, cônes, balises), joueur comme robots.
- Cônes (50 à 70 cm) : les garder durs, ou les laisser traversables ?
- Joueur qui pousse un robot coincé contre un mur : il le traverse (choisi pour ne jamais boucher une porte). Garder ?
- Vitesse, dégâts : rien changé.

## Pas réparé / pas mesuré
- Reste : voir la colonne « après » (surtout seuils et dalles des maisons, héliport, portes exclues exprès sur 1 m devant et derrière).
- Le yo-yo en poussant contre certaines formes (églises/chapelles, phare, tentes) existe avant comme après : non réparé (un premier essai de correction le faisait empirer).
- Non mesuré : jonctions entre deux objets, objets posés sur une pente, les 6 petites cartes, véhicules conduits contre maisons/poteaux/gens, sortie de véhicule, caméra à la 3e personne (lu seulement : elle lance déjà des rayons), amis penchés aux portes, joueurs entre eux en ligne, mémoire réelle et temps d'un pas dans le navigateur.
- Aucune image regardée : le recul de l'arme n'a pas été vérifié à l'œil.

## Épreuves (page aveugle, avec les corrections finales)
- Portes : 353/353 sans saut. Lieux : 76 atteints, 0 manqué (le script en compte 76, pas 78). Bataille royale : 59 combattants jusqu'au dernier, 0 robot bloqué (relevé toutes les 120 s), 0 sous le sol, 0 erreur, 0,7 ms par pas (non comparé à avant).
- Non faits : les 6 petites cartes, les zombies manches 1 à 8. Un message « 404 » au chargement, origine non cherchée.
- Triangles de collision (un exemplaire par objet, mesure Node) : 1 649 441 → 1 665 201 (+1 %, moins de 1 Mo estimé). La mémoire du jeu n'a pas été mesurée.
