# The edits of the shared files are in corr_largages.json: [file, old text found exactly once, new text]
import json,sys
R=sys.argv[1].rstrip('/')+'/'
for f,o,n in json.load(open('corr_largages.json',encoding='utf8')):
    t=open(R+f,encoding='utf8').read();k=t.count(o)
    if k!=1: print('A REPRENDRE',f,k,'fois :',o[:120]);continue
    open(R+f,'w',encoding='utf8').write(t.replace(o,n))
