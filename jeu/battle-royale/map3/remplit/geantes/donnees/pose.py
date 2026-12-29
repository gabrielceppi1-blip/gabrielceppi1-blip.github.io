"""pose.py <dossier pret> [dossier data] : met LES GÉANTES a sa place sur les donnees du moment. Se relance sans rien doubler.
 1. ote les caisses, coffres et bots provisoires du lieu ; 2. terrain et matieres du sol ; 3. batiments, objets, cloture, passerelle, portes, coffres, bots ; 4. formes de loin, mini-carte.
 Fichiers changes : m2_carte, m2_jeu, m2_sol, m2_paquets, m2_loin (+ .bin.gz), m2_mini.webp (et data/m2_plan.webp). Modeles et images copies a cote. Demande donnees/bots_gt.json (fait par verifie_gm.py <pret> pose)."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import lieu_gt as LB,plan_gt29 as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;NOM="LES GÉANTES";js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_gt.npz';b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
DEJA=False
if os.path.exists(AV):          # deja pose ici : on repart du terrain d'avant
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();ZL=LB.refait(H,S,G);LB.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
import shapely as sh
B=json.load(open(D+'donnees/bots_gt.json'));aj=json.load(open(D+'donnees/ajouts_gt.json')) if os.path.exists(D+'donnees/ajouts_gt.json') else [];co=LB.contour(G)
sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(nd.map_coordinates(dh,[[LB.R_-y],[x+LB.R_]],order=1)[0])
def dans(x,y): return bool(LB.dedans(co,*map(np.array,PB.L(x,y)))) or float(np.min(PB.dpoly(*map(np.array,PB.L(x,y)),PB.contour_b('ainee'))))<.6      # la halle entiere
MIENS={q[0] for q in LB.BATS};GARDES=('arbre','sapin','pin','buisson','rocher','souche');NOMS={q[0] for q in LB.BATS};ob=[q[1:3] for q in B['garde']+B['cloture']+aj+LB.ARB];ote=0
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        if n in NOMS: ote+=1;continue
        if abs(q[0]-PB.O[0])<165 and abs(q[1]-PB.O[1])<165:
            u,v=PB.L(q[0],q[1])
            if dans(q[0],q[1]):
                g=n.startswith(GARDES);vieux=n in MIENS or not g and n.startswith(('br_camion','ht_camion','tf_','auto2_','caisse','tonneau','palette','barriere','bf_','vt_','gm_','vd_','pr_','gt_','cm_','ml_','sf_','cf_','tv_','break_','fourgon'))
                if vieux or g and ((min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(b))) for b in PB.BAT)<4. or float(LB.PAV.distance(sh.Point(u,v)))<2. or PB.clos(u,v)) or min(math.hypot(u-a,v-b) for a,b in ob)<2.4): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
C['coffres']=[q for q in C['coffres'] if q[4]!=NOM and not dans(q[0],q[1])];C['bat']=[b for b in C['bat'] if b['n'] not in MIENS];C['panneaux']=[q for q in C['panneaux'] if not dans(q[1],q[2])]
f=lambda u,v,z,a:[*(round(k,3) for k in PB.W(u,v)),round(z+ZL,3),round((PB.TOUR+a)%360,2)]
def au_sol(u,v,n,a=0.):
    """at the lowest place under its own footprint, so that nothing floats"""
    hx,hy=PB.HAUTS.get(n,(.6,.6));hy=0. if hy<.7 and hx>1.5 else hy*.85;c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a));P_=[PB.W(u+x*c_-y*s_,v+x*s_+y*c_) for x in np.linspace(-hx*.9,hx*.9,5) for y in((-hy,0,hy) if hy else (0,))];return round(min(sol(*p) for p in P_),3)
for n,u,v,z,a in LB.BATS: q=f(u,v,z,a);n[12:] not in PB.BAT or C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q+[1,0])   # la taille (1) est obligatoire : sans elle les portes du batiment naissent sans position (NaN)
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    q=f(u,v,0 if z is None else z,a);
    if z is None: q[2]=au_sol(u,v,n,a)
    if not n.startswith(('bf_','tf_','vt_','gm_','vd_','gt_','cm_','ml_','sf_','cf_','tv_','break_','fourgon')): old=next((o for o in C['inst'].get(n,[]) if len(o)>4),None);q=q+list(old[4:]) if old else q
    C['inst'].setdefault(n,[]).append(q)
for n,u,v,a in LB.ARB: x,y=PB.W(u,v);old=next((o for o in C['inst'].get(n,[]) if len(o)>4),[0]*4);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(sol(x,y)-.05,3),a]+list(old[4:]))
for n,u,v,a,ta in LB.BUI: x,y=PB.W(u,v);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(sol(x,y)-.05,3),a,ta,0])
# 29 dec. : par tour, 2 coffres sur le toit, 2 dans l'appartement ou le bureau du haut, 1 a mi-hauteur, 1 en bas (repris par final/coffres_fixes.py)
for n_,v_ in json.load(open(D+'donnees/coffres_gt.json')).items():
    m_=C['inst'][n_][0];co_,si_=math.cos(math.radians(m_[3])),math.sin(math.radians(m_[3]));L_=sorted([tuple(k/100 for k in v_[i:i+3])+(v_[i+3],) for i in range(1,len(v_),4)],key=lambda q:-q[2]);zt=L_[0][2];nv=lambda a_,b_:[q for q in L_ if a_<=q[2]<=b_];loin=lambda L:[L[0]]+[q for q in L[1:] if math.hypot(q[0]-L[0][0],q[1]-L[0][1])>4][:1] if L else []
    for u,v,z,a in loin(nv(zt-.6,zt+1))+loin(nv(zt-6,zt-.7))+nv(15,zt-12)[:1]+nv(-3,3)[:1]: C['coffres'].append([round(m_[0]+u*co_-v*si_,3),round(m_[1]+u*si_+v*co_,3),round(m_[2]+z,3),round((m_[3]+90*a)%360),NOM])
G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];SX,SY=PB.W(*LB.SHOP[:2]);G['shops']=[s if not dans(s[0],s[1]) else [round(SX,2),round(SY,2),round(sol(SX,SY),3),round((PB.TOUR+LB.SHOP[3])%360)] for s in G['shops']]
# bots : mes points a la place des anciens, cousus aux voisins
bo=G['bots'];MESP=[PB.W(q[0],q[1]) for q in B['points']];dc=lambda x,y:bool(PB.coeur(G,*map(np.array,PB.L(x,y)))) or min(float(PB.dpoly(*map(np.array,PB.L(x,y)),PB.contour_b(b))) for b in PB.BAT)<3.;g=[i for i,q in enumerate(bo['points']) if abs(q[0]-PB.O[0])>170 or abs(q[1]-PB.O[1])>170 or not dc(q[0],q[1]) and not any(math.hypot(q[0]-x,q[1]-y)<3 for x,y in MESP)];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-PB.O[0])<165 and abs(q[1]-PB.O[1])<165];ra=0
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
def barre(X,Y):
    u,v=PB.L(X,Y)
    if min(float(PB.dpoly(u,v,PB.contour_b(b)).min()) for b in PB.BAT if b!='pompes')<.4: return True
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
KT=PB.KITS_;UT={q[0] for q in LB.I};SRC=[D+'pret/']+[D+'../../%s/pret/'%k for k in('ferme','place_cm','fete','manoir','hopital','transport','batir','vertige','beton','temoin','gare','fort','aerodrome')];trouve=lambda n:next((d+n for d in SRC if os.path.exists(d+n)),None)
FI=[*KT,*[q[0] for q in LB.BATS]];IM=set()
for k in FI:
    mt=json.load(open(trouve(k+'.json')))['mats'];IM|={v for m in mt.values() for v in(m.get('couleur'),m.get('relief'),m.get('rugosite_metal')) if v}
    for x in('.json','.bin'):
        if k.startswith(('gt_','entrepot_gt_')) or not os.path.exists(PR+k+x): shutil.copyfile(trouve(k+x),PR+k+x)
MQ=[n for n in sorted(IM) if not os.path.exists(PR+n) and not trouve(n)];[shutil.copyfile(trouve(n),PR+n) for n in sorted(IM) if trouve(n) and (n.startswith('gt_') or not os.path.exists(PR+n))];print('images',len(IM),'introuvables',MQ[:8])
for k in('ml_kit_meubles','cm_kit'): PQ.update({n:[k] for n in json.load(open(PR+k+'.json'))['assets']})
[PQ.setdefault(n,['tv_kit']) for n in UT if PB.BOX.get(n,(0,0,''))[2]=='tv_kit'];PQ.update({q[0]:[q[0]] for q in LB.BATS})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'../../temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
NOMU=list(dict.fromkeys(q[0] for q in LB.BATS));fm=PR+'gt_loin_marque.json'
if os.path.exists(fm) and all(n in LJ for n in json.load(open(fm))['objets']) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(q,None) for q in NOMU]
fin=len(BL)
for n in NOMU:
    j=json.load(open(D+'pret/'+n+'.json'));b=open(D+'pret/'+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=next((d+str(j['mats'].get(p['m'],{}).get('couleur')) for d in(D+'pret/',D+'../../vertige/pret/',D+'../../beton/pret/',D+'../../temoin/pret/',D+'../../gare/pret/',D+'../../batir/pret/') if os.path.exists(d+str(j['mats'].get(p['m'],{}).get('couleur')))),None);c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if im else np.ones(3)*.4,(p['n'],1))
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=NOMU),open(PR+'gt_loin_marque.json','w'))
# le nom, le petit lieu et les tyroliennes
G['petits']=[q for q in G['petits'] if q['nom']!=NOM]+[dict(nom=NOM,vie='deux tours',centre=[round(v,1) for v in PB.W(25.,0.)]+[round(ZL,1)],contour=[[round(v,1) for v in PB.W(*q)] for q in PB.contour_l()])]
G['noms']=[q for q in G['noms'] if q[0]!=NOM]+[[NOM,*[round(v,1) for v in PB.W(25.,0.)]]]
MIT={t[0] for t in PB.P9.TYRO};lon=lambda a,b:round(math.dist(a,b),1);q_=lambda p:[*(round(v,2) for v in PB.W(*p[:2])),round(p[2]+ZL,2)]
G['tyroliennes']=[t for t in G['tyroliennes'] if t['n'] not in MIT]+[dict(n=n,de=q_(a),a=q_(b),sens='monte',long=lon(a,b),releve=[0,0]) for n,a,b in PB.P9.TYRO]
# mini-carte
mi=[PR+'m2_mini.webp']+([DA+'m2_plan.webp'] if DA else [])
for m in mi:
    im=Image.open(m).convert('RGB');k=im.width/2560;d=ImageDraw.Draw(im);p=lambda u,v:((PB.W(u,v)[0]+1280)*k,(1280-PB.W(u,v)[1])*k)
    pg=lambda G_,c:[d.polygon([p(*q) for q in g.exterior.coords],fill=c) for g in sh.get_parts(G_) if g.geom_type=='Polygon' and not g.is_empty];Z_=LB.Z_
    pg(Z_['sp'],(196,110,84));pg(Z_['da'],(206,204,196));pg(Z_['al'],(190,120,100));pg(Z_['bk'],(112,120,124));pg(Z_['ru'],(122,124,128));[d.line([p(*a),p(*b)],fill=(236,232,220),width=max(1,round(.8*k))) for a,b in PB.CL]
    for n in PB.BAT: d.polygon([p(*z) for z in PB.contour_b(n)],fill=(240,150,96) if n=='principal' else (150,196,170) if n=='gymnase' else (236,206,160),outline=(96,92,86))
    im.save(m,quality=88)
if DA and os.path.exists(D+'donnees/coffres_gt.json'):       # coffres et armes : mes places, batiment par batiment (sinon le jeu prend celles de l'ancien entrepot)
    ml=json.load(open(DA+'m2_lieux.json'));ml['coffres'].update(json.load(open(D+'donnees/coffres_gt.json')));json.dump(ml,open(DA+'m2_lieux.json','w'),separators=(',',':'))
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
print(NOM,'pose, z local 0 = %.2f : %d batiments, %d objets a la main, %d de cloture, %d ajoutes, %d coffres possibles (non poses), %d points de bots, %d raccords ; ote %d objets'%(ZL,len(LB.BATS),len(B['garde']),len(B['cloture']),len(aj),len(B['coffres']),len(pts),ra,ote))
# fichiers.json : chaque image de l'ecole (et celles des kits qu'elle emploie) qui manque a la liste y entre ; les modeles y viennent par donnees3.py
ME={m.get(c) for f in(FI) for m in json.load(open(PR+f+'.json'))['mats'].values() for c in('couleur','relief','rugosite_metal')}
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    Lf=json.load(open(fj));la={q[0] for q in Lf};aj_=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and n in ME];Lf+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in aj_];json.dump(Lf,open(fj,'w'),ensure_ascii=False);print(os.path.basename(fj),'+',len(aj_),'images')
