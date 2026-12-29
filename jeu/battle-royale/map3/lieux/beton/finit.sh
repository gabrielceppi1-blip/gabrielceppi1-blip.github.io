#!/bin/bash
# finit.sh : kit, batiments, verification, pose sur pose4, puis 6 photos (p5)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/beton; cd $D/donnees; 
$D/donnees/tout_bf.sh $D/pose4 > $D/tout.log 2>&1; head -4 $D/tout.log | cut -c1-230; $S/blender/env/bin/python flotte_bf.py $D/pose4/pret > $D/flotte.log 2>&1; head -1 $D/flotte.log
V=$(python3 - <<'Q'
import sys,json,math;D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton/donnees/'
exec(open(D+'plan_bf.py').read().split("if __name__")[0]);B=json.load(open(D+'bots_bf.json'));OB_=[q[1:3] for q in B['garde']+B['cloture'] if q[3] is None or abs(q[3])<1]
def lib(u,v,a):
    t=2.
    while t<45:
        x,y=u+t*math.cos(a),v+t*math.sin(a)
        if any(abs(x-o[0])+abs(y-o[1])<2.6 for o in OB_) or math.hypot(x+41,y-20)<13 or max(abs(x+22)-19,abs(y+28)-13)<0 or max(abs(x+5)-11,abs(y-33)-9)<0: break
        t+=1
    return t
b=(0,)
for q in B['points']:
    u,v,z=q[:3]
    if not(-58<u<34 and -13<v<20) or abs(z)>1: continue
    for tu,tv in((-41,20),(-5,33),(-14,8)):
        a=math.atan2(tv-v,tu-u);d=math.hypot(tu-u,tv-v)
        if not 22<d<48: continue
        s=sum(min(lib(u,v,a+k*.13),30) for k in range(-4,5))/9+min(lib(u,v,a+math.pi),4)
        if s>b[0]: b=(s,u,v,tu,tv)
_,u,v,tu,tv=b;x,y=W(u,v);X,Y=W(tu,tv);t=open(D+'../vues.txt').read().split(';');t[1]='cour|10|matin|%.1f,%.1f|%.1f,%.1f,6'%(x,y,X,Y);print(';'.join(t))
Q
)
[ -n "$V" ] || { echo "pas de vues"; echo FINI; exit; }; echo "$V" | cut -c1-140; rm -rf $D/jeu/sortie/p5; PROG=$D/jeu/sortie/m2.dev.final.js $D/donnees/vues_bf.sh p5 "$V" > $D/photos.log 2>&1; grep -o "^[0-9]* s [a-z]* .*prog.*" $D/jeu/sortie/p5.log | cut -c1-110 | sort -u; grep -c -i "erreur\|crashed" $D/jeu/sortie/p5.log; python3 $D/planche.py p5; echo FINI
