"""python3 lieu.py out.jpg cols w h cx cy radius z0 -- name=px,py,pz>vx,vy,vz,fov … (true coordinates of the valley, z above z0): our pieces at their places"""
import sys,json,subprocess,os,math
I="/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/";a=sys.argv[1:];out,cols,w,h=a[:4];cx,cy,r,z0=map(float,a[4:8]);k=a.index("--");opt=a[8:k]
P=json.load(open(I+"../../plus21/placements_2.json"))["inst"];BOX=[(1.0,.42,.30),(.45,.62,.78),(.50,.70,.52),(.95,.78,.42),(.80,.80,.78),(.62,.36,.30),(.38,.46,.58)];A=[]
for o in json.load(open(I+"remplace.json")):
    q=P[o["vieux"]][o["i"]]
    if math.hypot(q[0]-cx,q[1]-cy)<r and os.path.exists(I+f"sortie/{o['neuf']}.json"):
        t=""
        if o["vieux"].startswith("conteneur"):t=","+",".join(map(str,BOX[abs(round(q[0]*7+q[1]*13+q[2]*3))%7]))
        A.append(f"{o['neuf']}@{q[0]-cx:.3f},{q[1]-cy:.3f},{q[2]-z0:.3f},{q[3]}{t}")
for q in json.load(open(I+"ajouts.json")):
    if math.hypot(q["x"]-cx,q["y"]-cy)<r+40 and os.path.exists(I+f"sortie/{q['neuf']}.json"):A.append(f"{q['neuf']}@{q['x']-cx:.3f},{q['y']-cy:.3f},{q['z']-z0:.3f},{q['tour']}")
V=[]
for v in a[k+1:]:
    n,q=v.split("=");p,t=q.split(">");p=[float(c) for c in p.split(",")];t=[float(c) for c in t.split(",")];V.append(f"{n}={p[0]-cx:.2f},{p[1]-cy:.2f},{p[2]}>{t[0]-cx:.2f},{t[1]-cy:.2f},{','.join(map(str,t[2:]))}")
print(len(A),"pieces");sys.stdout.flush();subprocess.run(["python3",I+"outils/vue.py",out,cols,w,h,*opt,*A,"--",*V])
