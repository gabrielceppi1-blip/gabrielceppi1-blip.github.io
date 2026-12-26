# plus191 = the data of the 1.9 + what each workshop adds or changes (real files of its f/, that are no longer the shared ones)
S=/tmp/claude-0/s/676820219990/scratchpad; N=$S/v191; mkdir -p $S/plus191; python3 - <<'P'
import os,shutil,filecmp
S='/tmp/claude-0/s/676820219990/scratchpad/';N=S+'v191/';D=S+'plus191/'
for f in os.listdir(S+'plus19'):
    if not os.path.exists(D+f): os.link(S+'plus19/'+f,D+f)
for d in ['corps','pose','touche','mouvement','eau','gilet','combats','cerveaux','pause','amis','femme','tenues','menus','etabli','classes','stand','charge','moi']:
    if not os.path.isdir(N+d+'/f'): continue
    for f in sorted(os.listdir(N+d+'/f')):
        p=N+d+'/f/'+f
        if not os.path.isfile(p): continue
        o=S+'plus19/'+f
        if os.path.exists(o) and (os.stat(o).st_ino==os.stat(p).st_ino or filecmp.cmp(o,p,False)): continue
        if os.path.exists(D+f) and filecmp.cmp(D+f,p,False): continue
        shutil.copy(p,D+'.n');os.replace(D+'.n',D+f);print(d,f,os.path.getsize(p)//1000,'ko')
import json
for d in ('corps','femme'):
    q=N+d+'/fichiers.json'
    if os.path.exists(q):
        for f in json.load(open(q)).get('otes',[]):
            if os.path.exists(D+f): os.remove(D+f);print('ôté',f)
print(len(os.listdir(D)),'fichiers')
P
