"""essai5.py : la map sans les meubles de vie4, puis pose_vie4.py relance dessus (copie en liens dans essai5/) ; compte ce qui est vraiment pose et enterre"""
import json,os,shutil,subprocess,sys,collections
I=os.path.dirname(os.path.abspath(__file__))+'/';E=I+'../../final/etat/';D=I+'essai5/';shutil.rmtree(D,ignore_errors=True)
for s in('pret','data'):
    os.makedirs(D+s)
    for f in os.listdir(E+s): os.symlink(os.path.realpath(E+s+'/'+f),D+s+'/'+f)
old=collections.defaultdict(list)
for b,l in json.load(open(I+'poses_avant5.json')):
    for _,o in l:
        for a in o: old[a[0]].append(a[1:4])
for f in('pret/m2_carte.json','pret/m2_reseau.json','data/m2_placements.json'):
    j=json.load(open(E+f));os.remove(D+f);n=0
    if 'inst' in j:
        for m,L in old.items():
            for q in j['inst'].get(m,[]):
                if any(abs(q[0]-x)<.12 and abs(q[1]-y)<.12 and abs(q[2]-z)<.6 for x,y,z in L): q[2]=-500.;n+=1
    json.dump(j,open(D+f,'w'));print(f,'meubles de vie4 retires',n)
c=lambda:(lambda C:sum(q[2]>-100 for l in C['inst'].values() for q in l))(json.load(open(D+'pret/m2_carte.json')))
a=c();r=subprocess.run([sys.executable,I+'../pose.py',D+'pret',D+'data'],env={**os.environ,'SEULS':'vie4'},capture_output=True,text=True);print(r.stdout[-900:],r.stderr[-600:]);print('objets visibles',a,'->',c())
