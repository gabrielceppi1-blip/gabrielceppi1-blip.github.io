"""autos_pk.py : ajoute les vraies voitures gratuites (tv_kit), allegees et repeintes en epaves, aux modeles qui les portent : piles, pont elevateur, grue"""
import json,math,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';T_=S+'transport/pret/tv_kit'
SRC=dict(rouge='gm_taxi',creme='gm_taxi2',bleu='break_bleu',brun='auto2_berline_epave',vert='gm_taxi2',blanc='tv_citadine');_K=[];_C={}
# modele : (voiture, z, tour, ecrasement du toit)
MET=dict(pk_auto=[('bleu',0,0,1.)],pk_pile_1=[('bleu',0,0,.75),('rouge',None,2,.6)],pk_pile_2=[('creme',0,1,.8),('bleu',None,-2,.6)],pk_pile_3=[('brun',0,-1,.8),('vert',None,1.5,.62)],pk_pile_4=[('rouge',0,0,.8),('blanc',None,-1.5,.6)],pk_pile_5=[('blanc',0,1,.75),('brun',None,2,.6)],pk_pont=[('vert',2.36,0,1.)],entrepot_pk_grue=[('creme',3.32,90,.7)])
def lit(n,l):
    if not _K: _K.extend((json.load(open(T_+'.json')),open(T_+'.bin','rb').read()))
    j,b=_K;V,U,C,I=[],[],[],[];o=0
    for p in j['assets'][n]['parts'][l]: V.append(np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']));U.append(np.frombuffer(b,'<f4',p['n']*2,p['u']).reshape(-1,2));C.append(np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4));I.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)+o);o+=p['n']
    a=j['assets'][n];return np.concatenate(V),np.concatenate(U),np.concatenate(C),np.concatenate(I),np.frombuffer(b,'<f4',a['col']['n']*9,a['col']['p']).reshape(-1,3,3).astype(float)
def leger(n,l,cible):
    k=(n,l,cible)
    if k in _C: return _C[k]
    import bpy;from scipy.spatial import cKDTree
    V,U,C,I,Q=lit(n,l);v,inv=np.unique(np.round(V,3),axis=0,return_inverse=True);inv=inv.reshape(-1);f=inv[I];w=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2]);f,g=f[w],I[w]
    m=bpy.data.meshes.new('a');m.from_pydata(v.tolist(),[],f.tolist());uv=m.uv_layers.new(name='u')
    for p in m.polygons:
        d=dict(zip(f[p.index],g[p.index]))
        for li in p.loop_indices: uv.data[li].uv=U[d[m.loops[li].vertex_index]]
    o=bpy.data.objects.new('a',m);bpy.context.scene.collection.objects.link(o)
    if len(f)>cible: q=o.modifiers.new('d','DECIMATE');q.ratio=cible/len(f);q.use_collapse_triangulate=True
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();X=np.array([q.co[:] for q in e.vertices]);tv=np.array([t.vertices[:] for t in e.loop_triangles]);tl=np.array([t.loops[:] for t in e.loop_triangles]);UV=np.array([q.uv[:] for q in e.uv_layers[0].data])
    P=X[tv];N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);A=np.linalg.norm(N,axis=1);N=N/np.maximum(A,1e-9)[:,None];au={}
    for i,t in enumerate(tv): [au.setdefault(int(k_),[]).append(i) for k_ in t]
    M=np.array([[sum((N[j]*A[j] for j in au[int(k_)] if N[j]@N[i]>.72),np.zeros(3)) for k_ in t] for i,t in enumerate(tv)]);M/=np.maximum(np.linalg.norm(M,axis=2,keepdims=True),1e-9);c=C[cKDTree(V).query(P.reshape(-1,3))[1]]
    bpy.data.objects.remove(o);_C[k]=(P.reshape(-1,3),M.reshape(-1,3),UV[tl].reshape(-1,2),c,Q);return _C[k]
def pose(P,z,a,k): P=P.copy();h=P[:,2]>.78;P[h,2]=.78+(P[h,2]-.78)*k;g=math.radians(a);c,s=math.cos(g),math.sin(g);return np.stack([P[:,0]*c-P[:,1]*s,P[:,0]*s+P[:,1]*c,P[:,2]+z],1)
def ajoute(f):
    j=json.load(open(f+'.json'));b=bytearray(open(f+'.bin','rb').read())
    def met(a):
        while len(b)%4: b.append(0)
        r=len(b);b.extend(a.tobytes());return r
    for n,L in MET.items():
        if n not in j['assets']: continue
        a=j['assets'][n];z1=0.;hs=[]
        for co,z,t,k in L:
            q=SRC[co]
            if z is None: z=z1-.17
            m='ind_tv_pk_'+co;j['mats'][m]=dict(couleur='pk_ep_%s_col.webp'%co,rugosite_metal='tv_arm_%s.webp'%q,rugosite=.7,metal=0.,verre=False)
            for l,s_,ci in(('near','moyen',1250),('moyen','far',420),('far','far',90)):
                P,N,U,C,Q=leger(q,s_,ci);X=pose(P,z,t,k);M=pose(N,0,t,1.);K=np.concatenate([np.round(X,3),np.round(M,1),np.round(U,4)],1);_,i0,inv=np.unique(K,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1);X,M,U,C=X[i0],M[i0],U[i0],C[i0];mn=X.min(0);sz=np.maximum(X.max(0)-mn,1e-3);u4=np.zeros((len(X),4),'<u2');u4[:,:3]=np.round((X-mn)/sz*65535);n4=np.zeros((len(X),4),'i1');n4[:,:3]=np.round(M*127);l=='near' and (z1:=max(z1,float(X[:,2].max())))
                a['parts'].setdefault(l,[]).append(dict(m=m,n=len(X),i=len(inv),w=0,p=met(u4),r=met(n4),u=met(U.astype('<f4')),x=met(inv.astype('<u2')),mn=[round(float(v),5) for v in mn],sz=[round(float(v),5) for v in sz],c=met(C.astype('u1'))));hs.append((mn,mn+sz))
            hs_=Q.reshape(-1,3);co_=pose(hs_,z,t,k).reshape(-1,3,3);old=np.frombuffer(bytes(b),'<f4',a['col']['n']*9,a['col']['p']).reshape(-1,3,3) if a['col']['n'] else np.zeros((0,3,3));al=np.concatenate([old,co_]);a['col']=dict(n=len(al),p=met(al.astype('<f4')))
        T=a['taille'];lo=np.min([h[0] for h in hs]+[T[:3]],0);hi=np.max([h[1] for h in hs]+[T[3:]],0);a['taille']=[round(float(v),3) for v in(*lo,*hi)];a['pied']=[a['taille'][i] for i in(0,1,3,4)] if n!='entrepot_pk_grue' else a['pied']
    if 'pk_pneus' in j['assets']: bus(j,met)
    open(f+'.bin','wb').write(b);json.dump(j,open(f+'.json','w'),separators=(',',':'))
def bus(j,met):
    """the old free bus of tv_kit, its destination sign (names of real towns) painted over"""
    import copy;from PIL import Image,ImageDraw;from scipy import ndimage as nd
    K,b=_K;A=copy.deepcopy(K['assets']['vt_bus2']);v=lambda p,k,n,t: np.frombuffer(b,t,n,p[k]).copy()
    V,U,C,I,_=lit('vt_bus2','near');c=V[I].mean(1);w=(c[:,0]>V[:,0].max()-1.1)&(abs(c[:,1])<.95)&(c[:,2]>2.45)&(c[:,2]<3.02);im=Image.open(S+'transport/pret/tv_vt_bus2_col.webp').convert('RGB');T=np.asarray(im).copy();h,l=T.shape[:2];M=Image.new('L',(l,h),0);d=ImageDraw.Draw(M);[d.polygon([(x%1*l,y%1*h) for x,y in U[t]],fill=255) for t in I[w]];M=np.asarray(M)>0;s=M&(T.max(2)<95);la,n=nd.label(nd.binary_closing(s,iterations=2));z=nd.sum(np.ones_like(la),la,range(1,n+1));g=nd.binary_dilation(nd.binary_fill_holes(la==1+int(np.argmax(z))),iterations=1);T[g]=(44,42,38);q=np.argwhere(g);print('girouette effacee',int(g.sum()),'points, cadre',q.min(0),q.max(0),'morceaux',sorted(z)[-3:]);efface(V,U,I,c,T,Image,ImageDraw,nd);Image.fromarray(T).save(S+'petits4/pret/pk_bus_col.webp',quality=86,method=5)
    for L in A['parts'].values():
        for p in L: n=p['n'];p.update(m='ind_tv_pk_bus',**{k:met(v(p,k,q,t)) for k,q,t in(('p',n*4,'<u2'),('r',n*4,'i1'),('u',n*2,'<f4'),('x',p['i'],'<u4' if p['w'] else '<u2'),('c',n*4,'u1'))})
    A['col']=dict(n=A['col']['n'],p=met(v(A['col'],'p',A['col']['n']*9,'<f4')));o=next(iter({p['m'] for p in K['assets']['vt_bus2']['parts']['near']}));j['mats']['ind_tv_pk_bus']=dict(K['mats'][o],couleur='pk_bus_col.webp');j['assets']['pk_bus']=A
def efface(V,U,I,c,T,Image,ImageDraw,nd):
    """the company badge on both sides of the bus: small dark marks alone on the cream panel"""
    h,l=T.shape[:2]
    for s in(-1,1):
        y=c[:,1]*s;w=(y>V[:,1].max()*.80)&(c[:,0]>-1.6)&(c[:,0]<2.9)&(c[:,2]>.75)&(c[:,2]<1.95);M=Image.new('L',(l,h),0);d=ImageDraw.Draw(M);[d.polygon([(a%1*l,b%1*h) for a,b in U[t]],fill=255) for t in I[w]];M=nd.binary_dilation(np.asarray(M)>0,iterations=2);A=T.astype(float);cr=(A.min(2)>120);n_=nd.uniform_filter((cr&M).astype(float),61)/np.maximum(nd.uniform_filter(M.astype(float),61),1e-6);la,n=nd.label(nd.binary_dilation(M&~cr,iterations=3));fait=[]
        for i,q in enumerate(nd.find_objects(la),1):
            g=la==i;H_,L_=[k.stop-k.start for k in q]
            if 8<max(H_,L_)<90 and n_[g].mean()>.5: g=nd.binary_dilation(g,iterations=3);an=nd.binary_dilation(g,iterations=6)&~g&cr;T[g]=np.median(T[an],0) if an.any() else (214,206,176);fait.append((q[0].start,q[1].start,H_,L_))
        print('embleme cote',s,'triangles',int(w.sum()),'effaces',fait[:8])
