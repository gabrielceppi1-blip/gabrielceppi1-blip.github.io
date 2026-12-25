"""v25entiere.py <folder> : the code of the whole V2.5 from its parts (the recipe of v25/assemble.py, its code half only), in a folder of ours. Nothing shared is written."""
import sys
S='/tmp/claude-0/s/676820219990/scratchpad/';o=sys.argv[1].rstrip('/')+'/';t=open(S+'v25/assemble.py',encoding='utf8').read();t=t[:t.index('# ---------- data ----------')];a="O=V+A.get('out','Final25')+'/'";assert t.count(a)==1
t=t.replace(a,'O='+repr(o));sys.argv=sys.argv[:1];exec(compile(t,'assemble','exec'));print('\n'.join('MAL '+m for m in mal) or 'tout se pose')
