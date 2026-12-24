"""spec of the pictures of today: python3 avant.py kind … -> banc/avant.json"""
import json,sys,math
M="/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/";A=json.load(open(M+"actifs.json"));P=[];V={};x=0;y=0
for k in sys.argv[1:]:
    a,f=A[k];ps=a["parts"].get("near") or a["parts"]["far"];lo=[min(p["mn"][i] for p in ps) for i in range(3)];hi=[max(p["mn"][i]+p["sz"][i] for p in ps) for i in range(3)];R=math.hypot(hi[0]-lo[0],hi[1]-lo[1])/2;h=hi[2];x+=R+3
    if x>330: x=R;y+=95
    x_=x-160;y_=y-90;P.append([f[:-5],k,x_,y_,0,0,None]);d=max(R*1.75,h*1.35)+1.5;V[k]=dict(p=[x_-d*.55,y_-d*.83,min(h*.8+1.2,d*.45+1.6)],v=[x_,y_,h*.42],f=55);x+=R+22
json.dump(dict(pieces=P,vues=V,mats=json.load(open(M+"mats_avant.json")),ombre=45),open(M+"banc/avant.json","w"))
