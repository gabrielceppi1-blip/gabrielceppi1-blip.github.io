import numpy as np,subprocess,sys
SR=22050
NO=['do','do#','ré','ré#','mi','fa','fa#','sol','sol#','la','la#','si'];KM=[6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88];Km=[6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17]
def lit(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def note(a):
    n=8192;X=np.zeros(n//2+1)
    for i in range(0,len(a)-n,n):X+=np.abs(np.fft.rfft(a[i:i+n]*np.hanning(n)))
    f=np.fft.rfftfreq(n,1/SR);c=np.zeros(12)
    for k in range(1,len(f)):
        if 60<f[k]<2000:c[int(round(12*np.log2(f[k]/261.63)))%12]+=X[k]
    r=[(np.corrcoef(np.roll(KM,i),c)[0,1],NO[i]+' maj') for i in range(12)]+[(np.corrcoef(np.roll(Km,i),c)[0,1],NO[i]+' min') for i in range(12)];return max(r)[1]
def tempo(a):
    h=512;E=[];p=None
    for i in range(0,len(a)-1024,h):
        X=np.log1p(20*np.abs(np.fft.rfft(a[i:i+1024]*np.hanning(1024))));E.append(0 if p is None else np.maximum(0,X-p).sum());p=X
    E=np.array(E);E=E-np.convolve(E,np.ones(43)/43,'same');r=np.correlate(E,E,'full')[len(E)-1:];b=np.arange(60,190,.5);s=[sum(r[min(len(r)-1,int(round(k*60/x*SR/h)))] for k in(1,2,4)) *np.exp(-.5*(np.log2(x/110)/.8)**2) for x in b];return b[int(np.argmax(s))],E
if __name__=='__main__':
    np.seterr(all='ignore')
    for f in sys.argv[1:]:
        a=lit(f'dl/{f}.mp3');w=2*SR;m=len(a)//w;db=20*np.log10(np.sqrt((a[:m*w].reshape(m,w)**2).mean(1))+1e-5);X=np.abs(np.fft.rfft(a[:len(a)//w*w].reshape(m,w),axis=1));fr=np.fft.rfftfreq(w,1/SR);gr=(X[:,fr<150]**2).sum(1)/(X**2).sum(1)
        print(f,'%.0f s'%(len(a)/SR),note(a),'tempo %.1f'%tempo(a)[0],'\n  niveau/2s',' '.join('%d'%-x for x in db),'\n  graves  ',' '.join('%d'%(x*100) for x in gr))
