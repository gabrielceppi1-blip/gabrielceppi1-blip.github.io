# bash juge.sh : corr.json and neuf/ of the judge = pose then manche, as they stand now
S=/tmp/claude-0/s/676820219990/scratchpad; J=$S/v192/juge/partie; cd $J; rm -rf neuf; mkdir -p neuf; cp $S/v192/pose/neuf/*.js neuf/; cp $S/v192/manche/neuf/*.js neuf/
python3 - <<'P'
import json
V='/tmp/claude-0/s/676820219990/scratchpad/v192/'
L=json.load(open(V+'pose/corr.json',encoding='utf8'))+json.load(open(V+'manche/corr.json',encoding='utf8'));json.dump(L,open(V+'juge/partie/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'changements')
P
