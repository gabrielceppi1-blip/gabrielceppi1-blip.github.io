"""The grips of the ten (measured by the bench: log/prises_brut.json) added to those of the 35: neuf/prises26.js, put beside the 35 by a line of corps25.js."""
import json
S='/tmp/claude-0/s/676820219990/scratchpad/';D=json.load(open(S+'plus26/prises25.json'));N=json.load(open(S+'v26/armes/log/prises_brut.json'));N=N.get('armes',N)
open(S+'v26/armes/neuf/prises26.js','w').write('// Where two real hands close on the ten weapons of version 2.6 (measured on the models, same axes as prises25.json).\nexport const PRISES26='+json.dumps(N,ensure_ascii=False,separators=(',',':'))+';\n');D['armes'].update(N)
print(len(N),'ajoutées,',len(D['armes']),'en tout')
for n,e in N.items():print(n,'droite',e['droite']['paume'],'détente',e['droite']['index'].get('detente'),e['droite']['index'].get('mesure'),'| gauche',e['gauche']['genre'],e['gauche']['paume'])
