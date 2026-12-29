#!/bin/bash
# fin29.sh : apres chaine29.sh, essaie le butin sur la copie, fait la planche, remplit NOTE_FIN.md avec les vrais chiffres, efface les copies
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;D=$Q/stade29;cd $D/donnees;export PYTHONDONTWRITEBYTECODE=1 NUMBA_NUM_THREADS=2 OMP_NUM_THREADS=2
while [ ! -f ../fini29 ];do sleep 3;done
cp $Q/final/data3/m2_placements.json ../essai/data/;bash $Q/place.sh nice -n 6 $S/blender/env/bin/python $Q/final/butin_lieux.py ../essai/pret2 ../essai/data > ../butin29.log 2>&1
cp ../vues29.jpg ../planche.jpg
python3 - <<'P'
import re,json
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/stade29/';R=lambda f:open(D+f,errors='replace').read();s=[0,0,0]
for l in R('bat29.log').split('\n'):
    if l.startswith('FAIT entrepot'):
        for i,k in enumerate(('near','moyen','far')): s[i]+=int(re.search(k+r"': (\d+)",l).group(1))
v=R('verif29.log');fl=R('flotte29.log');g=lambda k:next((l for l in fl.split('\n') if l.startswith(k)),'absent');bo=next(l for l in v.split('\n') if l.startswith('BOTS'));ab=next(l for l in v.split('\n') if l.startswith('ABRI'));at=next(l for l in v.split('\n') if l.startswith('ATTEINT'));vu=next(l for l in v.split('\n') if l.startswith('VUES'));bu=[l for l in R('butin29.log').split('\n') if 'COUP-FRANC' in l]
P=[re.search(r'(\d+) batiments, (\d+) objets.*?(\d+) points de bots, (\d+) raccords',R('pose%d.log'%i)) for i in(1,2)];pp=[p.groups() if p else 'RATE' for p in P]
open(D+'NOTE_FIN.md','w').write(f"""# COUP-FRANC (stade), copie stade29 : REFAIT le 29 dec. Rien n'est en ligne, jamais vu en jeu. L'ancien lieu reste dans equipes/stade
1. **Poser** : ajouter `'stade':'stade29'` au dictionnaire `DOS` de `final/pose_lieux.py`, ou `cd {D}donnees && bash py.sh pose.py <dossier pret> <dossier data>`. Ensuite `transport` et `final/butin_lieux.py` comme d'habitude. La pose ote les anciens batiments (`entrepot_cf_*`), copie les images `im_*` et `tv_kit`, et n'appelle plus `range_lieux.py`.
2. **Style** : brique, pierre creme, bleu passe ; pointe de jaune sur les sieges ; le toit de la tribune nord et la bande autour de la pelouse sont rouge brique.
3. **Bati** : grande tribune de 60 m (arcades, fronton a horloge, nom, toit de tole bleue sur colonnes de fonte ; dessous couloir, 2 vestiaires, 2 reserves ; a l'etage promenade et salon) ; tribune nord en bois peint ; 2 virages de pierre ; club-house a galerie ; gymnase cintre ; maison d'angle a tourelle avec bar. Une seule rue fait le tour, 3 raccords gardes (ouest, sud, est), parvis au sud.
4. **Degage** : pelouse rayee, 2 buts, 2 bancs couverts, 15 panneaux bas en deux lignes, 2 rouleaux, 1 tondeuse. Scene, tentes, cubes, gradins volants, haies et 12 anciens batiments enleves. 3 cars, 7 voitures et camionnettes (vrais modeles) ranges le long de la rue, arbres en lignes.
5. **Triangles des batiments** : {s[0]} de pres (avant 286 688), {s[1]} au milieu, {s[2]} de loin.
6. **A pied et bots** : {at.strip()} ; {bo.strip()}.
7. **Deux poses de suite** : (batiments, objets, points, raccords) {pp[0]} puis {pp[1]}.
8. **flotte.py** : {g('FLOTTE')} ; {g('VIDE')} ; {g('ENFONCE')} (benne, banche et panneau de chantier ne sont pas a nous).
9. **Portes** : {R('portes29.log').strip().split(chr(10))[-1][:120]}. Toutes les entrees sont ouvertes, sans battant.
10. **Butin** (essai sur la copie) : {(' / '.join(bu) or 'aucune ligne COUP-FRANC, voir butin29.log')[:300]}
11. **A decouvert** : {ab.strip()} ; {vu.strip()}. C'est le prix du degagement ; ajouter une ligne dans `MAIN` de `lieu_cf.py` si ca se joue mal.
12. **NORDAL** : absent des scripts et des modeles ; la feuille `cf_signes` a ete redessinee depuis son texte, sans ce mot. Les images communes `tf_*` et `vt_*` viennent d'autres equipes et n'ont pas ete relues.
13. **Fichiers** : `plan_cf.py` (places, rues), `lieu_cf.py` (objets, arbres, terrain), `bat29.py` (tout le bati et le petit kit), `matieres29.py` (images), `vue29.py` + `vues29.txt` (photos), `C=1 bash chaine29.sh` (tout refaire et controler), `essaie.py` (fautes de programme en 10 s).
14. **Pas prouve** : aucun essai en jeu (fluidite, bots, pluie, nuit) ; la visionneuse pose tout a plat, sans arbres ni vraies rues ; pose essayee sur `final/pret3`, pas par-dessus l'ancien stade.
15. **Reste laid** : tondeuse et ballon faits a la main ; murs du couloir et du salon un peu nus ; cote nord des toits et du club-house tres sombre ; parvis grand et assez vide.
""")
P
rm -rf ../essai/pret2 ../essai/data ../essai/_w* avant29_cf.npz;touch ../fin2
