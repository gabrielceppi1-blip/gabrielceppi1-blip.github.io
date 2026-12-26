import numpy as np,sys
from scipy.signal import butter,sosfiltfilt
P=sys.argv[1];a=np.load(P+'_son.npy');d=np.load(P+'_img.npy');sr=16000
s=sosfiltfilt(butter(4,[1500,7000],'bp',fs=sr,output='sos'),a);h=80
e=np.sqrt((s[:len(s)//h*h].reshape(-1,h)**2).mean(1));L=np.log(e+1e-5)
o=np.maximum(0,L[3:]-L[:-3]);o=np.r_[np.zeros(3),o];pk=[i for i in range(8,len(o)-8) if o[i]>.55 and o[i]==o[i-8:i+9].max() and e[i:i+4].max()>.03]
t=np.array(pk)*h/sr
# rafales : au moins 5 attaques espacées de 50 à 140 ms
R=[];i=0
while i<len(t)-1:
    j=i
    while j<len(t)-1 and .045<t[j+1]-t[j]<.15:j+=1
    if j-i>=6:
        g=np.diff(t[i:j+1]);R.append((t[i],t[j],j-i+1,np.median(g),g.std()))
    i=j+1
print('attaques',len(t),'rafales',len(R))
R.sort(key=lambda r:-r[2])
for r in R[:40]:
    f=int(r[0]*30);q=d[f:int(r[1]*30)+1];print('%7.2f  dur %.2f n %d pas %.3f±%.3f | dep/img %.2f %.2f  std %.0f'%(r[0],r[1]-r[0],r[2],r[3],r[4],np.abs(q[:,0]).mean(),np.abs(q[:,1]).mean(),q[:,9].mean()))
np.save(P+'_t.npy',t)
