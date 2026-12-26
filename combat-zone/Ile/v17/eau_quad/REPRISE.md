# eau_quad (nage, plongée, quad) : reprise
Début : 14:49 UTC le 23/12. À rendre au plus tard à 16:39 UTC.
## Fait et vu marcher
- neuf/nage.js, neuf/quad.js, crochets.py (perso, monde, regles, coffres, gestes, ia, reseau, jeu), f/plus_quad.*, f/anim_eau.*, f/quad_*.mp3, f/eau_*.mp3, f/souffle_eau.mp3, f/bulles.mp3, credits.txt. `refaire.sh` passe ; mes crochets vont dans n'importe quel ordre avec tir, film_br, chasse, carte2, vue3, packs (`bash essais/tous.sh eau_quad vue3 carte2 tir film_br chasse packs`).
- Fabrique : neuf/plus_quad.py (dl/quad/q.glb), neuf/gestes_eau.py (mouvements), dl/faire_sons.py (sons).
- Page aveugle, île et Montambre : nage, crawl, plongée, sortie de l'eau partout, échelles, coffres au fond, parachute dans la mer, noyade, balles (0,6 m : la moitié ; 3 m : rien), quad (vitesse, glisse, choc, saut, moteur noyé dans le lac), robots en quad, ami robot derrière, spectateur, quitter : rien ne reste. À DEUX JOUEURS (essais/deux.js) : on voit l'autre nager, monter à deux, changer de conducteur : 0 erreur.
- Images sans le jeu : `node banc/b.cjs banc/e12…json vues/x.jpg` (12 s). Vraies images : `bash essais/photos.sh m2|ile [noms]` (vrai Chrome, place « plein »), vues/m2_*.jpg, vues/ile_*.jpg.
## Rendu le 23/12 à 16:11 UTC. Rien en cours.
- Affichage du souffle déplacé (essais/hud.js : aucun chevauchement de 800x450 à 3440x1440).
- Eau : les bras se voient juste sous la surface (feuille banc/e13.json, avec la vraie eau des deux maps : banc/eau_vraie.js).
- PAS REVU dans le vrai jeu depuis ces deux dernières retouches (pas de place « plein ») : refaire `bash essais/photos.sh m2 nage_brasse nage_crawl fond`.
- Ordre des crochets : packs après vue3 et carte2 (ils touchent les mêmes mots) ; les miens vont partout.
