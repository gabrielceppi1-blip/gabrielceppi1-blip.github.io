# BATTLE ROYALE : tout ce qu'il a demandé, et l'état sur Montambre 2 (28 déc.)
**joué** = règle jouée sur l'île par le robot (étape `regles_br`, programme fd60c8e1, 0 erreur de page). La mort, les éliminations, l'argent et l'avance de la zone étaient provoqués par le robot pour aller vite. **à prouver** = le code est là, personne ne l'a joué dans cet essai. Pour tout rejouer : `donnees/regles_page.js` de l'équipe, ou `PLAN=regles_br,fondamentaux`.
| Demande (la plus récente gagne) | État | Preuve |
|---|---|---|
| Clic → recherche avec les ms → échauffement 1 min 20 (15 s quand tous sont là), rien ne compte | à prouver | mon essai a regardé trop tard ; le compte à rebours et le retour à zéro sont dans `echauffe.js` |
| Puis l'avion, tout repart de zéro : 100 de vie, 0 plaque, 0 argent | marche | joué |
| 60 joueurs | marche | joué : 59 autres |
| 2 minutes avant la première zone | marche | joué : 120 s, « Première zone dans 2:00 » |
| Parachute : chute, voile, sol | marche | joué |
| **Plaques : une seule pression, les 3 se posent d'affilée** (remplace « touche maintenue ») | **réparé**, marche | joué : 1,4 s, 2,7 s, 4,1 s ; il en reste 2 sur 5 |
| Tirer arrête la pose ; plein = rien de gâché ; ramassées en marchant | marche | joué |
| Aucun gilet | marche | joué au départ ; le dessin de la plaque garde un mot de code « vest », rien à l'écran |
| Soin (touche 4) | marche | joué : 60 → 100 |
| Tuer +100 $, argent par terre ramassé | marche | joué |
| Qui a tué qui, à gauche | marche | joué |
| Un mort laisse ses affaires | marche | joué, mais 1 seul objet vu : ce bot n'avait pas encore d'arme |
| Coffres dans les maisons, tout jaillit, toujours aux mêmes endroits | marche | joué : 292 coffres, 245 places sur 292 reprises au tirage suivant (1 sur 5 manque exprès) |
| 2 ou 3 coffres dorés par ville | marche | joué : 37 pour 15 quartiers |
| Coffres dans chaque quartier | **cassé au château** (NOIR-CORBEAU) | joué : 2 coffres sur les 18 prévus ; cause pas trouvée, étape « château » prête |
| **Butin par terre dans les maisons** | **réparé** | 58 modèles neufs (86 bâtiments) n'avaient aucun butin par terre ; joué : 1 384 objets, 12 à 396 par quartier |
| Couleurs gris à or, l'or rare | marche | joué : « RPK-74M · Commune » ; aucun or par terre |
| 9 shops, 2 hélicos, rien de plus | marche | joué : les 9 s'ouvrent. Leur place : équipe duel |
| Shop : tout s'achète, l'argent baisse | marche | joué : 12 articles sur 12 |
| Largage acheté, avec ses propres armes | marche | joué : tombe à 10 m, M4A1 et M9 |
| Colis qui tombent quand la zone change | marche | joué : 4 colis |
| Largage stratégique, 5 ou 6 colis avec ses classes du multi | à prouver | pas vu dans l'essai (zone trop accélérée) ; étape prête |
| Grenade, mine, missile guidé (touches G, V, 5) | marche | joué |
| Frappe aérienne, hélico d'attaque (touche 6) | à prouver | achetés, mais l'effet n'a pas été mesuré |
| **Contrats : téléphones qui sonnent, 3 missions payées** | **manquait, réparé** | aucun téléphone sur l'île ; 30 posés, 14 sonnent par partie ; joué : 14 sur 14 atteints, 3 missions payées |
| 6 spécialités (touche X) | marche | joué : les 6 |
| **Bornes qui améliorent la spécialité** | **manquaient, réparé** | aucune sur l'île ; 15 posées, 9 par partie ; joué : 9 sur 9, pouvoir amélioré |
| Zone en 6 fois, fin sur terre | marche | joué : 500, 300, 165, 75, 20, 1 m |
| Zone qui prévient, « HORS ZONE », vie qui baisse | marche | joué ; le mur vu de loin n'a pas été regardé |
| 120 fins sans répétition | à prouver | une seule fin jouée |
| Mort → duel, même arme pour les deux | marche | joué (règle seulement ; le bateau : équipe duel) |
| Duel gagné → retour en parachute, tout affiché | marche | joué |
| Duel perdu | à prouver | |
| Éliminé → regarder les autres | marche | joué |
| Bouton RELANCER, puis tout l'affichage revient | à prouver | mon essai cherchait le mauvais bouton, puis la page est morte (mémoire de la machine) ; étape corrigée |
| Victoire : film, puis bilan « 1er » | à prouver ici | déjà prouvé par la partie à 59 bots (`MEMO.md`) |
| Trio : deux coéquipiers, on les relève, on les ramène au shop, ils te ramènent | à prouver | étape `trio` prête, jamais jouée |
| Train qui roule, avec du butin | marche | joué : 8 wagons, 20 objets |
| Hélico et voiture se conduisent | marche | joué : 51 m et 35 m |
| Grande carte (touche M), mini-carte | marche | joué (ouverture seulement) |
| Pas de pause : la partie continue derrière le menu | à prouver | |
| Heure qui défile, pluie parfois | à prouver | |
| **Armes** : dégâts, tête ×2, recharge, raretés, accessoires, munitions | à prouver | aucune ligne propre à Montambre 2 dans ce code : le même que la première île |
| **Déplacements** : course, glissade, saut, escalade, nage, portes | à prouver | même code et même pente limite (1,32) ; seuls l'eau, le sol et le bord de l'île changent |
| **Bots** : atterrir, fouiller, plaques, combat, zone, pas bloqués | à prouver | écarts voulus : 9 lieux de saut au lieu de 6, tireurs postés, routes, tyroliennes |
| Cibles de tir (+50 $) | manque | 42 sur l'ancienne, 0 ici ; il ne l'a jamais demandé, à lui de dire |
| Bateau du duel, place des shops, maisons, meubles, arbres | autres équipes | pas touché |
