"""oeil_tf.py : tout le lieu en vraies faces + le terrain ; depuis chaque point de bot (oeil a 1,62 m), 500 rayons. Compte ce qu'on verrait A TRAVERS (face tournee de dos, rien derriere) et le sol ou le vide vus sous une dalle. Par py.sh."""
import json,math,sys,os,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/';sys.path.insert(0,D+'donnees');PN=D+os.environ.get('TF_PRET','pret_neuf/')
import plan31 as PL,lieu_tf as LT
from voit_travers import tris,BVHTree,Vector
H,S=LT.terrain();K=json.load(open(PN+'tf_kit.json'));KB=open(PN+'tf_kit.bin','rb').read();mem={};T=[];M=[]
for n,u,v,z,a in PL.BAT+LT.objets(H):
    if n not in mem:
        if n in K['assets']: mem[n]=tris(K,KB,K['assets'][n],'near')
        else: j=json.load(open(PN+n+'.json'));mem[n]=tris(j,open(PN+n+'.bin','rb').read(),j['assets'][n],'near')
    t,m=mem[n];g=math.radians(a);c,s=math.cos(g),math.sin(g);T.append(t@np.array([[c,s,0],[-s,c,0],[0,0,1]])+np.array([u,v,z]));M+=[(n,k) for k in m]
uu,vv=np.meshgrid(np.arange(-75,75,1.),np.arange(-65,65,1.),indexing='ij');Z=LT.lit(H,*LT.W(uu,vv))-LT.DZ;P=np.stack([uu,vv,Z],2);a,b,c,d=P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:];t=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);T.append(t);M+=[('SOL','sol')]*len(t)
T=np.concatenate(T);V=T.reshape(-1,3);bv=BVHTree.FromPolygons(V.tolist(),np.arange(len(V)).reshape(-1,3).tolist(),all_triangles=True);r=np.random.default_rng(1);tot=0;dos={};so={}
for q in json.load(open(D+'donnees/bots_tf.json'))['points']:
    o=Vector((q[0],q[1],q[2]+1.62));A=r.random(500)*6.2832;E=np.clip(r.normal(-.05,.35,500),-1.4,1.4)
    for x,y,z in zip(np.cos(A)*np.cos(E),np.sin(A)*np.cos(E),np.sin(E)):
        w=Vector((x,y,z));p,n,i,e=bv.ray_cast(o,w,70.)
        if p is None: continue
        tot+=1
        if n.dot(w)>1e-3 and M[i][0]!='SOL':
            ok=False;o2=Vector(p)
            for _ in range(6):
                p2,n2,i2,e2=bv.ray_cast(o2+w*1e-4,w,.2)
                if p2 is None: break
                if n2.dot(w)<0: ok=True;break
                o2=Vector(p2)
            if not ok: k=(*M[i],round(p.x/4)*4,round(p.y/4)*4);dos[k]=dos.get(k,0)+1
        elif M[i][0]=='SOL' and any(R[0]+.3<p.x<R[1]-.3 and R[2]+.3<p.y<R[3]-.3 for R in LT.RECT): k=(round(p.x/3)*3,round(p.y/3)*3,round(p.z,1));so[k]=so.get(k,0)+1
print('rayons',tot,'| a travers',sum(dos.values()),sorted(dos.items(),key=lambda e:-e[1])[:14]);print('terrain vu sous une dalle',sum(so.values()),sorted(so.items(),key=lambda e:-e[1])[:12])
