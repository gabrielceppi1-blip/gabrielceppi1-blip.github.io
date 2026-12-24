"""python3 sync192.py : plus192 = the data of the delivered 1.9.1 + what the maps of the 1.9.2 have brought (hard links, never written in place)."""
import os
S='/tmp/claude-0/s/676820219990/scratchpad/';A=S+'v192/pose/f/';B=S+'plus192/';os.makedirs(B,exist_ok=True);n=0
a=set(os.listdir(A));b=set(os.listdir(B))
for f in b-a: os.remove(B+f);n+=1
for f in a:
    if not os.path.isfile(A+f): continue
    if f in b and os.stat(A+f).st_ino==os.stat(B+f).st_ino: continue
    os.link(A+f,B+'.n');os.replace(B+'.n',B+f);n+=1
print(n,'fichiers changés,',len(os.listdir(B)),'en tout,',round(sum(os.path.getsize(B+f) for f in os.listdir(B))/1e6,1),'Mo')
