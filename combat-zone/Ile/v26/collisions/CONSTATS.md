# Collisions V2.6, constats (parties 1 et 2 ; mesures par programme, pas à l'œil)

## Comment on a mesuré
- Partie 2 : 840 sortes d'objets (partie 1 : 499), sur les deux îles ET les 27 autres maps de la V2.6 (données plus26, places calculées par le plan() du jeu). Chaque objet seul, sol plat, avec le code de collision du jeu chargé dans Node.
- « passe à travers » : surface dessinée (0,5 à 1,6 m, sans feuillage) où le corps entre d'au moins 13 cm, ou poteau même mince. « mur invisible » : arrêt à plus de 45 cm de tout dessin. « pieds enfoncés » : dessus (10 à 50 cm) sans appui à moins de 17 cm.
- « avant » = V2.5 sans nos corrections. Colonnes : exemplaires touchés (avant → après), m² de défaut cumulés. Un arbre de la nature (nature.js) compte pour 1, il y en a des milliers.

## Tableau
| sorte | défaut | exemplaires | m² | exemple |
|---|---|---|---|---|
| arbres/rochers/plantes | passe à travers | 2475 → 2 | 371 → 0 | arbre_b @ile1 108,47 |
| machines/industrie | pieds enfoncés | 335 → 66 | 331 → 30 | palette_seule @quai7 18,-5 |
| maisons/bâtiments | passe à travers | 619 → 104 | 293 → 13 | maison_eta_11 @ile2 234,-186 |
| maisons/bâtiments | pieds enfoncés | 218 → 6 | 156 → 3 | serre @ile1 163,-69 |
| machines/industrie | passe à travers | 197 → 37 | 102 → 14 | barricade @ruines -15,13 |
| clôtures/murets | passe à travers | 45 → 0 | 101 → 0 | balise @ile1 392,-150 |
| conteneurs/bennes/bacs | pieds enfoncés | 105 → 15 | 90 → 7 | bidons @ile2 399,74 |
| arbres/rochers/plantes | pieds enfoncés | 92 → 36 | 60 → 9 | terre_planches @ile2 346,76 |
| jeux/marché/camp | passe à travers | 22 → 1 | 24 → 1 | tente_ind_1 @ile2 -360,-222 |
| conteneurs/bennes/bacs | passe à travers | 80 → 14 | 22 → 4 | sac @ile1 267,127 |
| mâts/panneaux/lampes | passe à travers | 205 → 4 | 15 → 0 | poteau @ile1 -170,213 |
| véhicules garés | passe à travers | 29 → 4 | 15 → 1 | train_couvert @ile2 93,-97 |
| véhicules garés | pieds enfoncés | 61 → 0 | 13 → 0 | cartons @ile1 104,252 |
| escaliers/marches/quais | pieds enfoncés | 2 → 0 | 13 → 0 | quai_ind_1 @ile2 120,-291 |
| jeux/marché/camp | pieds enfoncés | 15 → 0 | 13 → 0 | tente_ind_2 @ile2 -372,-229 |
| clôtures/murets | pieds enfoncés | 30 → 16 | 10 → 4 | sacs_sable @ile1 -104,250 |
| machines/industrie | mur invisible | 23 → 27 | 5 → 5 | helico_geant @base 21,24 |
| bancs/mobilier | pieds enfoncés | 3 → 0 | 4 → 0 | cuisine_camp @ile2 -14,-292 |
| supermarché/étals | pieds enfoncés | 9 → 0 | 3 → 0 | etal_b @ile1 18,27 |
| escaliers/marches/quais | passe à travers | 10 → 2 | 3 → 0 | quai @ile1 338,-170 |
| supermarché/étals | passe à travers | 3 → 1 | 2 → 0 | supermarche @ile2 141,-30 |
| véhicules garés | mur invisible | 1 → 1 | 1 → 1 | auto2_livraison_couche @autre 0,0 |
| mâts/panneaux/lampes | pieds enfoncés | 2 → 0 | 1 → 0 | poteau_couche @ile2 -286,336 |
| bancs/mobilier | passe à travers | 1 → 0 | 1 → 0 | cuisine_camp @ile2 -14,-292 |
| maisons/bâtiments | mur invisible | 3 → 3 | 0 → 0 | grange_atelier @valbrune -34,-63 |
| mâts/panneaux/lampes | mur invisible | 4 → 4 | 0 → 0 | borne_incendie @ile2 173,92 |
| TOTAL | passe à travers | 3686 → 169 | 948 → 33 | |
| TOTAL | mur invisible | 31 → 35 | 7 → 7 | |
| TOTAL | pieds enfoncés | 872 → 139 | 693 → 52 | |

## Fautes cachées de la partie 1, trouvées et réparées
1. Une marche montée puis redescendue ne se remontait plus jamais sur la même ligne (il fallait se décaler de 7 cm). Épreuve à 3,5 et 5,7 m/s : 5 passages sur 5 maintenant.
2. En poussant un mur, si le sol s'en va (vitre, ascenseur, pont), on restait en l'air. On tombe maintenant.
3. Nos boîtes fermaient des étages : caserne (2 exemplaires, 262 m² d'étage perdus), citernes (14, 110 m² de dessus), maison_bourg (14, 45 m²). Chaque boîte est maintenant essayée : celle qui coupe un étage, un escalier ou une pièce est retirée (23 retirées). m² au-dessus de 1,6 m atteints, 252 sortes : 8966 → 8969.
4. Formes calculées sur les anciens modèles d'industrie (changés à 13:30) : refaites sur ceux de la V2.6.
5. Les objets qui n'avaient aucune forme arrêtaient aussi les balles : non, comme avant (le corps seulement).
6. Un robot coincé pouvait repousser le joueur dans un mur mince : par petits pas maintenant, jamais dans un mur.

## Réparé en plus (partie 2)
- 162 poteaux électriques qu'on traversait ; troncs des arbres de la nature (3 côtés : en courant droit dessus on entrait dedans, jusqu'à 153 courses sur 2160 ; tronc rond : 0 sur 21 600).
- Yo-yo de la hauteur en poussant sans avancer : 791 courses sur 55 368 → 80 sur 58 032.
- Ce qui dépasse d'un mur de moins de 45 cm est biseauté, et coin() : pris sur un coin, un montant de porte, les pieds se décalent de 40 cm au plus si la voie est libre ensuite. Glissades le long des murs, clôtures, conteneurs tels qu'ils sont posés : 0,9 % d'accrochages avant, 0,9 % après (1,7 % avec la partie 1 seule).
- Cônes, draps et tout ce qui a moins de 40 cm de haut et moins de 1 m de large : n'arrête personne. Les barrières du balisage (plus de 90 cm) arrêtent.
- Robot contre un mur : il s'écarte le long du mur, sinon le joueur s'arrête. Sortie de véhicule jamais derrière un mur. Gens écartés devant un pick-up (sans dégât).
- Le « 404 » du chargement : la mesure de vitesse de la ligne (ligne.js, page?ligne_cz=…, demandée en HEAD) que le serveur d'essai ne connaît pas. Aucun fichier ne manque.

## À DÉCIDER (règles du jeu, rien changé)
- Les 162 poteaux, les arbres bois_arbre et les balises arrêtent le corps mais pas les balles ni la vue des robots, comme avant. Les rendre durs aux balles : enlever « ||e.nv&&!local » dans shot() (monde.js).
- Véhicule qui heurte quelqu'un : aucun dégât (comme avant).

## Épreuves (page sans dessin, code de la V2.6 + nos corrections, données plus26 ; avant = la même V2.6 sans nous)
| épreuve | avant | après |
|---|---|---|
| portes à pied, sans saut | - | 353/353 |
| lieux atteints par les robots | - | 76, 0 manqué |
| Bataille royale entière, 59 robots | 0 bloqué, 0,9 ms/pas | 0 bloqué, 0 sous le sol, 0 erreur, 1,2 ms/pas |
| 6 petites maps, 60 s chacune | 2 relevés « bloqué > 5 s », 0,49 ms/pas | 0, 0,40 ms/pas |
| courses au hasard sur Montambre, vrai relief | 1835 courses : 10 fois à travers, 4 arrêts sans rien voir, 0 pris | 2516 courses : 0 à travers, 11 arrêts (10 contre du grillage, que la mesure ne voit pas), 0 pris, 0 sous le sol |
| zombies manches 1 à 8, Valbrune et Ligne 13 | Valbrune : 0 bloqué, 0,15 ms/pas | 0 bloqué, 0 erreur, 0,08 et 0,07 ms/pas |
| mémoire des formes | 50,2 Mo | + 2,2 Mo |
| pick-up et quad à 14 m/s contre maisons, poteaux, arbres (222 fois) | 1 entre de 45 cm (maison_val_21) | le même entre de 61 cm, NON réparé ; 0 sinon |
| sorties de véhicule contre une maison (180) | 19 derrière un mur | 0 |
| robot poussé contre un mur (40) | 35 passent derrière | 2 ; joueur jamais dans le robot à la fin (frôle à 0,24 m pendant un pas) |
| 3e personne dos au mur (13 vues utiles) | 0 mur entre la tête et l'œil | 0 |
| gens sous un pick-up (20) | - | 0 encore dedans |
| arme (M4A1) à 45 cm d'un mur | bout du canon 38 cm dans le mur | 3 cm devant, et jamais dedans de 30 cm à 1,5 m (dans le jeu) ; autres canons par calcul seulement ( à 30 cm du mur, un canon de 95 cm entre encore de 10 cm) |

Les temps par pas varient du simple au double selon la charge de la machine : on ne peut pas dire mieux que « du même ordre ».

## Pas réparé / pas mesuré
- Reste au tableau : draps et piquets (voulu), devant des portes (voulu), dessus de citernes (l'accès au toit d'abord), 27 « murs invisibles » d'avant (hélicoptère géant, chaises en plastique, glissière cassée…).
- Marche serrée entre deux objets : 9 courses sur 58 032 finissent coincées (12 sur 55 368 avant) ; le jeu les libère au bout de 1,3 s.
- Wagons qui roulent et autos conduites : leurs formes d'avant. Joueurs entre eux en ligne, amis penchés aux portes : non mesuré.
- Les parties pas encore entrées (lieux, valbrune, deux_maps, beaute…) apporteront des objets sans boîtes : relancer refait.sh après elles.
- Arme près d'un mur : la nouvelle pose (reculée puis tournée) est mesurée mais PAS vue. La première version, vue en image, sortait l'arme de l'écran ; elle est remplacée. L'image suivante est tombée sur « Ta carte graphique a lâché » (dessin par le processeur de la machine d'essai, cause non cherchée). Joints, marches et étages : essais en Node, un objet à la fois ou sur sol plat.
- Le Battle Royale, les zombies et les 6 maps ont tourné avant ce dernier changement d'arme (image seulement) ; Bourg a été rejoué après : 0 erreur.
