import re,ast,os,json
D='/tmp/claude-0/s/676820219990/scratchpad/v27/'
A=[];seen=set()
for l in open(D+'dedans/essai/tout_d.bat'):
    m=re.match(r'NU (\S+) (\[.*\])',l)
    if m and not re.search(r'_m\d$',m[1]): A+=[(m[1],*q) for q in ast.literal_eval(m[2])]
v=[q for q in A if q[5] is not None]
print('pieces (salles)',len(A),'traitees',len(v),'nues>50% avant',sum(q[3]>.5 for q in v),'apres',sum(q[4]>.5 for q in v),'| nu moyen',round(sum(q[3]*q[2] for q in v)/sum(q[2] for q in v),2),'->',round(sum(q[4]*q[2] for q in v)/sum(q[2] for q in v),2),'| passage < 1 m',sum(q[5]<.48 for q in v))
print('encore nues :',[(q[0],q[1],q[2],q[4]) for q in sorted(v,key=lambda q:-q[4]) if q[4]>.6][:24])
n=o=0;R=[]
for f in os.listdir(D+'dedans/modeles'):
    if f.startswith('sapins'): continue
    a=os.path.getsize(D+'dedans/modeles/'+f);b=os.path.getsize(D+'lieux2/modeles/'+f);n+=a;o+=b;
    if f.endswith('.json'):
        x,y=[json.load(open(D+r+'/modeles/'+f))['butin'] for r in('dedans','lieux2')];x!=y and R.append(f)
print('poids',round(o/1e6,1),'->',round(n/1e6,1),'Mo ; butin deplace :',R)
