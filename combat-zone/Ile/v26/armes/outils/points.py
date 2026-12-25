"""Every mounting point of the ten against the true surface: distance in mm, and the height of the surface right there."""
import json,numpy as np,subprocess
S='/tmp/claude-0/s/676820219990/scratchpad/v26/armes/';D=S+'data/';J=json.load(open(D+'plus_armes_v26.json'));B=open(D+'plus_armes_v26.bin','rb').read()
A=json.loads(subprocess.run(['node','--input-type=module','-e',f"import('{S}neuf/neuves_d.mjs').catch(()=>0);const fs=await import('fs');const m=await import('data:text/javascript;base64,'+Buffer.from(fs.readFileSync('{S}neuf/neuves_d.js')).toString('base64'));console.log(JSON.stringify(m.L))"],capture_output=True,text=True).stdout)
def tri(a):
    o=[]
    for p in J['assets'][a]['parts']['near']:
        q=np.frombuffer(B,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);o.append(q[np.frombuffer(B,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).astype(int)])
    return np.concatenate(o).reshape(-1,3,3)
def dense(T,n=90000):
    a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);r=np.random.default_rng(1);i=r.choice(len(T),n,p=a/a.sum());u=r.random((n,2));m=u.sum(1)>1;u[m]=1-u[m];t=T[i];return t[:,0]+(t[:,1]-t[:,0])*u[:,:1]+(t[:,2]-t[:,0])*u[:,1:]
for q in A:
    a=q['arme'];k=[a[x] for x in('m','slide','bolt','pump','stock') if a.get(x)];P=dense(np.concatenate([tri(x) for x in k]));M=dense(tri(a['mag']),20000) if a.get('mag') else None;o=[]
    def au(y,x0=0,w=.012,l=.010):s=P[(abs(P[:,1]-y)<l)&(abs(P[:,0]-x0)<w)];return (round(s[:,2].min()*1e3),round(s[:,2].max()*1e3)) if len(s) else None
    o.append(f"rail {a['rail'][1]*1e3:.0f} surface {au(a['rail'][0])}")
    if a.get('under'):o.append(f"dessous {a['under'][1]*1e3:.0f} surface {au(a['under'][0])}")
    s=P[(abs(P[:,1]-a['side'][0])<.012)&(abs(P[:,2]-a['side'][1])<.012)];o.append(f"côté {a['side'][2]*1e3:.0f} surface {round(s[:,0].max()*1e3) if len(s) else None}")
    f=P[P[:,1]>P[:,1].max()-.01];o.append(f"bouche {a['muzzle'][0]*1e3:.0f} bout {P[:,1].max()*1e3:.0f} centre x{f[:,0].mean()*1e3:.0f} z{(f[:,2].min()+f[:,2].max())*500:.0f}")
    h=a['hand'];o.append(f"main {h[0]} {(h[2]-(h[3] if h[0]=='garde' else 0))*1e3:.0f} surface {au(h[1])}")
    g=P[(abs(P[:,2]-a['grip'][1])<.006)&(P[:,1]<-.012)&(P[:,1]>-.12)&(abs(P[:,0])<.03)];o.append(f"poignée {a['grip'][0]*1e3:.0f} surface {(round(g[:,1].min()*1e3),round(g[:,1].max()*1e3)) if len(g) else None}")
    t=[P[(abs(P[:,1]-y)<.03)&(abs(P[:,0])<.02)][:,2].max()*1e3 for y in(-.06,0,.06,.12,.2,.3,.4,.5,.6,.7) if (abs(P[:,1]-y)<.03).sum()>9];o.append(f"mire {a['iron'][0]*1e3:.1f} plus haut {max(t):.1f}")
    if M is not None:o.append(f"puits {a['well']} chargeur y{M[:,1].min()*1e3:.0f}..{M[:,1].max()*1e3:.0f} z{M[:,2].min()*1e3:.0f}..{M[:,2].max()*1e3:.0f} bas {q['recharge'].get('bas')}")
    if q['recharge'].get('pt'):
        p=q['recharge']['pt'];v=np.array([p[0],-p[2],p[1]]);o.append(f"levier à {np.linalg.norm(P-v,axis=1).min()*1e3:.0f} mm")
    print(a['n'],'|',' | '.join(o))
