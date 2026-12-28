"""pose.py <pret> [data] : TRANSPORT, a passer APRES tous les lieux. Les vrais modeles prennent la place des notres sous le meme nom : rien ne bouge sur la map. Refait la forme de loin du chalutier."""
import sys,os,json,gzip,shutil,numpy as np
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';PR=sys.argv[1].rstrip('/')+'/';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,PQ,LJ=js('m2_carte.json'),js('m2_paquets.json'),js('m2_loin.json');j=json.load(open(D+'pret/tv_kit.json'));A=set(j['assets']);mis={n for n in A if n in C['inst']}
for n in os.listdir(D+'pret'):
    if n.startswith('tv_') and n.endswith(('.json','.bin','.webp')): shutil.copyfile(D+'pret/'+n,PR+n)
PQ.update({n:['tv_kit'] for n in A})
# ---- la station-service, a la sortie est du centre-ville : terrain mis a plat, dalle, deux voitures
import math,re
Q_=D+'../';_t=open(Q_+'beton/donnees/lieu_bf.py',encoding='utf8').read();N,R_=2561,1280;exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);exec('def ecrit_sol'+_t.split('def ecrit_sol')[1].split('\n')[0]);H,S_=lis_sol(PR+'m2_sol.bin.gz',C)
X0,Y0,T0,Z0=228.1,-63.1,45.0,12.92;c_,s_=math.cos(math.radians(T0)),math.sin(math.radians(T0));ii,kk=np.mgrid[0:N,0:N];x_,y_=kk-R_,R_-ii;u,v=(x_-X0)*c_+(y_-Y0)*s_,-(x_-X0)*s_+(y_-Y0)*c_;d=np.hypot(np.maximum(abs(u+0.)-12.4,0),np.maximum(abs(v)-12.2,0));k=np.clip(1-d/9.,0,1);k=k*k*(3-2*k);k=np.where(u<-13.,k*np.clip((u+16.5)/3.5,0,1),k);H=H*(1-k)+(Z0-.05)*k;ecrit_sol(PR+'m2_sol.bin.gz',C,H,S_)
for n in list(C['inst']):          # arbres, buissons et rochers qui se trouvaient la
    if n.startswith(('arbre','sapin','buisson','rocher','souche')): C['inst'][n]=[q for q in C['inst'][n] if not(abs((q[0]-X0)*c_+(q[1]-Y0)*s_)<14 and abs(-(q[0]-X0)*s_+(q[1]-Y0)*c_)<14)]
P_=lambda n,u,v,a,z=0.:C['inst'].setdefault(n,[]).append([round(X0+u*c_-v*s_,3),round(Y0+u*s_+v*c_,3),round(Z0+z,3),round((T0+180+a)%360,2),1,0])
P_('entrepot_tv_station',0,0,0);C['bat'].append(dict(n='entrepot_tv_station',voulu='entrepot_tv_station',x=X0,y=Y0,z=Z0,tour=(T0+180)%360,lieu='VERTIGE'));P_('tv_citadine',-7.9,-1.2,90);P_('tv_depanneuse',5.2,-7.4,0);mis={n for n in A if n in C['inst']};w('m2_carte.json',C)
BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);b=open(D+'pret/tv_kit.bin','rb').read()
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
for n in (mis&set(LJ))|{'entrepot_tv_station'}:
    pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);uv=np.frombuffer(b,'<f4',p['n']*2,p['u']).reshape(-1,2);im=np.asarray(Image.open(next(d+j['mats'][p['m']]['couleur'] for d in(D+'pret/',PR) if os.path.exists(d+j['mats'][p['m']]['couleur']))).convert('RGB').resize((256,256)),float)/255;c=lin(im[np.clip((uv[:,1]*255).astype(int),0,255),np.clip((uv[:,0]*255).astype(int),0,255)])
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')));print('de loin refait',n)
w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9));print('TRANSPORT :',len(mis),'objets remplaces,',sum(len(C['inst'][n]) for n in mis),'exemplaires ; sans emploi',sorted(A-mis))
