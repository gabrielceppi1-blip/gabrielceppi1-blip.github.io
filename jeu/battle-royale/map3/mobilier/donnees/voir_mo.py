"""voir_mo.py <pret> LIEU sortie.jpg vue… : le lieu pose, ses vraies hauteurs, notre mobilier (visionneuse). vue = ciel | obj:NOM:rang:recul[:angle] | axe:numero:depart[:cote] | xy:x,y,h,x,y,h"""
import sys,subprocess;from commun_mo import *;import un_sol as US;from PIL import Image
PR,nom,sortie=sys.argv[1:4];D=Q+'mobilier/';E=Etat(PR);C=json.load(open(E.PR+'m2_carte.json'))['inst'];DOS={'VERTIGE':('rue29','plan_vt'),'SANG-FROID':('hopital29','plan_sf')}
if ',' in nom: E.noms['ICI']=tuple(map(float,nom.split(',')));nom='ICI'
L=E.lieu(nom,125);x0,y0=L.c;F=[];Z=30.;AX=plan(*DOS[nom]) if nom in DOS else []
for f in E.V:
    if f['m'] not in('sol_asphalte','sol_trottoir','sol_paves_place','sol_bordure','sol_gravier','sol_paves') or (L.nappes and f.get('lieu')!=nom and not f['n'].startswith('chaussee route')): continue
    a,z=f['mn'],f['sz']
    if a[0]>x0+130 or a[0]+z[0]<x0-130 or a[2]>-y0+130 or a[2]+z[2]<-y0-130: continue
    p,x=E.lit(f);q=np.frombuffer(E.B,'i1',f['nv']*4,f['q']).reshape(-1,4)[:,:3]/127.;u=np.frombuffer(E.B,'<f4',f['nv']*2,f['u']).reshape(-1,2);F.append(dict(m=dict(sol_gravier='sol_asphalte',sol_paves='sol_paves_place').get(f['m'],f['m']),p=p,q=q,u=u,x=x))
US.modele(F,D+'essai/sol_mo','sol_mo',x0,y0,H=E.H,bord=125,vert=U_([L.sol,L.rue]) if L.nappes else None)
V=[];gz=lambda x,y:haut(E,L,x,y)+Z
GE=np.array([o[:2] for n,q in C.items() if n.startswith('mo_') and not re.search('egout|grille|fils|affiche',n) for o in q]+[q[1:] for q in L.fixe]).reshape(-1,2)
def clair(c,o): return np.hypot(*(GE-np.array(c)).T).min()>2.6 and dmin(L.tm,sh.Point(c))>.9 and dmin(L.to,sh.Point(c))>.8 and dmin(L.tm,sh.LineString([c,o]))>.12
for v in sys.argv[4:]:
    k,*r=v.split(':')
    if k=='ciel': V.append(((x0,y0-95,gz(x0,y0)+118),(x0,y0-6,gz(x0,y0)),62));continue
    if k=='xy': r=[float(q) for q in r[0].split(',')];V.append(((r[0],r[1],gz(r[0],r[1])+r[2]),(r[3],r[4],gz(r[3],r[4])+r[5]),70));continue
    if k=='axe':
        a,w=AX[int(r[0])];s=float(r[1]);g=float(r[2]) if len(r)>2 else 1.;p,q=a.interpolate(s),a.interpolate(min(a.length,max(0,s+24*(1 if g>0 else -1))));V.append(((p.x,p.y,gz(p.x,p.y)+1.75),(q.x,q.y,gz(q.x,q.y)+1.6),74));continue
    o=C['mo_'+r[0]][int(r[1])];d=float(r[2]);b=None;f0=math.radians(o[3]-90)
    for an in([float(r[3])] if len(r)>3 else(18,-18,32,-32,46,-46,60,-60,80,-80,5)):
        for e in(d,d*.75):
            u=np.array([math.cos(f0+math.radians(an)),math.sin(f0+math.radians(an))]);c=np.array(o[:2])+u*e
            if clair(c,o[:2]):
                fond=next((t for t in range(2,46,3) if dmin(L.tm,sh.Point(np.array(o[:2])-u*t))<.5),46)
                if b is None or fond>b[0]: b=(fond,c)
                break
    if b is None: print('pas de vue pour',v);continue
    c=b[1];V.append(((c[0],c[1],gz(*c)+1.75),(o[0],o[1],o[2]+Z+1.75),72))
m=['sol_mo:sol_mo:near:0,0,%g,0'%Z];DI=[D+'essai',D+'pret'];pres=lambda x,y:min(math.hypot(x-v[0][0],y-v[0][1]) for v in V if v[0][2]-Z<gz(x0,y0)-Z+50) if any(v[0][2]<gz(x0,y0)+50 for v in V) else 99
for n,q in C.items():
    if re.match(r'(ml_|sf_m_|er_(range|table|four|tapis|panier_mur)|cl_(lit|table|chaise|basse|etag)|arbre|sapin|pin|buisson|rocher|souche|fleur)',n): continue
    for o in q:
        if math.hypot(o[0]-x0,o[1]-y0)>135: continue
        A=E.asset(n)
        if not A: continue
        b,d=os.path.basename(A[0])[:-5],os.path.dirname(A[0]);p=pres(o[0],o[1]);mo=n.startswith('mo_')
        if p>85 and not n.startswith(('entrepot','mo_')) and 'ciel' not in sys.argv[4:]: continue
        if d not in DI: DI.append(d)
        m.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(b,n,'near' if p<48 or '_mur' in n or (mo and p<70) else 'moyen',o[0]-x0,o[1]-y0,o[2]+Z,o[3]))
# an image or a level that lacks kills the viewer without a word: those objects are left out and named
for v in {v for k in json.load(open(D+'essai/sol_mo.json'))['mats'].values() for v in k.values() if isinstance(v,str)}:
    if any(os.path.exists(d+'/'+v) for d in [D+'essai',Q+'batir/vue/img']): continue
    f=[f for p in(Q+'*/essai/vue/',Q+'*/*/',Q+'*/*/*/',Q+'*/*/*/*/','/home/user/gabrielceppi1-blip.github.io/fichiers/photos/*/') for f in glob.glob(p+v)[:1]]
    if f: Image.open(f[0]).save(D+'essai/'+v);print('sol',v,f[0][len(Q):])
    else: rg=np.random.default_rng(1).normal(0,7,(256,256,1));Image.fromarray(np.clip(np.array(dict(sol_asphalte=(92,90,88),sol_trottoir=(150,144,134),sol_paves_place=(140,126,110),sol_bordure=(176,172,164)).get(v[:-9],(96,112,58)))+rg,0,255).astype('u1')).save(D+'essai/'+v);print('sol',v,'aplat')
_j={};dehors=set();ok=[];DX=DI+[Q+k for k in('transport/pret','batir/pret','batir/vue/img','rue/neuf','manoir/pret','vertige/pret','beton/pret','temoin/pret','temoin29/essai','final/etat/pret')]+['/home/user/gabrielceppi1-blip.github.io/fichiers/photos/nature'];IX={q[0] for q in json.load(open(Q+'final/fichiers.json'))};vu_={}
for q in m:
    b,n,l,p=q.split(':');f=next((d+'/'+b+'.json' for d in DX if os.path.exists(d+'/'+b+'.json')),None)
    if f not in _j: _j[f]=json.load(open(f)) if f else {}
    a=(_j[f].get('assets') or {}).get(n)
    if a and l not in a['parts']: l='near' if 'near' in a['parts'] else None
    if (f,n) not in vu_:
        im=[v for u in({w['m'] for w in a['parts'].get('near',[])} if a else()) for v in(_j[f]['mats'].get(u) or {}).values() if isinstance(v,str)];vu_[f,n]=bool(a) and all(v in IX or any(os.path.exists(d+'/'+v) for d in DX) for v in im)
    if vu_[f,n] and l: ok.append(':'.join((b,n,l,p)))
    else: dehors.add(n)
m=ok;print('laisses dehors',sorted(dehors)[:20]);W,H=int(os.environ.get('L',760)),int(os.environ.get('H',475))
def tire(m): return subprocess.run(['node',Q+'batir/vue/photo.cjs',D+'essai/_v.jpg',';'.join(m),';'.join('%.2f,%.2f,%.2f>%.2f,%.2f,%.2f,%g'%(c[0]-x0,c[1]-y0,c[2],t[0]-x0,t[1]-y0,t[2],f) for c,t,f in V),str(W),str(H),'-0.55,-0.7,0.5'],env=dict(os.environ,DOS=','.join(DI+[Q+k for k in('transport/pret','batir/pret','batir/vue/img','rue/neuf','manoir/pret','vertige/pret','beton/pret','temoin/pret','temoin29/essai','final/etat/pret')]+['/home/user/gabrielceppi1-blip.github.io/fichiers/photos/nature'])),capture_output=True,text=True)
for essai in(m,[q for q in m if re.search(':(entrepot|mo_|sol_mo|vt_|tv_|gm_)',q)],[q for q in m if re.search(':(entrepot|mo_|sol_mo)',q)],[q for q in m if re.search(':(mo_|sol_mo)',q)]):
    r=tire(essai)
    if glob.glob(D+'essai/_v*.jpg'): break
    print('echec avec',len(essai),[l[:260] for l in(r.stdout+r.stderr).split('\n') if re.search('rror|ERR|E2BIG',l)][:3])
I=[Image.open(f) for f in(D+'essai/_v_%d.jpg'%k for k in range(len(V))) if os.path.exists(f)] or ([Image.open(D+'essai/_v.jpg')] if os.path.exists(D+'essai/_v.jpg') else [])
if len(I)<len(V): print('RATE',nom,len(I),(r.stdout+r.stderr)[:300],'…',(r.stdout+r.stderr)[-500:])
if I: O=Image.new('RGB',(W*2,H*-(-len(I)//2)));[O.paste(i,(k%2*W,k//2*H)) for k,i in enumerate(I)];O.save(sortie,quality=88)
[os.remove(f) for f in glob.glob(D+'essai/_v*.jpg')];print(nom,len(I),'vues',len(m),'objets')
