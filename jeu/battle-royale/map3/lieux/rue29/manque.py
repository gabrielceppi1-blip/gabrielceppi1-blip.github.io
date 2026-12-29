import json,glob,re,os
S='/tmp/claude-0/s/676820219990/scratchpad/';E=S+'equipes/';D=E+'rue29/'
DD=[E+'manoir/pret',D+'essai/vue',D+'pret',E+'vertige/pret',E+'batir/pret',E+'beton/pret',E+'temoin/pret',E+'temoin29/essai',E+'rue/neuf',E+'batir/vue/img',E+'rue/pret',S+'v26/armes/essai/f',E+'transport/pret',E+'final/etat/pret',E+'final/etat/data']
for f in glob.glob(D+'pret/*.json')+[D+'essai/vue/sol_vue.json',E+'transport/pret/tv_kit.json',E+'manoir/pret/ml_kit_meubles.json',E+'beton/pret/bf_kit.json',E+'temoin/pret/tf_kit.json']:
    m=[i for i in set(re.findall(r'[\w]+\.webp',open(f).read())) if not any(os.path.exists(d+'/'+i) for d in DD)]
    if m: print(os.path.basename(f),m)
