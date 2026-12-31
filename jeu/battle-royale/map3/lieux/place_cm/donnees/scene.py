"""scene.py : la place entiere dans la visionneuse du kit. python3 scene.py SORTIE.jpg "px,py,pz>tx,ty,tz,champ;…" [moyen] : positions lues dans essai/pret (pose), sans les arbres"""
import json,sys,os,subprocess,math,plan_cm as PB
D=PB.D;S=PB.S;PR=D+'essai/pret/';C=json.load(open(PR+'m2_carte.json'));ZL=next(q for q in C['bat'] if q['n']=='entrepot_cm_marches')['z'];out,vues=sys.argv[1:3];loin='moyen' in sys.argv
V=[[float(c) for c in v.split('>')[0].split(',')] for v in vues.split(';')];K={}
for d,fs in((D+'pret/',['cm_kit']+['entrepot_cm_'+n for n in list(PB.BAT)+['marches','ouest','est']]),(S+'equipes/transport/pret/',['tv_kit','tv_kit2'])):
    for f in fs:
        for n in json.load(open(d+f+'.json'))['assets']: n!='tf_porte' and K.setdefault(n,f)
M=['cm_sol:cm_sol:near:0,0,-.03,0']
for n,L in C['inst'].items():
    if n not in K: continue
    for o in L:
        u,v=PB.L(o[0],o[1])
        if abs(u)>110 or abs(v)>100: continue
        d=min(math.hypot(u-p[0],v-p[1]) for p in V);M.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(K[n],n,'moyen' if loin and d>70 or d>75 else 'near',u,v,o[2]-ZL,o[3]-PB.TOUR))
e=dict(os.environ,DOS=','.join([D+'pret',D+'essai',S+'equipes/vertige/pret',S+'equipes/fort/pret']));r=subprocess.run(['node',S+'equipes/place_cm/essai/vue/photo.cjs',out,';'.join(M),vues,*(['1280','640'] if not loin else ['1280','760']),'-0.55,-0.62,0.60'],env=e,capture_output=True,text=True);T=[l for l in r.stdout.split('\n') if 'triangles' in l];print(len(T),'objets',sum(int(l.split()[2]) for l in T if l.split()[2].isdigit()),'triangles');print((r.stderr or '')[-600:],[l for l in r.stdout.split('\n') if l and 'triangles' not in l][:6])
