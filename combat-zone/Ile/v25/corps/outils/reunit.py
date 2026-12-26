"""reunit.py : adds our bodies (jeu/sortie/corps_<n>) to a copy of perso.json/.bin for the bench, and writes their two pictures. The data of the game are only read."""
import json,os,sys
from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad/';C=S+'v25/corps/';d=json.load(open(S+'plus21/perso.json'));b=bytearray(open(S+'plus21/perso.bin','rb').read())
garde=[k for k in d['gens'] if k in('soldat','soldat2','raid')];L=sys.argv[1:]
for n in L:
    j=json.load(open(C+f'jeu/sortie/corps_{n}.json'));q=open(C+f'jeu/sortie/corps_{n}.bin','rb').read()
    while len(b)%8: b+=b'\0'
    o=len(b);b+=q
    for r in j['lod']: r['v']+=o;r['i']+=o
    j.pop('relief',None);d['gens'][n]=j
    for a,t,k in((f'jeu/sortie/page_{n}.png',f'p_{n}.webp',88),(f'jeu/sortie/relief_{n}.png',f'p_{n}_n.webp',90)): Image.open(C+a).convert('RGB').save(C+'f/'+t,quality=k,method=3);print(t,round(os.path.getsize(C+'f/'+t)/1e6,2),'Mo')
json.dump(d,open(C+'f/perso.json','w'),separators=(',',':'));open(C+'f/perso.bin','wb').write(b);print(list(d['gens'])[:12],len(b)/1e6)
