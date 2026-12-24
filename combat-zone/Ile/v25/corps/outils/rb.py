import numpy as np,pickle,mh,sq,os
from PIL import Image
from perso import TS,PA,BO
def rb_perso(s,h):
    d=pickle.load(open(mh.C+f'sortie/rb_{s}.pkl','rb'));ax=lambda P:np.stack([P[...,0],P[...,2],-P[...,1]],-1)
    P=ax(d['P']);k=h/np.ptp(P[:,1]);y0=P[:,1].min();P=(P-[0,y0,0])*k;N={}
    for x,X in(('l','L'),('r','R')):
        for a,b in(('clavicle','Clavicle'),('upperarm','UpperArm'),('lowerarm','Forearm'),('hand','Hand'),('thigh','Thigh'),('calf','Calf'),('foot','Foot'),('ball','Toe0')): N[f'{a}_{x}']=f'Bip01 {X} {b}'
        for i,f in enumerate(('thumb','index','middle','ring','pinky')):
            for j in(1,2,3): N[f'{f}_0{j}_{x}']=f'Bip01 {X} Finger{i}'+('' if j==1 else str(j-1))
    N.update(pelvis='Bip01 Pelvis',spine_01='Bip01 Spine',spine_02='Bip01 Spine1',spine_03='Bip01 Spine2',neck_01='Bip01 Neck',head='Bip01 Head');I={v:q for q,v in N.items()}
    J={q:(ax(np.array(d['J'][v][0]))-[0,y0,0])*k for q,v in N.items()}
    for q,v in N.items(): J[q+'>']=(ax(np.array(d['J'][v][1]))-[0,y0,0])*k
    J['yeux']=(ax(np.array(d['J']['Bip01 REye'][0]))+ax(np.array(d['J']['Bip01 LEye'][0]))-[0,2*y0,0])*k/2
    for x in 'lr':
        for f in('thumb','index','middle','ring','pinky'): J[f'{f}_03_{x}>']=J[f'{f}_03_{x}']+(J[f'{f}_03_{x}']-J[f'{f}_02_{x}'])*.8
    W=np.zeros((len(P),len(mh.OS)))
    for i,g in enumerate(d['G']):
        b=g
        while b not in I: b=d['J'][b][2]
        W[:,mh.OS.index(I[b])]+=d['W'][:,i]
    W/=np.maximum(W.sum(1,keepdims=True),1e-9);K=sq.Corps(J,mh.OS,mh.PAR);Z=K.poids(P,W);F=d['F'];mi=np.array(d['mi']);UV=d['UV'];deb=np.concatenate([[0],np.cumsum([len(f) for f in F])]);n={'h':'m019','f':'f008'}[s];D=mh.C+f"dl/rb/{'Male_Adult_16' if s=='h' else 'Female_Adult_08'}/{n}_"
    for t in('body_color','head_color','opacity_color','body_normal','head_normal'):
        if os.path.exists(D+t+'.tga') and not os.path.exists(D+t+'.png'): Image.open(D+t+'.tga').save(D+t+'.png')
    im=np.asarray(Image.open(D+'body_color.png').convert('RGB')).astype(int);cl=np.zeros(len(F),int);fo=[mh.OS.index(f'{b}_{x}') for b in('foot','ball') for x in 'lr']
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    e=np.array([(f[0],v) for f in F for v in f[1:]]);_,lab=cc(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(P),)*2),directed=False);cf=np.array([lab[f[0]] for f in F]);yf=np.array([P[f][:,1].mean() for f in F]);bas={c:yf[(cf==c)].min() for c in set(cf)};print(s,'pieces',[(c,int((cf==c).sum()),round(bas[c],2),round(yf[cf==c].max(),2)) for c in set(cf) if (cf==c).sum()>60])
    mg=[mh.OS.index(b) for b in mh.OS if b[:4] in('hand','inde','midd','ring','pink','thum') or b[:4]=='lowe']
    for i,f in enumerate(F):
        nm=d['mats'][mi[i]];y=P[f][:,1].mean()
        if 'head' in nm: cl[i]=0;continue
        if 'opac' in nm: cl[i]=1;continue
        u=UV[deb[i]:deb[i+1]].mean(0);u=u*.6+UV[deb[i]:deb[i+1]]*.4;c=np.median([im[int((1-v[1])%1*(im.shape[0]-1)),int(v[0]%1*(im.shape[1]-1))] for v in u],axis=0)
        peau=(c[0]-c[2]>38 and c[0]>125 and c[0]>c[1]);w=W[f].mean(0)
        if w[mg].sum()>.75: peau=True
        if y<J['pelvis'][1]+.05 and w[mg].sum()<.3: peau=False
        cl[i]=2 if peau else (5 if (w[fo].sum()>.62) else (3 if y>YT[s] else 4))
    M=[dict(genre='peau',img=D+'head_color.png',normale=D+'head_normal.png',val=.72,sat=1.0),dict(genre='image',img=D+'opacity_color.png',alpha=1),dict(genre='peau',img=D+'body_color.png',normale=D+'body_normal.png',val=.72,sat=1.0),dict(genre='tissu',col=TS,normale=D+'body_normal.png'),dict(genre='tissu',col=PA,normale=D+'body_normal.png'),dict(genre='cuir',col=BO,normale=D+'body_normal.png')]
    if not os.path.exists(D+'opacity_color.png'): M[1]=M[0]
    L=[dict(nom='corps',P=P,Z=Z,F=F,UV=UV,mat=M,mi=cl,lisse=False)];return dict(K=K,L=L,tri=sum(len(f)-2 for f in F),J=J)
YT=dict(h=.885,f=.92)
