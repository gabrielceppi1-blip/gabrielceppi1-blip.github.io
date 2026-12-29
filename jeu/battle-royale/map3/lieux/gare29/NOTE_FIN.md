# GARE-MINUIT : BATIMENTS REFAITS (dehors et murs de dedans), 29 dec., 7 h 55. Rien n'est en ligne.
Dossier D = equipes/gare29 (copie ; equipes/gare n'est pas touche). Image : D/planche.jpg (visionneuse, sol plat).
1. FAIT ET VU : les 14 batiments, la halle des quais et la passerelle. Brique, pierre creme, vert bouteille. Hall : 3 portes, 3 fenetres en arc, demi-lune de verre, fronton de pierre a horloge. Tour : horloges cerclees de pierre, balcon a colonnes, toit d'ardoise pointu.
2. TOITS : deux pavillons d'angle a combles d'ardoise (un etage de plus, l'escalier y arrive, porte sur une terrasse) ; logements et tri a mansardes ; atelier en dents de scie ; maison, lampisterie, cantine et consigne avec un vrai grenier ou l'on entre ; rotonde a cinq pignons ; halle aux colis en tole verte avec lanterneau ; poste a toit d'ardoise debordant.
3. MARQUISES vertes en fer et verre : hall, ailes (parvis et quai 1), tri.
4. DEDANS : enduits ind_im_* et plafonds, lambris vert, cadres de portes verts ; moins de meubles.
5. CHANGE : l'escalier de fer s'arrete au dernier etage (cheminots, atelier, tri), plus de toit plat a son sommet ; le poste n'a plus d'escalier vers son toit ; quatre terrasses sont devenues des greniers.
6. CONTROLES (suite29.sh, copie de la map nue) : deux poses = memes nombres ; 727 points de bots, tous relies (704 avant) ; 96 % du sol libre atteint ; 16 coffres accessibles ; FLOTTE 7 et VIDE 17, exactement comme l'ancienne gare posee sur la meme map (7 voitures de train a 23 cm, pas de nous).
7. POIDS : triangles 365 000 de pres (180 000 avant), 80 000 au milieu (47 000), 15 500 de loin (12 700).
8. FICHIERS : tout se regle dans donnees/gm_formes.py (formes) et gm_tete.py (couleurs) ; assemble.py fabrique neuf_gm.py, bat_gm.py et imm_gm.py depuis avant/ : NE PAS corriger ces trois-la a la main.
9. REFAIRE : `bash donnees/tout.sh [noms]` (1 min 30), `bash ../place.sh bash donnees/suite29.sh` (4 min), `bash donnees/planche.sh`.
10. POSER : dans final/pose_lieux.py et final/suite_pose.py, `DOS={'vertige':'rue','gare':'gare29'}`, puis la chaine habituelle. Seul : `python3 D/donnees/pose.py <pret> <data>`.
11. PAS PROUVE : jamais vu en jeu ni sur le vrai terrain ; fluidite pas mesuree ; bots dans les greniers et pavillons seulement par calcul ; passage souterrain, rotonde et grenier pas revus de pres apres la derniere retouche.
12. RESTE LAID : coulures brunes en haut de quelques cloisons ; salles sombres et peu meublees ; escalier du hall en gros bloc de pierre nu ; verres de la halle gris ; taches repetees sur la tole verte ; kiosques et trains du kit d'avant.
