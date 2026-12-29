"""vues_tf.py : ajoute des bouts de mur et de palissade (4 m) la ou ils coupent le plus de lignes de tir de plus de 45 m, sans boucher un passage. Ecrit ajouts_tf.json."""
import os
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/'
if os.path.exists(D+'donnees/ajouts_tf.json'): os.unlink(D+'donnees/ajouts_tf.json')
exec(open(D+'donnees/verifie_tf.py').read().split('# abris')[0])
r=np.random.default_rng(3);sl=P[(dq[P[:,0],P[:,1]])&(niv<1.)];R=sl[r.choice(len(sl),1500,replace=False)];ang=np.arange(0,6.2831,6.2831/90);LG=[];UU,VV=np.meshgrid(uu,vv,indexing='ij');DR=droute(UU,VV);ok_=dq|(DR<5)
for n_,(i,j,k) in enumerate(R):
    for a in ang:
        t=np.arange(2,300);x=(i+t*math.cos(a)).astype(int);y=(j+t*math.sin(a)).astype(int);w=(x>=0)&(x<NU)&(y>=0)&(y<NV);x,y=x[w],y[w];h=VS[x,y,k+6];q=np.argmax(h) if h.any() else len(x);m=np.nonzero((np.abs(gz[x[:q],y[:q]]-k)<=4)&ok_[x[:q],y[:q]])[0]
        if len(m) and (m[-1]+2)*E>45: LG.append((n_,uu[i],vv[j],math.cos(a),math.sin(a),(m[-1]+2)*E,k))
LG=np.array(LG);print('lignes',len(LG),'places',len(set(LG[:,0])),'/',len(R),flush=True)
bas=np.zeros((NU,NV),bool);ii,jj=np.arange(NU)[:,None],np.arange(NV)[None]
for q in range(2,8): bas|=V[ii,jj,np.clip(gz+q,0,NZ-1)]
O=np.pad(np.cumsum(np.cumsum((bas|~dq|(DR<4.6)).astype(float),0),1),((1,0),(1,0)));CA=[]
for tour,(a,b) in((0,(4.4,.5)),(90,(.5,4.4))):
    for mg,mb in((1.25,.25),(1.25,1.25)):     # soit libre tout autour, soit colle par un bout a quelque chose
        ma,mb_=(mb,mg) if tour==0 else(mg,mb);A_,B_=int((a+2*ma)/E),int((b+2*mb_)/E);T_=O[A_:,B_:]-O[:-A_,B_:]-O[A_:,:-B_]+O[:-A_,:-B_]
        for x,y in np.argwhere(T_==0)[::3]: CA.append((U0+(x+A_/2)*E,V0+(y+B_/2)*E,tour))
CA=np.unique(np.array(CA),axis=0)
for a,b,c,d in((0,28,15,33),(-46,-20,-29,-13),(-46,-30,11.5,22.5)): CA=CA[~((CA[:,0]>a-4.5)&(CA[:,0]<b+4.5)&(CA[:,1]>c-3.6)&(CA[:,1]<d+3.6))]      # rien dans les halles ni devant leurs portes
print('emplacements possibles',len(CA),flush=True);AJ=[];viv=np.ones(len(LG),bool)
def coupe(c,L_):
    if c[2]==0: s=(c[1]-L_[:,2])/np.where(abs(L_[:,4])<1e-6,1e-6,L_[:,4]);p=L_[:,1]+s*L_[:,3]-c[0]
    else: s=(c[0]-L_[:,1])/np.where(abs(L_[:,3])<1e-6,1e-6,L_[:,3]);p=L_[:,2]+s*L_[:,4]-c[1]
    return (s>1.)&(s<np.minimum(44,L_[:,5]))&(abs(p)<2.1)
MA=np.array([coupe(c,LG) for c in CA]);NM=(('tf_mur_1','tf_mur_4','tf_mur_2','tf_mur_3'),('tf_palissade_tole','tf_palissade_verte','tf_palissade_creme','tf_palissade_bleue'))
for tour in range(18):
    nb=np.bincount(LG[viv,0].astype(int),minlength=len(R));po=np.where(viv,1/np.maximum(1,nb[LG[:,0].astype(int)]),0);g=MA@po
    for q in AJ: g[(np.hypot(CA[:,0]-q[1],CA[:,1]-q[2])<4.6)]=0
    b=int(np.argmax(g));rest=(nb>0).mean()
    if rest<.055 or g[b]<4: break
    u,v,t=CA[b];z=float(np.median(G[int((u-U0)/E)-3:int((u-U0)/E)+4,int((v-V0)/E)-3:int((v-V0)/E)+4]));zs=next((q[4] for q in LT.RECT if q[0]-.3<u<q[1]+.3 and q[2]-.3<v<q[3]+.3),z);AJ.append((NM[1 if v<-13 else 0][len(AJ)%4],round(float(u),2),round(float(v),2),zs,float(t)));viv&=~MA[b];print(len(AJ),AJ[-1],'places restantes',round(rest,3),flush=True)
json.dump(AJ,open(D+'donnees/ajouts_tf.json','w'));print('fin',round((np.bincount(LG[viv,0].astype(int),minlength=len(R))>0).mean(),3))
