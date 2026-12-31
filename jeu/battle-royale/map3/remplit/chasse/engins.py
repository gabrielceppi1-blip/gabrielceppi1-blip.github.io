"""engins.py [ecrit] : vehicules a conduire et helicos : a plat, rien dedans, 8 m libres devant (ou derriere) ; propose une place voisine sinon -> engins.json"""
from mesure import *
T,K,OB=complete(*fait());sr=OB.index(('ROUTE',[0,0,0]));T,K=T[K!=sr],K[K!=sr];c,L=range_(T);GAB={'pickup':(1.05,2.7),'quad':(.65,1.1),'gros':(1.35,3.6)};S=[]
from voies_t import voies
V,_=voies(PR,('chaussee','dalle','platelage'));cv,Lv=range_(V);KV=np.zeros(len(V),np.int32)
def haut(P): h=sol(P[:,0],P[:,1]);r=dessous(np.c_[P[:,:2],h],-1,V,KV,cv,Lv,.6)[0];return np.maximum(h,r)
def note(k,x,y,a):
    hw,hl=GAB.get(k,GAB['gros']);a=math.radians(a);f=np.array([-math.sin(a),math.cos(a)]);s=np.array([f[1],-f[0]]);g=np.array([[u,v,0] for u in np.linspace(-hw,hw,5) for v in np.linspace(-hl,hl,7)]);P=np.c_[np.array([x,y])+g[:,:1]*s+g[:,1:2]*f,np.zeros(len(g))];P[:,2]=haut(P);z=np.median(P[:,2]);R=[]
    A=np.c_[P[:,:2],np.ones(len(P))];m=np.linalg.lstsq(A,P[:,2],rcond=None)[0];pente=math.degrees(math.atan(math.hypot(m[0],m[1])));bosse=abs(A@m-P[:,2]).max()
    if pente>14: R.append('pente %.0f'%pente)
    if bosse>.3: R.append('bosse %.2f'%bosse)
    d,w=gene(np.c_[P[:,:2],P[:,2]],T,K,c,L,.4,1.6)
    if d.min()<.06: R.append('dans '+OB[w[d.argmin()]][0])
    li=[]
    for sg in(1,-1):
        e=np.arange(hl+.5,hl+8.1,.5);Q=np.array([[*(np.array([x,y])+f*sg*q+s*u),0] for q in e for u in(-hw*.8,0,hw*.8)]);Q[:,2]=haut(Q);d,w=gene(Q,T,K,c,L,.45,1.6);b=d<.12;zz=Q[1::3,2];st=abs(np.diff(np.r_[z,zz])).max();li.append(('libre' if not b.any() and st<.5 else OB[w[np.nonzero(b)[0][0]]][0]+' a %.1f m'%e[np.nonzero(b)[0][0]//3] if b.any() else 'marche %.1f'%st))
    if li[0]!='libre': R.append('devant '+li[0]+(' (derriere libre)' if li[1]=='libre' else ' et derriere '+li[1]))
    return R
if __name__=='__main__':
    for i,(k,x,y,a) in enumerate(PL['vehicules']):
        R=note(k,x,y,a)
        if not R: continue
        p=None
        for r in np.arange(0,9.1,.75):
            for g in np.arange(0,6.28,6.28/max(1,int(r*3))):
                for da in(0,180,20,-20,45,-45):
                    x2,y2=x+r*math.cos(g),y+r*math.sin(g)
                    if not note(k,x2,y2,a+da): p=[round(x2,2),round(y2,2),round((a+da+180)%360-180,1)];break
                if p: break
            if p: break
        S.append([k,x,y,a,p,R]);print(i,k,x,y,a,R,'->',p)
    for x,y in PL['helis']:
        g=np.array([[x+r*math.cos(a),y+r*math.sin(a),0] for r in(0,1.5,3,4.5,6) for a in np.arange(0,6.28,.4)]);g[:,2]=haut(g);d,w=gene(g,T,K,c,L,.4,4.);b=d<.2;pr=np.ptp(g[:48,2]);print('heli',x,y,'relief a 3 m %.2f'%pr,'libre' if not b.any() else sorted({OB[j][0] for j in w[b]}))
    S and json.dump(S,open('engins.json','w'));print(len(S),'a corriger sur',len(PL['vehicules']))
