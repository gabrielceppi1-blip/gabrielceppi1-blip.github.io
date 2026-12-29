"""poids.py : poids compresse des fichiers neufs, triangles et dessins estimes par le calcul depuis 6 places (pres < 40 m, moyen < 110 m : HYPOTHESE, le jeu a ses propres distances)"""
import json,gzip,os,math,glob
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/';s=0;r=0;BES=set();J={}
for f in glob.glob(D+'pret/*'): b=open(f,'rb').read();r+=len(b);s+=len(b) if f.endswith('.webp') else len(gzip.compress(b,9))
print('neuf : %.1f Mo bruts, %.1f Mo compresses, images comprises (%.2f Mo)'%(r/1e6,s/1e6,sum(os.path.getsize(f) for f in glob.glob(D+'pret/*.webp'))/1e6))
C=json.load(open(D+'essai/pret3/m2_carte.json'))['inst']
for f in[D+'pret/pr_kit.json',D+'../temoin/pret/tf_kit.json',D+'../beton/pret/bf_kit.json']+glob.glob(D+'pret/entrepot_pr_*.json'): J.update(json.load(open(f))['assets'])
import sys;sys.path.insert(0,D+'donnees');import plan_pr as PB
for nom,u,v,a in(('quai ouest',-100,-70,0),('quai est',110,-70,180),('cour',0,-20,200),('toit hangar',-86,-34,-20),('haut',40,50,235),('mer',-60,-140,60)):
    x0,y0=PB.W(u,v);g=math.radians(a+PB.TOUR);t=0;dr=set()
    for n,O in C.items():
        if n not in J: continue
        for q in O:
            dx,dy=q[0]-x0,q[1]-y0;d=math.hypot(dx,dy);ra=max(abs(k) for k in J[n]['taille'][:2]+J[n]['taille'][3:5])
            if d>ra+4 and abs((math.atan2(dy,dx)-g+math.pi)%(2*math.pi)-math.pi)>math.radians(46)+math.asin(min(1,ra/d)): continue
            e=max(0,d-ra);l='near' if e<40 else 'moyen' if e<110 else 'far';p=J[n]['parts'].get(l) or J[n]['parts']['near'];t+=sum(k['i'] for k in p)//3;dr|={(n,l,k['m']) for k in p}
    print('  %-12s %.2f million de triangles, %d dessins (batiments et objets seuls, sans terrain, arbres ni ombres)'%(nom,t/1e6,len(dr)))
