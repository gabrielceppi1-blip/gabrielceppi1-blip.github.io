import json,math,array,numpy as np,glob
S='/tmp/claude-0/s/676820219990/scratchpad/'
pl=json.load(open(S+'plus25/placements_2.json'));I=pl['inst'];h=array.array('H');h.frombytes(open(S+'plus25/hauteur_2.bin','rb').read());H=np.array(h).reshape(897,897)/65535*(pl['haut']-pl['bas'])+pl['bas']
pied={}
for f in glob.glob(S+'plus25/*.json')+glob.glob(S+'v15/donnees/beau/*.json'):
    try:J=json.load(open(f))
    except Exception:continue
    if not isinstance(J,dict):continue
    for k,a in (J.get('assets') or {}).items():
        P=(a['parts'].get('near') or a['parts'].get('far') or [])
        if a.get('pied'):pied[k]=a['pied']
        elif P:pied.setdefault(k,[min(p['mn'][0] for p in P),min(p['mn'][1] for p in P),max(p['mn'][0]+p['sz'][0] for p in P),max(p['mn'][1]+p['sz'][1] for p in P)])
B=np.zeros((897,897),np.uint8);T=np.zeros((897,897),np.uint8)
def rect(G,x,y,a,b,m,val=1):
    r=math.hypot(max(-b[0],b[2]),max(-b[1],b[3]))+m;i0,i1=int(max(0,448-y-r)),int(min(896,448-y+r+1));j0,j1=int(max(0,x+448-r)),int(min(896,x+448+r+1))
    if i1<=i0 or j1<=j0:return
    ii,jj=np.mgrid[i0:i1+1,j0:j1+1];X=jj-448-x;Y=448-ii-y;c,s=math.cos(math.radians(a)),math.sin(math.radians(a));u=X*c+Y*s;w=-X*s+Y*c
    G[i0:i1+1,j0:j1+1]|=((u>b[0]-m)&(u<b[2]+m)&(w>b[1]-m)&(w<b[3]+m)).astype(np.uint8)
VEG=('sapin','arbre','buisson','souche','bois_mort','rocher','fougere','champi','muret','cloture','grillage','palissade','herbe','stere')
for k,L in I.items():
    t=T if k.startswith(VEG) else B
    for v in L:rect(t,v[0],v[1],v[3],[q*v[4] for q in pied.get(k,[-1,-1,1,1])] if not k.startswith(('sapin','arbre')) else [-.8,-.8,.8,.8],.9 if t is B else .2)
for i,r in enumerate(pl['routes']):
    for q in r:rect(B,q[0],q[1],0,[-3.3,-3.3,3.3,3.3],.3)
for q in pl['rail']['voie']:rect(B,q[0],q[1],0,[-4,-4,4,4],1)
R=np.array([(q[0],q[1],q[2]) for r in pl['routes'] for q in r])
for p in json.load(open(S+'v17/carte2/fab/terrain.json'))['paths']:
    for v in p:rect(B,v[0],v[1],0,[-1.2,-1.2,1.2,1.2],.3)
U,W=np.meshgrid(np.arange(-14,14.1,1),np.arange(-9.5,8.9,1));out=[]
for x in range(-136,-108,2):
    for y in range(-52,-20,2):
        for a in range(-180,180,10):
            c,s=math.cos(math.radians(a)),math.sin(math.radians(a));ii=np.round(448-(y+U*s+W*c)).astype(int).clip(0,896);jj=np.round(x+U*c-W*s+448).astype(int).clip(0,896)
            if B[ii,jj].any():continue
            Z=H[ii,jj];e=Z.max()-Z.min();face=s # -y side direction = (sin a, -cos a): south when cos a =1
            out.append((float(e+T[ii,jj].mean()*4-1.0*c),x,y,a,round(float(e),2),round(float(T[ii,jj].mean()),2),round(float(np.median(Z)),2)))
out.sort()
for o in out[:14]:print(o)
