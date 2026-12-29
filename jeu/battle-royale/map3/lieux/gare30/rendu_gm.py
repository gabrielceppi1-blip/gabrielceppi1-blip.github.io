"""rendu_gm.py out.jpg cols w h spp vue [vue...] : tout le lieu (terrain, batiments, objets) en rendu Blender. vue = u,v,z>u,v,z[,angle] en repere local (sZ : Z au-dessus du sol). L'herbe du jeu n'y est pas. py.sh rendu_gm.py ..."""
import sys,os,json,math,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/gare30/';sys.path.insert(0,D+'donnees');import lieu_gm as LB,plan_gm as PB
DO=os.environ.get('PRET',D+'../final/pret3/').rstrip('/')+'/';C=json.load(open(DO+'m2_carte.json'));G=json.load(open(DO+'m2_jeu.json'));H,S=LB.lis_sol(DO+'m2_sol.bin.gz',C)
if os.path.exists(D+'donnees/avant_gm.npz'):
    z=np.load(D+'donnees/avant_gm.npz');b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0']
ZL=LB.refait(H,S,G);n=2*LB.RY;y0,x0=LB._y,LB._x;h=H[LB.I0:LB.I1,LB.J0:LB.J1]-ZL;K=S[:,LB.I0:LB.I1,LB.J0:LB.J1].astype(float)/255
from scipy import ndimage as nd
def sol(u,v): x,y=PB.W(u,v);return float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0])-ZL
OU={}
for f in glob.glob(D+'../temoin/pret/tf_kit.json')+glob.glob(D+'../beton/pret/bf_kit.json')+glob.glob(D+'../vertige/pret/vt_kit.json')+glob.glob(D+'pret/*.json'):
    for q in json.load(open(f))['assets']: OU[q]=f
_C={}
def ouvre(n):
    f=OU[n]
    if f not in _C: _C[f]=(json.load(open(f)),np.fromfile(f[:-5]+'.bin',np.uint8))
    return _C[f]
def terrain():
    import bpy;sc=bpy.context.scene;R=np.random.default_rng(1)
    Y,X=np.mgrid[0:n,0:n];P=np.stack([LB.U.ravel(),LB.V.ravel(),h.ravel()],1);i=(Y[:-1,:-1]*n+X[:-1,:-1]).ravel();F=np.stack([i,i+n,i+n+1,i+1],1);m=bpy.data.meshes.new('t');m.from_pydata(P.tolist(),[],F.tolist());gr=.85+.3*R.random((n,n,1))
    c=np.array([.30,.24,.16])*gr;L_=lambda c,k,q:c*(1-k[...,None])+np.array(q)*gr*k[...,None];c=L_(c,K[11],[.36,.33,.29]);c=L_(c,np.clip(K[8]*2.1,0,1)*.85,[.20,.23,.085]);t=K[3]*255;c=L_(c,K[7]*(t>200),[.17,.17,.17]);c=L_(c,K[7]*(t<30),[.56,.50,.41]);c=L_(c,K[7]*((t>=30)&(t<=200)),[.44,.42,.39])
    q=m.color_attributes.new('c','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.concatenate([c,np.ones((n,n,1))],2).astype('f4').ravel());m.polygons.foreach_set('use_smooth',[True]*len(F));t=bpy.data.materials.new('t');t.use_nodes=True;N=t.node_tree;a=N.nodes.new('ShaderNodeVertexColor');a.layer_name='c';B=N.nodes['Principled BSDF'];N.links.new(a.outputs[0],B.inputs['Base Color']);B.inputs['Roughness'].default_value=1;m.materials.append(t);sc.collection.objects.link(bpy.data.objects.new('t',m))
B=json.load(open(D+'donnees/bots_gm.json'));AJ=json.load(open(D+'donnees/ajouts_gm.json'));P=['%s@%g,%g,%g,%g'%(q[0],q[1],q[2],q[3] if q[3] is not None else sol(q[1],q[2]),q[4]) for q in LB.BATS+(LB.I if 'AVANT' in os.environ else B['garde']+AJ) if q[0] in OU]+['gm_voie@%g,%g,0,0'%(u,PB.VRAI) for u in range(-96,97,16)];P=os.environ['SEULS'].split() if 'SEULS' in os.environ else P;print('objets',len(P),'absents',sorted({q[0] for q in LB.I+AJ if q[0] not in OU}))
out,co_,w,hh,sp=sys.argv[1:6]
src=open(D+'donnees/rendu27.py').read();src=src.replace('j = json.load(open(f"{MOD}/{nom}.json")); B = np.fromfile(f"{MOD}/{nom}.bin", np.uint8);','j,B=ouvre(nom);').replace('lv or meubles(','0 and meubles(').replace('or n == "ind_signes"','or "signes" in n or "feuille" in n').replace('IMG[0] =','IMG[:0]=[D+"pret/",D+"../vertige/pret/",D+"../beton/pret/",D+"../temoin/pret/"]; _z =').replace('__file__','_FI').replace('elif O.get("sol") != "non": plan(float(O.get("sol", 0)) - .02, (.13, .20, .06))','else: terrain()')
assert 'else: terrain()' in src
V=[]
for v in sys.argv[6:]: p,t=v.split('>');p=p.split(',');V.append('%s,%s,%g>%s'%(p[0],p[1],float(p[2][1:])+sol(float(p[0]),float(p[1])) if p[2][0]=='s' else float(p[2]),t))
sys.argv=['x',out,co_,w,hh,*P,'spp='+sp,'--',*V];exec(compile(src,'rendu27','exec'),dict(globals(),_FI=D+'donnees/rendu27.py',__name__='__main__'))
