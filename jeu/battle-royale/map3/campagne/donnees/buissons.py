"""buissons.py : shrub_02 (Poly Haven, CC0) -> 4 buissons a 3 niveaux : moins de feuilles, un peu plus grandes ; mod/buisson_*.npz, pret/ca_buisson_col.webp"""
import sys;sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/donnees/conv.py',encoding='utf8').read().split("\nif __name__=='__main__'")[0])
sys.path.append('/tmp/claude-0/s/676820219990/scratchpad/equipes/transport/outils')
from table import iles
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'sk/shrub_02/scene.gltf');bpy.context.view_layer.update();rg=np.random.default_rng(2)
def moins(A,cible):
    I=iles(A);n=np.bincount(I);gros=n>40;f=min(1.,max(.02,(cible-0)/len(A)))
    if f>=.98: return A
    r=rg.random(len(n));garde=(r<f)
    if gros.any(): garde|=False
    if garde.sum()<6: garde=r<np.sort(r)[min(6,len(r)-1)]
    o=[];k=min(2.6,(1/f)**.5)
    c=np.stack([np.bincount(I,A[...,a].mean(1))/np.maximum(n,1) for a in(0,1,2)],1);w=garde[I];B=A[w].copy();B[...,:3]=c[I[w]][:,None]+(B[...,:3]-c[I[w]][:,None])*np.where(n[I[w]]>40,1.,k)[:,None,None];return B
for o in sorted((o for o in bpy.context.scene.objects if o.type=='MESH'),key=lambda o:o.name):
    A,_=lit(o);A=A.copy();P=A[...,:3].reshape(-1,3);a,b_=P.min(0),P.max(0);A[...,:3]-=[(a[0]+b_[0])/2,(a[1]+b_[1])/2,a[2]+.04];I=iles(A);n=np.bincount(I);L=[moins(A,c) for c in(3000,850,170)];q=o.name[-1];np.savez_compressed(D+'mod/buisson_%s.npz'%q,**{'n%d'%i:B.astype('f4') for i,B in enumerate(L)});print('buisson',q,len(A),'triangles',len(n),'morceaux, le plus gros',n.max(),'->',[len(B) for B in L],np.ptp(P,axis=0).round(2))
m=matiere(next(o for o in bpy.context.scene.objects if o.type=='MESH').material_slots[0].material);p=pix(m['col'],1024);print('alpha',float(p[...,3].min()),m['al'])
import glob,urllib.request as U
try:
    j=json.loads(U.urlopen(U.Request('https://api.polyhaven.com/files/shrub_02',headers={'User-Agent':'Mozilla/5.0 (asset fetch)'}),timeout=60).read());k=next((k for k in j if k=='Alpha'),None);print('cartes',list(j))
    if k: open(D+'sk/shrub_02/textures/alpha.png','wb').write(U.urlopen(U.Request(j[k]['1k'].get('png',j[k]['1k'].get('jpg'))['url'],headers={'User-Agent':'Mozilla/5.0 (asset fetch)'}),timeout=60).read())
except Exception as e: print('alpha',e)
al=[f for f in glob.glob(D+'sk/shrub_02/textures/*') if 'alpha' in f];al=np.asarray(Image.open(al[0]).convert('L').resize((1024,1024)),float)/255 if al else p[...,3]
c=p[...,:3]*np.array([1.05,1.06,.95]);Image.fromarray((np.dstack([c,al]).clip(0,1)*255).astype('u1'),'RGBA').save(D+'pret/ca_buisson_col.webp',quality=80,method=6)
