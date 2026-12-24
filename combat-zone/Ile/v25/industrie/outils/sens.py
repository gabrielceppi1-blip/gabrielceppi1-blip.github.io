"""triangles whose winding disagrees with their normals (they would be seen from the wrong side), and normals that are not unit"""
import json,glob,numpy as np,sys
I="/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/sortie/"
for f in sorted(glob.glob(I+"*_ind*.json")):
    j=json.load(open(f));b=np.fromfile(f[:-5]+".bin",np.uint8);o={}
    for k,a in j["assets"].items():
        for l,ps in a["parts"].items():
            for p in ps:
                P=b[p["p"]:p["p"]+p["n"]*8].view(np.uint16).reshape(-1,4)[:,:3]/65535.*np.array(p["sz"])+np.array(p["mn"]);N=b[p["r"]:p["r"]+p["n"]*4].view(np.int8).reshape(-1,4)[:,:3]/127.;X=b[p["x"]:p["x"]+p["i"]*(4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).reshape(-1,3);T=P[X];g=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(g,axis=1);d=(g*N[X].mean(1)).sum(1)/np.maximum(A,1e-9);m=(d<-.2)&(A>1e-3)
                if m.sum()>0 and not any(s in p["m"] for s in("wire",)):o[(l,p["m"])]=(int(m.sum()),round(float(A[m].sum()/2),1),[round(float(v),1) for v in T[m][0].mean(0)])
    if o:print(f.split("/")[-1][:-5],{" ".join(k):v for k,v in o.items() if v[1]>.05})
