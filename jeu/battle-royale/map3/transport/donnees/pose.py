"""pose.py <pret> [data] : TRANSPORT, a passer APRES tous les lieux. Les vrais modeles prennent la place des notres sous le meme nom : rien ne bouge sur la map. Refait la forme de loin du chalutier."""
import sys,os,json,gzip,shutil,numpy as np
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';PR=sys.argv[1].rstrip('/')+'/';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,PQ,LJ=js('m2_carte.json'),js('m2_paquets.json'),js('m2_loin.json');KS={k:json.load(open(D+'pret/%s.json'%k)) for k in('tv_kit','tv_kit2')};OU={n:k for k,q in KS.items() for n in q['assets']};A=set(OU);mis={n for n in A if n in C['inst']}
for n in os.listdir(D+'pret'):
    if n.startswith('tv_') and n.endswith(('.json','.bin','.webp')): shutil.copyfile(D+'pret/'+n,PR+n)
PQ.update({n:[k] for n,k in OU.items()})
# ---- la station-service, a la sortie est du centre-ville : terrain mis a plat, dalle, deux voitures
import math,re
Q_=D+'../';_t=open(Q_+'beton/donnees/lieu_bf.py',encoding='utf8').read();N,R_=2561,1280;exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);exec('def ecrit_sol'+_t.split('def ecrit_sol')[1].split('\n')[0]);H,S_=lis_sol(PR+'m2_sol.bin.gz',C)
X0,Y0,T0,Z0=228.1,-63.1,45.0,12.92;c_,s_=math.cos(math.radians(T0)),math.sin(math.radians(T0));ii,kk=np.mgrid[0:N,0:N];x_,y_=kk-R_,R_-ii;u,v=(x_-X0)*c_+(y_-Y0)*s_,-(x_-X0)*s_+(y_-Y0)*c_;d=np.hypot(np.maximum(abs(u+0.)-12.4,0),np.maximum(abs(v)-12.2,0));k=np.clip(1-d/9.,0,1);k=k*k*(3-2*k);k=np.where(u<-13.,k*np.clip((u+16.5)/3.5,0,1),k);H=H*(1-k)+(Z0-.05)*k;ecrit_sol(PR+'m2_sol.bin.gz',C,H,S_)
for n in list(C['inst']):          # arbres, buissons et rochers qui se trouvaient la
    if n.startswith(('arbre','sapin','buisson','rocher','souche')): C['inst'][n]=[q for q in C['inst'][n] if not(abs((q[0]-X0)*c_+(q[1]-Y0)*s_)<14 and abs(-(q[0]-X0)*s_+(q[1]-Y0)*c_)<14)]
P_=lambda n,u,v,a,z=0.:C['inst'].setdefault(n,[]).append([round(X0+u*c_-v*s_,3),round(Y0+u*s_+v*c_,3),round(Z0+z,3),round((T0+180+a)%360,2),1,0])
P_('entrepot_tv_station',0,0,0);C['bat'].append(dict(n='entrepot_tv_station',voulu='entrepot_tv_station',x=X0,y=Y0,z=Z0,tour=(T0+180)%360,lieu='VERTIGE'));P_('tv_citadine',-7.9,-1.2,90);P_('tv_depanneuse',5.2,-7.4,0);mis={n for n in A if n in C['inst']}
# ---- le vrai porte-conteneurs est plein : ce qui trainait dans l'ancienne cale et sur l'ancien pont s'en va, points de bots compris
q=C['inst']['entrepot_pr_cargo'][0];ca,sa=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));bord=lambda x,y:abs((x-q[0])*ca+(y-q[1])*sa)<63 and abs(-(x-q[0])*sa+(y-q[1])*ca)<11.5;ote=0
for n in list(C['inst']):
    if n=='entrepot_pr_cargo' or n.startswith('pr_barque'): continue
    L=[o for o in C['inst'][n] if not bord(o[0],o[1])];ote+=len(C['inst'][n])-len(L);C['inst'][n]=L
    if not L: del C['inst'][n]
C['coffres']=[o for o in C['coffres'] if not bord(o[0],o[1])];G=js('m2_jeu.json');BP=G['bots']['points'];nv={};[nv.setdefault(i,len(nv)) for i,o in enumerate(BP) if not bord(o[0],o[1])];G['bots']['liens']=[[nv[a],nv[b_]] for a,b_ in G['bots']['liens'] if a in nv and b_ in nv];G['bots']['points']=[BP[i] for i in nv];G['coffres']=[o for o in G['coffres'] if not bord(o[0],o[1])] if G.get('coffres') and isinstance(G['coffres'][0],list) else G.get('coffres');w('m2_jeu.json',G);print('navire : %d objets otes, %d points de bots'%(ote,len(BP)-len(nv)))
# la locomotive de l'usine est plus longue que l'ancienne : on l'avance d'autant sur sa voie
for o in C['inst'].get('br_loco',[]): g=math.radians(o[3]);o[0]=round(o[0]-0+2.0*math.cos(g),3);o[1]=round(o[1]+2.0*math.sin(g),3)
mis={n for n in A if n in C['inst']};w('m2_carte.json',C)
BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);BB={k:open(D+'pret/%s.bin'%k,'rb').read() for k in KS}
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
for n in (mis&set(LJ))|{'entrepot_tv_station'}:
    pos,nor,col,idx,v0=[],[],[],[],0;j=KS[OU[n]];b=BB[OU[n]]
    for p in j['assets'][n]['parts']['far']:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);uv=np.frombuffer(b,'<f4',p['n']*2,p['u']).reshape(-1,2);fi=next((d+j['mats'][p['m']]['couleur'] for d in(D+'pret/',PR) if os.path.exists(d+j['mats'][p['m']]['couleur'])),None);im=np.asarray(Image.open(fi).convert('RGB').resize((256,256)),float)/255 if fi else np.full((256,256,3),.4);c=lin(im[np.clip((uv[:,1]*255).astype(int),0,255),np.clip((uv[:,0]*255).astype(int),0,255)])
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')));print('de loin refait',n)
w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9));print('TRANSPORT :',len(mis),'objets remplaces,',sum(len(C['inst'][n]) for n in mis),'exemplaires ; sans emploi',sorted(A-mis))
