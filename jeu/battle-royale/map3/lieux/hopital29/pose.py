"""pose.py <dossier pret> [dossier data] : met VERTIGE a sa place sur les donnees du moment. Se relance sans rien doubler.
 1. ote les caisses, coffres et bots provisoires du lieu ; 2. terrain et matieres du sol ; 3. batiments, objets, cloture, passerelle, portes, coffres, bots ; 4. formes de loin, mini-carte.
 Fichiers changes : m2_carte, m2_jeu, m2_sol, m2_paquets, m2_loin (+ .bin.gz), m2_mini.webp (et data/m2_plan.webp). Modeles et images copies a cote. Demande donnees/bots_sf.json (fait par verifie_bf.py)."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import lieu_sf as LB,plan_sf as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;NOM='SANG-FROID';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_sf.npz';b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
DEJA=False
if os.path.exists(AV):          # deja pose ici : on repart du terrain d'avant
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();ZL=LB.refait(H,S,G);LB.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
# rues, trottoirs, place et bordures en modele : le programme ne peint le sol (plans 9 et 5) qu'au dela de 120 m (voir SOL.md)
import rues_vt as RV,shapely as sh
FO=LB.FO;hq=lambda x,y:RV.lit(h1,x,y);nb=lambda x,y:RV.lit(LB.NIV['base'],x,y);zt=lambda x,y:np.maximum(nb(x,y),hq(x,y))+.012;zr=lambda x,y:np.maximum(nb(x,y)-RV.lit(LB.NIV['creux'],x,y),hq(x,y))+.012;FM=LB.US.faces(FO,FO['axes'],h1,LB.NIV['base'],LB.NIV['creux'])
PB_=PB.W(-34.8,-80.7);VA,VC=-172.,101.     # le pylone du bord du lieu et ses deux portees de cables s'en vont ; ses voisins deviennent des pylones d'arret
def oublie(n,x,y):
    u,v=PB.L(x,y);return (np.hypot(x-PB_[0],y-PB_[1])<8.) if n!='cable' else (abs(u-(-34.8+(v+80.7)*.355))<16)&(v>VA+1)&(v<VC-1)
RV.ecrire(PR,NOM,FM,oublie);RE=js('m2_reseau.json');n_=len(RE['solides']);RE['solides']=[q for q in RE['solides'] if math.hypot(q[0]-PB_[0],-q[1]-PB_[1])>7];w('m2_reseau.json',RE);print('solides du pylone otes',n_-len(RE['solides']))
B=json.load(open(D+'donnees/bots_sf.json'));
def grand(B):
    """only the points one can walk to from the square: a roof cut off from its stairs keeps no bot"""
    p=list(range(len(B['points'])))
    def r(a):
        while p[a]!=a: p[a]=p[p[a]];a=p[a]
        return a
    for a,b in B['liens']: p[r(a)]=r(b)
    c={};[c.setdefault(r(i),[]).append(i) for i in range(len(p))];g=sorted(max(c.values(),key=len));n={i:k for k,i in enumerate(g)};print('points de bots gardes',len(g),'sur',len(p));B['points']=[B['points'][i] for i in g];B['liens']=[[n[a],n[b]] for a,b in B['liens'] if a in n and b in n]
grand(B);aj=json.load(open(D+'donnees/ajouts_sf.json')) if os.path.exists(D+'donnees/ajouts_sf.json') else [];co=LB.contour(G)
sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(nd.map_coordinates(dh,[[LB.R_-y],[x+LB.R_]],order=1)[0])
def dans(x,y): return bool(LB.dedans(co,*map(np.array,PB.L(x,y))))
MIENS=set(json.load(open(D+'pret/sf_kit.json'))['assets'])|set(json.load(open(D+'pret/sf_meubles.json'))['assets'])|set(json.load(open(D+'../vertige/pret/vt_kit.json'))['assets'])|{q[0] for q in LB.BATS};GARDES=('arbre','sapin','pin','buisson','rocher','souche');NOMS={q[0] for q in LB.BATS};ob=[q[1:3] for q in B['garde']+B['cloture']+aj];ote=0
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        if n in NOMS or n.startswith('sf_m_'): ote+=1;continue
        if abs(q[0]-PB.O[0])<165 and abs(q[1]-PB.O[1])<165:
            u,v=PB.L(q[0],q[1])
            if n.startswith('sf_'): ote+=1;continue
            if dans(q[0],q[1]):
                g=n.startswith(GARDES);vieux=n in MIENS or n.startswith('sf_') or not g and (n=='fourgon' or n.startswith(('tf_','auto2_','caisse','tonneau','palette','barriere','bf_','vt_','sf_')))
                if vieux or g and ((min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(b))) for b in PB.BAT)<4. or float(PB.drue(np.array(u),np.array(v)))<1.2 or bool(LB.dedans(PB.PLACE,np.array(u),np.array(v))) or bool(PB.coeur(G,np.array(u),np.array(v)))) or min(math.hypot(u-a,v-b) for a,b in ob)<2.4): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
C['coffres']=[q for q in C['coffres'] if q[4]!=NOM and not dans(q[0],q[1])];C['bat']=[b for b in C['bat'] if b['n'] not in MIENS];C['panneaux']=[q for q in C['panneaux'] if not dans(q[1],q[2])]
f=lambda u,v,z,a:[*(round(k,3) for k in PB.W(u,v)),round(z+ZL,3),round((PB.TOUR+a)%360,2)]
def au_sol(u,v,n,a=None):
    """at the lowest of its corners, so that nothing floats"""
    x,y=PB.W(u,v);hx=PB.HAUTS.get(n,(0,0))[0]      # HAUTS_ : haies et murs longs, au plus bas sous toute la longueur
    if n.startswith("sf_clos"): return round(sol(x,y),3)      # le mur bas : a mi-hauteur de sa travee, son pied descend de 1,3 m
    if a is not None and hx>1.2: k_=math.radians(PB.TOUR+a);return round(min(sol(x+t_*math.cos(k_),y+t_*math.sin(k_)) for t_ in np.linspace(-hx,hx,9)),3)
    return round(min(sol(x+a,y+b) for a in(-.7,0,.7) for b in(-.7,0,.7)) if not n.startswith(('bf_buse','tf_cont')) else sol(x,y)-.06,3)
for n,u,v,z,a in LB.BATS: q=f(u,v,z,a);C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q+[1,0])   # la taille (1) est obligatoire : sans elle les portes du batiment naissent sans position (NaN)
# les vrais meubles, objets repetes poses dans le repere de leur batiment (leurs boites sont dans le batiment)
MP=json.load(open(D+'donnees/meubles_pose.json'));nm=0
for n,u,v,z,a in LB.BATS:
    for o,x,y,h,t_,e_ in MP.get(n,[]): q=f(*PB.tourne([(x,y)],u,v,a)[0],z+h,a+t_);C['inst'].setdefault('sf_m_'+o,[]).append(q+[e_,0]);nm+=1
print('meubles poses',nm)
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    q=f(u,v,0 if z is None else z,a);
    if z is None: q[2]=au_sol(u,v,n,a)
    if not n.startswith(('bf_','tf_','vt_','sf_')): old=next((o for o in C['inst'].get(n,[]) if len(o)>4),None);q=q+list(old[4:]) if old else q
    C['inst'].setdefault(n,[]).append(q)
for n,u,v,a in LB.ARB: x,y=PB.W(u,v);old=next((o for o in C['inst'].get(n,[]) if len(o)>4),[0]*4);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(sol(x,y)-.05,3),a]+list(old[4:]))
for n,u,v,a,ta in LB.BUI: x,y=PB.W(u,v);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(sol(x,y)-.05,3),a,ta,0])
for q in list(C['inst'].get('vt_bac',[])):       # de vrais buissons dans les bacs
    a=math.radians(q[3])
    if dans(q[0],q[1]): [C['inst'].setdefault(n,[]).append([round(q[0]+s*math.cos(a),3),round(q[1]+s*math.sin(a),3),round(q[2]+.56,3),round(q[3]*7+s*90)%360,t,0]) for n,s,t in(('buisson_0',-.45,.60),('buisson_1',.42,.66))]

G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];G['shops']=[s if not dans(s[0],s[1]) else [s[0],s[1],round(sol(s[0],s[1]),3),*s[3:]] for s in G['shops']]
# bots : mes points a la place des anciens, cousus aux voisins
bo=G['bots'];MESP=[PB.W(q[0],q[1]) for q in B['points']];dc=lambda x,y:bool(PB.coeur(G,*map(np.array,PB.L(x,y)))) or min(float(PB.dpoly(*map(np.array,PB.L(x,y)),PB.contour_b(b))) for b in PB.BAT)<3.;g=[i for i,q in enumerate(bo['points']) if abs(q[0]-PB.O[0])>170 or abs(q[1]-PB.O[1])>170 or not dc(q[0],q[1]) and not any(math.hypot(q[0]-x,q[1]-y)<3 for x,y in MESP)];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-PB.O[0])<165 and abs(q[1]-PB.O[1])<165];ra=0
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
ENC=LB.US.barrieres(json.load(open(D+'donnees/enceinte.json')))
def barre(X,Y):
    u,v=PB.L(X,Y)
    if any(sh.LineString(q).distance(sh.LineString([(u[0],v[0]),(u[-1],v[-1])]))<.6 for q in ENC): return True
    if min(float(PB.dpoly(u,v,PB.contour_b(b)).min()) for b in PB.BAT if b!='halle')<.4: return True
    for o in B['garde']+aj:
        if o[0] in PB.HAUTS and math.hypot(o[1]-u[0],o[2]-v[0])<26:
            a,b=PB.HAUTS[o[0]];t=math.radians(o[4]);x,y=(u-o[1])*math.cos(t)+(v-o[2])*math.sin(t),-(u-o[1])*math.sin(t)+(v-o[2])*math.cos(t)
            if ((abs(x)<a+.45)&(abs(y)<b+.45)).any(): return True
    return False
for k,q in enumerate(pts):
    o=sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8);n_=0
    for h_,i in o[:14]:
        if h_>=16 or n_>=2: break
        s=np.linspace(0,1,max(4,int(h_/.6)));X,Y=q[0]+(P2[i][0]-q[0])*s,q[1]+(P2[i][1]-q[1])*s;Zl=q[2]+(P2[i][2]-q[2])*s;gz=nd.map_coordinates(H,[LB.R_-Y,X+LB.R_],order=1)
        if abs(gz-Zl).max()>.7 or barre(X,Y): continue        # ni creux ni bosse, rien en travers, pas depuis un etage
        LL.append([i,n0+k]);ra+=1;n_+=1
bo['points']=P2+pts;bo['liens']=LL+[[a+n0,b+n0] for a,b in B['liens']];G['departs']=[q for q in G['departs'] if not dans(q[0],q[1])];G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dans(q[1],q[2]) or float(LB.droutes(G,np.array(q[1]),np.array(q[2])))<3.4]
# modeles, images, formes de loin
for d in(D+'pret/',D+'../vertige/pret/',D+'../fort/pret/',D+'../braise/pret/',D+'../beton/pret/',D+'../temoin/pret/'):
    for n in os.listdir(d):
        if n.endswith(('.json','.bin','.webp')) and (d==D+'pret/' and n.startswith(('sf_','entrepot_sf','im_')) or d!=D+'pret/' and n.startswith(('bf_','tf_','vt_','fs_pierre','fs_tuile','br_eau')) and 'essai' not in n and not os.path.exists(PR+n)): shutil.copyfile(d+n,PR+n)
PQ.update({n:['sf_kit'] for n in json.load(open(D+'pret/sf_kit.json'))['assets']});PQ.update({n:['sf_meubles'] for n in json.load(open(D+'pret/sf_meubles.json'))['assets']});PQ.update({n:['vt_kit'] for n in json.load(open(D+'../vertige/pret/vt_kit.json'))['assets']});PQ.update({n:['bf_kit'] for n in json.load(open(D+'../beton/pret/bf_kit.json'))['assets']});PQ.update({n:['tf_kit'] for n in json.load(open(D+'../temoin/pret/tf_kit.json'))['assets']});PQ.update({q[0]:[q[0]] for q in LB.BATS})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'../temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
fm=PR+'sf_loin_marque.json'
if os.path.exists(fm) and all(n in LJ for n in json.load(open(fm))['objets']) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(q[0],None) for q in LB.BATS]
fin=len(BL)
for n in [q[0] for q in LB.BATS]:
    j=json.load(open(D+'pret/'+n+'.json'));b=open(D+'pret/'+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=next((d+str(j['mats'].get(p['m'],{}).get('couleur')) for d in(D+'pret/',D+'../vertige/pret/',D+'../fort/pret/',D+'../braise/pret/',D+'../beton/pret/',D+'../temoin/pret/') if os.path.exists(d+str(j['mats'].get(p['m'],{}).get('couleur')))),None);c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if im else np.ones(3)*.4,(p['n'],1))
        if p['m'] in('ind_peint','ind_tole','ind_toile','ind_sf_enduit'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=[q[0] for q in LB.BATS]),open(PR+'sf_loin_marque.json','w'))
# mini-carte
mi=[PR+'m2_mini.webp']+([DA+'m2_plan.webp'] if DA else [])
for m in mi:
    im=Image.open(m).convert('RGB');k=im.width/2560;d=ImageDraw.Draw(im);p=lambda u,v:((PB.W(u,v)[0]+1280)*k,(1280-PB.W(u,v)[1])*k)
    [d.line([p(*q) for q in P],fill=(150,148,142),width=max(1,round(2*w_*k))) for P,w_ in PB.RUES];d.polygon([p(*q) for q in PB.PLACE],fill=(226,212,184))
    for n,q in PB.BAT.items(): d.polygon([p(*z) for z in PB.contour_b(n)],fill={'coeur':(232,240,234),'aile_a':(236,206,176),'aile_b':(186,220,200),'aile_c':(182,208,226),'urgences':(236,170,120),'parking':(170,176,186),'enfants':(240,206,110)}.get(n,(236,206,160)),outline=(96,92,86))
    im.save(m,quality=88)
if DA:       # plus aucun coffre pose ici : final/butin_lieux.py les place a partir des points de bots
    ml=json.load(open(DA+'m2_lieux.json'));ml['coffres']={k:v for k,v in ml['coffres'].items() if not k.startswith('entrepot_sf_')};json.dump(ml,open(DA+'m2_lieux.json','w'),separators=(',',':'))
eN=json.load(open(D+'donnees/enceinte.json'));eC=max(abs(a['N'][k][1]-b['N'][k][1]) for q,r in zip(eN,LB.enceinte(h1,ZL)) for a,b in zip(q['murs'],r['murs']) if a['N'] for k in range(len(a['N'])));print('enceinte : ecart avec le terrain %.3f m'%eC);assert eC<.12,'le terrain a change : refaire fais_sol.py puis bat_sf.py mur0 mur1 …'
[PQ.pop(n,None) for n in list(PQ) if n.startswith(('sf_clos','sf_portail'))];w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
print(NOM,'pose, z local 0 = %.2f : %d batiments, %d objets a la main, %d de cloture, %d ajoutes, %d coffres, %d points de bots, %d raccords ; ote %d objets'%(ZL,len(LB.BATS),len(B['garde']),len(B['cloture']),len(aj),len(B['coffres']),len(pts),ra,ote))
# fichiers.json : chaque image de l'hopital qui manque a la liste y entre ; les modeles y viennent par donnees3.py
ME={m.get(c) for f_ in ['sf_kit','sf_meubles','vt_kit','bf_kit','tf_kit']+[q[0] for q in LB.BATS] for m in json.load(open(PR+f_+'.json'))['mats'].values() for c in('couleur','relief','rugosite_metal')}
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    Lf=json.load(open(fj));la={q[0] for q in Lf};aj_=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and n in ME];Lf+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in aj_];json.dump(Lf,open(fj,'w'),ensure_ascii=False);print(os.path.basename(fj),'+',len(aj_),'images')
