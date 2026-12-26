"""python3 crochets.py <Ile/> : the corrections of this folder (corr.json) on the copy of the base, then the hooks that only the tests need (essai.json, never delivered)."""
import json, os, sys
D = "/tmp/claude-0/s/676820219990/scratchpad/v2/zombies"
for P in (D + '/corr.json', D + '/essai.json'):
    for f, o, n in (json.load(open(P, encoding='utf8')) if os.path.exists(P) else []):
        t = open(sys.argv[1] + f, encoding='utf8').read(); k = t.count(o); assert k == 1, (f, k, o[:90]); open(sys.argv[1] + f, 'w', encoding='utf8').write(t.replace(o, n))
