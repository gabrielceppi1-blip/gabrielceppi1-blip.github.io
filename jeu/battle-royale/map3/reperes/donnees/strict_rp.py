"""la meme marche, avec des marches de 25 cm au plus"""
t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/reperes/donnees/verifie_rp.py',encoding='utf8').read();t=t[:t.index("FL=P9.FL")];assert 'min(k+2,NZ-9)' in t
import os
dz=os.environ.get('DZ','0');t=t.replace('Z0=-126.,-112.,-10.','Z0=-126.,-112.,-10.-'+dz);t+="\nw=np.argwhere(vu);print('hauteur atteinte',{n:round(float((w[(PB.dpoly(w[:,0]*E+U0,w[:,1]*E+V0,PB.contour_b(n))<-.4)][:,2]*E+Z0).max()),2) for n in PB.BAT if (PB.dpoly(w[:,0]*E+U0,w[:,1]*E+V0,PB.contour_b(n))<-.4).any()})"
exec(t.replace('min(k+2,NZ-9)','min(k+1,NZ-9)').replace('@njit(cache=True)','@njit').replace("print('ATTEINT'","print('STRICT'"))
