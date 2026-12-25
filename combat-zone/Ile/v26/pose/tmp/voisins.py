import json,math
S='/tmp/claude-0/s/676820219990/scratchpad/'
pl=json.load(open(S+'plus25/placements_2.json'));I=pl['inst'];old=json.load(open(S+'plus21/placements_2.json'))['inst'];P=json.load(open(S+'v26/lieux/pose_lieux.json'))['pieces']
for p in P:
    n=p['neuf'];a=json.load(open(S+f'v26/lieux/modeles/{n}.json'))['assets'][n];t=a['pied'];g=math.radians(p['tour']);c,s=math.cos(g),math.sin(g)
    print('##',n)
    for r in ([p['remplace']] if p.get('remplace') else [])+p['oter']+p['arbres_a_oter']:
        k,i=r;q=old[k][i];L=[(kk,j) for kk in I for j,v in enumerate(I[kk]) if abs(v[0]-q[0])<.06 and abs(v[1]-q[1])<.06 and abs(v[2]-q[2])<3]
        print('  oter',k,i,[round(v,2) for v in q[:4]],'->',L)
    near=[]
    for k,L in I.items():
        for j,v in enumerate(L):
            dx,dy=v[0]-p['x'],v[1]-p['y'];u,w=dx*c+dy*s,-dx*s+dy*c;m=1.0
            if t[0]-m<u<t[2]+m and t[1]-m<w<t[3]+m and v[2]<p['z']+a['taille'][5]+1 and v[2]>p['z']+a['taille'][2]-1:near.append((k,j,round(u,1),round(w,1),round(v[2]-p['z'],1)))
    print('  dans le pied:',near[:45])
    print('  vehicules:',[(v[0],round((v[1]-p['x'])*c+(v[2]-p['y'])*s,1),round(-(v[1]-p['x'])*s+(v[2]-p['y'])*c,1)) for v in pl['vehicules'] if math.hypot(v[1]-p['x'],v[2]-p['y'])<60], 'quads',[(round((v[0]-p['x'])*c+(v[1]-p['y'])*s,1),round(-(v[0]-p['x'])*s+(v[1]-p['y'])*c,1)) for v in pl['quads'] if math.hypot(v[0]-p['x'],v[1]-p['y'])<60])
    R=[]
    for i,r in enumerate(pl['routes']):
        for j,q in enumerate(r):
            dx,dy=q[0]-p['x'],q[1]-p['y'];u,w=dx*c+dy*s,-dx*s+dy*c
            e=math.hypot(max(t[0]-u,0,u-t[2]),max(t[1]-w,0,w-t[3]))
            if e<25:R.append((round(e,1),i,j,round(u),round(w),q[2]))
    R.sort();print('  routes',R[:4])
    F=[f for f in pl['fils'] if min(math.hypot(f[0][0]-p['x'],f[0][1]-p['y']),math.hypot(f[1][0]-p['x'],f[1][1]-p['y']))<30];print('  fils',[(x[0][:3],x[1][:3]) for x in F][:4],'grues',[g_ for g_ in pl['grues'] if isinstance(g_,list) and math.hypot(g_[0]-p['x'],g_[1]-p['y'])<40])
