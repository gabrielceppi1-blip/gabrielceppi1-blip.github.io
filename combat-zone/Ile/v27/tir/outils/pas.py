import numpy as np,sys,glob,os
T=sys.argv[1];np.set_printoptions(precision=3,suppress=True,linewidth=200)
P={k:[] for k in('dy','dx','rl','ay')};nz=[];cr=[]
for f in sorted(glob.glob(T+'/f_e*.npy')):
 d=np.load(f);n=os.path.basename(f)[2:-4]
 # marche : fenêtres de 32 images où le décor grossit et rien ne tourne fort
 for i in range(0,len(d)-32,8):
  q=d[i:i+32]
  if np.median(q[:,2])>.004 and np.abs(q[:,0]).max()<3.5 and np.abs(q[:,1]).max()<1.6 and (q[:,4]>10).mean()>.85:
   for k,c in(('dy',1),('dx',0),('rl',3),('ay',6)):
    v=np.cumsum(q[:,c]);v=v-np.polyval(np.polyfit(np.arange(32),v,2),np.arange(32));P[k].append(v)
   nz.append((n,i,np.median(q[:,2])))
 # croix : diagonales nettement plus claires pendant 3 images ou plus
 c=d[:,10];i=0
 while i<len(c):
  if c[i]>38:
   j=i
   while j+1<len(c) and c[j+1]>22:j+=1
   if 3<=j-i+1<=20:cr.append((n,i,j-i+1,c[i:j+1].round().astype(int).tolist()))
   i=j+1
  else:i+=1
print('fenêtres de marche',len(nz))
for k in P:
 a=np.array(P[k]);S=np.abs(np.fft.rfft(a*np.hanning(32),256,axis=1));m=np.median(S,0);hz=np.arange(129)*30/256;b=(hz>1.2)&(hz<6);i=np.where(b)[0][m[b].argmax()]
 amp=np.sort(a.std(1));print(k,'pic %.2f Hz'%hz[i],'écart-type médian %.3f'%np.median(amp),'10%%-90%% %.3f-%.3f'%(amp[len(amp)//10],amp[-len(amp)//10]),'spectre 1..6Hz',np.round([m[np.abs(hz-h).argmin()] for h in np.arange(1,6.1,.5)],2))
print('croix',len(cr),'durées',np.bincount([c[2] for c in cr]))
for c in cr[:14]:print(c)
