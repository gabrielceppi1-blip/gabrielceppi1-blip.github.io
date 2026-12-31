import json,collections,sys
O=json.load(open(sys.argv[1]+'.json'));A=collections.defaultdict(list)
for o in O:
    n,x,y,z,t,s,L,l,h,mi,p9,air,enf,mu,qm,hs,dq=o
    if mi>.08: A['flotte'].append(o)
    elif p9>.3 and air>.35: A['penche'].append(o)
    if enf>.4 and h>.1: A['enfonce'].append(o)
    if mu<.5: A['mur'].append(o)
for k,v in A.items():
    print('==',k,len(v),collections.Counter(o[0].split('_')[0] for o in v).most_common(16))
    print('  ',collections.Counter(o[0] for o in v).most_common(45))
