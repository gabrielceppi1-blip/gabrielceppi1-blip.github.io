"""clig.py <pret> <data> [near|moyen|far] : faces confondues (memes sens, moins de 2 mm) a l'interieur d'un meme modele, a brancher apres uv.py. Relancable (mesure d'abord).
 meme matiere, entierement couverte : le triangle part ; matieres differentes : celle qui a la plus petite surface dans le modele avance de 1 cm.
 Tous les modeles sont ranges cote a cote dans une seule scene : trois calculs en tout (de pres, moyen, loin)."""
import os,sys
ICI4=os.path.dirname(os.path.abspath(__file__))+'/';os.environ.update(PRET=sys.argv[1],CARTE=sys.argv[1],DATA=sys.argv[2],SORT=ICI4+'tmp')
sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/dessin4','/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/chasse3']
from uv import *
from dessin4 import doubles,range_,MOL,NATUR,INST,C,O0,G,N as NG
import re
PQ=json.load(open(P+'m2_paquets.json'));VUES=(('near','pres','abri','in','meuble'),('moyen',),('far',));SAUTE=re.compile('^ind_(signes|flaque)')      # le jeu pose deja ces images-la par-dessus (polygonOffset)
def meme(j,k,c): return [q for a in j['assets'].values() for L in a['parts'].values() for q in L if q.get(c)==k[c] and q['n']==k['n']]
def passe(V,K):
    T=[];ID=[];X=[];S=[];M=[];lu={}
    for f in K:
        j=json.load(open(P+f+'.json'));B=np.memmap(P+f+'.bin',np.uint8,'r');vus=set()
        for n in K[f]:
            if n not in j['assets']: continue
            t0=[]
            for c in V:
                for h,k in enumerate(j['assets'][n]['parts'].get(c,[])):
                    if not k.get('i') or MOL.search(k['m']) or SAUTE.match(k['m']) or k.get('r') is None or k['r']-k['p']!=k['n']*8 or k['x'] in vus: continue
                    vus.add(k['x']);t=place(B,k)[rangs(B,k)];w=np.where(np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)>.02)[0]
                    if len(w): t0.append(t[w].astype('f4'));ID.append(np.stack([np.full(len(w),len(S)),w],1).astype('i4'));S.append((f,n,c,h));M.append(k['m'])
            if t0: t=np.concatenate(t0);b=t.reshape(-1,3).min(0);X.append((np.ptp(t.reshape(-1,3),axis=0),b,len(t)));T.append(t)
    # rangement par etageres, 2 m entre deux modeles
    x=y=O0+3;h=0
    for i in np.argsort([-q[0][1] for q in X],kind='stable'):
        s,b,_=X[i]
        if x+s[0]>O0+G*NG-3: x=O0+3;y+=h;h=0
        T[i]+=(np.array([x-b[0],y-b[1],0])).astype('f4');x+=s[0]+2;h=max(h,s[1]+2)
    if y+h>O0+G*NG-3: sys.exit('RATE clig : la scene deborde')
    n=[q[2] for q in X];T=np.concatenate(T);ID=np.concatenate(ID);mo=np.repeat(np.arange(len(n)),n);del t,t0
    c,L=range_(T);ai,qui,ec,tot=doubles(T,np.zeros(len(T),np.int32),c,L);aire=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;_,ma=np.unique(M,return_inverse=True);m=ma[ID[:,0]];cl=mo.astype(np.int64)*(ma.max()+1)+m;_,cl=np.unique(cl,return_inverse=True);sm=np.bincount(cl,aire)
    ote={};av={};parti=np.zeros(len(T),bool);N=np.zeros(3)
    for i in np.where((ai>0)&(np.abs(ec)<.002)&(mo==mo[qui]))[0]:
        u=qui[i]
        if m[i]==m[u]:
            if ai[i]>=.97*tot[i] and not parti[u]: parti[i]=1;ote.setdefault(ID[i,0],[]).append(ID[i,1]);N[0]+=aire[i]
        else: h=i if (sm[cl[i]],m[i])<(sm[cl[u]],m[u]) else u;av.setdefault(ID[h,0],set()).add(ID[h,1]);N[1]+=ai[i]      # la plus petite des deux matieres est posee sur l'autre
    PA={}
    for o in {*ote,*av}: PA.setdefault(S[o][0],[]).append(o)
    for f,L in PA.items():
        j=json.load(open(P+f+'.json'));B=bytearray(open(P+f+'.bin','rb').read())
        for o in L:
            _,n,c,h=S[o];k=j['assets'][n]['parts'][c][h]
            if o in av:
                q=place(B,k);I=rangs(B,k)[sorted(av[o])];nn=np.cross(q[I[:,1]]-q[I[:,0]],q[I[:,2]]-q[I[:,0]]);nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None];d=np.zeros_like(q)
                for x in range(3): d[I[:,x]]=nn*.01
                q=q+d;a=q.min(0);s=np.maximum(np.ptp(q,axis=0),1e-4);z=lire(B,k,'p').copy();z[:,:3]=np.round((q-a)/s*65535);B[k['p']:k['p']+k['n']*8]=z.astype('<u2').tobytes()
                for q in meme(j,k,'p'): q['mn']=[round(float(x),5) for x in a];q['sz']=[round(float(x),5) for x in s]
            if o in ote:
                I=np.delete(rangs(B,k),ote[o],0);B[k['x']:k['x']+I.size*(4 if k['w'] else 2)]=I.astype('<u4' if k['w'] else '<u2').tobytes()
                for q in meme(j,k,'x'): q['i']=int(I.size)
        ecris(P+f+'.bin',bytes(B));ecris(P+f+'.json',json.dumps(j,ensure_ascii=False,separators=(',',':')).encode())
    N[2]=len(PA);return N
if __name__=='__main__':
    K={}
    for m in sorted({*INST,*C['inst']}):
        if m in PQ and not NATUR.match(m) and os.path.exists(P+PQ[m][0]+'.bin'): K.setdefault(PQ[m][0],[]).append(m)
    for V in VUES:
      if len(sys.argv)<4 or sys.argv[3]==V[0]: print('faces (%s) : %.0f m2 en double otes, %.0f m2 avances de 1 cm ; %d paquets'%(V[0],*passe(V,K)),flush=True)
