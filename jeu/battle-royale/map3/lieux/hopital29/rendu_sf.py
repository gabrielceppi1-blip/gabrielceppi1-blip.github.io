"""rendu_bf.py : rendus Blender des pieces de BETON-FRAIS.  py.sh rendu_bf.py planche out.jpg [noms…]  ou  py.sh rendu_bf.py scene out.jpg cols w h piece@x,y,z,deg … -- px,py,pz>tx,ty,tz[,fov] …
prend les modeles dans pret/*.json de l'endroit et du temoin"""
import sys,os,json,math,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/';OU={}
for f in sorted(glob.glob(D+'../temoin/pret/tf_kit.json')+glob.glob(D+'../beton/pret/bf_kit.json')+glob.glob(D+'../vertige/pret/vt_kit.json')+glob.glob(D+'../final/pret3/m2_objets.json')+glob.glob(D+'pret/sf_*.json')+glob.glob(D+'pret/entrepot_sf*.json')):
    for n in json.load(open(f))['assets']: OU[n]=f
_C={}
def ouvre(n):
    f=OU[n]
    if f not in _C:
        _C[f]=(json.load(open(f)),np.fromfile(f[:-5]+'.bin',np.uint8))
        if 'm2_objets' in f: [m.setdefault('couleur','sf_enduit_col.webp') for m in _C[f][0]['mats'].values()]
    return _C[f]
def TERR(bpy,sc):
    z=np.load(D+'donnees/terrain_sf.npz');u,v,h,k=z['u'],z['v'],z['h'],z['k'];N,M=u.shape;I=np.arange(N*M).reshape(N,M);m=bpy.data.meshes.new('terrain');m.from_pydata(np.stack([u,v,h],2).reshape(-1,3).tolist(),[],np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],2).reshape(-1,4).tolist())
    for i,(c,c2,e) in enumerate((((.12,.17,.05),(.20,.22,.09),.35),((.11,.11,.105),(.17,.165,.155),.8),((.40,.38,.34),(.52,.49,.44),1.6),((.50,.44,.36),(.62,.56,.47),2.2))):
        q=bpy.data.materials.new('t%d'%i);q.use_nodes=True;t=q.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.95;n=t.nodes.new('ShaderNodeTexNoise' if i<2 else 'ShaderNodeTexBrick');r=t.nodes.new('ShaderNodeTexCoord');t.links.new(r.outputs['Object'],n.inputs['Vector'])
        if i<2: n.inputs['Scale'].default_value=e;n.inputs['Detail'].default_value=9;w=t.nodes.new('ShaderNodeValToRGB');w.color_ramp.elements[0].position=.35;w.color_ramp.elements[1].position=.68;w.color_ramp.elements[0].color=(*c,1);w.color_ramp.elements[1].color=(*c2,1);t.links.new(n.outputs[0],w.inputs[0]);t.links.new(w.outputs[0],b.inputs['Base Color'])
        else: n.inputs['Scale'].default_value=e;n.inputs['Color1'].default_value=(*c,1);n.inputs['Color2'].default_value=(*c2,1);n.inputs['Mortar'].default_value=(.2,.19,.17,1);n.inputs['Mortar Size'].default_value=.012;t.links.new(n.outputs[0],b.inputs['Base Color'])
        m.materials.append(q)
    m.polygons.foreach_set('material_index',k.astype(np.int32).ravel());sc.collection.objects.link(bpy.data.objects.new('terrain',m))
if __name__=='__main__':
    src=open(D+'donnees/rendu27.py').read();src=src.replace('j = json.load(open(f"{MOD}/{nom}.json")); B = np.fromfile(f"{MOD}/{nom}.bin", np.uint8);','j,B=ouvre(nom);').replace('lv or meubles(','0 and meubles(').replace('or n == "ind_signes"','or "signes" in n').replace('IMG[0] =','IMG[:0]=[D+"pret/",D+"../vertige/pret/",D+"../fort/pret/",D+"../braise/pret/",D+"../beton/pret/",D+"../temoin/pret/",D+"../final/pret3/"]; _z =').replace('__file__','_FI')
    if 'import controle27' in src: pass
    m=sys.argv[1];out=sys.argv[2]
    if m=='planche':
        N=sys.argv[3:] or [n for n in OU if OU[n].endswith('sf_kit.json')];P=[];V=[]
        for i,n in enumerate(N):
            t=ouvre(n)[0]['assets'][n]['taille'];x,y=i%9*60-240,i//9*60;c=[(t[k]+t[k+3])/2 for k in range(3)];r=max(.9,math.dist(t[:3],t[3:])/2);d=r*2.15;P.append('%s@%g,%g,0,0'%(n,x,y));V.append('%f,%f,%f>%f,%f,%f,34'%(x+c[0]+d*.62,y+c[1]-d*.70,c[2]+d*.38,x+c[0],y+c[1],c[2]))
        sys.argv=['x',out,'9','300','225',*P,'spp=10','--',*V];print(' | '.join('%d %s'%(i,n) for i,n in enumerate(N)))
    else: sys.argv=['x']+sys.argv[2:]
    if os.path.exists(D+'donnees/terrain_sf.npz') and 'sol=non' in sys.argv: src=src.replace('sun = bpy.data.lights.new("s", "SUN");','_TERR(bpy,sc); sun = bpy.data.lights.new("s", "SUN");',1)
    exec(compile(src,'rendu27','exec'),dict(globals(),_TERR=TERR,_FI=D+'donnees/rendu27.py',__name__='__main__'))
