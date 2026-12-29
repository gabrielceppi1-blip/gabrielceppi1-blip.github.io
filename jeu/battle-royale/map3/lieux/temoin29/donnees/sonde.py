import json,numpy as np,sys
def lit(d,k,n,c):
    j=json.load(open(d+k+'.json'));b=open(d+k+'.bin','rb').read();o=[]
    for p in j['assets'][n]['parts'][c]:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);nr=np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4)[:,:3]/127.;x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3);o.append((p['m'],q,nr,x,p))
    return o
if __name__=='__main__':
    D='/tmp/claude-0/s/676820219990/scratchpad/equipes/'+sys.argv[1]+'/'
    for c in('near','moyen','far'):
        for m,q,nr,x,p in lit(D,'tf_kit',sys.argv[2],c):
            t=q[x];g=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);a=np.linalg.norm(g,axis=1)/2;g/=np.linalg.norm(g,axis=1)[:,None]+1e-12;ns=nr[x].mean(1);ac=(g*ns).sum(1)
            cen=t.mean(1);S=lambda k:round(float(a[k].sum()),1)
            print(c,m,len(x),'accord',round(float(np.average(ac,weights=a)),2),'mur S dehors',S((g[:,1]<-.5)&(cen[:,1]<-1.1)),'mur S dedans',S((g[:,1]>.5)&(cen[:,1]<-1.1)),'toit dessus',S((g[:,2]>.5)&(cen[:,2]>2.4)),'toit dessous',S((g[:,2]<-.5)&(cen[:,2]>2.4)),{k:v for k,v in p.items() if k not in('mn','sz')} if m=='ind_tf_bleu' else '')
