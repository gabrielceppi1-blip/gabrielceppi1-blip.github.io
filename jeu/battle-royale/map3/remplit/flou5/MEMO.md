# flou5 (30 déc., 14 h 55) : flou de près, chapiteau, gradins
1. **À brancher juste après `dessin4/pose_dessin.sh`, avant donnees3** : `pose_flou.sh <pret> <data>` (1 s, relançable). Ligne `REFUS …` = pièce absente ou changée, laissée telle quelle ; le reste passe, code 0. Essai : `python3 verif_pose.py` (6 cas, copies de `avant/`).
2. **Code** : `proche()` dans `graphismes/code/murs2.js`, appelée par `kit.js` (skin) et `monde.js` (material). À moins de 9 m, si l'image a moins d'environ 200 points/m : contours refaits + grain de `usure_b`, accroché à l'objet. Essai : `./programme.sh` (compile avec three 0.170, compte programmes et images lues).
3. Les matières `ind_` autres que `ind_tv_`, `ind_im_…` avaient DÉJÀ un grain (peau `mur2`). La mesure « floue » de dessin4 ne voit que l'image, jamais ce grain.
4. **Images** : `images5.py` remet le détail de la source sans changer les couleurs ; sources par `cherche_sources.py`. `avant.json` = empreinte de l'image remplacée.
5. **Reste** : phare (15 points/m), cuve à gaz (22), distributeur (13), citerne (17) : dessin toujours mou sous le grain, il faut une image refaite. Rayon de chips laissé : la source montre des noms de marques.
6. Piège : `final/etat` bouge ; copier vraiment (`cp -L`) avant de mesurer. `vue5.py` refait le calcul en numpy, sans la lumière ni la peau `mur2` du jeu.
