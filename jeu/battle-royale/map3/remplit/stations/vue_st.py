"""vue_st.py : les 6 stations vues de biais depuis la route (vrais triangles, couleur par famille, nappes et marquages compris) -> vue_st.jpg"""
import sys,json,math,gzip,numpy as np
from numba import njit
from PIL import Image,ImageDraw
ICI='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/stations/';F=ICI+'../../final/';sys.argv=['flotte',ICI+'../../final/etat/pret/','402,-60','60']
SRC=open(F+'flotte.py').read().split('\nIN=[')[0];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
P=ICI+'essai/pret/';C=json.load(open(P+'m2_carte.json'));V=json.load(open(P+'m2_voies.json'));B=gzip.open(P+'m2_voies.bin.gz').read();H=np.load(ICI+'../../serre/sol_neuf.npz')['H'].astype(float);W_,H_=700,520
sys.path[:0]=[ICI];import pose_stations as M
for c in json.load(open(ICI+'cours.json')): M.aplat(H,c)
@njit
def trace(T,col,Z,I):
    for k in range(len(T)):
        a,b,c=T[k,0],T[k,1],T[k,2];d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d)<1e-6: continue
        x0=max(0,int(min(a[0],b[0],c[0])));x1=min(Z.shape[1]-1,int(max(a[0],b[0],c[0]))+1);y0=max(0,int(min(a[1],b[1],c[1])));y1=min(Z.shape[0]-1,int(max(a[1],b[1],c[1]))+1)
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                u=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/d;v=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/d
                if u<-1e-3 or v<-1e-3 or u+v>1.001: continue
                z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
                if z<Z[y,x]: Z[y,x]=z;I[y,x]=col[k]
def teinte(n):
    for p,c in(('entrepot',(196,150,120)),('gu_auto',(90,110,160)),('tv_',(60,120,200)),('break',(60,120,200)),('pk_auto',(60,120,200)),('vt_',(220,220,220)),('fourgon',(220,220,220)),('auto2',(70,50,40)),('rp_epave',(70,50,40)),('rp_c',(210,60,50)),('tf_c',(210,60,50)),('pp_',(230,200,40)),('ca_p',(230,200,40)),('ca_g',(230,200,40)),('rp_pompe',(230,200,40)),('gu_s',(190,170,110)),('nu_',(200,60,200)),('mo_rev',(30,30,30)),('arbre',(70,120,60)),('sapin',(50,100,60)),('buisson',(80,130,60))):
        if n.startswith(p): return c
    return(150,150,150)
VI={};out=Image.new('RGB',(W_*2,H_*4))
for i,s in enumerate(json.load(open(ICI+'sites_st.json'))+[dict(nom='PLEIN-PHARE, avant le bitume du lieu',x=-217.1,y=159.9,cap=218,L=1)]):
    cx,cy,cp=s['x'],s['y'],math.radians(s['cap']);du=8 if s['L']==34 and s['nom'][11:]!='port' else -8 if s['nom'][11:]=='port' else 4 if 'ecran' in s['nom'] else 0;dv=6 if 'garag' in s['nom'] else 1
    cx,cy=cx+du*math.cos(cp)-dv*math.sin(cp),cy+du*math.sin(cp)+dv*math.cos(cp);z0=float(H[int(1280-cy),int(cx+1280)]);el=math.radians(48);sc=12.5
    def proj(T):
        x,y,z=T[...,0]-cx,T[...,1]-cy,T[...,2]-z0;u=x*math.cos(cp)+y*math.sin(cp);v=-x*math.sin(cp)+y*math.cos(cp);return np.stack([W_/2+u*sc,H_/2-(v*math.sin(el)+z*math.cos(el))*sc,v*math.cos(el)-z*math.sin(el)],-1)
    TT=[];CC=[]
    def met(T,c,dz=0.):
        n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;l=.45+.55*np.abs(n@np.array([.35,-.5,.79]));q=proj(T);q[...,2]-=dz;TT.append(q);CC.append(np.clip(np.array(c,float)*l[:,None],0,255))
    X_,Y_=np.meshgrid(np.arange(int(cx)-38,int(cx)+38),np.arange(int(cy)-38,int(cy)+38));h=lambda x,y:H[1280-y,x+1280];p=lambda a,b:np.stack([X_+a,Y_+b,h(X_+a,Y_+b)],-1).reshape(-1,3).astype(float)
    met(np.concatenate([np.stack([p(0,0),p(1,0),p(1,1)],1),np.stack([p(0,0),p(1,1),p(0,1)],1)]),(120,140,80))
    for f in V:
        if not f['n'].startswith(('chaussee','marquage')) or abs(f['mn'][0]+f['sz'][0]/2-cx)>60+f['sz'][0]/2 or abs(-f['mn'][2]-f['sz'][2]/2-cy)>60+f['sz'][2]/2: continue
        w=4 if f['nv']>65535 else 2;q=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);T=np.stack([q[:,0],-q[:,2],q[:,1]],1)[np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3)]
        if f['n']=='marquage':
            u=np.frombuffer(B,'<f4',f['nv']*2,f['u']).reshape(-1,2)[np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3)].mean(1);tr=u[:,1]<.5;hu=(u[:,0]>.75)&~tr;met(T[tr],(35,30,28),.3);met(T[hu],(50,50,55),.3);met(T[~tr&~hu],(235,235,225),.35)
        else: met(T,(92,94,100) if f.get('lieu')=='STATIONS' else (120,122,130),.15)
    for v in json.load(open(ICI+'acces.json')):      # les acces neufs, pas encore batis : simple ruban
        q=np.array(v['pts']);n_=np.gradient(q,axis=0);n_=np.c_[-n_[:,1],n_[:,0]]/np.hypot(*n_.T)[:,None]*v['l']/2;q3=lambda w:np.c_[w,[H[int(round(1280-y)),int(round(x+1280))]+.25 for x,y in w]];l_,r_=q3(q+n_),q3(q-n_);met(np.concatenate([np.stack([l_[:-1],r_[:-1],r_[1:]],1),np.stack([l_[:-1],r_[1:],l_[1:]],1)]),(150,130,110),.2)
    for n,l in list(C['inst'].items())+[(b['n'],[[b['x'],b['y'],b['z'],b['tour'],1]]) for b in C['bat']]:
        for q in l:
            if q[2]<-100 or abs(q[0]-cx)>45 or abs(q[1]-cy)>45 or n not in g['KIT']: continue
            if n not in VI: VI[n]=g['vis'](n)
            T=VI[n]*(q[4] if len(q)>4 and q[4] else 1);met(g['tourne'](T,q),teinte(n))
    Z=np.full((H_,W_),1e9);I=np.zeros((H_,W_,3));trace(np.concatenate(TT),np.concatenate(CC),Z,I);im=Image.fromarray(I.astype('u1'));ImageDraw.Draw(im).text((8,8),s['nom'],fill=(255,255,255));out.paste(im,(W_*(i%2),H_*(i//2)))
out.save(ICI+'vue_st.jpg',quality=86);print('ok',len(VI))
