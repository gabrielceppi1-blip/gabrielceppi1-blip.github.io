"""Coupe les lignes de tir au sol de plus de 42 m : essaie chaque place libre, garde celle qui en coupe le plus, recommence."""
import os
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/'
if os.path.exists(D+'donnees/ajouts31.json'): os.unlink(D+'donnees/ajouts31.json')
exec(open(D+'donnees/verifie31.py').read().split('# abris')[0])
from numpy.lib.stride_tricks import sliding_window_view as sw
UU,VV=np.meshgrid(uu,vv,indexing='ij');DR=TE.droute(UU,VV);jeu=dq|(DR<5);r=np.random.default_rng(2);ang=np.arange(0,6.2831,6.2831/90)
sl=P[(jeu[P[:,0],P[:,1]])&(niv<.6)];T=np.arange(1,262);DEP=sl[r.choice(len(sl),1500,replace=False)];AJ=[];ii=np.arange(NU)[:,None];jj=np.arange(NV)[None]
KK=np.clip(gz+3,0,NZ-1);bas=np.zeros((NU,NV),bool)
for q in range(2,7): bas|=V[ii,jj,np.clip(gz+q,0,NZ-1)]
FORMES=[('tf_planches',3.3,1.25,0,7),('tf_planches',1.25,3.3,90,7),('tf_conteneur_%s',6.1,2.5,0,11),('tf_conteneur_%s',2.5,6.1,90,11)]
def integ(m): return np.pad(np.cumsum(np.cumsum(m,0),1),((1,0),(1,0)))
for tour in range(24):
    R=[]
    for i,j,k in DEP:
        for a in ang:
            x=(i+T*math.cos(a)).astype(int);y=(j+T*math.sin(a)).astype(int);w=(x>=0)&(x<NU)&(y>=0)&(y<NV);x,y=x[w],y[w];h=VS[x,y,k+6];q=np.argmax(h) if h.any() else len(x);m=np.nonzero((np.abs(gz[x[:q],y[:q]]-k)<=4)&jeu[x[:q],y[:q]])[0]
            if len(m) and (m[-1]+1)*E>42: R.append((x[:m[-1]+1],y[:m[-1]+1]))
    cell=np.zeros((NU,NV),np.int64)
    for x,y in R: c=np.unique(x*NV+y);cell[c//NV,c%NV]+=1
    print(tour,len(R),'lignes longues',round(len(R)/len(DEP)/90,4),flush=True)
    if len(R)<len(DEP)*90*.0012: break
    # la valeur d'une place : les lignes qui passent dans son rectangle (approche : somme / epaisseur)
    I=integ(cell.astype(float));O=integ((bas|~jeu|((DR<2.5))).astype(float));best=(0,)
    for n,l,w_,t,hh in FORMES:
        a,b=int(l/E),int(w_/E);mg=4;S_=(I[a:,b:]-I[:-a,b:]-I[a:,:-b]+I[:-a,:-b])/min(a,b);A_,B_=a+2*mg,b+2*mg;L_=O[A_:,B_:]-O[:-A_,B_:]-O[A_:,:-B_]+O[:-A_,:-B_];S2=S_[mg:mg+L_.shape[0],mg:mg+L_.shape[1]]*(L_==0);S2=S2*(1. if 'planches' in n else .8 if tour<6 else .5);m=np.unravel_index(np.argmax(S2),S2.shape)
        if 'conteneur' in n: cx,cy=m[0]+mg+a/2,m[1]+mg+b/2;S2[...]=S2 if DR[int(cx),int(cy)]>4.4+l/9 else S2*0
        if S2[m]>best[0]: best=(S2[m],n,m[0]+mg,m[1]+mg,a,b,t,hh)
    if best[0]<=0: print('plus de place');break
    _,n,x,y,a,b,t,hh=best;u,v=U0+(x+a/2)*E,V0+(y+b/2)*E;z=float(np.median(G[x:x+a,y:y+b]));n=n%('orange','creme','bleu','vert')[tour%4] if '%' in n else n;AJ.append((n,round(float(u),2),round(float(v),2),round(z,2),t+(4 if t==0 else -5)*(1 if tour%2 else -1)*('planches' in n)))
    for X in range(x,x+a):
        for Y in range(y,y+b): VS[X,Y,gz[X,Y]:gz[X,Y]+hh]=True;V[X,Y,gz[X,Y]:gz[X,Y]+hh]=True;bas[X,Y]=True
json.dump(AJ,open(D+'donnees/ajouts31.json','w'));print(len(AJ),'ajouts',AJ)
