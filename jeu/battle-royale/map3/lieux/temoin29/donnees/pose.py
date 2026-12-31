"""pose.py <dossier pret> [dossier data] : remplace TÔLE-FROIDE (deja present dans les donnees de base) par la version reparee. Se relance sans rien doubler. Python de Blender ou python3.
 1. sol du quartier ; 2. accotement en gravier ; 3. anciens objets otes, batiments (avec l'echelle : portes visibles) et objets reposes ; 4. bots ; 5. modeles, images, formes de loin.
 Ne pose NI coffre NI butin (final/butin_lieux.py s'en charge). Le kit tf_* repare est copie a la place de l'ancien : les autres lieux en profitent sans etre reposes, sauf leurs propres modeles."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
sys.path.insert(0,D+'../final');import range_lieux as RL_
import plan31 as PL,lieu_tf as LT
PR=sys.argv[1].rstrip('/')+'/';NOM=LT.NOM;KP=D+os.environ.get('TF_PRET','pret/');js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LT.lis_sol(PR+'m2_sol.bin.gz',C);H=H.copy();AV=D+'donnees/avant_tf.npz';b_=LT.BL;DEJA=False
if os.path.exists(AV):
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();LT.refait(H,S);LT.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LT.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
# accotement : gravier entre la chaussee et les dalles
sys.path.insert(0,D+'../vertige/donnees');import rues_vt as RV,shapely as sh
from shapely.geometry import Polygon,LineString,box
ax_=LineString([q for q in PL.ROUTE]);cou=sh.union_all([box(q[0],q[2],q[1],q[3]) for q in LT.RECT]);zone=ax_.buffer(11.5,cap_style='flat').intersection(box(-49,-7.5,45,9.2)).difference(ax_.buffer(LT.RW-.15)).difference(cou.buffer(.02));mo=lambda g:sh.transform(g,lambda P:np.stack(LT.W(P[:,0],P[:,1]),1));zone=mo(zone.buffer(-.05).buffer(.05));doux=mo(sh.union_all([LineString([(-49,-9),(-49,10)]),LineString([(45,-9),(45,10)])]))
zq=lambda x,y:RV.lit(h1,x,y)+.012;RV.ecrire(PR,NOM,RV.nappe('chaussee chemin','sol_gravier',zone,zq,None,doux))
sol=lambda x,y:float(LT.lit(H,x,y));dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(LT.lit(dh,x,y))
def dans(x,y,m=1.5): u,v=LT.L(x,y);return any(a-m<u<b+m and c-m<v<d+m for a,b,c,d,_,_n in LT.RECT) or -53<u<48 and -8<v<11
K=json.load(open(KP+'tf_kit.json'))['assets'];NOMS={b[0] for b in PL.BAT};FL=[(770.4,-.8),(801.5,-35.8),(759.8,13.),(780.2,-13.8)];ote=0       # FL : trois objets semes a cote, penches dans le vide
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        x,y=q[0],q[1]
        if n in NOMS: ote+=1;continue
        if abs(x-LT.O[0])<95 and abs(y-LT.O[1])<95:
            if dans(x,y) or n.startswith(("bf_","tf_caisse")) and any(math.hypot(x-a,y-b)<1.5 for a,b in FL): 
                if not n.startswith(('lampadaire_route','pylone')): ote+=1;continue
            e=delta(x,y)
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
C['bat']=[b for b in C['bat'] if b['n'] not in NOMS];C['coffres']=[q for q in C['coffres'] if q[4]!=NOM];G['coffres']=C['coffres']
f=lambda u,v,z,a:[*(round(k,3) for k in LT.W(u,v)),round(z+LT.DZ,3),round((LT.TOUR+a)%360,2)]
for n,u,v,z,a in PL.BAT: q=f(u,v,z,a);C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q+[1,0])      # l'echelle est obligatoire : sans elle les portes naissent sans position
OB=RL_.trie_temoin(LT.objets(H))
for n,u,v,z,a in OB: C['inst'].setdefault(n,[]).append(f(u,v,z,a))
for n,u,v,z,a in PL.EXT: x,y=LT.W(u,v);old=next((o for o in C['inst'].get(n,[]) if len(o)>4),[0]*4+[1,0]);C['inst'].setdefault(n,[]).append([round(x,2),round(y,2),round(sol(x,y),2),round((LT.TOUR+a)%360),*old[4:]])
# bots
B=json.load(open(D+'donnees/bots_tf.json'));bo=G['bots'];g=[i for i,q in enumerate(bo['points']) if not(abs(q[0]-LT.O[0])<95 and abs(q[1]-LT.O[1])<95 and dans(q[0],q[1],1.))];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-LT.O[0])<95 and abs(q[1]-LT.O[1])<95];ra=0
R_=[sh.polygons(np.stack(LT.W(*LT.coins(n,u,v,a)),1)[[0,6,34,28]]).buffer(.3) for n,u,v,z,a in OB if z<10.4 and not n.startswith(('tf_palette','tf_passerelle','tf_escalier','tf_rampe')) and not n.endswith(('_ouvert','_traversant','_plie'))];TR=sh.STRtree(R_)
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
for k,q in enumerate(pts):
    if abs(q[2]-sol(q[0],q[1]))>.6: continue
    for h_,i in sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8)[:3]:
        if h_<16 and not len(TR.query(LineString([P2[i][:2],q[:2]]),predicate='intersects')): LL.append([i,n0+k]);ra+=1
bo['points']=P2+pts;bo['liens']=LL+[[a+n0,b+n0] for a,b in B['liens']];G['departs']=[q for q in G['departs'] if not dans(q[0],q[1])];G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dans(q[1],q[2])]
# modeles et images
for n in os.listdir(KP):
    if n.startswith(('tf_','im_','entrepot_tf_','cheminee_tf','grue_tf')) and n.endswith(('.json','.bin','.webp')) and os.path.realpath(KP+n)!=os.path.realpath(PR+n): shutil.copyfile(KP+n,PR+n)
PQ.update({n:['tf_kit'] for n in K});PQ.update({b[0]:[b[0]] for b in PL.BAT})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
fm=PR+'tf_loin_marque.json'
if os.path.exists(fm) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(b[0],None) for b in PL.BAT];fin=len(BL)
for n in [b[0] for b in PL.BAT]:
    j=json.load(open(KP+n+'.json'));b=open(KP+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=KP+str(j['mats'].get(p['m'],{}).get('couleur'));c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if os.path.exists(im) else np.ones(3)*(.05 if p['m']=='ind_noir' else .5),(p['n'],1))
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536,n
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=[b[0] for b in PL.BAT]),open(fm,'w'));w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
if len(sys.argv)>2 and os.path.exists(sys.argv[2].rstrip('/')+'/fichiers.json'):      # images neuves (les modeles et les matieres y viennent aussi par donnees3.py)
    fj=sys.argv[2].rstrip('/')+'/fichiers.json';L_=json.load(open(fj));la={q[0] for q in L_};aj=[n for n in sorted({'tf_rouille_col.webp','tf_grille_col.webp'}|{v for b in PL.BAT for d in json.load(open(KP+b[0]+'.json'))['mats'].values() for v in d.values() if isinstance(v,str) and v.endswith('.webp') and os.path.exists(KP+v)}) if n not in la and os.path.exists(PR+n)];L_+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in aj];json.dump(L_,open(fj,'w'),ensure_ascii=False)
print(NOM,'pose : %d batiments, %d objets, %d vehicules et plantes, %d points de bots, %d raccords ; ote %d'%(len(PL.BAT),len(OB),len(PL.EXT),len(pts),ra,ote))
