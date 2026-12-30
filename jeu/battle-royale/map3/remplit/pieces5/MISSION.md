# PIECES 5 : les 1 353 meubles neufs, regardés pour de vrai
Lire `remplit/vie4/MEMO.md`. Personne n'a encore vu une seule de ces pièces.
1. Planches d'images calculées hors navigateur (comme `remplit/dessin4/vue4.py` ou `secrets4/voir_s4.py`) d'au moins 24 pièces prises dans des lieux et des types différents, l'œil à 1,6 m, depuis la porte. Regarder : meuble tourné vers le mur, chaise dos à la table, lit en travers, cadre qui flotte ou à l'envers, objet dans un autre, pièce qui n'a pas de sens (casier dans une cuisine), le même objet côte à côte, entassement.
2. Corriger la règle dans `vie4/meuble.py` / `lots.py` ou retirer de `poses.json`, jamais un cas à la main s'il y en a plus de trois pareils. Refaire `poses.json` (retirer toujours `entrepot_vd_pompiers`).
3. Vérifier que les caisses et les armes (`butin_m` de `m2_placements.json`) ne sont pas dans un meuble neuf, et qu'on ouvre toujours chaque porte.
4. Ce qui bouge (127 points de `C['vie']`) : fumées qui sortent bien d'une cheminée, linge entre deux appuis, drapeaux au bout d'un mât.
