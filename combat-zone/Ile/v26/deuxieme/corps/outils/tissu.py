"""tissu.py h|f : our own shirt and trousers, two pieces of the wardrobe. Cut from the smooth shell of the base, folds made by a true cloth simulation. -> garde/chemise_<s>.npz, garde/pantalon_<s>.npz : P,F(quads),UV(per corner),W(52),carte(per face)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,numpy as np,bpy,time
from scipy.spatial import cKDTree
s=sys.argv[1];T0=time.time();b=np.load(mh.C+f'sortie/base_{s}.npz');V,W=b['V'],b['W'];J=dict(zip(b['os'],b['J']));NB=mh.NB;dis=lambda *a:print('%4.0f s'%(time.time()-T0),*a,flush=True)
BF=np.array([mh.BF[i] for i in mh.BODY])
def nor(P,F):
    x=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]);n=np.zeros_like(P)
    for k in range(4): np.add.at(n,F[:,k],x)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
bn=nor(V[:NB],BF);kc=cKDTree(V[:NB])
def haut(P,k=6):
    d,i=kc.query(P,k=k);w=1/(d+.003);w/=w.sum(1,keepdims=True);q=(V[i]*w[:,:,None]).sum(1);m=(bn[i]*w[:,:,None]).sum(1);m/=np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9);return ((P-q)*m).sum(1),m
def dehors(P,e):
    for _ in range(4): h,m=haut(P);P=P+m*np.clip(e-h,0,.06)[:,None]
    return P
def poids(P): d,i=kc.query(P,k=8);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);return (W[:NB][i]*w[:,:,None]).sum(1)
TF=np.array([mh.BF[i] for i in range(len(mh.BF)) if mh.BG[i]=='helper-tights']);u,inv=np.unique(TF,return_inverse=True);TP=V[u];TF=inv.reshape(-1,4)
hy=J['thigh_l'][1];wy=J['spine_01'][1];ny=J['neck_01'][1];an=J['foot_l'][1];CF=TP[TF].mean(1);N=nor(TP,TF);fn=N[TF].mean(1)
dis('coque',len(TF),TP.min(0).round(2),TP.max(0).round(2))
t_bras=np.max([((CF-J[f'lowerarm_{x}'])@(J[f'hand_{x}']-J[f'lowerarm_{x}']))/np.sum((J[f'hand_{x}']-J[f'lowerarm_{x}'])**2)*(np.linalg.norm(CF-J[f'hand_{x}'],axis=1)<.35) for x in 'lr'],0)
wa=W[u][:,[mh.OS.index(f'{b_}_{x}') for b_ in('upperarm','lowerarm','hand') for x in 'lr']].sum(1)[TF].mean(1)
PI={'chemise':(CF[:,1]>wy-.075)&(t_bras<.97)&(CF[:,1]<ny-.004*0+.0),'pantalon':(CF[:,1]<wy+.03)&(CF[:,1]>an+.045)&(wa<.3)}
def sub(P,F):  # one step of Catmull-Clark
    m=bpy.data.meshes.new('t');m.from_pydata(P.tolist(),[],F.tolist());o=bpy.data.objects.new('t',m);bpy.context.scene.collection.objects.link(o);q=o.modifiers.new('s','SUBSURF');q.levels=1;q.boundary_smooth='PRESERVE_CORNERS';dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg).to_mesh();P2=np.zeros(len(e.vertices)*3);e.vertices.foreach_get('co',P2);F2=np.zeros(len(e.loops),int);e.loops.foreach_get('vertex_index',F2);bpy.data.objects.remove(o);return P2.reshape(-1,3),F2.reshape(-1,4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.frame_end=60;sc.gravity=(0,-9.81,0)
me=bpy.data.meshes.new('corps');me.from_pydata(V[:NB].tolist(),[],BF.tolist());co=bpy.data.objects.new('corps',me);sc.collection.objects.link(co);m=co.modifiers.new('c','COLLISION');co.collision.thickness_outer=.003;co.collision.cloth_friction=12
for nom,ga in PI.items():
    F=TF[ga];q,i=np.unique(F,return_inverse=True);P=TP[q].copy();F=i.reshape(-1,4)
    # ample: how far from the skin, by zone
    y=P[:,1]
    if nom=='chemise':
        w=poids(P);br=w[:,[mh.OS.index(f'{b_}_{x}') for b_ in('upperarm','lowerarm','hand') for x in 'lr']].sum(1);am=(.006+.010*br+.003*np.clip((ny-.18-y)/.25,0,1))*np.clip((y-wy+.07)/.10,.25,1)
    else: am=.010+.010*np.clip((hy-.10-y)/.25,0,1)-.013*np.clip((an+.26-y)/.16,0,1)
    P=dehors(P,.004)+nor(P,F)*am[:,None];P,F=sub(P,F);P,F=sub(P,F);P=dehors(P,.006);rg=np.random.default_rng(5);cc_=rg.uniform(P.min(0),P.max(0),(260,3));am_=rg.uniform(-1,1,260);kk=cKDTree(cc_);d_,i_=kk.query(P,k=6);w_=np.exp(-(d_/.045)**2);P=P+nor(P,F)*(.0035*(w_*am_[i_]).sum(1)/np.maximum(w_.sum(1),1e-6))[:,None];y=P[:,1]
    E=np.sort(np.vstack([F[:,[k,(k+1)%4]] for k in range(4)]),1);ue,ct=np.unique(E,axis=0,return_counts=True);bord=np.unique(ue[ct==1]);pin=np.zeros(len(P));dd,_=cKDTree(P[bord]).query(P);pin=np.clip(1-dd/.022,0,1)
    dis(nom,len(P),len(F),'bord',len(bord))
    me=bpy.data.meshes.new(nom);me.from_pydata(P.tolist(),[],F.tolist());o=bpy.data.objects.new(nom,me);sc.collection.objects.link(o);vg=o.vertex_groups.new(name='pin')
    for k in np.where(pin>.01)[0]: vg.add([int(k)],float(pin[k]),'REPLACE')
    cl=o.modifiers.new('cl','CLOTH');st=cl.settings;st.quality=6;st.mass=.35;st.tension_stiffness=st.compression_stiffness=18;st.shear_stiffness=8;st.bending_stiffness=.06;st.tension_damping=st.compression_damping=8;st.shrink_min=st.shrink_max=(-.060 if nom=='chemise' else -.060);st.vertex_group_mass='pin';st.air_damping=2;cs=cl.collision_settings;cs.distance_min=.0035;cs.collision_quality=3;cs.use_self_collision=False;cl.point_cache.frame_start=1;cl.point_cache.frame_end=48
    for f in range(1,43):
        sc.frame_set(f)
        if f%14==0: dis(nom,'image',f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();Q=np.zeros(len(e.vertices)*3);e.vertices.foreach_get('co',Q);Q=Q.reshape(-1,3);bpy.data.objects.remove(o)
    print('bouge',np.percentile(np.linalg.norm(Q-P,axis=1)*1000,[50,90,99]).round(1));Q=dehors(Q,.0035)
    # cards for the picture: front, back, each sleeve or leg on its own
    c=Q[F].mean(1);g=nor(Q,F)[F].mean(1);wf=poids(Q)[F].mean(1)
    if nom=='chemise':
        br=wf[:,[mh.OS.index(f'{b_}_{x}') for b_ in('upperarm','lowerarm','hand') for x in 'lr']].sum(1)>.55;ca=np.where(br,np.where(c[:,0]>0,2,3),np.where(g[:,2]>0,0,1))
    else: ca=np.where(c[:,0]>0,0,2)+np.where(c[:,2]>np.interp(c[:,1],[an,hy],[J['foot_l'][2],J['thigh_l'][2]]),0,1)
    np.savez_compressed(mh.C+f'garde/{nom}_{s}.npz',P=Q,F=F,W=poids(Q),carte=ca,P0=P);dis('ecrit',nom)
