"""rendu_bf.py : rendus Blender des pieces de BETON-FRAIS.  py.sh rendu_bf.py planche out.jpg [noms…]  ou  py.sh rendu_bf.py scene out.jpg cols w h piece@x,y,z,deg … -- px,py,pz>tx,ty,tz[,fov] …
prend les modeles dans pret/*.json de l'endroit et du temoin"""
import sys,os,json,math,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/';OU={}
for f in sorted(glob.glob(D+'../temoin/pret/tf_kit.json')+glob.glob(D+'../beton/pret/bf_kit.json')+glob.glob(D+'../vertige/pret/vt_kit.json')+glob.glob(D+'../fort/pret/fs_kit.json')+glob.glob(D+'pret/ml_kit*.json')+glob.glob(D+'essai/ml_*.json')+glob.glob(D+'pret/entrepot_ml*.json')):
    for n in json.load(open(f))['assets']: OU[n]=f
_C={}
def ouvre(n):
    f=OU[n]
    if f not in _C: _C[f]=(json.load(open(f)),np.fromfile(f[:-5]+'.bin',np.uint8))
    return _C[f]
if __name__=='__main__':
    src=open(D+'donnees/rendu27.py').read();src=src.replace('j = json.load(open(f"{MOD}/{nom}.json")); B = np.fromfile(f"{MOD}/{nom}.bin", np.uint8);','j,B=ouvre(nom);').replace('lv or meubles(','0 and meubles(').replace('or n == "ind_signes"','or "signes" in n').replace('IMG[0] =','IMG[:0]=[D+"essai/",D+"pret/",D+"../beton/pret/",D+"../vertige/pret/",D+"../fort/pret/",D+"../temoin/pret/"]; _z =').replace('__file__','_FI')
    if 'import controle27' in src: pass
    m=sys.argv[1];out=sys.argv[2]
    if m=='planche':
        N=sys.argv[3:] or [n for n in OU if OU[n].endswith('ml_kit.json')];P=[];V=[]
        for i,n in enumerate(N):
            t=ouvre(n)[0]['assets'][n]['taille'];x,y=i%9*60-240,i//9*60;c=[(t[k]+t[k+3])/2 for k in range(3)];r=max(.9,math.dist(t[:3],t[3:])/2);d=r*2.15;P.append('%s@%g,%g,0,0'%(n,x,y));V.append('%f,%f,%f>%f,%f,%f,34'%(x+c[0]+d*.62,y+c[1]-d*.70,c[2]+d*.38,x+c[0],y+c[1],c[2]))
        sys.argv=['x',out,'9','300','225',*P,'spp=10','--',*V];print(' | '.join('%d %s'%(i,n) for i,n in enumerate(N)))
    else: sys.argv=['x']+sys.argv[2:]
    exec(compile(src,'rendu27','exec'),dict(globals(),_FI=D+'donnees/rendu27.py',__name__='__main__'))
