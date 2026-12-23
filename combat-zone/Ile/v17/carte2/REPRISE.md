# Reprise de « carte2 » (deuxième map du Battle Royale, MONTAMBRE). À lire avant tout, puis LISEZMOI.md.
Repris le 23/12 à 14:04 UTC sur la V1.6 finie (v17/commun). À rendre au plus tard à 15:54 UTC.

## POUR FAIRE JOUER DES ROBOTS SUR LA MAP 2 (réponse à MESSAGE.txt de 14:35)
La map est choisie par `localStorage.cz_ile` ('2' = Montambre, '1' = l'île), lu AVANT que le jeu charge. Le plus simple : mon atelier le fait tout seul.
    mkdir -p <dossier à vous>/essais ; cp -r /tmp/claude-0/s/676820219990/scratchpad/v17/carte2/bis/Ile <dossier>/Ile ; ln -s /tmp/claude-0/s/676820219990/scratchpad/v17/carte2/f <dossier>/f
    export DOSSIER=<dossier> PORT=<port libre> AT=/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/outils/at.sh
    GENRE=aveugle bash $AT ouvrir ; bash $AT neuf mode=solo            # map 2 ; `neuf ile=1 mode=solo` pour l'île
    bash $AT run essais/robot.js s=95 'args={"m":"solo","seed":3,"sec":1800,"ms":80000,"vie":55}'
bis/Ile est la dernière copie qui marche (10 parties de robots entières à 14:13, 2 parties de bots suivies à 14:28 : aucun bot bloqué, 0 erreur). Avec vos propres sources assemblées : même atelier, vos Ile/ et f/ (il faut les fichiers *_2.* et plus_carte2.* de carte2/f).
Dans un vrai navigateur sans mon atelier : `page.addInitScript(()=>{localStorage.cz_ile='2'})` puis ouvrir la page.

## Ce qui marche (vu)
- `bash essais/refaire.sh` refait Ile/ (efface neuf/__pycache__, qui bloque le refaire commun). crochets.py passe entièrement sur v17/commun.
- Atelier à moi : fab/outils/at.sh (copie de at7.sh) + fab/outils/atelier6.cjs : ouvre TOUJOURS la map 2 (`neuf ile=1 …` pour l'île). `. moi.sh` donne AT.
- Photos du sol : `bash essais/vues.sh dossier nom:x,y,cap[,h[,pente[,fov]]] …` (y vers le nord, cap 0 = nord, 90 = est), puis essais/planche.py.
- fab/complet.sh refait tout (terrain, maisons, placement, montagnes, contrôles : 6 min) ; fab/suite.sh = depuis le placement (3 min).
- Air de la map (AIR2 dans iles.js, branché dans air.js) ; montagnes du fond refaites (neuf/horizon.py + horizon.js, ombre et ciel cuits dans le fichier, 2300 arbres hors du bord) ; eau turquoise à petites vagues ; sapins blancs dans la neige ; rien ne pousse sur la neige ni sur les falaises ; cours des maisons à la hauteur des routes ; choix de la map dans le menu (2 cartes + « Au hasard ») ; economie.js (moins de dessins : routes réunies, carrés du sol par 4, détails fins loin, véhicules loin réunis).
- (14:56 UTC) Carrière en gradins droits et habillée (53 ensembles), champs de neige garnis (211 ensembles), traces de skis et de pas dans la neige, barrage avec coulures ; bâtiment du radar renommé `poste_radar` (il y avait déjà un `radar` dans plus_finale.json, qui l'écrasait) ; villages.js pose gouttières, coffrets, antennes, fils (decor.js) dans 10 lieux ; murs et clôtures en l'air retirés ; 346 portes, 3 mauvaises (dont le bateau du duel).
- Essais/dessins2.js (page aveugle) : 765 à 1079 dessins dans la pire direction, contre 1224 à 1416 sur l'île de la V1.6 (même mesure).
- Ami qui arrive avec l'autre map : sa page se recharge et il rejoint la salle (essais/deux.js, vu). Hôte qui change de map avec un ami dans la salle : corrigé, essai deux2.js en cours.
- (15:12 UTC) Hôte qui change de map avec un ami : les deux pages rechargent, se retrouvent dans la même salle et jouent (deux2.js, deux3.js, vus). « Au hasard » : 2e partie lancée toute seule sur l'autre map (hasard.js, vu). Zombies Ligne 13 puis mme puis Battle Royale depuis la map 2 : 0 erreur.
- Dernier cercle : il se ferme maintenant jusqu'à zéro en 30 s (regles.js) ; avant, 1 à 6 bots restaient vivants sans fin dans 1,5 m, sur l'île aussi (essais/finales.js). Fins de zone à plus de 34 m du bord.
- essais/ensemble.sh : mes modifications après celles de chasse, tir… : aucun conflit à 15:08.
- 12 parties entières (graines 21 à 32) sans erreur ; dernière série : graines 41 à 52, bis/robots.log.
## Reste
- vues/g : images des cartes du menu (f/ile_1.webp, f/ile_2.webp) et page du menu en 3 tailles (essais/seance3.sh) ; dernières photos (essais/seance2.sh, dossier vues/h).
