"""python3 ensemble.py : the folder ensemble/ (corps + pose, as the assembly must make it), to open true pages on it. Also writes a_poser_avec_pose.json: the edits of pose that must be left out."""
import json,os,shutil
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; E=S+'corps/ensemble/'; os.makedirs(E+'essais',exist_ok=True); shutil.rmtree(E+'neuf',ignore_errors=True); os.makedirs(E+'neuf')
SANS=("squelette=new T.Skeleton(os,H.map(p=>","const b=A.os.array[i*2],e=L[A.os.array[i*2+1]],","q2.premultiply(q1.identity().slerp(q4,.5))","os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}")
C=json.load(open(S+'corps/corr.json',encoding='utf8')); P=json.load(open(S+'pose/corr.json',encoding='utf8')); hors=[x for x in P if x[0]=='vue3.js' and x[1].startswith(SANS)]
for w in('corps','pose'):
    for f in os.listdir(S+w+'/neuf'): shutil.copy(S+w+'/neuf/'+f,E+'neuf/'+f)
json.dump(C+[x for x in P if x not in hors],open(E+'corr.json','w',encoding='utf8'),ensure_ascii=False); json.dump(hors,open(S+'corps/a_poser_avec_pose.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for f in('crochets.py',): shutil.copy(S+'corps/'+f,E+f)
for f in os.listdir(S+'corps/essais'): shutil.copy(S+'corps/essais/'+f,E+'essais/'+f)
shutil.rmtree(E+'f',ignore_errors=True); shutil.copytree(S+'corps/f',E+'f',copy_function=os.link)
for d in('log','vues'): os.makedirs(E+d,exist_ok=True)
for l in('Essai','Plan'):
    if not os.path.lexists(E+l): os.symlink(os.readlink(S+'corps/'+l),E+l)
m=open(S+'corps/moi.sh').read().replace('v191/corps PORT=9380','v191/corps/ensemble PORT=9382'); open(E+'moi.sh','w').write(m); print(len(C),'+',len(P)-len(hors),'corrections ; laissées de côté',len(hors))
