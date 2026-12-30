# CHASSE 5 : plus aucun mur invisible ni mur qu'on traverse dans ce qui est neuf
Base : `remplit/chasse4/marche_v37b.json` (mesure du jour, 236 000 marcheurs : 259 contacts invisibles, 295 traversés, 150 sans sortie, 158 chemins barrés) contre `marche_finale.json` (avant). Méthode : `../chasse4/MEMO.md`, mesure `../chasse4/mesure.sh NOM [dossier_etat]`.
1. Les 57 invisibles et 36 traversés NEUFS d'abord : côtés des rampes `g4_rampe_d` / `g4_rampe_g` (14 rampes : on passe à travers le flanc), `entrepot_fs_couloir_o` (mur solide 45 cm devant le mur dessiné, vers (117,767)), `r3_pub_a2/a3`, `ev_ballon`, `gu_antenne`, `rp_glissiere`…
2. Les 150 marcheurs sans sortie : séparer les vrais enfermés (pièce ou trou dont un joueur ne sort plus, bot, coffre) des faux ; réparer les vrais, surtout dans le neuf : tranchées et tunnels du train, quais, station MINUIT, labo du manoir.
3. Chaque trou du sol où l'on tombe sous la map (`vide` : 28).
4. Peut-on SORTIR des tranchées du train et des tunnels à pied, au moins tous les 150 m ? Dire où non.
