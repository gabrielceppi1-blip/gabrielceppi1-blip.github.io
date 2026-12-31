# BATTLE ROYALE
60 joueurs, solo, équipe, Trio (`trio.js`). Clic → recherche avec les ms pendant le chargement → échauffement 1 min 20 (15 s dès que tout le monde est là ; rien n'y compte) → avion. 2 min avant la première zone. Règles : `regles.js`. Zone : `front.js`, 120 fins sans répétition (`fins.js`). Mort : duel, regarder, bouton **RELANCER** (ce mot-là). Victoire : film `sacre.js`.
## Décisions
- Armes par terre et dans les coffres ; couleurs gris à or ici seulement. Coffres **toujours aux mêmes endroits** (2 par maison, collés au mur), contenu au hasard, légendaire 1 à 2 %, 2 ou 3 par ville. Aucun gilet. Ses propres armes : seulement dans les largages, avec ses classes du multi (`largages.js`).
- La zone se voit de loin et prévient. « Qui a tué qui » à gauche. Pas de pause.
- On entre dans la majorité des bâtiments (touche E).
- L'ancienne Montambre (`rue.js`, `villages.js`…, une partie de `monde.js`) : **remplacée par Montambre 2 dès que celle-ci est finie, puis totalement supprimée** (V2.7 ou V2.8, 28 déc.). On n'y répare plus rien. `monde.js` sert aussi à Montambre 2, au multi et aux zombies : on n'enlève que ce qui ne sert qu'à elle.
- **Shop (30 déc., jamais joué)** : écran `marche.js` (panneau à gauche ; E achète, F ou Échap ferme), règles `ravitaille.js` (rayons, promotion −30 %, stock 1 missile et 1 hélico, bots, signe, boussole).
- **Événements publics (30 déc., jamais joués)** : `evenements.js`, 1 ou 2 par partie, annoncés 15 s avant : soldes −50 %, réassort des coffres, convoi d'or, retour au combat, brouillard. Textes, durées et seuils dans `TABLE` et `REGLES` ; rien en visite ni en ligne.
- Contrôle : `node jeu/battle-royale/essai_evenements.mjs` ; en vraie partie : étape `evenements` (`cz.BR.EV.annonce('convoi')` en déclenche un).
- Contrôle : `node jeu/battle-royale/essai_shop.mjs <dossier jeu>`. Prix dans `GOODS` (`regles.js`).
- **Annonces (30 déc., jamais jouées)** : `say(texte, secondes, rang)` passe par `annonces.js`, une à la fois, 2,5 s s’il y en a d’autres. Rang 1 normal, 2 zone et duel (passe devant), 3 compte à rebours (tout de suite). La mort dit l’arme et la distance (`die`). Contrôle : `node jeu/battle-royale/essai_finesse.mjs`.
- **Repères du joueur (30 déc., jamais joués)** : `repere_joueur.js`, touche W (`KeyZ`), molette cliquée, croix gauche, bouton REPÈRE au doigt ; deux appuis = ennemi. Sortes et durées dans `SORTES`, délais dans `REGLES`. Les équipiers robots obéissent par `AI.S.ordre` (ia.js). La marque de la grande carte (`MQ.but`) devient un repère. Rien n’est envoyé en ligne. Contrôle : `node jeu/battle-royale/essai_ping.mjs` ; vraie partie : étape `ping`.
- Reste : station militaire à la place de `shop_etal`, 3 étals loin de leur shop, places à vérifier.
## MONTAMBRE 2 (la seule île depuis la V2.7), plan validé : `combat-zone/Ile/v27/plan/PLAN.jpg`
- 15 quartiers, 152 portes, train de 3,2 km et 8 gares, 8 tyroliennes, dont deux qui montent, château, stade, port, neige, lac. L'heure avance, chaque partie commence à une heure différente, parfois la pluie, nuit toujours lisible.
- `ile_m2.js` pose l'île dans le jeu, `ile27.js` la dessine, `m2j_*.js` : zone, train, tyroliennes, bots, carte ; `terrain27.js` sol ; `voirie27.js` routes et rails.
- Prouvé : partie entière à 59 bots, victoire d'un robot (film, puis menu, puis nouvelle partie), 0 erreur ; toutes les portes s'ouvrent ; train ; 10 trajets de tyrolienne sur 10.
- Refaire les données de l'île : voir `outils/MEMO.md`, « Atelier de l'île ».
## Reste
Poser les intérieurs et le château meublés (`en-attente/`) ; 171 objets enfoncés de 15 à 45 cm, 13 qui flottent ; côté est du château trop raide ; passages de moins de 90 cm dans immeuble_arcades_m2 et immeuble_coin_m3 ; gel de 3,6 s à l'atterrissage sur la machine d'essai.
