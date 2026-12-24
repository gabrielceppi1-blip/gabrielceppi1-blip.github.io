"""where the checkpoints stand: beside the road, flat ground, nothing in the way -> ajouts.json"""
import json,math,numpy as np
S="/tmp/claude-0/s/676820219990/scratchpad/";P=json.load(open(S+"plus21/placements_2.json"));A=json.load(open(S+"v25/industrie/actifs.json"));H=np.fromfile(S+"plus21/hauteur_2.bin",np.uint16).reshape(897,897)/65535.*(P["haut"]-P["bas"])+P["bas"]
def h(x,y):
    c,r=min(max(x+448,0),895.99),min(max(-y+448,0),895.99);i,j=int(r),int(c);a,b=r-i,c-j;return (H[i,j]*(1-b)+H[i,j+1]*b)*(1-a)+(H[i+1,j]*(1-b)+H[i+1,j+1]*b)*a
O=[]
for k,L in P["inst"].items():
    a=A.get(k);r=.5
    if a and a[0]["parts"]:
        ps=a[0]["parts"].get("near") or list(a[0]["parts"].values())[0]
        if ps:r=max(max(abs(p["mn"][0]),abs(p["mn"][0]+p["sz"][0])) for p in ps),max(max(abs(p["mn"][1]),abs(p["mn"][1]+p["sz"][1])) for p in ps)
    if not isinstance(r,tuple):r=(r,r)
    if k.startswith(("sapin","arbre")):r=(.35,.35)
    if k.startswith(("poteau","mat_route")): r=(.3,.3)
    for q in L:O.append((k,q[0],q[1],math.radians(q[3]),r[0]*q[4],r[1]*q[4]))
def genes(X,Y,g,L):
    c,s=math.cos(g),math.sin(g);n=[]
    for k,x,y,a,rx,ry in O:
        d=math.hypot(x-X,y-Y)
        if d>26 and d>13+max(rx,ry): continue
        u,v=(x-X)*c+(y-Y)*s,-(x-X)*s+(y-Y)*c;r=max(rx,ry) if max(rx,ry)<3 else min(rx,ry)
        for (x0,x1,y0,y1) in ((.2,4.8,-3.4,2.6),(-.4,.8,-7.6,-3.9),(-L-1.7,-L+.2,-4.9,5.9)):
            if x0-r<u<x1+r and y0-r<v<y1+r:n.append(k);break
    return n
out=[]
for nom,cx,cy,mil in (("PORT-MÉRAL",186,-272,1),("LES TROIS-GRANGES",-45.6,-46.4,1),("L'ANSE-GRISE",-44.6,-257.6,1),("route du nord",-195.6,268.6,1),("carrière",307.5,106.9,0),("route de Clervallon",120,-20,1),("route du camp",-150,-170,1)):
    B=None
    for ri,r in enumerate(P["routes"]):
        for i in range(2,len(r)-2):
            x,y,z=r[i];d=math.hypot(x-cx,y-cy)
            if d>55 or (P["ponts"][ri] or [0]*len(r))[i]:continue
            tx,ty=r[i+2][0]-r[i-2][0],r[i+2][1]-r[i-2][1];l=math.hypot(tx,ty)
            if l<.5:continue
            for sg in (1,-1):
                w=3.5;L=7.;g=math.atan2(ty*sg,tx*sg)-math.pi/2;c,s=math.cos(g),math.sin(g);X,Y=x+c*(L/2),y+s*(L/2)
                hs=[h(X+c*u-s*v,Y+s*u+c*v) for u,v in ((.6,-2),(.6,2),(4,-2),(4,2),(2,-2.8),(-L-.3,3.6),(-L-.3,-4),(-L-1.3,0),(.2,-5),(0,0))];n=genes(X,Y,g,L);sc=(max(hs)-min(hs))*6+len(n)*5+d*.06+abs(w*2-7)*.6
                if B is None or sc<B[0]:B=(sc,X,Y,max(hs[0:5]+[z]),math.degrees(g),w,n,[round(v,2) for v in hs],round(z,2),round(d),mil,nom)
    print([round(v,2) if isinstance(v,float) else v for v in B]);sc,X,Y,z,g,w,n,hs,zr,d,mil,nom=B
    out.append(dict(neuf="poste_route_ind" if mil else "poste_route_ind_2",x=round(X,2),y=round(Y,2),z=round(max(hs[:5])-.04,3),tour=round(g,2),echelle=1,teinte=0,lieu=nom))
json.dump(out,open(S+"v25/industrie/ajouts.json","w"),ensure_ascii=False,indent=0)
