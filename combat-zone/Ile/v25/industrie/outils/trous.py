"""openings of the walls of today, read with rays: python3 (blender env) trous.py"""
import json,sys,numpy as np,bpy
from mathutils.bvhtree import BVHTree
S="/tmp/claude-0/s/676820219990/scratchpad/";A=json.load(open(S+"v25/industrie/actifs.json"))
def tris(k,quoi):
    a,f=A[k];b=np.fromfile(S+"plus21/"+f[:-5]+".bin",np.uint8)
    if quoi=="col":c=a["col"];return b[c["p"]:c["p"]+c["n"]*36].view(np.float32).reshape(-1,3,3).astype(float)
    o=[]
    for l in quoi:
        for p in a["parts"].get(l,[]):
            if "glass" in p["m"]:continue
            Q=b[p["p"]:p["p"]+p["n"]*8].view(np.uint16).reshape(-1,4)[:,:3]/65535.*np.array(p["sz"])+np.array(p["mn"]);X=b[p["x"]:p["x"]+p["i"]*(4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).reshape(-1,3);o.append(Q[X])
    return np.concatenate(o)
bvh=lambda T:BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist(),all_triangles=True)
def trous(k,box,zh,quoi=("near",)):
    B=bvh(tris(k,quoi) if quoi!="col" else tris(k,"col"));x0,y0,x1,y1=box;st=.05
    for nom,o,ax,n,L in (("s",(0,y0),(1,0),(0,-1),(x0,x1)),("n",(0,y1),(1,0),(0,1),(x0,x1)),("e",(x1,0),(0,1),(1,0),(y0,y1)),("w",(x0,0),(0,1),(-1,0),(y0,y1))):
        U=np.arange(L[0]+.3,L[1]-.3,st);V=np.arange(.35,zh,st);G=np.zeros((len(V),len(U)),bool)
        for j,v in enumerate(V):
            for i,u in enumerate(U):
                p=(o[0]+ax[0]*u+n[0]*.6,o[1]+ax[1]*u+n[1]*.6,v);G[j,i]=B.ray_cast(p,(-n[0],-n[1],0),1.05)[0] is None
        from scipy import ndimage as nd
        lab,m=nd.label(G)
        out=[]
        for s in nd.find_objects(lab):
            h,w=(s[0].stop-s[0].start)*st,(s[1].stop-s[1].start)*st
            if h*w>.12: out.append("[%.2f..%.2f z %.2f..%.2f]"%(U[s[1].start]-.02,U[s[1].stop-1]+.03,V[s[0].start]-.02 if s[0].start else 0,V[s[0].stop-1]+.03))
        print(k,nom," ".join(out))
if __name__=="__main__":
    trous("entrepot",(-10.5,-7.5,10.5,7.5),6);trous("depot",(-13,-8.5,13,8.5),7.6);trous("hangar",(-15.8,-17.3,15.8,17.3),8.5);trous("usine",(-22,-13,22,13),8.6);trous("hall_acier",(-20,-12,20,12),11);trous("prefa",(-3,-1.3,3,1.3),2.6);trous("prefa_double",(-3,-2.1,3,.5),5.3);trous("poste_radar",(-5.4,-5.4,5.4,5.4),5.4);trous("controle",(-3.4,-3.4,3.4,3.4),14)
    trous("caserne",(-6,-6,6,6),9.8);trous("bunker",(-5,-4,5,4),3.6)
