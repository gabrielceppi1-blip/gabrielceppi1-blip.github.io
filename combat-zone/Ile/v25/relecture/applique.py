"""python3 applique.py <source dir> <new dir> [corr]: a copy with the corrections; every old text must be found once."""
import json,sys,os,shutil,glob
s,d=sys.argv[1:3];q=sys.argv[3] if len(sys.argv)>3 else 'corr_relecture.json';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
for f in glob.glob(s+'/*.js'):shutil.copy(f,d)
m=0
for c in json.load(open(q)):
    t=open(d+'/'+c[0]).read();k=t.count(c[1])
    if k!=1:print('TROUVÉ',k,'fois',c[0],c[1][:80]);m+=1;continue
    open(d+'/'+c[0],'w').write(t.replace(c[1],c[2]))
print('corrections',len(json.load(open(q))),'fautes',m)
