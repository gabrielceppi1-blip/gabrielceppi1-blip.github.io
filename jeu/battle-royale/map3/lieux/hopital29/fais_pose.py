"""fais_pose.py : ecrit pose.py a partir de celui de VERTIGE (deja eprouve dans la chaine du chef)"""
import noms,re
t=noms.lire('pose.py')
def r(a,b,n=1):
    global t
    assert a in t,a[:70];t=t.replace(a,b,n)
r("json.load(open(D+'pret/vt_kit.json'))['assets'])|","json.load(open(D+'pret/sf_kit.json'))['assets'])|set(json.load(open(D+'../vertige/pret/vt_kit.json'))['assets'])|")
r("('tf_','auto2_','caisse','tonneau','palette','barriere','bf_')","('tf_','auto2_','caisse','tonneau','palette','barriere','bf_','vt_','sf_')")
r("if not n.startswith(('bf_','tf_','vt_'))","if not n.startswith(('bf_','tf_','vt_','sf_'))")
r("(D+'pret/',D+'../beton/pret/',D+'../temoin/pret/')","(D+'pret/',D+'../vertige/pret/',D+'../fort/pret/',D+'../braise/pret/',D+'../beton/pret/',D+'../temoin/pret/')",9)
r("n.startswith(('vt_','entrepot_vt')) or d!=D+'pret/' and n.startswith(('bf_','tf_'))","n.startswith(('sf_','entrepot_sf')) or d!=D+'pret/' and n.startswith(('bf_','tf_','vt_','fs_pierre','fs_tuile','br_eau'))")
r("PQ.update({n:['vt_kit'] for n in json.load(open(D+'pret/vt_kit.json'))['assets']})","PQ.update({n:['sf_kit'] for n in json.load(open(D+'pret/sf_kit.json'))['assets']});PQ.update({n:['vt_kit'] for n in json.load(open(D+'../vertige/pret/vt_kit.json'))['assets']})")
r("{'halle':(120,170,150),'parking':(170,176,186)}","{'coeur':(232,240,234),'aile_a':(236,206,176),'aile_b':(186,220,200),'aile_c':(182,208,226),'urgences':(236,170,120),'parking':(170,176,186),'enfants':(240,206,110)}")
t=re.sub(r"(for q in list\(C\['inst'\]\.get\('vt_bac',\[\]\)\):.*?\n(?:.*\n)??\s+)if math\.hypot\(q\[0\]-PB\.O\[0\],q\[1\]-PB\.O\[1\]\)<165",r"\1if dans(q[0],q[1])",t,count=1)
r("in('ind_peint','ind_tole','ind_toile'): c=PAL","in('ind_peint','ind_tole','ind_toile','ind_sf_enduit'): c=PAL")
r('def au_sol(u,v,n):','def au_sol(u,v,n,a=None):');r('x,y=PB.W(u,v);return round(min(sol(x+a,y+b)','x,y=PB.W(u,v);hx=PB.HAUTS.get(n,(0,0))[0]      # HAUTS_ : haies et murs longs, au plus bas sous toute la longueur\n    if n.startswith("sf_clos"): return round(sol(x,y),3)      # le mur bas : a mi-hauteur de sa travee, son pied descend de 1,3 m\n    if a is not None and hx>1.2: k_=math.radians(PB.TOUR+a);return round(min(sol(x+t_*math.cos(k_),y+t_*math.sin(k_)) for t_ in np.linspace(-hx,hx,9)),3)\n    return round(min(sol(x+a,y+b)');r('q[2]=au_sol(u,v,n)','q[2]=au_sol(u,v,n,a)')
t=t.rstrip('\n')+'''
# fichiers.json : chaque image de l'hopital qui manque a la liste y entre ; les modeles y viennent par donnees3.py
ME={m.get(c) for f_ in ['sf_kit','vt_kit','bf_kit','tf_kit']+[q[0] for q in LB.BATS] for m in json.load(open(PR+f_+'.json'))['mats'].values() for c in('couleur','relief','rugosite_metal')}
for fj in([sys.argv[3]] if len(sys.argv)>3 else [])+([DA+'fichiers.json'] if DA and os.path.exists(DA+'fichiers.json') else []):
    Lf=json.load(open(fj));la={q[0] for q in Lf};aj_=[n for n in sorted(os.listdir(PR)) if n.endswith('.webp') and n not in la and n in ME];Lf+=[[n,os.path.abspath(PR+n),os.path.getsize(PR+n)] for n in aj_];json.dump(Lf,open(fj,'w'),ensure_ascii=False);print(os.path.basename(fj),'+',len(aj_),'images')
'''
open('pose.py','w').write(t);compile(t,'p','exec');print('ok','if dans(q[0],q[1]): [C' in t or 'if dans(q[0],q[1])' in t)
