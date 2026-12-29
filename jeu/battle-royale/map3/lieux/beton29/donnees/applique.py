"""python3 applique.py <dossier pret> [dossier pret du kit] : pose TOLE-FROIDE (quartier temoin) dans les donnees de l'ile du moment. Rejouable : garde l'etat d'avant dans *.avant.* (si une autre equipe a change les donnees entre-temps, effacer d'abord les *.avant.*)"""
import json,os,sys,shutil,gzip,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,ICI)
import plan31 as PL, terrain31 as TE
P=sys.argv[1].rstrip('/')+'/';KP=(sys.argv[2].rstrip('/') if len(sys.argv)>2 else ICI+'../pret')+'/'
if os.path.realpath(P)!=os.path.realpath(KP):
    for n in os.listdir(KP):
        if n.startswith(('tf_','entrepot_tf_','cheminee_tf','grue_tf')) and not n.endswith('.tmp'): shutil.copyfile(KP+n,P+n)
def avant(n):
    a=P+n.replace('.','.avant.',1)
    if not os.path.exists(a): shutil.copyfile(P+n,a)
    return a
C=json.load(open(avant('m2_carte.json')));H,S=TE.lis(avant('m2_sol.bin.gz'),C);H0=H.copy();TE.refait(H,S);TE.ecrit(P+'m2_sol.bin.gz',C,H,S)
def sol(x,y,h=H): i,j=768-y,x+768;a,b=int(i),int(j);f,g=i-a,j-b;return float((h[a,b]*(1-f)+h[a+1,b]*f)*(1-g)+(h[a,b+1]*(1-f)+h[a+1,b+1]*f)*g)
def dr(x,y): u,v=PL.L(x,y);return float(TE.droute(np.array([u]),np.array([v]))[0])
Q=TE.quartier;otes=0
for n in list(C['inst']):
    L=[]
    for m in C['inst'][n]:
        if not Q(m[0],m[1],1.5): 
            u,v=PL.L(m[0],m[1])
            if abs(sol(m[0],m[1])-sol(m[0],m[1],H0))>.02: m=list(m);m[2]=round(m[2]+sol(m[0],m[1])-sol(m[0],m[1],H0),2)
            L.append(m);continue
        d=dr(m[0],m[1])
        if n=='lampadaire_route' and d<6.5: m=list(m);m[2]=round(m[2]+sol(m[0],m[1])-sol(m[0],m[1],H0),2);L.append(m)
        elif d<3.4 and not n.startswith(('arbre','sapin','buisson','rocher','souche')): L.append(m)
        else: otes+=1
    C['inst'][n]=L
vb=[b['n'] for b in C['bat'] if Q(b['x'],b['y'],1.)];C['bat']=[b for b in C['bat'] if not Q(b['x'],b['y'],1.)];C['etages']=[e for e in C['etages'] if not Q(e['x'],e['y'],1.)]
C['inst']={n:L for n,L in C['inst'].items() if n not in vb or any(b['n']==n for b in C['bat'])}
for n,u,v,z,a in PL.BAT:
    x,y=PL.W(u,v);C['bat'].append(dict(n=n,voulu=n,x=round(x,3),y=round(y,3),z=z,tour=(PL.TOUR+a)%360,lieu='TÔLE-FROIDE'));C['inst'][n]=[[round(x,3),round(y,3),z,(PL.TOUR+a)%360]]
for n,u,v,z,a in PL.INST: x,y=PL.W(u,v);C['inst'].setdefault(n,[]).append([round(x,3),round(y,3),round(z,3),round((PL.TOUR+a)%360,2)])
for n,u,v,z,a in PL.EXT:
    x,y=PL.W(u,v);m0=(C['inst'].get(n) or [[0,0,0,0,1,0]])[0];C['inst'].setdefault(n,[]).append([round(x,2),round(y,2),round(sol(x,y),2),round((PL.TOUR+a)%360),*m0[4:]])
for k in('dessous','tranchees'):   # le sol force sous les anciens batiments : sinon il traverse les planchers neufs
    l=C[k];C[k]=[v for i,z in zip(l[::2],l[1::2]) if not Q(i%C['N']-768,768-i//C['N'],3.) for v in(i,z)]
for k in('soutiens','planchers'): C[k]=[s for s in C[k] if not Q(s[0],s[1],1.)]
C['coffres']=[c for c in C['coffres'] if not(c[4]=='TÔLE-FROIDE' or Q(c[0],c[1],1.))]
for u,v,z,a in PL.COFFRES: x,y=PL.W(u,v);C['coffres'].append([round(x,2),round(y,2),round(z,2),round((PL.TOUR+a)%360),'TÔLE-FROIDE'])
json.dump(C,open(P+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
K=json.load(open(KP+'tf_kit.json'));PQ=json.load(open(avant('m2_paquets.json')));PQ.update({n:['tf_kit'] for n in K['assets']});PQ.update({b[0]:[b[0]] for b in PL.BAT});json.dump(PQ,open(P+'m2_paquets.json','w'))
# the far shapes : each point wears the mean colour of its picture
from PIL import Image
J=json.load(open(avant('m2_loin.json')));B=bytearray(gzip.open(avant('m2_loin.bin.gz')).read());moy={};PAL=[[1,1,1],[.80,.47,.05],[.10,.19,.13],[.36,.075,.05],[.13,.23,.36],[.50,.52,.50],[.13,.14,.145],[.19,.205,.115],[.76,.69,.53],[.62,.22,.05],[.36,.47,.50],[.30,.42,.34],[.20,.12,.075],[.035,.036,.04],[.50,.39,.23],[.24,.05,.06],[.74,.43,.37],[.86,.68,.33],[.42,.58,.70],[.50,.63,.44],[.90,.88,.82]]
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def coul(m,d):
    if m not in moy:
        f=KP+str(d.get('couleur'));moy[m]=lin(np.asarray(Image.open(f).convert('RGB').resize((32,32)),float)/255).reshape(-1,3).mean(0) if os.path.exists(f) else np.ones(3)*(.05 if m in('ind_noir',) else .62)
    return moy[m]
def met(a):
    while len(B)%4: B.append(0)
    r=len(B);B.extend(a.tobytes());return r
for n,*_ in PL.BAT:
    j=json.load(open(KP+n+'.json'));b=open(KP+n+'.bin','rb').read();pos,nor,col,idx,v0=[],[],[],[],0
    for p in j['assets'][n]['parts']['far']:
        if 'signes' in p['m'] or 'wire' in p['m']: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);c=np.tile(coul(p['m'],j['mats'].get(p['m'],{})),(p['n'],1));k=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4)
        if p['m'] in('ind_peint','ind_tole','ind_toile'): c=np.array(PAL)[np.minimum(k[:,3],20)]
        c=c*(1-.45*k[:,2:3]/255);pos.append(q);nor.append(np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4));col.append(c);idx.append(np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx);assert v0<65536;cc=np.full((v0,4),255,'u1');cc[:,:3]=np.round(np.clip(np.concatenate(col),0,1)*255)
    J[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')))
json.dump(J,open(P+'m2_loin.json','w'));open(P+'m2_loin.bin.gz','wb').write(gzip.compress(bytes(B),9))
if os.path.exists(P+'m2_jeu.json') and os.path.exists(ICI+'bots31.json'):
    G=json.load(open(avant('m2_jeu.json')));N=json.load(open(ICI+'bots31.json'));bo=G['bots'];g=[i for i,p in enumerate(bo['points']) if not(Q(p[0],p[1],1.) and dr(p[0],p[1])>3.5)];re={i:k for k,i in enumerate(g)};pts=[bo['points'][i] for i in g];li=[[re[a],re[b]] for a,b in bo['liens'] if a in re and b in re];n0=len(pts);pts+=N['points'];li+=[[a+n0,b+n0] for a,b in N['liens']];r=0
    for k,p in enumerate(N['points']):
        if p[3]==2:
            for i in range(n0):
                q=pts[i]
                if (q[0]-p[0])**2+(q[1]-p[1])**2<64 and abs(q[2]-p[2])<1.6 and dr(p[0],p[1])<6: li.append([i,n0+k]);r+=1
    bo['points'],bo['liens']=pts,li;json.dump(G,open(P+'m2_jeu.json','w'));print('bots',n0,'+',len(N['points']),'points,',r,'raccords a la route')
# les cours et allees des anciens batiments (surfaces de m2_voies) passaient au travers des planchers neufs : leurs triangles sont vides, la route reste
V=json.load(open(P+'m2_voies.json'));b=bytearray(gzip.open(avant('m2_voies.bin.gz')).read());vu={}
for f in V:
    x0,y0,z0=f['mn'];x1,z1=x0+f['sz'][0],z0+f['sz'][2]
    if x1<190 or x0>375 or -z0<-130 or -z1>70: continue
    q=np.frombuffer(b,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);ty='<u4' if f['nv']>65535 else '<u2';ix=np.frombuffer(b,ty,f['ni'],f['x']).reshape(-1,3).copy();c=q[ix].mean(1);x,y=c[:,0],-c[:,2];u,v=(x-PL.O[0]-(y-PL.O[1]))*PL.K,(x-PL.O[0]+(y-PL.O[1]))*PL.K
    d=np.zeros(len(c),bool)
    for A_,B_,C_,D_,_ in PL.PADS: d|=(u>A_-1)&(u<B_+1)&(v>C_-1)&(v<D_+1)
    d&=TE.droute(u,v)>4.6
    if d.any(): ix[d]=ix[d][:,:1];b[f['x']:f['x']+ix.nbytes]=ix.astype(ty).tobytes();vu[f['n']]=vu.get(f['n'],0)+int(d.sum())
open(P+'m2_voies.bin.gz','wb').write(gzip.compress(bytes(b),9));print('voies : triangles enleves',vu)
print('otes',otes,'objets et',vb,'; poses',len(PL.INST),'objets',len(PL.BAT),'batiments',len(PL.COFFRES),'coffres')
