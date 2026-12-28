"""rendu_fs.py out.jpg cols w h spp vue [vue…] : tout le lieu (terrain, batiments, objets) en rendu Blender. vue = u,v,z>u,v,z[,angle] en repere local. L'herbe du jeu n'y est pas."""
import sys,os,json,math,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/fort/';sys.path.insert(0,D+'donnees');import lieu_fs as LB
DO=D+'../terrain3/pret/';C=json.load(open(DO+'m2_carte.json'));G=json.load(open(DO+'m2_jeu.json'));H,S=LB.lis_sol(DO+'m2_sol.bin.gz',C);ZL=LB.refait(H,S,G);h=H[LB.I0:LB.I1,LB.J0:LB.J1]-ZL;K=S[:,LB.I0:LB.I1,LB.J0:LB.J1].astype(float)/255
from scipy import ndimage as nd
sol=lambda u,v:float(nd.map_coordinates(h,[[130-v],[u+130]],order=1)[0]);OU={}
for f in glob.glob(D+'../temoin/pret/tf_kit.json')+glob.glob(D+'../beton/pret/bf_kit.json')+glob.glob(D+'pret/*.json'):
    for n in json.load(open(f))['assets']: OU[n]=f
_C={}
def ouvre(n):
    f=OU[n]
    if f not in _C: _C[f]=(json.load(open(f)),np.fromfile(f[:-5]+'.bin',np.uint8))
    return _C[f]
def terrain():
    import bpy;sc=bpy.context.scene
    n=260;Y,X=np.mgrid[0:n,0:n];P=np.stack([X.ravel()-130.,130.-Y.ravel(),h.ravel()],1);i=(Y[:-1,:-1]*n+X[:-1,:-1]).ravel();F=np.stack([i,i+n,i+n+1,i+1],1);m=bpy.data.meshes.new('t');m.from_pydata(P.tolist(),[],F.tolist());her=np.clip(K[8]*2.1,0,1)[...,None];c=np.array([.30,.235,.15])*(.8+.4*np.random.default_rng(1).random((n,n,1)));c=c*(1-K[7][...,None])+np.array([.46,.40,.29])*K[7][...,None];c=c*(1-her*.8)+np.array([.20,.22,.085])*her*.8;c=c*(1-K[2][...,None]*.6)+.3*K[2][...,None]*.6
    q=m.color_attributes.new('c','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.concatenate([c,np.ones((n,n,1))],2).astype('f4').ravel());m.polygons.foreach_set('use_smooth',[True]*len(F));t=bpy.data.materials.new('t');t.use_nodes=True;N=t.node_tree;a=N.nodes.new('ShaderNodeVertexColor');a.layer_name='c';B=N.nodes['Principled BSDF'];N.links.new(a.outputs[0],B.inputs['Base Color']);B.inputs['Roughness'].default_value=1;m.materials.append(t);sc.collection.objects.link(bpy.data.objects.new('t',m))
B=json.load(open(D+'donnees/bots_fs.json')) if os.path.exists(D+'donnees/bots_fs.json') else dict(garde=LB.I);AJ=json.load(open(D+'donnees/ajouts_fs.json')) if os.path.exists(D+'donnees/ajouts_fs.json') else [];P=['%s@%g,%g,%g,%g'%(n,u,v,z if z is not None else sol(u,v),a) for n,u,v,z,a in LB.BATS+B['garde']+AJ if n in OU];P+=os.environ.get('EXTRA','').split();out,co_,w,hh,sp=sys.argv[1:6]
src=open(D+'donnees/rendu27.py').read();src=src.replace('j = json.load(open(f"{MOD}/{nom}.json")); B = np.fromfile(f"{MOD}/{nom}.bin", np.uint8);','j,B=ouvre(nom);').replace('lv or meubles(','0 and meubles(').replace('or n == "ind_signes"','or "signes" in n or "feuille" in n').replace('IMG[0] =','IMG[:0]=[D+"pret/",D+"../beton/pret/",D+"../temoin/pret/"]; _z =').replace('__file__','_FI').replace('elif O.get("sol") != "non": plan(float(O.get("sol", 0)) - .02, (.13, .20, .06))','else: terrain()')
assert 'else: terrain()' in src
V=[]
for v in sys.argv[6:]: p,t=v.split('>');p=p.split(',');V.append('%s,%s,%g>%s'%(p[0],p[1],float(p[2][1:])+sol(float(p[0]),float(p[1])) if p[2][0]=='s' else float(p[2]),t))
sys.argv=['x',out,co_,w,hh,*P,'spp='+sp,'--',*V];exec(compile(src,'rendu27','exec'),dict(globals(),_FI=D+'donnees/rendu27.py',__name__='__main__'))
