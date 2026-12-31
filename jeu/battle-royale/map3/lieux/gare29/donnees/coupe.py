"""coupe.py <pret> : ou s'arretent les pieds, etage par etage, dans les batiments mal atteints. '#' plein, '+' atteint, '.' vide au-dessus d'un plancher, ' ' pas de plancher"""
import sys,json,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/';sys.path.insert(0,D+'donnees');A=sys.argv[:];sys.argv=['v',A[1]]
import verifie_gm as VG
LB,PB,G=VG.LB,VG.PB,VG.G;H,S=VG.ouvre_sol();VG.ZL=ZL=LB.refait(H,S,G);E,U0,V0,Z0=VG.E,VG.U0,VG.V0,VG.Z0
g=json.load(open(D+'donnees/bots_gm.json'))['garde'];inst=g+json.load(open(D+'donnees/ajouts_gm.json'))
u,v,x,y,h,gz,V=VG.etat(inst,H,G);VT=V|(np.arange(VG.NZ)[None,None]<gz[...,None]);cor=VT.copy()
for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(VT,(a,b),(0,1))
s=(int((-8-U0)/E),int((27-V0)/E));s=min(((a,b) for a in range(s[0]-60,s[0]+60) for b in range(s[1]-20,s[1]+16) if not cor[a-2:a+3,b-2:b+3,gz[a,b]+1:gz[a,b]+8].any()),key=lambda q:abs(q[0]-s[0])+abs(q[1]-s[1]))
vu=VG.inonde(VT,cor,*s,int(gz[s]),3)
def plan(n,z,r,cu=None,cv=None,pas=.25):
    b=PB.BAT[n] if n in PB.BAT else dict(u=cu,v=cv,a=0);cu,cv=b['u'],b['v'];rx,ry=r;t=math.radians(b['a']);print('---',n,'z local',z)
    for yy in np.arange(ry,-ry-.01,-pas*2):
        L=''
        for xx in np.arange(-rx,rx+.01,pas):
            a,c=cu+xx*math.cos(t)-yy*math.sin(t),cv+xx*math.sin(t)+yy*math.cos(t);i,j=int((a-U0)/E),int((c-V0)/E);k=int(round((z+LB.ZB.get(n,0)-Z0)/E))
            L+='+' if vu[i,j,k-1:k+2].any() else '#' if VT[i,j,k+3:k+7].any() else 'c' if cor[i,j,k+3:k+7].any() else '.' if VT[i,j,k-2:k+1].any() else ' '
        print(L)
def coupe(n,x0,y0,x1,y1,z0,z1):
    b=PB.BAT[n];t=math.radians(b['a']);m=int(math.hypot(x1-x0,y1-y0)/.25);print('=== coupe',n,x0,y0,x1,y1)
    for z in np.arange(z1,z0-.01,-.25):
        L=''
        for f in np.linspace(0,1,m+1):
            xx,yy=x0+(x1-x0)*f,y0+(y1-y0)*f;a,c=b['u']+xx*math.cos(t)-yy*math.sin(t),b['v']+xx*math.sin(t)+yy*math.cos(t);i,j,k=int((a-U0)/E),int((c-V0)/E),int(math.floor((z+LB.ZB[n]-Z0)/E+1e-6));L+='+' if vu[i,j,k] else '#' if VT[i,j,k] else 'c' if cor[i,j,k] else ' '
        print('%5.2f '%z+L)
for q in A[2:]:
    q=q.split(',')
    if len(q)==4: plan(q[0],float(q[1]),(float(q[2]),float(q[3])))
    else: coupe(q[0],*map(float,q[1:]))
b=PB.BAT['rotonde'];q=(PB.dpoly(u,v,PB.contour_b('rotonde'))<.6);zz=np.arange(VG.NZ)*E+Z0-LB.ZB['rotonde'];w=vu&q[...,None];hh=(zz>5.6)&(zz<8.2);print('toit de la rotonde atteint %.0f m2 sur %.0f'%(w[:,:,hh].any(2).sum()*E*E,q.sum()*E*E),'par hauteur',[(round(float(z),2),round(w[:,:,k].sum()*E*E)) for k,z in enumerate(zz) if 5.6<z<8.2 and w[:,:,k].any()])
b=PB.BAT['depot'];k=int((3.25+LB.ZB['depot']-Z0)/E)
for xx in np.arange(9.8,13,.25): i,j=int((b['u']+xx-U0)/E),int((b['v']-4.25-V0)/E);print(round(xx,2),'vu',np.nonzero(vu[i,j,k-3:k+3])[0]-3,'V',np.nonzero(VT[i,j,k-3:k+10])[0]-3,'cor',np.nonzero(cor[i,j,k-3:k+10])[0]-3)
