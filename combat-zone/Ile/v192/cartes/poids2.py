# weight as it will be in the page (deflate): shapes + light + new pictures; and which pictures are only of this map
import zlib,sys,os,json,glob
S='/tmp/claude-0/s/676820219990/scratchpad/v192/';im={}
for f in glob.glob(S+'cartes/*/sortie/images.txt'): im[f.split('/')[-3]]=set(open(f).read().split())
for i in sys.argv[1:]:
    b=open(f'{S}cartes/{i}/sortie/plus_esc_{i}.bin','rb').read(); z=len(zlib.compress(b,9)); l=os.path.getsize(f'{S}cartes/{i}/sortie/esc_{i}_lum.webp'); j=os.path.getsize(f'{S}cartes/{i}/sortie/plus_esc_{i}.json')
    P=sorted(((os.path.getsize(S+'outils/images/'+n),n,sum(n in v for k,v in im.items() if k not in('essai','essai2'))) for n in im[i]),reverse=True); print(i,'formes %.2f -> %.2f, lumière %.2f, fiche %.2f, images %.2f (propres %.2f) ; total page %.2f'%(len(b)/1e6,z/1e6,l/1e6,j/1e6,sum(p[0] for p in P)/1e6,sum(p[0] for p in P if p[2]<2)/1e6,(z+l+j+sum(p[0] for p in P))/1e6)); print('  ',[(n,s//1000,k) for s,n,k in P])
