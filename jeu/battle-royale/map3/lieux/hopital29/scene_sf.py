"""scene_sf.py out.jpg cols w h [spp] -- vues… : l'hopital entier assemble (repere u, v). Avec donnees/bots_sf.json : tous les objets poses ; sinon le plan seul. Vues : px,py,pz>tx,ty,tz[,fov]"""
import sys,json,os,math,random
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/';sys.path.insert(0,D+'donnees')
import plan_sf as PB
i=sys.argv.index('--');out,cols,w,h=sys.argv[1:5];spp=sys.argv[5] if i>5 else '10';V=sys.argv[i+1:]
zb=json.load(open(D+'donnees/zb.json')) if os.path.exists(D+'donnees/zb.json') else {}
P=['entrepot_sf_%s@%.2f,%.2f,%.2f,%.1f'%(n,b['u'],b['v'],zb.get(n,0),b['a']) for n,b in PB.BAT.items()]
a,b=PB.tourne([(24.,0.)],*[PB.BAT['aile_c'][q] for q in 'uva'])[0],PB.tourne([(-12.,0.)],*[PB.BAT['maternite'][q] for q in 'uva'])[0]
P+=['entrepot_sf_pont@%.2f,%.2f,%.2f,%.1f'%((a[0]+b[0])/2,(a[1]+b[1])/2,zb.get('aile_c',0)+7.5,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))),'entrepot_sf_tunnel@%.2f,%.2f,%.2f,%.1f'%(*PB.TUN[:2],zb.get('centrale',0),PB.TUN[2])]
f=D+'donnees/bots_sf.json'
if os.path.exists(f):
    g=json.load(open(f));zo=json.load(open(D+'donnees/zo.json'));P+=['%s@%.2f,%.2f,%.2f,%.1f'%(q[0],q[1],q[2],z,q[4]) for q,z in zip(g['garde']+g['cloture'],zo)]
else: P+=['%s@%.2f,%.2f,0,%.1f'%(q[0],q[1],q[2],q[3]) for q in json.load(open(D+'donnees/hauts.json'))]
import re,numpy as np
_t=np.load(D+'donnees/terrain_sf.npz') if os.path.exists(D+'donnees/terrain_sf.npz') else None      # SOLH : « +1.65 » = hauteur au-dessus du vrai sol
def _s(q):
    if q[0]=='@':      # @batiment:x,y,z dans le repere du batiment
        n,q=q[1:].split(':');x,y,z,*f=[float(k) for k in q.split(',')];b=PB.BAT[n];u,v=PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0];return ','.join('%.2f'%k for k in [u,v,z+zb.get(n,0)]+f)
    x,y,z=q.split(',')[:3]
    if z.startswith('+'): i=int(round((float(y)+92)*2));j=int(round((float(x)+108)*2));z='%.2f'%(float(z)+float(_t['h'][i,j]))
    return ','.join([x,y,z]+q.split(',')[3:])
V=['>'.join(_s(q) for q in v.split('>')) for v in V]
import rendu_sf as RS;P=[p for p in P if p.split('@')[0] in RS.OU]
sys.argv=['rendu_sf.py','scene',D+out if not out.startswith('/') else out,cols,w,h,*P,'spp='+spp,'sol=non','--',*V];exec(compile(open(D+'donnees/rendu_sf.py').read(),'rendu_sf','exec'),dict(__name__='__main__',__file__=D+'donnees/rendu_sf.py'))
