# Gilets, règle du butin, caisses contre les murs : reprise (26/12). S=/tmp/claude-0/s/676820219990/scratchpad
Deux lots, dans cet ordre : `v26/butin` (A gilets + B règle du butin, peut partir seul) puis `v26/caisses` (C pièces rangées ; demande `butin`). Dans PARTS de assemble26.py, après 'collisions' : `'butin':P('butin'),'caisses':P('caisses'),`. Avec « fluide » : laisser de côté ses deux textes de regles.js sur `scatter` (ce code n'existe plus : un tirage prend 3 ms au lieu de 94).
## Fini et prouvé (page aveugle, 25/12, sur A+B)
- 200 parties tirées : 341 coffres par partie sur 427 emplacements toujours les mêmes (avant : 8 520 endroits différents en 40 parties) ; 20 % d'emplacements vides ; 1 en cabane, 2 par maison (1,59 en moyenne), 3 à 5 dans un grand bâtiment.
- Légendaires : 47 par partie (40 à 54), 2 ou 3 par ville ou grand lieu (moyenne 2,5 ; moins là où deux lieux se touchent : LA CENDRÉE, TRAVAUX DES GRANGES 0,6) ; 1,33 % par hasard dans un coffre ordinaire. Armes des coffres : gris 18, vert 32, bleu 26, violet 12, or 12 %.
- Contenu (17 207 coffres ouverts, 5,8 objets chacun) : argent 30 %, plaques 23 %, armes 22 %, munitions 17 %, soins 9 %. Gilets ou sacs : 0 (avant : 2 794 en 40 parties).
- Pose des coffres jugée sur les vrais murs (`outils/juge.py`) : mal posés 99 % avant, 2 % après (platesformes sans mur).
- Meubles, par calcul : 332 caisses sur 515 décollées du mur, 327 recollées, 4 enlevées, 1 laissée ; passages de moins de 1 m : 116 avant, 36 après (environ 13 viennent des murs eux-mêmes) ; 508 pièces changées dans 109 maisons.
- Petites maps, LIGNE 13, Valbrune, par calcul : 178 caisses basses mal posées ; 130 contre un mur ou en rang, 29 enlevées, 19 laissées ; les abris voulus n'ont pas bougé.
## Écrit, SANS preuve en jeu
- A+B : ouvrir chaque coffre de face et pas à travers le mur (`ouvre.js`), Battle Royale entier et part des robots (`br_c.js`), zombies avec l'achat « Plaques pleines » (`zomb.js`). Essai « lot1 » lancé puis arrêté : lire `atelier/log/lot1.log`, ce qui y est écrit compte, le reste est à refaire.
- C : la page s'ouvre (32 s) depuis qu'une pièce enlevée est mise 60 m sous terre ; avec une échelle de 0,001 elle ne s'ouvrait jamais. Aucune partie jouée. Placard de cuisine remis (`data/plus_dedans_meubles`), jamais vu. `caisses_dehors.js` jamais chargé dans une page.
- Aucune image regardée, ni avant ni après. À deux joueurs : pas essayé (l'hôte envoie la liste des coffres, les dorés se calculent sur cette liste).
## Fichiers
- butin : `corr.json` (écrit par `corr_fait.py`, 45 textes, chacun trouvé une fois dans Final26 le 26/12), `neuf/coffres_places.js` (217 modèles, meubles d'avant).
- caisses : `corr.json` (6 textes), `neuf/coffres_places2.js` (places dans les pièces rangées), `neuf/rangement.js`, `neuf/caisses_dehors.js`, `data/plus_dedans_meubles.{json,bin}`. Mesures : `tmp/range.json`, `tmp/places0.json`, `tmp/places.json`, `tmp/dehors2.json`.
- outils : `ranger.py [modèle]` range et donne les places (maison meublée), `tout.py [modèle]` places seules, `passages.py`, `restes.py`, `dehors2.py`, puis `ecrire2.py`, `ecrire.py`, `ecrire3.py`. Nouvelle maison : ranger.py, ecrire2.py, ecrire.py.
## Pour finir
1. `cd $S/v26/butin && python3 corr_fait.py` ; `cd ../caisses && python3 corr_fait.py` (0 mauvaise attendue).
2. `bash $S/v26/caisses/essai.sh butin` puis `cd $S/v26/caisses/atelier && bash $S/v25/tour.sh 5 bash lance.sh lot1 'tirage.js={"n":200,"pos":6}' 'ouvre.js={}' 'br_c.js={"ms":520000}' 'zomb.js={}'` ; journal `log/lot1.log`, « FINI » à la fin.
3. `bash $S/v26/caisses/essai.sh` (les deux lots), même commande avec le nom `lot2` et `'dehors.js={}'` en plus ; `python3 ../outils/juge.py log/lot2.log .70 x`.
4. Images : `bash $S/v25/tour.sh 8 bash photos.sh apres '{"m":"maison_val_01"}' '{"m":"maison_fer_01"}' …` ; avant : `photos.sh avant avant '…'` ; huit pièces, dans `vues/`.
Une seule page à la fois sur ce dossier (port 8793). Fermes, manoir, chalets : `v26/fermes/NOTE.md`, gardés pour MONTAMBRE 2.
