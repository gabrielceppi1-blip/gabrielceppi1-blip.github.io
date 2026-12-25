import json,sys
D=sys.path[0]+'/../'
L=json.load(open(D+'corr.json',encoding='utf8'));k=0
for x in L:
    if x[0]=='monde.js' and x[1].startswith("floor:(x,z,y)=>"):x[2]="floor:(x,z,y)=>here?.K?.esc||here?.K?.deux?etage(x,z,y):floor(x,z,y),deux:outilsDeux({single,tex,arrive,besoin,NAT,faite,A,temps,phone})";k+=1
    if x[0]=='monde.js' and x[1].startswith("import {fiche"):x[2]=x[2].replace("import {poseDeux} from","import {poseDeux,outilsDeux} from") if 'outilsDeux' not in x[2] else x[2];k+=1
    if x[0]=='air.js':
        a=x[2].index(" fonderie:{");b=x[2].index("}},\n",a)+4
        x[2]=x[2][:a]+" fonderie:{image:'jour',cap:[-.55,.58,.42],soleil:[1,.86,.64],force:6.4,lum:2.35,teinte:[1.18,1.10,1.0],brume:[.50,.57,.66],chaud:[.80,.60,.38],dens:.0036,base:5,fonte:.07,rase:.6,haut:[-.02,.20,.92],sous:[.18,.15,.105],rais:.7,plancher:[.15,.14,.125],film:{expo:1.34,ct:.15,sat:1.09,chaud:[1.04,1,.94],froid:[-.004,.001,.009]}},\n"+x[2][b:];k+=1
assert k==3,k
open(D+'corr.json','w',encoding='utf8').write('[\n'+',\n'.join('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in r)+'\n]' for r in L)+'\n]\n')
for base in('v25/Final25/','v26/Final26/'):
    print(base,[(f,open('/tmp/claude-0/s/676820219990/scratchpad/'+base+f,encoding='utf8').read().count(o)) for f,o,n in L if open('/tmp/claude-0/s/676820219990/scratchpad/'+base+f,encoding='utf8').read().count(o)!=1])
