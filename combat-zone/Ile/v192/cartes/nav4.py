# nav4.py <id>: the bots' own grid: do A, B and the flag join? picture tmp/nav.png
import sys,json,numpy as np
from PIL import Image
i=sys.argv[1]; D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{i}/'; J=json.load(open(D+f'sortie/plus_esc_{i}.json')); b=open(D+f'sortie/plus_esc_{i}.bin','rb').read(); K=J['carte']; n=K['nav']['n']; CS=K['nav']['pas']; nav=np.frombuffer(b,np.int16,n*n,K['nav']['p']).reshape(n,n)
ca=lambda p:(int((56-p[1])/CS),int((p[0]+56)/CS)); A,B,F=ca(K['A']),ca(K['B']),ca(K['drapeau']); print('A',A,nav[A],'B',B,nav[B],'drapeau',F,nav[F])
from collections import deque
d={A:0}; q=deque([A])
while q:
    r,c=q.popleft()
    for a in(-1,0,1):
        for e in(-1,0,1):
            m=(r+a,c+e)
            if m not in d and nav[m]!=-32768 and abs(int(nav[m])-int(nav[r,c]))<50: d[m]=d[(r,c)]+1; q.append(m)
print('B joint',B in d,d.get(B),'drapeau joint',F in d,d.get(F),'cases jointes',len(d),'sur',int((nav!=-32768).sum()))
im=np.zeros((n,n,3),np.uint8); w=nav!=-32768; im[...,1]=np.where(w,np.clip((nav.astype(int)+320)/800*200+55,40,255),0); 
for m in d: im[m][2]=200
im[A]=(255,0,0); im[B]=(255,0,0); im[F]=(255,255,0); Image.fromarray(im[56:104,50:110]).resize((1200,960),Image.NEAREST).save(D+'tmp/nav.png')
