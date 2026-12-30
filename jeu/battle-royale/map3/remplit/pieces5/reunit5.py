"""reunit5.py : c.json (corrige.py) + poses_avant5.json -> vie4/poses.json et vie4/ote_bat.json (meubles de l'equipe batiments que pose_vie4.py enterre)"""
import json,os,collections
I=os.path.dirname(os.path.abspath(__file__))+'/';V=I+'../vie4/';c=json.load(open(I+'c.json'));maison=lambda b,a:b[0]=='entrepot_qt_cave' and a[3]>25 and a[0] in('dt_fut_b','tf_caisse_p','nu_coffre_out','sf_m_laveuse')      # ces etages sont une maison
c['neufs']=[[b,t,o] for b,t,o in c['neufs'] if not any(maison(b,a) for a in o)];A=json.load(open(I+'poses_avant5.json'));ga={(a[0],*a[1:4]) for _,_,o in c['gardes'] for a in o};S=[]
for b,l in A:
    if b[0]=='entrepot_vd_pompiers': continue
    S.append([b,[[g,k] for g,o in l for k in [[a for a in o if (a[0],*a[1:4]) in ga and not maison(b,a)]] if k]])
D={(b[0],*[round(v,1) for v in b[1:3]]):l for b,l in S}
for b,_,o in c['neufs']:
    if b[0]=='entrepot_vd_pompiers': continue
    k=(b[0],*[round(v,1) for v in b[1:3]])
    if k not in D: D[k]=[];S.append([b,D[k]])
    D[k].append(['p0',o])
S=[x for x in S if x[1]];n=lambda S:sum(len(o) for _,l in S for _,o in l)
assert n(S)==sum((a[0],*a[1:4]) in ga and not maison(b,a) for b,l in A if b[0]!='entrepot_vd_pompiers' for _,o in l for a in o)+sum(len(o) for b,_,o in c['neufs'] if b[0]!='entrepot_vd_pompiers')
for f,d in(('poses.json',S),('ote_bat.json',c['ote_bat']+(json.load(open(I+'fin.json'))['ote_bat'] if os.path.exists(I+'fin.json') else []))): json.dump(d,open(V+f+'.tmp','w'),separators=(',',':'));os.replace(V+f+'.tmp',V+f)
print(c['vus'],'batiments vus sur',c['sur'],'; objets',n(A),'->',n(S),'dont neufs',sum(len(o) for *_,o in c['neufs']),'; enterres (equipe batiments)',len(c['ote_bat']))
