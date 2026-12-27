"""repare.py : tant que la marche de controle ne passe pas partout, les salles en cause reprennent leurs meubles d'origine (blocages.json)."""
import subprocess,re,json,os,sys
O=os.path.dirname(os.path.abspath(__file__));D=os.path.dirname(O);F=O+'/blocages.json';BL=json.load(open(F)) if os.path.exists(F) else {}
ENS=json.load(open(D+'/ensembles27.json'));LISTE=open(D+'/essai/liste.txt').read().split();ESS=D+'/essai/rep';os.makedirs(ESS,exist_ok=True)
for d in(D+'/../lieux2/modeles',D+'/modeles'):
    for f in os.listdir(d): p=ESS+'/'+f;os.path.lexists(p) and os.remove(p);os.symlink(d+'/'+f,p)
env={**os.environ,'SORTIE27':ESS}
def run(*a): return subprocess.run([O+'/py.sh',*a],cwd=O,env=env,capture_output=True,text=True).stdout
def controle(l):
    t=run('controle27.py',l);m=re.search(r'NOT REACHED (\[\[.*?\]\])',t);pts=[tuple(p) for p in json.loads(m[1])] if m else [];m=re.search(r'^PASSAGES.*NOT WALKED (.*)$',t,re.M)
    if m: pts+=[tuple(float(v) for v in q[:3]) for q in re.findall(r'\((?:np\.float64\()?([-\d.e]+)\)?, (?:np\.float64\()?([-\d.e]+)\)?, (?:np\.float64\()?([-\d.e]+)\)?',m[1])]
    return pts,t
ref={}
for l in sys.argv[1:]:
    P=[p[0] for p in ENS[l]['pieces'] if p[0] in LISTE];env['SORTIE27']=D+'/../lieux2/modeles';base={(round(p[0],1),round(p[1],1),round(p[2],1)) for p in controle(l)[0]};env['SORTIE27']=ESS;ray={}
    for tour in range(7):
        pts=[p for p in controle(l)[0] if (round(p[0],1),round(p[1],1),round(p[2],1)) not in base];print(l,'tour',tour,'manque',len(pts),pts[:3],flush=True)
        if not pts: break
        z0=min(p[2] for p in pts);bas=[p for p in pts if p[2]<z0+.6]
        if tour>=5: bas=pts
        for p in bas:
            k=(round(p[0],1),round(p[1],1),round(p[2],1));ray[k]=e=(.6 if k not in ray else 5. if ray[k]<1 else 40.)
            for n in P:
                b=re.sub(r'_m\d$','',n);L=BL.setdefault(b,[]);L.append([*k,e])
                if e>10: L+=[[k[0],k[1],round(k[2]-d,2),40.] for d in(2.4,3.3,4.0)]
        json.dump(BL,open(F,'w'))
        for n in P:
            for x in('.json','.bin'): os.path.lexists(ESS+'/'+n+x) and os.remove(ESS+'/'+n+x)
            run('batir27.py',n,'vite')
    print('FINI',l,len(pts),flush=True)
