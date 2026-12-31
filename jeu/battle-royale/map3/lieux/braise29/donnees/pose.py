"""pose.py <dossier pret> [dossier data] : met BRAISE-NOIRE a sa place sur les donnees du moment. Se relance sans rien doubler.
 1. ote les caisses, coffres et bots provisoires du lieu ; 2. terrain et matieres du sol ; 3. batiments, objets, cloture, passerelle, portes, coffres, bots ; 4. formes de loin, mini-carte.
 Fichiers changes : m2_carte, m2_jeu, m2_sol, m2_paquets, m2_loin (+ .bin.gz), m2_mini.webp (et data/m2_plan.webp). Modeles et images copies a cote. Demande donnees/bots_br.json (fait par verifie_br.py)."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import lieu_br as LB,plan_br as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;NOM='BRAISE-NOIRE';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_br.npz';b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
DEJA=False
if os.path.exists(AV):          # deja pose ici : on repart du terrain d'avant
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();ZL=LB.refait(H,S,G);LB.cale();LB.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
B=json.load(open(D+'donnees/bots_br.json'));aj=json.load(open(D+'donnees/ajouts_br.json')) if os.path.exists(D+'donnees/ajouts_br.json') else [];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/final');import range_lieux;B,aj=range_lieux.fais('braise',B,aj,PB);co=LB.contour(G)
sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(nd.map_coordinates(dh,[[LB.R_-y],[x+LB.R_]],order=1)[0])
def dans(x,y): return bool(LB.dedans(co,*map(np.array,PB.L(x,y))))
MIENS=set(json.load(open(D+'pret/br_kit.json'))['assets'])|{q[0] for q in LB.BATS};GARDES=('arbre','sapin','pin','buisson','rocher','souche');NOMS={q[0] for q in LB.BATS};ob=[q[1:3] for q in B['garde']+B['cloture']+aj];ote=0
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        if n in NOMS: ote+=1;continue
        if abs(q[0]-PB.O[0])<150 and abs(q[1]-PB.O[1])<150:
            u,v=PB.L(q[0],q[1])
            if dans(q[0],q[1]):
                g=n.startswith(GARDES);vieux=n in MIENS or not g and n.startswith(('tf_','bf_','auto2_','caisse','tonneau','palette','barriere','br_'))
                if vieux or g and (min(float(LB.dbat(b,np.array(u),np.array(v))) for b in PB.BAT if b[4])<3.2 or min(PB.seg(u,v,a,b) for T in(PB.TA,PB.TB) for a,b in zip(T,T[1:]))<4.5 or min(math.hypot(u-a,v-b) for a,b in ob)<2.4): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
C['coffres']=[q for q in C['coffres'] if q[4]!=NOM and not dans(q[0],q[1])];C['bat']=[b for b in C['bat'] if b['n'] not in MIENS];C['panneaux']=[q for q in C['panneaux'] if not dans(q[1],q[2])]
f=lambda u,v,z,a:[*(round(k,3) for k in PB.W(u,v)),round(z+ZL,3),round((PB.TOUR+a)%360,2)]
def au_sol(u,v,n,a=0.):
    """at the lowest of its corners, so that nothing floats; a wall: at the lowest of its two ends (its foot goes 70 cm down)"""
    x,y=PB.W(u,v)
    if n.startswith(('br_mur','br_bac')): c,s=math.cos(math.radians(PB.TOUR+a)),math.sin(math.radians(PB.TOUR+a));return round(max(min(sol(x+c*k,y+s*k) for k in(-2.9,-1.5,0,1.5,2.9)),sol(x,y)-.8)-.06,3)
    return round(min(sol(x+a_,y+b) for a_ in(-.7,0,.7) for b in(-.7,0,.7)) if not n.startswith(('br_soute','tf_cont','br_tuyaux','br_portail','br_wagon','br_loco')) else sol(x,y)-.06*(not n.startswith(('br_wagon','br_loco'))),3)
for n,u,v,z,a in LB.BATS: q=f(u,v,z,a);C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q+[1])      # l'echelle 1 est obligatoire : sans elle les portes n'ont pas de place (NaN) et ne s'ouvrent jamais
RETIRE=[(437.0,-349.0),(541.4,-405.6)]      # deux objets dont un coin restait en l'air au bord de la rue
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    if any(math.hypot(PB.W(u,v)[0]-x_,PB.W(u,v)[1]-y_)<1. for x_,y_ in RETIRE): continue
    q=f(u,v,0 if z is None else z,a);
    if z is None: q[2]=au_sol(u,v,n,a)
    if not n.startswith(('br_','tf_')): old=next((o for o in C['inst'].get(n,[]) if len(o)>4),None);q=q+list(old[4:]) if old else q
    C['inst'].setdefault(n,[]).append(q)
# coffres et butin : poses apres, par final/butin_lieux.py, a partir des points de bots
G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];G['shops']=[s if not dans(s[0],s[1]) else s for s in G['shops']]
# bots : mes points a la place des anciens, cousus aux voisins
bo=G['bots'];g=[i for i,q in enumerate(bo['points']) if not dans(q[0],q[1])];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-PB.O[0])<165 and abs(q[1]-PB.O[1])<165];ra=0
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
for k,q in enumerate(pts):
    o=sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8)[:2]
    for h_,i in o:
        if h_<11: LL.append([i,n0+k]);ra+=1
bo['points']=P2+pts;bo['liens']=LL+[[a+n0,b+n0] for a,b in B['liens']];G['departs']=[q for q in G['departs'] if not dans(q[0],q[1])];G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dans(q[1],q[2]) or float(LB.droutes(G,np.array(q[1]),np.array(q[2])))<3.4]
import sols_br;sols_br.rues(H,PR)
# modeles, images, formes de loin
for d in(D+'pret/',D+'../temoin/pret/'):
    for n in os.listdir(d):
        if n.endswith(('.json','.bin','.webp')) and (n.startswith(('br_','im_','entrepot_br','cheminee_br')) and 'essai' not in n or d.endswith('temoin/pret/') and n.startswith('tf_')) and (n.startswith(('br_','entrepot_br','cheminee_br')) or not os.path.exists(PR+n)): shutil.copyfile(d+n,PR+n)
PQ.update({n:['br_kit'] for n in json.load(open(D+'pret/br_kit.json'))['assets']});PQ.update({n:['tf_kit'] for n in json.load(open(D+'../temoin/pret/tf_kit.json'))['assets']});PQ.update({q[0]:[q[0]] for q in LB.BATS})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'../temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
fm=PR+'br_loin_marque.json'
if os.path.exists(fm) and all(n in LJ for n in json.load(open(fm))['objets']) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(q[0],None) for q in LB.BATS]
fin=len(BL)
for n in [q[0] for q in LB.BATS]:
    j=json.load(open(D+'pret/'+n+'.json'));b=open(D+'pret/'+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=next((d+str(j['mats'].get(p['m'],{}).get('couleur')) for d in(D+'pret/',D+'../temoin/pret/') if os.path.exists(d+str(j['mats'].get(p['m'],{}).get('couleur')))),None);c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if im else np.ones(3)*.4,(p['n'],1))
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=[q[0] for q in LB.BATS]),open(PR+'br_loin_marque.json','w'))
# mini-carte
mi=[PR+'m2_mini.webp']+([DA+'m2_plan.webp'] if DA else [])
for m in [m for m in mi if os.path.exists(m)]:
    im=Image.open(m).convert('RGB');k=im.width/2560;d=ImageDraw.Draw(im);p=lambda u,v:((PB.W(u,v)[0]+1280)*k,(1280-PB.W(u,v)[1])*k)
    for u,v,rx,ry,h in PB.BUTTES: d.polygon([p(u+rx*.8*math.cos(a),v+ry*.8*math.sin(a)) for a in np.linspace(0,6.283,14)],fill=(170,168,130))
    for T in([PB.RAIL]+[l for l,_ in PB.RUES]+[PB.TA,PB.TB,PB.RK]): d.line([p(*q[:2]) for q in T],fill=(206,120,60) if T in(PB.TA,PB.TB) else (150,146,140),width=max(2,round((3.6 if T is not PB.RK else 2.)*k)))
    COU=dict(halle=(120,172,196),bureaux=(222,218,206),chaufferie=(176,112,84),quai=(214,150,70),cuve=(224,212,176),tour=(200,90,70),pompes=(232,186,84),bassin=(96,140,140),cheminee=(196,80,60))
    for n,u,v,z,a in LB.BATS:
        b=next(b for b in PB.BAT if b[0]==n)
        if not b[4]: continue
        g=math.radians(a);Q=[(u+b[4]*math.cos(t),v+b[4]*math.sin(t)) for t in np.linspace(0,6.283,24)] if any(k_ in n for k_ in PB.ROND) or 'chem' in n else [(u+x*math.cos(g)-y*math.sin(g),v+x*math.sin(g)+y*math.cos(g)) for x,y in((-b[4],-b[5]),(b[4],-b[5]),(b[4],b[5]),(-b[4],b[5]))];d.polygon([p(*q) for q in Q],fill=next(c for k_,c in COU.items() if k_ in n),outline=(96,92,86))
    im.save(m,quality=88)
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
print(NOM,'pose, z local 0 = %.2f : %d batiments, %d objets a la main, %d de cloture, %d ajoutes, %d coffres, %d points de bots, %d raccords ; ote %d objets'%(ZL,len(LB.BATS),len(B['garde']),len(B['cloture']),len(aj),len(B['coffres']),len(pts),ra,ote))
