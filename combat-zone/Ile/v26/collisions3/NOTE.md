# Collisions 3 : où on en est (26/12, arrêté à la demande). S=/tmp/claude-0/s/676820219990/scratchpad, tout dans S/v26/collisions3
RIEN de cette partie n'a tourné dans le jeu : mesures en Node seulement. Ne pas assembler avant les essais en page (3 et 4).
neuf/collision_formes.js est celui du cinquième tour, le même que les chiffres ci-dessous ; le sixième tour a été arrêté avant d'écrire.
## Mesuré en Node (formes en ligne -> maintenant ; mesure plus dure qu'avant : 15 cm du dessin, tous les étages, toutes les maps et tous les modèles)
| défaut | avant | après |
|---|---|---|
| murs invisibles | 188 sortes, 1003 exemplaires, 1172 m² | 60, 159, 59 m² (PAS zéro) |
| objets traversés | 388 exemplaires (233 sur les maps demandées) | 198 (111), dont draps et piquets voulus |
| pieds enfoncés | 260 (159) | 236 (150) : presque pas traité |
| hauteur qui saute | 80 courses sur 58 032 | 75 sur 60 912 : pas traité |
| bord de map sans rien à voir, 21 maps | 956 m (dont Ligne 13 : 839) | 0 m : murets, grillages, blocs (collision_bords.js) |
Glissades accrochées : 0,9 % avant et après. corr.json : 26 textes, trouvés une fois, aucun choc avec les autres parties (chocs.py, 01:26).
## Écrit, sans preuve
- Les 162 poteaux arrêtent les balles (monde.js, shot). Le pick-up revient en arrière s'il s'enfonce (jeu.js, fond() dans drive).
- repare.mjs : un tas de moins de 1,30 m peut fermer un passage (règle ajoutée après le cinquième tour).
- essais/c_murs.js attend la fin du compte à rebours : le premier passage en équipe (log/m0.log) ne vaut rien, les jambes étaient tenues. Seuls valables, formes en ligne, 700 courses : Ligne 13 35 arrêts sans rien voir, Valbrune 22 ; 0 à travers, 0 coincé.
## À surveiller
- Passages devenus étroits : maison_man_21 (900 -> 631 m² atteints au pire des trois quadrillages), chantier_3, maison_rondins, halte_valcendre. À refaire à pied.
- Valbrune, sortie ouest : les blocs du bord touchent le départ des camions de l'armée (-86,-6).
- La Fonderie (6,9 m²) et Le Moulin (5,8 m²) : invisible sous les escaliers, pièces « w » finissant par 1 dans leur deux_data.js ; à régler par leur équipe. Le reste de ces deux maps est mesuré (deuxmap.mjs), pas réparé.
- CONSTATS.md et PASSAGE.md du dossier sont encore ceux de la partie 2.
## Pour finir (depuis atelier/ ; un seul calcul à la fois)
1. `cd node && N=2 bash tour2.sh > tour6.log` puis `APRES=1 node mesure3.mjs 0/1 mfin6; python3 lit3.py mfin6 30` (murs invisibles : ligne LOCAL de tour6.log). Encore un tour : `python3 lit_f.py 2 0 plus` d'abord.
2. `bash code3.sh` (après tout changement de corr.json ou neuf/ ; les retouches s'écrivent dans refait_corr.py, puis verifie.py et chocs.py).
3. `AVANT=2 bash murs.sh m0 'c_v.js={}'` puis `bash murs.sh m1 'c_v.js={}' 'c_portes.js={}' 'lieux.js={}' 'c_poteau.js={}'` (passent seuls par tour.sh ; log/m0.log, log/m1.log).
4. `SEC=285 $S/v25/tour.sh 5 bash lance3.sh m2 'c_jeux.js={"L":[["mme","bourg",60],["mme","gare",60],["survie","valbrune",600],["survie","ligne",600]]}' 'br.js={"ms":240000}'`
5. Si tout passe : assemble26.py, partie collisions, P('collisions') -> P('collisions3').
