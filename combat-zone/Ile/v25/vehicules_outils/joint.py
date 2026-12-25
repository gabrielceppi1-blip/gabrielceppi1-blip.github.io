"""sortie/m/*.json → sortie/f/plus_vehicules.json + .bin"""
import json,os,glob
V='/tmp/claude-0/s/676820219990/scratchpad/v25/vehicules/sortie/';J=dict(assets={},mats={});B=bytearray();N=['pickup','citadine','berline','police','rechange','tout_terrain','fourgon','ambulance','minibus','livraison','benne','citerne','pompiers','car','tracteur','remorque','quad','camion_armee']
for n in N:
    if not os.path.exists(V+f'm/{n}.json'):continue
    j=json.load(open(V+f'm/{n}.json'));vu=set()
    while len(B)%4:B.append(0)
    o=len(B);B+=open(V+f'm/{n}.bin','rb').read()
    for a in j['assets'].values():
        a['col']['p']+=o
        for L in a['parts'].values():
            for p in L:
                for k in('p','r','u','x','c'):
                    if k in p:p[k]+=o
    J['assets'].update(j['assets']);J['mats'].update(j['mats'])
json.dump(J,open(V+'f/plus_vehicules.json','w'),separators=(',',':'));open(V+'f/plus_vehicules.bin','wb').write(B);print(len(J['assets']),'objets',len(B)//1024,'Ko',sum(p['i'] for a in J['assets'].values() for L in a['parts'].values() for p in L)//3,'triangles')
