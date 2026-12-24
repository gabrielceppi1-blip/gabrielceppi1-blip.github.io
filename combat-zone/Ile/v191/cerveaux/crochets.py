"""python3 crochets.py <Ile/> : the corrections of this folder (corr.json) on the copy of the assembled sources."""
import json, os, sys
P = os.path.dirname(os.path.abspath(__file__)) + '/corr.json'
for f, o, n in (json.load(open(P, encoding='utf8')) if os.path.exists(P) else []):
    t = open(sys.argv[1] + f, encoding='utf8').read(); k = t.count(o); assert k == 1, (f, k, o[:90]); open(sys.argv[1] + f, 'w', encoding='utf8').write(t.replace(o, n))
