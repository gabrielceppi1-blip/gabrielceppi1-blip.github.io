import sys,json
J=json.load(open(sys.argv[1])); t=0
for d in sorted(J['parts'],key=lambda d:-d['i'])[:24]: print(d['c'],d['m'],d['i']//3,'tri',d['n'],'pts',(d['n']*(8+4+4+4)+d['i']*(4 if d['w'] else 2))//1000,'Ko')
