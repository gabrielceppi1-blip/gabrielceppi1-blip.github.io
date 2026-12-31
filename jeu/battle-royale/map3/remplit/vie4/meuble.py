"""meuble.py i n [regex] : meuble les pieces atteintes a pied qui sont vides ou presque -> t_i.json, meme forme que tirage_*.json de l'equipe batiments. Pose et controles de place : cuire.Niveau.pose."""
from pieces import *
from cuire import RP
VOIE=next(np.array([p[:2] for p in v],float) for v in json.load(open(S+'train/ligne.json')).values() if isinstance(v,list) and len(v)>3000);TV=cKDTree(VOIE)
TIR={};RESTE=[]
for f in glob.glob(S+'remplit/batiments/essai/tirage_*.json'):
    for n,q,g,o in json.load(open(f)):
        if g.startswith('piece'): TIR.update({(m[0],round(m[1],1),round(m[2],1)):g.split()[1] for m in o})
def tri(n):
    P=KIT[n][1]['parts'];return sum(p.get('i',p['n']) for p in (P.get('near') or next(iter(P.values()))))//3
_t={}
def poids(L): return sum(_t.setdefault(m[0],tri(m[0])) for m in L)
def mural(N,nom,L,z,rng):
    """un cadre, une horloge : ne prend pas de place au sol, seules les portes comptent"""
    if not hasattr(N,'Xm'): N.Xm=dilate(N.D,.3)
    ob,M,X=N.ob.copy(),N.M.copy(),N.X;N.X=N.Xm;N.passe=lambda *a:True
    try: return N.pose(nom,L,z,rng,None,.5,1.)
    finally: del N.passe;N.X=X;N.ob[:]=ob;N.M[:]=M
def batiment4(m,q,li):
    rng=np.random.default_rng(zlib.crc32(('v4 %s %.1f %.1f'%(m,q[0],q[1])).encode()));B=Bat(m,q);cle='%s|%.2f|%.2f'%(m,q[0],q[1]);fam=famille(m);cyc=F4.get(fam,F4['logement']).split();R=[];S_=collections.Counter();tot=0;vus=collections.Counter();rang=int(rng.integers(len(cyc)));prec=None;pris=[]
    if TV.query(q[:2])[0]<25: return R,S_
    for L,M,F in B.niveaux():
        RP[:]=[1.2,1.2];N=Niveau(B,L,M,F,None);N2=None
        for z,ar,la0,pa in pieces(B,N,L,M,F,atteint(B,L,cle)):
            S_['pieces']+=1;pal=ar<9 and float(dilate(N.ESC,1.3)[z].mean())>.5;sl=tuple(slice(max(x.start-6,0),x.stop+6) for x in nd.find_objects(z.astype(int))[0]);dans=nd.binary_fill_holes(nd.binary_closing(np.pad(z[sl],8),disque(.7)))[8:-8,8:-8]&~z[sl]
            bati=max(0.,float((dans&(B.obstacle(L)[sl]<1.3)&~B.mur(L,1.5)[sl]&(N.ob[sl]>.05)).sum())*CEL*CEL-.45*len(la0));nb=len(la0)+int(bati/.8)      # les meubles que le batiment a dans son modele
            vide=not la0 and nb<1;cat='hors_atteinte' if pa<.15 else 'palier' if pal else 'vraies';S_['sans_objet']+=not la0;S_['deja_meublees_par_le_batiment']+=not la0 and not vide
            if vide: S_['vides_'+cat]+=1
            if pa<.15 or pal: continue
            large=2*nd.distance_transform_edt(np.pad(z,1)).max()*CEL;cou=large<1.75;but=min(4,max(1,ar/3)) if cou else np.interp(ar,[3,6,12,25,60,200],[2,4,5,7,10,14])
            if nb>=max(1,but*.7): continue
            anc=[TIR.get((k,round(p[0],1),round(p[1],1))) for k,p in la0];anc=[a for a in anc if a]
            if cou: ty,C_=('couloir',T4['couloir'])
            elif anc: ty=anc[0];C_=PIECES[ty]+['cadres|cadre1' if fam in('logement','hotel','cafe','theatre') else 'horloge1']
            else:
                ch=MINI if ar<6 else cyc
                for _ in ch:
                    rang+=1;ty=ch[rang%len(ch)]
                    if ty!=prec: break
                if ar>=8 and li in GRANDES and rng.random()<.1: ty='dortoir'      # des soldats sont passes par la
                C_=T4[ty]
            prec=ty;ici=[];murs=0;noms={k for k,_ in la0};p=0
            for tour in (0,1):
                if tour and (nb+len(ici)-murs>=but*.7 or cou and ici): break
                if tour:
                    if N2 is None: RP[:]=[.8,.9];N2=Niveau(B,L,M,F,None);RP[:]=[1.2,1.2];N2.ob=N.ob;N2.M=N.M      # deuxieme essai : 80 cm aux portes
                    K=N2
                else: K=N
                for x in C_+(C_[1:] if ar>40 else []):
                    if nb+len(ici)-murs>=but: break
                    al=sorted(x.lstrip('>').split('|'),key=lambda k:(k in pris,vus[k]>1))
                    for k in al:
                        nom,lo=existe(k)
                        if not lo or nb+len(ici)-murs+len(lo)>but+3 or (k in pris and not(ar>25 and k in SERIE)) or (lo[0][0] in noms and k not in SERIE) or poids(lo)>7000 or tot+poids(lo)>25000: continue
                        mu=all(a[0].startswith(MURAL) for a in lo)
                        if mu and murs: continue      # un seul ensemble au mur par piece
                        r=mural(K,nom,lo,z,rng) if mu else K.pose(nom,lo,z,rng,None,.8 if ar<7 or cou or tour and not la0 and not ici else 1.2,.7 if tour else .85)
                        if r:
                            o=[[a,*[round(float(v),3) for v in (*monde(u,v_,q),h+q[2])],round((t+q[3])%360,2)] for a,u,v_,h,t in r]
                            if min(TV.query([a[1:3] for a in o])[0])<25: continue
                            ici+=o;murs+=len(o) if mu else 0;tot+=poids([(a[0],) for a in o]);pris.append(k);vus[k]+=1;noms|={lo[0][0]};R.append([m,[round(v,2) for v in q[:3]],'piece %s %d'%(ty,p),o]);p+=1;break
            if ici: S_['meublees' if vide else 'completees']+=1;S_['T '+ty]+=1;S_['objets']+=len(ici)
            elif vide: S_['restent_vides']+=1;S_['dont_couloirs']+=int(cou);RESTE.append([m,round(L,1),round(ar,1),round(large,1),*[round(float(v)) for v in monde(*(np.argwhere(z).mean(0)*CEL+B.o[:2]),q)]])
            pris=pris[-4:]
    S_['maxtri']=tot;return R,S_
if __name__=='__main__':
    import collections;a,n=map(int,sys.argv[1:3]);R=[];T=collections.Counter();t=time.time();mx=0
    for b in json.load(open('liste.json'))[a::n]:
        if len(sys.argv)>3 and not re.search(sys.argv[3],b[0]): continue
        r,s=batiment4(*b);mx=max(mx,s.pop('maxtri',0));R+=r;T.update(s)
        if len(sys.argv)>3: print(b[0],famille(b[0]),dict(s))
    json.dump([R,dict(T),mx,RESTE],open('t_%d.json'%a,'w'),ensure_ascii=False,default=int);print(a,dict(T),'triangles au plus par batiment',mx,round(time.time()-t),'s')
