"""pose.py <dossier pret> [dossier data] : met MORTE-LUNE a sa place sur les donnees du moment. Se relance sans rien doubler.
 1. ote les caisses, coffres et bots provisoires du lieu ; 2. terrain et matieres du sol ; 3. batiments, objets, cloture, passerelle, portes, coffres, bots ; 4. formes de loin, mini-carte.
 Fichiers changes : m2_carte, m2_jeu, m2_sol, m2_paquets, m2_loin (+ .bin.gz), m2_mini.webp (et data/m2_plan.webp). Modeles et images copies a cote. Demande donnees/bots_ml.json (fait par verifie_bf.py)."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import lieu_ml as LB,plan_ml as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;NOM='MORTE-LUNE';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_ml.npz';b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
DEJA=False
if os.path.exists(AV):          # deja pose ici : on repart du terrain d'avant
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();ZL=LB.refait(H,S,G);LB.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
# rues, trottoirs, place et bordures en modele : le programme ne peint le sol (plans 9 et 5) qu'au dela de 120 m (voir SOL.md)
import rues_vt as RV,shapely as sh
FO=LB.FO;hq=lambda x,y:RV.lit(h1,x,y);nb=lambda x,y:RV.lit(LB.NIV['base'],x,y);zt=lambda x,y:np.maximum(nb(x,y),hq(x,y))+.012
FM=RV.nappe('dalle paves_place','sol_paves',FO['place'],zt,None,FO['place'].boundary)
for f_ in FM: f_['b'][:,2]=0.      # distance au milieu = 0 : sols2.js retire les trois quarts de la mousse verte sur nos allees
RV.ecrire(PR,NOM,FM)
B=json.load(open(D+'donnees/bots_ml.json'));
def grand(B):
    """only the points one can walk to from the square: a roof cut off from its stairs keeps no bot"""
    p=list(range(len(B['points'])))
    def r(a):
        while p[a]!=a: p[a]=p[p[a]];a=p[a]
        return a
    for a,b in B['liens']: p[r(a)]=r(b)
    c={};[c.setdefault(r(i),[]).append(i) for i in range(len(p))];g=sorted(max(c.values(),key=len));n={i:k for k,i in enumerate(g)};print('points de bots gardes',len(g),'sur',len(p));B['points']=[B['points'][i] for i in g];B['liens']=[[n[a],n[b]] for a,b in B['liens'] if a in n and b in n]
grand(B);PO_,NB_=LB.poses(H,ZL);co=LB.contour(G);BATS=PO_[:NB_]
sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(nd.map_coordinates(dh,[[LB.R_-y],[x+LB.R_]],order=1)[0])
def dans(x,y): return bool(LB.dedans(co,*map(np.array,PB.L(x,y))))
KITS_=[k for k in('ml_kit','ml_kit_meubles') if os.path.exists(D+'pret/'+k+'.json')];MIENS={n for k in KITS_ for n in json.load(open(D+'pret/'+k+'.json'))['assets']}|{q[0] for q in BATS};GARDES=('arbre','sapin','pin','buisson','rocher','souche');ote=0;SG=PB.segs()
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        if n in MIENS: ote+=1;continue
        if abs(q[0]-PB.O[0])<110 and abs(q[1]-PB.O[1])<110:
            u,v=map(np.array,PB.L(q[0],q[1]))
            if bool(PB.coeur(G,u,v)) or n.startswith('auto2_') and math.hypot(float(u),float(v))<100: ote+=1;continue      # tout ce qui etait dans le parc s'en va
            if dans(q[0],q[1]) and not n.startswith(GARDES) and n.startswith(('tf_','auto2_','caisse','tonneau','palette','barriere','bf_')): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
C['coffres']=[q for q in C['coffres'] if q[4]!=NOM and not dans(q[0],q[1])];C['bat']=[b for b in C['bat'] if b['n'] not in MIENS];C['panneaux']=[q for q in C['panneaux'] if not dans(q[1],q[2])]
f=lambda u,v,z,a:[*(round(k,3) for k in PB.W(u,v)),round(z+ZL,3),round((PB.TOUR+a)%360,2)]
for n,x,y,z,a in BATS: q=[round(x,3),round(y,3),round(z,3),round(a,2)];C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q+[1,0])   # la taille (1) est obligatoire : sans elle les portes naissent sans position
for n,x,y,z,a in PO_[NB_:]: C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(z,3),round(a,2)])
for n,u,v,a,ta in LB.ARB: x,y=PB.W(u,v);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(sol(x,y)-.06,3),a,ta,0])
G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];G['shops']=[s if not dans(s[0],s[1]) else [s[0],s[1],round(sol(s[0],s[1]),3),*s[3:]] for s in G['shops']]
# bots : mes points a la place des anciens, cousus aux voisins
bo=G['bots'];MESP=[PB.W(q[0],q[1]) for q in B['points']];dc=lambda x,y:bool(PB.coeur(G,*map(np.array,PB.L(x,y))));g=[i for i,q in enumerate(bo['points']) if abs(q[0]-PB.O[0])>110 or abs(q[1]-PB.O[1])>110 or not dc(q[0],q[1]) and not any(math.hypot(q[0]-x,q[1]-y)<2 for x,y in MESP)];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-PB.O[0])<110 and abs(q[1]-PB.O[1])<110];ra=0
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
def barre(X,Y):
    u,v=PB.L(X,Y)
    return min(float(PB.dpoly(u,v,PB.contour_b(b)).min()) for b in PB.BAT)<.4 or min(float(PB.dseg(u,v,a,b).min()) for a,b in SG)<.7
for k,q in enumerate(pts):
    o=sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8);n_=0
    for h_,i in o[:14]:
        if h_>=16 or n_>=2: break
        s=np.linspace(0,1,max(4,int(h_/.6)));X,Y=q[0]+(P2[i][0]-q[0])*s,q[1]+(P2[i][1]-q[1])*s;Zl=q[2]+(P2[i][2]-q[2])*s;gz=nd.map_coordinates(H,[LB.R_-Y,X+LB.R_],order=1)
        if abs(gz-Zl).max()>.7 or barre(X,Y): continue        # ni creux ni bosse, rien en travers, pas depuis un etage
        LL.append([i,n0+k]);ra+=1;n_+=1
bo['points']=P2+pts;bo['liens']=LL+[[a+n0,b+n0] for a,b in B['liens']];G['departs']=[q for q in G['departs'] if not dans(q[0],q[1])];G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dans(q[1],q[2]) or float(LB.droutes(G,np.array(q[1]),np.array(q[2])))<3.4]
# modeles et images : les miens, plus les images des autres lieux dont ils se servent
SRC=[D+'pret/']+[D+'../'+d+'/pret/' for d in('fort','vertige','beton','temoin')];IM=set()
for n in sorted(os.listdir(D+'pret/')):
    if n.startswith(('ml_','entrepot_ml')): shutil.copyfile(D+'pret/'+n,PR+n)
    if n.endswith('.json') and n.startswith(('ml_kit','entrepot_ml')): IM|={i for m in json.load(open(D+'pret/'+n))['mats'].values() for k,i in m.items() if isinstance(i,str) and i.endswith('.webp')}
for i in sorted(IM):
    if not os.path.exists(PR+i):
        s=next((d+i for d in SRC if os.path.exists(d+i)),None);s and shutil.copyfile(s,PR+i);s or print('IMAGE introuvable',i)
PQ.update({n:[k] for k in KITS_ for n in json.load(open(D+'pret/'+k+'.json'))['assets']});PQ.update({q[0]:[q[0]] for q in BATS})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'../temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
fm=PR+'ml_loin_marque.json'
if os.path.exists(fm) and all(n in LJ for n in json.load(open(fm))['objets']) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(q[0],None) for q in BATS]
fin=len(BL)
for n in [q[0] for q in BATS]:
    j=json.load(open(D+'pret/'+n+'.json'));b=open(D+'pret/'+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=next((d+str(j['mats'].get(p['m'],{}).get('couleur')) for d in SRC if os.path.exists(d+str(j['mats'].get(p['m'],{}).get('couleur')))),None);c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if im else np.ones(3)*.4,(p['n'],1))
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=[q[0] for q in BATS]),open(PR+'ml_loin_marque.json','w'))
# mini-carte
mi=[PR+'m2_mini.webp']+([DA+'m2_plan.webp'] if DA else [])
for m in mi:
    im=Image.open(m).convert('RGB');k=im.width/2560;d=ImageDraw.Draw(im);p=lambda u,v:((PB.W(u,v)[0]+1280)*k,(1280-PB.W(u,v)[1])*k)
    d.polygon([p(*q) for q in PB.ENCEINTE],fill=(158,176,120));[d.line([p(*q) for q in P],fill=(226,214,186),width=max(1,round(2*w_*k))) for P,w_ in PB.CHEMINS];d.polygon([p(*q) for q in PB.BASSIN],fill=(126,172,196));[d.line([p(*a),p(*b)],fill=(84,120,70),width=1) for a,b in PB.HAIES];[d.line([p(*a),p(*b)],fill=(150,138,118),width=1) for a,b in PB.MURS+PB.seg_enceinte()]
    for n,q in PB.BAT.items(): d.polygon([p(*z) for z in PB.contour_b(n)],fill={'manoir':(112,138,166),'remise':(206,130,96)}.get(n,(176,186,196)),outline=(80,84,92))
    im.save(m,quality=88)
if DA:       # plus aucun coffre pose ici : final/butin_lieux.py les place a partir des points de bots
    ml=json.load(open(DA+'m2_lieux.json'));ml['coffres']={k:v for k,v in ml['coffres'].items() if not k.startswith('entrepot_ml_')};json.dump(ml,open(DA+'m2_lieux.json','w'),separators=(',',':'))
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
print(NOM,'pose, z local 0 = %.2f : %d batiments, %d objets, %d arbres, %d points de bots, %d raccords ; ote %d objets'%(ZL,len(BATS),len(PO_)-NB_,len(LB.ARB),len(pts),ra,ote))
