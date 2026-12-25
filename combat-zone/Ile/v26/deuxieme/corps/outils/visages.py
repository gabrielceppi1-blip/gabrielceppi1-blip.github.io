"""visages.py : three heads per sex, our own invention: anonymous shape sliders of MakeHuman (CC0) added to the base, with a small lack of symmetry. -> garde/visage_<1..3>_<h|f>.npy (what is added to V)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,numpy as np
D={'h':{1:{'eyes/l-eye-height2-decr':.60,'chin/chin-width-incr':.45,'chin/chin-prominent-incr':.25,'head/head-square':.35,'nose/nose-hump-incr':.35,'nose/nose-scale-horiz-incr':.15,'eyebrows/eyebrows-trans-down':.25,'cheek/l-cheek-bones-incr':.35},
        2:{'eyes/l-eye-height2-decr':.60,'head/head-rectangular':.55,'chin/chin-height-incr':.30,'nose/nose-scale-vert-incr':.30,'nose/nose-width1-incr':.35,'cheek/l-cheek-volume-decr':.45,'cheek/l-cheek-bones-incr':.55,'forehead/forehead-scale-vert-incr':.25,'mouth/mouth-scale-horiz-incr':.25},
        3:{'eyes/l-eye-height2-decr':.55,'head/head-round':.35,'chin/chin-width-incr':.60,'nose/nose-scale-horiz-incr':.45,'nose/nose-flaring-incr':.35,'nose/nose-hump-decr':.30,'eyebrows/eyebrows-trans-forward':.35,'mouth/mouth-lowerlip-volume-incr':.30,'cheek/l-cheek-volume-incr':.15}},
   'f':{1:{'eyes/l-eye-height2-decr':.80,'head/head-oval':.35,'cheek/l-cheek-bones-incr':.40,'chin/chin-width-decr':.15,'nose/nose-scale-horiz-decr':.25},
        2:{'eyes/l-eye-height2-decr':.80,'head/head-square':.25,'cheek/l-cheek-bones-incr':.60,'nose/nose-width1-incr':.20,'mouth/mouth-scale-horiz-incr':.25,'chin/chin-prominent-incr':.20,'eyebrows/eyebrows-angle-up':.35},
        3:{'eyes/l-eye-height2-decr':.605,'head/head-round':.30,'nose/nose-scale-vert-decr':.25,'nose/nose-point-up':.25,'mouth/mouth-lowerlip-volume-incr':.30,'cheek/l-cheek-volume-incr':.20}}}
rg=np.random.default_rng(11)
for s in 'hf':
    b=np.load(mh.C+f'sortie/base_{s}.npz');V=b['V'];w=mh.W0[:,mh.OS.index('head')].copy();J=dict(zip(b['os'],b['J']));h=np.clip((V[:,1]-(J['head'][1]-.09))/.05,0,1)*(np.linalg.norm(V-J['head']-[0,.07,.02],axis=1)<.26);k=.1*V[:mh.NB,1].max()/ (mh.BV[:mh.NB,1].max()-mh.BV[:mh.NB,1].min())*10*1.12
    for i,d in D[s].items():
        X=np.zeros_like(mh.BV)
        for p,v in d.items():
            for q in ([p,p.replace('/l-','/r-')] if '/l-' in p else [p]): mh.add(X,q,v*(1+rg.uniform(-.18,.18)))
        X=X*k*h[:,None];np.save(mh.C+f'garde/visage_{i}_{s}.npy',X.astype('f4'));print(s,i,'mm',np.percentile(np.linalg.norm(X[:mh.NB][h[:mh.NB]>.5],axis=1)*1000,[50,95,100]).round(1))
