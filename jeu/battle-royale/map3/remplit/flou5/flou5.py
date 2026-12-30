"""flou5.py <pret> <data> : images plus fines, toile du chapiteau sans fente, plantes otees des gradins. Relancable : ce qui est deja fait n'est plus touche ; une piece absente ou changee est refusee (ligne REFUS), le reste continue."""
import sys,os,json,math,hashlib;import numpy as np
P,D=(a.rstrip('/')+'/' for a in sys.argv[1:3]);ICI=os.path.dirname(os.path.realpath(__file__))+'/'
def ecris(f,b,m='wb'):
    with open(f+'.tmp',m) as h: h.write(b)
    os.replace(f+'.tmp',f)      # jamais a travers un lien
def images():      # seulement si l'image de la map est exactement celle qu'on a refaite
    n=deja=0;md=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()
    for q,av in json.load(open(ICI+'images/avant.json')).items():
        m=md(P+q) if os.path.exists(P+q) else 'absente'
        if m==md(ICI+'images/'+q): deja+=1
        elif m==av: ecris(P+q,open(ICI+'images/'+q,'rb').read());n+=1
        else: print('REFUS image',q,': absente' if m=='absente' else ': changee depuis')
    print('images plus fines :',n,'; deja faites :',deja)
# 2. chapiteau : la doublure (13 cm sous la toile) etait decalee panneau par panneau, d'ou une fente a chaque couture ; chaque coin prend une seule place.
def chapiteau():
    N='entrepot_gf_cirque';f=P+json.load(open(P+'m2_paquets.json'))[N][0];B=bytearray(open(f+'.bin','rb').read());bouge=vus=tenus=0
    for co,L in json.load(open(f+'.json'))['assets'][N]['parts'].items():
        for k in L:
            if k['m']!='ind_toile': continue
            q=np.frombuffer(B,'<u2',k['n']*4,k['p']).reshape(-1,4).copy();mn,sz=np.array(k['mn']),np.array(k['sz']);p=q[:,:3]/65535.*sz+mn;v=np.frombuffer(B,'i1',k['n']*4,k['r']).reshape(-1,4)[:,:3]/127.;v=v/np.maximum(np.linalg.norm(v,axis=1),1e-9)[:,None];I=np.frombuffer(B,'<u4' if k['w'] else '<u2',k['i'],k['x']).reshape(-1,3).astype(int)
            toit=np.where((v[:,2]>.3)&(p[:,2]>3.17)&(np.hypot(p[:,0],p[:,1])>.1))[0];T=I[np.isin(I,toit).all(1)];T=T[np.linalg.norm(np.cross(p[T[:,1]]-p[T[:,0]],p[T[:,2]]-p[T[:,0]]),axis=1)>.4];toit=np.unique(T);bas=np.where((v[:,2]<-.3)&(p[:,2]>2.9))[0];w=p.copy()
            for i in bas:
                h=p[i]-v[i]*.13;d=np.linalg.norm(p[toit]-h,axis=1);j=d.argmin()
                vus+=1
                if d[j]<.06: tenus+=1;g=toit[np.linalg.norm(p[toit]-p[toit[j]],axis=1)<.01];m=np.unique(np.round(v[g],2),axis=0).mean(0);w[i]=p[toit[j]]-m/np.linalg.norm(m)*.13
            r=np.round((w-mn)/sz*65535).clip(0,65535).astype('<u2');ok=(np.abs(r.astype(int)-q[:,:3].astype(int))>1).any(1);bouge+=int(ok.sum());q[ok,:3]=r[ok];B[k['p']:k['p']+k['n']*8]=q.tobytes()
    if vus<100 or tenus<.8*vus: raise ValueError(f'toile changee : {tenus} coins reconnus sur {vus}')
    bouge and ecris(f+'.bin',B);print('chapiteau : points deplaces',bouge,'; coins reconnus',tenus,'sur',vus)
# 3. plantes et portemanteau poses sur les gradins (a plus de 50 cm du sol, dans la toile) : hors de la map, comme les autres objets otes (z = -500), les rangs ne changent pas
def plantes():
    N='entrepot_gf_cirque';n=0;E=[]
    for g in(P+'m2_carte.json',D+'m2_placements.json'):
        j=json.load(open(g,encoding='utf8'));c=j['inst'][N][0];a=math.radians(c[3]);k=0
        for m in('nu_plante_a','nu_plante_b','nu_plante_c','nu_plante_d','nu_plante_e','nu_pot_fleurs','nu_patere','sf_m_plante','dt_plante'):
            for q in j['inst'].get(m) or []:
                x,y=q[0]-c[0],q[1]-c[1];x,y=x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a)
                if (x/17)**2+(y/13)**2<1 and c[2]+.5<q[2]<c[2]+4: q[2]=-500.;k+=1
        k and E.append((g,json.dumps(j,ensure_ascii=False,separators=(',',':')).encode()));n+=k
    for e in E: ecris(*e)      # les deux fichiers sont lus et prets avant d'ecrire le premier
    print('plantes otees des gradins (carte + placements) :',n)
for f in(images,chapiteau,plantes):
    try: f()
    except Exception as e: print('REFUS',f.__name__,':',type(e).__name__,e)
