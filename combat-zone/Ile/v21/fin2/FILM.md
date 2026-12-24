# Filmer la grande fin n° 2 (banc de A)
**Une commande** (dans S/v21/fin2) :
```
bash filme.sh w=1280 h=720                 # tout le film, 24 images/s → film/1280x720/00000.jpg …
bash filme.sh w=960 h=540 plans=armee,essaim   # quelques plans seulement
bash filme.sh w=960 h=540 de=480 a=600     # images 480 à 599
```
- On peut l'arrêter et la relancer : les images déjà là ne sont pas refaites, le plan commencé est revécu sans être dessiné puis continue. Si la page se ferme (mémoire), elle se rouvre toute seule (60 fois au plus).
- Deux ou trois à la fois se partagent les plans (un plan = un seul ouvrier, `film/<taille>/prises/`). Chaque page : ≈ 2,5 à 3 Go.
- Autre carte : `carte=valbrune vers=valbrune`. À plusieurs (textes au pluriel) : `amis=1`. Film n° 1 au même banc : `fin=1`.
- Réglages : `lisse=2` (bords lissés, 0 = plus vite), `textures=1`, `petit=0` pour les images entières du jeu (plus de mémoire), `ombre=4096`, `pres=2048`.
- À la fin il dit `TERMINE`. Puis : `ffmpeg -framerate 24 -i film/1280x720/%05d.jpg -i S/v21/materiel/pret/<mélange>.mp3 -c:v libx264 -crf 20 -pix_fmt yuv420p -shortest film.mp4`
- Si les sources changent, vider les images du plan touché : numéros = DEBUT×24 (neuf/finale2_plans.js).

**Images fixes** : `bash relance.sh` ouvre le banc (port 9900), puis `bash voir.sh debout,armee 0.2,0.5,0.9` monte src/, recharge le film dans la page et fait vues/v.jpg ; `bash ph.sh nom '({de:[…],vers:[…],f:60})'` = photo libre.

**Secondes par image** (machine très chargée, 4 à 5 bancs ouverts à la fois) : 640×360 ≈ 2 à 6 s avec `lisse=0 textures=0 ombre=2048 pres=1024`, ≈ 20 s avec `lisse=2 textures=1 ombre=4096` (mesuré sur 9 images de debout). 960×540 et 1280×720 : pas mesurés (arrêté faute de temps) ; le banc doit être seul sur la machine.
