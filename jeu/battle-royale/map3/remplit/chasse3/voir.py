import json,os,sys,collections as c
J=json.load(open(os.path.join(os.environ.get('SORT','tmp'),'marche.json')));I=J['invisibles'];V=J['traverses']
print('contacts invisibles',sum(i[0] for i in I),'endroits',len(I));m=c.defaultdict(lambda:[0,0,None])
for i in I: e=m[i[1]];e[0]+=i[0];e[1]+=1;e[2]=e[2] or i[2:6]
[print(k,v) for k,v in sorted(m.items(),key=lambda t:-t[1][0])[:int(sys.argv[1])]]
m=c.defaultdict(lambda:[0,0,None])
for v in V: e=m[(v[1],v[8])];e[0]+=v[0];e[1]+=1;e[2]=e[2] or v[3:8]
print('TRAVERSES',len(V),'modeles',len(m));[print(*k,round(v[0],1),v[1:]) for k,v in sorted(m.items(),key=lambda t:-t[1][0])[:int(sys.argv[1])]]
