"""perce_portes.py DOSSIER_PRET... [--ecrit] : un mur invisible barre-t-il une porte ? Le decoupe a la taille de la porte (le mur garde le reste). Sans --ecrit : dit seulement. Relancable."""
import sys,json,glob,os,math,numpy as np
E='--ecrit' in sys.argv;tot=per=0
def coupe(P,k,s,v):      # garde le cote s*(p[k]-v)>=0 d'un polygone
    O=[]
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)];da,db=s*(a[k]-v),s*(b[k]-v)
        if da>=0: O.append(a)
        if (da>0)!=(db>0) and abs(da-db)>1e-9: O.append(a+(b-a)*(da/(da-db)))
    return O
for D in [a for a in sys.argv[1:] if a[0]!='-']:
    for f in sorted(glob.glob(D.rstrip('/')+'/entrepot_*.json')):
        J=json.load(open(f));b=f[:-5]+'.bin';ch=False
        if not os.path.exists(b): continue
        R=open(b,'rb').read()
        for n,A in J['assets'].items():
            c=A.get('col')
            if not c or not A.get('battants'): continue
            T=np.frombuffer(R,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);T=list(T);n0=len(T);tr=0
            for q in A['battants']:
                tot+=1;a=math.radians(q['a']);w,h=q['w'],q.get('h',2.1);u=np.array([math.cos(a),math.sin(a)]);v=np.array([-u[1],u[0]]);s_=q.get('s',1);C=np.array([q['x']+s_*u[0]*w/2,q['y']+s_*u[1]*w/2]);N=[];t0=tr
                for t in T:
                    L=np.stack([(t[:,:2]-C)@u,t[:,2]-q['z'],(t[:,:2]-C)@v],1);e=w/2-.02
                    if L[:,2].max()-L[:,2].min()>.02 or abs(L[0,2])>.34 or L[:,0].max()<-e+.05 or L[:,0].min()>e-.05 or L[:,1].max()<.35 or L[:,1].min()>h-.15 or L[:,1].max()-L[:,1].min()<.05: N.append(t);continue
                    M=coupe(coupe(coupe(coupe(list(L),0,1,-e),0,-1,e),1,1,.03),1,-1,h)      # la part qui barre la porte
                    if len(M)<3 or abs(sum(M[i][0]*M[(i+1)%len(M)][1]-M[(i+1)%len(M)][0]*M[i][1] for i in range(len(M))))/2<.02: N.append(t);continue
                    tr+=1;P=list(L);bouts=[coupe(P,0,-1,-e),coupe(P,0,1,e)];m=coupe(coupe(P,0,1,-e),0,-1,e);bouts+=[coupe(m,1,1,h) if len(m)>2 else [],coupe(m,1,-1,.03) if len(m)>2 else []]
                    for g in bouts:
                        for i in range(1,len(g)-1):
                            x=np.array([g[0],g[i],g[i+1]])
                            if np.linalg.norm(np.cross(x[1]-x[0],x[2]-x[0]))>1e-4: N.append(np.concatenate([C+x[:,:1]*u+x[:,2:]*v,x[:,1:2]+q['z']],1))
                T=N
                if tr>t0: print('MUR INVISIBLE',n,[round(q[k],2) for k in('x','y','z','a','w')],'formes',tr-t0)
            if tr:
                per+=1;ch=True;x=np.array(T,dtype='<f4').tobytes();R+=b'\0'*(-len(R)%4);c['p'],c['n']=len(R),len(T);R+=x
        if ch and E: open(b,'wb').write(R);json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('PORTES',tot,'batiments a percer',per,'ecrit' if E else 'rien ecrit')
