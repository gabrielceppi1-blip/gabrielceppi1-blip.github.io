# Passage de l'assembleur de la V2.6. S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26
État par partie : `ETAT.md`. Rien n'est jamais écrit dans v25, plus25, web/lien25.
## Commandes
- `bash S/v26/tout26.sh [sans=a,b] [avec=a,b]` (1 min) : assemble la V2.5 du moment (v25/Final25, plus25) + les parties prêtes → `v26/Final26`, `plus26`, puis le lien `web/lien26` et `ile/jeu26.dev.js` (avec ses noms).
- `python3 S/v26/assemble26.py essai=1 avec=armes` (9 s) : dit seulement ce qui irait ou non ; ne laisse rien.
- `pret26.json` : partie → `true` ou la raison du refus. Compte rendu : `rapport26.txt`.
- Parties, dans l'ordre : charge amis industrie lieux maisons ligne13 valbrune petites_maps deux_maps armes skins beaute collisions, puis `liaisons26.json`, puis les textes « v2.6 » et la version du réseau (+1 sur celle du jour).
- `liaisons26.json` : `laisse` = retouche d'une partie mise de côté si telles autres sont là ; `corr` = la ligne qui fait les deux. Aujourd'hui : 2 chocs réglés, lieux/charge et deux_maps/valbrune (monde.js), et la neige des petites cartes (sols2.js).
- `bash S/v26/serveur26.sh` : port 8761, page http://127.0.0.1:8761/lien26/
## Règles de l'assembleur
- Une maison neuve qu'aucune carte ne demande n'est pas envoyée. Un modèle de V2.2/V2.5 demandé par une carte et pas livré par la V2.5 est pris dans son atelier (maison_epi_01).
- Fichiers des lieux neufs (`lots26.json`) : demandés au réseau seulement quand on va sur la carte ; leurs noms entrent tout seuls dans charge_liste.js, sauf ceux que le programme nomme (cabine_valcendre, caisse_b, chaise_plastique, fut).
- Le lien garde ce qui est pareil dans lien25 (mêmes fichiers sur le disque) et reprend `lien25.py` tel quel ; tant que « charge » n'est pas dans lien25.py, il prend `lien25.charge.py/.js`.
## Essais (toujours sous `S/v25/tour.sh`)
- `bash S/v25/tour.sh 5 bash S/v26/atelier26/lance.sh <journal> 'l13.js={"tours":[1,2,3],"sec":40,"places":1,"bus":1}' …` : page aveugle ; journal dans `atelier26/log/`. Aussi `fins.js`, `c_jeux.js`, `zomb.js`, `br.js`, `br6.js` (Battle Royale entier, `fin`:[x,y] = où finit la zone), `lieux.js`, `c_portes.js`. `atelier25/` : la même chose sur la V2.5, pour comparer.
- `bash S/v25/tour.sh 8 bash S/v26/atelier26d/vues.sh <dossier> <mode> <carte> 'nom x y h X Y H fov' …` : images ; `atelier26d/cartes.sh <dossier> <carte> …` : deux vues de plusieurs petites cartes en une page.
- `REDUIT=8 bash S/v25/tour.sh 5 bash S/v26/page26.sh <journal> ligne` : la vraie page du lien, par les clics. Sans REDUIT=8 la carte logicielle d'ici meurt faute de mémoire et la page se recharge toute seule (carte3d.js).
## LIGNE 13 : prouvé (page aveugle)
- Manches 1 à 10, 15, 21, 22, 31, 50, 75, 99, 100 ; 0 erreur, aucun nombre faux. Fin n° 1 (103 s de film, « Continuer », manche 101) et fin n° 2 (148 s, « Rentrer ») : 0 erreur.
- Bus : 2,4 puis 5,7 tours, cinq arrêts, jamais arrêté ailleurs ; le joueur fait un tour entier dedans (552 m) sans tomber.
- 33 places atteintes à pied (machines, générateur, stands, forge, téléphones, arrêts, armée, champ des hélicos), chacune propose sa chose (les téléphones seulement quand ils sonnent). Les morts entrent dans 32 bâtiments sur 32.
- Immobiles plus de 12 s : les mêmes qu'en V2.5, aux mêmes endroits (armée de la manche 21, un mastodonte manche 50 près du motel).
- Images regardées : 10 vues des cinq lieux, `atelier26/vues/l13/A.jpg` et `B.jpg` : rien de noir, de rose ou en l'air.
