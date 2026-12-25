"""sort.py: writes the finishers for the game: executions.bin (16-bit numbers) + executions.json"""
from clips import *
import json,time
SORTIE='../data/'
def rot_y(a): return rot([0,1,0],a)
def q16(q): return [int(round(max(-1,min(1,x))*32767)) for x in q]
def p16(p): return [int(round(max(-7.99,min(7.99,x))/8*32767)) for x in p]
def cells(D):
    """the room the two bodies take, as posts: [x, z, lowest, highest]"""
    C_={}
    for i in range(0,D.n,2):
        for P in D.peaux(i):
            for x,y,z in P[P[:,1]>.22]:
                k=(int(np.floor(x/.22)),int(np.floor(z/.22)));o=C_.get(k);C_[k]=(min(o[0],y),max(o[1],y),o[2]+1) if o else (y,y,1)
    return [[round((k[0]+.5)*.22,2),round((k[1]+.5)*.22,2),round(float(o[0]),2),round(float(o[1]),2)] for k,o in sorted(C_.items()) if o[2]>6]
out=[];J={}
for f in TOUS:
    D=f();n=D.n;c={'n':n,'tue':round(D.tue,3),'o':len(out),'sons':sorted(D.k['sons']),'outil':D.k.get('outil',''),'tient':[]}
    if D.k.get('sangle'): c['sangle']=D.k['sangle']
    lg=[]
    for i in range(n):
        D.pose(i);t=i/FPS
        for A in(D.a,D.v):
            y=np.radians(A.tr(t)[0]);Ry=rot_y(y).T;X0=A.c.X[0];o=p16([X0[0],X0[2],y]);o+=p16([0,X0[1],0])[1:2]
            base=np.array([X0[0],0,X0[2]])
            for b in range(22): o+=q16(q_de(Ry@A.c.R[b]))
            for w in(A.W,A.O):
                if w is None: o+=[0]*7
                else: R,g=m22(w);o+=q16(q_de(Ry@R))+p16(Ry@(g-base))
            for x in 'LR':
                a,b,u=A.seg(A.k['main_'+x],t);tl=x=='R' and A.O is not None and A.k.get('outil') and any(k[1] is not None and k[1].kind=='main' and k[0]<=t for k in A.k['outil'])
                op=lambda c:c.o.get('ouvre',{'G':0,'A':.32,'M':.9,'S':.55}[c.kind]);o.append(0 if tl else int(32767*(op(a)+(op(b)-op(a))*ease(u))))
            lg.append(o)
    out+=[x for l in lg for x in l];c['l']=len(lg[0])
    for q,A in(('a',D.a),('v',D.v)):
        for x in 'LR':
            K=A.k['main_'+x]
            j=0
            while j<len(K):
                if K[j][1].kind=='A':
                    k=j
                    while k+1<len(K) and K[k+1][1].kind=='A' and K[k+1][1].b==K[j][1].b: k+=1
                    c['tient'].append([q,x,int(K[j][1].b),K[j-1][0],K[j][0],K[k][0],K[k+1][0] if k+1<len(K) else K[k][0]+.2]);j=k+1
                else: j+=1
    c['place']=cells(D);J[D.nom]=c;print(D.nom,n,'images',len(c['place']),'cases',c['tient'],{k:v for k,v in contacts(D).items()},flush=True);print('   ',bilan(D),flush=True)
np.array(out,np.int16).tofile(SORTIE+'executions.bin.n');json.dump({'v':1,'clips':J},open(SORTIE+'executions.json.n','w'),separators=(',',':'));import os
for n in('executions.bin','executions.json'): os.replace(SORTIE+n+'.n',SORTIE+n);print(n,os.path.getsize(SORTIE+n))
