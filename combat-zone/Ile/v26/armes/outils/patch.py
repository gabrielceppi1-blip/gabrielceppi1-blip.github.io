p='/tmp/claude-0/s/676820219990/scratchpad/v26/armes/outils/build.py';t=open(p).read()
atlas='''def atlas(k,T,L,keep):
    """One picture for all the materials of a weapon: fewer drawings. Returns the pieces with their new places in it."""
    used={}
    for i in keep:used[L[i][3]]=used.get(L[i][3],0)+float(np.linalg.norm(np.cross(L[i][0][1::3]-L[i][0][0::3],L[i][0][2::3]-L[i][0][0::3]),axis=1).sum())
    if len(used)<=3:return L,T,used
    order=sorted(used,key=lambda m:-used[m]);sizes=[1024]*(2 if len(order)<=22 else 1)+[512]*4;sizes+=[256]*(len(order)-len(sizes));cells=[];free=[(0,0,2048)]
    for s in sizes[:len(order)]:
        j=min((i for i,f in enumerate(free) if f[2]>=s),key=lambda i:(free[i][2],free[i][1],free[i][0]));x,y,z=free.pop(j)
        while z>s:z//=2;free+=[(x+z,y,z),(x,y+z,z),(x+z,y+z,z)]
        cells.append((x,y,s))
    pics=[Image.new('RGB',(2048,2048),(60,60,60)),Image.new('RGB',(2048,2048),(128,128,255)),Image.new('RGB',(2048,2048),(255,128,128))]
    for m,(x,y,s) in zip(order,cells):
        for q,(pic,im) in enumerate(zip(pics,T.get(m) or list(T.values())[0])):
            if im is not None:pic.paste(im.resize((s,s),Image.LANCZOS),(x,y))
    at=dict(zip(order,cells));out=list(L)
    for i in keep:
        P,N,Uv,m=L[i];x,y,s=at[m];u=Uv.reshape(-1,3,2);u=u-np.floor(u.min(1,keepdims=True)+1e-4);u=np.clip(u,.002,.998).reshape(-1,2)
        out[i]=(P,N,np.stack([(x+u[:,0]*s)/2048,1-(y+(1-u[:,1])*s)/2048],1).astype(np.float32),'tout')
    return out,{'tout':tuple(pics)},{'tout':1}
'''
t=t.replace("DATA={}\n",atlas+"DATA={}\n",1)
t=t.replace("name=f'Arme {C[k][\"a\"]} {m}'","name=(f'Arme {C[k][\"a\"]}' if m=='tout' else f'Arme {C[k][\"a\"]} {m}')")
t=t.replace("size=1024 if used>2500","size=2048 if m=='tout' else 1024 if used>2500")
t=t.replace("    used={}\n    for i in keep:used[L[i][3]]=used.get(L[i][3],0)+len(L[i][0])//3\n","    L,T,_=atlas(k,T,L,keep)\n    used={}\n    for i in keep:used[L[i][3]]=used.get(L[i][3],0)+len(L[i][0])//3\n")
open(p,'w').write(t)
