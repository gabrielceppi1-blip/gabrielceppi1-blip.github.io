"""lieu_sf.py : terrain, matieres du sol et objets de SANG-FROID (outils de lieu_vt relus par noms.py, liste d'objets et sous-sol a nous)"""
import noms
_t=noms.lire('lieu_vt.py');_L=_t.split('\n');_i=lambda s:next(k for k,l in enumerate(_L) if l.startswith(s))
_a='\n'.join(_L[:_i('def objets')])
_a=_a.replace(".union(ba['halle'].buffer(5.6,join_style='mitre').buffer(-1).buffer(1))",".union(sh.Point(*W(*PB.JARDIN[:2])).buffer(PB.JARDIN[2]*.93)).union(sh.union_all([sh.LineString(w(P)).buffer(1.15) for P in ALLEES])).union(sh.LineString(w(ALLEE_E)).buffer(1.95,cap_style='flat'))").replace("not in('halle','parking')","!='parking'")
_k=_a.index("    a,b=PB.tourne([(13,-5)]");_e=_a.index('\n',_k);_a=_a[:_k]+"    a,b=PB.tourne([(24.,0.)],*[PB.BAT['aile_c'][q] for q in 'uva'])[0],PB.tourne([(-12.,0.)],*[PB.BAT['maternite'][q] for q in 'uva'])[0];BATS.append(['entrepot_sf_pont',(a[0]+b[0])/2,(a[1]+b[1])/2,ZB['aile_c']+PB.BAT['aile_c']['Z'][2],math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))]);BATS.append(['entrepot_sf_tunnel',PB.TUN[0],PB.TUN[1],ZB['centrale'],PB.TUN[2]])"+_a[_e:]
# le sous-sol : la terre est a plat au-dessus (les dalles la couvrent), creusee dessous
_n="    NIV.clear();";assert _n in _a
_a=_a.replace(_n,"""    X,Y=tunnel_xy(U,V);zp=ZB['centrale']-.17+ZL;plat=1-s01((np.maximum(abs(X-6.5)-6.4,abs(Y+14.5)-10.)-0.)/3.);HB=HB*(1-plat)+zp*plat;CREUX[0]=dedans_tunnel(X,Y,1.45)
    b_=PB.BAT['urgences'];c_,s_=math.cos(math.radians(b_['a'])),math.sin(math.radians(b_['a']));X_,Y_=(U-b_['u'])*c_+(V-b_['v'])*s_,-(U-b_['u'])*s_+(V-b_['v'])*c_;d_=np.maximum(abs(X_)-6.5,abs(Y_+10.4)-3.6);pl=1-s01(np.maximum(d_,0)/16.);HB=HB*(1-pl)+(ZB['urgences']-.17+ZL)*pl      # la cour des ambulances, plate sous l'auvent, puis 16 m de pente douce (7 avant : un talus de 1,6 m au bord de la rue)
    for u_,v_,a_,hx_,hy_ in PARCS: c_,s_=math.cos(math.radians(a_)),math.sin(math.radians(a_));d_=np.maximum(abs((U-u_)*c_+(V-v_)*s_)-hx_,abs(-(U-u_)*s_+(V-v_)*c_)-hy_);amb=(u_,v_)==PARCS[0][:2];pl=1-s01(np.maximum(d_,0)/(7. if amb else 3.));HB=HB*(1-pl)+(ZB['urgences']-.17+ZL+.7 if amb else HB[d_<0].mean())*pl      # les places d'ambulances, en face des urgences : a mi-hauteur, pente douce des deux cotes

"""+_n,1).replace("H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)","H[I0:I1,J0:J1]=np.where(CREUX[0],ZB['centrale']+ZL-4.33,HB-fade*(dR<.5)*(DBM>.8))")
ALLEES=[[(-31,16),(-50,8.5)],[(-31,16),(-38,24)],[(-31,16),(-20,22)],[(-31,16),(-26,3)]]
ALLEE_E=[(4.6,-56.2),(3.4,-41.5),(.8,-27.)]      # l'allee d'honneur : du portail au parvis, entre l'administration et la pharmacie
CREUX=[None]
exec(_a)
def tunnel_xy(U,V): c,s=math.cos(math.radians(PB.TUN[2])),math.sin(math.radians(PB.TUN[2]));return (U-PB.TUN[0])*c+(V-PB.TUN[1])*s,-(U-PB.TUN[0])*s+(V-PB.TUN[1])*c
def dedans_tunnel(X,Y,m): return (X>4-m)&(X<7+m)&(Y>-31.2-m)&(Y<1.2+m)|(X>6)&(X<9.6+m)&(Y>-17-m)&(Y<-12.6+m)
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
# deux parcs de stationnement plats et marques : u, v, angle, demi-longueur, demi-largeur
PARCS=[(-44.,-43.4,0.,6.2,3.1),(38.4,-46.5,26.6,6.2,3.1),(11.4,-34.1,151.6,6.2,1.7),(64.1,-15.8,12.3,5.4,1.8)]      # les deux derniers : les arrets de bus, plats sous le bus
def objets(G):
    """RANGE A LA MAIN (joueur, 28 dec. : « tu surcharges trop, ca fait brouillon ») : une quatre-vingtaine d'objets par ensembles alignes sur les batiments et les rues ; rien de seme"""
    I.clear();ARB.clear();COF.clear();BUI.clear();q=random.Random(12);JU,JV,JR=PB.JARDIN;PO=PB.portes();PLQ=[]
    def dans_(n,o,x,y,a=0,z=None): b=PB.BAT[n];I.append([o,*_w(n,x,y),z,round((a+b['a'])%360,1)])
    def pos(o,u,v,a): I.append([o,u,v,None,a])
    def pres(u0,v0,a0,o,x,y,a=0): u,v=PB.tourne([(x,y)],u0,v0,a0)[0];I.append([o,u,v,None,round((a+a0)%360,1)])
    # URGENCES : deux ambulances sous l'auvent, entre les deux portes ; quatre autres dans leurs places, en face
    [dans_('urgences',o,x,-10.4,90) for o,x in(('sf_ambulance',-1.4),('sf_ambulance',1.4))]
    CAR=(('sf_ambulance','sf_ambulance','sf_ambulance',None),('auto2_citadine_epave','auto2_berline_epave',None,'auto2_citadine_epave'))
    for (u,v,a,hx,hy),L in zip(PARCS,CAR): pos('sf_places',u,v,a);[o and pres(u,v,a,o,-4.2+2.8*i,.0,90) for i,o in enumerate(L)]
    pos('vt_haie3',-50.,-48.6,0);pos('vt_haie3',-38.,-48.6,0)
    # PARVIS : une allee centrale libre, deux rangees de bacs et de bancs, deux haies ; kiosque et plan au bord
    for s in(-1,1): [dans_('coeur',o,s*6.6,y,s*-90) for o,y in(('vt_bac',-19.),('vt_banc',-22.),('vt_bac',-25.),('vt_banc',-28.))];dans_('coeur','vt_haie2',s*10.6,-21.5,90)
    dans_('coeur','vt_kiosque',-14.6,-27.5,0);dans_('coeur','sf_totem',4.8,-31.4,0);pos('vt_potelets',5.4,-23.5,-8.1);pos('vt_potelets',-2.6,-22.4,-8.1)
    pos('vt_bus',11.4,-34.1,151.6)
    # L'ENCEINTE : un mur bas a piliers suit le terrain ; quatre portails sur les rues, celui des pietons au bout de l'allee d'honneur
    EN=[(-70,42),(-70,-36),(-64.5,-45.5),(-55,-51.6),(-44,-53.4),(50.6,-53.4)],[(94.4,-30.4),(94.4,-9),(80,10.5),(47.5,13.4),(46.6,50),(38.5,65),(28,73),(-48,73),(-54.3,64),(-55.5,60),(-70,42)]
    PT=[('sf_portail_u',-70.,-31.36,4.8),('sf_portail',-18.64,-53.4,4.8),('sf_portail',25.18,-53.4,4.8),('sf_portail',-62.06,51.85,4.8),('sf_portail_e',4.4,-53.4,3.4),(None,-70,8,1.6),(None,94.4,-22,2.2),(None,47.1,30,1.6),(None,-12,73,1.6)]
    for L_ in EN:
        for a,b in zip(L_,L_[1:]):
            D_=math.dist(a,b);e=((b[0]-a[0])/D_,(b[1]-a[1])/D_);an=math.degrees(math.atan2(e[1],e[0]));T_=[]
            for n,u,v,h in PT:
                s=(u-a[0])*e[0]+(v-a[1])*e[1];d=abs(-(u-a[0])*e[1]+(v-a[1])*e[0])
                if d<.6 and 0<s<D_: T_.append((s-h,s+h));n and pos(n,a[0]+e[0]*s,a[1]+e[1]*s,an)
            x=0.
            for t0,t1 in sorted(T_)+[(D_,D_)]:
                l=t0-x
                if l>2.3:
                    m=max(1,math.ceil(l/4.-1e-6));p=l/m;i=max(i for i,g in enumerate((4.,3.6,3.2,2.8)) if g>=p-.02 or i==0)
                    for j in range(m): s=x+(j+.5)*p;pos('sf_clos%d'%i,a[0]+e[0]*s,a[1]+e[1]*s,an)
                elif l>.5: print('trou de cloture',a,b,round(l,2))
                x=t1
    # JARDIN : le bassin, quatre bancs qui le regardent, quatre bacs aux coins
    I.append(['sf_bassin',JU,JV,None,24]);[pres(JU,JV,24,'vt_banc',x,s*4.5,0 if s>0 else 180) for x in(-1.7,1.7) for s in(-1,1)];[pres(JU,JV,24,'vt_bac',x,y,0) for x in(-5.2,5.2) for y in(-3.6,3.6)]
    # PAVILLON DES ENFANTS, ECOLE
    [dans_('enfants',o,12.*math.cos(math.radians(d)),12.*math.sin(math.radians(d)),d-90) for o,d in(('vt_banc',195),('vt_banc',285),('vt_velos',105))]
    [dans_('ecole',o,x,-6.7,a) for o,x,a in(('vt_banc',0.,180),('vt_velos',4.4,0),('vt_velos',8.2,0))]
    # NORD : le camion du linge et ses chariots, les bancs de l'aile ancienne, l'oxygene de la centrale
    pos('fourgon',-28.8,54.8,88.);dans_('lingerie','vt_poubelles',5.6,6.1,0)
    [dans_('ancienne',o,x,-6.6,180) for o,x in(('vt_banc',-2.4),('vt_banc',12.),('vt_bac',-13.6),('vt_bac',8.4))];[dans_('centrale','sf_haut',10.6,y,90) for y in(-4.6,4.6)]
    # CAFETERIA : la terrasse, trois tables a parasol en ligne ; labo, maternite, administration, pharmacie : deux bacs de chaque cote de la porte
    [dans_('cafeteria','vt_terrasse',x,-10.6,0) for x in(-6.2,-2.7,.8)];[dans_('labo','vt_bac',x,-7.2,0) for x in(-2.4,2.4)] if 0 else None;dans_('labo','vt_poubelles',-7.4,7.1,0)
    [dans_('maternite','vt_bac',x,-7.2,0) for x in(-9.6,-2.4)];[dans_('admin','vt_bac',x,6.2,0) for x in(-3.,3.)];[dans_('pharmacie','vt_bac',x,-5.8,0) for x in(-3.2,3.2)]
    pres(66.,-19.8,12.3,'vt_bus2',-1.,4.3)
    # GARAGE et PARKING : chacun dans sa place
    for x,n,a in((-5.2,'sf_ambulance',-90),(5.2,'sf_ambulance',-90)): dans_('garage',n,x,-.4,a,ZB['garage'])
    c,b='auto2_citadine_epave','auto2_berline_epave';P_=[(-9.475+2.65*i) for i in range(10)]
    for k,i,y,n in((0,0,-9.5,c),(0,1,-9.5,b),(0,3,-9.5,'sf_ambulance'),(0,6,-9.5,c),(0,9,-9.5,b),(1,2,-9.5,b),(1,3,-9.5,c),(1,7,-9.5,c),(1,2,1.,c),(1,5,1.,b),(2,1,-9.5,b),(2,6,-9.5,c)): dans_('parking',n,P_[i],y,90,ZB['parking']+PB.BAT['parking']['Z'][k])
    # passages pietons, en travers de la rue
    [pos('vt_passage',u,v,a) for u,v,a in((1.,-26.5,81.9),(-33.,47.75,104.),(15.4,39.6,28.8))]
    X0=lambda u,v:tunnel_xy(np.array(u),np.array(v))
    def lib(u,v,m,rue=.5,mur=.4):
        x,y=X0(u,v)
        return PB.drue(np.array(u),np.array(v))>rue and min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(n))) for n in PB.BAT)>mur and all(math.hypot(u-o[1],v-o[2])>m+(PB.HAUTS.get(o[0],(.8,.8))[0]*.85) for o in I if o[3] is None and o[0]!='vt_passage') and all(math.hypot(u-a,v-b)>1.9 for a,b in PO) and math.hypot(u-JU,v-JV)>JR-.6 and not(.6<x<13. and -26<y<-6)
    for P,w in PB.RUES:       # lampadaires, plaques et grilles
        s=6.;P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=0
        while s<d[-1]-3:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b_=f(s-.5),f(s+.5);n=np.array([-(b_-a)[1],(b_-a)[0]]);c_=f(s)+n*(w+.7)*(1 if k%2 else -1);lib(*c_,1.2,.3) and I.append(['vt_lampadaire',*c_,None,math.degrees(math.atan2(n[1],n[0]))]);g=f(s+5.)+n*w*(-.35 if k%2 else .3);PLQ.append(['vt_plaque',*g,None,k*37%360]);g=f(s+9.)+n*(w-.32)*(1 if k%3 else -1);PLQ.append(['vt_grille',*g,None,math.degrees(math.atan2(n[1],n[0]))+90]);k+=1;s+=17.
    I.extend([q_ for q_ in PLQ if all(math.hypot(q_[1]-o[1],q_[2]-o[2])>1.7+PB.HAUTS.get(o[0],(.4,.4))[0] for o in I) and lib(q_[1],q_[2],.5,-9,.3)])
    # ARBRES en alignement : un tous les 9 m le long des rues, un anneau autour du jardin
    ES=('arbre_erable','arbre_hetre','arbre_erable','arbre_bouleau');T=[]
    def arbre(u,v,rue=1.6,mur=3.4):
        if len(T)<34 and bool(PB.coeur(G,np.array(u),np.array(v))) and all(math.hypot(u-a,v-b)>6.4 for a,b in T) and lib(u,v,1.7,rue,mur) and float(droutes(G,*W(np.array(u),np.array(v))))>6.2 and not bool(dedans(PB.PLACE,np.array(u),np.array(v))): T.append((u,v));ARB.append([ES[len(T)%4],u,v,round(q.uniform(0,360))])
    for d in range(0,360,45): arbre(JU+10.4*math.cos(math.radians(24+d)),JV+10.4*math.sin(math.radians(24+d)))
    for P,w in PB.RUES:
        P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for s in np.arange(4.5,d[-1]-2,9.):
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b_=f(s-.5),f(s+.5);n=np.array([-(b_-a)[1],(b_-a)[0]])
            for e in(-1,1): arbre(*[float(z) for z in f(s)+n*e*(w+2.3)])
    for n,k in(('coeur',2),('aile_a',1),('aile_b',3),('aile_c',2),('ancienne',1),('ecole',2),('parking',1),('enfants',1)): COF.append((*_w(n,0.,0.),ZB[n]+PB.BAT[n]['Z'][k]))
def empreinte(): X,Y=tunnel_xy(U,V);return np.minimum(DBM,np.maximum(abs(X-6.5)-6.8,abs(Y+14.5)-10.5))
