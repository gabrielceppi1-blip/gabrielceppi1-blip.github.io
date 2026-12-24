"""The corrections of the three testers in one list (verif/corr_verif.json), tried on a copy of the assembled sources. When two of them repaired the same place, the more complete one is kept."""
import json, os, shutil, sys
S = '/tmp/claude-0/s/676820219990/scratchpad/v18/'; T = S + 'Tout_essai/'; shutil.rmtree(T, ignore_errors=True); shutil.copytree(S + 'Tout_nu' if os.path.isdir(S + 'Tout_nu') else S + 'Tout', T); L = []
SAUF = {'verif': ('const r=BR.offer();if(r)return r;', 'function offer(yaw){', 'return b&&{t:b.open?')}          # E between a door and a weapon: the other tester's version
for d in ('verif', 'verif2', 'duo'):
    p = f'{S}{d}/corr.json'
    if not os.path.exists(p): print('rien', d); continue
    for f, o, n in json.load(open(p, encoding='utf8')):
        if any(x in o for x in SAUF.get(d, ())) or d == 'verif' and 'devant:!b.open' in n: print('  laissé', d, f, o[:50]); continue
        t = open(T + f, encoding='utf8').read(); k = t.count(o)
        if k != 1: print('À REPRENDRE', d, f, k, 'fois :', o[:140].replace('\n', '⏎')); continue
        open(T + f, 'w', encoding='utf8').write(t.replace(o, n)); L.append([f, o, n])
json.dump(L, open(S + 'verif/corr_verif.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(L), 'corrections réunies')
