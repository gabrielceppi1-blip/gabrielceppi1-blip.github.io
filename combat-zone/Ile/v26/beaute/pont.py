"""python3 pont.py [ecrit] : the decks of LA CENDREE (ind_peint, paint 11, looking up) become true wooden decks: they move to the part ind_planches of the same layer. Same points, same triangles, no other face touched."""
import json,sys,os,shutil
import numpy as np
M='/tmp/claude-0/s/676820219990/scratchpad/v26/lieux/modeles/navire_quai';SV='/tmp/claude-0/s/676820219990/scratchpad/v26/beaute/navire_quai.avant'
src=SV if os.path.exists(SV+'.bin') else M
d=json.load(open(src+'.json'));b=bytearray(open(src+'.bin','rb').read());A=d['assets']['navire_quai'];OCT={'p':(np.uint16,4),'r':(np.int8,4),'u':(np.float32,2),'c':(np.uint8,4),'k':(np.uint8,4)}
def lit(p):
    n=p['n'];o={k:np.frombuffer(bytes(b),t,n*c,p[k]).reshape(-1,c).copy() for k,(t,c) in OCT.items() if k in p and isinstance(p[k],int)}
    o['P']=o['p'][:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);o['x']=np.frombuffer(bytes(b),np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3).astype(int);return o
def met(a):
    while len(b)%4: b.append(0)
    o=len(b);b.extend(a.tobytes());return o
def ecrit(p,o):
    mn=o['P'].min(0);sz=np.maximum(o['P'].max(0)-mn,1e-5);q=o['p'].copy();q[:,:3]=np.round((o['P']-mn)/sz*65535);p['mn']=[round(float(v),5) for v in mn];p['sz']=[round(float(v),5) for v in sz];o['p']=q;p['n']=len(q)
    for k,(t,c) in OCT.items():
        if k in o: p[k]=met(o[k].astype(t))
    p['i']=int(o['x'].size);p['w']=int(len(q)>65535);p['x']=met(o['x'].astype(np.uint32 if p['w'] else np.uint16).ravel())
def garde(o,T):
    u,i=np.unique(T,return_inverse=True);return {**{k:v[u] for k,v in o.items() if k!='x'},'x':i.reshape(-1,3)}
FIL=1
if __name__=='__main__':
    print({k:v for k,v in A['parts']['near'][0].items()});tot=0
    for l in('near','moyen','far'):
        L=A['parts'][l];W=next(p for p in L if p['m']=='ind_planches');w=lit(W)
        if l=='near':
            s=(w['r'][:,2]>100)&(abs(w['P'][:,2]-4.4)<.05);X=np.c_[w['P'][s][:,:2],np.ones(s.sum())];print('uv des planches = (x,y,1) x',np.linalg.lstsq(X,w['u'][s],rcond=None)[0].round(3).tolist())
        for p in[p for p in L if p['m']=='ind_peint']:
            o=lit(p);x=o['x'];P=o['P'];N=np.cross(P[x[:,1]]-P[x[:,0]],P[x[:,2]]-P[x[:,0]]);ar=np.linalg.norm(N,axis=1)/2;z=P[x][:,:,2]
            up=(o['r'][x[:,0],2]>110)&(o['c'][x][:,:,3]==11).all(1)&(np.ptp(z,axis=1)<.02);nv=[round(float(v),2) for v in z[up].mean(1)];S_=sorted(set(nv));G={v:round(float(ar[up][np.array(nv)==v].sum()),1) for v in S_};pont=[v for v in S_ if v>4.3 and G[v]>1];print(l,'niveaux',G);m=up.copy();m[up]=np.isin(nv,pont)
            if not m.any(): continue
            k=garde(o,x[m]);k['u'][:]=np.c_[k['P'][:,1]/2,k['P'][:,0]/2] if '-t' in sys.argv else k['u'];tot+=m.sum();k['c'][:,3]=0
            k['u']=np.c_[k['P'][:,0]/2,-k['P'][:,1]/2].astype(np.float32) if FIL else np.c_[-k['P'][:,1]/2,k['P'][:,0]/2].astype(np.float32)
            n0=len(w['p']);w={**{q:np.concatenate([w[q],k[q]]) for q in w if q!='x'},'x':np.concatenate([w['x'],k['x']+n0])};r=garde(o,x[~m]);ecrit(p,r);print(l,'triangles passés',int(m.sum()),'aire',round(float(ar[m].sum())))
        ecrit(W,w)
    # everything written again side by side, nothing dead left in the file
    c_=b;b=bytearray()
    for l,L in A['parts'].items():
        for p in L:
            b,c_=c_,b;o=lit(p);b,c_=c_,b
            for k,(t_,c) in OCT.items():
                if k in p: p[k]=met(o[k])
            p['x']=met(o['x'].astype(np.uint32 if p['w'] else np.uint16).ravel())
    while len(b)%4: b.append(0)
    q=A['col']['p'];A['col']['p']=len(b);b.extend(c_[q:q+A['col']['n']*36])
    if 'ecrit' in sys.argv:
        if src==M: shutil.copy(M+'.bin',SV+'.bin');shutil.copy(M+'.json',SV+'.json')
        for e,c in(('.bin',bytes(b)),('.json',json.dumps(d,ensure_ascii=False,separators=(',',':')).encode())):
            open(M+e+'.n','wb').write(c);os.replace(M+e+'.n',M+e)
    print('triangles',tot,'octets',os.path.getsize(src+'.bin'),'->',len(b))
