"""filtre_pr.py : apres les facades du 29 dec. : ote les points de bots que les nouveaux toits recouvrent ou que les poteaux de la cale touchent, et trois objets qui bouchaient des portes. Appele par pose.py."""
import math
import plan_pr as PB
COUV=dict(hangar=[(-99,99,-99,4.9)],criee=[(-99,99,-99,3.5)],capi=[(1.7,5.8,-3.8,.3),(-99,99,-99,-4.6),(6.1,99,-99,99)],filets=[(-99,99,-99,1.1)],douane=[(-1.9,99,-99,99)])
POT=[(s*9.9,y) for y in(-20.6,-10.6,-.8,8.4) for s in(-1,1)]
def loc(n,u,v): b=PB.BAT[n];t=math.radians(b['a']);c,s=math.cos(t),math.sin(t);return (u-b['u'])*c+(v-b['v'])*s,-(u-b['u'])*s+(v-b['v'])*c
def fais(B,aj,ZB):
    k=[]
    for i,q in enumerate(B['points']):
        ok=True
        for n,L in COUV.items():
            x,y=loc(n,q[0],q[1]);b=PB.BAT[n]['P'];X,Y=max(p[0] for p in b)+1.2,max(p[1] for p in b)+1.6
            if abs(x)<X and abs(y)<Y and q[2]>ZB[n]+PB.BAT[n]['Z'][-1]-.7 and any(a<x<b_ and c<y<d for a,b_,c,d in L): ok=False
        x,y=loc('cale',q[0],q[1])
        if any(math.hypot(x-a,y-c)<.85 for a,c in POT): ok=False
        ok and k.append(i)
    r={i:j for j,i in enumerate(k)};P=B['points']
    def coupe(a,b):
        (x0,y0),(x1,y1)=loc('cale',*P[a][:2]),loc('cale',*P[b][:2]);dx,dy=x1-x0,y1-y0;l=dx*dx+dy*dy or 1
        return any(math.hypot(x0+dx*t-a_,y0+dy*t-c)<.75 for a_,c in POT for t in[min(1,max(0,((a_-x0)*dx+(c-y0)*dy)/l))])
    L=[[r[a],r[b]] for a,b in B['liens'] if a in r and b in r and not coupe(a,b)];n0=len(P),len(B['liens']);B['points']=[P[i] for i in k];B['liens']=L;o=0
    for Q in(B['garde'],aj):
        for q in list(Q):
            a,b,c=loc('hangar',q[1],q[2]),loc('filets',q[1],q[2]),loc('capi',q[1],q[2])
            if q[0].startswith('pr_bouee'): Q.remove(q);o+=1;continue      # les bouees geantes ressemblaient a des bouteilles
            if q[0].startswith(('bf_','pr_bouee','pr_bobine','pr_filets','pr_casiers','pr_caisses')) and (any(x0<a[0]<x1 and -15<a[1]<-10.6 for x0,x1 in((-13.5,-5.),(5.,13.5))) or -7.5<b[0]<-.8 and -10.5<b[1]<-5.6 or -3<c[0]<3 and -10<c[1]<-5.6): Q.remove(q);o+=1
    print('points de bots',n0[0],'->',len(k),'; liens',n0[1],'->',len(L),'; objets otes devant les portes',o);return B,aj
