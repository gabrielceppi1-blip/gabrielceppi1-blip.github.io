"""liste.py AVANT : decide une correction par faute -> corrections.json [[modele,x,y,z, x2,y2,z2,tour2, modele2, raison], ...] (z2 = -500 : enterre)"""
from mesure import *;from scipy.spatial import cKDTree;import collections
from voies_t import voies
nom=sys.argv[1];F=json.load(open(nom+'_fautes.json'));FP=json.load(open(nom+'_plus.json'));FI=json.load(open(nom+'.json'));AV=json.load(open('corrections.json')) if os.path.exists('corrections.json') and '--ajoute' in sys.argv else []
T,K,OB=complete(*fait());c,L=range_(T);sr=OB.index(('ROUTE',[0,0,0]));rang={(n,round(q[0],2),round(q[1],2),round(q[2],2)):i for i,(n,q) in enumerate(OB)};R=[];pris=set()
V,_=voies(PR,('chaussee',));cv,Lv=range_(V);KV=np.zeros(len(V),np.int32)
B=PL['bots'];Q_=np.array([p[:3] for p in B['points']],float);E_=np.array(B['liens']);a,b=Q_[E_[:,0]],Q_[E_[:,1]];n_=np.maximum(1,np.ceil(np.linalg.norm(b-a,axis=1)/.4)).astype(int);i_=np.repeat(np.arange(len(n_)),n_+1);k_=np.concatenate([np.arange(m+1)/m for m in n_]);BO=cKDTree(a[i_]+(b-a)[i_]*k_[:,None])
DO=[];
for n,q in OB:
    if n in KIT:
        for p in KIT[n][1]['assets'][n].get('battants') or []: DO.append(tourne(np.array([[p['d'][0],p['d'][1],p['z']]]),q)[0])
DO=cKDTree(np.array(DO));CF=cKDTree(np.array([c_[:3] for c_ in PL['coffres_fixes']]+[c_[:3] for _,v in PL['butin_m'].items() for c_ in v['coffres']]))
def moi(n,x,y,z): return rang.get((n,round(x,2),round(y,2),round(z,2)),-1)
def place(m,x,y,z,t,s,me,route=False):
    """(libre ?, hauteur du plancher) d'un modele m tourne de t en x,y"""
    P0,b0,b1=forme(m);g=np.array([[b0[0]+(b1[0]-b0[0])*u,b0[1]+(b1[1]-b0[1])*v,0] for u in(.06,.35,.65,.94) for v in(.06,.35,.65,.94)]);q=[x,y,0,t,s];g=tourne(g,q);g[:,2]=z+.05
    hs=sol(g[:,0],g[:,1]);su,_=dessous(g,me,T,K,c,L,.45);f=np.maximum(np.where(hs<g[:,2]+.45,hs,-1e9),su)
    if np.ptp(f)>.16 or abs(np.median(f)-z)>.8: return None
    zf=float(np.quantile(f,.3))-max(b0[2],0)*s if b0[2]>-.3 else float(np.quantile(f,.3));h=(b1[2])*s;g[:,2]=zf;d,_=gene(g,T,K,c,L,min(.12,h*.3),max(h,.3),me)
    r=max(b1[0]-b0[0],b1[1]-b0[1])*s/2
    if d.min()<.07 or BO.query([x,y,zf])[0]<min(r,.6)+.42 or DO.query([x,y,zf])[0]<1.25+r or CF.query([x,y,zf])[0]<.9+r: return None
    if not route and dessous(np.array([[x,y,zf+.6]]),-1,V,KV,cv,Lv,1.)[0][0]>zf-1 and chaus(x,y): return None
    return zf
W=[w for w in json.load(open(DA+'m2_reseau.json'))['W'] if not w['rail']];XY=np.concatenate([np.array(w['P'])*[1,-1] for w in W]);HW=np.concatenate([np.full(len(w['P']),w['l']/2) for w in W]);KW=cKDTree(XY)
def chaus(x,y):
    d,k=KW.query([x,y],12);return bool((HW[k]+.35>d).any())
def ajoute(n,x,y,z,x2,y2,z2,t2,m2,pq):
    if (n,x,y,z) in pris: return
    pris.add((n,x,y,z));R.append([n,x,y,z,round(x2,3),round(y2,3),round(z2,3),round(t2%360,2),m2,pq])
rates=[]
def deplace(o,pq,rmax=3.,rmin=.2,enterre=True):
    n,x,y,z,t=o[:5];s=1;me=moi(n,x,y,z)
    for r in np.arange(rmin,rmax+.01,.25):
        for a in range(16):
            x2,y2=x+r*math.cos(a*math.pi/8),y+r*math.sin(a*math.pi/8);zf=place(n,x2,y2,z,t,s,me)
            if zf is not None: ajoute(n,x,y,z,x2,y2,zf,t,n,pq+' %.1f m'%r);return
    if enterre: ajoute(n,x,y,z,x,y,-500,t,n,pq+', aucune place')
    else: rates.append([n,x,y,pq])
par={(f[0],f[1],f[2],f[3]):f for f in FI}
# hauteurs
for o in F['sous_route']: ajoute(*o[:4],o[1],o[2],o[3]+o[6]+.005,o[4],o[0],'sorti du bitume')
for o in F['flotte']+F['penche']+F['enfonce']:
    f=par[tuple(o[:4])];n,x,y,z,t=o[:5];b0,b1=forme(n)[1:];h=f[8]
    if o in F['enfonce']:
        if re.match('bo_ble|br_bac|gu_epars|fs_colonne',n): continue
        if f[15]-z>h+.6 and f[16]=='': ajoute(n,x,y,z,x,y,-500,t,n,'sous terre, invisible');continue
        g=tourne(np.array([[b0[0]+(b1[0]-b0[0])*u,b0[1]+(b1[1]-b0[1])*v,0] for u in(.1,.5,.9) for v in(.1,.5,.9)]),[x,y,0,t,f[5]]);e=sol(g[:,0],g[:,1]);g[:,2]=e+.3;su,_=dessous(g,moi(n,x,y,z),T,K,c,L,.3);e=np.maximum(e,su);z2=max(z,min(float(np.quantile(e,.35))-max(b0[2],0),float(e.min())+.25));
        if z2-z>.05: ajoute(n,x,y,z,x,y,z2,t,n,'remonte de %.2f'%(z2-z))
        else: deplace(o,'enfonce',2.5,enterre=False)
    elif o in F['flotte'] and n!='nu_pilea': ajoute(n,x,y,z,x,y,z-max(f[9]+.02,min(f[10],f[9]+.35)),t,n,'pose au sol')
    elif n=='nu_pilea': deplace(o,'flotte')
    elif n=='pr_casiers': deplace(o,'sur la berge',9.,enterre=False)
    elif re.match('id_|mt_|gu_antenne|pr_remorque|bd_troncs|fs_colonne|dt_lierre|nu_lavabo',n): rates.append([n,x,y,'penche %.2f'%f[10]])
    else: ajoute(n,x,y,z,x,y,z-min(f[10]*.75,h*.35),t,n,'assis')
for o in F['mur']:
    if re.match('ht_groupe|cl_boite|tf_chariot|vt_lanterne|rp_barriere|dt_farine',o[0]): rates.append([o[0],o[1],o[2],'mur '+o[7]]);continue
    deplace(o,'hors du mur')
for o in F['eau']:
    if o[0].startswith('ca_buisson'): ajoute(*o[:3],o[3],o[1],o[2],-500,o[4],o[0],'buisson dans la riviere')
for o in F['route']:
    if re.match('dt_mur|dt_pil',o[0]): ajoute(*o[:4],o[1],o[2],-500,o[4],o[0],'muret en travers de la rue')
    elif not o[0].startswith('vd_grille'): deplace(o,'hors de la chaussee',5.,enterre=o[0]=='mo_stop')
    else: rates.append([o[0],o[1],o[2],'route '+str(o[7])])
for o in F['decroche']:
    if o[0]=='dt_clim' and o[6]>1: ajoute(*o[:4],o[1],o[2],-500,o[4],o[0],'clim loin de tout mur')
for o in F['porte']: rates.append([o[0],o[1],o[2],'porte '+str(o[5])])
# arbres dans un toit ou un mur
for o in FP['nature']:
    if o[0].startswith(('arbre','sapin')) and not (o[6]+o[8]).startswith(('ev_ancre','ca_echelle','gu_para')) and 'ev_ancre' not in o[6]+o[8] and 'ca_echelle' not in o[8]: ajoute(*o[:4],o[1],o[2],-500,o[4],o[0],'arbre dans '+(o[8] or o[6]))
# l'un dans l'autre : on pousse le petit decor
PT=re.compile(r'^(nu_(plante|monstera|pilea|pot_fl|livres|rateau|chaise_ec|jard)|dt_(arrosoir|bac|bouteille|fut|valise|sac|seau|outils|urne)|cl_chaise|nu_chaise_plast|mo_poubelle|ba_gueridon|mr_transat|gu_caisses|ev_glaciere)')
DEC=re.compile(r'^(dt_pil|dt_mur|ml_haie|ml_mura|er_velo|gu_appentis|gu_bache|ch_|dt_clim|br_|ca_clot|ca_muret|dt_herbe|mr_parasol|nu_patere|sf_m_|ml_mb)')
for o in FP['objets']:
    n=o[0];a=[par[k] for k in par if k[0]==o[7] and abs(k[1]-o[1])<2.5 and abs(k[2]-o[2])<2.5 and abs(k[3]-o[3])<1] if not DEC.match(n) else []
    if a and a[0][8]>.3 and PT.match(n) and not (n.startswith('nu_livres') and o[7].startswith('nu_chaise')) and not (n=='gu_caisses_med') and (o[7],a[0][1],a[0][2],a[0][3]) not in pris: deplace(o,'dans '+o[7],2.)
    elif a and PT.match(o[7]) and (o[7],*a[0][1:4]) not in pris and not o[7].startswith('gu_caisses'): deplace(a[0][:5],'dans '+n,2.)
    elif not DEC.match(n): rates.append([n,round(o[1]),round(o[2]),'dans '+o[7]])
# memes objets cote a cote : cousin ou tour naturel
CO={'nu_plante_d':('nu_monstera','nu_plante_b'),'nu_plante_b':('nu_plante_d',),'nu_pot_fleurs':('nu_plante_e','dt_plante'),'nu_jard_b':('nu_jard_a',),'ca_buisson_a':('ca_buisson_d','ca_buisson_c'),'ca_buisson_b':('ca_buisson_a',),'ca_buisson_c':('ca_buisson_b',),'ca_buisson_d':('ca_buisson_a',)}
fait_=set()
for i,d in enumerate(F['double']):
    n,x,y,z,t,x1,y1,z1,t1,di=d
    if re.match('dt_pil|rp_jersey',n) or (n,x,y) in fait_ or (n,x1,y1) in fait_ or any(p[0]==n and (abs(p[1]-x)+abs(p[2]-y)<.01 or abs(p[1]-x1)+abs(p[2]-y1)<.01) for p in pris): continue
    f=par[(n,x1,y1,z1)];s=f[5];me=moi(n,x1,y1,z1)
    if di<.35 and abs(z-z1)<.3: ajoute(n,x1,y1,z1,x1,y1,-500,t1,n,'deux au meme endroit');fait_.add((n,x1,y1));continue
    ok=0;w0=0
    for m in CO.get(n,()) :
        if m in INST and not any(k[0]==m and math.hypot(k[1]-x1,k[2]-y1)<4 and abs(k[3]-z1)<2 for k in par):
            b0,b1=forme(m)[1:];a0=forme(n)[1]
            for dt in(75,40,115,160):
                g=tourne(np.array([[u,v,.0] for u in(b0[0]*.9,b1[0]*.9) for v in(b0[1]*.9,b1[1]*.9)]),[x1,y1,z1,t1+dt,s]);dd,_=gene(g,T,K,c,L,.15,max(b1[2]*.8,.3),me)
                if dd.min()>.03: ajoute(n,x1,y1,z1,x1,y1,z1+(max(a0[2],0)-max(b0[2],0))*s,t1+dt,m,'cousin');ok=1;break
        if ok: break
    if not ok:
        b0,b1=forme(n)[1:]
        for dt in((90,130,55,-70,35,20) if (b1-b0)[0]<1.6*(b1-b0)[1] or max((b1-b0)[:2])<1.4 else (17.5,-18,24,-25,35,160)):
            g=tourne(np.array([[u,v,.0] for u in(b0[0]*.95,b1[0]*.95) for v in(b0[1]*.95,b1[1]*.95)]),[x1,y1,z1,t1+dt,s]);dd,_=gene(g,T,K,c,L,.15,max(b1[2]*.8,.3),me)
            if dd.min()>.03 or n.startswith('ca_buisson') or max((b1-b0)[:2])<1.25*min((b1-b0)[:2]): ajoute(n,x1,y1,z1,x1,y1,z1,t1+dt,n,'tourne');ok=1;break
    fait_.add((n,x1,y1)) if ok else rates.append([n,x1,y1,'double'])
for r in R:      # une 2e passe corrige la meme ligne au lieu d'en empiler une autre
    v=next((a for a in AV if a[8]==r[0] and a[6]>-100 and math.dist(a[4:7],r[1:4])<.02),None)
    if v: v[4:9]=r[4:9];v[9]+=' puis '+r[9]
    else: AV.append(r)
json.dump(AV,open('corrections.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(rates,open('restes.json','w'))
print(len(R),'corrections',collections.Counter(re.sub(r'[\d.]+ ?m?$','',r[9]).split(' dans ')[0][:24] for r in R).most_common(30));print(' '.join('%s(%.0f,%.0f>%s %s)'%(r[0],r[1],r[2],'ENT' if r[6]<-100 else '%.1f,%.1f,%+.2f'%(r[4]-r[1],r[5]-r[2],r[6]-r[3]),r[9]) for r in R if r[9] not in('cousin','tourne')))
print('RESTE',len(rates),' '.join('%s(%.0f,%.0f %s)'%tuple(r) for r in rates))
