"""finale3_objets.js from the template, the table (sortie/places.json over neuf/prevu3.json) and neuf/debout3.js"""
import json,os,re,sys
V='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules';D='/tmp/claude-0/s/676820219990/scratchpad/v21/materiel/pret/'
P=json.load(open(V+'/neuf/prevu3.json'));R=V+'/sortie/places.json'
if os.path.exists(R):P.update(json.load(open(R)))
lit=lambda v:re.sub(r'"([a-z_0-9]+)":',r'\1:',json.dumps(v,ensure_ascii=False,separators=(',',':'))).replace('"',"'")
s=open(V+'/neuf/finale3_objets.tpl.js').read().replace('/*PLACES*/','\n'.join(f' {k}:{lit(v)},' for k,v in P.items())).replace('/*DEBOUT*/',open(V+'/neuf/debout3.js').read().strip())
out=sys.argv[1] if len(sys.argv)>1 else D+'finale3_objets.js'
open(out+'.tmp','w').write(s);os.replace(out+'.tmp',out);print(out,len(s))
