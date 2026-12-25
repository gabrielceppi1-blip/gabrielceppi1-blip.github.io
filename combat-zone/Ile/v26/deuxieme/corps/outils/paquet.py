"""paquet.py <skin>… : what the game loads: jeu/data/corps25.json + corps25.bin (all the bodies together), p_<skin>.webp, p_<skin>_n.webp, anim25.*"""
import json,os,sys,shutil
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/';O=C+'jeu/data/';os.makedirs(O,exist_ok=True);b=bytearray();G={}
for n in sys.argv[1:]:
    j=json.load(open(C+f'jeu/sortie/corps_{n}.json'));q=open(C+f'jeu/sortie/corps_{n}.bin','rb').read()
    while len(b)%8: b+=b'\0'
    o=len(b);b+=q
    for r in j['lod']: r['v']+=o;r['i']+=o
    j.pop('relief',None);G[n]=j
    for t in(f'p_{n}.webp',f'p_{n}_n.webp'): shutil.copyfile(C+'f/'+t,O+t)
    if n.startswith('braise'): j['tard']=1
json.dump(dict(gens=G),open(O+'perso_corps25.json','w'),separators=(',',':'));open(O+'perso_corps25.bin','wb').write(b)
for t in('anim25.json','anim25.bin'): shutil.copyfile(C+'jeu/'+t,O+t)
shutil.copyfile('/tmp/claude-0/s/676820219990/scratchpad/v25/armes/prises.json',O+'prises25.json')
t=0
for f in sorted(os.listdir(O)): s=os.path.getsize(O+f);t+=s;print(f,round(s/1e6,2),'Mo')
print('total',round(t/1e6,1),'Mo')

os.system(f'{sys.executable} {C}outils/normales.py {C}jeu/data/perso_corps25.json {C}jeu/data/perso_corps25.bin')  # no point without a normal
