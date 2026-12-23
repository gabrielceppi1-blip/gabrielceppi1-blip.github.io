# eau_quad (nage, plongée, quad) : reprise
Début : 14:49 UTC le 23/12. À rendre au plus tard à 16:39 UTC.
- 14:55 : sources lues (jeu.js, monde.js, perso.js, gestes.js, ia.js, reseau.js). Rien d'écrit encore.
## Ce que j'ai compris
- L'eau est à la hauteur 0 sur les deux maps (W.sea, W.terrain<0). jeu.js walk() a déjà un « wet » (flotte à -1.28, touche le fond si peu profond). ia.js : wall=1 si terrain<-.7 (les robots évitent déjà l'eau profonde).
- Voitures : jeu.js lignes 139 à 200 (cars, plant, drive, bump), offer(), leave(), draw(), tick() ; reseau.js carsOut/carsIn/carsMove, theirs() (a.hidden si ride).
- Plan : neuf/nage.js, neuf/quad.js, f/plus_quad.* (modèle), f/anim_eau.* (mouvements : nage, conduite), sons mp3 libres.
