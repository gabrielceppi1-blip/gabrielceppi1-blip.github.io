import json,math,plan_vt as PB,sys
zb=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/essai/pret/m2_carte.json'))['inst'];o=[]
for n in sys.argv[1:]:
    j=json.load(open('../pret/entrepot_vt_%s.json'%n))['assets']['entrepot_vt_'+n]['battants'][0];q=zb['entrepot_vt_'+n][0];a=math.radians(q[3]);x,y=j['x']+.5*math.cos(math.radians(j['a'])),j['y']+.5*math.sin(math.radians(j['a']));o.append('%s,%.2f,%.2f,%.2f'%(n,q[0]+x*math.cos(a)-y*math.sin(a),q[1]+x*math.sin(a)+y*math.cos(a),q[2]+j['z']))
print(';'.join(o))
