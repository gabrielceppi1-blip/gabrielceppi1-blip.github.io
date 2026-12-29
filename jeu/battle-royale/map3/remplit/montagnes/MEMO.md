# MÉMO montagnes (étape 13)
- `fabrique.py` = fabrique UNE FOIS relief.npz (toile tendue entre lignes de crête + érosion + éboulement + sentier) ; `relief.py` = `monte(HF,K,bs,W)`, ne fait que poser ; `vue.py` = montagnes.jpg + mesures ; `lit.py` = données d'essai.
- Commande : `cd remplit/montagnes; flock ../../calcul.lock ../../../blender/env/bin/python fabrique.py && … vue.py`
- Reste : objets (`pose_montagnes.py`), coffres.json, tyrolienne.
