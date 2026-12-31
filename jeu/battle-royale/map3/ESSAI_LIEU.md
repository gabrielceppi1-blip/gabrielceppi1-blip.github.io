**28 déc., 11 h 05, ordre du joueur : CE FICHIER SERT À LA FIN.** Plus d'essai en jeu par lieu. Pendant la construction, seulement la dernière partie (« rien ne flotte »), qui se calcule sans le jeu. Les gros essais avec bots se feront une fois toute la map posée.

# AVANT DE RENDRE UN LIEU : l'essayer avec des bots, réparer, puis le mémo (ordre du joueur, 28 déc.)
Une équipe ne rend plus un lieu « jamais essayé ». Dans l'ordre : construire → poser sur une copie → photos → **essai avec bots** → réparer tout de suite → 2e essai → mémo.
**L'essai (environ 5 min, pas une partie entière)**, sur ta copie avec le programme de `S/equipes/final/jeu` et tes données préparées (`construire.sh --attente --interieurs`, puis `publier.py --normal --liste fichiers.json` SANS --en-ligne). Copier d'abord dans ton jeu `outils/essai.sh` et `outils/etapes/lieu_bots.cjs` de `S/equipes/final/jeu` :
`bash S/v25/tour.sh 5 env LIEU="VERTIGE" METIER=decor VIDE=1 HASH= PORT=<le tien> EQUIPE=v26/<toi> bash jeu/outils/essai.sh b1 lieu_bots` puis `tail -40 jeu/sortie/b1.log`.
24 bots se battent 2 min dans le lieu ; puis un joueur essaie chaque porte, chaque coffre et 60 endroits. Le journal donne le bug et sa place (x, y de la map).
**Les bugs habituels, à chercher et réparer soi-même** :
1. Bots bloqués (escalier trop raide, marche de plus de 35 cm, passage de moins de 1 m, meuble devant une porte, points de bots coupés du reste).
2. Trous : on tombe à travers un plancher, une rampe ou un toit ; on passe sous le sol.
3. Murs invisibles, ou murs que l'on traverse ; balles arrêtées par du vide, ou qui passent dans un mur plein.
4. Objets qui flottent ou s'enterrent ; terrain ou herbe qui dépasse d'un plancher.
5. Portes qui ne s'ouvrent pas, s'ouvrent dans un mur ou bouchent le passage ; coffres qu'on ne peut pas prendre.
6. Échelles et escaliers qui ne mènent nulle part ; toit d'où on ne redescend pas ; eau d'où on ne sort pas.
7. Images manquantes (surfaces grises, blanches ou violettes ; page qui reste au menu) : `fichiers.json` pas complété.
8. Sol trop sombre ou lisse (lire `S/equipes/vertige/SOL.md`), lettres à l'envers, vraie marque lisible, même objet répété côte à côte.
9. Longues lignes de tir au sol (plus de 45 m), endroits sans abri.
10. Véhicules coincés à l'entrée, train ou route coupés par un objet.
11. Plus de 600 dessins ou de 1,5 million de triangles, programme graphique fabriqué pendant le jeu.
**Mémo (NOTE_FIN.md)** : ajouter une ligne « Essai bots : tant de bugs trouvés, tant réparés, reste … ». Un défaut de l'outil lui-même (il se trompe) se note, on ne maquille pas le résultat.
Limite élargie : 10 étapes de plus que ta mission pour cet essai et ses réparations.

## Avant les bots : rien ne flotte (28 déc., le joueur l'a vu sur le port)
- `S/blender/env/bin/python S/equipes/final/flotte.py <pret> NOM-DU-LIEU` (12 s, sans verrou) : liste tout objet qui flotte, a un bout dans le vide ou s'enfonce. **Corriger chaque ligne FLOTTE et VIDE** (sauf ce qui pend exprès : crochet de grue, passerelle, bateau). Le jeu ne sait pas pencher un objet : dans une pente, aplanir le sol dessous avant de poser les nappes, ou poser l'objet ailleurs.
- Un véhicule a des roues noires ou en métal, jamais marron ; un wagon a ses rails. Regarder chaque modèle neuf de près, sous et derrière.
- **Coffres et butin : ne plus en poser.** `final/butin_lieux.py` les place tout seul dans chaque lieu fini (au sol, contre un mur, joignables), à partir des points de bots. Il faut donc de bons points de bots, aussi à l'intérieur et aux étages.
- Un bâtiment qui a des portes se pose avec l'échelle : `[x, y, z, tour, 1]`, sinon ses portes sont invisibles.
