# bash voir.sh id cam|vue=x,y,z,tx,ty,tz,fov … : pictures in the open page (drawn), at the cameras of the bench
cd /tmp/claude-0/s/676820219990/scratchpad/v192/pose; . ./moi.sh; id=$1; shift; timeout 175 bash $AT run essais/va.js s=170 "args={\"k\":\"$id\"}" 2>&1 | cut -c1-900
for c in "$@"; do v=$(python3 - $id "$c" <<'P'
import json,sys
id,c=sys.argv[1:];K=json.load(open(f'/tmp/claude-0/s/676820219990/scratchpad/v192/pose/f/plus_esc_{id}.json'))['carte'];y0=15.6 if id=='toits' else 5
if c.startswith('vue='): q=[float(x) for x in c[4:].split(',')];p,v,f=q[:3],q[3:6],(q[6:] or [66])[0]
else:
    q=[k for k in K['cam'] if k['n']==c]
    if not q: sys.exit(str([k['n'] for k in K['cam']]))
    p,v,f=q[0]['p'],q[0]['v'],q[0]['f']
print(','.join(str(round(x,3)) for x in(p[0],p[2]+y0,-p[1],v[0],v[2]+y0,-v[1],f)))
P
); n=$(echo $c | tr -c 'a-zA-Z0-9\n' _ | cut -c1-30); timeout 120 bash $AT photo vues/${id}_$n.jpg vue=$v 2>&1 | cut -c1-600; done; date -u +%H:%M:%S
