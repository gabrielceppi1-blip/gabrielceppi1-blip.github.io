import sys,re
f,p=sys.argv[1:3];a,b=(int(v) for v in(sys.argv[3:5] or(200,400)));m=int(sys.argv[5]) if len(sys.argv)>5 else 3
t=open('/tmp/claude-0/s/676820219990/scratchpad/v26/Final26/'+f,encoding='utf8').read()
for i,k in enumerate(re.finditer(p,t)):
    if i>=m:break
    print(f'[{t.count(chr(10),0,k.start())+1}]',t[max(0,k.start()-a):k.end()+b].replace('\n','⏎'),'\n')
