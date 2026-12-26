"""python3 crochets.py <Ile/> : corr.json on the copy of the sources; with VU=1 also what spies on the page (corr_vu.json)."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
for P in [D + '/corr.json'] + ([D + '/corr_vu.json'] if os.environ.get('VU') else []):
    for f, o, n in (json.load(open(P, encoding='utf8')) if os.path.exists(P) else []):
        t = open(sys.argv[1] + f, encoding='utf8').read(); k = t.count(o); assert k == 1, (P, f, k, o[:90]); open(sys.argv[1] + f, 'w', encoding='utf8').write(t.replace(o, n))
