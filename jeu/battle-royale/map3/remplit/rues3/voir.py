"""voir.py : vue.jpg = le kit (quatre vues) et deux plans vus du dessus ; dessin par le calcul, sans navigateur"""
import sys;sys.path[:0]=['..','.'];from outil import *;from PIL import Image,ImageDraw;import gzip
K=json.load(open('kit/pret/r3_kit.json'))['assets'];KB=open('kit/pret/r3_kit.bin','rb').read();PU=np.asarray(Image.open('kit/pret/r3_pubs_col.webp').convert('RGB')).astype(float)
def vue(n,oeil,vise,w=500,h=420,f=1.25):
    o,v=np.array(oeil,float),np.array(vise,float);d=(v-o)/np.linalg.norm(v-o);r=np.cross(d,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,d);I=np.full((h,w,3),(170,190,205),float);I[int(h*.5+d[2]*f*h*1.0)if 0 else h:]=0;Z=np.full((h,w),1e9)
    T=[(np.array([[-14,-14,0],[14,-14,0],[14,14,0]],float),None,(120,128,92)),(np.array([[-14,-14,0],[14,14,0],[-14,14,0]],float),None,(120,128,92))]
    for p in K[n]['parts']['near']:
        q=np.frombuffer(KB,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);U=np.frombuffer(KB,'<f4',p['n']*2,p['u']).reshape(-1,2);x=np.frombuffer(KB,'<u2',p['i'],p['x']).reshape(-1,3);c=np.frombuffer(KB,'u1',p['n']*4,p['c']).reshape(-1,4)
        T+=[(q[t],U[t] if 'pubs' in p['m'] else None,(150,146,138) if 'bet' in p['m'] else (92,112,104)) for t in x]
    for q,U,c in T:
        e=(q-o)@np.stack([r,u,d]).T;z=e[:,2]
        if z.min()<.2: continue
        s=np.c_[w/2+e[:,0]/z*f*h,h/2-e[:,1]/z*f*h];a,b=np.floor(s.min(0)).astype(int),np.ceil(s.max(0)).astype(int)+1;a=np.maximum(a,0);b=np.minimum(b,(w,h))
        if (b<=a).any(): continue
        gx,gy=np.meshgrid(np.arange(a[0],b[0])+.5,np.arange(a[1],b[1])+.5);D=(s[1,1]-s[2,1])*(s[0,0]-s[2,0])+(s[2,0]-s[1,0])*(s[0,1]-s[2,1])
        if abs(D)<1e-9: continue
        l0=((s[1,1]-s[2,1])*(gx-s[2,0])+(s[2,0]-s[1,0])*(gy-s[2,1]))/D;l1=((s[2,1]-s[0,1])*(gx-s[2,0])+(s[0,0]-s[2,0])*(gy-s[2,1]))/D;l2=1-l0-l1;iz=l0/z[0]+l1/z[1]+l2/z[2];no=np.cross(q[1]-q[0],q[2]-q[0]);no/=np.linalg.norm(no)+1e-12
        if no@(q[0]-o)>0 and U is not None: continue
        zz=1/np.where(iz>0,iz,1e-9);S_=Z[a[1]:b[1],a[0]:b[0]];m=(l0>=-1e-3)&(l1>=-1e-3)&(l2>=-1e-3)&(zz<S_);S_[m]=zz[m];lu=.55+.45*abs(no@np.array([.45,-.6,.66]))
        if U is None: I[a[1]:b[1],a[0]:b[0]][m]=np.array(c)*lu
        else: uu=(l0/z[0]*U[0,0]+l1/z[1]*U[1,0]+l2/z[2]*U[2,0])*zz;vv=(l0/z[0]*U[0,1]+l1/z[1]*U[1,1]+l2/z[2]*U[2,1])*zz;I[a[1]:b[1],a[0]:b[0]][m]=PU[np.clip((vv[m]*2048).astype(int),0,2047),np.clip((uu[m]*2048).astype(int),0,2047)]*lu
    return Image.fromarray(I.clip(0,255).astype('u1'))
S_=Image.new('RGB',(1500,1010));[S_.paste(vue(*a),p) for a,p in((('r3_pub_a1',(-7,-15,1.7),(-.5,0,5.2)),(0,0)),(('r3_pub_b0',(9,14,3),(-.3,0,4.6)),(500,0)),(('r3_pub_t0',(4,-9,1.7),(.4,0,1.9)),(1000,0)))]
J=json.load(open('avant/pret/m2_voies.json'));B=gzip.open('avant/pret/m2_voies.bin.gz').read();M=json.load(open('mis.json'));X=Map('essai/pret','essai/data');A=json.load(open('avant/pret/m2_carte.json'))['inst']
CO={'ht_lampe':(255,190,0),'vt_lanterne1':(255,190,0),'mo_reverbere':(255,190,0),'mo_globes':(255,190,0),'mo_feu':(255,0,0),'mo_potence':(255,0,0),'mo_stop':(200,0,120),'rp_incendie':(255,60,0),'mo_s_passage':(0,60,255),'vt_potelets':(0,0,0)}
for k,(cx,cy,R) in enumerate(((165,-40,95),(400,140,95),(45,240,95))):
    I=Image.new('RGB',(500,590),(150,165,120));d=ImageDraw.Draw(I);f=500/(2*R);px=lambda q:[((a-cx+R)*f,(cy+R*1.18-b_)*f) for a,b_ in q]
    for v_ in J:
        c=(95,95,98) if v_['n'].startswith('chaussee') else (190,184,170) if v_['n'].startswith('dalle') else (240,240,240) if v_['n']=='marquage' else None
        if c is None or v_['mn'][0]>cx+R or v_['mn'][0]+v_['sz'][0]<cx-R: continue
        v=np.frombuffer(B,'<u2',v_['nv']*3,v_['p']).reshape(-1,3)/65535*np.array(v_['sz'])+np.array(v_['mn']);t=np.stack([v[:,0],-v[:,2]],1)[np.frombuffer(B,'<u2',v_['ni'],v_['x']).reshape(-1,3)];e=t.mean(1);[d.polygon(px(q),fill=c) for q in t[(abs(e[:,0]-cx)<R+5)&(abs(e[:,1]-cy)<R*1.2+5)]]
    for n,l in X.C['inst'].items():
        if n.startswith(('entrepot','immeuble')) and n in X.DI and '_sol' not in n:
            for q in l:
                if q[2]>-100 and abs(q[0]-cx)<R+30 and abs(q[1]-cy)<R*1.2+30: a,b_=X.DI[n][:2];c,s=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));d.polygon(px([(q[0]+i*c-j*s,q[1]+i*s+j*c) for i,j in((a[0],a[1]),(b_[0],a[1]),(b_[0],b_[1]),(a[0],b_[1]))]),fill=(170,120,95),outline=(90,60,50))
    for n in CO:
        for q in A.get(n,[]):
            if q[2]>-100: (x,y),=px([q[:2]]);d.ellipse((x-3,y-3,x+3,y+3),outline=CO[n],width=1)
    for n,p,h in M: (x,y),=px([np.mean(p,0)]);d.polygon(px(p),fill=(30,60,230)) if n.startswith('r3') else d.ellipse((x-3,y-3,x+3,y+3),fill=CO.get(n,(0,160,170)))
    S_.paste(I,(k*500,420))
S_.save('vue.jpg',quality=85)
