"""prep.py : neuf.json + base.npz -> t/H0.f32, t/eau.f32, t/voies.json (avec les pylones, a l'ecart des routes et des lieux)"""
from bases import *
from scipy.spatial import cKDTree
z=np.load('base.npz');H=z['H'];E=z['eau'];bs=z['bs'];H.astype('<f4').tofile('t/H0.f32');e=np.where(E>0,E,0).astype('f4');e=np.where((H>.3)&(E<=0),-1e9,e);e.astype('<f4').tofile('t/eau.f32')
R=json.load(open('neuf.json'));PV=json.load(open(S+'terrain3/travail/voies.json'));DL=edt(~bs)
q=np.concatenate([np.array(r['pts'])[:,:2] for r in R]);K=cKDTree(q);LI=[]
for li in PV[0]['lignes']:
    o=[]
    for x,y,h in li:
        x,y=map(float,TS.T(x,y))
        if math.hypot(x-JX,y-JY)>JR+250: continue
        b=None
        for r in range(0,90,5):
            for a in range(max(1,r)):
                g=a*2*math.pi/max(1,r);u,v=x+r*math.cos(g),y+r*math.sin(g)
                if K.query((u,v))[0]>13 and at(DL,u,v)>9 and at(H,u,v)>1.5 and at(E,u,v)<=0 and all(math.hypot(u-c[0],v-c[1])>45 for c in o): b=(u,v);break
            if b: break
        if b: o.append([round(b[0],1),round(b[1],1),round(float(at(H,*b)),2)])
    LI.append(o);print('ligne',len(li),'->',len(o))
V=[]
for r in R:
    v=dict(genre=r['genre'],nom=r['nom'],l=r['l'],pts=r['pts'],pente=.05 if r['genre']=='rail' else .13 if r['genre']=='chemin' or r['l']<6.2 else .10,vide=4.4 if r['genre']=='rail' else 9. if r['l']>9 else 7.,tunnel=False if r['genre']!='rail' else False)
    for k in('ha','hb'):
        if k in r: v[k]=r[k]
    if r['genre']=='rail':
        g=np.load('rail_gare.npy');J=json.load(open(S+'serre/etat_31/pret/m2_reseau.json'))['W'][0];p=np.stack(TS.T(*(np.array(J['P'])*[1,-1]).T),1);h=np.array(J['h']);t=cKDTree(p);v['ha']=round(float(h[t.query(r['pts'][0])[1]]),3);v['hb']=round(float(h[t.query(r['pts'][-1])[1]]),3);k=min(range(len(r['pts'])),key=lambda i:math.hypot(r['pts'][i][0]-285,r['pts'][i][1]-452));v['acier']=[r['pts'][k][0],r['pts'][k][1]];v['lignes']=LI
    V.append(v)
if os.environ.get('REMPLIT'):
    import glob
    for a in [a for f in sorted(glob.glob(S+'remplit/*/acces.json')) for a in json.load(open(f))]: V.append(dict(genre='chemin' if a['nom'].startswith('sentier') else 'route',nom=a['nom'],l=a.get('l',4.5),pts=a['pts'],pente=.13,vide=7.,tunnel=False,hb=a.get('hb') or round(float(at(H,*a['pts'][-1])),2)))
for v in V:      # les petites liaisons : la grande route passe a une hauteur que la liaison peut rejoindre
    if not(v['nom'][0]=='p' and v['nom'][1:].isdigit()) or 'ha' not in v: continue
    q=np.array(v['pts']);L=float(np.hypot(*np.diff(q,axis=0).T).sum())
    if L>75: continue
    e=q[-1];b=None
    for w in V:
        if w is v or w['genre']=='rail': continue
        d=np.hypot(*(np.array(w['pts'])-e).T).min()
        if d<2.5 and (b is None or d<b[0]): b=(d,w)
    if b: g=.12*max(1.,L-b[1]['l']/2-2);b[1].setdefault('ancres',[]).append([*e.tolist(),round(v['ha']-g,2),round(v['ha']+g,2)])
for v in V:      # p24 (nord de BETON-FRAIS) monte du rail a la route du nord en 27 m : la route du nord passe un peu plus bas la
    if v['nom']=='nord': e=[w for w in V if w['nom']=='p24'][0]['pts'][-1];v.setdefault('ancres',[]).append([*e,0.,39.4])
V.sort(key=lambda v:(v['genre']!='rail',-v['l'],v['nom'].startswith('p')));json.dump(V,open('t/voies.json','w'));print(len(V),'voies ; rail',V[0]['ha'],V[0]['hb'])
