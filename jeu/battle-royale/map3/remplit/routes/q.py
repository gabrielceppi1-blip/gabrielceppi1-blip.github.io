import json,sys,math
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit')
from outil import *
B=S+'remplit/routes/base/';X=Map(B,B)
for n in 'mo_reverbere mo_globes mo_potence mo_horloge cm_lampe cl_reverbere mo_s_bus ca_abribus ca_arret ca_banc cm_banc mo_journaux mo_lettres ca_lettres mo_stop mo_s_vitesse mo_dir_10 mo_dir_26 mo_poteau mo_fils_00 mo_corbeille mo_poubelle mo_cabine ca_calvaire ca_pompes ca_kiosque ca_panneau gu_auto_a tv_depanneuse'.split():
    o=[]
    for q in X.C['inst'].get(n,[])[:7]:
        if q[2]<-100: continue
        d,c,nom,co=X.route(q[0],q[1])
        k=X.TV.query((q[0],q[1]))[1];v=X.V[k];a=math.degrees(math.atan2(v[1]-q[1],v[0]-q[0]));o.append('%s d%.1f t%d'%(nom,d,round((q[3]-a)%360)))
    print(n,X.DI[n][0],X.DI[n][1],o)
from collections import Counter
print(Counter(q['n'].split('_')[0] for q in X.C['bat']).most_common(12), list(X.C.keys()), list(X.PL.keys()))
