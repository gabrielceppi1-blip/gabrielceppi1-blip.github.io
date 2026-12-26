"""vue.py nom piece u v h U V H fov : local axes of a piece (or of an ensemble: its yard) → the arguments of vues.sh"""
import json,math,sys
pl=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/essai/data/placements_2.json'))['inst']
a=sys.argv[1:]
for i in range(0,len(a),9):
    n,k,u,v,h,U,V,H,f=a[i:i+9];x,y,z,t=pl[k][0][:4];c,s=math.cos(math.radians(t)),math.sin(math.radians(t));w=lambda u,v:(round(x+float(u)*c-float(v)*s,2),round(y+float(u)*s+float(v)*c,2));p,q=w(u,v),w(U,V);print(f'{n} {p[0]} {p[1]} {h} {q[0]} {q[1]} {H} {f}')
