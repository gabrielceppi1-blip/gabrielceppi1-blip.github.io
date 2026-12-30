"""pose_secrets4.py : pose(X) ajoute les cinq secrets (kit s4_). Demande le metro, le manoir, la chapelle du lac et les grands panneaux r3_pub_ deja poses. Passe en dernier.
Ecrit places4.json (metres de la carte), que code_places.py recopie dans quetes_places.js."""
import sys,json,math,os,numpy as np
I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[I+'../metro',I+'..'];import plan_mt as P
def monde(q,u,v,w=0): c,s=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));return round(q[0]+u*c-v*s,3),round(q[1]+u*s+v*c,3),round(q[2]+w,3)
KIT={};PTS={}
def pts(X,n):
    """points semes tous les 12 cm sur les triangles proches d'un batiment, dans son repere"""
    if n in PTS: return PTS[n]
    if not KIT: KIT.update(json.load(open(X.P+'m2_paquets.json')))
    f=KIT[n][0];A=json.load(open(X.P+f+'.json'))['assets'][n];b=open(X.P+f+'.bin','rb').read();O=[]
    for p in A['parts']['near']:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3] if p['r']-p['p']>=p['n']*8 else np.frombuffer(b,'<u2',p['n']*3,p['p']).reshape(-1,3)
        v=np.array(p['mn'])+q/65535*np.array(p['sz']);t=v[np.frombuffer(b,'<u2' if p['n']<65536 else '<u4',p['i'],p['x']).reshape(-1,3)]
        l=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;m=np.minimum(4000,np.ceil(l/.0144)).astype(int)+1;k=np.repeat(np.arange(len(t)),m);r=np.random.default_rng(1).random((len(k),2));r=np.where(r.sum(1,keepdims=True)>1,1-r,r);O.append(t[k,0]+(t[k,1]-t[k,0])*r[:,:1]+(t[k,2]-t[k,0])*r[:,1:])
    PTS[n]=np.concatenate(O);return PTS[n]
def boite(p,x,y,z,a,b):
    """points dans la boite b=(x0,x1,y0,y1,z0,z1) d'un objet pose en x,y,z et tourne de a (repere du batiment)"""
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a));d=p-[x,y,z];u=d[:,0]*c+d[:,1]*s;v=-d[:,0]*s+d[:,1]*c;return int(((u>b[0])&(u<b[1])&(v>b[2])&(v<b[3])&(d[:,2]>b[4])&(d[:,2]<b[5])).sum())
def coffre(X):
    """le coffre-fort : adosse a un mur, a moins de 5 m d'un bureau, 1,3 m libre devant"""
    B={q['n']:q for q in X.C['bat']};best=None
    for n in('entrepot_br_bureaux','entrepot_ht_bureaux','entrepot_bf_mairie'):
        c=B[n];o=(c['x'],c['y'],c['z'],c['tour']);p=pts(X,n);a=math.radians(o[3]);loc=lambda q:((q[0]-o[0])*math.cos(a)+(q[1]-o[1])*math.sin(a),-(q[0]-o[0])*math.sin(a)+(q[1]-o[1])*math.cos(a),q[2]-o[2]);PR=[(*loc(q),X.rayon(m)) for m,L in X.C['inst'].items() if not m.startswith('entrepot_') for q in L if math.hypot(q[0]-o[0],q[1]-o[1])<16 and q[2]>-100]
        for m in('nu_bureau','ml_mb_bureau'):
            for D in X.C['inst'].get(m,[]):
                if math.hypot(D[0]-o[0],D[1]-o[1])>14: continue
                bx_,by_,bz=loc(D);q=p[(abs(p[:,0]-bx_)<7)&(abs(p[:,1]-by_)<7)&(abs(p[:,2]-bz-.8)<1.3)]
                for r in np.arange(1.2,5,.25):
                    for k in range(24):
                        x,y=bx_+r*math.cos(k*.2618),by_+r*math.sin(k*.2618)
                        if any(abs(e[2]-bz)<1.6 and math.hypot(e[0]-x,e[1]-y)<e[3]+.55 for e in PR): continue
                        for t in(0,90,180,270):
                            if boite(q,x,y,bz,t,(-.62,.62,-1.75,.44,.12,1.5)): continue
                            dos=min(boite(q,x,y,bz,t,(i,i+.3,.44,.62,h,h+.3)) for i in(-.6,-.15,.3) for h in(.3,1.));sol=min(boite(q,x,y,bz,t,(i,i+.4,j,j+.4,-.12,.1)) for i in(-.5,.1) for j in(-1.6,-.9,0.))
                            if dos and sol and (best is None or r<best[0]): best=(r,n,monde((*o[:3],o[3]),x,y,bz),round((o[3]+t)%360,1),m)
        if best: return best
    raise SystemExit('ARRET : pas de mur libre pour le coffre-fort')
def pose(X):
    X.DI.update(json.load(open(I+'kit/dims_s4.json')));IN=X.C['inst'];S={};n=0
    assert not IN.get('entrepot_s4_station'),'secrets4 deja pose'
    def met(m,o,u,v,w=0,a=0):
        nonlocal n
        if m not in X.DI: print('modele absent',m);return
        x,y,z=monde(o,u,v,w);n+=bool(X.met(m,x,y,(o[3]+a)%360,0,1,True,z=z))
    # 1. les affiches et le coffre-fort
    S['affiches']=[]
    for m in sorted(IN):
        if not m.startswith('r3_pub_'): continue
        for q in IN[m]:
            if q[2]<-100: continue
            t='_t' in m;S['affiches'].append([*monde(q,1.85 if t else 2.6,-.17 if t else -.22,1.95 if t else 7.05),q[3],1.5 if t else 2.6])
    r,b,c,a,_=coffre(X);n+=bool(X.met('entrepot_qt_coffre',c[0],c[1],a,0,1,True,z=c[2]+.01));o=(*c,a);S['coffre']=dict(ou=b,porte=monde(o,0,-.42,.12),devant=monde(o,0,-1.05,.02),butin=[monde(o,*q) for q in((0,-1.,.02),(-.45,-1.25,.02),(.45,-1.25,.02),(0,-1.5,.02))]);print('coffre-fort',b,c,a,'a %.1f m du bureau'%r)
    # 2. la station MINUIT
    T=lambda u,v:(*P.monde(P.A,P.AX,u,v),P.ZR,P.AX);t=T(57.5,0);L=[q for q in IN['mt_tunnel'] if math.hypot(q[0]-t[0],q[1]-t[1])<1.];assert len(L)==1,'tunnel k=2 introuvable'
    for J in(X.C['inst'],X.PL['inst']): J['mt_tunnel']=[q for q in J['mt_tunnel'] if math.hypot(q[0]-t[0],q[1]-t[1])>1.]
    met('mt_tunnel_porte',t,0,0);o=T(61.,-11.85);met('entrepot_s4_station',o,0,0);met('s4_rame',o,-3.5,-1.75);met('s4_disjoncteur',T(120.5,4.48),0,0)
    for m,u,v,w,a in(('mo_affiche_01',-11.5,4.05,2.21,0),('mo_affiche_05',-4.6,4.05,2.21,0),('mo_affiche_07',2.6,4.05,2.21,0),('mo_affiche_02',12.,4.05,2.21,0),('mo_affiche_03',7.6,-4.05,1.75,180),('mo_affiche_06',11.8,-4.05,1.75,180),('mt_sieges',-7.6,3.7,.9,0),('mt_sieges',4.9,3.7,.9,0),('nu_distrib',9.2,3.5,.9,0),('dt_valise',-6.,3.5,.9,20),('rp_lit_camp',-12.6,2.9,.9,0),('ev_lanterne',-11.4,3.4,.9,0),('dt_sac_a',-10.7,3.6,.9,35),('nu_caisse_mil',12.9,3.4,.9,0),('bf_barriere',7.,-1.9,0,90),('dt_seau',2.,3.7,.9,0)): met(m,o,u,v,w,a)
    g=lambda u0,v0,u1,v1,b,h:X.C['souterrains'].append([round(o[0],3),round(o[1],3),round(math.cos(math.radians(P.AX)),6),round(math.sin(math.radians(P.AX)),6),u0,v0,u1,v1,round(P.ZR+b,3),round(P.ZR+h,3)]);g(-14.3,-4.45,14.3,4.45,-.5,5.6);g(-1.2,4.2,1.2,8.4,-.5,3.6)
    S['station']=dict(graffiti=[*monde(T(63.55,-3.655),0,0,1.45),(P.AX+180)%360],porte=monde(o,0,7.15),dehors=monde(o,0,8.6),dedans=monde(o,0,6.75),levier=monde(T(120.5,4.0),0,0),boite=monde(T(120.5,4.25),0,0,1.8),butin=[monde(o,-3.5+u,-1.75+v,1.09) for u,v in((0,0),(1.,.3),(-1.,-.3),(2.,0),(-2.,.2),(3.,-.2))],quai=monde(o,0,2.,.9))
    # 3. le labo du manoir
    m=[q for q in X.C['bat'] if q['n']=='entrepot_ml_manoir'][0];M=(m['x'],m['y'],m['z'],m['tour']);p=pts(X,'entrepot_ml_manoir');gene=boite(p,21.2,-2.3,-3.5,0,(-2.9,2.1,-2.7,2.7,.08,3.9));pil=boite(p,20,-1.6,-3.5,0,(-.36,.36,-.36,.36,.08,3.9));cou=boite(p,17.4,-2.3,-3.5,0,(-.65,.85,-2.8,2.8,.1,2.4));print('cave : points genants dans le labo',gene-pil,', dans le couloir',cou);assert gene-pil<=0,'le labo touche la cave'
    o=(*monde(M,21.2,-2.3,-3.5),M[3]);ote=0          # tonneaux deja ranges la ou sont le labo, son couloir et les casiers : retires
    for J in(X.C['inst'],X.PL['inst']):
        for k,L in J.items():
            for q in L:
                if k.startswith('entrepot_') or abs(q[2]-o[2])>2.5: continue
                u,v=q[0]-o[0],q[1]-o[1];c_,s_=math.cos(math.radians(M[3])),math.sin(math.radians(M[3]));u,v=u*c_+v*s_,-u*s_+v*c_
                if -4.9<u<3 and -3.2<v<3.3 or -4.9<u<-3.4 and -7.9<v<5.: q[2]=-500.;ote+=1
    print('cave : objets retires (deux listes)',ote,', caisses enfermees',sum(math.hypot(q[0]-o[0],q[1]-o[1])<3 and abs(q[2]-o[2])<2 for q in X.C['coffres']));met('entrepot_s4_labo',o,0,0);[met('s4_casier',(*monde(M,16.92,y,-3.5),M[3]),0,0,0,-90) for y in(2.4,-5.4,-7.,-8.6)]
    for m_,u,v,w,a in(('rp_lit_camp',.2,1.95,.02,90),('cl_chaise',1.05,.3,.02,-90),('ev_lanterne',-2.1,2.2,.02,0),('nu_caisse_mil',.1,-2.15,.02,0),('nu_livres_b',-.9,-2.35,.02,0)): met(m_,o,u,v,w,a)
    LI=[(-15.6,-.9,90,'au fond, face à la cheminée'),(-11.6,1.7,0,'au milieu, côté bureau'),(-11.6,2.2,180,'au milieu, côté fauteuil vert'),(-7.5,-2.7,270,'à côté de la cheminée, vers le jardin'),(-7.5,2.3,270,'à côté de la cheminée, vers le hall')]
    S['labo']=dict(porte=monde(o,-2.8,-.9),devant=monde(o,-3.4,-.9),mot=[*monde(M,-12.5,-2.35,1.80),M[3]+20],pied=monde(M,-12.4,-3.1,1.),livres=[dict(p=[*monde((*monde(M,x,y),M[3]+t),.33,-.235,2.36),(M[3]+t)%360],pied=monde((*monde(M,x,y),M[3]+t),.33,-.8,1.),ou=k) for x,y,t,k in LI],butin=[monde(o,*q,.03) for q in((.4,-.3),(-.3,-1.2),(.6,-1.2),(.4,.6),(-.5,1.6),(-1.6,-1.7),(-1.9,-.9),(.9,-.8))])
    # 4. les relais des antennes
    S['relais']=[]
    for x,y,k in((333,-521,'le grand mât'),(80.5,-652.7,'le phare de MARÉE-BASSE'),(-276.6,-207.1,'le phare du port'),(634.8,-16.7,'l’antenne de l’est'),(-550.6,148.6,'l’antenne de l’ouest')):
        L=[(r,x+r*math.cos(f*.3927),y+r*math.sin(f*.3927)) for r in np.arange(4,40,1.5) for f in range(16)];q=next(((u,v,r) for r,u,v in L if not X.eau(u,v) and X.pente(u,v,1)<.22 and X.libre(u,v,1.)),None)
        if q is None: raise SystemExit('ARRET : pas de place pour le relais de '+k)
        z=min(X.sol(q[0]+i,q[1]+j) for i in(-.3,.3) for j in(-.2,.2));cap=round((math.degrees(math.atan2(y-q[1],x-q[0]))-90)%360,1);n+=bool(X.met('s4_relais',q[0],q[1],cap,0,1,True,z=z));S['relais'].append(dict(p=[round(q[0],2),round(q[1],2),round(z,2)],tour=cap,ou=k,loin=round(float(q[2]),1)))
    # 5. la carte au tresor : le tableau de la chapelle, les terres retournees
    c=[q for q in X.C['bat'] if q['n']=='entrepot_lc_chapelle'][0];o=(c['x'],c['y'],c['z'],c['tour']);p=pts(X,c['n']);ok=[(u,v,a) for a,V in((0,(2.85,2.7,2.5)),(180,(-2.85,-2.7,-2.5))) for v in V for u in np.arange(1.6,7.8,.2) if not boite(p,u,v,0,a,(-.95,.95,-.95,.3,.12,2.25)) and not any(abs(monde(o,u,v)[0]-e[0])+abs(monde(o,u,v)[1]-e[1])<1.6 for e in X.O if not e[3].startswith('entrepot'))]
    if not ok: raise SystemExit('ARRET : pas de place pour le tableau dans la chapelle')
    u,v,a=min(ok,key=lambda q:(-abs(q[1]),abs(q[0]-4)));h=p[(abs(p[:,0]-u)<.5)&(abs(p[:,1]-v*.8)<.5)&(abs(p[:,2])<.2)][:,2];z=round(float(np.median(h)),3) if len(h) else 0.;met('s4_tableau',o,u,v,z,a);t=(*monde(o,u,v,z),o[3]+a);S['carte']=dict(p=[*monde(t,0,-.036,1.55),t[3]%360],pied=monde(t,0,-.9,0));print('tableau',round(float(u),1),v,a,'sol',z)
    S['terres']=[]
    for x,y in((-157.5,446.6),(605.,196.5),(192.4,-442.),(-203.3,257.9),(396.1,229.4),(462.2,-116.),(228.2,-185.2),(64.2,427.3),(381.2,-387.1),(57.8,-306.9)):
        if X.libre(x,y,1.6) and not X.eau(x,y): z=X.sol(x,y);n+=bool(X.met('gu_tertre',x,y,round(x*7%360),0,1.15,True,z=z-.02));S['terres'].append([x,y,round(z,2)])
        else: print('terre retournee sautee',x,y)
    assert len(S['terres'])>=6 and len(S['affiches'])>=4
    json.dump(S,open(I+'places4.json','w'),ensure_ascii=False,separators=(',',':'));print('secrets4 :',n,'objets,',len(S['affiches']),'affiches,',len(S['relais']),'relais',[q['loin'] for q in S['relais']],',',len(S['terres']),'terres, refus',X.refus[-3:])
