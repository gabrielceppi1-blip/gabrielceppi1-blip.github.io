"""tissu2.py h|f : loose combat clothes. The cloth is cut LONGER than the limb (rest shape stretched along it), so the folds lie across: behind the knee, over the boot, inside the elbow. -> garde/chemise_<s>.npz, garde/pantalon_<s>.npz"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
src=open('/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils/tissu.py').read();i=src.index("for nom,ga in PI.items():");exec(compile(src[:i],'tissu_debut','exec'))
from scipy.ndimage import gaussian_filter1d as g1
n1=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12);kk_=1. if s=='h' else 1.72/1.82
def ligne(P,L):
    """nearest place on a broken line: (place, how far along, direction)"""
    L=np.array(L);b=None
    for a in range(len(L)-1):
        d=L[a+1]-L[a];t=np.clip(((P-L[a])@d)/(d@d),0,1);q=L[a]+t[:,None]*d;e=np.linalg.norm(P-q,axis=1);v=(q,a+t,e)
        if b is None: b=[q.copy(),(a+t).copy(),e.copy()]
        else: k=e<b[2];b[0][k]=q[k];b[1][k]=(a+t)[k];b[2][k]=e[k]
    return b
PI['pantalon']=(CF[:,1]<wy+.03)&(CF[:,1]>an+.072)&(wa<.3)
for nom,ga in PI.items():
    F=TF[ga];q,i=np.unique(F,return_inverse=True);P=TP[q].copy();F=i.reshape(-1,4);P=dehors(P,.004);y=P[:,1]
    if nom=='pantalon':
        for x,sg in(('l',1),('r',-1)):
            hi,kn,ch=J[f'thigh_{x}'],J[f'calf_{x}'],J[f'foot_{x}'];m=(P[:,0]*sg>0)&(y<hi[1]+.02);c,t,e=ligne(P[m],[hi,kn,ch]);u=P[m]-c;r=np.linalg.norm(u,axis=1);dr=n1(u)
            # how wide: the leg plus room, and never less than a straight tube under the knee
            yy=P[m][:,1];tube=np.interp(yy,[an+.075,an+.125,an+.20,kn[1]-.10,kn[1]+.02,kn[1]+.20,hi[1]],[.066,.098,.104,.104,.100,.092,.080])*kk_;am=np.interp(yy,[an+.075,an+.14,kn[1],kn[1]+.18,hi[1]-.08,hi[1]],[.004,.018,.022,.024,.022,.018])*kk_;R=np.maximum(r+am,tube);k=np.clip((hi[1]+.01-yy)/.10,0,1);P[m]=c+dr*(r+(R-r)*k+am*(1-k))[:,None]
        # seat and hips: fuller, the two halves meet softly
        nn=nor(P,F);b=np.clip(1-abs(y-(hy-.005))/.12,0,1);ar=np.clip(-nn[:,2],0,1);cote=np.clip(abs(nn[:,0]),0,1);P=P+nn*(b*(.010+.012*ar+.010*cote)*kk_)[:,None]+nn*(np.clip((y-hy)/.05,0,1)*.006)[:,None]
    else:
        for x in 'lr':
            a,b_,c_=J[f'upperarm_{x}'],J[f'lowerarm_{x}'],J[f'hand_{x}'];w=poids(P)[:,[mh.OS.index(f'{q_}_{x}') for q_ in('upperarm','lowerarm','hand')]].sum(1);m=w>.5;c,t,e=ligne(P[m],[a,b_,c_]);u=P[m]-c;r=np.linalg.norm(u,axis=1);tube=np.interp(t,[0,.5,1,1.5,1.82,1.93],[.060,.072,.068,.062,.055,.040])*kk_;am=np.interp(t,[0,.3,1,1.6,1.85,1.95],[.012,.018,.019,.017,.012,.004])*kk_;P[m]=c+n1(u)*np.maximum(r+am,tube)[:,None]
        nn=nor(P,F);m=poids(P)[:,[mh.OS.index(f'{q_}_{x}') for q_ in('upperarm','lowerarm','hand') for x in 'lr']].sum(1)<.5;P[m]+=(nn*(.008+.004*np.clip((ny-.18-y)/.25,0,1))[:,None]*np.clip((y-wy+.07)/.10,.25,1)[:,None])[m]
    E=np.vstack([F[:,[k,(k+1)%4]] for k in range(4)]);nb=np.bincount(E.ravel(),minlength=len(P))
    for _ in range(2): P=.5*P+.5*np.stack([np.bincount(E[:,0],P[E[:,1],k],len(P))+np.bincount(E[:,1],P[E[:,0],k],len(P)) for k in range(3)],1)/nb[:,None]
    P,F=sub(P,F);P,F=sub(P,F);P=dehors(P,.007);y=P[:,1]
    # the cloth itself: longer than the limb
    Q0=P.copy()
    if nom=='pantalon':
        al=np.interp(y,[an+.07,an+.20,J['calf_l'][1],J['calf_l'][1]+.12,hy],[1.24,1.20,1.17,1.11,1.05]);o=np.argsort(y);yo=y[o];l=np.r_[0,np.cumsum(np.diff(yo)*(al[o][1:]+al[o][:-1])/2)];Q0[o,1]=yo[-1]-(l[-1]-l)
    else:
        for x in 'lr':
            a,b_,c_=J[f'upperarm_{x}'],J[f'lowerarm_{x}'],J[f'hand_{x}'];w=poids(P)[:,[mh.OS.index(f'{q_}_{x}') for q_ in('upperarm','lowerarm','hand')]].sum(1);m=w>.4;l1,l2=np.linalg.norm(b_-a),np.linalg.norm(c_-b_);c,t,e=ligne(P[m],[a,b_,c_]);d1,d2=n1(b_-a),n1(c_-b_);k=np.where(t[:,None]<1,d1*(np.clip(t,0,1)*l1*.13)[:,None],d1*l1*.13+d2*((t-1)*l2*.17)[:,None]);Q0[m]+=k*np.clip((w[m]-.4)/.3,0,1)[:,None]
    rg=np.random.default_rng(5);cc_=rg.uniform(P.min(0),P.max(0),(420,3));am_=rg.uniform(-1,1,420);d_,i_=cKDTree(cc_).query(P,k=6);w_=np.exp(-(d_/.035)**2);P=P+nor(P,F)*(.0045*(w_*am_[i_]).sum(1)/np.maximum(w_.sum(1),1e-6))[:,None]
    ed=np.sort(np.vstack([F[:,[k,(k+1)%4]] for k in range(4)]),1);ue,ct=np.unique(ed,axis=0,return_counts=True);bord=np.unique(ue[ct==1]);dd,_=cKDTree(P[bord]).query(P);pin=np.clip(1-dd/.018,0,1);dis(nom,len(P),len(F))
    me=bpy.data.meshes.new(nom);me.from_pydata(P.tolist(),[],F.tolist());o=bpy.data.objects.new(nom,me);sc.collection.objects.link(o);o.shape_key_add(name='Basis',from_mix=False);sk=o.shape_key_add(name='coupe',from_mix=False);sk.data.foreach_set('co',Q0.ravel());sk.value=0.
    vg=o.vertex_groups.new(name='pin')
    for k in np.where(pin>.01)[0]: vg.add([int(k)],float(pin[k]),'REPLACE')
    cl=o.modifiers.new('cl','CLOTH');st=cl.settings;st.quality=7;st.mass=.32;st.tension_stiffness=st.compression_stiffness=22;st.shear_stiffness=6;st.bending_stiffness=.35;st.tension_damping=st.compression_damping=10;st.bending_damping=.6;st.rest_shape_key=sk;st.vertex_group_mass='pin';st.air_damping=2;cs=cl.collision_settings;cs.distance_min=.004;cs.collision_quality=3;cs.use_self_collision=False;cl.point_cache.frame_start=1;cl.point_cache.frame_end=60
    for f in range(1,53):
        sc.frame_set(f)
        if f%13==0: dis(nom,'image',f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();Q=np.zeros(len(e.vertices)*3);e.vertices.foreach_get('co',Q);Q=Q.reshape(-1,3);bpy.data.objects.remove(o);print('bouge',np.percentile(np.linalg.norm(Q-P,axis=1)*1000,[50,90,99]).round(1));Q=dehors(Q,.004)
    np.savez_compressed(mh.C+f'garde/{nom}_{s}.npz',P=Q,F=F,W=poids(P),P0=P);dis('ecrit',nom)
