import json,sys
for f in sys.argv[1:]:
    j=json.load(open(f)); print('=====',f)
    print('nodes',len(j['nodes']),'meshes',len(j['meshes']),'skins',len(j.get('skins',[])),'anims',len(j.get('animations',[])))
    for i,m in enumerate(j['materials']): print(' mat',i,m['name'],m.get('alphaMode'),m.get('doubleSided'),json.dumps(m.get('extensions',{}))[:300],json.dumps(m.get('pbrMetallicRoughness',{}))[:300])
    for i,m in enumerate(j['meshes']):
        for p in m['primitives']: a=p['attributes']; ac=j['accessors']; print(' mesh',i,m.get('name'),'mat',p.get('material'),'v',ac[a['POSITION']]['count'],'t',ac[p['indices']]['count']//3,sorted(a),[round(x,3) for x in ac[a['POSITION']]['min']],[round(x,3) for x in ac[a['POSITION']]['max']])
    def pr(i,d):
        n=j['nodes'][i]; print('  '*d,i,n.get('name'),'mesh',n.get('mesh'),'skin',n.get('skin'),'T',[round(x,3) for x in n.get('translation',[])] ,'R',[round(x,3) for x in n.get('rotation',[])],'S',[round(x,3) for x in n.get('scale',[])],'M' if 'matrix' in n else '')
        for c in n.get('children',[]): pr(c,d+1)
    if len(j['nodes'])<130:
        for r in j['scenes'][0]['nodes']: pr(r,1)
    print('images',[ (i,x.get('uri')) for i,x in enumerate(j['images'])])
