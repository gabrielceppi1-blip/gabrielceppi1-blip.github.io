import numpy as np,sys,subprocess,glob,os
from scipy.signal import butter,sosfiltfilt
T=sys.argv[1];B=sys.argv[2];sr=16000;tous=[];np.set_printoptions(precision=2,suppress=True,linewidth=200)
def son(f):
 a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-'],stdout=subprocess.PIPE).stdout,dtype=np.int16).astype(np.float32)/32768
 s=sosfiltfilt(butter(4,[1500,7000],'bp',fs=sr,output='sos'),a);h=80;e=np.sqrt((s[:len(s)//h*h].reshape(-1,h)**2).mean(1));L=np.log(e+1e-5);o=np.r_[np.zeros(3),np.maximum(0,L[3:]-L[:-3])]
 return np.array([i for i in range(8,len(o)-8) if o[i]>.45 and o[i]==o[i-8:i+9].max() and e[i:i+4].max()>.03])*h/sr
for f in sorted(glob.glob(T+'/f_e*.npy')):
 d=np.load(f);n=os.path.basename(f)[2:-4];t=son(B+'/'+n);z=d[:,2];ev=[];i=0
 while i<len(z):
  if abs(z[i])>.006:
   j=i;sg=np.sign(z[i])
   while j+1<len(z) and (z[j+1]*sg>.004 or(j+2<len(z) and z[j+2]*sg>.006)):j+=1
   s=np.log1p(z[i:j+1]).sum()
   if abs(s)>.09 and j-i<16:ev.append((i,j-i+1,np.exp(s),z[i:j+1]))
   i=j+1
  else:i+=1
 print('==',n,'tirs(son)',len(t))
 for i,k,s,q in ev:print('  zoom im %d (%.2fs) %d im = %d ms ×%.3f'%(i,i/30,k,k*1000/30,s),q)
 fl=[i for i in range(1,len(d)) if d[i,8]>d[i-1,8]+60];tous.append((n,len(fl)))
print(tous)
