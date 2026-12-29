"""pose.py <dossier pret> [dossier data] : met PORT-ROUILLE a sa place sur les donnees du moment. Se relance sans rien doubler.
 1. ote les caisses, coffres et bots provisoires du lieu ; 2. terrain et matieres du sol ; 3. batiments, objets, cloture, passerelle, portes, coffres, bots ; 4. formes de loin, mini-carte.
 Fichiers changes : m2_carte, m2_jeu, m2_sol, m2_paquets, m2_loin (+ .bin.gz), m2_mini.webp (et data/m2_plan.webp). Modeles et images copies a cote. Demande donnees/bots_pr.json (fait par verifie_bf.py)."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import lieu_pr as LB,plan_pr as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;NOM='PORT-ROUILLE';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_pr.npz';b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
DEJA=False
if os.path.exists(AV):          # deja pose ici : on repart du terrain d'avant
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();ZL=LB.refait(H,S,G);LB.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
# le sol dur en modele (voir vertige/SOL.md)
import rues_pr as RV
FO=LB.FO;zq=lambda x,y:RV.lit(h1,x,y)+.012;FM=RV.nappe('chaussee rue','sol_asphalte',FO['cour'],zq,None,FO['doux'])+RV.nappe('dalle paves','sol_trottoir',FO['quai'],zq,None,FO['doux'])+RV.nappe('dalle paves_place','sol_paves_place',FO['pave'],zq,None,FO['doux']);RV.ecrire(PR,NOM,FM)
B=json.load(open(D+'donnees/bots_pr.json'));aj=json.load(open(D+'donnees/ajouts_pr.json')) if os.path.exists(D+'donnees/ajouts_pr.json') else [];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/final');import range_lieux;B,aj=range_lieux.fais('port',B,aj,PB);import filtre_pr;B,aj=filtre_pr.fais(B,aj,LB.ZB);co=LB.contour(G)
sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(nd.map_coordinates(dh,[[LB.R_-y],[x+LB.R_]],order=1)[0])
def dans(x,y): return bool(LB.zone(G,*PB.L(x,y)))
MIENS=set(json.load(open(D+'pret/pr_kit.json'))['assets'])|{q[0] for q in LB.BATS};GARDES=('arbre','sapin','pin','buisson','rocher','souche');NOMS={q[0] for q in LB.BATS};ob=[q[1:3] for q in B['garde']+B['cloture']+aj];ote=0
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        if n in NOMS: ote+=1;continue
        if abs(q[0]-PB.O[0])<190 and abs(q[1]-PB.O[1])<190:
            u,v=PB.L(q[0],q[1])
            if dans(q[0],q[1]):
                g=n.startswith(GARDES);vieux=n in MIENS or not g and n.startswith(('tf_','auto2_','caisse','tonneau','palette','barriere','bf_'))
                if vieux or g and ((min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(b))) for b in PB.BAT)<4. or v<-20) or min(math.hypot(u-a,v-b) for a,b in ob)<2.4): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
C['coffres']=[q for q in C['coffres'] if q[4]!=NOM and not dans(q[0],q[1])];C['bat']=[b for b in C['bat'] if b['n'] not in MIENS];C['panneaux']=[q for q in C['panneaux'] if not dans(q[1],q[2])]
f=lambda u,v,z,a:[*(round(k,3) for k in PB.W(u,v)),round(z+ZL,3),round((PB.TOUR+a)%360,2)]
def au_sol(u,v,n):
    """at the lowest of its corners, so that nothing floats"""
    x,y=PB.W(u,v);return round(min(sol(x+a,y+b) for a in(-.7,0,.7) for b in(-.7,0,.7)) if not n.startswith(('bf_buse','tf_cont')) else sol(x,y)-.06,3)
# jamais deux objets pareils cote a cote : le voisin prend l'autre modele de la paire (memes cotes)
_p2={'pr_filets':'pr_filets2','pr_casiers':'pr_casiers2','pr_caisses':'pr_caisses2','pr_bateau':'pr_bateau2','pr_tracteur':'pr_tracteur2','pr_remorque':'pr_remorque2','pr_mur':'pr_mur2','pr_mur12':'pr_mur12b','pr_etal':'pr_etal2','pr_cabane':'pr_cabane2'};_p2.update({b:a for a,b in list(_p2.items())});_vu=[];chg=0
for L_ in(B['garde'],aj):
    for q in L_:
        if q[0] in _p2:
            if any(n==q[0] and math.hypot(x-q[1],y-q[2])<13 for n,x,y in _vu) and not any(n==_p2[q[0]] and math.hypot(x-q[1],y-q[2])<9 for n,x,y in _vu): q[0]=_p2[q[0]];chg+=1
            _vu.append((q[0],q[1],q[2]))
_c=[q for L_ in(B['garde'],aj) for q in L_ if q[0].startswith('pr_cabane')]
for i,q in enumerate(sorted(_c,key=lambda q:q[1])): q[0]=('pr_cabane','pr_cabane2','pr_cabane3')[i%3]
print('modeles echanges pour ne pas se repeter',chg)
for n,u,v,z,a in LB.BATS: q=f(u,v,z,a);C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q)
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    q=f(u,v,0 if z is None else z,a);
    if z is None: q[2]=au_sol(u,v,n)
    if not n.startswith(('bf_','tf_','pr_')): old=next((o for o in C['inst'].get(n,[]) if len(o)>4),None);q=q+list(old[4:]) if old else q
    C['inst'].setdefault(n,[]).append(q)
for n,u,v,a in LB.ARB: x,y=PB.W(u,v);old=next((o for o in C['inst'].get(n,[]) if len(o)>4),[0]*4);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(sol(x,y)-.05,3),a]+list(old[4:]))
for u,v,z,a in B['coffres']: C['coffres'].append(f(u,v,z,a)+[NOM])
G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];G['shops']=[s if not dans(s[0],s[1]) else [s[0],s[1],round(sol(s[0],s[1]),3),*s[3:]] for s in G['shops']]
# bots : mes points a la place des anciens, cousus aux voisins
_g=list(range(len(B['points'])))       # les petits groupes de points que rien ne relie au reste s'en vont (toit de la criee, haut de la grue) : un bot y resterait
def _f(i):
    while _g[i]!=i: _g[i]=_g[_g[i]];i=_g[i]
    return i
for a,b in B['liens']: _g[_f(a)]=_f(b)
_n={};[_n.__setitem__(_f(i),_n.get(_f(i),0)+1) for i in range(len(_g))];_k=[i for i in range(len(_g)) if _n[_f(i)]>=40];_r={i:k for k,i in enumerate(_k)};B['points']=[B['points'][i] for i in _k];B['liens']=[[_r[a],_r[b]] for a,b in B['liens'] if a in _r and b in _r]
bo=G['bots'];MESP=[PB.W(q[0],q[1]) for q in B['points']];dc=lambda x,y:dans(x,y) or min(float(PB.dpoly(*map(np.array,PB.L(x,y)),PB.contour_b(b))) for b in PB.BAT)<3.;g=[i for i,q in enumerate(bo['points']) if abs(q[0]-PB.O[0])>195 or abs(q[1]-PB.O[1])>195 or not dc(q[0],q[1]) and not any(math.hypot(q[0]-x,q[1]-y)<3 for x,y in MESP)];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-PB.O[0])<190 and abs(q[1]-PB.O[1])<190];ra=0
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
for k,q in enumerate(pts):
    o=sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8)[:2]
    for h_,i in o:
        if h_<16: LL.append([i,n0+k]);ra+=1
bo['points']=P2+pts;bo['liens']=LL+[[a+n0,b+n0] for a,b in B['liens']];G['departs']=[q for q in G['departs'] if not dans(q[0],q[1])];G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dans(q[1],q[2]) or float(LB.droutes(G,np.array(q[1]),np.array(q[2])))<3.4]
# aucun lien de bot ne traverse un objet : les raccords et les anciens liens de la route passaient dans les murs et les camions poses
import shapely as sh
_T={}
for k_ in(D+'pret/pr_kit.json',D+'../temoin/pret/tf_kit.json',D+'../beton/pret/bf_kit.json'): _T.update({n:a['taille'] for n,a in json.load(open(k_))['assets'].items()})
_R=[]
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    if n not in _T or z is not None and not n.startswith('tf_conteneur') or n.endswith(('_ouvert','_traversant')) or n.startswith(('pr_cabane','tf_escalier','tf_palette')): continue
    q=_T[n];zb=(LB._HL(u,v) if z is None else z)
    if q[5]<.45 or zb>LB._HL(u,v)+1.2: continue
    _R.append(sh.polygons([PB.W(*p) for p in PB.tourne([(q[0]-.3,q[1]-.3),(q[3]+.3,q[1]-.3),(q[3]+.3,q[4]+.3),(q[0]-.3,q[4]+.3)],u,v,a)]))
_P=np.array([q[:3] for q in bo['points']],float);_L=np.array(bo['liens']);_pr=(np.hypot(_P[_L[:,0],0]-PB.O[0],_P[_L[:,0],1]-PB.O[1])<175);_s=sh.linestrings(np.stack([_P[_L[:,0],:2],_P[_L[:,1],:2]],1));_bas=np.abs(_P[_L].mean(1)[:,2]-np.array([sol(*q[:2]) for q in _P[_L].mean(1)]))<1.1
_tr=sh.STRtree(_R);_c=np.zeros(len(_L),bool);_h=_tr.query(_s,predicate='intersects');_c[_h[0]]=True;_c&=_pr&_bas;_mi=(_L[:,0]>=n0)&(_L[:,1]>=n0)       # mes liens ont ete verifies en 3D : ceux qui frolent un objet ne s'en vont que si un autre chemin relie les memes points
_g=list(range(len(_P)));_l2=[]
for l,c in zip(_L.tolist(),_c):
    if not c: _g[_f(l[0])]=_f(l[1]);_l2.append(l)
_re=0
for l,c,m in zip(_L.tolist(),_c,_mi):
    if c and m and _f(l[0])!=_f(l[1]): _g[_f(l[0])]=_f(l[1]);_l2.append(l);_re+=1
bo['liens']=_l2;_n={}
for i_ in range(len(_g)): _n[_f(i_)]=_n.get(_f(i_),0)+1
_m=max(_n,key=_n.get);print('liens de bots contre un objet : %d, gardes faute d autre chemin : %d ; mes points relies au grand reseau : %d sur %d'%(int(_c.sum()),_re,sum(_f(i_)==_m for i_ in range(n0,len(_P))),len(_P)-n0))
# modeles, images, formes de loin
BES=set()
for f in[D+'pret/pr_kit.json']+[D+'pret/'+q[0]+'.json' for q in LB.BATS]: BES|=set(re.findall(r'"([\w]+\.webp)"',open(f).read()))
for d in(D+'pret/',D+'../vertige/pret/',D+'../beton/pret/',D+'../temoin/pret/'):
    for n in os.listdir(d):
        if n.endswith(('.json','.bin','.webp')) and (d==D+'pret/' and n.startswith(('pr_','entrepot_pr')) or 'vertige' in d and n in BES or 'vertige' not in d and d!=D+'pret/' and n.startswith(('bf_','tf_')) and 'essai' not in n and not os.path.exists(PR+n)): shutil.copyfile(d+n,PR+n)
[shutil.copyfile(D+'../batir/pret/'+n,PR+n) for n in sorted(BES) if n.startswith('im_') and os.path.exists(D+'../batir/pret/'+n)]      # images du kit de facades
PQ.update({n:['pr_kit'] for n in json.load(open(D+'pret/pr_kit.json'))['assets']});PQ.update({n:['bf_kit'] for n in json.load(open(D+'../beton/pret/bf_kit.json'))['assets']});PQ.update({n:['tf_kit'] for n in json.load(open(D+'../temoin/pret/tf_kit.json'))['assets']});PQ.update({q[0]:[q[0]] for q in LB.BATS})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'../temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
fm=PR+'pr_loin_marque.json'
if os.path.exists(fm) and all(n in LJ for n in json.load(open(fm))['objets']) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(q[0],None) for q in LB.BATS]
fin=len(BL)
for n in [q[0] for q in LB.BATS]:
    j=json.load(open(D+'pret/'+n+'.json'));b=open(D+'pret/'+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=next((d+str(j['mats'].get(p['m'],{}).get('couleur')) for d in(D+'pret/',D+'../vertige/pret/',D+'../beton/pret/',D+'../temoin/pret/',PR) if os.path.exists(d+str(j['mats'].get(p['m'],{}).get('couleur')))),None);c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if im else np.ones(3)*.4,(p['n'],1))
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=[q[0] for q in LB.BATS]),open(PR+'pr_loin_marque.json','w'))
# mini-carte
mi=[PR+'m2_mini.webp']+([DA+'m2_plan.webp'] if DA else [])
for m in mi:
    im=Image.open(m).convert('RGB');k=im.width/2560;d=ImageDraw.Draw(im);p=lambda u,v:((PB.W(u,v)[0]+1280)*k,(1280-PB.W(u,v)[1])*k)
    d.polygon([p(*q) for q in((-131,-89),(131,-89),(131,-62),(120,-40),(-128,-40),(-131,-62))],fill=(196,192,182))
    for q in B['garde']:
        if q[0].startswith('tf_conteneur') and (q[3] or 0)<4: d.polygon([p(*z) for z in PB.tourne(PB.rc(-3,3,-1.2,1.2),q[1],q[2],q[4])],fill=dict(bleu=(84,124,160),orange=(206,120,60),vert=(96,136,104),creme=(210,200,176))[q[0].split('_')[2]])
    for n,q in PB.BAT.items(): d.polygon([p(*z) for z in PB.contour_b(n)],fill=dict(cargo=(70,146,148),cale=(120,124,122),jetee=(160,122,80),criee=(224,140,116),hangar=(150,156,150)).get(n,(236,206,160)),outline=(96,92,86))
    im.save(m,quality=88)
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
print(NOM,'pose, z local 0 = %.2f : %d batiments, %d objets a la main, %d de cloture, %d ajoutes, %d coffres, %d points de bots, %d raccords ; ote %d objets'%(ZL,len(LB.BATS),len(B['garde']),len(B['cloture']),len(aj),len(B['coffres']),len(pts),ra,ote))

# fichiers.json : chaque image de pret/ qui manque a la liste y entre (les modeles y viennent par donnees3.py, comme pour les autres lieux) ; 3e argument, ou celui du dossier data
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    Lf=json.load(open(fj));la={q[0] for q in Lf};aj_=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and (n.startswith('pr_') or n in BES)];Lf+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in aj_];json.dump(Lf,open(fj,'w'),ensure_ascii=False);print(os.path.basename(fj),'+',len(aj_),'images')
