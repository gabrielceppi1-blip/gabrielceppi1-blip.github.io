"""plus_bf.py <pret neuf> [n] : ajoute n ecrans pleins de 2 ou 3 panneaux la ou passent les dernieres longues vues -> plus_bf.json (repart de zero)"""
import os,sys,json
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/donnees/';n_=int(sys.argv[2]);sys.argv=[sys.argv[0],sys.argv[1]]
if os.path.exists(D+'plus_bf.json'): os.unlink(D+'plus_bf.json')
exec(compile(open(D+'voit_bf.py',encoding='utf8').read().split("# d'ou viennent")[0],'voit','exec'))
@njit(cache=True)
def note(LI,viv,po,ci,cj,o,hw,gz,E,haut,net):
    n=0.;ca,sa=(1.,0.) if o==0 else (0.,1.)
    for q in range(len(LI)):
        if not viv[q]: continue
        k=LI[q,2]*sa-LI[q,3]*ca
        if abs(k)<.08: continue
        dx,dy=ci-LI[q,0],cj-LI[q,1];t=(dx*sa-dy*ca)/k;w=(dx*LI[q,3]-dy*LI[q,2])/k
        if t<5 or t>LI[q,4]-5 or abs(w)>hw: continue
        a,b=int(LI[q,0]+t*LI[q,2]),int(LI[q,1]+t*LI[q,3]);z=(gz[int(LI[q,0]),int(LI[q,1])]+6.2)*(1-t/LI[q,4])+LI[q,5]*t/LI[q,4]
        if z<gz[a,b]+haut:
            n+=po[q]
            if net: viv[q]=False
    return n
du=lambda LI:np.array([not(a1<-100 or b1<-76 or a1>43 and b1<-11) for a1,b1 in((u[int(q[0]),int(q[1])],v[int(q[0]),int(q[1])]) for q in LI)])
LI=LI[du(LI)];viv=np.ones(len(LI),bool);cle=(LI[:,0]*2000+LI[:,1]).astype(int);_,ix=np.unique(cle,return_inverse=True);N0=ix.max()+1;ed=nd.distance_transform_edt(~(OB|BATm))*E;route=(dr<6.)|~D_;P=[]
for o in(0,1):
    for n in(3,2):
        L=n*4.8/E
        for i in range(12,NU-12,8):
            for j in range(12,NV-12,8):
                if not jou[i,j] or ed[i,j]<1.6: continue
                k=np.arange(-L/2,L/2+.1,3);a=(i+(k if o==0 else 0*k)).astype(int);b=(j+(0*k if o==0 else k)).astype(int)
                if a[0]<1 or b[0]<1 or a[-1]>=NU-1 or b[-1]>=NV-1 or route[a,b].any() or (ed[a,b]<1.6).any() or np.abs(np.diff(h[a,b])).max()>.55: continue
                P.append((i,j,o,L/2,n))
print('candidats',len(P),'lignes',len(LI),'places',N0,flush=True);out=[]
for r in range(n_):
    c=np.bincount(ix[viv],minlength=N0);po=np.zeros(len(LI));po[viv]=1./c[ix[viv]]**1.0;S_=[note(LI,viv,po,p[0],p[1],p[2],p[3],gz,E,10.6,False)/(p[4]+1.) for p in P];b=int(np.argmax(S_))
    if S_[b]<=0: break
    i,j,o,l,n=P[b];note(LI,viv,po,i,j,o,l,gz,E,10.6,True);t=('bf_banche','bf_mur_l','bf_banche','bf_palis_vert')[r%4];w=4.75 if t!='bf_palis_vert' else 4.05
    for k in range(n if w>4.5 else int(round(n*4.8/4.05))): m=n if w>4.5 else int(round(n*4.8/4.05));e=(k-(m-1)/2)*w;out.append([t,round(float(u[i,j]+(e if o==0 else 0)),2),round(float(v[i,j]+(0 if o==0 else e)),2),round(o*90+(180 if r%2 else 0)+((r*7)%5-2)*.6,1)])
    P=[p for p in P if not(abs(p[0]-i)<(l if o==0 else 0)+(p[3] if p[2]==0 else 0)+8 and abs(p[1]-j)<(l if o==1 else 0)+(p[3] if p[2]==1 else 0)+8)]
    if r%10==9: print(r+1,'ecrans, places encore a decouvert %.3f'%(len(np.unique(ix[viv]))/((~hors).sum())),flush=True)
json.dump(out,open('/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/donnees/plus_bf.json','w'));print('panneaux ajoutes',len(out))
