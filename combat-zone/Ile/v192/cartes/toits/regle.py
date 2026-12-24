# regle.py <id> key=value… : changes the words of the air in the sheet that is already cooked (to try without cooking again)
import sys,json
f=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{sys.argv[1]}/sortie/plus_esc_{sys.argv[1]}.json'; J=json.load(open(f)); a=J['carte']['air']
for k in sys.argv[2:]:
    k,v=k.split('=',1); v=json.loads(v); o=a
    if k.startswith('film.'): o=a['film']; k=k[5:]
    o[k]=v
json.dump(J,open(f,'w'),separators=(',',':'),ensure_ascii=False); print(a)
