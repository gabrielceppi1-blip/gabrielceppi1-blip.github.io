"""noeuds_gu.py : liste les pieces des modeles telecharges (nom, triangles, boite). python3 -I"""
import json,os,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
def noeuds(p):
    j=json.load(open(p+'/scene.gltf'));N=j['nodes'];O=[]
    def m(n):
        if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
        T=np.eye(4);x,y,z,w=n.get('rotation',(0,0,0,1));R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);T[:3,:3]=R*np.array(n.get('scale',(1,1,1)));T[:3,3]=n.get('translation',(0,0,0));return T
    def v(i,M,nm):
        n=N[i];M=M@m(n);nm=n.get('name') or nm
        if 'mesh' in n:
            t=0;a,b=np.full(3,1e9),np.full(3,-1e9);ma=set()
            for q in j['meshes'][n['mesh']]['primitives']:
                A=j['accessors'][q['attributes']['POSITION']];t+=j['accessors'][q['indices']]['count']//3 if 'indices' in q else A['count']//3;c=np.array([[A['min' if k&1<<e==0 else 'max'][e] for e in range(3)]+[1] for k in range(8)])@M.T;a=np.minimum(a,c[:,:3].min(0));b=np.maximum(b,c[:,:3].max(0));ma.add(j['materials'][q['material']].get('name','?') if 'material' in q else '-')
            O.append((nm,t,a,b,ma))
        for c in n.get('children',[]): v(c,M,nm)
    for r in j['scenes'][j.get('scene',0)]['nodes']: v(r,np.eye(4),'')
    return O
if __name__=='__main__':
    for a in sys.argv[1:]:
        d,k=a.split(':')if ':' in a else('guerre',a);p=S+d+'/sk/'+k
        if not os.path.exists(p+'/scene.gltf'): print(k,'ABSENT');continue
        O=noeuds(p);A=np.min([o[2] for o in O],0);B=np.max([o[3] for o in O],0);print('##',k,len(O),'pieces',sum(o[1] for o in O),'tri, boite',(B-A).round(2).tolist())
        for o in O[:int(os.environ.get('NB','14'))]: print('  ',o[0][:26],o[1],o[2].round(2).tolist(),o[3].round(2).tolist(),'/'.join(o[4])[:30])
