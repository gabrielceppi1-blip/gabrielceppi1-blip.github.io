"""pose.py <dossier pret> [dossier data] : met FORT-SILENCE a sa place sur les donnees du moment. Se relance sans rien doubler.
 1. ote les caisses, coffres et bots provisoires du lieu ; 2. terrain et matieres du sol ; 3. batiments, objets, cloture, passerelle, portes, coffres, bots ; 4. formes de loin, mini-carte.
 Fichiers changes : m2_carte, m2_jeu, m2_sol, m2_paquets, m2_loin (+ .bin.gz), m2_mini.webp (et data/m2_plan.webp). Modeles et images copies a cote. Demande donnees/bots_fs.json (fait par verifie_fs.py)."""
import sys,os,json,math,gzip,shutil,re,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path.insert(0,D+'donnees')
import lieu_fs as LB,plan_fs as PB
from scipy import ndimage as nd
PR=sys.argv[1].rstrip('/')+'/';DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;NOM='FORT-SILENCE';js=lambda n:json.load(open(PR+n));w=lambda n,o:json.dump(o,open(PR+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
C,G,PQ=js('m2_carte.json'),js('m2_jeu.json'),js('m2_paquets.json');H,S=LB.lis_sol(PR+'m2_sol.bin.gz',C);AV=D+'donnees/avant_fs.npz';b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
DEJA=False
if os.path.exists(AV):          # deja pose ici : on repart du terrain d'avant
    z=np.load(AV)
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0'];DEJA=True;print('deja pose : terrain d avant remis')
H0,S0=H[b_].copy(),S[(slice(None),)+b_].copy();ZL=LB.refait(H,S,G);LB.ecrit_sol(PR+'m2_sol.bin.gz',C,H,S);h1,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);np.savez_compressed(AV,H0=H0,S0=S0,H1=h1[b_].astype('f4'))
import rues_vt as RV,shapely as _sh
PV_=LB.paves();RV.ecrire(PR,NOM,RV.nappe('dalle paves_place','sol_paves',PV_,lambda x,y:RV.lit(h1,x,y)+.014,doux=PV_.boundary));print('paves : %d m2 en %d plaques'%(PV_.area,len(PV_.geoms)))
B=json.load(open(D+'donnees/bots_fs.json'));aj=json.load(open(D+'donnees/ajouts_fs.json')) if os.path.exists(D+'donnees/ajouts_fs.json') else [];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/final');import range_lieux;B,aj=range_lieux.fais('fort',B,aj,PB);co=LB.lieu(G);pr_=lambda u,v:(float(LB.pres(np.array(float(u)),np.array(float(v)))),float(LB.dmur(np.array(float(u)),np.array(float(v)))))
sol=lambda x,y:float(nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);dh=np.zeros_like(H);dh[b_]=0 if DEJA else H[b_]-H0;delta=lambda x,y:float(nd.map_coordinates(dh,[[LB.R_-y],[x+LB.R_]],order=1)[0])
def dans(x,y): return bool(LB.dedans(co,*map(np.array,PB.L(x,y))))
MIENS=set(json.load(open(D+'pret/fs_kit.json'))['assets'])|{q[0] for q in LB.BATS};GARDES=('arbre','sapin','pin','buisson','rocher','souche');NOMS={q[0] for q in LB.BATS};ob=[q[1:3] for q in B['garde']+B['cloture']+aj];ote=0
REMP=[];_TH={**{k:('fs_pan_a','fs_pan_b','fs_pan_c','fs_coin') for k in('tf_muret','bf_mur_dalle','bf_mur_dalle_casse','bf_mur_coule','bf_banche','bf_tole','bf_tole_trou','bf_buses_pile')},**{k:('fs_blocs_a','fs_blocs_b','fs_tas_a','fs_tas_b','fs_colonne') for k in('tf_bloc','bf_dalles','bf_dalles_glisse','bf_gravats','bf_gravats2','bf_ferraille','bf_treillis','bf_tas_sable','bf_tas_terre','bf_buse','bf_benne_beton','bf_parpaings','bf_barriere','bf_panneau')},**{k:('fs_bois','fs_charrette') for k in('tf_bobine','tf_palette','tf_planches','bf_tubes_orange','bf_tubes_gris','bf_betonniere','bf_etabli','tf_benne')},**{k:('fs_tente','fs_tente_mil') for k in('tf_citerne','tf_conteneur_creme_ouvert')}}
def theme(n,q):
    """around the walls: the building-site things become ruins, stones, wood, tents (same places, so the cover stays)"""
    u,v=PB.L(q[0],q[1])
    if n not in _TH or abs(u)>115 or abs(v)>115 or not -42<float(LB.dmur(np.array(u),np.array(v)))<-1.: return False
    if min(float(LB.seg(np.array(u),np.array(v),(0,-60),(4,-84))),float(LB.seg(np.array(u),np.array(v),(4,-84),(-4,-106))))<4.5: return True
    L=_TH[n];k=int(abs(q[0]*7.3+q[1]*3.1))
    if float(LB.droutes(G,np.array(q[0]),np.array(q[1])))>6.5: REMP.append([L[k%len(L)],u,v,None,float(q[3])]);k%3==0 and REMP.append([('fs_fleurs_a','fs_fleurs_b')[k%2],u+2.4,v-1.6,None,0.])
    return True
for n in list(C['inst']):
    O=[]
    for q in C['inst'][n]:
        if n in NOMS: ote+=1;continue
        if abs(q[0]-PB.O[0])<150 and abs(q[1]-PB.O[1])<150:
            u,v=PB.L(q[0],q[1])
            if dans(q[0],q[1]):
                g=n.startswith(GARDES);P_=pr_(u,v);vieux=n in MIENS or not g and P_[1]>-9 and n.startswith(('tf_','auto2_','caisse','tonneau','palette','barriere','bf_','fs_'))
                if vieux or g and (P_[0]<2.4 or P_[1]>-2 or float(LB.dsous(np.array(u),np.array(v)))<5.5 or abs(u)<9 and -88<v<-55): ote+=1;continue
            if theme(n,q): ote+=1;continue
            e=delta(q[0],q[1])
            if abs(e)>.02: q=list(q);q[2]=round(q[2]+e,2)
        O.append(q)
    C['inst'][n]=O
    if not O: del C['inst'][n]
AU=D+'donnees/autour_fs.json'      # deja pose : le tour des murs revient de ce fichier
if REMP: json.dump(REMP,open(AU,'w'))
elif DEJA and os.path.exists(AU): REMP=json.load(open(AU))
C['coffres']=[q for q in C['coffres'] if q[4]!=NOM and not dans(q[0],q[1])];C['bat']=[b for b in C['bat'] if b['n'] not in MIENS];C['panneaux']=[q for q in C['panneaux'] if not dans(q[1],q[2])]
f=lambda u,v,z,a:[*(round(k,3) for k in PB.W(u,v)),round(z+ZL,3),round((PB.TOUR+a)%360,2)]
def au_sol(u,v,n):
    """at the lowest of its corners, so that nothing floats"""
    x,y=PB.W(u,v);return round(min(sol(x+a,y+b) for a in(-.7,0,.7) for b in(-.7,0,.7)) if not n.startswith(('bf_buse','tf_cont')) else sol(x,y)-.06,3)
for n,u,v,z,a in LB.BATS: q=f(u,v,z,a);C['bat'].append(dict(n=n,voulu=n,x=q[0],y=q[1],z=q[2],tour=q[3],lieu=NOM));C['inst'].setdefault(n,[]).append(q+[1])      # l'echelle 1 doit etre ecrite : sans elle les portes du batiment ont des places « pas un nombre » (invisibles, jamais ouvertes)
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    q=f(u,v,0 if z is None else z,a);
    if z is None: q[2]=au_sol(u,v,n)
    if not n.startswith(('bf_','tf_','fs_')): old=next((o for o in C['inst'].get(n,[]) if len(o)>4),None);q=q+list(old[4:]) if old else q
    C['inst'].setdefault(n,[]).append(q)
for u,v,z,a in B['coffres']: C['coffres'].append(f(u,v,z,a)+[NOM])
G['coffres'],G['panneaux']=C['coffres'],C['panneaux'];G['shops']=[s if not dans(s[0],s[1]) else [*(round(k,2) for k in PB.W(*LB.SHOP[:2])),round(sol(*PB.W(*LB.SHOP[:2])),3),LB.SHOP[2]] for s in G['shops']]
# bots : mes points a la place des anciens, cousus aux voisins
bo=G['bots'];g=[i for i,q in enumerate(bo['points']) if abs(q[0]-PB.O[0])>90 or abs(q[1]-PB.O[1])>95 or float(LB.dmur(np.array(q[0]-PB.O[0]),np.array(q[1]-PB.O[1])))<-20.];re_={i:k for k,i in enumerate(g)};P2=[bo['points'][i] for i in g];LL=[[re_[a],re_[b]] for a,b in bo['liens'] if a in re_ and b in re_];n0=len(P2);pts=[f(q[0],q[1],q[2],0)[:3]+[q[3]] for q in B['points']];pr=[i for i,q in enumerate(P2) if abs(q[0]-PB.O[0])<165 and abs(q[1]-PB.O[1])<165];ra=0
for i in pr: P2[i][2]=round(P2[i][2]+delta(P2[i][0],P2[i][1]),1)
for k,q in enumerate(pts):
    o=sorted((math.hypot(P2[i][0]-q[0],P2[i][1]-q[1]),i) for i in pr if abs(P2[i][2]-q[2])<1.8)[:2]
    for h_,i in o:
        if h_<11: LL.append([i,n0+k]);ra+=1
bo['points']=P2+pts;bo['liens']=LL+[[a+n0,b+n0] for a,b in B['liens']];G['departs']=[q for q in G['departs'] if not dans(q[0],q[1])];G['vehicules']=[q for q in G['vehicules'] if q[0]=='helico' or not dans(q[1],q[2]) or float(LB.droutes(G,np.array(q[1]),np.array(q[2])))<3.4]
# modeles, images, formes de loin
for d in(D+'pret/',D+'../temoin/pret/',D+'../beton/pret/'):
    for n in os.listdir(d):
        if n.endswith(('.json','.bin','.webp')) and (d==D+'pret/' and n.startswith(('fs_','entrepot_fs')) or n.startswith(('tf_','bf_')) and not os.path.exists(PR+n)): shutil.copyfile(d+n,PR+n)
# « vieux » donnait a mes murs les coffres de l'ancien entrepot (dans les murs, sur les tentes) : ote
for n in os.listdir(D+'pret/'):
    if n.endswith('.json') and n.startswith(('fs_','entrepot_fs')):
        j=json.load(open(D+'pret/'+n));[a.pop('vieux',None) for a in j['assets'].values()];w(n,j)
# les coffres que le jeu lit VRAIMENT : data/m2_lieux.json, par batiment [combien, x, y, z en cm, quart de tour...] ; et ses portes pour les bots
if DA:
    import random as _r
    J=json.load(open(DA+'m2_lieux.json')) if os.path.exists(DA+'m2_lieux.json') else dict(portes={},coffres={});k_=_r.Random(8);OR=LB.OR;PTS=[(q[0],q[1],q[2]) for q in B['points']];pris=[];nc=0
    def spots(n,combien,places,ok,main=()):
        global nc
        o=OR[n];g=math.radians(o[3]);L=[];C_=[tuple(q[:3]) for q in main]+k_.sample([p for p in PTS if ok(*p)],len([p for p in PTS if ok(*p)]))
        for p in C_:
            if len(L)>=places*4: break
            if any(math.dist(p,q)<3.6 for q in pris): continue
            pris.append(p);dx,dy=p[0]-o[0],p[1]-o[1];L+=[round(100*(dx*math.cos(g)+dy*math.sin(g))),round(100*(-dx*math.sin(g)+dy*math.cos(g))),round(100*(p[2]-o[2])),k_.randrange(4)]
        J['coffres'][n]=[min(combien,len(L)//4)]+L;nc+=min(combien,len(L)//4)
    CF=[(q[0],q[1],q[2]) for q in B['coffres']];pr1=lambda c,r,z0,z1:lambda u,v,z:math.hypot(u-c[0],v-c[1])<r and z0<z<z1;mine=lambda f:[c for c in CF if f(*c)]
    for n,co_,pl,f in(('entrepot_fs_ronde',6,12,pr1(PB.DON,17.6,-4.5,13.)),('entrepot_fs_caserne',2,5,pr1(PB.CASERNE,9.5,.1,4.5)),('entrepot_fs_chapelle',1,3,pr1(PB.CHAP,6.,.1,1.)),('entrepot_fs_porte',2,4,pr1(PB.PORTE,9.5,-.2,10.)),('entrepot_fs_bastion',1,3,pr1(PB.BASTION,6.5,4.8,5.6)),*(('entrepot_fs_tour_'+k,1,3,pr1(t['c'],t['ape']-1.,3.,14.)) for k,t in PB.TOURS.items()),('entrepot_fs_couloir_o',1,3,lambda u,v,z:z<-3. and u<-22),('entrepot_fs_couloir_n',1,3,lambda u,v,z:z<-3. and u>14),
      ('entrepot_fs_refend_sud',3,7,lambda u,v,z:-.6<z<.7 and v<-16 and u>-4 and float(LB.dmur(np.array(u),np.array(v)))>4),('entrepot_fs_refend_ouest',1,4,lambda u,v,z:-.6<z<.7 and u<-16 and v<0 and float(LB.dmur(np.array(u),np.array(v)))>4),('entrepot_fs_refend_est',2,5,lambda u,v,z:-.6<z<.7 and u>24 and v>-16 and float(LB.dmur(np.array(u),np.array(v)))>4)): spots(n,co_,pl,f,mine(f))
    J['portes'].update({'entrepot_fs_ronde':[[0,-19,'s',.3],[0,19,'n',.3],[-19,0,'w',.3]],'entrepot_fs_caserne':[[-7.6,-4.4,'s',.3],[6.6,-4.4,'s',.3],[1.6,4.4,'n',.3]],'entrepot_fs_chapelle':[[4.6,-4.3,'s',.3],[-7.2,0,'w',.3]]});json.dump(J,open(DA+'m2_lieux.json','w'),separators=(',',':'));print('coffres du jeu :',nc,'dans',len(pris),'places')
for k,d in(('fs_kit','pret/'),('tf_kit','../temoin/pret/'),('bf_kit','../beton/pret/')): [PQ.setdefault(n,[k]) for n in json.load(open(D+d+k+'.json'))['assets']]
PQ.update({q[0]:[q[0]] for q in LB.BATS})
LJ=js('m2_loin.json');BL=bytearray(gzip.open(PR+'m2_loin.bin.gz').read());PAL=np.array(json.loads(re.sub(r'(?<![\d])\.','0.',re.search(r'PAL=(\[\[.*?\]\])',open(D+'../temoin/donnees/applique.py').read()).group(1))));lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def met(a):
    while len(BL)%4: BL.append(0)
    r=len(BL);BL.extend(a.tobytes());return r
fm=PR+'fs_loin_marque.json'
if os.path.exists(fm) and all(n in LJ for n in json.load(open(fm))['objets']) and max(LJ,key=lambda n:LJ[n]['p'])==json.load(open(fm))['objets'][-1]: BL=BL[:json.load(open(fm))['fin']]
[LJ.pop(q[0],None) for q in LB.BATS]
fin=len(BL)
for n in [q[0] for q in LB.BATS]:
    j=json.load(open(D+'pret/'+n+'.json'));b=open(D+'pret/'+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4);im=next((d+str(j['mats'].get(p['m'],{}).get('couleur')) for d in(D+'pret/',D+'../temoin/pret/') if os.path.exists(d+str(j['mats'].get(p['m'],{}).get('couleur')))),None);c=np.tile(lin(np.asarray(Image.open(im).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if im else np.ones(3)*.4,(p['n'],1))
        c=c*np.array(j['mats'].get(p['m'],{}).get('teinte',[1,1,1]))
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=PAL[np.minimum(k[:,3],len(PAL)-1)]
        pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c*(1-.45*k[:,2:3]/255));idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255);assert v0<65536
    LJ[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(dict(fin=fin,objets=[q[0] for q in LB.BATS]),open(PR+'fs_loin_marque.json','w'))
# mini-carte
mi=[PR+'m2_mini.webp']+([DA+'m2_plan.webp'] if DA else [])
for m in mi:
    im=Image.open(m).convert('RGB');k=im.width/2560;d=ImageDraw.Draw(im);p=lambda u,v:((PB.W(u,v)[0]+1280)*k,(1280-PB.W(u,v)[1])*k)
    d.polygon([p(*q) for q in PB.MUR],fill=(196,184,150));d.line([p(*q) for q in PB.MUR+PB.MUR[:1]],fill=(236,226,200),width=max(2,int(2.6*k)));[d.line([p(*a),p(*b)],fill=(226,214,186),width=max(1,int(k))) for a,b,h in PB.REFENDS]
    for n,u,v,z,a,hu,hv in PB.BAT: d.polygon([p(*q) for q in ([(u+hu*math.cos(t),v+hu*math.sin(t)) for t in np.linspace(0,6.283,24)] if 'ronde' in n or 'tour' in n else PB.rot((u,v),a,[(-hu,-hv),(hu,-hv),(hu,hv),(-hu,hv)]))],fill=(204,122,84) if n[12:] in('caserne','chapelle') else (240,230,206),outline=(110,98,80))
    d.ellipse([*p(PB.DON[0]-9.5,PB.DON[1]+9.5),*p(PB.DON[0]+9.5,PB.DON[1]-9.5)],fill=(196,184,150),outline=(110,98,80))
    im.save(m,quality=88)
w('m2_carte.json',C);w('m2_jeu.json',G);w('m2_paquets.json',PQ);w('m2_loin.json',LJ);open(PR+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(BL),9))
print('autour des murs :',len(REMP),'ruines, pierres, bois, tentes et fleurs a la place du materiel de chantier');print(NOM,'pose, z local 0 = %.2f : %d batiments, %d objets a la main, %d de cloture, %d ajoutes, %d coffres, %d points de bots, %d raccords ; ote %d objets'%(ZL,len(LB.BATS),len(B['garde']),len(B['cloture']),len(aj),len(B['coffres']),len(pts),ra,ote))
