import bpy, sys, json, math, os, numpy as np
from mathutils import Vector
from PIL import Image, ImageDraw
S="/tmp/claude-0/s/676820219990/scratchpad/"; ACT=json.load(open(S+"v25/industrie/actifs.json")); IMG=[S+"v25/pret/industrie/",S+"v22/pret/",S+"plus21/"]
L=[n for n in ACT if n.startswith("d_") and "tapis_" not in n]+"casiers etagere_rouillee chariot_outils servante televiseur canape_dehors jouets poussette palettes palette_seule valise valises velo machine_cafe chariot_cafe chaise_plastique chaises_plastique caisse caisse_b carton sac fut pneu armoire linge botte botte_ronde escabeau diable bac_vert bac_bleu banc_vert banc_bois telephone barriere_rouge table_nuit chaise_bois detritus sacs_ciment touret table_carte rayonnage caddies borne_incendie tracteur tracteur_rouge voiture auto_bleue camionnette".split()+["d_tapis_%d"%i for i in range(18)]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; M={}; C=15; P=2.6; lab=[]
for i,n in enumerate(L):
    v,f=ACT[n]; d=json.load(open(S+"plus21/"+f)); b=np.fromfile(S+"plus21/"+f[:-5]+".bin",np.uint8); mm=d.get("mats",d.get("materials",{})); X,Y=i%C*P,-(i//C)*P; mx=max(max(p["sz"][:2]) for p in v["parts"]["near"]); k=min(1,2.3/mx); lab.append((n,X,Y))
    for p in v["parts"]["near"]:
        Q=(b[p["p"]:p["p"]+p["n"]*8].view(np.uint16).reshape(-1,4)[:,:3]/65535.*np.array(p["sz"])+np.array(p["mn"]))*k+[X,Y,0]; I=b[p["x"]:p["x"]+p["i"]*(4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int); U=b[p["u"]:p["u"]+p["n"]*8].view(np.float32).reshape(-1,2); m=bpy.data.meshes.new(n); m.from_pydata(Q.tolist(),[],I.reshape(-1,3).tolist()); uv=m.uv_layers.new(); V=U[I].copy(); V[:,1]=1-V[:,1]; uv.data.foreach_set("uv",V.astype(np.float32).ravel()); q=p["m"]
        if (f,q) not in M:
            t=M[(f,q)]=bpy.data.materials.new(q); t.use_nodes=True; h=t.node_tree; bs=h.nodes["Principled BSDF"]; F=(mm.get(q) or {}).get("couleur"); pt=next((w+F for w in IMG if F and os.path.exists(w+F)),None)
            if pt: im=h.nodes.new("ShaderNodeTexImage"); im.image=bpy.data.images.load(pt,check_existing=True); h.links.new(im.outputs["Color"],bs.inputs["Base Color"])
        m.materials.append(M[(f,q)]); sc.collection.objects.link(bpy.data.objects.new(n,m))
R=(len(L)+C-1)//C; W=bpy.data.worlds.new("w"); sc.world=W; W.use_nodes=True; W.node_tree.nodes["Background"].inputs[0].default_value=(.8,.85,.9,1); W.node_tree.nodes["Background"].inputs[1].default_value=1.2
s=bpy.data.lights.new("s","SUN"); s.energy=2; o=bpy.data.objects.new("s",s); o.rotation_euler=(.6,.3,0); sc.collection.objects.link(o)
c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=C*P; co=bpy.data.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; g=math.radians(50); cx,cy=(C-1)*P/2,-(R-1)*P/2; co.location=(cx,cy-60*math.cos(g),60*math.sin(g)+.6); co.rotation_euler=(math.pi/2-g,0,0); w=2000; h=int(w*(R*P*math.sin(g)+1)/(C*P))
sc.render.engine="CYCLES"; sc.cycles.samples=6; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.render.resolution_x,sc.render.resolution_y=w,h; sc.view_settings.view_transform="Standard"; sc.render.filepath="/tmp/claude-0/s/676820219990/scratchpad/v27/lieux2/essai/cat.png"; bpy.ops.render.render(write_still=True)
im=Image.open(sc.render.filepath).convert("RGB"); d=ImageDraw.Draw(im); e=w/(C*P)
for n,X,Y in lab: d.text(((X-cx)*e+w/2-40,h/2-((Y-cy)*math.sin(g)-.75*math.sin(g))*e+8),n.replace("d_","",1),fill=(160,0,0))
im.save(sc.render.filepath[:-3]+"jpg",quality=85); os.remove(sc.render.filepath)
