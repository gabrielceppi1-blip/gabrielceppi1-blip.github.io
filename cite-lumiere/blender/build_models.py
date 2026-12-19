# Cité Lumière : fabrique les modèles listés (chacun dans OUT/nom/). usage : python build_models.py OUT nom1 nom2…  (ou « all »)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blib
from blib import reset, finish
import recipes as R

MODELS = {
    # maisons des zones vertes (case 1x1) et maison du joueur (2x2)
    'house1': lambda: R.house(6.0, 5.0, 1, 'gable', porch=True),
    'house1h': lambda: R.house(6.0, 5.0, 1, 'hip', porch=True),
    'house2': lambda: R.house(5.8, 5.0, 2, 'gable', garage=True, porch=True),
    'house2h': lambda: R.house(5.8, 5.0, 2, 'hip', garage=True, porch=True),
    'villa1': lambda: R.house(9.5, 7.5, 1, 'gable', porch=True, dormer=True),
    'villa2': lambda: R.house(10.0, 8.0, 2, 'gable', garage=True, porch=True, dormer=True),
    'row2': lambda: R.townrow(2, 4.0, 6.2, 3),
    'row3': lambda: R.townrow(3, 5.6, 9.0, 3),
    # immeubles en pierre (zones vertes niveau 4 ; immeuble 2x2 du joueur)
    'hauss4': lambda: R.haussmann(8.6, 7.2, 4, 3, 2),
    'hauss4b': lambda: R.haussmann(8.6, 7.4, 5, 3, 2, pedi=False, balc=(1, 4), GH=3.6, FHM=3.0),
    'hauss5': lambda: R.haussmann(17.0, 13.0, 5, 6, 4, balc=(0, 4), chims=3),
    # tours : modules empilés par le jeu
    'tRbase': R.tower_res_base, 'tRmid': R.tower_res_mid, 'tRtop': lambda: R.tower_top(False),
    'shop1': lambda: R.shop(7.6, 6.2, 1, 'gable'), 'shop2': lambda: R.shop(7.6, 6.2, 2, 'flat'),
    'store': lambda: R.store(15.0, 11.0, False), 'storeB': lambda: R.store(18.0, 13.5, True),
    # industrie : atelier, entrepôt, usines à sheds (brique / tôle + silos), grande usine 2x2
    'ind1': R.workshop, 'ind2': R.warehouse, 'ind3': lambda: R.factory(True, 3.8, 1.5, False), 'ind4': lambda: R.factory(False, 4.4, 1.4, True), 'usineB': R.usine_big,
    # mairie et services publics
    'mairie': R.mairie, 'firest': R.firestation, 'police': R.police_station, 'clinic': R.clinic, 'school': R.school, 'depot': R.depot,
    'tObase': R.office_base, 'tOmid': R.office_mid, 'tOtop': lambda: R.tower_top(True),
}
NOGROUND = {'tRmid', 'tOmid', 'tRtop', 'tOtop'}

if __name__ == '__main__':
    out = sys.argv[1]; names = sys.argv[2:]
    if names == ['all']: names = list(MODELS)
    for k in names:
        reset(hash(k) % 1000)
        MODELS[k]()
        finish(os.path.join(out, k), ground=k not in NOGROUND)
