"""What changed in f/ : new or changed files, files nobody reads any more (taken out of this f/ only), weights; and that every picture asked for is there."""
import os,json
D='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/f/'; O='/tmp/claude-0/s/676820219990/scratchpad/v191/touche/f/'
MORT=[f'heros_{n}_{p}_{c}.webp' for n in('soldat','soldat2') for p in 'ab' for c in 'nr']+['heros_raid_a_n.webp','heros_raid_a_r.webp','p_soldat_n.webp','p_soldat2_n.webp','perso_heros_soldat.bin']
# soldat and soldat2 are the same shapes in the menus
_j=json.load(open(D+'heros_soldat.json'))
if open(D+'perso_heros_soldat2.bin','rb').read()==(open(D+'perso_heros_soldat.bin','rb').read() if os.path.exists(D+'perso_heros_soldat.bin') else open(D+'perso_heros_soldat2.bin','rb').read()): _j['de']='soldat2'; open(D+'h.x','w').write(json.dumps(_j)); os.replace(D+'h.x',D+'heros_soldat.json')
else: MORT.remove('perso_heros_soldat.bin')
for f in MORT:
    if os.path.exists(D+f): os.unlink(D+f)
a={f:os.stat(O+f) for f in os.listdir(O)}; b={f:os.stat(D+f) for f in os.listdir(D)}; neuf=[f for f in b if f not in a]; chg=[f for f in b if f in a and a[f].st_ino!=b[f].st_ino]; ote=[f for f in a if f not in b]
S=lambda L,m:sum(m[f].st_size for f in L)
print('neufs',len(neuf),S(neuf,b)//1000,'ko'); print('changés',len(chg),S(chg,b)//1000,'ko, avant',S(chg,a)//1000,'ko'); print('ôtés',len(ote),S(ote,a)//1000,'ko'); print('EN PLUS %.2f Mo'%((S(neuf,b)+S(chg,b)-S(chg,a)-S(ote,a))/1e6))
for f in sorted(neuf+chg,key=lambda f:-b[f].st_size)[:60]: print('  %6d ko %s %s'%(b[f].st_size//1000,'neuf  ' if f in neuf else 'changé',f))
J=json.load(open(D+'perso.json')); m=[]
for n,g in J['gens'].items():
    if n!='x':
        for x in(f'p_{n}.webp',f'p_{g.get("relief",n)}_n.webp'):
            if x not in b: m.append(x)
for n in('soldat','soldat2','raid','foret','nuit','neige','brique','acier','ocre'):
    h=json.load(open(D+f'heros_{n}.json')); m+=[x for x in [f'heros_{n}_{p}_c.webp' for p in 'ab']+[f'heros_{h["relief"][p]}_{p}_{c}.webp' for p in 'ab' for c in 'nr']+[f'perso_heros_{h.get("de",n)}.bin'] if x not in b]
print('MANQUE',m); json.dump({'neufs':sorted(neuf),'changes':sorted(chg),'otes':sorted(ote)},open(D+'../fichiers.json','w'),indent=0); print('ôtés :',' '.join(sorted(ote)))
