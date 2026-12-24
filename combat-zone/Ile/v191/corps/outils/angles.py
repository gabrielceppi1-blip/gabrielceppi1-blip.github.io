import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
J=json.load(open(CO+'f/perso.json')); A=np.frombuffer(open(CO+'f/anim.bin','rb').read(),'<f2').reshape(-1,23,3,4).astype(float)
def tw(Q,d): v=np.array([Q[2,1]-Q[1,2],Q[0,2]-Q[2,0],Q[1,0]-Q[0,1]])@d; return math.degrees(math.atan2(v,np.trace(Q)-d@Q@d))
for k in('vise','marche','court','sprint','repos','recharge','accroupi','voile','z_marche','mort1'):
    s,n=J['clips'][k][:2]; out=[]
    for f in(s,s+n//2):
        m=A[f]; r=[]
        for sd in 'LR':
            a,b,c=(RP[I[f'{sd} {x}']] for x in('UpperArm','Forearm','Hand')); cl,ua,fo,ha=(m[I[f'{sd} {x}'],:,:3] for x in('Clavicle','UpperArm','Forearm','Hand')); d=unit(c-b); t=tw(fo.T@ha,d); e=math.degrees(math.acos(np.clip((fo@d)@(ha@d),-1,1))); d2=unit(b-a); el=math.degrees(math.acos(np.clip((ua@d2)@(fo@d),-1,1))); r.append('%s tour main %4.0f pli poignet %3.0f coude %3.0f tour bras %4.0f'%(sd,t,e,el,tw(cl.T@ua,d2)))
        out.append(' | '.join(r))
    print('%-9s'%k,'\n           '.join(out))
