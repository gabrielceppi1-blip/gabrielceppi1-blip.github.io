# The whole film as one hears it in the game: music .62, noises .95, voices 1.15; music and noises step back when somebody speaks. → sons/f/film2_son.wav, and what it measures.
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base2 import *
n=int((TOT+3.5)*SR);M=lit('fin2_musique')[:n];M=np.pad(M,((0,n-len(M)),(0,0)));duck=np.ones(n,np.float32);V=[]
for k in DIT:
    for v,q in DIT[k]:
        if not os.path.exists(MAT+f'pret/fin2_{v}.mp3'):print('VOIX ABSENTE',v);continue
        a=lit('fin2_'+v);V.append((DEB[k]+q,a,v));i=int((DEB[k]+q)*SR);duck[i:i+len(a)]=.52
w=int(.18*SR);duck=np.convolve(duck,np.hanning(w)/np.hanning(w).sum(),'same');BG=M*.62*duck[:,None]
for k in DUR:i=int(DEB[k]*SR);L=lit('fin2_'+k)[1105:] if 0 else lit('fin2_'+k);L=L[:n-i];BG[i:i+len(L)]+=L*.95*(duck[i:i+len(L),None]*.45+.55)
T=BG.copy()
for s,a,v in V:i=int(s*SR);T[i:i+len(a)]+=a[:n-i]*1.15
print('crête avant',round(float(np.abs(T).max()),2),'; dépasse',round(float((np.abs(T)>1).mean()*100),3),'%');T=doux(T*1.0,.97);ecrit(T,MAT+'sons/f/film2_son.wav')
for s,a,v in V:i=int(s*SR);d=rms(a*1.15)-rms(BG[i:i+len(a)]);print('%6.1f s %-6s voix %.1f fond %.1f écart %+.1f%s'%(s,v,rms(a*1.15),rms(BG[i:i+len(a)]),d,'  FAIBLE' if d<4 else ''))
print('par seconde');[print('  %-10s'%k,' '.join('%d'%-rms(T[int((DEB[k]+j)*SR):int((DEB[k]+min(j+1,DUR[k]))*SR)]) for j in range(int(np.ceil(DUR[k]-.05))))) for k in DUR]
