"""cours_ch.py : tables_ch.COURS -> cours.json, acces.json (formats de remplit/scenes) et marques.json (traits des cases) ; comme_le_chef(X) = ce que pose_neuf/prep feront du sol"""
from base import *
from tables_ch import COURS,CASES
from scipy.ndimage import distance_transform_edt as edt
def W(c,u,v): g=math.radians(c[3]);return(c[1]+u*math.cos(g)-v*math.sin(g),c[2]+u*math.sin(g)+v*math.cos(g))
def comme_le_chef(X):
    for c in json.load(open('cours.json')):
        i=Image.new('L',(N,N));ImageDraw.Draw(i).polygon([(x+R_,R_-y) for x,y in c['pts']],fill=1);m=np.array(i)>0;y,x=np.nonzero(m);H=X.H;p=np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],H[m],rcond=None)[0];b=(slice(y.min()-6,y.max()+7),slice(x.min()-6,x.max()+7));Y,Z=np.mgrid[b];f=np.clip(1-edt(~m[b])/5,0,1);H[b]=H[b]*(1-f)+(p[0]*Z+p[1]*Y+p[2])*f
if __name__=='__main__':
    X=Map('avant/pret','avant/data');CJ=[];AJ=[];M=[];V=X.V.copy();TV=X.TV;k=1.6
    for c in COURS: L,l=c[4]/2,c[5]/2;CJ.append(dict(nom=c[0],pts=[[round(q,2) for q in W(c,u,v)] for u,v in((-L+k,-l),(L-k,-l),(L,-l+k),(L,l-k),(L-k,l),(-L+k,l),(-L,l-k),(-L,-l+k))],sol=c[6]))
    json.dump(CJ,open('cours.json','w'),ensure_ascii=False,indent=0);comme_le_chef(X)
    for c in COURS:
        for i,(u,s) in enumerate(c[7]):
            l=c[5]/2;t=0
            while X.route(*W(c,u,s*(l+t)))[0]>0 and t<80: t+=.5
            v=V[TV.query(W(c,u,s*(l+t)))[1]];S_=np.array(v[:2]);F=np.array(W(c,u,s*(l-2.5)));d=float(np.hypot(*(S_-F)));n=max(4,int(d/3));hb=X.sol(*F);AJ.append(dict(nom='acces_'+c[0].replace(' ','_')+'_%d'%(i+1),l=4.5,pts=[[round(float(z),2) for z in S_+(F-S_)*j/n] for j in range(n+1)],route=X.route(*S_)[2],long=round(d),hb=round(hb,2)));print(AJ[-1]['nom'],AJ[-1]['route'],round(d),'m pente %.0f %%'%(100*abs(v[4]-hb)/max(3,d-v[2])))
        for u,v,*lo in CASES.get(c[0],[]): g=math.radians(c[3]+90);x,y=W(c,u,v);M.append(['peint',round(x,3),round(y,3),round(math.cos(g),4),round(math.sin(g),4),.11,lo[0] if lo else 5.])
    from tables_suite_ch import CAB;O=occupe(X);dur=O[0]|O[3]      # sentiers des cabanons : en terre, 3 m, tout droit, jamais raides ni a travers un objet
    for i,(x,y,cap,*_) in enumerate(CAB):
        g=math.radians(cap);F=np.array((x+4.6*math.sin(g),y-4.6*math.cos(g)));T_=[k for k in range(len(V)) if X.Vn[k]!='RAIL'];d_=np.hypot(*(V[T_,:2]-F).T);k=T_[int(d_.argmin())];S_=V[k,:2];d=float(d_.min());n=max(4,int(d/3));P=[S_+(F-S_)*j/n for j in range(n+1)];Z=[float(V[k,4])]+[X.sol(*p) for p in P[1:]];pe=max(abs(b-a) for a,b in zip(Z,Z[1:]))/(d/n);bute=sum(dur[int(R_-q[1]),int(q[0]+R_)] for q in(S_+(F-S_)*j/60 for j in range(60)) if X.route(*q)[0]>1)
        ok=V[k,2]+6<d<62 and pe<.13 and not bute;print('cabanon',i,X.Vn[k],round(d),'pente %.0f %%'%(100*pe),'heurte',int(bute),'sentier' if ok else '-')
        if ok: AJ.append(dict(nom='sentier_cabanon_%d'%i,l=3.,pts=[[round(float(z),2) for z in p] for p in P],route=str(X.Vn[k]),long=round(d),hb=round(X.sol(*F),2)))
    json.dump(AJ,open('acces.json','w'),ensure_ascii=False,indent=0);json.dump(M,open('marques.json','w'));print(len(M),'traits')
