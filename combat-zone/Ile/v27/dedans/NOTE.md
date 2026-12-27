# DEDANS (V2.7) : interieurs de Montambre 2. Dossier S/v27/dedans, on n'ecrit que la
## FINI ET PROUVE (27 dec.) : bon a assembler
`modeles/` : 55 pieces neuves (maisons, tours, gare, mairie, chateau, stade, cimetiere) + sapins27, toutes construites avec les MEMES outils (`outils/tout_q.sh`). ETAT 1 pose a 22 h 45 (copie : essai/etat1), essaye dans la page avec le programme de v27/v27 : 412 programmes, 0 rate, 0 erreur. ETAT 2 (chateau, parking, stade ameliores) : voir la ligne ETAT en bas.
### Marche exacte pour l'assembler
1. Programme : copier `neuf/dedans27.js`, `garnir27.js`, `meubles27.js` dans `code/` ; passer `corr.json` ([fichier, avant, apres], 12 retouches) EN DERNIER, apres celles de fluide (verifie sur v27/v27/code : 12 sur 12, avec ou sans fluide) ; esbuild.
2. Pieces : dans `donnees_m2.py`, mettre `v27/dedans/modeles/` puis `v27/dedans/images/` en tete de DIRS, juste apres P. Memes noms que lieux2 et lieux. Plus rien a garder de lieux2 : `zinc_m4` et `coin_m5` sont refaites et bonnes.
3. Sapins : `sapin_n1/n2/n3` pris dans `modeles/sapins27.json/.bin` ; images `dd_*` et `sapin27_*` ajoutees aux fichiers du lien.
   Les points 1 a 3 sont ecrits et essayes dans `outils/essai_jeu.sh` (sur une copie : dedans/jeu, lien S/web/m2d). FLUIDE=1 ajoute les retouches de fluide.
4. OBLIGATOIRE ensuite : effacer data/m2_murs.*, refaire `murs` et `mesure`, puis une partie de bots : les arrets des meubles ont change. Butin : mot pour mot celui d'avant.
## Outils
`tout_q.sh <dossier> <journal>` : tout refaire (20 min + 12 min de reparation) · `repare2.py` : marche d'un homme comparee a l'origine, ote ce qui coupe un chemin ou couvre un butin (`zones.json`) · `fantomes.py` : arrets invisibles · `tris.py` : triangles · `poids2.py` : poids exact contre le livrable 1 · `diag.py` : ou le sol n'est plus atteint · `passe.sh`, `fin.sh`, `planche2.py`. Meubles legers : `node essai/leger2.mjs`.
## Ce qui a change le 27 au soir
- Arrets fantomes : un meuble ote laissait son arret (cinema : escalier bouche, 357 m2 perdus ; gare, guinguette). Corrige dans `plus_d.finit`.
- Meubles des toits des tours : arretaient sans etre dessines ; ils restent maintenant avec la coque (`base272.garde_`).
- Tapis rouge sombre et noir (violets en jeu) remplaces par les clairs de meme taille, vieilles maisons comprises (`garnir27.js`). Longs tapis coupes tous les metres : ils prenaient l'ombre de leurs deux bouts.
- Vieilles maisons : escaliers, cadres, lambris en chene et bois clairs (`dedans27.js`, table N).
- Chateau : pierre claire a la place du moellon sombre, 3 lustres a bougies, tables de banquet, salles remplies par calcul (`lieux_d.comble`). Stade : casiers de couleur, bancs. Parking : 15 vehicules, passages pietons, lumiere baissee de 38 %.
## Defauts connus
- Plus de 35 000 triangles de pres : donjon du chateau (52 000), gares (40 a 45 000), chalet (42 000), pavillon_1 (36 000), tours (murs 27 a 40 000 + l'etage ou l'on est). Le reste est dessous.
- Passage de moins de 90 cm (murs, pas meubles) : arcades_m2 (0,78 m), coin_m3 (0,84 m). Porte arriere d'immeuble_coin : libre (1,20 m), la grille du controle la ratait.
- Pas de partie de bots, pas de tir, pas de mesure de fluidite sur un vrai telephone.
## Sources
Poly Haven, CC0 : Fir Sapling Medium, Laminate Floor 02, Herringbone Parquet, Hinoki Planks. Le reste : dessine par nous, ou meubles et voitures deja dans le jeu.
