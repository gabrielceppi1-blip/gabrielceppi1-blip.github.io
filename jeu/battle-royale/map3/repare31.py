"""repare31.py [ecrit] : retouches du chef sur la map deja posee (etat/pret) : plancher des autos tamponneuses (l'herbe poussait au travers)."""
import sys,os,json,math,gzip,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=S+'final/etat/pret/';C=json.load(open(P+'m2_carte.json'))
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();N,R_=2561,1280
exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);exec('def ecrit_sol'+_t.split('def ecrit_sol')[1].split('\n')[0])
H,K=lis_sol(P+'m2_sol.bin.gz',C);K=np.array(K);print(H.shape,K.shape)
q=C['inst']['entrepot_gf_autos'][0];print(q);g=math.radians(q[3]);ii,jj=np.mgrid[0:N,0:N];x,y=jj-R_-q[0],R_-ii-q[1];u,v=x*math.cos(g)+y*math.sin(g),-x*math.sin(g)+y*math.cos(g)
k=(abs(u)<11.5)&(abs(v)<7.5);print('noeuds',k.sum(),'terrain - plancher',(H[k]-q[2]).min().round(3),(H[k]-q[2]).max().round(3),'matieres',[int(K[c][k].mean()) for c in range(len(K))])
kk=(abs(u)<12.9)&(abs(v)<8.9)&~k;print('autour',(H[kk]-q[2]).min().round(3),(H[kk]-q[2]).max().round(3),[int(K[c][kk].mean()) for c in range(len(K))])
KF=(abs(u)<12.2)&(abs(v)<8.2);AU=[int(np.median(K[c][kk])) for c in range(len(K))];Z0=q[2];print('mis a',AU)
if 'cherche' in sys.argv:
    PQ=json.load(open(P+'m2_paquets.json'));J={}
    for n,l in C['inst'].items():
        if not n.startswith('entrepot_') or '_sol' in n: continue
        f=PQ[n][0];j=J.setdefault(f,json.load(open(P+f+'.json')));o=j['assets'][n];t=o.get('pied');de=o.get('dedans') or []
        if not t or (t[2]-t[0])*(t[3]-t[1])<40: continue
        for m in l:
            g=math.radians(m[3]);X=[m[0]+a*math.cos(g)-b*math.sin(g) for a in(t[0],t[2]) for b in(t[1],t[3])];Y=[m[1]+a*math.sin(g)+b*math.cos(g) for a in(t[0],t[2]) for b in(t[1],t[3])]
            a0,a1,b0,b1=int(R_-max(Y)),int(R_-min(Y))+2,int(min(X)+R_),int(max(X)+R_)+2;ii,jj=np.mgrid[a0:a1,b0:b1];x,y=jj-R_-m[0],R_-ii-m[1];u,v=x*math.cos(g)+y*math.sin(g),-x*math.sin(g)+y*math.cos(g)
            k=(u>t[0]+1)&(u<t[2]-1)&(v>t[1]+1)&(v<t[3]-1)
            for d in de: k&=~((u>d[0]-.3)&(u<d[2]+.3)&(v>d[1]-.3)&(v<d[3]+.3))
            h=H[a0:a1,b0:b1][k]-m[2];w=K[8][a0:a1,b0:b1][k]
            if k.sum()>20 and w.mean()>25: print(n,'libre %d noeuds'%k.sum(),'herbe %d'%w.mean(),'terrain - pied %.2f a %.2f'%(np.percentile(h,5),np.percentile(h,95)),'dedans',len(de))
if 'ecrit' in sys.argv:
    for c in range(len(K)): K[c][KF]=AU[c]
    H[KF]=np.minimum(H[KF],Z0-.12)
    # pas d'herbe dans les pieces : a l'interieur de l'emprise des vrais batiments fermes (et des boites « dedans » des autres), le masque de l'herbe est mis a zero
    import re
    VRAI=re.compile(r'entrepot_(vt_(?!.*sol)|ht_(atelier|bureaux|cantine|chateau|chaudiere|controle|galerie|garde|halle|pompes|turbines)|cf_(bois|club|honneur|virage)|gf_(autos|manege)|pr_(capi|criee|douane)|sf_(coeur|enfants|maternite)|tv_station)')
    PQ=json.load(open(P+'m2_paquets.json'));J={};n0=int((K[8]>0).sum())
    for n,l in C['inst'].items():
        if not n.startswith(('entrepot_','ca_','ev_','gu_')) or '_sol' in n: continue
        f=PQ[n][0]
        if not os.path.exists(P+f+'.json'): continue
        j=J.setdefault(f,None) or json.load(open(P+f+'.json'));J[f]=j;o=j['assets'][n];B=[(q[0]+.3,q[1]+.3,q[2]-.3,q[3]-.3,q[4]) for q in(o.get('dedans') or [])];t=o.get('pied')
        if VRAI.match(n) and t: B.append((t[0]+.6,t[1]+.6,t[2]-.6,t[3]-.6,0.))
        for m in l if B else []:
            g=math.radians(m[3])
            for a0,b0,a1,b1,z0 in B:
                X=[m[0]+a*math.cos(g)-b*math.sin(g) for a in(a0,a1) for b in(b0,b1)];Y=[m[1]+a*math.sin(g)+b*math.cos(g) for a in(a0,a1) for b in(b0,b1)];i0,i1,j0,j1=int(R_-max(Y)),int(R_-min(Y))+2,int(min(X)+R_),int(max(X)+R_)+2
                ii,jj=np.mgrid[i0:i1,j0:j1];x,y=jj-R_-m[0],R_-ii-m[1];u,v=x*math.cos(g)+y*math.sin(g),-x*math.sin(g)+y*math.cos(g);w=(u>a0)&(u<a1)&(v>b0)&(v<b1)&(np.abs(H[i0:i1,j0:j1]-m[2]-z0)<1.1);K[8][i0:i1,j0:j1][w]=0
    ecrit_sol(P+'m2_sol.bin.gz',C,H,K);print('ecrit ; herbe otee dans les pieces :',n0-int((K[8]>0).sum()),'cases')
