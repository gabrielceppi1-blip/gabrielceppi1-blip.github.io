import json,numpy as np
from scipy.spatial import cKDTree
W=json.load(open('o/m2_reseau.json'))['W'];R=W[0];pr=np.array(R['P'])*[1,-1];hr=np.array(R['h']);fr=R['f'];K=cKDTree(pr);H=np.fromfile('t/H1.f32','<f4').reshape(2561,2561);H0=np.fromfile('t/H0.f32','<f4').reshape(2561,2561)
at=lambda H,p:float(H[int(round(1280-p[1])),int(round(p[0]+1280))])
for w in W[1:]:
    p=np.array(w['P'])*[1,-1];d,k=K.query(p);i=0
    while i<len(p):
        if d[i]<3:
            j=i
            while j<len(p) and d[j]<3: j+=1
            m=i+int(d[i:j].argmin());print('rail x %-10s'%w['nom'],p[m].round(),'route %.1f rail %.1f ecart %.1f'%(w['h'][m],hr[k[m]],w['h'][m]-hr[k[m]]),'pont route',w['f'][m],'pont rail',fr[k[m]],'sol',round(at(H0,p[m]),1));i=j
        i+=1
# routes entre elles
for a in range(1,len(W)):
    pa=np.array(W[a]['P'])*[1,-1];Ka=cKDTree(pa)
    for b in range(a+1,len(W)):
        p=np.array(W[b]['P'])*[1,-1];d,k=Ka.query(p);i=int(d.argmin())
        if d[i]<4:
            e=W[b]['h'][i]-W[a]['h'][k[i]]
            if abs(e)>.5: print('ROUTES',W[a]['nom'],W[b]['nom'],p[i].round(),round(e,1))
