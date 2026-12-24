import sys,json
D='/tmp/claude-0/s/676820219990/scratchpad/v2/esc/log/';L=[]
for s in open(D+'.p',encoding='utf8').read().split('@@\n'):
    s=s.split('\n')[0]
    if len(s)%7 or 'ERREUR' in s: print('morceau étrange',len(s),s[:60]);continue
    for i in range(0,len(s),7): q=[ord(c)-48 for c in s[i:i+7]];L.append([round((q[0]*64+q[1])/20-50,2),round((q[2]*64+q[3])/20-50,2),round((q[4]*64+q[5])/20-30,2),q[6]])
json.dump(L,open(D+f'places_{sys.argv[1]}.json','w'));print('places gardées',sys.argv[1],len(L))
