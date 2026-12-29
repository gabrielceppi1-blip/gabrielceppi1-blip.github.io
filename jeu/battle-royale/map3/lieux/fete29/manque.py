import json,glob,re,os
S='/tmp/claude-0/s/676820219990/scratchpad/';E=S+'equipes/';D=E+'fete29/'
DD=[D+'essai/vue',D+'pret',E+'vertige/pret',E+'batir/pret',E+'beton/pret',E+'temoin/pret',E+'temoin29/essai',E+'transport/pret',E+'fete/essai/pret',E+'final/data3',E+'batir/vue/img']
for f in glob.glob(D+'pret/*.json')+[D+'essai/vue/sol_vue.json',E+'vertige/pret/vt_kit.json',E+'beton/pret/bf_kit.json',E+'temoin/pret/tf_kit.json',E+'transport/pret/tv_kit.json']:
    m=[i for i in set(re.findall(r'[\w]+\.webp',open(f).read())) if not any(os.path.exists(d+'/'+i) for d in DD)]
    if m: print(os.path.basename(f),m)
