# Passage de R (assemblage de la V2.5), 25 déc., 01:50 UTC. S=/tmp/claude-0/s/676820219990/scratchpad
Lire d'abord : `S/v25/ASSEMBLAGE.md` (ordre, qui l'emporte, chiffres), puis ce fichier. Tout est notre propre dessin (village, enseignes, noms).
## Assemblé et prouvé
- `S/v25/assemble.py` → code `S/v25/Final25/`, données `S/plus25/` (liens, plus21 jamais écrit). Dernier passage 01:26 : neuf séries de corrections, toutes posées ; 187 fichiers, 843 Mo ; une seule reprise : `poste_route_ind` (U) touche `maison_val_06` de 1,3 m vers (-187, -184), à reculer de 2 m dans `pret/industrie/ajouts.json`.
- Vallée entière dans le vrai jeu, sans dessin : 59 robots, 4 min, 2,7 ms par pas, `ERR {}` (assemblage de 00:36). Robots : 78 lieux sur 78 atteints, aires de jeux et garages compris.
- Clervallon en vraies images (00:36 à 01:26) : `S/v22/rue/monts/vues/clerv8/` (église, rue, supermarché).
- Vieux Bourg : match entier 100 à 78, `ERR {}`, avec les données de `v22/rue/atelier`, PAS avec l'assemblage (voir essais en cours). Capsule : 22 points de rue sur 22, 6 portes sur 6.
- « Netteté et vitesse » (`nettete.js`) : petite scène, écart au vrai (dB) à 77 % : fixe 26,0, marche 24,7, tourne 25,0 ; plein 100 % ancien 27,3 / 26,4 / 26,5. Pas de traînée derrière un coureur.
## Essais en cours : ne pas y toucher, lire les fichiers (dans S/v22/rue)
- `atelier25/log/vehicules.log` : camions garés, véhicules en l'air, Mo d'images par famille (armes comprises).
- `atelier25/log/bourg.log` : match entier du Vieux Bourg sur l'assemblage. Fin des deux : `monts/log/ronde.fini`.
- `atelier25/log/mesure2.log` puis `atelier0/log/mesure2.log` (2.1) : cinq lieux, mesure juste. Fin : `monts/log/ronde2.fini`.
## Commandes
1. Assembler : `python3 S/v25/assemble.py` (40 à 90 s). **Piège : il échange les dossiers ; jamais pendant qu'une page ou un banc se charge** (404, « Unexpected end of JSON »).
2. Page aveugle (règles, robots, comptes) : `cd S/v22/rue/atelier25; . ./moi.sh; bash S/v15/outils/refaire.sh $DOSSIER; MINI=4500 bash lance.sh <journal> '<essai.js>={json}'` en fond, puis attendre `FINI` dans `log/<journal>.log`. `refaire.sh` après chaque assemblage. 2.1 intact : même chose dans `atelier0`. Essais : `vallee.js`, `lieux.js`, `mesure.js`, `vehicules.js`, `robot_m.js={"m":"mme","carte":"bourg","sec":620,"dur":0}`.
3. Vraies images d'un quartier : `cd S/v22/rue/monts; bash passe.sh <journal> <vues> x=150 y=45 r=95 tex=1 ombre=2048 lisse=2` en fond ; vues dans `vues.json` (p, v en est, nord, hauteur) ; images dans `vues/<journal>/`, état dans `log/<journal>.txt` et `.banc`. Compter 2 à 3 min par image, 3 à 4 Go. Il attend son tour (`S/v15/ouvre.lock`, partagé par toutes les équipes) et 5,2 Go.
4. Banc du Vieux Bourg (Ile2, pas l'assemblage) : `S/v22/rue/ouvre.sh w=800 h=450 tex=1`, port 9960 ; après ouverture `X.m.rue.userData.miroir()`.
5. Enlarger seul : `bash S/v22/rue/net.sh images cas=fixe,marche,tourne,passant m=0,2,3` → `log/net.txt`.
## Pièges
- « Target crashed » = tuée par manque de mémoire (`dmesg | grep -i killed`), pas une faute du code. Une seule page à moi à la fois. `tex=2` prend 4 Go : la carte logicielle déplie les images comprimées.
- Une page sans dessin ne met pas à jour ce que le dessin choisit : niveaux des voitures (yeux du joueur) et `T.LOD` des sols. `mesure.log` compte donc trop de triangles ; seul `mesure2.log` est juste.
- `liaisons.json` est appliqué après la copie des modules, puis `relecture/corr_relecture.json` en tout dernier. Une ligne reprise dans `liaisons.json` doit être mise dans `REPRIS` (assemble.py).
- Une matière nouvelle s'ajoute dans `S/v25/neuf/peaux25.js`, nulle part ailleurs.
- Mes sources : `S/v22/rue/neuf/{rue,vitres,sol_rue,nettete}.js` ; copier dans `S/v22/pret/` après changement. Mes crochets : `S/v22/rue/corr*.json` ; relancer `python3 S/v22/rue/pose.py` pour refaire `corr.json`.
## Chiffres (mesure.log, triangles trop hauts pour la nouvelle)
| Lieu, vue courante | dessins 2.1 → V2.5 | triangles 2.1 → V2.5 |
|---|---|---|
| Clervallon, rue | 958 → 1275 | 1,16 → 1,49 M |
| Clervallon, sud | 833 → 1148 | 0,91 → 1,55 M |
| Port-Méral, quai | 730 → 1142 (1,56 fois : au-dessus de 1,5) | 0,98 → 1,12 M |
| Aciérie | 814 → 1137 | 1,08 → 1,26 M |
| Station | 714 → 1036 | 0,91 → 1,14 M |
Pas de jeu 0,58 → 0,79 ms. Images 346 → 685 Mo à un octet le point (estimation), formes 354 → 708 Mo, mémoire de la page 1440 → 2620 Mo. Mémoire de carte vraie en Battle Royale : PAS mesurée.
## Reste à faire, dans l'ordre
1. Lire les trois journaux ci-dessus. `remplace.json` de M2 (01:30) et armes finales de W : relancer `assemble.py`, puis `vallee.js` et `lieux.js`. Montambre entier : 03:30 UTC.
2. Entrer dans les petites cartes sur le nouvel assemblage (la relecture l'a fait sur celui de 01:07 : 26 sans faute, Vieux Bourg vide, réparé depuis).
3. Dessins de Port-Méral : trouver ce qui n'est pas regroupé.
4. Mémoire de carte sous 2,6 Go. Si trop : moitié pour les images des armes au sol et des autres (demande de W et du coordinateur). La copie des formes rendue après envoi (`shape`, liaisons.json) n'est pas encore vérifiée dans une page qui dessine.
5. Lourdes de près : supermarché 345 000 triangles, station Corvanne 88 000, garage 69 000, wagon 50 000, loco 36 000 : l'intérieur seulement de près.
6. Images du pick-up conduit, dehors et du siège : pas faites (demande de V).
7. Églises neuves de M (`eglise_val_01/02`, `chapelle_val_01/02`) vides : celles de O restent jusqu'à ce que leur paquet ait `garni` ou `meuble`.
8. Ombres proches plus fines sur les choses immobiles : pas commencé. Chargement par quartiers : pas commencé.
## Fautes connues ou jamais vérifiées
- « Équilibré plus rapide que le 2.1 à 100 % » : NON mesuré, la carte logicielle ne le dit pas. Descente automatique sous 55 images/s : écrite, jamais vue marcher. Reprise du réglage dans le menu : assemblée, pas essayée.
- Lumière du soir (vitres, lampadaires, `VIE.lampes`) et poussière dans les rayons : codées, jamais vues dans l'assemblage. Fumée des deux cheminées et feuilles au vent du Vieux Bourg : jamais vues de près.
- `accroche()` pose fleurs, boîtes aux lettres et lampes sur les maisons de la vallée : vu sur une vue seulement.
- Vitres de la vallée : reflet du ciel seulement, pas de la rue.
- Tout-terrain de (-211,67 ; 250,3) : sur le tablier du pont, comme en 2.1, déduit des lampadaires voisins. `camion` : le paquet du film gagne ; remplacement par ceux de V à confirmer dans `vehicules.log`.
## Ce que je ferais autrement
Assembler dès la première heure et n'essayer que l'assemblage ; un seul essai long en fond par question, lu une fois ; mesurer par les yeux du joueur dès le début ; un verrou aussi sur l'assemblage.
