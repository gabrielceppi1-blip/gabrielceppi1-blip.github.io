"""images29.py : copie dans pret/ les images du kit de facades dont nos modeles ont besoin. Se relance sans degat."""
import glob,re,os,shutil
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'stade29/pret/';s=set()
for f in glob.glob(D+'*.json'): s|=set(re.findall(r'[\w-]+\.webp',open(f).read()))
for f in sorted(s):
    if not os.path.exists(D+f):
        if f.startswith('im_'): shutil.copyfile(S+'batir/pret/'+f,D+f)
        elif f.startswith('cf_'): print('IMAGE ABSENTE',f)
        elif not any(os.path.exists(S+d+f) for d in('vertige/pret/','beton/pret/','temoin/pret/','final/pret3/','final/etat/pret/')): print('a verifier',f)
