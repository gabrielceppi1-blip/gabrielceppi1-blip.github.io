import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v27/plan/outils')
from plan import *
from shapely.strtree import STRtree
from scipy.ndimage import label
R={}
def nom(b): return f"{b['n']}({b['lieu'][:10]} {b['x']:.0f},{b['y']:.0f})"
# 1 emprises
G=[b for b in BAT];T=STRtree([b['poly'] for b in G]);ch=[]
for i,b in enumerate(G):
    for j in T.query(b['poly']):
        if j<=i: continue
        c=G[j];a=b['poly'].intersection(c['poly']).area
        if a<.15: continue
        if b.get('ens') and b.get('ens')==c.get('ens') and b['lieu']==c['lieu']: continue
        if (b['n'] in SOLS)!=(c['n'] in SOLS) and b['lieu']==c['lieu'] and not any(k['n'].startswith(('cour_fer','parc_','aire','stade')) for k in(b,c)): continue
        if any(k['n'].startswith('grue_quai') for k in (b,c)) and b['lieu']=='PORT-ROUILLE' and any(k['n'].startswith(('cargo','navire','quai_ind')) for k in (b,c)): continue
        ch.append(f"{nom(b)} x {nom(c)} {a:.0f} m2")
R['emprises']=ch
# 2 routes, rails, eau
LR=[(v,LineString(v['P']).buffer(v['l']/2+.4)) for v in VOIES];RL=unary_union([LineString(RP[max(i-1,0):i+2]).buffer(2.9) for i in range(0,len(RP),1) if not TUN[i]])
r=[]
for b in G:
    if b['n'] in('barrage_malrive','abri_peche','phare_pet'):continue
    for v,p in LR:
        a=b['poly'].intersection(p).area
        if a>.3 and not(b['n'] in('cour_acierie_ind','cour_camp_ind','cour_port_ind') and v['g']!='rail'): r.append(f"{nom(b)} sur {v['n']} {a:.0f}")
    a=b['poly'].intersection(RL).area
    if a>.3 and b['n'] not in('verriere_quais',): r.append(f"{nom(b)} sur RAIL {a:.0f}")
    if not b['mer']:
        if not cote.contains(b['poly']): r.append(nom(b)+' hors terre')
        if any(b['poly'].intersects(L) for L in LAC) or b['poly'].distance(LineString(riv))<7: r.append(nom(b)+' dans eau')
R['voies']=r
# rail / route tres proches sans croiser
q=[]
for v,p in LR:
    a=p.intersection(RL)
    for g in getattr(a,'geoms',[a]):
        if g.area>90: q.append(f"{v['n']} longe le rail vers {g.centroid.x:.0f},{g.centroid.y:.0f} ({g.area:.0f} m2)")
R['rail_route']=q
# 3 pentes
def pente(P,zz): return np.abs(np.diff(zz))/np.maximum(np.hypot(*np.diff(P,axis=0).T),.1)
R['pentes']={v['n']:round(float(pente(v['P'],v['z']).max()*100),1) for v in VOIES};R['pentes']['RAIL']=round(float(np.abs(np.diff(np.r_[RZ,RZ[0]])).max()/2*100),1)
P=RP;d1=np.roll(P,-6,0)-P;d2=P-np.roll(P,6,0);ang=np.abs((np.arctan2(d1[:,1],d1[:,0])-np.arctan2(d2[:,1],d2[:,0])+np.pi)%(2*np.pi)-np.pi);ray=12/np.maximum(ang,1e-6);R['rail_rayon_mini']=[round(float(ray.min())),P[ray.argmin()].round().tolist(),int((ray<45).sum()*2)]
# 4,5,6 liaisons
U=unary_union([LineString(v['P']).buffer(1.8) for v in VOIES if v['g']!='chemin']);R['reseau_routes_en_morceaux']=len(getattr(U,'geoms',[U]))
t={}
C_={k['id']:unary_union([b['poly'] for b in BAT if b['lieu']==k['id']]).convex_hull.centroid.coords[0] for k in Q}
for k in Q:
    e=unary_union([b['poly'] for b in BAT if b['lieu']==k['id']]).convex_hull;c=np.array(e.centroid.coords[0]);k['cc']=tuple(c)
    near=sorted((round(float(np.hypot(*(c-np.array(C_[o['id']])))/5)),o['id']) for o in Q if o is not k)[:3]
    t[k['id']]=dict(route=round(e.distance(U)),rail=round(e.distance(LineString(RP))),rail_centre=round(float(np.hypot(*(RP-c).T).min())),voisins=near)
R['quartiers']=t
# 9 a pied
gz=np.gradient(z);pen=np.degrees(np.arctan(np.hypot(gz[0],gz[1])));sec=terre&(~masque(unary_union(LAC)))
occ=np.zeros(z.shape,bool);R['pente_sup_40_pct']=round(float((pen[sec]>40).mean()*100),2)
_l,_n=label((pen>40)&sec&~dur);_t=np.bincount(_l.ravel())[1:];R['raides_restants']=[(int(_t[i]),int(gx[_l==i+1].mean()),int(gy[_l==i+1].mean())) for i in np.argsort(-_t)[:8]];R['pente_sup_40_hors_falaises_pct']=round(float((pen[sec&~dur]>40).mean()*100),2);ok=sec&(pen<=40);lab,n=label(ok|masque(LineString(riv).buffer(7))|masque(unary_union([LineString(v['P']).buffer(3) for v in VOIES])));iz=lambda x,y:(int(round(y))-Y0,int(round(x))-X0)
m0=np.bincount(lab[lab>0]).argmax();R['a_pied']={k['id']:bool((lab[iz(*C_[k['id']])[0]-12:iz(*C_[k['id']])[0]+12,iz(*C_[k['id']])[1]-12:iz(*C_[k['id']])[1]+12]==m0).any()) for k in Q};
R['sommets']={c[0]:[round(float(z[iz(c[1],c[2])]),1),bool((lab[iz(c[1],c[2])[0]-4:iz(c[1],c[2])[0]+5,iz(c[1],c[2])[1]-4:iz(c[1],c[2])[1]+5]==m0).any()),round(float(np.percentile(pen[(np.hypot(gx-c[1],gy-c[2])<c[4])],98)))] for c in COLLINES}
rz_=[(lab==i).sum() for i in range(1,n+1)];R['poches']=[int(v) for v in sorted(rz_)[::-1][1:5]]
xs,ys=np.where((pen>40)&sec);big,nb=label((pen>40)&sec);tail=np.bincount(big.ravel())[1:];o=np.argsort(-tail)[:9];R['falaises']=[(int(tail[i]),int(gx[big==i+1].mean()),int(gy[big==i+1].mean())) for i in o]
# cote droite, sens et taille des quartiers
def droits(P,tol=2.5):
    o=[];i=0;n=len(P)
    while i<n-2:
        j=i+2
        while j+1<n:
            a,b=P[i],P[j+1];d=(b-a)/max(np.hypot(*(b-a)),1e-6);e=np.abs((P[i:j+2]-a)@np.array([-d[1],d[0]])).max()
            if e>tol: break
            j+=1
        o.append((float(np.hypot(*(P[j]-P[i]))),P[i].round().tolist(),P[j].round().tolist()));i=max(j,i+1)
    return o
Lc=droits(np.array(spline(np.array(grande.exterior.coords)[:-1],True,3)));R['cote']=dict(longueur=round(grande.exterior.length),plus_long_bord_droit=round(max(a[0] for a in Lc)),ou=max(Lc)[1:],part_de_bords_droits_plus_60m=round(sum(a[0] for a in Lc if a[0]>60)/grande.exterior.length*100,1),rondeur=round(4*math.pi*grande.area/grande.exterior.length**2,3),part_du_rectangle=round(cote.area/((cote.bounds[2]-cote.bounds[0])*(cote.bounds[3]-cote.bounds[1])),2))
for v in VOIES:
    m=max(droits(v['P'],1.6)+[(0,0,0)])
    if m[0]>90 and v['g']!='chemin': R.setdefault('routes_droites',[]).append((v['n'],round(m[0]),m[1]))
S_={};T_a={}
for k in Q:
    B=[b for b in BAT if b['lieu']==k['id'] and b['n'] not in('loge_ile',)];S_[k['id']]=round(unary_union([b['poly'].buffer(14) for b in B]).buffer(10).buffer(-16).area)
    w=np.array([b['poly'].area for b in B]);an=np.radians([b['tour']*4 for b in B]);T_a[k['id']]=round((math.degrees(math.atan2((w*np.sin(an)).sum(),(w*np.cos(an)).sum()))/4)%90)
R['taille_quartiers']=dict(sorted(S_.items(),key=lambda t:-t[1]));R['ecart_taille']=round(max(S_.values())/min(S_.values()),1);R['sens']=T_a
R['meme_sens_max']=max(sum(min(abs(a-b),90-abs(a-b))<=6 for b in T_a.values()) for a in T_a.values())
if __name__=='__main__':
    for k,v in R.items():
        if isinstance(v,list): print('##',k,len(v),'\n  '+'\n  '.join(map(str,v[:45])))
        else: print('##',k,json.dumps(v,ensure_ascii=False))
