import json,math,array,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/'
pl=json.load(open(S+'plus25/placements_2.json'));I=pl['inst'];h=array.array('H');h.frombytes(open(S+'plus25/hauteur_2.bin','rb').read());H=np.array(h).reshape(897,897)/65535*(pl['haut']-pl['bas'])+pl['bas']
import glob
pied={}
for f in glob.glob(S+'plus25/plus_*.json'):
    try:
        for k,a in json.load(open(f))['assets'].items():
            if a.get('pied'):pied[k]=max(map(abs,a['pied']))
            else:
                P=(a['parts'].get('near') or a['parts'].get('far') or [])
                if P:pied[k]=max(max(abs(p['mn'][0]),abs(p['mn'][1]),abs(p['mn'][0]+p['sz'][0]),abs(p['mn'][1]+p['sz'][1])) for p in P)
    except Exception as e:pass
ob=[(k,v[0],v[1],min(16,pied.get(k,2.5))) for k,L in I.items() if not k.startswith(('sapin','arbre','buisson','souche','bois_mort','rocher','fougere','champi')) for v in L]
ox=np.array([o[1:] for o in ob]);R=[(q[0],q[1],i,j) for i,r in enumerate(pl['routes']) for j,q in enumerate(r)];rx=np.array(R);rail=np.array([[v[0],v[1]] for v in pl['rail']['voie']])
print('sentiers' , [k for k in pl if 'sent' in k])
arb=np.array([v[:2] for k,L in I.items() if k.startswith(('sapin','arbre')) for v in L])
out=[]
for i,r in enumerate(pl['routes']):
    if i in (0,):pass
    for j in range(2,len(r)-2,2):
        q=r[j];tx,ty=r[j+1][0]-r[j-1][0],r[j+1][1]-r[j-1][1];l=math.hypot(tx,ty) or 1;tx/=l;ty/=l
        for sg in(1,-1):
            for dec in (12.5,14,16):
              # long side (26) along the road, open side (-y local) to the road
              nx,ny=-ty*sg,tx*sg;x,y=q[0]+nx*dec,q[1]+ny*dec;a=math.degrees(math.atan2(-nx,ny)) # local +y = away from road
              c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
              U=(ox[:,0]-x)*c+(ox[:,1]-y)*s;W=-(ox[:,0]-x)*s+(ox[:,1]-y)*c
              if ((np.abs(U)<14+ox[:,2])&(np.abs(W)<9.2+ox[:,2])).any():continue
              U=(rx[:,0]-x)*c+(rx[:,1]-y)*s;W=-(rx[:,0]-x)*s+(rx[:,1]-y)*c
              if ((np.abs(U)<13+3.6)&(np.abs(W)<8.2+3.6)).any():continue
              if (np.hypot(rail[:,0]-x,rail[:,1]-y)<24).any():continue
              u,w=np.meshgrid(np.linspace(-13.5,13.5,19),np.linspace(-8.5,8.5,13));X=x+u*c-w*s;Y=y+u*s+w*c;Z=H[np.clip(np.round(448-Y),0,896).astype(int),np.clip(np.round(X+448),0,896).astype(int)]
              e=Z.max()-Z.min()
              if e>2.6 or Z.min()<1.5:continue
              na=((np.abs((arb[:,0]-x)*c+(arb[:,1]-y)*s)<15)&(np.abs(-(arb[:,0]-x)*s+(arb[:,1]-y)*c)<10)).sum()
              dn=min((math.hypot(n[1]-x,n[2]-y),n[0]) for n in pl['noms']);out.append((e+na*.12+abs(np.median(Z)-q[2])*.6,round(x,1),round(y,1),round(a,1),round(e,2),int(na),round(float(np.median(Z)),2),q[2],i,j,dn[1],round(dn[0])))
out.sort();vu=[]
for o in out:
    if all(math.hypot(o[1]-v[1],o[2]-v[2])>30 for v in vu):vu.append(o)
for o in vu[:26]:print(o)
