# python iles.py <glb> <out.jpg> : islands of the whole file, painted from both sides, numbered
import bpy,bmesh,sys,colorsys
import numpy as np
from PIL import Image,ImageDraw
f,out=sys.argv[1:3];SEL=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3] else None
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f);bpy.context.view_layer.update()
T=[];I=[];info=[];n=0
for o in [o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Icosphere')]:
    b=bmesh.new();b.from_mesh(o.data);b.transform(o.matrix_world);bmesh.ops.triangulate(b,faces=b.faces[:]);bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=max(o.dimensions)*1e-5);b.faces.ensure_lookup_table();seen=set()
    for q in b.faces:
        if q.index in seen: continue
        st=[q];seen.add(q.index);g=[]
        while st:
            x=st.pop();g.append(x)
            for v in x.verts:
                for y in v.link_faces:
                    if y.index not in seen: seen.add(y.index);st.append(y)
        P=np.array([[v.co[:] for v in x.verts] for x in g]);T.append(P);I+=[n]*len(g);info.append((o.name[:22],len(g),P.reshape(-1,3).min(0).round(3).tolist(),P.reshape(-1,3).max(0).round(3).tolist()));n+=1
T=np.concatenate(T);I=np.array(I);a=T.reshape(-1,3);lo,hi=a.min(0),a.max(0);d=hi-lo;L=0 if d[0]>d[1] else 1;W=1-L
area=[(h[L]-l[L])*(h[2]-l[2]) for _,_,l,h in info]
for i,(o,c,l,h) in enumerate(info):
    if SEL is None and (c>=6) or SEL and i in SEL: print(i,o,c,l,h)
w=1900;s=(w-40)/d[L];H=int(d[2]*s)+40;im=Image.new('RGB',(w,H*2),(235,235,235));D=ImageDraw.Draw(im)
N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
for k,sg in enumerate((1,-1)):
    o=np.argsort(sg*T.mean(1)[:,W])
    for t in o:
        if SEL is not None and I[t] not in SEL: continue
        c=colorsys.hsv_to_rgb((I[t]*.381966)%1,.55,.45+.5*abs(N[t,W])*.8+.1*max(0,N[t,2]))
        D.polygon([(20+(p[L]-lo[L])*s,k*H+20+(hi[2]-p[2])*s) for p in T[t]],fill=tuple(int(v*255) for v in c))
    for i,(nm,c,l,h) in enumerate(info):
        if (SEL is None or i in SEL) and area[i]*s*s>350: x=20+((l[L]+h[L])/2-lo[L])*s;y=k*H+20+(hi[2]-(l[2]+h[2])/2)*s;D.text((x-6,y-5),str(i),fill=(0,0,0))
im.save(out,quality=85);print('axes: long',L,'large',W,'taille',d.round(3).tolist(),'iles',n)
