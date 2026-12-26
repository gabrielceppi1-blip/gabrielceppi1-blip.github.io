# Passage de l'assembleur de la V2.6. S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26
État par partie : `ETAT.md`. Rien n'est jamais écrit dans v25, plus25, web/lien25.
## Commandes
- `bash S/v26/tout26.sh [sans=a,b] [avec=a,b]` (1 min) : assemble la V2.5 du moment (v25/Final25, plus25) + les parties prêtes → `v26/Final26`, `plus26`, puis le lien `web/lien26` et `ile/jeu26.dev.js` (avec ses noms).
- `python3 S/v26/assemble26.py essai=1 avec=armes` (9 s) : dit seulement ce qui irait ou non ; ne laisse rien.
- `pret26.json` : partie → `true` ou la raison du refus. Compte rendu : `rapport26.txt`.
- Parties, dans l'ordre : charge amis industrie lieux routes caisses fermes maisons ligne13 valbrune petites_maps deux_maps armes poignees fondu fluide reseau skins beaute collisions, puis `liaisons26.json`, puis les textes « v2.6 » et la version du réseau (+1 sur celle du jour).
- `liaisons26.json` : `laisse` = retouche d'une partie mise de côté si telles autres sont là ; `corr` = la ligne qui fait les deux. Aujourd'hui : 2 chocs réglés, lieux/charge et deux_maps/valbrune (monde.js), et la neige des petites cartes (sols2.js).
- `bash S/v26/serveur26.sh` : port 8761, page http://127.0.0.1:8761/lien26/
## Règles de l'assembleur
- Une maison neuve qu'aucune carte ne demande n'est pas envoyée. Un modèle de V2.2/V2.5 demandé par une carte et pas livré par la V2.5 est pris dans son atelier (maison_epi_01).
- Fichiers des lieux neufs (`lots26.json`) : demandés au réseau seulement quand on va sur la carte ; leurs noms entrent tout seuls dans charge_liste.js, sauf ceux que le programme nomme (cabine_valcendre, caisse_b, chaise_plastique, fut).
- Le lien garde ce qui est pareil dans lien25 (mêmes fichiers sur le disque) et reprend `lien25.py` tel quel ; tant que « charge » n'est pas dans lien25.py, il prend `lien25.charge.py/.js`.
## Essais (sous `S/v25/tour.sh`, premier arrivé premier servi)
- **Lien à envoyer** : `flock -o S/v25/lourd2.lock bash S/v26/envoi26.sh <nom>` (droit donné par la coordination, pour le lien final seulement) : dessin (mur, armes, La Cale), téléphone, puis sans dessin petite carte, LIGNE 13, Battle Royale entier. Journaux `journal_<nom>_{dessin,tel,aveugle}.log`. Choisir : `PLAN_D=…`, `PLAN_A=…`, `SANS_DESSIN=1`.
- **Une étape** : `REDUIT=8 bash S/v26/page26.sh <journal> <étapes>` ; dessiné : `VIDE= REDUIT=4 PHOTO=<dossier> LARGE=960 HAUT=540`. Étapes dans `etapes26/` : `mur`, `armes26` (dix armes, tir visé), `menucarte` (LISTE=cale), `manches` (LIGNE 13), `brfin` (Battle Royale entier), `victoire`, `retour`, `essais` (ESSAIS=fichier de l'atelier) ; et celles de v25.
- **À l'atelier, sans dessin** : `bash S/v26/atelier26/lance.sh <journal> 'l13.js={"tours":[1,2],"sec":40,"places":1,"bus":1}'` ; aussi `fins.js`, `c_jeux.js`, `zomb.js`, `br6.js`, `escalier2.js`. `escaliers.sh` : mêmes escaliers en 2.6 et 2.5. `atelier25/` : la V2.5.
- Formes des collisions, après tout changement de cartes ou d'objets : `bash S/v26/collisions/atelier/refait.sh plus26 S/v26/Final26` (3 min), puis `tout26.sh`.
## Suite
1. Feu vert pour remplacer lien26, puis `"valbrune": true`, tout26, refait.sh, tout26 ; éclaircir les panneaux sombres sous les escaliers (maisons `val` et `fer`) ; Valbrune manches 1 à 5, 21, 100 ; LIGNE 13 manches 1 à 5.
2. Image de La Cale : étape `menucarte` réparée (elle rendait du noir), pas relancée ; poser l'image en `images/petites/carte_cale.webp` (960×540), prise toute seule.
3. `armes26` réparée (nouvelle cible quand l'autre est morte), pas relancée. `escalier2.js` : ajouter l'angle de la maison pour rester dedans (val_18 : -34).
4. Une partie dont les données sortent d'un programme : `<partie>/<partie>.py seulement=data data=<dossier>`, comme pose.py ; le lancement n'a pas encore servi pour une autre que pose.
## LIGNE 13 : prouvé (page aveugle)
- Manches 1 à 10, 15, 21, 22, 31, 50, 75, 99, 100 ; 0 erreur, aucun nombre faux. Fin n° 1 (103 s de film, « Continuer », manche 101) et fin n° 2 (148 s, « Rentrer ») : 0 erreur.
- Bus : 2,4 puis 5,7 tours, cinq arrêts, jamais arrêté ailleurs ; le joueur fait un tour entier dedans (552 m) sans tomber.
- 33 places atteintes à pied (machines, générateur, stands, forge, téléphones, arrêts, armée, champ des hélicos), chacune propose sa chose (les téléphones seulement quand ils sonnent). Les morts entrent dans 32 bâtiments sur 32.
- Immobiles plus de 12 s : les mêmes qu'en V2.5, aux mêmes endroits (armée de la manche 21, un mastodonte manche 50 près du motel).
- Images regardées : 10 vues des cinq lieux, `atelier26/vues/l13/A.jpg` et `B.jpg` : rien de noir, de rose ou en l'air.
## Depuis le lancement rapide (26 déc., 06:20)
- `web/lien26/f` = ce qu'on envoie ; `web/lien26.f` = les fichiers un par un, jamais envoyés. `paquets.py` garde dans `f` ce que la page en ligne (`S/enligne/combat`) peut encore demander, tant que le tout reste sous 950 Mo. **Après chaque mise en ligne, refaire `S/enligne`** : au passage suivant les anciens s'en vont tout seuls.
- Version du réseau : `+3` dans `assemble26.py` (-15). À remonter si les parties à deux changent encore.
- Retour en arrière : `assemble26.avant_lancement.py`, `pret26.avant_lancement.json`, `lien26.avant_lancement.py`, `lien26.avant_lancement.js` (s'il existe), `liaisons26.avant_lancement.json`.
