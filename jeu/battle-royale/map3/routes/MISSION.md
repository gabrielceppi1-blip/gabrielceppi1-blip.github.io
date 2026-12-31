# LES ROUTES : de vraies routes, abîmées et bien dessinées (demande du joueur, 29 déc., vers 12 h 30)
Ses mots : « des parcmètres, des places de parking bien dessinées. Les routes, je veux pas forcément des routes ultra plates, mais que ce soit bien fait : par exemple des nids-de-poule. Beaucoup mieux que ça. On est encore qu'au début. »
S = /tmp/claude-0/s/676820219990/scratchpad. Dossier : D = S/equipes/routes (tout s'y écrit).

## Aujourd'hui
Toutes les routes sont des bandes « chaussee rue », « chaussee route », « chaussee chemin », « chaussee paves » (données m2_voies, faites par `nappe` dans rues_vt.py de chaque lieu, et par voirie27.js), peintes par la fonction `peaux` de `ile27.js` (l. 24 et suivantes : bitume, ligne du milieu, usure, eau). Une seule correction là améliore toutes les routes de la map d'un coup.

## Ce qu'on veut
1. **Le bitume** : plusieurs âges (plaques plus sombres ou plus claires bien découpées), fissures en toile et en longueur, rustines, joints de goudron, traces de pneus aux virages et aux arrêts, bords un peu cassés à la campagne, gravillons au bord. Jamais le même motif répété à l'œil.
2. **Les nids-de-poule** : de vrais trous de 4 à 8 cm, bords cassés, fond de gravier, un peu d'eau après la pluie. Sur la campagne 1 tous les 60 à 80 m en moyenne, par petits groupes ; en ville 1 ou 2 par rue. Pas de trou qui fasse trébucher : la marche reste lisse.
3. **Le relief** : route légèrement bombée au milieu, qui suit le terrain sans marche ni bosse sèche, caniveau le long du trottoir en ville.
4. **Les marquages**, nets mais usés par endroits : ligne du milieu, ligne d'arrêt, passages piétons entiers, flèches aux carrefours, bord blanc à la campagne.
5. **Les places de parking** : en ville et devant chaque lieu où des voitures sont garées, vraies cases de 2,5 x 5 m (ou 2,2 x 6 m le long du trottoir), lignes droites, un « P » ou une place livraison par rangée, 1 place handicapé devant l'hôpital, l'école et la gare. Les voitures déjà posées tombent DANS les cases (bouger la case, ou la voiture de moins de 1 m). Écrire la liste des cases dans `D/places.json` : l'équipe du mobilier y met les parcmètres.
Couleur et lumière : gris moyen, chaud au soleil ; pas noir, pas bleu.

## Contraintes
- Fluide sur téléphone : rien de plus lourd qu'aujourd'hui de plus de 5 % ; 3 Mo d'images au plus ; les trous et rustines sont des formes plates ou un dessin dans la matière, pas des milliers d'objets.
- Ne rien changer au terrain, à l'herbe, au ciel ni à la pluie (il les trouve géniaux), ni au tracé des routes.
- Travailler sur une copie du programme (`S/equipes/final/jeu` se lit seulement) ; rendre un `pose_code.py` et un `pose.py`, relançables sans doubler.
- Juger à la visionneuse d'abord (même matière, vraies hauteurs, `vue_sol.py` de rue29) : une rue de ville à pied, un carrefour, un parking, une route de campagne à pied et vue du ciel, une sous la pluie ; planche avant / après.
