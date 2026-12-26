"""python3 avec_pose.py [other workshops…] : corps + pose together, in IleP/ (what the assembly must give). Prints the edits that must be left out."""
import json,os,shutil,sys
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; D=S+'corps/IleP/'; shutil.rmtree(D,ignore_errors=True); shutil.copytree(S+'Base',D); hors=[]
SANS=("squelette=new T.Skeleton(os,H.map(p=>","const b=A.os.array[i*2],e=L[A.os.array[i*2+1]],","q2.premultiply(q1.identity().slerp(q4,.5))","os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}")
for w in['corps','pose']+sys.argv[1:]:
    for f in os.listdir(S+w+'/neuf'): shutil.copy(S+w+'/neuf/'+f,D+f)
    for f,o,n in json.load(open(S+w+'/corr.json',encoding='utf8')):
        if w=='pose' and f=='vue3.js' and o.startswith(SANS): hors.append([w,f,o[:80]]); continue
        t=open(D+f,encoding='utf8').read(); k=t.count(o)
        if k!=1: print('PAS POSÉ',w,f,k,repr(o[:110])); continue
        open(D+f,'w',encoding='utf8').write(t.replace(o,n))
print('laissées de côté :',*hors,sep='\n  ')
