"""Bodies in movement, drawn without the game: pose.py -- out.jpg body:clip:t[,t…][:yaw] …"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
from regarde import *
import json
J=json.load(open(D+'f/perso.json')); BI=open(D+'f/perso.bin','rb').read(); AN=np.fromfile(D+'f/anim.bin','<f2').reshape(J['images'],-1,4).astype(float); AR=None
def corps(n,l):
    r=J['gens'][n]['lod'][l]; a=np.frombuffer(BI,dtype=[('p','<i2',3),('u','u1'),('o','u1'),('n','i1',4),('t','u1',4),('b','u1',2),('w','u1',2)],count=r['nv'],offset=r['v']); f=np.frombuffer(BI,dtype='<u4' if r.get('big') else '<u2',count=r['ni'],offset=r['i']).reshape(-1,3).astype(int); return a,f,r.get('teint',0)
def arme():
    global AR
    if AR is None:
        d=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/essais/armes.json')); P=[];N=[];F=[];at=0
        for k in('m4','m4_chargeur','m4_crosse'):
            if not isinstance(d.get(k),list): continue
            for m in d[k]: p=np.array(m['p']).reshape(-1,3); P.append(p);N.append(np.array(m['n']).reshape(-1,3)); F.append((np.array(m['i']) if m['i'] else np.arange(len(p))).reshape(-1,3)+at); at+=len(p)
        AR=np.vstack(P)+[0,-.055+.093,.083-.083],np.vstack(N),np.vstack(F)
    return AR
def fait(n,clip,t,yaw,l=1,w=300,h=400,zoom=190,gun=False,cy=.9):
    a,f,te=corps(n,l); s,k,_,lo=J['clips'][clip]; M=AN[s+min(k-1,int(t*k))].reshape(-1,3,4); p=a['p']/32767*2.5; nn=a['n'][:,:3]/127.; w0=a['w'][:,0:1]/255.; q=0;m=0
    for i,ww in((0,w0),(1,1-w0)): B_=M[a['b'][:,i]]; q=q+ww*(np.einsum('nij,nj->ni',B_[:,:,:3],p)+B_[:,:,3]); m=m+ww*np.einsum('nij,nj->ni',B_[:,:,:3],nn)
    im=Image.open(D+f'f/p_{n}.webp'); T=a['t']; O=a['o']/255.; 
    if gun:
        P2,N2,F2=arme(); G=M[22]; P2=P2@G[:,:3].T+G[:,3]; N2=N2@G[:,:3].T; big=np.asarray(im.convert('RGBA')).copy(); big[:6,:6]=(60,62,64,255); im=Image.fromarray(big); T=np.vstack([T,np.tile(np.array([100,0,100,0],'u1'),(len(P2),1))]); f=np.vstack([f,F2+len(q)]); q=np.vstack([q,P2]); m=np.vstack([m,N2]); O=np.r_[O,np.ones(len(P2))]
    return peint(q,m,T,O,f,te,im,w,h,0,cy,zoom,yaw)
if __name__=='__main__':
    A=sys.argv[sys.argv.index('--')+1:]; I_=[]
    for x in A[1:]:
        q=x.split(':'); n,c=q[:2]; yaw=float(q[3]) if len(q)>3 else .5
        for t in q[2].split(','): i=fait(n,c,float(t),yaw,gun=n in('soldat','soldat2','raid') and c not in('voile',) and 'mort' not in c,cy=.95 if n not in('behemoth','colosse') else .9,l=1); ImageDraw.Draw(i).text((4,4),f'{n} {c} {t}',fill='red'); I_.append(i)
    c=7; S=Image.new('RGB',(300*min(c,len(I_)),400*(-(-len(I_)//c)))); [S.paste(i,(300*(k%c),400*(k//c))) for k,i in enumerate(I_)]; S.save(A[0],quality=84)
