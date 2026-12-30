"""fait_neuf.py : met la ligne acceptee (ligne.json) et la voie morte dans voies/neuf.json. Part toujours de sauve/neuf.json. Puis branche les fichiers de la chaine (relancable : part de sauve/)."""
import json,os,numpy as np
T='/tmp/claude-0/s/676820219990/scratchpad/equipes/train/';V=T+'../voies/'
if not os.path.exists(T+'ancienne.json'): w=json.load(open(T+'../final/etat/pret/m2_reseau.json'))['W'][0];assert w['nom']=='RAIL' and len(w['P'])==3462;json.dump([[x,-y,h] for (x,y),h in zip(w['P'],w['h'])],open(T+'ancienne.json','w'))
L=json.load(open(T+'ligne.json'))['voie'];A=json.load(open(T+'ancienne.json'));TUN=[[780,938],[2140,2258]];DESSUS=['p13','sud','p2','p76','nord'];MORT=(550,1750)
ARRETS={'VENT-DEBOUT':66,'CLAIR-ALLÉE':414,'BONNE-AFFAIRE':1002,'VERTIGE':1118,'GARE-MINUIT':1700,'TÔLE-FROIDE':1984,"BOTTE-D'OR":2820,'HAUTE-TENSION':3195,'FORT-SILENCE':3362}      # milieu des quais (gares4/POUR_TRAIN.md)
json.dump([[k,*L[m][:2]] for k,m in ARRETS.items()],open(T+'arrets.json','w'),ensure_ascii=False)
q4=lambda P:[[round(v,3) for v in p] for p in [*P[:-1:4],P[-1]]]
n=[w for w in json.load(open(T+'sauve/neuf.json')) if w['genre']!='rail']
json.dump([dict(nom='RAIL',genre='rail',l=3.2,pts=q4(L),tunnels=[[L[a][:2],L[b][:2]] for a,b in TUN],dessus=DESSUS,acier=L[3260][:2]),dict(nom='RAIL_MORT',genre='rail',l=3.2,pts=q4(A[MORT[0]:MORT[1]+1]))]+n,open(V+'neuf.json','w'))
def pose(src,dst,R):
    t=open(T+'sauve/'+src,encoding='utf8').read()
    for a,b in R: assert t.count(a)==1,(src,t.count(a),a[:80]);t=t.replace(a,b)
    open(V+dst,'w',encoding='utf8').write(t)
i=open(T+'sauve/prep.py',encoding='utf8').read();a=i.index("        g=np.load('rail_gare.npy')");b=i.index("\n",a)
pose('prep.py','prep.py',[(i[a:b],"        v.update({k:r[k] for k in('tunnels','dessus','acier') if k in r})      # la voie donne ses hauteurs (x,y,z) : train/fait_neuf.py\n        if r['nom']=='RAIL': v['lignes']=LI"),("'voies ; rail',V[0]['ha'],V[0]['hb'])","'voies ; rail',V[0]['nom'],len(V[0]['pts']))")])
pose('voirie27.js','neuf/voirie27.js',[
 ("c.niveau=abs(e)<2.4||abs(e)<8&&","c.niveau=!c.v.dessus?.includes(w.nom)&&(abs(e)<2.4||abs(e)<8&&"),("&&e<-3);c.cible=null","&&e<-3));c.cible=null"),
 ("for(const w of W){const y=i=>sol0(...w.P[i]),mouille=i=>eau(...w.P[i])>y(i)+.05;","for(const w of W){const TR_=w.rail?[]:W.filter(v=>v.dessus?.includes(w.nom)),/* over the cutting of a railway: metres of void under the road */sur=(i,q)=>TR_.some(v=>{const m=pres(...w.P[i]).find(m=>m.w===v);return m&&m.d<6.8&&v.f[Math.round(m.k)]===0&&w.h[i]-haut(v,m.k)+.33-max(0,m.d-5.6)*.667>q});const y=i=>sol0(...w.P[i]),mouille=i=>eau(...w.P[i])>y(i)+.05;"),
 (";w.tunnels=w.tunnel===false",";if(TR_.length){/* one more bridge, over the cutting only, where the two ways cross */const S_=plages(w,i=>sur(i,1.2),4,i=>sur(i,.9)).filter(([a,b])=>{for(let i=a;i<=b;i++)if(TR_.some(v=>pres(...w.P[i]).some(m=>m.w===v&&m.d<2)))return true});w.ponts=[...w.ponts,...S_].sort((p,q)=>p[0]-q[0]).reduce((L,r)=>{const q=L.at(-1);if(q&&r[0]-q[1]<8/w.ds)q[1]=max(q[1],r[1]);else L.push([...r]);return L},[])}w.tunnels=w.tunnel===false"),
 ("const c=(o.couvert??3.4)+(w.rail?4.7:1.6);","if(w.rail)return[a,b];const c=(o.couvert??3.4)+1.6;"),
 ("if(w.hb!=null)Q.push([w.n-1-e,w.hb],[w.n-1,w.hb]);if(Q.length>2)","/* over the cutting of the railway: 7.6 m above it, the deck is 1.75 thick */for(const c of C)if(c.v.dessus?.includes(w.nom))Q.push([c.i,max(h[c.i],c.z+7.6)]);if(w.hb!=null)Q.push([w.n-1-e,w.hb],[w.n-1,w.hb]);if(Q.length>2)"),
 ("if(f===3)continue;\n    if(f===1&&","if(f===3||w.nom==='RAIL')continue;/* the line of the train: its ground is made after everything (train/terrain.py) */\n    if(f===1&&"),
 ("b=y-TALUS*e*e/(e+.8)","b=y-(w.rail?.667:TALUS)*e*e/(e+.8)"),("y+COUPE*(e-1.7)","y+(w.rail?.667:COUPE)*(e-1.7)")])
o=open(T+'sauve/ouvrages27.js',encoding='utf8').read();a=o.index("const pt=(u,y)=>{const p=a_(r,u);return B.pt(");b=o.index("av=l})}",a)+len("av=l})}")
LIT="""const T_=dans(w,s,'tunnels'),Q=T_?LT:w.nom==='RAIL'?LV:B,an=B=>{const pt=(u,y)=>{const p=a_(r,u);return B.pt(p[0],y===null?(T_||w.nom==='RAIL'?r.o[1]-.36:sol(p[0],p[2])-.03):r.o[1]+y+(abs(u)>1.5?(al()-.5)*.05:0),p[2],r.s[0]*(y===null||abs(u)>1.6?Math.sign(u)*.5:0),.87,r.s[2]*(y===null||abs(u)>1.6?Math.sign(u)*.5:0),p[0]/2,p[2]/2,[.25,abs(u)>1.6?.45:.1,0,0])};return[pt(-2.95,null),pt(-1.75,.09),pt(-1.45,.115),pt(-.4,.085),pt(.4,.085),pt(1.45,.115),pt(1.75,.09),pt(2.95,null)]},l=an(aq&&av?aq:Q);if(av)for(let j=0;j<l.length-1;j++)(aq??Q).i.push(av[j],av[j+1],l[j+1],av[j],l[j+1],l[j]);av=aq&&aq!==Q?an(Q):l;aq=Q})}"""
TET="""const TE=u=>7.3-.667*max(0,abs(u)-5),BU=[h,5,7,9,11.3];/* the raw wall at the gate and its wings, that go down with the bank */for(const[k,sens]of[[a,-1],[b,1]]){const r=cadre(w,k),y=r.o[1],P=tas('maconnerie','kit_moellon'),T=taille(),n=r.d.map(x=>x*sens),at=(u,v,d=0)=>[r.o[0]+r.s[0]*u+n[0]*d,y+v,r.o[2]+r.s[2]*u+n[2]*d],bo=S.slice(1,-1);
   for(let i=0;i<bo.length-1;i++){const p=bo[i],q=bo[i+1];P.quad(at(...p,.35),at(...q,.35),at(q[0],7.3,.35),at(p[0],7.3,.35),n,[.2,.4,0,0],2)}
   for(const s of[-1,1])for(let i=1;i<BU.length;i++){const u=BU[i-1],v=BU[i];P.quad(at(s*u,-1,.35),at(s*v,-1,.35),at(s*v,TE(v),.35),at(s*u,TE(u),.35),n,[.35,.4,0,0],2);T.poutre(at(s*u,TE(u)+.12,0),at(s*v,TE(v)+.12,0),.7,.26,[.1,.2,0,0],2);mur(at(s*u,0,.2),at(s*v,0,.2),y-1,y+TE((u+v)/2))}T.poutre(at(-h,7.42),at(h,7.42),.7,.26,[.1,.2,0,0],2);for(const s of[-1,1])P.quad(at(s*11.3,-1,.35),at(s*11.3,-1,-.6),at(s*11.3,TE(11.3),-.6),at(s*11.3,TE(11.3),.35),r.s.map(x=>x*s),[.35,.4,0,0],2);
   }}else{"""
pose('ouvrages27.js','neuf/ouvrages27.js',[(o[a:b],LIT),("if(!o.piece){let av=null;R.forEach(","if(!o.piece){let av=null,aq=null;const LT=tas('lit'+nom,'dec_ballast'),LV=tas('ballast viaduc'+nom,'dec_ballast');R.forEach("),
 ("mu=w.rail?4.35:2.5,ha=w.rail?3.05:2.35","mu=w.rail?3.4:2.5,ha=w.rail?2.6:2.35"),("  const C=tas('couvercle','terre'),nu=12;","  if(w.rail){"+TET+"const C=tas('couvercle','terre'),nu=12;"),
 ("  const La=tas('lampes','dec_lampe');","  }const La=tas('lampes','dec_lampe');"),
 ("if(w.rail||w.l>9||(p[1]-p[0])*w.ds>62)","if(w.rail||w.l>9||(p[1]-p[0])*w.ds>62||G.pres(...w.P[(p[0]+p[1])>>1]).some(m=>m.w.rail))")])
pose('pose_neuf.py','pose_neuf.py',[
 ("import apres_sol;apres_sol.lisse(HF,K,bs,js(V+'o/m2_reseau.json')['W'],ville=True)","import apres_sol;sys.path.insert(0,S+'train/');import terrain as TT;_w=js(V+'o/m2_reseau.json')['W'];apres_sol.lisse(HF,K,bs,_w[1:],ville=True)"),
 ("bords.trottoirs(P);_M,_gm=bords.murs(P,HF,W)","bords.trottoirs(P);_M,_gm=bords.murs(P,HF,W);_T=TT.murs(P,C,W)"),
 ("_b=bords.pied(_M,","_b=bords.pied(_M+_T,"),
 ("np.savez_compressed(S+'serre/sol_neuf.npz'","np.savez_compressed(os.environ.get('SOL_NEUF') or S+'serre/sol_neuf.npz'"),
 ("br=np.clip(ROU,0,1);K[7]=","TT.taille(HF,_w,z['eau'],np.load(V+'tenu_exact.npz')['pieds'],dit)      # 30 dec. : la nouvelle ligne de train (train/MEMO.md)\nbr=np.clip(ROU,0,1);K[7]="),
 (open(T+'sauve/pose_neuf.py',encoding='utf8').read().split("r0=RS0['W'][0];")[1].split("W=[RAIL]+W+RN['W'][1:]")[0].join(["r0=RS0['W'][0];",""]),"RAIL=RN['W'][0];assert RAIL['nom']=='RAIL';L=RAIL['L']      # ligne ouverte : plus rien de l'ancienne boucle\n"),
 ("CR=[c for c in RS0['croix'] if dans_lieu(c['x'],-c['z'])]","CR=[c for c in RS0['croix'] if dans_lieu(c['x'],-c['z']) and 'RAIL' not in(c['a'],c['b'])]"),
 ("for c in RN['croix']: c=dict(c);c['ka' if c['a']=='RAIL' else 'kb']=vers(c['ka' if c['a']=='RAIL' else 'kb']);CR.append(c)","CR+=RN['croix']"),
 ("AX=np.concatenate([np.array(w['P'])*[1,-1] for w in W]);AL=np.concatenate([np.full(len(w['P']),w['l']/2) for w in W]);AN_=np.concatenate([[int(c) for c in w['f']] for w in W]);","AX,AL,AN_=[np.concatenate(q) for q in zip(*[(p[k],np.full(k.sum(),w['l']/2),c[k]) for w in W for p,c in [(np.array(w['P'])*[1,-1],np.array([int(c) for c in w['f']]))] for k in [c!=2]])];"),
 ("TN=cKDTree(np.concatenate([np.array(w['P'])*[1,-1] for w in RN['W'][1:]]))","TN=cKDTree(np.concatenate([np.array(w['P'])*[1,-1] for w in RN['W'] if not w['rail']]))"),
 ("for n,L in JN['inst'].items():\n    for q in L:\n","MO=np.array([[c['x'],-c['z']] for c in CR if 'RAIL_MORT' in(c['a'],c['b'])]);LT=np.concatenate([np.array(RAIL['P'][a:b+1])*[1,-1] for a,b in RAIL['tunnels']])\nfor n,L in JN['inst'].items():\n    for q in L:\n        if n in('feu_passage','barriere_levante') and np.hypot(*(MO-q[:2]).T).min()<14: continue      # la voie morte n'a plus ni feux ni barrieres\n"),
 ("for w in RN['W'][1:]:\n    if w['genre']=='chemin' or w['l']>6.6: continue","for w in RN['W'][1:]:\n    if w['rail'] or w['genre']=='chemin' or w['l']>6.6: continue"),
 ("        for x in RN['W'][1:]:\n            if x is w or","        for x in RN['W'][1:]:\n            if x is w or x['rail'] or"),
 ("r['tunnels']=[];r['passages']=[[rd(c['x'],2),rd(-c['z'],2)] for c in CR if c.get('passage')]\n","r['tunnels']=[voie[k][:2] for t in RAIL['tunnels'] for k in t];r['boucle']=False;r['passages']=[[rd(c['x'],2),rd(-c['z'],2)] for c in CR if c.get('passage') and 'RAIL' in(c['a'],c['b'])]\n    r['gares']=[dict(nom=n,x=rd(x,1),y=rd(y,1)) for n,x,y in js(S+'train/arrets.json')]\n"),
 ("    for g_ in r['gares']:\n        x,y=T(g_['x'],g_['y']);k=TR.query((float(x),float(y)))[1];q=voie[k];g_['x'],g_['y']=(rd(x,1),rd(y,1)) if math.hypot(q[0]-x,q[1]-y)<4 else (rd(q[0],1),rd(q[1],1))\n",""),
 ("dr=TR.query(a)[0]\n        if dr<5.5:","dr=TR.query(a)[0]\n        if dr<5.5 and RAIL['f'][TR.query(a)[1]]!='2':"),
 ("    ordre=sorted(RN['W'][1:],key=lambda v_:v_['l'])","    for v_ in RN['W'][1:]:\n        if v_['rail']: d.line([p(x,-y) for x,y in v_['P']],fill=(120,104,88),width=int(1.4*e))      # la voie morte\n    ordre=sorted([v_ for v_ in RN['W'] if not v_['rail']],key=lambda v_:v_['l'])"),
])
pose('apres_sol.py','apres_sol.py',[("    n=f['n'].split()[0]\n    return 'route' if","    if f['n']=='ballast viaduc': return      # la ligne du train : son terrain se fait apres (train/terrain.py)\n    n=f['n'].split()[0]\n    return 'route' if")])
print('neuf.json et chaine poses')
